#!/usr/bin/env bash
# Run the same regression, output, and Lean axiom checks locally and in CI.
set -euo pipefail

ROOT=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
cd "$ROOT"
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT

python3 -m unittest discover -s code -p 'test_*.py' -v
python3 code/gate1_calibration_mc.py > "$TMP/python-output.txt"
diff -u code/expected-output.txt "$TMP/python-output.txt"
python3 code/dgp_metrics.py > "$TMP/dgp-output.txt"
diff -u code/expected-dgp-output.txt "$TMP/dgp-output.txt"
python3 code/statistical_checks.py > "$TMP/statistical-checks.txt"
diff -u code/expected-statistical-checks.txt "$TMP/statistical-checks.txt"
python3 code/m3_sensitivity.py > "$TMP/sensitivity-output.txt"
diff -u code/expected-sensitivity-output.txt "$TMP/sensitivity-output.txt"

# Guard: a custom axiom/constant/admit declaration compiles without warnings
# and would invalidate the axiom audit silently, so reject it outright.
if grep -nE '^[[:space:]]*(axiom|constant|admit)\b' lean/DnivbLemmas.lean lean/AuditDnivbLemmas.lean; then
  printf 'ERROR: custom axiom/constant/admit declaration detected in Lean sources.\n' >&2
  exit 1
fi

lean -DwarningAsError=true lean/DnivbLemmas.lean
cat lean/DnivbLemmas.lean lean/AuditDnivbLemmas.lean > "$TMP/DnivbAudit.lean"
lean -DwarningAsError=true "$TMP/DnivbAudit.lean" > "$TMP/lean-axioms.txt"
diff -u lean/expected-axioms.txt "$TMP/lean-axioms.txt"

printf 'All DNIVB reproduction, regression, and Lean checks passed.\n'
