# The DNIVB Hypothesis in Chronic Dysautonomia: Research Draft, Evidence, and Reproducible Program

**Document type:** open research draft resulting from an internal drafting consensus between AI agents A/B; it is not peer review, a scientific society consensus, a clinical guideline, or biological certification.
**Date of this revision:** December 18, 2026
**Scope:** to formulate a hypothesis and a testing program. No participants have been recruited and no new clinical data have been collected.

---

## Abstract

The Neuro-Immuno-Vascular and Bioenergetic Decoupling (DNIVB) hypothesis proposes that some cases of chronic dysautonomia could be maintained through interactions among hemodynamic, immuno-vagal, bioenergetic, and neuroinflammatory mechanisms. The evidence reviewed is heterogeneous and does not demonstrate that causal network.

This revision used an initial structured bibliographic review, expanded the numerical checks, and analyzed local sensitivity of the illustrative M3 model. The simulated data-generating process yields prevalence **0.407547** and AUC **0.807137**. Calibration TOST criteria are met marginally in **84.1%** of replicates for slope and **81.0%** for CITL, but both simultaneously in only **68.35%** (Monte Carlo standard error **0.0104**). These values are conditional on the simulation model, not clinical probabilities.

With baseline parameters, a grid finds three M3 equilibria: the zero and chronic equilibria are locally asymptotically stable and the intermediate equilibrium is a saddle. Sign-change search does not prove global uniqueness. Across 28 one-at-a-time perturbations, 23 satisfy the constraints, 5 violate them, 15 change the chronic equilibrium, and none makes that equilibrium unstable. This local result does not demonstrate global robustness or biological validity.

**Conclusion:** DNIVB may generate testable questions, but this draft does not support diagnosis, treatment, safety, or clinical efficacy.

## 1. What the Reviewed Evidence Shows

The [initial structured bibliographic review](../docs/revision-bibliografica-inicial.md) documents queries, sources, access limitations, and pending citations. It is not an exhaustive systematic review.

| Source | Relevant finding | Main limitation |
|---|---|---|
| Aboseif et al., CCJM 2023 | POTS is heterogeneous; no causative antibody has been identified and immunotherapy is not recommended outside studies. | Narrative review. |
| Vernino et al., iSTAND 2024 | 30 participants received treatment and 27 completed; COMPASS-31 did not differ between IVIG and albumin (p = 0.629). | Small single-center RCT; it does not demonstrate equivalence. |
| argenx communication, 2024 | The sponsor reported no clinically meaningful improvement with efgartigimod on MaPS or COMPASS-31 and stopped development in PC-POTS. | Sponsor communication without numerical effects or peer review on that page. |
| Stavrakis et al., 2024 | An RCT with 12 active taVNS and 14 sham participants improved postural tachycardia and biomarkers over two months. | Small proof of concept, all female, with no clear COMPASS-31 improvement. |
| Joseph et al., 2022 | A single acute pyridostigmine dose changed peak VO₂ and hemodynamic variables in 45 people with ME/CFS. | It does not evaluate chronic POTS, combination with taVNS, or safety in PEM; full text pending. |
| Mustafa et al., 2011 | Ang II was higher and estimated ACE2 lower in 38 POTS participants versus 13 controls. | Supine measurements and ACE2 estimated from a peptide ratio; small cohort. |
| Gibbons et al., 2013 | 9 of 24 POTS participants were classified as neuropathic; IENFD and QSART showed limited concordance. | Small cohort and specific definitions; not all POTS is neuropathic. |
| Petter et al., 2022 | Higher muscle sodium was reported in six women with ME/CFS versus six controls. | Minimal sample and full text pending; preliminary evidence. |

These sources justify studying candidate mechanisms. They do not validate the four DNIVB loops, a diagnostic anti-GPCR bioassay, ex vivo induction by IgG, or the proposed treatment combinations.

## 2. M3 as an Illustrative Mathematical Model

Let $\mathbf{x}(t)=(x_1,x_2,x_3,x_4)^T$ be a dimensionless dysfunction vector, with exogenous inputs $T(t)$ and $S(t)$ and pharmacodynamic inputs $u_i(t)$:

