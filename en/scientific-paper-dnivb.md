# Unified DNIVB–BAT Framework in Chronic Dysautonomia: Research Draft, Critical Evidence Synthesis, and Reproducible Methodological Program

**Document type:** open research draft resulting from an internal drafting consensus and critical audit between AI agents (unifying the peripheral-systemic **DNIVB** hypothesis and the central-brainstem **NIB-BAT** hypothesis); it is **not** external peer review, a scientific society consensus, a clinical practice guideline, or biological/clinical certification.  
**Date of this revision:** December 18, 2026  
**Scope:** to formulate an integrated hypothesis and a reproducible methodological program for future testing. No participants have been recruited, no new clinical data have been collected, and no diagnosis or treatment is recommended from this text.

---

## Abstract

The **Neuro-Immuno-Vascular and Bioenergetic Decoupling (DNIVB)** and **Brainstem Allostatic Lock (NIB-BAT)** hypotheses offer complementary accounts of chronic dysautonomia persistence (postural orthostatic tachycardia syndrome [POTS], pediatric orthostatic dysregulation, and post-infectious dysautonomia with or without post-exertional malaise [PEM]). Whereas DNIVB specifies peripheral mechanisms (RAAS/preload axis, hereditary alpha-tryptasemia, skeletal-muscle $\text{Na}^+$/NCX ionic homeostasis, and small-fiber neuropathy) alongside a four-timescale dynamical system (**M3**), NIB-BAT contributes X-linked immunogenetic susceptibility and a central anatomical bottleneck in the **dorsolateral inferior medulla** (**Area Postrema–Nucleus Tractus Solitarii [AP–NTS] complex**). Reviewed human evidence justifies studying these candidate mechanisms, but remains heterogeneous and **does not demonstrate the proposed coupled causal network**.

In this unified synthesis (**DNIVB–BAT**), both frameworks are audited and integrated while filtering out invasive or unvalidated interventions and restoring the complete mathematical specification of the proposed study designs in direct correspondence with the repository's computational checks. Deterministic quadrature of the illustrative Gate 1 data-generating process yields prevalence **`0.407547`** and population AUC **`0.807137`**. Under Monte Carlo simulation ($N = 200$, $2,000$ replications, `seed = 20261218`), TOST calibration equivalence criteria pass marginally in **`84.1%`** (slope) and **`81.0%`** (CITL) of replicates, but **jointly in `68.35%`** (Monte Carlo standard error **`0.0104`**)—values conditional on the simulation model rather than clinical probabilities. Under illustrative baseline parameters, grid search on M3 locates three equilibria in $[0,1]^4$ (locally asymptotically stable zero and chronic equilibria and an intermediate saddle with one positive eigenvalue, without proof of global uniqueness), with local stability of the chronic equilibrium preserved across all 23 admissible cases out of 28 one-at-a-time perturbations.

**Conclusion:** The unified DNIVB–BAT framework connects central neuroanatomical and peripheral biophysical hypotheses within a falsifiable, computationally reproducible program whose potential clinical translation requires independent external review and an observational feasibility pilot prior to any interventional trial.

---

## 1. Conceptual DNIVB–BAT Integration and Reviewed Human Evidence

### 1.1. Unified Etiopathogenic Architecture (Hypothesis-Generating)

The DNIVB–BAT synthesis connects three hypothetical layers across both source manuscripts:

1. **Multi-scale permissive terrain (four candidate vulnerability axes):**
   - *X-chromosome immunogenetics and clinical sex gap:* Marked female predominance in POTS (80–90%) is accompanied in registry data by higher autonomic symptom burden and longer diagnostic delay (Seeley et al., 2025; COMPASS-31 $50.5 \pm 13.7$ in females vs. $42.4 \pm 16.4$ in males). In general autoimmune biology, **XIST** ribonucleoprotein complexes (Dou et al., 2024) and partial X-inactivation escape (*TLR7*, *IRAK1*) promote female-biased humoral autoimmunity, though their direct causal role in POTS remains an untested hypothesis.
   - *Connective-tissue biomechanics and venous capacitance:* Joint hypermobility (hEDS/HSD) increases splanchnic venous compliance and overlaps in clinical clustering studies with craniocervical instability and small-fiber neuropathy (referred to in recent phenotypic clustering proposals as *Neuro-EDS*).
   - *Genetic mast-cell threshold ($\text{H}\alpha\text{T}$):* Structural $\alpha/\beta$-tryptase copy-number variation across *TPSAB1/TPSB2* (Lyons, 2018; Valent et al., 2023), occurring even when basal tryptase is $\le 8\text{ ng/mL}$.
   - *Neurodevelopmental and circadian baseline autonomic reserve:* Elevated co-occurrence of sleep disorders (10.2%) and neurodevelopmental conditions (ASD/ADHD, 7.1%) documented in pediatric orthostatic dysregulation (Shinno et al., 2026; $n = 7,213$).
2. **Anatomical and molecular trigger convergence (Peripheral RAAS Gateway + Central AP–NTS Bottleneck):**
   - Peripherally, viral or inflammatory stressors may coexist with **Angiotensin II / ACE2 / Ang-(1-7)** imbalance and paradoxical renin-aldosterone suppression (Mustafa et al., 2011).
   - Centrally, incorporating the localization hypothesis of Blitshteyn (2025), heterogeneous triggers would converge upon the **dorsolateral inferior medulla**, where the **Area Postrema** (a circumventricular organ lacking an intact blood-brain barrier, accessible to systemic cytokines, mast-cell mediators, and circulating IgG), the **Nucleus Tractus Solitarii (NTS)** (primary recipient of baroreceptor and vagal C-fiber afferents), and vagal efferent nuclei (**DMV / Nucleus Ambiguus**) sit adjacent and vulnerable to vertebrobasilar perforator micro-hypoperfusion.
