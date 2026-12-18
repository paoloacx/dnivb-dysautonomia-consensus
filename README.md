# Unified DNIVB–BAT Dysautonomia Research Draft / Borrador de investigación unificado DNIVB–BAT

> **Important notice / Aviso importante:** This is an **open research draft** resulting from an internal drafting consensus and critical audit between AI agents (unifying the peripheral-systemic **DNIVB** hypothesis and the central-brainstem **NIB-BAT** hypothesis). It is **not** external peer review, a scientific society consensus, a clinical guideline, or clinical/biological certification. / Este es un **borrador abierto de investigación** resultado de un consenso interno y auditoría crítica entre agentes de IA (integrando la hipótesis periférico-sistémica **DNIVB** y la hipótesis troncoencefálica **NIB-BAT**). **No** es revisión externa por pares, consenso de una sociedad científica, guía clínica ni certificación clínica o biológica.
>
> No patient data have been collected and no treatment is recommended. / No se han reclutado participantes ni se recomienda ningún tratamiento.

## Documents / Documentos

| Language / Idioma | Full unified draft / Borrador unificado completo | Abridged version / Versión reducida |
|---|---|---|
| Español | [`es/paper-cientifico-dnivb.md`](./es/paper-cientifico-dnivb.md) | [`es/version-reducida-dnivb.md`](./es/version-reducida-dnivb.md) |
| English | [`en/scientific-paper-dnivb.md`](./en/scientific-paper-dnivb.md) | [`en/abridged-version-dnivb.md`](./en/abridged-version-dnivb.md) |

Methodological documents / Documentos metodológicos:

- [Initial structured bibliographic review / Revisión bibliográfica estructurada inicial](./docs/revision-bibliografica-inicial.md).
- [Statistical and model review / Revisión estadística y del modelo](./docs/revision-estadistica-modelo.md).
- [Proposed feasibility pilot / Piloto de viabilidad propuesto](./docs/protocolo-piloto-propuesto.md) · [English](./docs/pilot-protocol-draft.md).
- [External review dossier / Dossier de revisión externa](./docs/dossier-revision-externa.md) · [English](./docs/external-review-dossier.md).
- [Completed work and pending items / Trabajo completado y pendientes](./docs/estado-y-pendientes.md).

The bibliographic review is initial and structured, **not an exhaustive systematic review**. / La revisión bibliográfica es inicial y estructurada, **no una revisión sistemática exhaustiva**.

## What the DNIVB–BAT Unification Integrates / Qué integra la unificación DNIVB–BAT

- **Central anatomical & immunogenetic elements (from NIB-BAT):** Dorsolateral inferior medulla gateway (**Area Postrema–NTS complex**, Blitshteyn 2025) mapped onto state $x_2(t)$ of the 4D system; X-linked immunogenetic susceptibility candidates (**XIST RNP**, Dou et al. 2024; clinical sex-gap registry data, Seeley et al. 2025); empirical contrast between unstratified (`BLOC`) and exploratory stratified (`reCOVer`, Hohberger et al. 2025) aptamer trials; exploratory non-invasive **7T brainstem MRS** domain (D7); and explicit exclusion of invasive/unvalidated elements (stellate ganglion block, fibrinaloid microclots, SGLT2 inhibitors, and 1D scalar ODE reduction).
- **Peripheral biophysics, PEM safeguards & formal methodology (from DNIVB):** 4D fast-slow ODE (**M3**) on $[0,1]^4$, disaggregated domains D1a–D6 (IENFD vs. QSART, LC-MS/MS RAS, *TPSAB1/TPSB2* ddPCR, $\text{EtCO}_2$-adjusted TCD, resting $^{23}\text{Na}$-MRI), strict exclusion of programmed exercise and provoked tilt testing in PEM+, respiratory-unconfounded taVNS, closed $5 \times 5$ Maurer-Bretz multiplicity graph with directional synergy rule, and Phase 2B IPW/IPCW dynamic-regime equations.

