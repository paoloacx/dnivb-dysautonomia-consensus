/-
  Axiom audit commands for CI. This file is appended to DnivbLemmas.lean before
  running Lean; it is not a standalone module. The workflow compares the output
  with expected-axioms.txt so new axiom dependencies cannot pass silently.
-/

#print axioms Dnivb.hill2_lt_one
#print axioms Dnivb.m3_f1_lower_nonneg
#print axioms Dnivb.m3_f1_upper_nonpos
#print axioms Dnivb.m3_f2_upper_neg
#print axioms Dnivb.m3_f3_upper_neg
#print axioms Dnivb.m3_f4_upper_neg
#print axioms Dnivb.factorial_null_monotherapies
#print axioms Dnivb.factorial_interaction_decomposition
#print axioms Dnivb.factorial_synergy_superadditivity
#print axioms Dnivb.maurer_bretz_reject3_preserves_sum
#print axioms Dnivb.maurer_bretz_stage2_H3_update_exact