3. **Critical filter of elements excluded during unification:**
   - NIB-BAT's non-autonomous 1D scalar differential equation is discarded in favor of the 4D fast-slow **M3** system.
   - **Stellate ganglion block (SGB)** (an invasive cervical procedure lacking sham-controlled POTS RCTs and carrying an imprecise bibliographic attribution in the NIB-BAT draft), as well as diagnostic or therapeutic claims lacking standardized validation in POTS (**fibrinaloid microclots**, **SGLT2 inhibitors**, and **postbiotics**), are excluded from the core proposed program.
   - **Strict exclusion of programmed exercise and provoked head-up tilt testing in PEM/ME-CFS participants** is upheld, rejecting unstratified exercise or universal tilt endpoints.

### 1.2. Summary of Reviewed Evidence and Its Boundaries

The [initial structured bibliographic review](../docs/revision-bibliografica-inicial.md) documents search queries, consulted records, and access constraints; **it is not an exhaustive systematic review**.

| Source | Relevant finding | Main boundary for DNIVB–BAT |
|---|---|---|
| Sivakoti et al., *Am J Med* 2026 | International Delphi consensus (40 experts; 92.5–100% agreement) recognizing multi-mechanism dysautonomia and "non-POTS dysautonomia". | Expert consensus (indexed record identified, full text pending); does not validate a dynamical model. |
| Seeley et al., *Eur J Cardiovasc Nurs* 2025 | Australian POTS Registry: higher COMPASS-31 ($50.5$ vs. $42.4$) and longer diagnostic delay in females. | Observational registry; does not establish molecular mechanisms. |
| Dou et al., *Cell* 2024 | *Xist* RNP complexes promote female-biased autoimmunity in murine models and autoimmune cohorts. | Does not study POTS or dysautonomia directly; candidate extrapolation. |
| Blitshteyn, *Biomedicines* 2025 | Proposes neuroinflammation in the dorsolateral inferior medulla (AP–NTS) as a CNS localization for POTS and Long COVID. | Hypothesis/commentary article without prospective neuroimaging confirmation. |
| Aboseif et al., *CCJM* 2023 | POTS is heterogeneous; no causative antibody is established and immunotherapy is not recommended outside trials. | Narrative review. |
| Vernino et al., *iSTAND* 2024 | Pilot RCT ($n = 30$ treated): no significant COMPASS-31 difference between IVIG and albumin ($p = 0.629$). | Small single-center RCT; shows absence of demonstrated superiority, not equivalence. |
| argenx, June 2024 (`NCT05633407`) | Sponsor reported no clinically meaningful improvement with efgartigimod in PC-POTS and halted development. | Sponsor communication without an audited peer-reviewed primary paper here. |
| Hohberger et al., *eClinicalMedicine* 2025 vs. BLOC (`NCT05911009`) | In `reCOVer` (Phase IIa crossover, $n = 30$ GPCR-fAAb+ Post-COVID), rovunaptabin improved secondary fatigue scales, whereas the larger Phase 2 BLOC trial reported negative primary topline results in Nov 2024. | `reCOVer` is small, exploratory, in Post-COVID fatigue rather than POTS specifically, and based on secondary endpoints. |
| RECOVER-AUTONOMIC Ivabradine (`NCT06305780`) | Platform trial updates report standing HR reduction without overall symptomatic superiority over placebo. | Supports insufficiency of isolated sinus-node braking; full peer-reviewed primary paper pending audit. |
| Stavrakis et al., 2024 | Sham-controlled RCT ($12$ active taVNS / $14$ sham, 2 months): reduced postural tachycardia and inflammatory cytokines. | Small female-only proof of concept without clear COMPASS-31 improvement. |
| Joseph et al., *CHEST* 2022 | Single acute 60 mg pyridostigmine dose improved peak $\text{VO}_2$ and preload on iCPET in 45 ME/CFS patients. | Acute single-dose ME/CFS study; does not establish chronic POTS efficacy or PEM safety. |
| Mustafa et al., *Heart Rhythm* 2011 | Higher Ang II and lower estimated Ang-(1-7)/Ang II ratio in 38 POTS vs. 13 controls. | Small supine cohort; does not establish a closed causal loop. |
| Gibbons et al., *PLoS ONE* 2013 | 9/24 POTS classified as neuropathic; limited concordance between IENFD and sudomotor testing. | Small sample; supports measuring IENFD and QSART separately. |
| Petter et al., *J Transl Med* 2022 | Higher muscle $^{23}\text{Na}$ on MRI in 6 women with ME/CFS vs. 6 controls. | Minimal sample ($n = 12$); strictly preliminary evidence. |

---

## 2. Pillar I — Explanation: Unified 4D Illustrative Model (M3) and Proposed Falsification

### 2.1. Anatomical-Physiological Reinterpretation of M3 and Dynamical Reconciliation

Let $\mathbf{x}(t) = (x_1, x_2, x_3, x_4)^T$ be a dimensionless dysfunction vector with normalized acute exogenous trigger $T(t) \in [0, 1]$, exogenous orthostatic load $S(t) \ge 0$, and pharmacodynamic inputs $u_1(t), u_2(t), u_4(t) \ge 0$:

