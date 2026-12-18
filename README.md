# DNIVB Dysautonomia Research Draft — Explanation, Detection & Clinical Solution

> **Español / English** — Open research draft hosting full scientific manuscripts and abridged executive summaries (in Spanish and English) for the **Neuro-Immuno-Vascular and Bioenergetic Decoupling (DNIVB)** falsifiable research program in chronic dysautonomia (POTS / OD / PEM-ME/CFS overlap).
>
> **Important Notice / Aviso Importante:** This repository is an **open research draft** resulting from an **internal drafting consensus between two AI auditing agents (A/B) across four review rounds**. It is **not** external peer review, **not** a scientific society consensus, **not** a clinical practice guideline, and **not** a clinical or biological certification.

## Available Documents / Documentos Disponibles

| Language / Idioma | Full Scientific Draft / Borrador Científico | Abridged Version / Versión Reducida |
| :--- | :--- | :--- |
| **Español** | [`es/paper-cientifico-dnivb.md`](./es/paper-cientifico-dnivb.md) | [`es/version-reducida-dnivb.md`](./es/version-reducida-dnivb.md) |
| **English** | [`en/scientific-paper-dnivb.md`](./en/scientific-paper-dnivb.md) | [`en/abridged-version-dnivb.md`](./en/abridged-version-dnivb.md) |

## Structure of the Research Program / Estructura del Programa

1. **Explanation (Pillar I):** Positively invariant 4D fast-slow ODE system (**M3**) on $[0, 1]^4$ (boundary subtangentiality formalized in Lean 4), three autonomous equilibria numerically located with $4 \times 4$ Jacobian eigenvalues, strictly linear (**M0**, **M1a**) and non-cooperative (**M1b**) competitor models, and loop-by-loop TOST falsification criteria.
2. **Detection (Pillar II):** Seven disaggregated biological domains (IENFD, QSART, purified-IgG anti-GPCR bioassay, LC-MS/MS Ang-(1-7)/Ang II, allele-specific $\alpha/\beta$ *TPSAB1/TPSB2* ddPCR without requiring tryptase $> 8\text{ ng/mL}$, $\text{EtCO}_2$/MAP-adjusted MCA $\Delta\text{CBFv}\%$, and resting $^{23}\text{Na}$-MRI), blinded Stage 0 specificity gates in healthy and differential-diagnosis controls separately ($\ge 48/50$ each), and Stage 1 external validation ($N_{\text{ext}} = 200$) with TOST calibration equivalence.
3. **Solution (Pillar III):** Safeguards designed to minimize risk in PEM/ME-CFS (exclusion from provoked tilt testing and programmed exercise, 24 h–7 d delayed monitoring, independent DSMB; clinical safety pending empirical evaluation), unconfounded $2 \times 2$ factorial trial ($N = 280$, pyridostigmine $\times$ taVNS without paced-breathing confounding) with closed Maurer-Bretz graph and directional synergy rule, double-blind randomized withdrawal with IPW/IPCW dynamic regimes, and stratified 9-month SCIG trial ($N = 84$) in neuropathic dysautonomia with autoimmunity documented by clinical laboratory testing (Cohort 1A-AI).

## Numerical Reproduction Script / Script de Reproducción Numérica

Run the standalone Python 3 reproduction script (no external dependencies):

```bash
python3 code/gate1_calibration_mc.py
```

Expected output:

```text
mean_SE_slope: 0.1631 TOST_slope_[0.5,1.5]: 0.841 mean_SE_CITL: 0.1696 TOST_CITL_[-0.5,0.5]: 0.81
M3 Autonomous Equilibria in [0, 1]^4 (4x4 Jacobian eigenvalues):
  (0.0000, 0.0000, 0.0000, 0.0000) -> Locally asymptotically stable | eigs: [-0.00556, -0.02857, -0.07857, -0.50000]
  (0.0610, 0.0661, 0.0657, 0.0704) -> Unstable saddle (1 pos, 3 neg) | eigs: [+0.01289, -0.01631, -0.08978, -0.51949]
  (0.7417, 0.8512, 0.8460, 0.7968) -> Locally asymptotically stable | eigs: [-0.00549, -0.02550, -0.07976, -0.50194]
```

**Scope of the Python script:** This is a **numerical reproduction script**, not a formal mathematical proof. It reproduces the Gate 1 Monte Carlo simulation (`seed = 20261218`), numerically locates the three equilibria on $[0, 1]^4$, and computes the four eigenvalues of the $4 \times 4$ Jacobian at each point. It does **not** prove global uniqueness of roots, analytical invariance, or empirical/clinical validity.

## Formalized Mathematical Lemmas (Lean 4) / Lemas Matemáticos Formalizados

[`lean/DnivbLemmas.lean`](./lean/DnivbLemmas.lean) (Lean `v4.14.0`, zero external dependencies, zero `sorry`, zero custom global axioms) machine-checks specific mathematical lemmas used in the manuscript:

1. **M3 boundary subtangentiality on $[0, 1]^4$:** All 8 boundary face inequalities (including weak inequality $\le 0$ on $x_1 = 1$ and strict $< 0$ on $x_2, x_3, x_4 = 1$ when $b_i > 0$) under the four convex capacity constraints.
2. **$2 \times 2$ factorial algebraic identities:** $\theta_A = \theta_B = \delta/2$ when monotherapy simple effects are null, exact interaction decomposition, and directional synergy implication under negative-is-better coding.
3. **Maurer-Bretz graphical weight conservation:** Initial weights sum to $1$, transition rows sum to $1$, general preservation of $\sum w_j = 1$ after rejecting any hypothesis, and exact post-$H_3$-rejection weights $(3/8, 3/8, 1/4, 0)$.

Check locally with Lean 4:

```bash
lean lean/DnivbLemmas.lean
```

**Strict epistemic scope of Lean 4:** Lean certifies **only** the mathematical lemmas written in `lean/DnivbLemmas.lean`. It does **not** certify that the DNIVB hypothesis is biologically true, that any treatment is effective or safe, that any biomarker is validated, or that empirical assumptions and references are correct.

## License

* Manuscripts (`es/`, `en/`, `README.md`): Creative Commons Attribution 4.0 International (**CC BY 4.0**) — see [`LICENSE`](./LICENSE).
* Reproduction script & Lean 4 proofs (`code/`, `lean/`): **MIT License** — see [`code/LICENSE`](./code/LICENSE).
