# Abridged Version — Unified DNIVB–BAT Framework in Chronic Dysautonomia

**Open research draft** resulting from an internal consensus and critical synthesis between AI agents (integrating **DNIVB** and **NIB-BAT**); it is not external peer review, a scientific society consensus, a clinical guideline, or certification.  
**Date:** December 18, 2026  
[Full version](./scientific-paper-dnivb.md)

---

## 1. What Does the DNIVB–BAT Unification Add?

This draft merges two complementary frameworks addressing why certain cases of chronic dysautonomia (POTS, pediatric orthostatic dysregulation, and PEM/ME-CFS overlap) persist after the acute trigger resolves:

* **From NIB-BAT it incorporates:** (1) a central anatomical bottleneck in the **dorsolateral inferior medulla**—the **Area Postrema** (lacking an intact blood-brain barrier) + **Nucleus Tractus Solitarii (NTS)** complex (Blitshteyn, 2025)—where humoral signals, vagal C-fiber afferents, and vertebrobasilar micro-hypoperfusion converge; (2) X-linked immunogenetic susceptibility (**XIST RNP complexes**, Dou et al., 2024; clinical sex gap in Seeley et al., 2025); (3) the empirical contrast between unstratified (`BLOC`) and exploratory GPCR-fAAb-stratified (`reCOVer`, Hohberger et al., 2025) aptamer trials plus recognition of "non-POTS dysautonomia" (*Am J Med* 2026); and (4) a non-invasive exploratory **7T brainstem MRS** substudy.
* **From DNIVB it preserves and safeguards:** peripheral biophysics (RAAS/preload, *TPSAB1/TPSB2* $\text{H}\alpha\text{T}$ genetics, resting skeletal-muscle $^{23}\text{Na}$-MRI, and IENFD/QSART separation), the **4D fast-slow dynamical model M3** (replacing NIB-BAT's 1D scalar ODE), **strict PEM safeguards** (no programmed exercise or provoked tilt in PEM+), **exclusion of invasive or unvalidated procedures** (stellate ganglion block, microclots, SGLT2 inhibitors), and respiratory unconfounding of taVNS.

**Current human evidence justifies studying these candidate mechanisms, but does not demonstrate the coupled causal network.**

---

## 2. Reproduced Numerical and Formal Results

| Analysis | Verified result | Correct interpretation |
|---|---:|---|
| Simulated data-generating process (Gate 1) | Prevalence **`0.407547`**; AUC **`0.807137`** | Mathematical property via Simpson quadrature, not patient data. |
| Slope and CITL TOST criteria | **`84.1%`** and **`81.0%`** marginal | Conditional on the simulated data-generating process ($N = 200$). |
| Both TOST criteria simultaneously | **`68.35%`** ($\text{MCSE} = 0.0104$) | Joint success is below 80%; real $N$ must target joint assurance. |
| Baseline M3 equilibria ($[0,1]^4$) | Three found on grid (stable zero & chronic; intermediate saddle) | Illustrative parameters not fitted to patients; grid search does not prove global uniqueness. |
| Local one-at-a-time sensitivity | 28 cases: 23 admissible, 5 capacity violations; 15 shift $x_1^*$; 0 unstable | Local grid robustness only, not physiological evidence. |
| Lean 4 formalization + CI suite | **18 unit tests**, 4 exact outputs, and 16 axiom audits | Lean checks parametrically over `OrderedFieldInterface` (no $\mathbb{R}/\mathbb{Q}$ instance; Maurer-Bretz only for $H_3$). |

---

## 3. Structure of the Proposed Methodological Program

1. **Explanation (Unified M3):** Four coupled states in $[0,1]^4$—$x_1$ hemodynamic/preload ($\tau_1=2$ d), **$x_2$ brainstem AP–NTS neuroinflammatory lock and vagal brake ($\tau_2=14$ d)**, $x_3$ muscular/axonal bioenergetics ($\tau_3=28$ d), and $x_4$ small-fiber denervation ($\tau_4=180$ d)—reconciling overlapping intervention windows (crossing the saddle separatrix $\mathbf{x}^{(u)}$) with distinct biological timescales, paired with TOST falsification tables whose margins require metrological calibration.
2. **Candidate Detection (D1a–D7):** Seven peripheral/cerebrovascular domains (IENFD, QSART, purified-IgG anti-GPCR bioassay gated on $\ge 48/50$ negatives separately in healthy and differential controls, LC-MS/MS Ang-(1-7)/Ang II, *TPSAB1/TPSB2* ddPCR, $\text{EtCO}_2$-adjusted TCD $\Delta\text{CBFv}\%$, and resting $^{23}\text{Na}$-MRI) plus **D7 (7T MRS of the dorsolateral medulla AP–NTS)**.
3. **Proposed Interventions (gated on external review and prior pilot):** Formal specification of the unconfounded $2 \times 2$ factorial design (pyridostigmine $\times$ taVNS under spontaneous normocapnic breathing, with optional passive expiratory gating without forced $0.1\text{ Hz}$ breathing), closed $5 \times 5$ Maurer-Bretz graph with directional synergy rule ($\hat{\theta}_{\text{int}} < 0$), randomized withdrawal with IPW/IPCW dynamic regimes, and stratified SCIG trial in neuropathy with laboratory-documented autoimmunity.

---

## 4. Mandatory Next Steps

1. Independent external review (clinical, ethical, regulatory, biostatistical, dynamical systems, and patient representatives): [`docs/external-review-dossier.md`](../docs/external-review-dossier.md).
2. Observational feasibility pilot prior to any interventional trial: [`docs/pilot-protocol-draft.md`](../docs/pilot-protocol-draft.md).
3. Full systematic bibliographic review and definitive statistical analysis plan: [`docs/revision-bibliografica-inicial.md`](../docs/revision-bibliografica-inicial.md) and [`docs/revision-estadistica-modelo.md`](../docs/revision-estadistica-modelo.md).
