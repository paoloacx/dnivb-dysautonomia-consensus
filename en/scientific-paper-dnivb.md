# Scientific and Clinical Framework for the Explanation, Detection, and Treatment of Dysautonomia: Open Research Draft and Falsifiable Program for the DNIVB Hypothesis

**Document type:** Open Research Draft (output of an internal drafting consensus between two AI auditing agents A/B across four iterative review rounds; **not external peer review, not a scientific society consensus, and not a clinical guideline**)  
**Integrated disciplines:** Neuroimmunology, Autonomic Physiology, Vascular Biophysics, Mitochondrial Bioenergetics, Immunogenetics, Dynamical Systems, and Clinical Biostatistics  
**Date:** December 2026  
**Epistemic scope:** This document formulates a falsifiable, reproducible, and methodologically coherent scientific and clinical program derived from the critical audit of the *Neuro-Immuno-Vascular and Bioenergetic Decoupling (DNIVB) Hypothesis*. The empirical validity of the hypothesis and the clinical efficacy of the proposed interventions remain contingent upon the prespecified experimental outcomes.

---

## Abstract

Chronic dysautonomia —exemplified by postural orthostatic tachycardia syndrome (POTS) and orthostatic dysregulation (OD)— exhibits marked clinical heterogeneity and a lack of demonstrated superiority in recent randomized controlled trials targeting a single molecular node (e.g., the 13-week iSTAND trial of intravenous immunoglobulin or the 24-week Phase II trial of efgartigimod, statistically non-significant findings that do not imply equivalence to placebo). The DNIVB hypothesis proposes that this chronicity reflects multi-scale coupling across hemodynamic, immuno-vagal, bioenergetic, and neuroinflammatory feedback loops.

This work reformulates the DNIVB hypothesis into a falsifiable research program structured around three pillars: **(I) Explanation**, replacing the original scalar differential equation with a four-state fast-slow dynamical system (**M3**) with proven positive invariance in $[0, 1]^4$, verified fixed points, strictly linear (**M0**, **M1a**) and non-cooperative nonlinear (**M1b**) competitor models, and quantitative equivalence-based (TOST) falsification criteria for each loop; **(II) Detection**, disaggregating seven independent biological domains (separating somatic small-fiber neuropathy via IENFD from autonomic sudomotor dysfunction via QSART, establishing allele-specific $\alpha/\beta$ *TPSAB1/TPSB2* multiplex ddPCR genotyping without requiring elevated basal tryptase, requiring separate specificity thresholds in healthy and differential-diagnosis controls in Stage 0, and powering external validation at $N_{\text{ext}} = 200$ with TOST calibration equivalence in Stage 1); and **(III) Solution**, specifying an unconfounded $2 \times 2$ factorial randomized trial ($N = 280$, pyridostigmine $\times$ transcutaneous auricular vagus nerve stimulation [taVNS] without paced-breathing confounding) using a closed Maurer-Bretz graphical procedure that places the interaction term directly in the primary family with a directional synergy rule, followed by a double-blind randomized withdrawal phase with IPW/IPCW dynamic-regime estimands, a stratified 9-month trial of subcutaneous immunoglobulin (SCIG, $N = 84$) in neuropathic dysautonomia with autoimmunity documented by clinical laboratory testing (Cohort 1A-AI), and strict operational safeguards designed to minimize risk for patients with post-exertional malaise (PEM/ME-CFS) —with clinical safety pending empirical evaluation—, including exclusion from provoked head-up tilt testing and programmed exercise.

---

## 1. Introduction and Background

Dysautonomia research has historically alternated between compartmentalized clinical subtypes (hypovolemic, neuropathic, and hyperadrenergic) and therapeutic trials targeting isolated molecular pathways. Between 2024 and 2026, randomized controlled trials of single-target immunotherapy in POTS and post-viral dysautonomia —such as the pilot **iSTAND** trial (intravenous immunoglobulin vs. albumin at 13 weeks, Vernino et al., 2024) and the Phase II **efgartigimod** trial (FcRn antagonist, `NCT05633407`)— did not reach statistical significance against their comparators. Critically, a statistically non-significant result ($p > 0.05$) in a small-to-moderate superiority trial indicates **absence of demonstrated superiority** (consistent with limited power, endotypic heterogeneity, or modest effects within confidence intervals), and **never establishes statistical equivalence to placebo**.

The *Neuro-Immuno-Vascular and Bioenergetic Decoupling (DNIVB) Hypothesis* synthesizes epidemiological, immunogenetic, and physiological evidence (extracellular matrix laxity, hereditary alpha-tryptasemia, ACE2/Angiotensin II axis disruption, anti-GPCR autoantibodies, venous preload failure, loss of the cholinergic anti-inflammatory vagal reflex, skeletal muscle $\text{Na}^+/\text{K}^+$-ATPase/NCX dysfunction, and orthostatic cerebral hypoperfusion) under the premise that chronicity may be sustained by coupled feedback loops. Moving from theoretical synthesis to an actionable scientific program requires resolving structural vulnerabilities in its mathematical formulation, biomarker analytical validity, intervention unconfounding, and clinical safety for patients with post-exertional malaise (PEM) and myalgic encephalomyelitis/chronic fatigue syndrome (ME/CFS).

---

## 2. Pillar I — Explanation: Reproducible Dynamical Formalization and Loop-by-Loop Falsification

### 2.1. Limitation of the Scalar ODE and Positively Invariant 4D Formulation on $[0, 1]^4$

The original scalar DNIVB differential equation, $\frac{dD}{dt} = \alpha T(t) + \frac{\beta D^n}{K^n + D^n} - \gamma R(t) D$, is non-autonomous whenever the acute trigger $T(t)$ or restorative capacity $R(t)$ varies over time; consequently, fixed equilibria and the algebraic bistability condition exist only in the post-acute autonomous limit ($T \equiv 0$, $R \equiv R_0$). Furthermore, a 1D scalar ODE cannot separate distinct biological timescales (days to months) or map onto independent physiological observables.

