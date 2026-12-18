# Versión reducida — Marco Unificado DNIVB–BAT en la disautonomía crónica

**Borrador abierto de investigación** resultado de un consenso interno y síntesis crítica entre agentes de IA (integrando **DNIVB** y **NIB-BAT**); no es revisión externa por pares, consenso de sociedad científica, guía clínica ni certificación.  
**Fecha:** 18 de diciembre de 2026  
[Versión completa](./paper-cientifico-dnivb.md)

---

## 1. ¿Qué aporta la unificación DNIVB–BAT?

Este borrador fusiona dos marcos complementarios sobre por qué ciertos casos de disautonomía crónica (POTS, desregulación ortostática y solapamiento con PEM/ME-CFS) persisten tras resolverse el disparador agudo:

* **De NIB-BAT incorpora:** (1) el cuello de botella anatómico central en la **médula dorsolateral inferior** —complejo **Área Postrema** (sin barrera hematoencefálica intacta) + **Núcleo del Tracto Solitario (NTS)** (Blitshteyn, 2025)— donde convergen señales humorales, aferencias vagales C y microhipoperfusión vertebrobasilar; (2) la vulnerabilidad inmunogenética ligada al cromosoma X (**complejos XIST RNP**, Dou et al., 2024; brecha sexual clínica en Seeley et al., 2025); (3) el contraste entre ensayos anti-GPCR no estratificados (`BLOC`) y estratificados exploratorios (`reCOVer`, Hohberger et al., 2025) y el reconocimiento de la «disautonomía no-POTS» (*Am J Med* 2026); y (4) un subestudio exploratorio no invasivo de **espectroscopía 7T MRS troncoencefálica**.
* **De DNIVB conserva y blinda:** la biofísica periférica (RAAS/precarga, genética *TPSAB1/TPSB2* de $\text{H}\alpha\text{T}$, homeostasis muscular de $^{23}\text{Na}$ y separación IENFD/QSART), el **sistema dinámico 4D rápido-lento M3** (descartando la EDO escalar 1D de NIB-BAT), las **salvaguardas estrictas frente a PEM** (sin ejercicio programado ni *tilt* provocado en PEM+), la **exclusión de procedimientos invasivos o no validados** (bloqueo del ganglio estrellado, microcoágulos, SGLT2) y la desconfusión respiratoria de la taVNS.

**La evidencia humana actual justifica estudiar estos mecanismos candidatos, pero no demuestra la red causal acoplada.**

---

## 2. Resultados numéricos y formales reproducidos

| Análisis | Resultado verificado | Interpretación correcta |
|---|---:|---|
| Proceso generador simulado (Puerta 1) | Prevalencia **`0,407547`**; AUC **`0,807137`** | Propiedad matemática del modelo por cuadratura de Simpson, no datos de pacientes. |
| TOST de pendiente y de CITL | **`84,1 %`** y **`81,0 %`** marginales | Condicionales al proceso generador simulado ($N = 200$). |
| Ambos criterios TOST a la vez | **`68,35 %`** ($\text{MCSE} = 0,0104$) | Éxito conjunto inferior al 80 %; exige dimensionar $N$ para probabilidad conjunta real. |
| Equilibrios M3 base ($[0,1]^4$) | Tres hallados en malla (cero y crónico estables; silla intermedia) | Parámetros ilustrativos no ajustados a pacientes; búsqueda en malla sin unicidad global. |
| Sensibilidad local uno-a-uno | 28 casos: 23 admisibles, 5 violan capacidad; 15 desplazan $x_1^*$; 0 inestables | Robustez solo local sobre la malla evaluada, no evidencia fisiológica. |
| Formalización en Lean 4 + Suite CI | **18 pruebas unitarias**, 4 salidas exactas y 16 auditorías de axiomas | Lean verifica paramétricamente sobre `OrderedFieldInterface` (sin instancia $\mathbb{R}/\mathbb{Q}$, Maurer-Bretz solo para $H_3$). |

---

## 3. Estructura del programa metodológico propuesto

1. **Explicación (M3 unificado):** Cuatro estados acoplados en $[0,1]^4$ —$x_1$ hemodinámico/precarga ($\tau_1=2$ d), **$x_2$ bloqueo neuroinflamatorio AP–NTS y freno vagal ($\tau_2=14$ d)**, $x_3$ bioenergético muscular/axonal ($\tau_3=28$ d) y $x_4$ denervación de fibra fina ($\tau_4=180$ d)— que reconcilian la necesidad de solapamiento terapéutico (cruzar la separatriz del punto silla $\mathbf{x}^{(u)}$) con las distintas escalas biológicas, junto a tablas de falsación TOST cuyos márgenes deberán calibrarse metrológicamente.
2. **Detección candidata (D1a–D7):** Siete dominios periféricos/cerebrovasculares (IENFD, QSART, bioensayo IgG-GPCR condicionado a $\ge 48/50$ negativos en sanos y diferenciales por separado, LC-MS/MS Ang-(1-7)/Ang II, ddPCR *TPSAB1/TPSB2*, DTC $\Delta\text{CBFv}\%$ ajustado por $\text{EtCO}_2$, y $^{23}\text{Na}$-RM en reposo) más **D7 (7T MRS de médula dorsolateral AP–NTS)**.
3. **Intervenciones propuestas (condicionadas a revisión externa y piloto previo):** Especificación formal del factorial $2 \times 2$ desconfundido (piridostigmina $\times$ taVNS bajo respiración espontánea normocápnica, con opción de *gating* espiratorio pasivo sin respiración forzada a $0,1\text{ Hz}$), grafo cerrado $5 \times 5$ de Maurer-Bretz con regla direccional de sinergia ($\hat{\theta}_{\text{int}} < 0$), retirada aleatorizada con regímenes dinámicos IPW/IPCW y ensayo estratificado con SCIG en neuropatía con autoinmunidad documentada en laboratorio clínico.

---

## 4. Siguiente etapa obligatoria

1. Revisión externa independiente (clínica, ética, regulatoria, bioestadística, sistemas dinámicos y pacientes): [`docs/dossier-revision-externa.md`](../docs/dossier-revision-externa.md).
2. Piloto observacional de viabilidad antes de cualquier ensayo terapéutico: [`docs/protocolo-piloto-propuesto.md`](../docs/protocolo-piloto-propuesto.md).
3. Revisión bibliográfica sistemática completa y plan de análisis estadístico definitivo: [`docs/revision-bibliografica-inicial.md`](../docs/revision-bibliografica-inicial.md) y [`docs/revision-estadistica-modelo.md`](../docs/revision-estadistica-modelo.md).