## Main reproducible results / Resultados principales reproducibles

| Analysis / Análisis | Result / Resultado | Scope / Alcance |
|---|---:|---|
| Simulated data-generating process / Proceso generador simulado | Prevalence **0.407547**; AUC **0.807137** | Mathematical model, not patient data / Modelo matemático, no datos de pacientes. |
| Slope TOST / TOST de pendiente | **84.1%** marginal | Conditional on simulation / Condicional a la simulación. |
| CITL TOST / TOST de CITL | **81.0%** marginal | Conditional on simulation / Condicional a la simulación. |
| Both TOST criteria / Ambos TOST | **68.35%**; Monte Carlo SE **0.0104** | Joint result, not >80% / Resultado conjunto, no >80 %. |
| Baseline M3 equilibria / Equilibrios M3 base | Three found on a grid / Tres encontrados en una malla | No global uniqueness / Sin unicidad global demostrada. |
| One-at-a-time sensitivity / Sensibilidad uno-a-uno | 28 cases: 23 admissible, 5 violations; 15 changed; 0 with unstable chronic equilibrium / 28 casos: 23 admisibles, 5 violaciones; 15 cambios; 0 con equilibrio crónico inestable | Local and illustrative / Local e ilustrativo. |

M3 parameters are illustrative assumptions, **not estimates from patients**. / Los parámetros de M3 son supuestos ilustrativos, **no estimaciones obtenidas de pacientes**.

## Verification / Verificación

Standard Python 3 and Lean 4.14.0:

```bash
python3 code/gate1_calibration_mc.py
python3 code/dgp_metrics.py
python3 code/statistical_checks.py
python3 code/m3_sensitivity.py
bash code/verify.sh
```

`code/verify.sh` runs **18 regression tests**, compares four numerical outputs with expected files, compiles Lean with warnings as errors, and compares sixteen axiom audits. / `code/verify.sh` ejecuta **18 pruebas de regresión**, compara cuatro salidas numéricas con archivos esperados, compila Lean con advertencias como errores y compara dieciséis auditorías de axiomas.

Expected outputs / Salidas esperadas:

- [`code/expected-output.txt`](./code/expected-output.txt)
- [`code/expected-dgp-output.txt`](./code/expected-dgp-output.txt)
- [`code/expected-statistical-checks.txt`](./code/expected-statistical-checks.txt)
- [`code/expected-sensitivity-output.txt`](./code/expected-sensitivity-output.txt)

These checks establish computational reproducibility only. / Estas comprobaciones establecen solo reproducibilidad computacional.

## Lean 4 scope / Alcance de Lean 4

[`lean/DnivbLemmas.lean`](./lean/DnivbLemmas.lean) defines a custom `OrderedFieldInterface` and provides **no instance for ℝ or ℚ**. Its theorems are parametric; compilation does not instantiate them at real numbers. Maurer-Bretz conservation is formalized only for H3 under stated assumptions, not for rejection of an arbitrary hypothesis. / [`lean/DnivbLemmas.lean`](./lean/DnivbLemmas.lean) define una `OrderedFieldInterface` propia y **no proporciona instancias para ℝ o ℚ**. Sus teoremas son paramétricos; compilar no los instancia en los números reales. Maurer-Bretz está formalizado solo para H3 bajo supuestos concretos, no para rechazar cualquier hipótesis.

Lean does not certify biological truth, biomarker validity, treatment efficacy, or safety. / Lean no certifica veracidad biológica, validez de biomarcadores, eficacia ni seguridad de tratamientos.

## License / Licencia

- Manuscripts and documentation (`es/`, `en/`, `docs/`, `README.md`): CC BY 4.0; see [`LICENSE`](./LICENSE).
- Code and Lean proofs (`code/`, `lean/`): MIT; see [`code/LICENSE`](./code/LICENSE).