To test multi-scale coupling quantitatively without causal overreach, we formulate the candidate nonlinear system **M3** over the dimensionless dysfunction state vector $\mathbf{x}(t) = (x_1, x_2, x_3, x_4)^T$, with normalized acute exogenous trigger $T(t) \in [0, 1]$, exogenous orthostatic load $S(t) \ge 0$, and pharmacodynamic inputs $u_1(t), u_2(t), u_4(t) \ge 0$:

$$
\begin{aligned}
\tau_1 \frac{dx_1}{dt} &= c_{10} T(t) + w_{13} x_3 + w_{14} x_4 - (1 + u_1(t)) x_1 \\
\tau_2 \frac{dx_2}{dt} &= b_2 \frac{x_1^2}{K_2^2 + x_1^2} + w_{23} x_3 - (1 + u_2(t)) x_2 \\
\tau_3 \frac{dx_3}{dt} &= b_3 \frac{(x_1 + \eta S(t))^2}{K_3^2 + (x_1 + \eta S(t))^2} + w_{32} x_2 - x_3 \\
\tau_4 \frac{dx_4}{dt} &= c_{40} T(t) + b_4 \frac{x_2^2}{K_4^2 + x_2^2} - (1 + u_4(t)) x_4
\end{aligned}
$$

**Positive invariance of $\Omega = [0, 1]^4$:** Under non-negative parameters ($K_i > 0$) and the four convex capacity constraints:

$$(1)\; c_{10} + w_{13} + w_{14} \le 1, \quad (2)\; b_2 + w_{23} \le 1, \quad (3)\; b_3 + w_{32} \le 1, \quad (4)\; c_{40} + b_4 \le 1,$$

the vector field is globally Lipschitz on $\Omega$. On each lower face $x_i = 0$ (with $x_j \in [0,1]$ for $j \ne i$), the decay term $-(1 + u_i)x_i$ vanishes and all remaining terms are $\ge 0$, giving $\dot{x}_i|_{x_i=0} \ge 0$. On the upper face $x_1 = 1$ (with $x_j \le 1$, $T(t) \le 1$, $u_1(t) \ge 0$), the weak inequality $\tau_1 \dot{x}_1|_{x_1=1} \le c_{10} + w_{13} + w_{14} - (1+u_1) \le 0$ holds (the field may be tangent to $x_1 = 1$ when constraint 1 is saturated and $T = x_3 = x_4 = 1$, $u_1 = 0$), whereas on $x_2 = 1$, $x_3 = 1$, and $x_4 = 1$, because $\frac{z^2}{K_i^2 + z^2} < 1$ for all $z \ge 0$, $\tau_i \dot{x}_i|_{x_i=1} < 0$ holds strictly. By **Nagumo's Subtangentiality Theorem**, every trajectory initialized in $\mathbf{x}(0) \in [0,1]^4$ remains in $[0,1]^4$ for all $t \ge 0$.

### 2.2. Parameter Table and Reference Equilibria

| Symbol | Physiological Meaning in M3 | Domain / Constraint | Baseline Value | Identifiability Status |
| :--- | :--- | :--- | :---: | :--- |
| $\tau_1, \tau_2, \tau_3, \tau_4$ | Timescales: hemodynamic, vagal/glial, bioenergetic, axonal | $\tau_1 < \tau_2 < \tau_3 \ll \tau_4$ (days) | $2,\; 14,\; 28,\; 180$ | Fixed via physiological priors |
| $K_2, K_3, K_4$ | Sigmoidal half-saturation constants | $(0.05,\; 0.80]$ | $0.22,\; 0.22,\; 0.22$ | Fixed (global sensitivity analysis) |
| $c_{10}, c_{40}$ | Direct gain of acute trigger $T(t)$ | $[0, 1]$ | $0.10,\; 0.15$ | Set to 0 in chronic phase ($T \equiv 0$) |
| $w_{13}, w_{14}$ | Bioenergetic $\to x_1$ and axonal $\to x_1$ couplings | $\ge 0;\; c_{10}+w_{13}+w_{14} \le 1$ | $0.50,\; 0.40$ | Estimated via Profile Likelihood |
| $b_2, w_{23}$ | $x_1 \to x_2$ activation and bioenergetic $\to x_2$ coupling | $\ge 0;\; b_2+w_{23} \le 1$ | $0.65,\; 0.30$ | $b_2$ estimated; $w_{23}$ profile-tested |
| $b_3, w_{32}, \eta$ | Hypoperfusion/load $S(t) \to x_3$ and $x_2 \to x_3$ coupling | $\ge 0;\; b_3+w_{32} \le 1$ | $0.55,\; 0.40,\; 0.35$ | $b_3, w_{32}$ estimated; $\eta = 0$ at rest |
| $b_4$ | Slow inflammatory coupling $x_2 \to x_4$ | $\ge 0;\; c_{40}+b_4 \le 1$ | $0.85$ | Estimated over 9-month follow-up (Stage 3) |
| $u_1, u_2, u_4$ | Pharmacodynamic inputs (pyridostigmine, taVNS, SCIG) | $\ge 0$ (0 under placebo/sham) | Calibrated in RCT | Estimated via active vs. control contrasts |

**Verified autonomous equilibria ($T = 0$, $S = 0$, $\mathbf{u} = \mathbf{0}$):** Under baseline parameters, M3 has exactly three fixed points in $[0, 1]^4$:
1. Healthy stable attractor: $\mathbf{x}^{(0)} = (0, 0, 0, 0)$.
2. Intermediate saddle point (one unstable direction): $\mathbf{x}^{(u)} = (0.0610,\; 0.0661,\; 0.0657,\; 0.0704)$.
3. Chronic stable attractor: $\mathbf{x}^{(c)} = (0.7417,\; 0.8512,\; 0.8460,\; 0.7968)$.