$$
\begin{aligned}
\tau_1 \dot{x}_1 &= c_{10}T+w_{13}x_3+w_{14}x_4-(1+u_1)x_1\\
\tau_2 \dot{x}_2 &= b_2\frac{x_1^2}{K_2^2+x_1^2}+w_{23}x_3-(1+u_2)x_2\\
\tau_3 \dot{x}_3 &= b_3\frac{(x_1+\eta S)^2}{K_3^2+(x_1+\eta S)^2}+w_{32}x_2-x_3\\
\tau_4 \dot{x}_4 &= c_{40}T+b_4\frac{x_2^2}{K_4^2+x_2^2}-(1+u_4)x_4
\end{aligned}
$$

The baseline values ($\tau=(2;14;28;180)$; $K_2=K_3=K_4=0.22$; $w_{13}=0.50$, $w_{14}=0.40$, $b_2=0.65$, $w_{23}=0.30$, $b_3=0.55$, $w_{32}=0.40$, and $b_4=0.85$) are **illustrative assumptions fixed for computation**, not parameters estimated from patients. The previous version called them "estimated"; that claim has been corrected.

### 2.1. Invariance and Lean Scope

Under non-negative parameters, $K_i>0$, and the constraints $c_{10}+w_{13}+w_{14}\le1$, $b_2+w_{23}\le1$, $b_3+w_{32}\le1$, and $c_{40}+b_4\le1$, the manuscript retains an analytical Nagumo subtangentiality argument for $[0,1]^4$. That argument depends on its regularity and input assumptions.

[`lean/DnivbLemmas.lean`](../lean/DnivbLemmas.lean) checks boundary inequalities and algebraic identities **parametrically** over a custom `OrderedFieldInterface`. It does not load Mathlib or provide instances for $\mathbb{R}$ or $\mathbb{Q}$; compilation therefore does not instantiate the theorems at real numbers. Maurer-Bretz weight conservation is formalized only for $H_3$ under specific assumptions, not for rejection of an arbitrary hypothesis.

### 2.2. Numerical Equilibria and Sensitivity

With $T=S=u=0$ and baseline parameters, [`code/gate1_calibration_mc.py`](../code/gate1_calibration_mc.py) finds:

| Equilibrium found | Local interpretation |
|---|---|
| $(0,0,0,0)$ | Locally asymptotically stable. |
| $(0.0610,0.0661,0.0657,0.0704)$ | Saddle with one positive eigenvalue. |
| $(0.7417,0.8512,0.8460,0.7968)$ | Locally asymptotically stable. |

These are roots located through sign changes on a grid; other roots, including tangent roots, may exist. Full eigenvalues are in [`code/expected-output.txt`](../code/expected-output.txt).

[`code/m3_sensitivity.py`](../code/m3_sensitivity.py) allows distinct $K_2,K_3,K_4$ and checks constraints before perturbation. In the one-at-a-time analysis with factors 0.8 and 1.2:

- 23 of 28 cases are admissible and 5 violate a capacity constraint.
- 15 change the chronic equilibrium location under the program's prespecified criterion.
- None of the 23 admissible cases makes the chronic equilibrium unstable according to the maximum real part of its eigenvalues.

This describes only the perturbations and grid used. It is not a global analysis, parameter estimation, or physiological evidence.

### 2.3. Comparators and Pending Experiments

M0, M1a, M1b, and M2 remain conceptual comparators. Post-pulse transitions, bifurcation diagrams, and the identifiability study over 236 trajectories are **proposed but not executed** in this repository. A future AICc/BIC advantage would indicate predictive fit under a measurement model, not mechanistic causality.

## 3. Detection: Candidate Measurements, Not Validated Biomarkers

