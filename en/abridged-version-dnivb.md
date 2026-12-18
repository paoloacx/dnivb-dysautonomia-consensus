# Abridged Version — DNIVB Research Draft for the Explanation, Detection, and Treatment of Dysautonomia

**Scientific-Clinical Executive Summary** *(open draft from an internal 4-round drafting consensus between AI agents A/B; not peer review or a clinical guideline)* | **Date:** December 2026  
*Full scientific paper available at [`en/scientific-paper-dnivb.md`](./scientific-paper-dnivb.md)*

---

## 1. What Problem Does This Consensus Address?

Chronic dysautonomia —including postural orthostatic tachycardia syndrome (**POTS**) and orthostatic dysregulation (**OD**)— causes substantial disability across clinically heterogeneous patients. Recent randomized trials targeting a single immune mechanism (such as **iSTAND** with 13-week IVIG or 24-week **efgartigimod**) failed to demonstrate statistical superiority over their comparators (indicating lack of demonstrated superiority, not equivalence to placebo).

The **DNIVB Hypothesis** (Neuro-Immuno-Vascular and Bioenergetic Decoupling) proposes that chronicity arises not from a single isolated defect, but from four coupled biological feedback loops (hemodynamic/preload, immuno-vagal, skeletal-muscle bioenergetic, and neuroinflammatory/cerebrovascular). Following an internal four-round critical audit between two AI agents (A/B), this open draft summarizes the **falsifiable scientific roadmap designed to minimize risk (clinical safety pending empirical evaluation)** across three pillars: **Explanation, Detection, and Solution**.

> **Honest epistemic scope:** This document is an open research draft, not external peer review, a scientific society consensus, or a clinical recommendation. It does not prove that DNIVB is true or that the proposed therapies are effective or safe until the prespecified studies are executed.

---

## 2. Explanation: Bounded 4D Dynamical Model and Falsification Tests