### 2.3. Competitor Models, *In Silico* Experiments, and M3-Derived Falsification Criteria

Model comparison evaluates M3 against four explicit parsimonious competitors:
* **M0 (1D linear scalar):** $\tau \dot{x} = c_0 T(t) - (1 + u(t)) x$.
* **M1a (Strictly linear 4D system):** $\mathbf{T}\dot{\mathbf{x}} = \mathbf{c}\,T(t) + (\mathbf{A} - \mathbf{I} - \operatorname{diag}(\mathbf{u}(t)))\mathbf{x}$, with constant matrix $\mathbf{A} \in \mathbb{R}_{\ge 0}^{4 \times 4}$ and spectral radius $\rho(\mathbf{A}) < 1$. It possesses a single globally exponentially stable equilibrium; all persistence after $T \to 0$ stems solely from the slow timescale $\tau_4 = 180$ days, without bistability or thresholds.
* **M1b (Monotone non-cooperative nonlinear 4D system, Michaelis-Menten $n = 1$):** Replaces $z^2/(K^2+z^2)$ with $z/(K+z)$; nonlinear yet concave, separating simple saturation from bistable cooperativity ($n = 2$).
* **M2 (Autonomous bistable 1D scalar ODE).**

Three *in silico* experiments precede empirical fitting: **(S1)** post-pulse transition ($T = 1$ for 14 days, then $T = 0$); **(S2)** 2D bifurcation diagram in $(u_1, u_2)$ over 16 weeks followed by withdrawal in Weeks 17–28; and **(S3)** synthetic practical identifiability (*Strike-Goldd* + *Profile Likelihood* across 236 noisy trajectories). Because $\tau_i$ and $K_i$ are fixed by priors and unidentifiable couplings are zeroed, an AICc/BIC advantage supports **superior phenomenological predictive fit**, not mechanistic causality or mandatory therapeutic sequencing (which would require a SMART $A \to B$ vs. $B \to A$ trial).

Each loop is subjected to formal M3-derived falsification via two one-sided equivalence tests (TOST, one-sided $\alpha = 0.05 \iff$ two-sided 90% CI wholly inside the equivalence margin):

| Component | M3 State & Parameter | Mapped Physiological Observable | Necessary M3 Prediction | TOST Equivalence Margin (90% CI) Refuting the M3 Parameter | Separate Analyses Labeled **Exploratory** |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Loop 1 ($x_1$ equation)** | Chronic $x_1^*$ sustained by $w_{13} x_3^* + w_{14} x_4^*$ | $y_1$: normalized baseline $\Delta\text{HR}_{\text{ortho}}$; $y_4$: axonal deficit ($1 - \text{IENFD}_{\text{norm}}$ / QSART); $y_3$: resting $^{23}\text{Na}$-MRI | If $w_{14} > 0$ or $w_{13} > 0$ sustains $x_1^*$, positive baseline partial correlation must exist for $y_4 \to y_1$ and $y_3 \to y_1$. | **Refuting relevant $w_{14}$:** 90% CI of partial correlation $(y_4, y_1)$ in $N_{\text{ext}} = 200$ within **$[-0.20,\; +0.20]$**. **Refuting relevant $w_{13}$:** 90% CI of $(y_3, y_1)$ at rest ($n = 40$ POTS) within **$[-0.30,\; +0.30]$**. | Cross-sectional **Ang-(1-7)/Ang II** vs. 24-h natriuresis; **pyridostigmine** response (pleiotropic ganglionic/muscarinic cholinesterase inhibitor, **not** a selective preload restorer). |
| **Loop 2 ($x_2$ & $w_{32}$)** | Input $u_2$ (taVNS) dampens $x_2$; $w_{32}$ transmits $x_2 \to x_3$ | $y_2$: composite vagal-inflammatory index (z-score $\log\text{IL-6}/\text{TNF-}\alpha$ $-$ z-score spontaneous RMSSD $\ge 4$ h post-session); $y_{3,\text{clin}}$: DSQ-PEM | (a) $u_2 > 0$ must reduce $y_2$ vs. sham; (b) if $u_2$ reduces $y_2$ ($\le -0.35\text{ SD}$), $w_{32} > 0$ requires downstream reduction in $y_{3,\text{clin}}$. | **(a) Refuting $u_2 > 0$:** 90% CI of taVNS main effect on $y_2$ at Week 16 within **$[-0.25\text{ SD},\; +0.25\text{ SD}]$**. **(b) Refuting $w_{32}$ (conditional on $\Delta y_2 \le -0.35\text{ SD}$):** 90% CI on $y_{3,\text{clin}}$ within **$[-0.20\text{ SD},\; +0.20\text{ SD}]$**. | Global COMPASS-31 shifts when $u_2$ fails to engage $y_2$ (without target engagement, $w_{32}$ cannot be falsified). |
| **Loop 3 ($x_3$ equation)** | Muscular ionic overload state $x_3$ in PEM phenotype | $y_3$: apparent skeletal muscle $^{23}\text{Na}$-MRI concentration at **supine rest**; *ex vivo* myotube $\text{Na}^+_i / \text{Ca}^{2+}$ assay | In chronic POTS+PEM, resting $x_3^*$ must exceed controls/non-PEM POTS or be inducible *ex vivo* by patient serum/IgG. | **Refuting $x_3$ in PEM:** 90% CI of standardized difference in resting $^{23}\text{Na}$-MRI within **$[-0.45\text{ SD},\; +0.45\text{ SD}]$** **AND** *ex vivo* myotube 90% CI within **$[-0.35\text{ SD},\; +0.35\text{ SD}]$**. | Post-tilt $^{23}\text{Na}$-MRI provocation (restricted exclusively to PEM-negative subjects and healthy controls). |
| **Loop 4 (Cerebrovascular domain D5)** | *No dedicated state $x_5$ in M3* (D5 treated as coupled output $y_{\text{CBF}} = h(x_1, x_2)$) | $y_{\text{CBF}}$: orthostatic MCA $\Delta\text{CBFv}\%$ by TCD adjusted for continuous $\text{EtCO}_2$ and MAP | M3 does **not** yield a standalone cerebral-flow ODE falsification; observational relevance is tested via equivalence. | **Ruling out relevant observational association (Stage 1, $N_{\text{ext}} = 200$):** 90% CI of adjusted $\Delta\text{CBFv}\%$ difference between patients with and without acute orthostatic cognitive dysfunction within **$[-4.0\%,\; +4.0\%]$**. | **Exploratory longitudinal mediation (Stage 2):** proportion of Week 16 $AB$ vs. $00$ effect mediated by Week 8 $\Delta\text{CBFv}\%$ (distinct from prediction). |

