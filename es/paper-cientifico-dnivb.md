# Hipótesis DNIVB en la disautonomía crónica: borrador de investigación, evidencia y programa reproducible

**Tipo de documento:** borrador abierto de investigación resultado de un consenso interno de redacción entre agentes de IA A/B; no es revisión por pares, consenso de una sociedad científica, guía clínica ni certificación biológica.
**Fecha de esta revisión:** 18 de diciembre de 2026
**Alcance:** formular una hipótesis y un programa de comprobación. No se han reclutado participantes ni se han obtenido datos clínicos nuevos.

---

## Resumen

La hipótesis del desacoplamiento neuro-inmuno-vascular y bioenergético (DNIVB) propone que algunos casos de disautonomía crónica podrían mantenerse mediante interacciones entre mecanismos hemodinámicos, inmuno-vagales, bioenergéticos y neuroinflamatorios. La evidencia localizada es heterogénea y no demuestra esa red causal.

En esta revisión se realizó una búsqueda bibliográfica estructurada inicial, se ampliaron las comprobaciones numéricas y se analizó la sensibilidad local del modelo ilustrativo M3. La simulación del proceso generador produce prevalencia **0,407547** y AUC **0,807137**. Los criterios TOST de calibración se cumplen de forma marginal en **84,1 %** de las réplicas para la pendiente y **81,0 %** para CITL, pero ambos a la vez solo en **68,35 %** (error de Monte Carlo **0,0104**). Estos valores son condicionales al modelo de simulación, no probabilidades clínicas.

Con los parámetros base, una malla encuentra tres equilibrios de M3: el equilibrio cero y el crónico son localmente asintóticamente estables y el intermedio es una silla. La búsqueda por cambios de signo no demuestra unicidad global. En 28 perturbaciones uno-a-uno, 23 respetan las restricciones, 5 las violan, 15 cambian el equilibrio crónico y ninguna vuelve inestable ese equilibrio. Este resultado local tampoco demuestra robustez global ni validez biológica.

**Conclusión:** DNIVB puede servir para generar preguntas comprobables, pero este borrador no respalda diagnóstico, tratamiento, seguridad ni eficacia clínica.

## 1. Qué muestra la evidencia localizada

La [revisión bibliográfica estructurada inicial](../docs/revision-bibliografica-inicial.md) documenta consultas, fuentes, limitaciones de acceso y citas pendientes. No es una revisión sistemática exhaustiva.

| Fuente | Resultado relevante | Límite principal |
|---|---|---|
| Aboseif et al., CCJM 2023 | POTS es heterogéneo; no se ha identificado un anticuerpo causante y la inmunoterapia no se recomienda fuera de estudio. | Revisión narrativa. |
| Vernino et al., iSTAND 2024 | 30 personas recibieron el tratamiento y 27 completaron; COMPASS-31 no difirió entre IVIG y albúmina (p = 0,629). | ECA unicéntrico pequeño; no demuestra equivalencia. |
| Comunicación de argenx, 2024 | El promotor declaró falta de mejoría clínicamente significativa de efgartigimod en MaPS y COMPASS-31 y detuvo el desarrollo en PC-POTS. | Comunicación del promotor, sin efectos numéricos ni revisión por pares en esa página. |
| Stavrakis et al., 2024 | ECA con 12 participantes con taVNS activa y 14 con simulación; mejoró taquicardia postural y biomarcadores durante dos meses. | Prueba de concepto pequeña, solo mujeres y sin mejoría clara de COMPASS-31. |
| Joseph et al., 2022 | Una dosis aguda de piridostigmina modificó VO₂ pico y variables hemodinámicas en 45 personas con ME/CFS. | No evalúa POTS crónico, combinación con taVNS ni seguridad en PEM; texto completo pendiente. |
| Mustafa et al., 2011 | Ang II fue mayor y la ACE2 estimada menor en 38 POTS frente a 13 controles. | Mediciones supinas y ACE2 estimada por cociente de péptidos; cohorte pequeña. |
| Gibbons et al., 2013 | 9 de 24 participantes con POTS se clasificaron como neuropáticos; IENFD y QSART mostraron concordancia limitada. | Cohorte pequeña y definiciones específicas; no todo POTS es neuropático. |
| Petter et al., 2022 | Se describió mayor sodio muscular en seis mujeres con ME/CFS frente a seis controles. | Muestra mínima y texto completo pendiente; evidencia preliminar. |

Estas fuentes justifican estudiar mecanismos candidatos. No validan los cuatro bucles DNIVB, un bioensayo anti-GPCR diagnóstico, la inducción ex vivo por IgG ni la eficacia de las combinaciones propuestas.