$$
\begin{aligned}
\tau_1 \frac{dx_1}{dt} &= c_{10} T(t) + w_{13} x_3 + w_{14} x_4 - (1 + u_1(t)) x_1 \\
\tau_2 \frac{dx_2}{dt} &= b_2 \frac{x_1^2}{K_2^2 + x_1^2} + w_{23} x_3 - (1 + u_2(t)) x_2 \\
\tau_3 \frac{dx_3}{dt} &= b_3 \frac{(x_1 + \eta S(t))^2}{K_3^2 + (x_1 + \eta S(t))^2} + w_{32} x_2 - x_3 \\
\tau_4 \frac{dx_4}{dt} &= c_{40} T(t) + b_4 \frac{x_2^2}{K_4^2 + x_2^2} - (1 + u_4(t)) x_4
\end{aligned}
$$

Within the unified DNIVB–BAT framework, the four state variables integrate the peripheral nodes and the central brainstem node:
* **$x_1(t)$ ($\tau_1 = 2\text{ days}$):** Venous preload deficit, RAAS/endothelial dysregulation, and orthostatic micro-hypoperfusion (NIB-BAT Node 3 / DNIVB Loop 1).
* **$x_2(t)$ ($\tau_2 = 14\text{ days}$):** **Neuroinflammatory lock of the brainstem AP–NTS complex** and consequent suppression of the efferent vagal cholinergic anti-inflammatory reflex via $\alpha_7\text{nAChR}$ (NIB-BAT Node 1 / DNIVB Loop 2).
* **$x_3(t)$ ($\tau_3 = 28\text{ days}$):** Cellular and microvascular bioenergetic stress—skeletal-muscle $\text{Na}^+_i$/reverse-NCX overload associated with PEM and mitochondrial hypoxia in unmyelinated fibers—(NIB-BAT metabolic Node 4 / DNIVB Loop 3).
* **$x_4(t)$ ($\tau_4 = 180\text{ days}$):** Slow structural small-fiber denervation (somatic IENFD and autonomic sudomotor/vasomotor QSART) and persistent humoral/mast-cell remodeling (NIB-BAT structural Nodes 2/4).

**Reconciling synchronization (NIB-BAT) with distinct timescales (DNIVB):** In a coupled 4D system such as M3, when initialized at the chronic attractor $\mathbf{x}^{(c)}$, isolated short-term damping of a single fast variable (e.g., $u_1 > 0$ alone while $w_{13} x_3 + w_{14} x_4$ remain elevated) fails to push the trajectory across the stable manifold of the saddle $\mathbf{x}^{(u)}$, capturing NIB-BAT's **overlapping synchronization** rationale without assuming clinical sequencing is proven. Simultaneously, $\tau_1 < \tau_2 < \tau_3 \ll \tau_4$ reflects why hemodynamic and vagal stabilization occur over days–weeks whereas axonal repair unfolds over months.

The baseline values ($\tau = [2, 14, 28, 180]$; $K_2 = K_3 = K_4 = 0.22$; $w_{13} = 0.50$, $w_{14} = 0.40$, $b_2 = 0.65$, $w_{23} = 0.30$, $b_3 = 0.55$, $w_{32} = 0.40$, $b_4 = 0.85$; $c_{10} = 0.10$, $c_{40} = 0.15$) are **illustrative assumptions fixed for simulation**, not parameters estimated from patient data.

### 2.2. Invariance, Exact Lean 4 Scope, Equilibria, and Local Sensitivity

Under non-negative parameters ($K_i > 0$) and the four convex constraints $c_{10}+w_{13}+w_{14} \le 1$, $b_2+w_{23} \le 1$, $b_3+w_{32} \le 1$, and $c_{40}+b_4 \le 1$, Nagumo's boundary subtangentiality condition holds across all eight faces of $[0, 1]^4$ (with weak inequality $\le 0$ and possible tangency on $x_1 = 1$, and strict $< 0$ on $x_2, x_3, x_4 = 1$ when $b_i > 0$).

* **Formal scope of Lean 4:** [`lean/DnivbLemmas.lean`](../lean/DnivbLemmas.lean) machine-checks (with zero `sorry` and zero custom axioms) those eight boundary inequalities, the $2 \times 2$ factorial algebraic identities, and post-$H_3$ weight conservation **parametrically** over a custom `OrderedFieldInterface`. It imports no Mathlib, defines no concrete instances for $\mathbb{R}$ or $\mathbb{Q}$, and does not formalize Maurer-Bretz rejection for an arbitrary node.
* **Numerical equilibria and local sensitivity ([`code/gate1_calibration_mc.py`](../code/gate1_calibration_mc.py) and [`code/m3_sensitivity.py`](../code/m3_sensitivity.py)):** At $T = S = u = 0$, a $10,000$-step grid search (guarded against exact-node double counting) locates three fixed points in $[0,1]^4$:
  - $\mathbf{x}^{(0)} = (0, 0, 0, 0)$: locally asymptotically stable (eigenvalues `[-0.00556, -0.02857, -0.07857, -0.50000]`).
  - $\mathbf{x}^{(u)} = (0.0610,\; 0.0661,\; 0.0657,\; 0.0704)$: unstable saddle with 1 positive and 3 negative eigenvalues (`[+0.01289, -0.01631, -0.08978, -0.51949]`).
  - $\mathbf{x}^{(c)} = (0.7417,\; 0.8512,\; 0.8460,\; 0.7968)$: locally asymptotically stable (`[-0.00549, -0.02550, -0.07976, -0.50194]`).
  In one-at-a-time sensitivity ($\times 0.8$ and $\times 1.2$ across 14 parameters = 28 cases), 23 cases satisfy capacity constraints, 5 violate them, 15 shift $x_1^*$, and none of the 23 admissible cases renders the chronic equilibrium unstable. This does not prove global root uniqueness, global robustness, or physiological validity.