---

## 3. Pillar II — Detection: Seven Disaggregated Biological Domains and External Validation

### 3.1. Seven Independent Biological Domains

To prevent conflating distinct pathophysiological constructs, seven domains are measured separately:

1. **D1a — Somatic Small-Fiber Neuropathy:** Intraepidermal nerve fiber density (**IENFD** via distal leg punch biopsy 10 cm above the lateral malleolus; cutoff $< \text{5th percentile}$ adjusted for age/sex).
2. **D1b — Postganglionic Sympathetic Sudomotor Dysfunction:** Quantitative sudomotor axon reflex test (**QSART** at 4 standard sites). *Kept strictly separate from D1a: IENFD assesses somatic nociceptive afferents whereas QSART assesses autonomic sudomotor efferents, with frequent clinical discordance.*
3. **D2 — Functional Anti-GPCR IgG Activity (gated on Stage 0):** Live-cell allosteric signaling ($\beta$-arrestin / cAMP across $\alpha_1, \beta_1, \beta_2, \text{M2}$ reporters) using **purified IgG** free of serum catecholamines and drugs.
4. **D3 — Peptidergic RAAS Balance:** Plasma **Ang-(1-7)/Ang II** ratio drawn directly into an immediate protease-inhibitor cocktail and quantified by **LC-MS/MS** after 30 min supine rest under controlled sodium intake, paired with 24-hour natriuresis.
5. **D4 — Hereditary Alpha-Tryptasemia ($\text{H}\alpha\text{T}$) Genotype and Mast Cell Phenotype:** **Basal serum tryptase $> 8\text{ ng/mL}$ is eliminated as a screening or diagnostic requirement**, because confirmed genetic carriers can present with normal tryptase while clonal or renal hypertryptasemia occurs without $\text{H}\alpha\text{T}$. All participants undergo **allele-specific multiplex ddPCR** across the `16p13.3` tryptase locus quantifying exact **$\alpha$- and $\beta$-tryptase gene copy numbers across *TPSAB1* and *TPSB2*** (`PMC6411063`, `PMC11869997`), defining $\text{H}\alpha\text{T}+$ strictly by extra $\alpha$-tryptase copies at *TPSAB1* (e.g., $2\alpha:3\beta$, $3\alpha:2\beta$, $3\alpha:3\beta$ vs. normal 4-copy diploids). Basal serum tryptase and peripheral blood digital PCR for ***KIT* D816V** are recorded as covariates to exclude clonal mastocytosis.
6. **D5 — Orthostatic Cerebrovascular Hemodynamics:** Percentage change in bilateral middle cerebral artery mean blood flow velocity (**$\Delta\text{CBFv}\%$** via TCD) recorded simultaneously with continuous capnography ($\text{EtCO}_2$) and beat-to-beat MAP. *Physiological caveat:* $\Delta\text{CBFv}\%$ measures linear velocity rather than absolute volumetric flow unless MCA diameter remains constant, and is not assumed immune to expectancy or anxiety.
7. **D6 — Skeletal Muscle Sodium Homeostasis ($^{23}\text{Na}$-MRI, Separate Mechanistic Substudy):** Apparent tissue $^{23}\text{Na}$ concentration in triceps surae by 3T multinuclear MRI calibrated with external NaCl phantoms, analyzed independently (never merged *a priori* with D5).

### 3.2. Stage 0 (Blinded Analytical Validation, $N = 160$) and Go/No-Go Gate 0

A blinded biobank panel of $160$ samples is assayed: $60$ confirmed POTS patients, **$50$ age-/sex-matched healthy controls**, and **$50$ differential-diagnosis clinical controls** (15 inappropriate sinus tachycardia, 15 reflex vasovagal syncope without POTS, 10 anxiety/panic disorder with normal orthostasis, and 10 post-viral fatigue without orthostatic tachycardia), plus $40$ split aliquots for blinded inter-laboratory replication.

* **Gate 0 Criteria:**
  1. Analytical precision (LC-MS/MS RAS, $\alpha/\beta$-tryptase ddPCR, IgG-GPCR bioassay): inter-assay $\text{CV} < 15\%$ and inter-laboratory $\text{ICC} \ge 0.80$ (lower 95% CI $\ge 0.70$).
  2. **Separate specificity thresholds for D2 (IgG-GPCR) in each control group:** Exact Wilson lower 95% CI **$\ge 85.0\%$ in healthy controls AND $\ge 85.0\%$ in differential-diagnosis controls**, requiring at least **$48/50$ negatives ($96.0\%$, 95% Wilson CI: $[86.54\%,\; 98.90\%]$) in healthy controls AND at least $48/50$ negatives ($96.0\%$, 95% Wilson CI: $[86.54\%,\; 98.90\%]$) in differential controls** ($47/50$ yields a lower bound of $83.78\%$, failing the gate).
  3. **Epistemic rule if D2 fails:** The assay is classified strictly as **"not validated for use in this program"** and dropped from Stages 1–3, without substituting IENFD or claiming universal falsification of anti-GPCR autoimmunity.