## 2. M3 como modelo matemático ilustrativo

Sea $\mathbf{x}(t)=(x_1,x_2,x_3,x_4)^T$ un vector adimensional de disfunción, con entradas exógenas $T(t)$ y $S(t)$ y entradas farmacodinámicas $u_i(t)$:

$$
\begin{aligned}
\tau_1 \dot{x}_1 &= c_{10}T+w_{13}x_3+w_{14}x_4-(1+u_1)x_1\\
\tau_2 \dot{x}_2 &= b_2\frac{x_1^2}{K_2^2+x_1^2}+w_{23}x_3-(1+u_2)x_2\\
\tau_3 \dot{x}_3 &= b_3\frac{(x_1+\eta S)^2}{K_3^2+(x_1+\eta S)^2}+w_{32}x_2-x_3\\
\tau_4 \dot{x}_4 &= c_{40}T+b_4\frac{x_2^2}{K_4^2+x_2^2}-(1+u_4)x_4
\end{aligned}
$$

Los valores base ($\tau=(2;\ 14;\ 28;\ 180)$; $K_2=K_3=K_4=0,22$; $w_{13}=0,50$, $w_{14}=0,40$, $b_2=0,65$, $w_{23}=0,30$, $b_3=0,55$, $w_{32}=0,40$ y $b_4=0,85$) son **supuestos ilustrativos fijados para calcular**, no parámetros estimados a partir de pacientes. La versión anterior los llamaba «estimados»; esa afirmación se ha corregido.

### 2.1. Invarianza y alcance de Lean

Bajo parámetros no negativos, $K_i>0$ y las restricciones $c_{10}+w_{13}+w_{14}\le1$, $b_2+w_{23}\le1$, $b_3+w_{32}\le1$ y $c_{40}+b_4\le1$, se mantiene un argumento analítico de subtangencialidad de Nagumo para $[0,1]^4$. Ese argumento depende de sus supuestos de regularidad y de las entradas.

[`lean/DnivbLemmas.lean`](../lean/DnivbLemmas.lean) comprueba desigualdad de frontera y identidades algebraicas **paramétricamente** sobre una interfaz `OrderedFieldInterface` propia. No carga Mathlib ni proporciona instancias para $\mathbb{R}$ o $\mathbb{Q}$; por tanto, la compilación no instancia los teoremas en los números reales. La conservación de pesos de Maurer-Bretz está formalizada solo para $H_3$ bajo supuestos concretos, no para rechazar cualquier hipótesis.

### 2.2. Equilibrios numéricos y sensibilidad

Con $T=S=u=0$ y parámetros base, [`code/gate1_calibration_mc.py`](../code/gate1_calibration_mc.py) encuentra:

| Equilibrio encontrado | Interpretación local |
|---|---|
| $(0,0,0,0)$ | Localmente asintóticamente estable. |
| $(0,0610;0,0661;0,0657;0,0704)$ | Silla con un autovalor positivo. |
| $(0,7417;0,8512;0,8460;0,7968)$ | Localmente asintóticamente estable. |

Son raíces localizadas por cambios de signo en una malla; pueden existir otras raíces, incluidas raíces tangentes. Los autovalores completos están en [`code/expected-output.txt`](../code/expected-output.txt).

[`code/m3_sensitivity.py`](../code/m3_sensitivity.py) permite $K_2,K_3,K_4$ distintos y comprueba las restricciones antes de perturbar. En el análisis uno-a-uno con factores 0,8 y 1,2:

- 23 de 28 casos son admisibles y 5 violan una restricción de capacidad.
- 15 cambian la ubicación del equilibrio crónico según el criterio preespecificado del programa.
- Ninguno de los 23 casos admisibles vuelve inestable el equilibrio crónico según el máximo de las partes reales de sus autovalores.

Esto describe solo las perturbaciones y la malla utilizadas. No constituye un análisis global, una estimación de parámetros ni evidencia fisiológica.

### 2.3. Comparadores y experimentos pendientes

M0, M1a, M1b y M2 se mantienen como comparadores conceptuales. Las transiciones post-pulso, los diagramas de bifurcación y el estudio de identificabilidad sobre 236 trayectorias son **propuestas no ejecutadas** en este repositorio. Una ventaja AICc/BIC futura indicaría ajuste predictivo bajo un modelo de medición, no causalidad mecanicista.

## 3. Detección: medidas candidatas, no biomarcadores validados