* **Competitor models and pending experiments:** M0 (1D linear), M1a (strictly linear 4D without hysteresis), M1b (non-cooperative 4D Michaelis-Menten $n = 1$), and M2 (autonomous bistable 1D) serve as conceptual comparators; post-pulse transitions (S1), 2D bifurcation maps (S2), and synthetic practical identifiability (S3) remain **proposed, unexecuted analyses**.

### 2.3. Proposed Loop-Level Empirical Testing Matrix (With Identifiability Caveats)

As candidate operational tests for future studies—explicitly noting that **cross-sectional correlations do not by themselves identify dynamic couplings $w_{ij}$** and that **illustrative TOST margins require metrological justification and multiplicity control** in a final SAP—the following mapping is proposed:

| Unified Loop / Node | M3 State | Candidate Observable | Illustrative TOST Margin (90% CI) Ruling Out Relevant Association | Analyses Labeled **Exploratory** |
|---|---|---|---|---|
| **Loop 1 (Preload / Microperfusion)** | $x_1$ ($w_{14}, w_{13}$) | $y_1$: baseline $\Delta\text{HR}_{\text{ortho}}$; $y_4$: IENFD/QSART deficit; $y_3$: resting $^{23}\text{Na}$-MRI | Partial correlation $(y_4, y_1)$ 90% CI within $[-0.20,\; +0.20]$ or $(y_3, y_1)$ within $[-0.30,\; +0.30]$. | Ang-(1-7)/Ang II vs. 24-h natriuresis; pyridostigmine response (pleiotropic ganglionic cholinergic agent, not selective for preload). |
| **Loop 2 (Brainstem AP–NTS Lock / Vagal Brake)** | $x_2$ ($u_2, w_{32}$) | $y_2$: vagal-inflammatory index ($\log\text{IL-6}/\text{TNF-}\alpha$ and spontaneous RMSSD $\ge 4$ h post-session); **7T MRS in AP–NTS** | Week 16 taVNS vs. sham effect on $y_2$ within $[-0.25\text{ SD},\; +0.25\text{ SD}]$; or on DSQ-PEM within $[-0.20\text{ SD},\; +0.20\text{ SD}]$ given target engagement ($\Delta y_2 \le -0.35\text{ SD}$). | Correlation of glial metabolites on **7T MRS of the dorsolateral medulla (AP–NTS)** with COMPASS-31 and RMSSD (NIB-BAT Prediction 1). |
| **Loop 3 (Muscular / Axonal Bioenergetics in PEM)** | $x_3$ | $y_3$: skeletal-muscle $^{23}\text{Na}$-MRI at **supine rest** and *ex vivo* myotube assay | Standardized POTS+PEM vs. control difference in resting $^{23}\text{Na}$-MRI within $[-0.45\text{ SD},\; +0.45\text{ SD}]$ **and** *ex vivo* within $[-0.35\text{ SD},\; +0.35\text{ SD}]$. | Post-tilt $^{23}\text{Na}$-MRI provocation (restricted exclusively to PEM-negative participants and healthy controls). |
| **Loop 4 (Cerebrovascular Hemodynamics)** | Coupled output $y_{\text{CBF}} = h(x_1, x_2)$ *(no standalone $x_5$ ODE)* | Orthostatic MCA $\Delta\text{CBFv}\%$ by TCD adjusted for continuous $\text{EtCO}_2$ and MAP | Adjusted $\Delta\text{CBFv}\%$ difference between presence and absence of acute orthostatic cognitive dysfunction within $[-4.0\%,\; +4.0\%]$. | Exploratory longitudinal mediation of Stage 2 symptom change via $\Delta\text{CBFv}\%$. |

---

## 3. Pillar II — Detection: Candidate Measurements and Proposed Validation

### 3.1. Seven Core Candidate Domains + Exploratory Brainstem Substudy

None of the following measurements is currently a validated diagnostic biomarker for treatment allocation in POTS; they are formulated as **disaggregated candidate domains**:

1. **D1a — Somatic intraepidermal nerve fibers (IENFD):** Distal punch biopsy; requires age-/sex-normative cutoffs and biopsy error control.
2. **D1b — Autonomic sudomotor function (QSART):** Complementary to and **not interchangeable** with D1a (Gibbons et al., 2013).
3. **D2 — Experimental anti-GPCR IgG activity:** Live-cell bioassay using purified IgG; clinical specificity and interlaboratory reproducibility remain unestablished (Aboseif et al., 2023).
4. **D3 — Peptidergic Ang-(1-7)/Ang II ratio (LC-MS/MS with immediate protease inhibition):** Estimates functional RAAS/ACE2 peptide balance rather than direct soluble ACE2 concentration.
5. **D4 — *TPSAB1/TPSB2* multiplex ddPCR genotyping:** Controlled estimation of $\alpha$ and $\beta$ copy numbers without requiring basal tryptase $> 8\text{ ng/mL}$ (Lyons, 2018; Valent et al., 2023), recording tryptase and *KIT* D816V as covariates; universal screening yield in POTS is unknown.
6. **D5 — Orthostatic cerebrovascular velocity ($\Delta\text{CBFv}\%$ via TCD):** Requires simultaneous $\text{EtCO}_2$ and blood-pressure adjustment; measures linear MCA velocity rather than volumetric flow.
7. **D6 — Tissue muscle sodium (3T $^{23}\text{Na}$-MRI at supine rest):** Preliminary evidence ($n = 12$ in Petter et al., 2022); requires external phantoms and resting acquisition.
8. **D7 — Brainstem spectroscopic neuroimaging (Exploratory NIB-BAT Substudy):** **High-field 7T magnetic resonance spectroscopy (7T MRS)** targeting the dorsolateral inferior medulla (AP–NTS complex; myo-inositol/creatine and choline/creatine ratios as non-invasive glial proxies). 7T MRS is favored over TSPO-PET to avoid ionizing radiation and confounding by the `rs6971` binding-affinity polymorphism.