### 3.3. Stage 1 ($N_{\text{deriv}} = 200$ + $N_{\text{ext}} = 200$) and Go/No-Go Gate 1

* **Purely physiological-structural Gate 1 endpoint (excluding subjective COMPASS-31):** Presence in the independent External Validation Cohort ($N_{\text{ext}} = 200$, Centers 4–5; model trained exclusively on $N_{\text{deriv}} = 200$, Centers 1–3) of objective neuro-vascular impairment: **IENFD $< \text{P5}$**, **abnormal QSART**, or **$\Delta\text{CBFv} \le -20\%$** adjusted for $\text{EtCO}_2$ (expected prevalence $\approx 40\%$, $n_1 \approx 80$, $n_0 \approx 120$).
* **Analytical variance and Monte Carlo justification (reproducible DGP in `code/gate1_calibration_mc.py`, `seed = 20261218`):** Under $LP_i \sim \mathcal{N}(-0.52,\; 1.45^2)$, $p_i = (1 + e^{-LP_i})^{-1}$, $Y_i \sim \text{Bernoulli}(p_i)$ (prevalence $= 40.86\%$, true $\text{AUC} = 0.8112$), across $R = 2,000$ IRLS logistic replications at $N_{\text{ext}} = 200$, $\overline{\text{SE}}(\hat{b}) = \mathbf{0.1631}$ and $\overline{\text{SE}}(\hat{a}_{\text{CITL}}) = \mathbf{0.1696}$.
* **Gate 1 Criteria in $N_{\text{ext}} = 200$:**
  1. **External discrimination:** $\text{AUC-ROC}$ with lower 95% DeLong CI $\ge 0.70$ (Hanley-McNeil assurance $= \mathbf{84.9\%}$ at true $\text{AUC} = 0.80$; **90.1%** under DGP $\text{AUC} = 0.811$).
  2. **Calibration slope TOST equivalence (one-sided $\alpha = 0.05$ per tail):** **Two-sided 90% Wald CI ($\hat{b} \pm 1.6449\,\text{SE}(\hat{b})$) wholly contained within $[0.50,\; 1.50]$** (empirical assurance = **84.1%** under perfect calibration $b = 1.0$).
  3. **Calibration-in-the-large (CITL) TOST equivalence:** **Two-sided 90% Wald CI ($\hat{a}_{\text{CITL}} \pm 1.6449\,\text{SE}(\hat{a}_{\text{CITL}})$) wholly contained within $[-0.50,\; +0.50]$** on the log-odds scale (empirical assurance = **81.0%** under $a_{\text{CITL}} = 0$).
  4. **Unsupervised phenotype stability:** Bootstrap $\text{ARI} \ge 0.70$ in derivation and Tibshirani *Prediction Strength* $\ge 0.75$ in $N_{\text{ext}} = 200$.
  5. **Mandatory component-wise robustness:** Separate reporting of AUC (95% DeLong CI), slope, and CITL for **IENFD $< \text{P5}$**, **abnormal QSART**, and **$\Delta\text{CBFv} \le -20\%$**, requiring point $\text{AUC} \ge 0.60$ across all three components so Gate 1 cannot be driven by a single subcomponent.
  6. **Resting $^{23}\text{Na}$-MRI substudy ($n = 60$: 20 POTS+PEM, 20 POTS without PEM, 20 healthy controls):** Primary comparison at **strict supine rest** controlled by Holm-Bonferroni ($\alpha_{\text{FWE}} = 0.05$); post-tilt $^{23}\text{Na}$-MRI provocation is performed **exclusively in the 20 PEM-negative POTS patients and 20 healthy controls**.

---

## 4. Pillar III — Solution: PEM+ Safeguards, Primary-Synergy Factorial Trial, and Stage 3

### 4.1. Operational Safeguards for Patients with PEM / ME-CFS

1. **Mandatory baseline stratification:** Screening via **DSQ-PEM** (frequency and severity $\ge 2/2$, duration $\ge 14$ h) and **IOM (2015) / NICE NG206 (2021)** criteria into **PEM+ Stratum** and **PEM- Stratum**.
2. **Absolute exclusion of PEM+ from provoked tilt testing and removal of programmed exercise:** PEM+ participants are excluded from all provoked head-up tilt tests across Stages 1–3 (including provoked $^{23}\text{Na}$-MRI), and programmed exercise is eliminated throughout the program. When recent ($< 12$ months) diagnostic documentation is absent in PEM+, eligibility relies on a **brief self-terminable active standing test** ($\le 5\text{–}10$ min beside an examination couch), ethically justified because it mirrors routine bedside vital signs, preserves the skeletal-muscle venous pump, and gives the patient immediate control to return supine at the earliest prodromal symptom.
3. **Delayed monitoring and physician-supervised rescue:** Remote follow-up at **24 h, 48 h, 72 h, and Day 7** (0–10 PEM scale + passive actigraphy). Persistent worsening $\ge 2$ points at 72 h triggers transition to home/remote visits and medical evaluation within $< 24$ h (supine rest and oral rehydration first-line; **intravenous isotonic saline rescue is never automatic**, requiring individualized medical evaluation and prescription under a supervised clinical protocol). An **independent DSMB** audits safety quarterly with a stratum modification/stopping rule if post-visit Grade $\ge 3$ PEM reaches 10%.

### 4.2. Stage 2 — Phase 2A: Unconfounded $2 \times 2$ Factorial Trial ($N = 280$) and Exact Maurer-Bretz Graph

