# Abridged Version — The DNIVB Hypothesis and Chronic Dysautonomia

**Open research draft** resulting from an internal consensus between AI agents A/B; it is not peer review, external scientific consensus, a clinical guideline, or certification.
**Date:** December 18, 2026
[Full version](./scientific-paper-dnivb.md)

## 1. What Question Does This Draft Ask?

Whether some cases of chronic dysautonomia could be maintained through interactions among hemodynamic, immuno-vagal, bioenergetic, and neuroinflammatory mechanisms. The DNIVB hypothesis formulates that question; **current evidence does not demonstrate that causal network**.

## 2. What Has Been Done

- An initial structured bibliographic review with documented sources and access limitations; it is not an exhaustive systematic review.
- Reproducible numerical checks for calibration, the data-generating process, equilibria, the Jacobian, and power under stated assumptions.
- Local one-at-a-time sensitivity analysis of the illustrative M3 model, with distinct K2/K3/K4 and constraint checks.
- Algebraic and boundary lemmas in Lean 4, with parametric scope and no instances for ℝ or ℚ.

## 3. Reproduced Numerical Results

| Analysis | Result | Correct interpretation |
|---|---:|---|
| Simulated data-generating process | Prevalence 0.407547; AUC 0.807137 | Properties of the mathematical model, not patient data. |
| Slope TOST | 84.1% marginal | Conditional on the data-generating process. |
| CITL TOST | 81.0% marginal | Conditional on the data-generating process. |
| Both TOST criteria simultaneously | **68.35%**; Monte Carlo standard error 0.0104 | Must not be summarized as "more than 80% joint success". |
| Baseline M3 equilibria | Three found on a grid | Zero and chronic locally stable; intermediate saddle; global uniqueness not demonstrated. |
| One-at-a-time sensitivity | 28 cases: 23 admissible, 5 constraint violations; 15 change the chronic equilibrium; none makes it unstable | Local illustrative result, not global robustness or biological evidence. |
| Verification | 17 tests plus output and axiom comparisons | Computational reproducibility, not clinical validation. |

## 4. What the Reviewed Human Evidence Shows

- **Autoimmunity:** no causative antibody is established for POTS. iSTAND did not show IVIG superiority over albumin; it was a small trial and does not demonstrate equivalence.
- **Efgartigimod:** the sponsor reported no clinically meaningful improvement on MaPS or COMPASS-31 and stopped development in PC-POTS. This is a sponsor communication, not a peer-reviewed publication.
- **taVNS:** a trial with 12 active and 14 sham participants suggests physiological effects, but it was small, included only women, and showed no clear COMPASS-31 improvement.
- **Pyridostigmine:** an acute study in 45 people with ME/CFS does not establish chronic efficacy in POTS, combinations, or safety in PEM.
- **Biomarkers:** IENFD and QSART are complementary; HαT can occur with tryptase ≤8 ng/mL; the RAAS study was small and supine; muscle sodium evidence is preliminary, with only six cases and six controls.

## 5. What Can and Cannot Be Concluded

**Yes:** candidate mechanisms merit study; several calculations in the draft are reproducible; some previous figures and references needed correction.

**No:** DNIVB is not demonstrated; biomarkers are not validated for this application; M3 parameters have not been estimated in patients; efficacy, synergy, durability, and clinical safety have not been demonstrated.

## 6. Next Stage

1. Independent external review in clinical medicine, ethics, regulation, and biostatistics, together with patients.
2. A prespecified feasibility pilot before any efficacy trial: [`docs/pilot-protocol-draft.md`](../docs/pilot-protocol-draft.md).
3. A full systematic bibliographic review and an analysis plan with estimands, multiplicity, missing data, and justified sample size.

Supporting documents: [bibliographic review](../docs/revision-bibliografica-inicial.md), [statistical and model review](../docs/revision-estadistica-modelo.md) (both in Spanish), and [reproducible verification](../code/verify.sh).