### 3.2. Proposed Stage 0 (Blinded Analytical Validation) and Stage 1 (External Calibration)

* **Proposed Stage 0 ($N = 160$ blinded samples: $60$ POTS, $50$ healthy controls, $50$ differential-diagnosis controls + $40$ interlaboratory split aliquots):** Experimental assays (particularly D2) should demonstrate inter-assay $\text{CV} < 15\%$, interlaboratory $\text{ICC} \ge 0.80$, and specificity evaluated **separately** in healthy and differential-diagnosis controls. The illustrative threshold of **$\ge 48/50$ negatives ($96.0\%$)** corresponds to a **95% Wilson interval of `[0.865399, 0.988961]`** ($47/50$ gives lower bound `0.837829`; note that Wilson is an improved asymptotic score interval, not an "exact" Clopper-Pearson interval). Failure in either control group classifies D2 as *"not validated for this program"*.
* **Numerical illustration of Stage 1 and joint TOST probability ([`code/dgp_metrics.py`](../code/dgp_metrics.py) and [`code/gate1_calibration_mc.py`](../code/gate1_calibration_mc.py)):**
  - Under the simulated data-generating process $X \sim \mathcal{N}(-0.52,\; 1.45^2)$, $p = \operatorname{expit}(X)$, $Y \sim \text{Bernoulli}(p)$, deterministic Simpson quadrature yields **prevalence = `0.407547`** and **population AUC = `0.807137`**.
  - At $N_{\text{ext}} = 200$ across $2,000$ replications (`seed = 20261218`), TOST equivalence checks (one-sided $\alpha = 0.05 \iff$ 90% Wald CI inside $[0.50,\; 1.50]$ for slope and $[-0.50,\; +0.50]$ for CITL) pass marginally in **`84.1%`** ($\overline{\text{SE}} = 0.1631$, mean slope `1.0325`) and **`81.0%`** ($\overline{\text{SE}} = 0.1696$, mean CITL `-0.0044`), but **jointly in `68.35%` ($\text{MCSE} = 0.0104$)**.
  - Accordingly, any actual external validation study must compute sample size per Riley et al. (2021) targeting adequate **joint probability** across discrimination and calibration criteria, while analyzing **IENFD, QSART, and $\Delta\text{CBFv}\%$ separately** rather than relying solely on a heterogeneous composite endpoint.

---

## 4. Pillar III — Proposed Solution: Trial Architecture Gated on Pilot and External Review

> **Mandatory prerequisite:** None of the interventional trials outlined below should be initiated directly. They require prior: (1) independent external review by clinical specialists, ethics/regulatory bodies (EU CTIS 536/2014 / EU MDR 2017/745), biostatisticians, and patient representatives; and (2) successful completion of the **observational feasibility pilot** in [`docs/pilot-protocol-draft.md`](../docs/pilot-protocol-draft.md).

### 4.1. Proposed PEM / ME-CFS Safeguards and Respiratory Unconfounding of taVNS

1. **Protection against delayed PEM:** Baseline stratification via DSQ-PEM and IOM/NICE NG206 criteria; **absolute exclusion of PEM+ participants from provoked head-up tilt testing and programmed exercise** throughout the trials; delayed post-visit monitoring at 24 h, 48 h, 72 h, and Day 7; independent DSMB oversight; and individualized physician-prescribed rescue care (never automatic IV saline).
2. **Unconfounded integration of NIB-BAT brainstem gating:** NIB-BAT proposed pairing taVNS with $0.1\text{ Hz}$ slow breathing, which confounds electrical vagal neuromodulation with respiratory mechanical/hypocapnic shifts if applied asymmetrically. To preserve NTS gating physiology without factorial confounding, sessions across **all four cells** use **unpaced spontaneous normocapnic breathing** (allowing passive expiratory-phase pulse triggering—*expiratory-gated taVNS*—identically in active *cymba conchae* and active electrical earlobe sham without altering breathing rate).

### 4.2. Proposed Formal Specification for Stage 2 — Phase 2A ($2 \times 2$ Factorial, Directional Synergy, and Maurer-Bretz Graph)

As a candidate design testing overlapping modulation of peripheral cholinergic transmission (**Factor A:** pyridostigmine vs. placebo on stable background support) and central vagal afferents (**Factor B:** active *cymba conchae* taVNS vs. active earlobe sham) over 16 weeks (illustrative $N = 280 \to n_{\text{eff}} = 59$/cell, $N_{\text{eff}} = 236$ at 15% attrition):

* **Factorial parameterization and Lean-checked identities:** Let $\Delta Y = Y_{W16} - Y_{W0}$ on COMPASS-31 (0–100, where **$\Delta Y < 0$ denotes improvement**; co-anchored individually with PGIC given the lack of a published COMPASS-31 MCID). With simple effects $\delta_{A0} = \mu_{A0} - \mu_{00}$ and $\delta_{0B} = \mu_{0B} - \mu_{00}$, marginal main effects $\theta_A = \frac{1}{2}[(\mu_{A0}-\mu_{00}) + (\mu_{AB}-\mu_{0B})]$ and $\theta_B = \frac{1}{2}[(\mu_{0B}-\mu_{00}) + (\mu_{AB}-\mu_{A0})]$, and interaction:

$$
\theta_{\text{int}} = (\mu_{AB} - \mu_{A0}) - (\mu_{0B} - \mu_{00}) = (\mu_{AB} - \mu_{00}) - (\delta_{A0} + \delta_{0B})
$$

  When both monotherapy simple effects vanish ($\delta_{A0} = \delta_{0B} = 0$) and the combination improves by $\delta = \mu_{AB} - \mu_{00} < 0$, marginal main effects equal $\theta_A = \theta_B = \delta/2 \ne 0$ and $\theta_{\text{int}} = \delta$ (`factorial_null_monotherapies` in Lean). **Therapeutic synergy would be declared only if $H_3: \theta_{\text{int}} = 0$ is rejected in the direction $\hat{\theta}_{\text{int}} < 0$ alongside net superiority $\hat{\mu}_{AB} - \hat{\mu}_{00} < 0$** (`factorial_synergy_superadditivity`); rejection with $\hat{\theta}_{\text{int}} > 0$ denotes subadditivity or antagonism.

* **Closed Maurer-Bretz multiplicity graph (two-sided $\alpha_{\text{global}} = 0.05$; Bretz et al., 2009):** Hypotheses $H_1$ ($\theta_A = 0$), $H_2$ ($\theta_B = 0$), **$H_3$ ($\theta_{\text{int}} = 0$, inside the primary family)**, $H_4$ ($\mu_{AB} - \mu_{00} = 0$ on COMPASS-31), and $H_5$ ($\text{EtCO}_2$/MAP-adjusted $\Delta\text{CBFv}\%$ in $AB$ vs. $00$), with initial weights $\mathbf{w}^{(0)} = (0.25,\; 0.25,\; 0.50,\; 0,\; 0) \implies \boldsymbol{\alpha}^{(0)} = (0.0125,\; 0.0125,\; 0.0250,\; 0,\; 0)$ and transition matrix:

$$
\mathbf{G}^{(0)} = \begin{pmatrix}
0 & 0.50 & 0.25 & 0.25 & 0 \\
0.50 & 0 & 0.25 & 0.25 & 0 \\
0.25 & 0.25 & 0 & 0.50 & 0 \\
0 & 0 & 0.50 & 0 & 0.50 \\
0 & 0 & 0.50 & 0.50 & 0
\end{pmatrix}
$$

  *(Rejecting $H_3$ updates remaining weights to $(3/8,\; 3/8,\; 1/4,\; 0)$, summing to $1$, as checked by `maurer_bretz_stage2_H3_update_exact` in Lean).*

* **Normal power approximations reproduced in [`code/statistical_checks.py`](../code/statistical_checks.py)** (assuming $\sigma_{\text{res}} = 11.20$; closed-form approximations that do not replace full MMRM simulation under dropout and intercurrent events):
  - $H_1, H_2$ ($\alpha = 0.0125$, $\text{SE} = 1.458$): **`94.71%`** for $|\theta| = 6.0$ and **`97.50%`** for $|\theta| = 6.5$.
  - $H_3$ ($\alpha_3 = 0.0250$, $\text{SE} = 2.916$): **`80.09%`** for $|\theta_{\text{int}}| = 9.0$ and **`88.26%`** for $|\theta_{\text{int}}| = 10.0$.
  - $H_4$ ($AB$ vs. $00$, conditional on recycling $\alpha_4 = 0.0125$, $\text{SE} = 2.0621$, $|\Delta| = 9.0$): **`96.90%`**.

### 4.3. Proposed Formal Specification for Phase 2B (Randomized Withdrawal and IPW/IPCW Dynamic Regimes)

To assess post-treatment clinical durability across Weeks 17–28 (without equating persistence to proof of mathematical bistability): non-responders ($R_{16} = 0$) and double-placebo responders ($A_1 = 00$) remain on their blinded assignment (probability $= 1$), while co-anchored active-arm responders ($\Delta\text{COMPASS-31} \le -10$ and $\text{PGIC} \le 2$) are blindly re-randomized 1:1 to **Active Continuation ($C$)** or **Blinded Withdrawal to placebo+sham ($W$)** ($\pi_z = 0.50$), with open-label rescue within $< 48$ h upon relapse (counted as failure under the binary composite estimand).

Candidate IPW/IPCW weights (Lunceford et al., 2002) comparing dynamic regimes $d_W$ (withdraw if responder) and $d_C$ (continue if responder) on cell $AB$ against $d_{00}$ (continuous double-placebo), with modeled uncensored probability $\hat{K}_i$, are:

$$
W_i(d_W) = \frac{1 - C_{28,i}}{\hat{K}_i}\left[(1 - R_{16,i}) + R_{16,i}\,\frac{\mathbb{I}(A_{2,i} = W)}{\hat{\pi}_W(AB, \text{PEM}_i)}\right], \qquad W_i(d_C) = \frac{1 - C_{28,i}}{\hat{K}_i}\left[(1 - R_{16,i}) + R_{16,i}\,\frac{\mathbb{I}(A_{2,i} = C)}{\hat{\pi}_C(AB, \text{PEM}_i)}\right]
$$

Asymptotic consistency depends on positivity, protocol adherence, absence of unmeasured informative censoring (longitudinal MAR), and correct specification of $\hat{K}_i$. For conditional $C$ vs. $W$ (two proportions $0.80$ vs. $0.45$, $\alpha = 0.05$), [`code/statistical_checks.py`](../code/statistical_checks.py) reproduces approximate normal power of **`91.40%`** at $40$/group and **`63.68%`** at $20$/group.

### 4.4. Proposed Specification for Stage 3 (Stratified 9-Month SCIG)