* **From a scalar sketch to a realistic 4D system:** The original single-variable DNIVB equation could not separate distinct biological timescales (days vs. months). It is reformulated into a **four-equation coupled system (M3)** provably bounded in $[0, 1]^4$ (via Nagumo's theorem) tracking:
  1. $x_1$: Hemodynamic preload deficit / sympathetic drive ($\tau_1 = 2$ days).
  2. $x_2$: Vagal cholinergic deficit / neuroinflammatory reactivity ($\tau_2 = 14$ days).
  3. $x_3$: Skeletal-muscle ionic/bioenergetic dysfunction ($\tau_3 = 28$ days).
  4. $x_4$: Slow small-fiber axonal damage ($\tau_4 = 180$ days).
* **Three verified fixed points:** Under baseline autonomous parameters, the model yields a stable healthy state $(0,0,0,0)$, an intermediate unstable saddle threshold, and a stable chronic state $(\approx 0.74\text{–}0.85)$.
* **Fair competition against simpler explanations:** M3 competes against a 1D linear model (**M0**), a strictly linear 4D model without hysteresis (**M1a**, where slow recovery alone explains persistence), and a non-cooperative nonlinear model (**M1b**).
* **Explicit loop-by-loop falsification:** Each mechanism carries a quantitative equivalence margin (TOST, 90% CI) that refutes it if predicted couplings are absent (e.g., no baseline partial correlation between axonal loss and orthostatic tachycardia; no vagal-inflammatory engagement from taVNS; no resting $^{23}\text{Na}$-MRI or *ex vivo* myotube abnormality in PEM). Pyridostigmine is recognized as pleiotropic (not a selective preload restorer), and cerebral flow velocity ($\Delta\text{CBFv}\%$) is evaluated as a coupled output rather than a fifth standalone ODE.

---

## 3. Detection: Seven Independent Biological Domains and Two-Stage Validation

Rather than collapsing distinct biological constructs under a single syndromic label, the protocol measures **seven separate domains**:

1. **D1a — Somatic small-fiber neuropathy:** Distal skin biopsy (**IENFD $< \text{5th percentile}$**).
2. **D1b — Autonomic sudomotor dysfunction:** **QSART** (kept separate from IENFD because they assess different nerve fiber populations).
3. **D2 — Functional anti-GPCR autoimmunity:** Live-cell bioassay with purified IgG (admitted only if it passes blinded validation).
4. **D3 — RAAS peptidergic axis:** **Ang-(1-7)/Ang II** ratio by LC-MS/MS with immediate protease inhibitors + 24-hour natriuresis.
5. **D4 — Hereditary alpha-tryptasemia ($\text{H}\alpha\text{T}$) genetics:** **Allele-specific multiplex ddPCR for $\alpha$ and $\beta$ copies across *TPSAB1/TPSB2*** in all participants, **without requiring basal tryptase $> 8\text{ ng/mL}$** (since genetic carriers can have normal tryptase).
6. **D5 — Orthostatic cerebral hemodynamics:** Middle cerebral artery velocity ($\Delta\text{CBFv}\%$ by TCD) adjusted for continuous $\text{EtCO}_2$ and blood pressure.
7. **D6 — Muscle sodium ($^{23}\text{Na}$-MRI):** Separate mechanistic substudy at supine rest.

**Two strict quality gates before treatment trials:**
* **Stage 0 ($N = 160$ blinded samples):** The anti-GPCR bioassay must achieve at least **48/50 negatives (96%, lower 95% Wilson CI $\ge 85\%$)** separately in healthy controls AND in differential-diagnosis controls (anxiety, vasovagal syncope, inappropriate sinus tachycardia, post-viral fatigue without POTS). If it fails, it is classified as *"not validated for this program"* and dropped without substituting IENFD.
* **Stage 1 ($N_{\text{deriv}} = 200$ + $N_{\text{ext}} = 200$ independent centers):** Validates a biological classifier against a **100% objective physiological endpoint** (IENFD, QSART, or $\Delta\text{CBFv} \le -20\%$, excluding subjective COMPASS-31), requiring lower 95% DeLong CI for $\text{AUC} \ge 0.70$, TOST calibration equivalence (90% CI slope in $[0.50,\; 1.50]$ and CITL in $[-0.50,\; +0.50]$, verified by reproducible Python code with $> 80\%$ assurance), and component-wise coherence ($\text{AUC} \ge 0.60$ on each subcomponent).

---

## 4. Solution: Unconfounded Therapies and Strict Safeguards for PEM / ME-CFS

### Safeguards for patients with post-exertional malaise (PEM / ME-CFS)
* **Zero programmed exercise** across the entire study.
* **Absolute exclusion of PEM+ patients from provoked head-up tilt testing** (replaced, when recent diagnosis is needed, by a brief active standing test self-terminable by the patient at the first symptom).
* **Mandatory delayed monitoring at 24 h, 48 h, 72 h, and Day 7**, oversight by an independent **DSMB**, and intravenous saline rescue strictly under individualized medical evaluation and prescription.

### Stage 2 — $2 \times 2$ Factorial Trial with Primary Synergy Test and Randomized Withdrawal ($N = 280$)
* **Phase 2A (Weeks 1–16):** On top of invariant baseline support (ABPM-vetted hydration/NaCl + abdominal compression), 280 patients are randomized to **Pyridostigmine** (vs. placebo) $\times$ **transcutaneous auricular vagus nerve stimulation (taVNS)** (vs. active electrical earlobe sham), **without 0.1 Hz paced breathing** to prevent confounding.
  - The **synergy interaction ($A \times B$)** sits directly inside the primary statistical family (closed Maurer-Bretz graph, **80.1%** power for a $-9$-point COMPASS-31 interaction), with a strict directional rule: synergy requires negative (beneficial) interaction ($\hat{\theta}_{\text{int}} < 0$) plus net $AB$ superiority over double-placebo; the opposite sign is classified as antagonism/subadditivity.
* **Phase 2B (Weeks 17–28):** Co-anchored active-arm responders ($\Delta\text{COMPASS-31} \le -10$ and $\text{PGIC} \le 2$) are blindly re-randomized 1:1 to **continue ($C$)** or **withdraw to placebo+sham ($W$)** with open-label rescue within $< 48$ h upon relapse. Dynamic IPW/IPCW weighting from Week 0 evaluates whether the withdrawal strategy retains population benefit over 28 weeks of placebo/natural history, interpreted as **clinical durability** rather than proof of mathematical bistability.

### Stage 3 — Subcutaneous Immunoglobulin (SCIG) in Neuropathic Dysautonomia with Documented Autoimmunity ($N = 84$)
* Restricted to patients refractory to 16 weeks of $AB$ with **objective axonal/autonomic neuropathy (IENFD/QSART) plus autoimmunity documented by clinical laboratory testing** (Cohort 1A-AI).
* 9-month parallel RCT (SCIG $1.0\text{ g/kg/month}$ vs. subcutaneous placebo on $AB$ background; **81.7%–86.1%** exact non-central $t$ power), stratified by source, neuropathy pattern, and PEM, respecting the SCIG **boxed warning for thrombosis** alongside Warnings & Precautions for aseptic meningitis and hemolysis under standard Phase II regulation (EU CTIS 536/2014 and EU MDR 2017/745).

---

## 5. Practical Takeaway

This consensus transforms DNIVB from a narrative hypothesis vulnerable to confounding and iatrogenic harm into a **verifiable experimental blueprint**:
1. **Explains** via a bounded 4D model with loop-specific falsification margins.
2. **Detects** by disaggregating seven biological domains under strict specificity and external calibration gates.
3. **Proposes trials designed to minimize risk** (protecting PEM/ME-CFS patients, with clinical safety pending empirical evaluation), cleanly unconfounded, and powered to distinguish main effects, directional synergy, and post-withdrawal durability.