* **Interventions (Weeks 1–16 after a 4-week stable run-in; $70$/cell $\to n_{\text{eff}} = 59$/cell, $N_{\text{eff}} = 236$ assuming 15% attrition):**
  - *Invariant background support (Weeks -4 to 28 across all 4 cells):* Fixed water/NaCl regimen vetted by baseline 24-h ABPM (sodium loading excluded if supine BP $> 130/80$ mmHg), daytime abdominal compression garment (20–30 mmHg), and stable prior medications ($\ge 8$ weeks) held constant. Initiation of LDN, vasoconstrictors, ivabradine, 0.1 Hz paced breathing, or exercise is prohibited.
  - *Factor A:* Over-encapsulated pyridostigmine vs. matched placebo (identical blinded titration: 30 mg BID $\to$ 30 mg TID $\to$ 60 mg TID or maximum tolerated dose $\ge 30$ mg TID).
  - *Factor B:* **Active taVNS** (*cymba conchae*, 20 Hz, 200 $\mu$s, 30 min/day) vs. **active electrical sham taVNS at the earlobe** (C2–C3 innervation, matched tactile perception threshold + *Bang Blinding Index*), performed in all **4 cells** at rest with **unpaced spontaneous normocapnic breathing** (completely eliminating respiratory confounding).
* **Outcome coding, factorial terminology, and directional synergy rule:**
  - Let $\Delta Y = Y_{W16} - Y_{W0}$ on COMPASS-31 (0–100), where **negative values ($\Delta Y < 0$) denote clinical improvement**.
  - **Simple effects** are $\delta_{A0} = \mu_{A0} - \mu_{00}$ and $\delta_{0B} = \mu_{0B} - \mu_{00}$. **Marginal factorial main effects** are $\theta_A = \frac{1}{2}[(\mu_{A0} - \mu_{00}) + (\mu_{AB} - \mu_{0B})]$ and $\theta_B = \frac{1}{2}[(\mu_{0B} - \mu_{00}) + (\mu_{AB} - \mu_{A0})]$. If both monotherapy simple effects are null ($\delta_{A0} = \delta_{0B} = 0$) and only $AB$ improves by $\delta < 0$, the marginal main effects are $\theta_A = \theta_B = \delta/2 \ne 0$ (halved relative to $\theta_{\text{int}} = \delta$).
  - The interaction parameter is $\theta_{\text{int}} = (\mu_{AB} - \mu_{A0}) - (\mu_{0B} - \mu_{00}) = (\mu_{AB} - \mu_{00}) - (\delta_{A0} + \delta_{0B})$. Because improvement is negative, **confirmed therapeutic synergy is declared if and only if $H_3: \theta_{\text{int}} = 0$ is rejected in the direction $\hat{\theta}_{\text{int}} < 0$ accompanied by net superiority $\hat{\mu}_{AB} - \hat{\mu}_{00} < 0$** (rejection with $\hat{\theta}_{\text{int}} > 0$ is classified as subadditivity or antagonism).
  - Because **no universally validated MCID exists for COMPASS-31 in POTS**, continuous outcomes are co-anchored at the individual level with **PGIC** (*Patient Global Impression of Change*), and an ROC-anchored MCID is derived as a secondary psychometric objective.
* **Exact closed Maurer-Bretz graphical procedure (two-sided $\alpha_{\text{global}} = 0.05$):**
  Week 16 hypotheses: $H_1$ ($\theta_A = 0$), $H_2$ ($\theta_B = 0$), **$H_3$ ($\theta_{\text{int}} = 0$, in the Primary Family)**, $H_4$ ($\mu_{AB} - \mu_{00} = 0$ on COMPASS-31), and $H_5$ ($\text{EtCO}_2$/MAP-adjusted MCA $\Delta\text{CBFv}\%$ for $AB$ vs. $00$).
  - Initial weights: $\mathbf{w}^{(0)} = (0.25,\; 0.25,\; 0.50,\; 0,\; 0) \implies \boldsymbol{\alpha}^{(0)} = (0.0125,\; 0.0125,\; 0.0250,\; 0,\; 0)$.
  - Directed transition matrix $\mathbf{G}^{(0)}$:

$$
\mathbf{G}^{(0)} = \begin{pmatrix}
0 & 0.50 & 0.25 & 0.25 & 0 \\
0.50 & 0 & 0.25 & 0.25 & 0 \\
0.25 & 0.25 & 0 & 0.50 & 0 \\
0 & 0 & 0.50 & 0 & 0.50 \\
0 & 0 & 0.50 & 0.50 & 0
\end{pmatrix}
$$

  Standard sequential updating (Bretz et al., *Stat Med* 2009): upon rejecting $H_i$ with $p_i \le \alpha_{\text{global}} w_i$, update $w_j \leftarrow w_j + w_i g_{ij}$ and $g_{jk} \leftarrow (g_{jk} + g_{ji} g_{ik}) / (1 - g_{ji} g_{ij})$ for $j \ne k$.
* **Statistical power (MMRM with $\sigma = 14.0$, $r = 0.60 \implies \sigma_{\text{res}} = 11.20$; ICH E9(R1) estimand with MNAR *jump-to-reference* sensitivity):**
  - $H_1, H_2$ (two-sided $\alpha = 0.0125$, $\text{SE}_{\text{main}} = 1.458$): **94.7%** for $|\theta| = 6.0$ (**97.5%** for $|\theta| = 6.5$).
  - $H_3$ (two-sided $\alpha_3 = 0.0250$, $\text{SE}_{\text{int}} = 2.916$): **80.1%** for $\theta_{\text{int}} = -9.0$ (**88.3%** for $\theta_{\text{int}} = -10.0$).
  - $H_4$ ($AB$ vs. $00$, $n_{\text{eff}} = 59$/cell, $\text{SE} = 2.0621$, $\Delta = -9.0$): **power conditional on recycling $\alpha_4 = 0.0125$** equals **96.9%** (normal) / **96.7%** (exact non-central $t$, $df = 231$).
  - **HRV** (spontaneous-breathing RMSSD $\ge 4$ h outside taVNS sessions) is classified strictly as an **exploratory** physiological marker.

