# DNIVB Dysautonomia Consensus — Explanation, Detection & Clinical Solution

> **Español / English** — Public repository hosting the consensus scientific paper and abridged executive summaries (in both Spanish and English) for the **Neuro-Immuno-Vascular and Bioenergetic Decoupling (DNIVB)** falsifiable research program in chronic dysautonomia (POTS / OD / PEM-ME/CFS overlap).

## Available Documents / Documentos Disponibles

| Language / Idioma | Full Scientific Paper / Versión Científica | Abridged Version / Versión Reducida |
| :--- | :--- | :--- |
| **Español** | [`es/paper-cientifico-dnivb.md`](./es/paper-cientifico-dnivb.md) | [`es/version-reducida-dnivb.md`](./es/version-reducida-dnivb.md) |
| **English** | [`en/scientific-paper-dnivb.md`](./en/scientific-paper-dnivb.md) | [`en/abridged-version-dnivb.md`](./en/abridged-version-dnivb.md) |

## Structure of the Consensus / Estructura del Consenso

1. **Explanation (Pillar I):** Positively invariant 4D fast-slow ODE system (**M3**) on $[0, 1]^4$ (via Nagumo's theorem), three verified autonomous equilibria, strictly linear (**M0**, **M1a**) and non-cooperative (**M1b**) competitor models, and loop-by-loop TOST falsification criteria.
2. **Detection (Pillar II):** Seven disaggregated biological domains (IENFD, QSART, purified-IgG anti-GPCR bioassay, LC-MS/MS Ang-(1-7)/Ang II, allele-specific $\alpha/\beta$ *TPSAB1/TPSB2* ddPCR without requiring tryptase $> 8\text{ ng/mL}$, $\text{EtCO}_2$/MAP-adjusted MCA $\Delta\text{CBFv}\%$, and resting $^{23}\text{Na}$-MRI), blinded Stage 0 specificity gates in healthy and differential-diagnosis controls separately ($\ge 48/50$ each), and Stage 1 external validation ($N_{\text{ext}} = 200$) with TOST calibration equivalence.
3. **Solution (Pillar III):** Strict PEM/ME-CFS safeguards (exclusion from provoked tilt testing and programmed exercise, 24 h–7 d delayed monitoring, independent DSMB), unconfounded $2 \times 2$ factorial trial ($N = 280$, pyridostigmine $\times$ taVNS without paced-breathing confounding) with closed Maurer-Bretz graph and directional synergy rule, double-blind randomized withdrawal with IPW/IPCW dynamic regimes, and stratified 9-month SCIG trial ($N = 84$) in certified autoimmune neuropathic dysautonomia (Cohort 1A-AI).

## Reproducibility / Reproducibilidad

Run the standalone Python 3 verification script (no external dependencies required) to reproduce the Gate 1 Monte Carlo calibration TOST assurances (`seed = 20261218`) and the 4D M3 autonomous equilibria:

```bash
python3 code/gate1_calibration_mc.py
```

Expected output:

```text
mean_SE_slope: 0.1631 TOST_slope_[0.5,1.5]: 0.841 mean_SE_CITL: 0.1696 TOST_CITL_[-0.5,0.5]: 0.81
M3 Autonomous Equilibria in [0, 1]^4:
  Healthy stable:  (0.0000, 0.0000, 0.0000, 0.0000)
  Unstable saddle: (0.0610, 0.0661, 0.0657, 0.0704)
  Chronic stable:  (0.7417, 0.8512, 0.8460, 0.7968)
```

## Epistemic Scope / Alcance Epistemológico

This repository publishes a **falsifiable, methodologically coherent scientific and clinical proposal**. It does not claim empirical proof of the DNIVB hypothesis or clinical efficacy of the proposed interventions prior to experimental execution.

## License

* Manuscripts (`es/`, `en/`, `README.md`): Creative Commons Attribution 4.0 International (**CC BY 4.0**) — see [`LICENSE`](./LICENSE).
* Verification code (`code/`): **MIT License** — see [`code/LICENSE`](./code/LICENSE).