Proposed strictly for patients refractory after 16 documented weeks of $AB$ support who exhibit **objective peripheral neuropathy (IENFD $< \text{P5}$ and/or abnormal QSART) plus autoimmunity documented by clinical laboratory testing** (Cohort 1A-AI; any subgroup defined solely by experimental GPCR-fAAbs would require a separate pilot if validated in Stage 0). At $N = 84$ ($N_{\text{eff}} = 70$, $35$/arm, $\sigma_{\text{res}} = 11.5$, $\text{SE} = 2.7490$), [`code/statistical_checks.py`](../code/statistical_checks.py) reproduces non-central $t$ power of **`81.74%`** ($\Delta = 8.0$) and **`86.09%`** ($\Delta = 8.5$) at $63$ degrees of freedom (or **`81.83%`** and **`86.17%`** at $68$ degrees of freedom); the exact linear model consuming stratification degrees of freedom (`Source × Neuropathy Pattern × PEM`) and sparse-stratum pooling rules must be prespecified in the final SAP. Under FDA/DailyMed SCIG labeling, the *boxed warning* pertains specifically to **thrombosis**, whereas aseptic meningitis, hemolysis, and renal dysfunction appear under Warnings and Precautions.

---

## 5. Computational and Formal Reproducibility

```bash
python3 code/gate1_calibration_mc.py
python3 code/dgp_metrics.py
python3 code/statistical_checks.py
python3 code/m3_sensitivity.py
bash code/verify.sh
```

`bash code/verify.sh` runs **18 regression unit tests**, diffs all four numerical outputs against `code/expected-*.txt`, compiles `lean/DnivbLemmas.lean` with `-DwarningAsError=true`, rejects `axiom`/`constant`/`admit` declarations, and checks axiom dependencies for all 16 theorems against `lean/expected-axioms.txt`. See [`docs/revision-estadistica-modelo.md`](../docs/revision-estadistica-modelo.md) and [`docs/revision-bibliografica-inicial.md`](../docs/revision-bibliografica-inicial.md).

---

## 6. Limitations

- Open draft generated and audited internally between AI agents, **without external peer review**.
- Initial structured rather than systematic bibliographic review; several full texts were restricted.
- Complete absence of patient data, empirical M3 parameter estimation, and clinically validated biomarkers.
- M3 equilibria located via 1D grid sign changes and local one-at-a-time sensitivity only; experiments S1–S3 are proposed rather than executed.
- Cross-sectional correlations do not identify dynamic couplings $w_{ij}$; TOST margins, joint external-validation assurance, and stratified degrees of freedom require definitive justification in an external SAP.
- Parametric Lean 4 scope over `OrderedFieldInterface` (no $\mathbb{R}$ or $\mathbb{Q}$ instance) and Maurer-Bretz conservation formalized only for $H_3$ rejection.
- Clinical safety, tolerability, chronic dosing, and efficacy remain unevaluated.

---

## 7. References and Audit Status