### 4.3. Stage 2 — Phase 2B (Weeks 17–28): Randomized Withdrawal and IPW/IPCW Dynamic Regimes

* **Transition rules:** Week 16 responder ($R_{16} = 1$) if $\Delta\text{COMPASS-31}_{W16-W0} \le -10$ **and** $\text{PGIC} \le 2$ without prior rescue.
  - **Non-responders ($R_{16} = 0$ in any arm $A_1$):** Continue without re-randomization on their blinded Phase 2A assignment through Week 28 (probability $= 1.0$).
  - **Double-placebo responders ($R_{16} = 1, A_1 = 00$):** Continue on blinded double-placebo through Week 28 (probability $= 1.0$).
  - **Active-arm responders ($R_{16} = 1, A_1 \in \{A0, 0B, AB\}$):** Blindly re-randomized 1:1 stratified by `Cell × PEM` to **Active Continuation ($C$)** or **Blinded Withdrawal to placebo+sham ($W$, tapered in Week 17, active-free during Weeks 18–28)**, with known design probability $\pi_z(A_1, \text{PEM}) = 0.50$.
  - **Relapse and ethical rescue:** Loss of $\ge 50\%$ of Week 16 COMPASS-31 gain (minimum $+6$ points, confirmed at 7 days) **and** $\ge 1$-point worsening on PGIC/CGI-S $\to$ **open-label rescue within $< 48$ h** (counted as failure under the binary composite estimand).
* **Dynamic IPW/IPCW weights (Lunceford et al., *Biometrics* 2002):** For each subject $i$ with $A_{1,i} = AB$ and uncensored at Week 28 ($C_{28,i} = 0$), with modeled retention probability $\hat{K}_i = \hat{P}(C_{28,i} = 0 \mid \mathbf{X}_{0,i}, A_{1,i}, Y_{W16,i}, R_{16,i}, A_{2,i})$ and robust sandwich variance:

$$
W_i(d_W) = \frac{1 - C_{28,i}}{\hat{K}_i}\left[(1 - R_{16,i}) + R_{16,i}\,\frac{\mathbb{I}(A_{2,i} = W)}{\hat{\pi}_W(AB, \text{PEM}_i)}\right], \qquad W_i(d_C) = \frac{1 - C_{28,i}}{\hat{K}_i}\left[(1 - R_{16,i}) + R_{16,i}\,\frac{\mathbb{I}(A_{2,i} = C)}{\hat{\pi}_C(AB, \text{PEM}_i)}\right]
$$

* **Three distinct contrasts and tempered inference:**
  1. **$d_W$ vs. $d_{00}$:** Tests whether 16 weeks of $AB$ followed by withdrawal in responders (and continuation in non-responders) yields a net Week 28 population benefit over 28 weeks of placebo/natural history.
  2. **$d_C$ vs. $d_{00}$:** Tests the 28-week population benefit of sustaining $AB$ in responders vs. placebo/natural history.
  3. **Conditional $C$ vs. $W$ in responders ($R_{16} = 1$):** Isolates effect loss upon withdrawal vs. continuation among responders. For detecting a drop in sustained remission from 80% ($C$) to 45% ($W$) (two-sided $\alpha = 0.05$): pooling active-arm responders stratified by origin cell (**$40\text{ vs. }40$ scenario**) provides **91.4%** power (score / **90.6%** conservative); restricted solely to $AB$ responders (**$20\text{ vs. }20$ scenario**), power is **63.7%** (**62.8%** conservative, moderate-power secondary contrast).
  - *Statistical properties:* The $d_W$ vs. $d_{00}$ and $d_C$ vs. $d_{00}$ estimators are **asymptotically consistent** under known design re-randomization probabilities, positivity, protocol adherence, and absence of unmeasured informative dropout/censoring (longitudinal MAR with correctly specified IPCW $\hat{K}_i$). Post-withdrawal persistence measures clinical durability, **not mathematical bistability**. Direct unweighted comparison of $W$ responders vs. $00$ responders is restricted to **descriptive/exploratory** reporting (95% CI without confirmatory $p$-value).

### 4.4. Stage 3: Stratified 9-Month SCIG Trial in Cohort 1A-AI ($N = 84$) and Regulatory Framework

* **Primary Cohort 1A-AI (no covert substitution if D2 fails):** Patients with objective peripheral axonal/autonomic neuropathy (**IENFD $< \text{P5}$ and/or abnormal QSART**) **plus** systemic or organ-specific autoimmunity documented by clinical laboratory testing (anti-gAChR $\alpha_3$, SSA/SSB, ANA $\ge 1:160$ with autoimmune features, or other documented autoimmune disease). If D2 passes Gate 0, IgG-GPCR+ patients lacking 1A-AI criteria form a **separate exploratory pilot**, never pooled or interchanged with Cohort 1A-AI.
* **Homogenization and stratification:** All candidates (Source S1 post-Stage 2 and Source S2 multicenter registry) must complete exactly **16 documented weeks of active $AB$** and remain refractory ($\text{COMPASS-31} \ge 35$ and $\text{PGIC} \ge 3$). Randomization is 1:1 ($42$ SCIG $1.0\text{ g/kg/month}$ + $AB$ vs. $42$ subcutaneous placebo + $AB$, 9 months), stratified by `Source (S1/S2) × Neuropathy Pattern (IENFD/QSART) × PEM (+/-)`, with a prespecified `Treatment × Source` heterogeneity test ($p < 0.10$ mandates separate source-specific reporting).
* **Exact non-central $t$ power ($N = 84 \to N_{\text{eff}} = 70$, $35$/arm after 15% attrition, $df = 63$, $t_{0.975,\; 63} = 1.99834$, $\sigma_{\text{res}} = 11.50$, two-sided $\alpha = 0.05$):** **81.7%** for $\Delta = -8.0$ points and **86.1%** for $\Delta = -8.5$ points on $\Delta\text{COMPASS-31}_{M9-M0}$ (key secondary endpoint 1: paired biopsy $\Delta\text{IENFD}$ at Month 9).
* **SCIG safety and regulatory classification:** Under FDA/EMA labeling for human SCIG, the **boxed warning specifically addresses thrombosis** (arterial and venous), whereas **aseptic meningitis syndrome**, **hemolysis / hemolytic anemia**, **renal dysfunction**, and anaphylaxis are listed under **Warnings and Precautions**. Patients with thromboembolic history or thrombophilia are excluded, and unvalidated microclot claims are removed as therapeutic rationale. Stages 2 and 3 are conducted as **Standard Phase II Medicinal Product Clinical Trials via EU CTIS (Regulation EU 536/2014)** coordinated with **EU MDR 2017/745** for the active/sham taVNS device.