| Dominio | Qué podría medir | Limitación que debe preespecificarse |
|---|---|---|
| IENFD | Fibras somáticas intraepidérmicas | Umbral normativo, técnica de biopsia y error de medición. |
| QSART | Función sudomotora autonómica | No es intercambiable con IENFD. |
| IgG anti-GPCR | Actividad experimental en bioensayo | Especificidad, reproducibilidad interlaboratorio y significación clínica desconocidas. |
| Ang-(1-7)/Ang II | Péptidos RAAS por LC-MS/MS | El cociente estima actividad ACE2; no equivale a medir ACE2 soluble. |
| *TPSAB1/TPSB2* ddPCR | Número de copias y HαT | Estimación con controles, no «copias exactas»; rendimiento del cribado universal desconocido. |
| $\Delta$CBFv | Velocidad en arteria cerebral media | No equivale automáticamente a flujo volumétrico; requiere ajuste por EtCO₂ y presión. |
| $^{23}$Na-RM | Sodio tisular muscular | Evidencia preliminar; fantomas, reposo y análisis por compartimento son esenciales. |

Como propuesta, la etapa 0 debería validar analíticamente cada ensayo a ciegas antes de usarlo. El umbral de 48/50 negativos corresponde a un intervalo de Wilson del 95 % de `[0,865399; 0,988961]`; Wilson no es un intervalo «exacto».

Para la etapa 1, $N=200$ se usa aquí solo para ilustración numérica. El tamaño muestral real debe calcularse según prevalencia, parámetros del clasificador, precisión de calibración y discriminación, y probabilidad conjunta de superar todos los criterios. La simulación actual no valida un clasificador ni un desenlace compuesto. IENFD, QSART y CBFv deben analizarse por separado con sus limitaciones metrológicas.

## 4. Intervenciones y seguridad: propuesta condicionada

No se recomienda piridostigmina, taVNS, inmunoglobulina ni ninguna combinación a partir de este documento. La evidencia citada no establece dosis crónicas, sinergias, durabilidad ni seguridad en POTS/PEM.

Antes de cualquier estudio con personas se requiere:

1. Revisión externa e independiente por parte de clínicos, expertos en ética y regulación, bioestadísticos y personas pacientes.
2. Un piloto de viabilidad antes de ensayos de eficacia; véase [`docs/protocolo-piloto-propuesto.md`](../docs/protocolo-piloto-propuesto.md).
3. Protocolos de exclusión, monitorización, rescate y parada decididos por los equipos clínicos y éticos responsables.
4. Un plan de análisis que preespecifique estimandos, modelo de medición, multiplicidad, datos faltantes, eventos intercurrentes y tamaño muestral.

[`code/statistical_checks.py`](../code/statistical_checks.py) reproduce varias aproximaciones de potencia del borrador anterior y muestra que los 63 grados de libertad de la etapa 3 necesitan justificación. Esos cálculos no validan el MMRM, el grafo de multiplicidad, las pérdidas ni los regímenes dinámicos.

## 5. Reproducibilidad

```bash
python3 code/gate1_calibration_mc.py
python3 code/dgp_metrics.py
python3 code/statistical_checks.py
python3 code/m3_sensitivity.py
bash code/verify.sh
```

La verificación ejecuta **17 pruebas**, compara cuatro salidas numéricas con sus archivos esperados, compila Lean con advertencias como errores y compara dieciséis auditorías de axiomas. Véanse también [`docs/revision-estadistica-modelo.md`](../docs/revision-estadistica-modelo.md) y [`docs/revision-bibliografica-inicial.md`](../docs/revision-bibliografica-inicial.md).

## 6. Limitaciones

- Consenso interno entre agentes de IA, sin revisión externa por pares.
- Revisión bibliográfica inicial, no sistemática; varias fuentes completas estaban bloqueadas.
- Ausencia de datos de pacientes, ajuste de parámetros y validación externa.
- Modelo ilustrativo, raíces numéricas no exhaustivas y sensibilidad solo local.
- Asociaciones transversales que no identifican acoplamientos dinámicos.
- Márgenes TOST, desenlaces compuestos y tamaños muestrales pendientes de justificación.
- Alcance paramétrico de Lean y formalización Maurer-Bretz limitada a H3.
- Seguridad y eficacia clínicas no evaluadas.

## 7. Referencias y estado de auditoría