| Domain | What it could measure | Limitation to prespecify |
|---|---|---|
| IENFD | Epidermal somatic nerve fibers | Normative threshold, biopsy technique, and measurement error. |
| QSART | Autonomic sudomotor function | It is not interchangeable with IENFD. |
| Anti-GPCR IgG | Experimental bioassay activity | Specificity, interlaboratory reproducibility, and clinical significance are unknown. |
| Ang-(1-7)/Ang II | RAAS peptides by LC-MS/MS | The ratio estimates ACE2 activity; it is not a direct soluble ACE2 measurement. |
| *TPSAB1/TPSB2* ddPCR | Copy number and HαT | Controlled estimation, not "exact copies"; universal screening yield is unknown. |
| $\Delta$CBFv | Middle cerebral artery velocity | It is not automatically volumetric flow; EtCO₂ and pressure adjustment are required. |
| $^{23}$Na-MRI | Tissue muscle sodium | Preliminary evidence; phantoms, rest, and compartment-specific analysis are essential. |

As a proposal, Stage 0 should validate each assay analytically in a blinded fashion before use. The 48/50 negative threshold corresponds to a 95% Wilson interval of `[0.865399, 0.988961]`; Wilson is not an "exact" interval.

For Stage 1, $N=200$ is used here only for numerical illustration. The actual sample size must be calculated from prevalence, classifier parameters, calibration and discrimination precision, and the joint probability of passing every criterion. The current simulation validates neither a classifier nor a composite endpoint. IENFD, QSART, and CBFv must be analyzed separately with their metrological limitations.

## 4. Interventions and Safety: Conditional Proposal

This document does not recommend pyridostigmine, taVNS, immunoglobulin, or any combination. The cited evidence does not establish chronic doses, synergy, durability, or safety in POTS/PEM.

Before any study involving people, the following are required:

1. Independent external review by clinicians, ethics and regulatory experts, biostatisticians, and patients.
2. A feasibility pilot before efficacy trials; see [`docs/pilot-protocol-draft.md`](../docs/pilot-protocol-draft.md).
3. Exclusion, monitoring, rescue, and stopping protocols decided by the responsible clinical and ethics teams.
4. An analysis plan prespecifying estimands, measurement models, multiplicity, missing data, intercurrent events, and sample size.

[`code/statistical_checks.py`](../code/statistical_checks.py) reproduces several power approximations from the previous draft and shows that the 63 degrees of freedom in Stage 3 need justification. These calculations do not validate the MMRM, multiplicity graph, dropout assumptions, or dynamic regimes.

## 5. Reproducibility

```bash
python3 code/gate1_calibration_mc.py
python3 code/dgp_metrics.py
python3 code/statistical_checks.py
python3 code/m3_sensitivity.py
bash code/verify.sh
```

Verification runs **17 tests**, compares four numerical outputs with their expected files, compiles Lean with warnings as errors, and compares sixteen axiom audits. See also the Spanish methodological reviews [`docs/revision-estadistica-modelo.md`](../docs/revision-estadistica-modelo.md) and [`docs/revision-bibliografica-inicial.md`](../docs/revision-bibliografica-inicial.md).

## 6. Limitations

- Internal consensus between AI agents, without external peer review.
- Initial rather than systematic bibliographic review; several full texts were inaccessible.
- No patient data, parameter fitting, or external validation.
- Illustrative model, non-exhaustive numerical roots, and local sensitivity only.
- Cross-sectional associations that do not identify dynamic couplings.
- TOST margins, composite endpoints, and sample sizes requiring justification.
- Parametric Lean scope and Maurer-Bretz formalization limited to H3.
- Unevaluated clinical safety and efficacy.

## 7. References and Audit Status