---

## 5. Checked References (Draft Pending Exhaustive Bibliographic Audit)

*Methodological note:* Primary identifiers (DOI/PMID/NCT) listed below were checked against indexing records; prior to regulatory submission or formal publication, full trial outcomes and regulatory product labels require an exhaustive primary-source bibliographic audit.

| Reference | Scientific Claim Cited | Checked Primary Identifier | Review Note |
| :--- | :--- | :--- | :--- |
| **Chung TH, Raj SR.** *JAMA* (2026) | Clinical and pathophysiological review of POTS | `doi:10.1001/jama.2026.14809` / `PMID: 42635998` | Verified. |
| **Shinno K, et al.** *BioPsychoSoc Med* (2026;20:16) | Nationwide Japanese pediatric OD cohort ($N = 7,213$) | `doi:10.1186/s13030-026-00363-1` | Verified. |
| **Löhn M, Wirth KJ.** *J Transl Med* (2024;22:630) | TRPM3 channel and LDN hypothesis in ME/CFS | `doi:10.1186/s12967-024-05412-3` / `PMID: 38965646` | Verified (theoretical/hypothesis paper, not an RCT). |
| **Stavrakis S, et al.** *JACC Clin Electrophysiol* (2024) + Vienna RCT | Sham-controlled taVNS RCT in POTS & breathing factorial | `doi:10.1016/j.jacep.2023.10.015` / `PMID: 37999672`; `NCT06996314` | Verified. |
| **Vernino S, et al.** *Clin Auton Res* (2024) — **iSTAND** | Pilot RCT of IVIG vs. albumin in autoimmune POTS | `doi:10.1007/s10286-024-01020-9` / `PMID: 38311655` | Corrected from editorial letter by Chémali et al. (`35(2):335-337`). |
| **argenx / NIH RECOVER-AUTONOMIC** | Phase II efgartigimod RCT & 9-month IVIG platform | `NCT05633407` and `NCT06305793` (`NCT06305780`) | Verified on ClinicalTrials.gov. |
| **Joseph P, Systrom DM, et al.** *Chest* (2022;162:1) | Acute invasive iCPET RCT of pyridostigmine | `doi:10.1016/j.chest.2022.04.146` / `PMID: 35526605` | Verified (ME/CFS population, single acute dose). |
| **Mustafa HI, Raj SR, et al.** *Heart Rhythm* (2011;8:422-428) | Elevated Ang II, low ACE2, and renin-aldosterone paradox | `doi:10.1016/j.hrthm.2010.11.025` / `PMID: 21156230` | Corrected journal title from initial draft. |
| **Lyons JJ, et al. / $\text{H}\alpha\text{T}$ Reviews** | Allele-specific $\alpha/\beta$-tryptase ddPCR (*TPSAB1/TPSB2*) | `PMC6411063` and `PMC11869997` | Methodological basis for Domain D4. |
| **Bretz F, Maurer W, et al.** *Stat Med* (2009;28:586-604) | Closed graphical multiplicity procedures | `doi:10.1002/sim.3495` | Basis for Stage 2 graph. |
| **Lunceford JK, Davidian M, Tsiatis AA.** *Biometrics* (2002;58:48-57) | IPW estimation of two-stage dynamic regimes | `doi:10.1111/j.0006-341X.2002.00048.x` | Basis for Phase 2B. |
| **Riley RD, et al.** *Stat Med* (2021;40:4230-4251) | Sample size for external validation & calibration | `doi:10.1002/sim.9025` | Basis for $N_{\text{ext}} = 200$ in Stage 1. |

*Documentary note:* Truncated or unverifiable citations from the initial draft (e.g., generic references to *"Cell (2026)"* without authors or DOI) are excluded from evidentiary support.

---

## Appendix: Numerical Reproduction and Formalized Mathematical Lemmas (Lean 4)

* **Numerical reproduction script:** [`code/gate1_calibration_mc.py`](../code/gate1_calibration_mc.py) (standard Python 3, `seed = 20261218`). Reproduces the Gate 1 Monte Carlo simulation, numerically locates M3 fixed points on $[0, 1]^4$, and computes all four eigenvalues of the $4 \times 4$ Jacobian at each equilibrium. *Scope:* this is a numerical reproduction script; it does not prove global root uniqueness, analytical invariance, or empirical/clinical validity.
* **Formalized mathematical lemmas in Lean 4:** [`lean/DnivbLemmas.lean`](../lean/DnivbLemmas.lean). Machine-checks specific algebraic and boundary lemmas (M3 subtangentiality on $[0, 1]^4$, factorial identities $\theta_A = \theta_B = \delta/2$, and Maurer-Bretz graphical weight conservation). *Scope:* Lean certifies only these formal mathematical statements; it does **not** certify biological truth of DNIVB or clinical efficacy/safety of any intervention.