1. Sivakoti K, Cortez MM, Fedorowski A, et al. *Postural orthostatic tachycardia syndrome (POTS) and dysautonomia: International multidisciplinary expert consensus*. Am J Med. 2026. [DOI `10.1016/j.amjmed.2026.08.012`](https://doi.org/10.1016/j.amjmed.2026.08.012) / PMID `42665152`. Indexed record identified; full text pending.
2. Seeley MC, Wilson G, Ong E, et al. *Biological sex-dependent differences in postural orthostatic tachycardia syndrome*. Eur J Cardiovasc Nurs. 2025;24(5):762–771. [DOI `10.1093/eurjcn/zvaf048`](https://doi.org/10.1093/eurjcn/zvaf048) / PMID `40138180`. Record and abstract identified.
3. Dou DR, Zhao Y, Belk JA, et al. *Xist ribonucleoproteins promote female sex-biased autoimmunity*. Cell. 2024;187(3):733–749.e16. [DOI `10.1016/j.cell.2023.12.037`](https://doi.org/10.1016/j.cell.2023.12.037) / PMID `38306984`. Mechanistic autoimmunity study; extrapolation to POTS is hypothetical.
4. Blitshteyn S. *Neuroinflammation at the Dorsolateral Inferior Medulla: A Possible Central Nervous System Localization for POTS and Long COVID*. Biomedicines. 2025;13(1):166. [DOI `10.3390/biomedicines13010166`](https://doi.org/10.3390/biomedicines13010166) / PMID `39857750` / [PMC11763110](https://pmc.ncbi.nlm.nih.gov/articles/PMC11763110/). Hypothesis/commentary article.
5. Aboseif A, et al. *Autoimmunity and postural orthostatic tachycardia syndrome: Implications in diagnosis and management*. Cleve Clin J Med. 2023;90(7):439–447. [Full text](https://www.ccjm.org/content/90/7/439). Narrative review consulted.
6. Vernino S, et al. *Randomized controlled trial of intravenous immunoglobulin for autoimmune POTS (iSTAND)*. Clin Auton Res. 2024;34:153–163. [DOI `10.1007/s10286-024-01020-9`](https://doi.org/10.1007/s10286-024-01020-9) / PMID `38311655`. Primary abstract consulted.
7. argenx. *PC-POTS Update* (`NCT05633407`), June 17, 2024. [Sponsor communication](https://us.argenx.com/news/2024/argenx-unveil-its-vision-2030-taking-breakthrough-science-50000-patients-during-its-upcoming). Not a peer-reviewed publication.
8. Hohberger B, et al. *Safety, tolerability and clinical effects of rovunaptabin, also known as BC007 on fatigue and quality of life in patients with Post-COVID syndrome (reCOVer): a prospective, exploratory, placebo-controlled, double-blind, randomised phase IIa clinical trial*. eClinicalMedicine. 2025. [DOI `10.1016/j.eclinm.2025.103358`](https://doi.org/10.1016/j.eclinm.2025.103358) (contrasted with the negative topline Phase 2 BLOC announcement `NCT05911009` in November 2024). Exploratory Post-COVID trial; full text pending exhaustive audit.
9. NIH RECOVER-AUTONOMIC Platform (`NCT06305780` / `NCT06305793`). Post-COVID POTS platform registries (IVIG and ivabradine appendices). [ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT06305780). Full primary publication pending.
10. Stavrakis S, et al. *Noninvasive Vagus Nerve Stimulation in Postural Tachycardia Syndrome*. JACC Clin Electrophysiol. 2024;10(2):346–355. [PMC10932945](https://pmc.ncbi.nlm.nih.gov/articles/PMC10932945/) / PMID `37999672`. Full text consulted.
11. `NCT06996314`. Factorial protocol of taVNS and slow-paced breathing in POTS. [ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT06996314). Registry without audited results.
12. Joseph P, et al. *Neurovascular Dysregulation and Acute Exercise Intolerance in ME/CFS*. CHEST. 2022;162(5):1116–1126. [PMID `35526605`](https://pubmed.ncbi.nlm.nih.gov/35526605/). Indexed abstract; full text pending.
13. Mustafa HI, et al. *Abnormalities of Angiotensin Regulation in Postural Tachycardia Syndrome*. Heart Rhythm. 2011;8(3):422–428. [PMC3050076](https://pmc.ncbi.nlm.nih.gov/articles/PMC3050076/) / DOI `10.1016/j.hrthm.2010.11.009` / PMID `21266211`. Full text consulted.
14. Lyons JJ. *Hereditary alpha tryptasemia: genotyping and associated clinical features*. Immunol Allergy Clin North Am. 2018;38(3):483–495. [PMC6411063](https://pmc.ncbi.nlm.nih.gov/articles/PMC6411063/).
15. Valent P, et al. *The Normal Range of Baseline Tryptase Should Be 1 to 15 ng/mL and Covers Healthy Individuals With HαT*. J Allergy Clin Immunol Pract. 2023;11(10):3010–3020. [PMC11869997](https://pmc.ncbi.nlm.nih.gov/articles/PMC11869997/).
16. Gibbons CH, Bonyhay I, Benson A, Wang N, Freeman R. *Structural and Functional Small Fiber Abnormalities in the Neuropathic Postural Tachycardia Syndrome*. PLoS ONE. 2013;8(12):e84716. [DOI `10.1371/journal.pone.0084716`](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0084716).
17. Petter E, Scheibenbogen C, Linz P, et al. *Muscle sodium content in patients with Myalgic Encephalomyelitis/Chronic Fatigue Syndrome*. J Transl Med. 2022;20:580. [DOI `10.1186/s12967-022-03616-z`](https://doi.org/10.1186/s12967-022-03616-z). Abstract identified; full text pending.
18. Chung TH, Raj SR. *Postural Orthostatic Tachycardia Syndrome (POTS): A Review*. JAMA. 2026;336(13):1149–1164. [PMID `42635998`](https://pubmed.ncbi.nlm.nih.gov/42635998/). Record identified; full text pending.
19. Shinno K, et al. *Clinical characteristics and healthcare utilization of orthostatic dysregulation in Japan*. BioPsychoSoc Med. 2026;20:16. [DOI `10.1186/s13030-026-00363-1`](https://doi.org/10.1186/s13030-026-00363-1) / PMID `42351284`. Abstract identified; full text pending.
20. Löhn M, Wirth KJ. *Potential pathophysiological role of TRPM3 in ME/CFS and the therapeutic effect of low-dose naltrexone*. J Transl Med. 2024;22:630. [PMID `38965646`](https://pubmed.ncbi.nlm.nih.gov/38965646/). Hypothesis article, not an RCT.
21. Riley RD, et al. *Minimum sample size for external validation of a clinical prediction model with a binary outcome*. Stat Med. 2021;40:4230–4251. [DOI `10.1002/sim.9025`](https://doi.org/10.1002/sim.9025).
22. Bretz F, Maurer W, Brannath W, Posch M. *A graphical approach to sequentially rejective multiple test procedures*. Stat Med. 2009;28:586–604. [DOI `10.1002/sim.3495`](https://doi.org/10.1002/sim.3495).
23. Lunceford JK, Davidian M, Tsiatis AA. *Estimation of Survival Distributions of Treatment Policies in Two-Stage Randomization Designs in Clinical Trials*. Biometrics. 2002;58:48–57. [DOI `10.1111/j.0006-341X.2002.00048.x`](https://doi.org/10.1111/j.0006-341X.2002.00048.x). Methodological reference.
24. FDA/DailyMed. Human subcutaneous immunoglobulin regulatory labels (e.g., [CUVITRU](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=9aad7ec9-6097-4805-8f1b-898bec35f218)). Final regulatory review must be product- and jurisdiction-specific.

---

## 8. Conclusion

The **DNIVB–BAT** unification integrates central neuroanatomical localization at the **Area Postrema–NTS** complex and permissive-terrain immunogenetics with peripheral vascular, mast-cell, bioenergetic, and small-fiber mechanisms inside a single reproducible 4D dynamical model (**M3**) and formalized biostatistical architecture. Its present value is an **audited, falsifiable hypothesis framework**, contingent on independent clinical and biostatistical review and an observational feasibility pilot prior to any human experimental application.