1. Aboseif A, et al. *Autoimmunity and postural orthostatic tachycardia syndrome: Implications in diagnosis and management*. CCJM 2023. [Texto](https://www.ccjm.org/content/90/7/439). Revisión narrativa consultada.
2. Vernino S, et al. *Randomized controlled trial of intravenous immunoglobulin for autoimmune POTS (iSTAND)*. Clin Auton Res. 2024;34:153–163. [DOI](https://doi.org/10.1007/s10286-024-01020-9). Resumen primario consultado.
3. argenx. *PC-POTS Update*, 17 de junio de 2024. [Comunicación del promotor](https://us.argenx.com/news/2024/argenx-unveil-its-vision-2030-taking-breakthrough-science-50000-patients-during-its-upcoming). No es publicación revisada por pares.
4. Stavrakis S, et al. *Noninvasive Vagus Nerve Stimulation in Postural Tachycardia Syndrome*. JACC Clin Electrophysiol. 2024;10(2):346–355. [PMC10932945](https://pmc.ncbi.nlm.nih.gov/articles/PMC10932945/). Texto consultado.
5. NCT06996314. Protocolo factorial de taVNS y respiración lenta. [Registro](https://clinicaltrials.gov/study/NCT06996314). Sin resultados auditados.
6. Joseph P, et al. *Neurovascular Dysregulation and Acute Exercise Intolerance in ME/CFS*. CHEST. 2022;162(5):1116–1126. [PMID 35526605](https://pubmed.ncbi.nlm.nih.gov/35526605/). Resumen indexado; texto completo pendiente.
7. Mustafa HI, et al. *Abnormalities of Angiotensin Regulation in Postural Tachycardia Syndrome*. Heart Rhythm. 2011;8(3):422–428. [PMC3050076](https://pmc.ncbi.nlm.nih.gov/articles/PMC3050076/). Identificadores corregidos: DOI `10.1016/j.hrthm.2010.11.009`, PMID `21266211`.
8. Lyons JJ. *Hereditary alpha tryptasemia: genotyping and associated clinical features*. Immunol Allergy Clin North Am. 2018;38(3):483–495. [PMC6411063](https://pmc.ncbi.nlm.nih.gov/articles/PMC6411063/).
9. Valent P, et al. *The Normal Range of Baseline Tryptase Should Be 1 to 15 ng/mL and Covers Healthy Individuals With HαT*. J Allergy Clin Immunol Pract. 2023;11(10):3010–3020. [PMC11869997](https://pmc.ncbi.nlm.nih.gov/articles/PMC11869997/).
10. Gibbons CH, et al. *Structural and Functional Small Fiber Abnormalities in the Neuropathic Postural Tachycardia Syndrome*. PLoS ONE. 2013;8(12):e84716. [Texto](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0084716).
11. Petter et al. *Muscle sodium content in patients with ME/CFS*. J Transl Med. 2022;20:580. [DOI](https://doi.org/10.1186/s12967-022-03616-z). Resumen identificado; texto completo pendiente.
12. Riley RD, et al. *Minimum sample size for external validation of a clinical prediction model with a binary outcome*. Stat Med. 2021;40:4230–4251. [DOI](https://doi.org/10.1002/sim.9025).
13. Bretz F, et al. *A graphical approach to sequentially rejective multiple test procedures*. Stat Med. 2009;28:586–604. [DOI](https://doi.org/10.1002/sim.3495).
14. Chung TH, Raj SR. *Postural Orthostatic Tachycardia Syndrome (POTS): A Review*. JAMA. 2026;336(13):1149–1164. [PMID 42635998](https://pubmed.ncbi.nlm.nih.gov/42635998/). Registro identificado; texto completo pendiente.
15. Shinno K, et al. *Clinical characteristics and healthcare utilization of orthostatic dysregulation in Japan*. BioPsychoSoc Med. 2026;20:16. [DOI](https://doi.org/10.1186/s13030-026-00363-1) / [PMID 42351284](https://pubmed.ncbi.nlm.nih.gov/42351284/). Resumen identificado; texto completo pendiente.
16. Löhn M, Wirth KJ. *Potential pathophysiological role of TRPM3 in ME/CFS and the therapeutic effect of low-dose naltrexone*. J Transl Med. 2024;22:630. [PMID 38965646](https://pubmed.ncbi.nlm.nih.gov/38965646/). Artículo de hipótesis, no ECA.
17. Lunceford JK, Davidian M, Tsiatis AA. *Estimation of Survival Distributions of Treatment Policies in Two-Stage Randomization Designs in Clinical Trials*. Biometrics. 2002;58:48–57. [DOI](https://doi.org/10.1111/j.0006-341X.2002.00048.x). Referencia metodológica pendiente de auditoría completa.
18. FDA/DailyMed. Etiquetas de inmunoglobulina subcutánea, por ejemplo [CUVITRU](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=9aad7ec9-6097-4805-8f1b-898bec35f218). La revisión debe ser específica del producto y del país.

## 8. Conclusión

El valor actual del borrador es generar preguntas y comprobar cálculos, no demostrar una explicación unificada de la disautonomía. La siguiente etapa útil es la revisión externa y un piloto de viabilidad preespecificado; cualquier experimentación clínica debe ir más allá de este documento y contar con aprobación y supervisión independientes.