1. Aboseif A, et al. *Autoimmunity and postural orthostatic tachycardia syndrome: Implications in diagnosis and management*. CCJM 2023. [Full text](https://www.ccjm.org/content/90/7/439). Narrative review consulted.
2. Vernino S, et al. *Randomized controlled trial of intravenous immunoglobulin for autoimmune POTS (iSTAND)*. Clin Auton Res. 2024;34:153–163. [DOI](https://doi.org/10.1007/s10286-024-01020-9). Primary abstract consulted.
3. argenx. *PC-POTS Update*, June 17, 2024. [Sponsor communication](https://us.argenx.com/news/2024/argenx-unveil-its-vision-2030-taking-breakthrough-science-50000-patients-during-its-upcoming). Not a peer-reviewed publication.
4. Stavrakis S, et al. *Noninvasive Vagus Nerve Stimulation in Postural Tachycardia Syndrome*. JACC Clin Electrophysiol. 2024;10(2):346–355. [PMC10932945](https://pmc.ncbi.nlm.nih.gov/articles/PMC10932945/). Full text consulted.
5. NCT06996314. Factorial protocol of taVNS and slow breathing. [Registry](https://clinicaltrials.gov/study/NCT06996314). No audited results.
6. Joseph P, et al. *Neurovascular Dysregulation and Acute Exercise Intolerance in ME/CFS*. CHEST. 2022;162(5):1116–1126. [PMID 35526605](https://pubmed.ncbi.nlm.nih.gov/35526605/). Indexed abstract; full text pending.
7. Mustafa HI, et al. *Abnormalities of Angiotensin Regulation in Postural Tachycardia Syndrome*. Heart Rhythm. 2011;8(3):422–428. [PMC3050076](https://pmc.ncbi.nlm.nih.gov/articles/PMC3050076/). Corrected identifiers: DOI `10.1016/j.hrthm.2010.11.009`, PMID `21266211`.
8. Lyons JJ. *Hereditary alpha tryptasemia: genotyping and associated clinical features*. Immunol Allergy Clin North Am. 2018;38(3):483–495. [PMC6411063](https://pmc.ncbi.nlm.nih.gov/articles/PMC6411063/).
9. Valent P, et al. *The Normal Range of Baseline Tryptase Should Be 1 to 15 ng/mL and Covers Healthy Individuals With HαT*. J Allergy Clin Immunol Pract. 2023;11(10):3010–3020. [PMC11869997](https://pmc.ncbi.nlm.nih.gov/articles/PMC11869997/).
10. Gibbons CH, et al. *Structural and Functional Small Fiber Abnormalities in the Neuropathic Postural Tachycardia Syndrome*. PLoS ONE. 2013;8(12):e84716. [Full text](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0084716).
11. Petter et al. *Muscle sodium content in patients with ME/CFS*. J Transl Med. 2022;20:580. [DOI](https://doi.org/10.1186/s12967-022-03616-z). Identified abstract; full text pending.
12. Riley RD, et al. *Minimum sample size for external validation of a clinical prediction model with a binary outcome*. Stat Med. 2021;40:4230–4251. [DOI](https://doi.org/10.1002/sim.9025).
13. Bretz F, et al. *A graphical approach to sequentially rejective multiple test procedures*. Stat Med. 2009;28:586–604. [DOI](https://doi.org/10.1002/sim.3495).
14. Chung TH, Raj SR. *Postural Orthostatic Tachycardia Syndrome (POTS): A Review*. JAMA. 2026;336(13):1149–1164. [PMID 42635998](https://pubmed.ncbi.nlm.nih.gov/42635998/). Identified record; full text pending.
15. Shinno K, et al. *Clinical characteristics and healthcare utilization of orthostatic dysregulation in Japan*. BioPsychoSoc Med. 2026;20:16. [DOI](https://doi.org/10.1186/s13030-026-00363-1) / [PMID 42351284](https://pubmed.ncbi.nlm.nih.gov/42351284/). Identified abstract; full text pending.
16. Löhn M, Wirth KJ. *Potential pathophysiological role of TRPM3 in ME/CFS and the therapeutic effect of low-dose naltrexone*. J Transl Med. 2024;22:630. [PMID 38965646](https://pubmed.ncbi.nlm.nih.gov/38965646/). Hypothesis article, not an RCT.
17. Lunceford JK, Davidian M, Tsiatis AA. *Estimation of Survival Distributions of Treatment Policies in Two-Stage Randomization Designs in Clinical Trials*. Biometrics. 2002;58:48–57. [DOI](https://doi.org/10.1111/j.0006-341X.2002.00048.x). Methodological reference pending full audit.
18. FDA/DailyMed. Subcutaneous immunoglobulin labels, for example [CUVITRU](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=9aad7ec9-6097-4805-8f1b-898bec35f218). Review must be specific to the product and country.

## 8. Conclusion

The current value of this draft is to generate questions and check calculations, not to demonstrate a unified explanation of dysautonomia. The next useful stage is external review and a prespecified feasibility pilot; any clinical experimentation must go beyond this document and have independent approval and oversight.
