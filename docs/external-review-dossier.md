# Dossier for Independent External Review — Unified DNIVB–BAT Framework

**Status:** prepared for reviewer submission; **no external review has been obtained**. Generation and internal auditing of the calculations and text by AI agents must be declared.

**Pull Request branch:** `unificacion-dnivb-nib-bat`
**Base commit (`main`):** `4d4ef4e`
**Package date:** December 18, 2026

## 1. Documents to Review

1. [`es/paper-cientifico-dnivb.md`](../es/paper-cientifico-dnivb.md) and [`en/scientific-paper-dnivb.md`](../en/scientific-paper-dnivb.md).
2. [`docs/revision-bibliografica-inicial.md`](./revision-bibliografica-inicial.md).
3. [`docs/revision-estadistica-modelo.md`](./revision-estadistica-modelo.md).
4. [`docs/protocolo-piloto-propuesto.md`](./protocolo-piloto-propuesto.md) and [`docs/pilot-protocol-draft.md`](./pilot-protocol-draft.md).
5. [`code/gate1_calibration_mc.py`](../code/gate1_calibration_mc.py), [`code/dgp_metrics.py`](../code/dgp_metrics.py), [`code/statistical_checks.py`](../code/statistical_checks.py), and [`code/m3_sensitivity.py`](../code/m3_sensitivity.py).
6. [`lean/DnivbLemmas.lean`](../lean/DnivbLemmas.lean) and [`code/verify.sh`](../code/verify.sh).

## 2. Claims and Evidence Matrix

| Claim | Current status | What the reviewer should check |
|---|---|---|
| Prevalence 0.407547 and AUC 0.807137 | Reproduced by deterministic quadrature | Data-generating process, integration, boundary conditions, and interpretation. |
| Marginal TOST 84.1% and 81.0%; joint 68.35% | Reproduced by Monte Carlo under assumptions | Logistic fitting, intervals, dependence between criteria, and simulation error. |
| Three M3 equilibria | Numerically found on a grid | Additional roots, stability, and search limitations. |
| Sensitivity: 23/28 admissible; 15 changes; no case makes the chronic equilibrium unstable | Local one-at-a-time analysis | Constraints, parameter coverage, and need for global analysis. |
| Previous draft power values | Approximations reproduced under explicit formulas | MMRM, multiplicity, dropout, degrees of freedom, and clinical assumptions. |
| Lean lemmas | Compile; sixteen audits without axioms | Custom interface without ℝ/ℚ instances, parametric scope, and H3 only. |
| DNIVB–BAT mechanisms (including brainstem AP–NTS node) and biomarkers (D1a–D7) | Undemonstrated hypothesis | Direct and indirect evidence, technical feasibility of medullary 7T MRS, construct validity, and overinterpretation risks. |
| Safety and efficacy | Not evaluated | They must not be inferred from simulations, power, or formalization. |

## 3. Reviewer Charges by Specialty

### Clinical Medicine and Ethics

- Are the population, procedures, and measurements appropriate?
- Which risks are missing, especially in PEM and provoked procedures?
- Are exclusion, rescue, stopping, and incidental-findings rules sufficient?
- Which changes are mandatory before any pilot?

### Biostatistics

- Are the data-generating process, prevalence, AUC, and joint TOST calculation correct?
- What sample size do the calibration and discrimination criteria require?
- How should estimands, multiplicity, missing data, and intercurrent events be prespecified?
- How should degrees of freedom be derived and which power is defensible?

### Dynamical Systems and Identifiability

- Is the invariance argument valid under all its assumptions?
- Which global and sensitivity analyses are missing?
- Can the proposed observables identify dynamic couplings?
- Which measurement models and longitudinal data would be required?

### Bibliography and Methods

- Does the initial review omit key evidence or sources in other languages?
- Are the references and the limits of each citation correct?
- Which claims should be removed or reformulated?

### Formalization

- Is a custom algebraic interface appropriate instead of Mathlib?
- Which concrete instance and additional theorems would be required?
- Should Maurer-Bretz formalization be expanded before claiming general conservation?

### Patients

- Are burden, consent, and proposed outcomes acceptable and relevant?
- Which language is confusing or overly optimistic?
- Which protections and communication measures are missing?

## 4. Criteria for Closing the Review

- [ ] Independent clinical and ethics report received.
- [ ] Independent biostatistical report received.
- [ ] Dynamical systems and identifiability review received.
- [ ] Expanded bibliographic review completed and pending references resolved.
- [ ] Formalization review received.
- [ ] Patient comments received.
- [ ] High-severity problems resolved or documented with justification.
- [ ] New version with changes and a response to every comment.
- [ ] Ethics and regulatory approvals obtained before recruitment.

## 5. Comment Template

```text
Reviewer and role:
Independence and conflicts of interest:
Date and reviewed version:
File and line/section:
Severity (critical/high/medium/low):
Observed problem:
Supporting evidence:
Proposed change:
Does the change resolve the problem?:
```

## 6. Required Declaration

Reviewers must be able to write and publish their conclusions independently. This dossier must not be presented as evidence that they have participated, approved the protocol, or endorsed DNIVB.
