# Marco Unificado DNIVB–BAT en la Disautonomía Crónica: Borrador de Investigación, Síntesis Crítica de Evidencia y Programa Metodológico Reproducible

**Tipo de documento:** borrador abierto de investigación resultado de un consenso interno de redacción y auditoría entre agentes de IA (integrando la hipótesis periférico-sistémica **DNIVB** y la hipótesis central-troncoencefálica **NIB-BAT**); **no** es revisión externa por pares, consenso de una sociedad científica, guía de práctica clínica ni certificación biológica o clínica.  
**Fecha de esta revisión:** 18 de diciembre de 2026  
**Alcance:** formular una hipótesis integrada y un programa metodológico reproducible para su contraste futuro. No se han reclutado participantes, no se han obtenido datos clínicos nuevos y no se recomienda ningún diagnóstico ni tratamiento a partir de este texto.

---

## Resumen

Las hipótesis de **Desacoplamiento Neuro-Inmuno-Vascular y Bioenergético (DNIVB)** y de **Bloqueo Alostático Troncoencefálico (NIB-BAT)** abordan de forma complementaria la persistencia de la disautonomía crónica (síndrome de taquicardia postural ortostática [POTS], desregulación ortostática pediátrica y disautonomía posinfecciosa con o sin malestar posesfuerzo [PEM]). Mientras DNIVB detalla los mecanismos periféricos (eje RAAS/precarga, alfa-triptasemia hereditaria, homeostasis iónica muscular $\text{Na}^+$/NCX y neuropatía de fibras finas) y una formalización dinámica de cuatro escalas temporales (**M3**), NIB-BAT aporta la predisposición inmunogenética ligada al cromosoma X y un cuello de botella anatómico central en la **médula dorsolateral inferior** (complejo **Área Postrema–Núcleo del Tracto Solitario [AP–NTS]**). La evidencia humana localizada respalda estudiar estos mecanismos como candidatos, pero es heterogénea y **no demuestra la red causal acoplada propuesta**.

En esta síntesis unificada (**DNIVB–BAT**) se auditan e integran ambos marcos filtrando intervenciones invasivas o no validadas y restaurando la especificación matemática completa de los diseños propuestos en correspondencia directa con las verificaciones computacionales del repositorio. La cuadratura determinista del proceso generador ilustrativo de Puerta 1 produce una prevalencia de **`0,407547`** y un AUC de **`0,807137`**. Bajo simulación Monte Carlo ($N = 200$, $2.000$ réplicas, `seed = 20261218`), los criterios TOST de calibración se cumplen de forma marginal en **`84,1 %`** (pendiente) y **`81,0 %`** (CITL), pero **conjuntamente en `68,35 %`** (error estándar de Monte Carlo **`0,0104`**), valores condicionales al modelo simulado y no probabilidades clínicas. Con parámetros base ilustrativos, una búsqueda en malla sobre M3 localiza tres equilibrios en $[0,1]^4$ (cero y crónico localmente asintóticamente estables; intermedio tipo silla con un autovalor positivo, sin demostración de unicidad global), manteniéndose estable el equilibrio crónico en los 23 casos admisibles de 28 perturbaciones locales uno-a-uno.

**Conclusión:** El marco unificado DNIVB–BAT permite conectar hipótesis neuroanatómicas centrales y biofísicas periféricas bajo un programa falsable y computacionalmente reproducible, cuya eventual traslación exige revisión externa independiente y un piloto observacional de viabilidad previo a cualquier ensayo clínico.

---

## 1. Integración Conceptual DNIVB–BAT y Evidencia Humana Localizada

### 1.1. Arquitectura Etiopatogénica Unificada (Hipótesis Generadora)

La síntesis DNIVB–BAT articula tres niveles hipotéticos que conectan ambos documentos previos:

1. **Terreno permisivo multiescala (cuatro ejes candidatos de vulnerabilidad):**
   - *Inmunogenética del cromosoma X y brecha sexual:* El marcado predominio femenino en POTS (80–90 %) se ha asociado en registros clínicos a mayor carga sintomática y mayor retraso diagnóstico (Seeley et al., 2025; COMPASS-31 de $50,5 \pm 13,7$ en mujeres frente a $42,4 \pm 16,4$ en varones). A nivel mecanístico general en autoinmunidad, los complejos ribonucleoproteicos **XIST** (Dou et al., 2024) y el escape parcial de inactivación del X (*TLR7*, *IRAK1*) promueven respuestas humorales sesgadas por sexo, si bien su papel causal directo en POTS sigue siendo una hipótesis no demostrada.
   - *Biomecánica conectiva y capacitancia venosa:* La hipermovilidad del tejido conectivo (hEDS/HSD) incrementa la distensibilidad venosa esplácnica y se solapa en subgrupos clínicos con inestabilidad craneocervical y neuropatía de fibras pequeñas (descritos en propuestas recientes de agrupación fenotípica como *Neuro-EDS*).
   - *Umbral mastocitario genético ($\text{H}\alpha\text{T}$):* Variación en el número de copias $\alpha/\beta$-triptasa en *TPSAB1/TPSB2* (Lyons, 2018; Valent et al., 2023), presente incluso con triptasa basal $\le 8\text{ ng/mL}$.
   - *Reserva autonómica neurodesarrollativa y circadiana:* Alta coocurrencia de trastornos del sueño (10,2 %) y condiciones del neurodesarrollo (TEA/TDAH, 7,1 %) observada en desregulación ortostática pediátrica (Shinno et al., 2026; $n = 7.213$).
2. **Convergencia anatómica y molecular de desencadenantes (Puerta Periférica RAAS + Cuello de Botella AP–NTS):**
   - A nivel periférico, infecciones o estresores inflamatorios pueden coexistir con alteraciones del eje **Angiotensina II / ACE2 / Ang-(1-7)** y supresión paradójica de renina-aldosterona (Mustafa et al., 2011).
   - A nivel central, incorporando la hipótesis de localización de Blitshteyn (2025), disparadores heterogéneos convergerían sobre la **médula dorsolateral inferior**, donde confluyen el **Área Postrema** (órgano circunventricular desprovisto de barrera hematoencefálica intacta, permeable a citoquinas, mediadores mastocitarios e IgG circulantes), el **Núcleo del Tracto Solitario (NTS)** (receptor primario de aferencias barorreceptoras y fibras C vagales) y los núcleos eferentes vagales (**DMV / Núcleo Ambiguo**), vulnerables también a hipoperfusión microcirculatoria vertebrobasilar.
3. **Filtro crítico de elementos excluidos en la unificación:**
   - Se descarta la ecuación diferencial escalar 1D de NIB-BAT (no autónoma e incapaz de separar escalas temporales dispares) en favor del sistema 4D **M3**.
   - Se excluyen de cualquier protocolo base propuesto el **bloqueo del ganglio estrellado (SGB)** (procedimiento cervical invasivo sin ECA controlados con simulación en POTS y con atribución bibliográfica imprecisa en el borrador NIB-BAT), así como hipótesis terapéuticas o diagnósticas aún no estandarizadas en POTS (**microcoágulos fibrinoamiloides**, **inhibidores SGLT2** y **postbióticos**).
   - Se mantiene la **exclusión estricta de ejercicio programado y de pruebas de mesa basculante (*tilt*) provocadas en participantes con PEM/ME-CFS**, rechazando su uso como criterio universal sin estratificación de seguridad.

### 1.2. Resumen de la Evidencia Localizada y sus Límites

La [revisión bibliográfica estructurada inicial](../docs/revision-bibliografica-inicial.md) documenta las fuentes consultadas y las limitaciones de acceso; **no es una revisión sistemática exhaustiva**.

| Fuente | Hallazgo relevante | Límite principal para DNIVB–BAT |
|---|---|---|
| Sivakoti et al., *Am J Med* 2026 | Consenso Delphi internacional (40 expertos; 92,5–100 % de acuerdo) que reconoce mecanismos múltiples y la categoría de «disautonomía no-POTS». | Consenso de expertos (registro identificado, texto completo pendiente); no valida un modelo dinámico. |
| Seeley et al., *Eur J Cardiovasc Nurs* 2025 | Registro Australiano de POTS: mayor COMPASS-31 ($50,5$ vs. $42,4$) y mayor retraso diagnóstico en mujeres. | Estudio observacional de registro; no identifica mecanismos moleculares. |
| Dou et al., *Cell* 2024 | Los complejos RNP de *Xist* promueven autoinmunidad sesgada al sexo femenino en modelos murinos y cohortes autoinmunes. | No evalúa específicamente POTS ni disautonomía; extrapolación hipotética. |
| Blitshteyn, *Biomedicines* 2025 | Propone la neuroinflamación en la médula dorsolateral inferior (AP–NTS) como localización central en POTS y Long COVID. | Artículo de hipótesis/revisión conceptual, sin demostración por neuroimagen prospectiva. |
| Aboseif et al., *CCJM* 2023 | POTS es heterogéneo; no hay anticuerpo causal establecido y no se recomienda inmunoterapia fuera de ensayos. | Revisión narrativa. |
| Vernino et al., *iSTAND* 2024 | ECA ($n = 30$ tratados): sin diferencia significativa en COMPASS-31 entre IVIG y albúmina ($p = 0,629$). | Muestra pequeña unicéntrica; indica ausencia de superioridad demostrada, no equivalencia. |
| argenx, junio 2024 (`NCT05633407`) | El promotor comunicó ausencia de mejoría clínicamente relevante con efgartigimod en PC-POTS e interrumpió el desarrollo. | Comunicación empresarial sin publicación primaria revisada por pares auditada aquí. |
| Hohberger et al., *eClinicalMedicine* 2025 vs. BLOC (`NCT05911009`) | En `reCOVer` (Fase IIa cruzado, $n = 30$ Post-COVID seleccionados por GPCR-fAAbs), rovunaptabin mejoró escalas secundarias de fatiga, mientras el Fase 2 más amplio BLOC comunicó resultados primarios negativos en nov 2024. | `reCOVer` es exploratorio, pequeño, en síndrome post-COVID general (no específico de POTS) y sobre criterios secundarios. |
| RECOVER-AUTONOMIC Ivabradina (`NCT06305780`) | Informes del ensayo plataforma indican reducción de FC ortostática sin superioridad sintomática global frente a placebo. | Confirma que frenar solo el nodo sinusal es insuficiente; publicación primaria completa pendiente de auditoría. |
| Stavrakis et al., 2024 | ECA sham-controlado ($12$ taVNS activa / $14$ sham, 2 meses): redujo taquicardia postural y citoquinas. | Muestra pequeña, solo mujeres y sin cambio claro en COMPASS-31. |
| Joseph et al., *CHEST* 2022 | Dosis única aguda de piridostigmina (60 mg) mejoró $\text{VO}_2$ pico y precarga en iCPET en 45 personas con ME/CFS. | Estudio agudo en ME/CFS; no establece eficacia crónica en POTS ni seguridad combinada. |
| Mustafa et al., *Heart Rhythm* 2011 | Mayor Ang II y menor cociente Ang-(1-7)/Ang II estimado en 38 POTS frente a 13 controles. | Cohorte pequeña en supino; no demuestra un bucle causal cerrado. |
| Gibbons et al., *PLoS ONE* 2013 | 9/24 POTS clasificados como neuropáticos; concordancia limitada entre IENFD y función sudomotora. | Muestra pequeña; justifica medir IENFD y QSART por separado. |
| Petter et al., *J Transl Med* 2022 | Mayor contenido de $^{23}\text{Na}$ muscular por RM en 6 mujeres con ME/CFS frente a 6 controles. | Muestra mínima ($n = 12$); evidencia estrictamente preliminar. |

---

## 2. Pilar I — Explicación: Modelo Ilustrativo 4D Unificado (M3) y Falsación Propuesta

### 2.1. Reinterpretación Anatómico-Fisiológica de M3 y Conciliación Dinámica

Sea $\mathbf{x}(t) = (x_1, x_2, x_3, x_4)^T$ un vector adimensional de disfunción con pulso desencadenante exógeno normalizado $T(t) \in [0, 1]$, carga ortostática exógena $S(t) \ge 0$ y entradas farmacodinámicas $u_1(t), u_2(t), u_4(t) \ge 0$:

$$
\begin{aligned}
\tau_1 \frac{dx_1}{dt} &= c_{10} T(t) + w_{13} x_3 + w_{14} x_4 - (1 + u_1(t)) x_1 \\
\tau_2 \frac{dx_2}{dt} &= b_2 \frac{x_1^2}{K_2^2 + x_1^2} + w_{23} x_3 - (1 + u_2(t)) x_2 \\
\tau_3 \frac{dx_3}{dt} &= b_3 \frac{(x_1 + \eta S(t))^2}{K_3^2 + (x_1 + \eta S(t))^2} + w_{32} x_2 - x_3 \\
\tau_4 \frac{dx_4}{dt} &= c_{40} T(t) + b_4 \frac{x_2^2}{K_4^2 + x_2^2} - (1 + u_4(t)) x_4
\end{aligned}
$$

En el marco unificado DNIVB–BAT, las cuatro variables de estado integran explícitamente los nodos periféricos y el nodo central troncoencefálico:
* **$x_1(t)$ ($\tau_1 = 2\text{ días}$):** Déficit hemodinámico de precarga venosa, desregulación RAAS/endotelial y microhipoperfusión ortostática (Nodo 3 de NIB-BAT / Bucle 1 de DNIVB).
* **$x_2(t)$ ($\tau_2 = 14\text{ días}$):** **Bloqueo neuroinflamatorio del complejo troncoencefálico AP–NTS** y supresión resultante del reflejo antiinflamatorio colinérgico vagal vía $\alpha_7\text{nAChR}$ (Nodo 1 de NIB-BAT / Bucle 2 de DNIVB).
* **$x_3(t)$ ($\tau_3 = 28\text{ días}$):** Estrés bioenergético celular y microvascular —sobrecarga muscular de $\text{Na}^+_i$/modo inverso NCX asociada a PEM e hipoxia mitocondrial de fibras amielínicas— (Nodo 4 metabólico de NIB-BAT / Bucle 3 de DNIVB).
* **$x_4(t)$ ($\tau_4 = 180\text{ días}$):** Denervación estructural lenta de fibras pequeñas (somáticas IENFD y autonómicas sudomotoras/vasomotoras QSART) y persistencia humoral/mastocitaria (Nodos 2/4 estructurales de NIB-BAT).

**Conciliación entre sincronización (NIB-BAT) y múltiples escalas temporales (DNIVB):** En un sistema 4D acoplado como M3, si el estado reside en el atractor crónico $\mathbf{x}^{(c)}$, una intervención breve sobre un único nodo rápido (p. ej., $u_1 > 0$ aislado mientras $w_{13} x_3 + w_{14} x_4$ permanecen elevados) no logra empujar la trayectoria al otro lado de la variedad estable del punto silla $\mathbf{x}^{(u)}$, explicando formalmente la tesis de **solapamiento sincronizado** de NIB-BAT sin asumir que la secuencialidad clínica esté demostrada. Al mismo tiempo, la jerarquía $\tau_1 < \tau_2 < \tau_3 \ll \tau_4$ refleja que la amortiguación hemodinámica y vagal ocurre en días-semanas, mientras la remodelación axonal requiere meses.

Los valores base ($\tau = [2, 14, 28, 180]$; $K_2 = K_3 = K_4 = 0,22$; $w_{13} = 0,50$, $w_{14} = 0,40$, $b_2 = 0,65$, $w_{23} = 0,30$, $b_3 = 0,55$, $w_{32} = 0,40$, $b_4 = 0,85$; $c_{10} = 0,10$, $c_{40} = 0,15$) son **supuestos ilustrativos fijados para simulación**, no parámetros estimados a partir de pacientes.

### 2.2. Invarianza, Alcance Exacto de Lean 4, Equilibrios y Sensibilidad Local

Bajo parámetros no negativos ($K_i > 0$) y las cuatro restricciones convexas $c_{10}+w_{13}+w_{14} \le 1$, $b_2+w_{23} \le 1$, $b_3+w_{32} \le 1$ y $c_{40}+b_4 \le 1$, se cumple analíticamente la condición de subtangencialidad de Nagumo en las ocho caras de $[0, 1]^4$ (con desigualdad débil $\le 0$ y posible tangencia en $x_1 = 1$, y desigualdad estricta $< 0$ en $x_2, x_3, x_4 = 1$ cuando $b_i > 0$).

* **Alcance formal de Lean 4:** [`lean/DnivbLemmas.lean`](../lean/DnivbLemmas.lean) verifica sin `sorry` ni axiomas propios esas ocho desigualdades de frontera, las identidades algebraicas del diseño factorial $2 \times 2$ y la conservación de pesos tras rechazar $H_3$ de forma **paramétrica** sobre una interfaz propia `OrderedFieldInterface`. No importa Mathlib ni define instancias concretas para $\mathbb{R}$ o $\mathbb{Q}$, ni generaliza Maurer-Bretz a un nodo arbitrario.
* **Equilibrios numéricos y sensibilidad local ([`code/gate1_calibration_mc.py`](../code/gate1_calibration_mc.py) y [`code/m3_sensitivity.py`](../code/m3_sensitivity.py)):** Con $T = S = u = 0$, la búsqueda en malla ($10.000$ pasos, protegida frente a doble conteo en nodos exactos) encuentra tres puntos fijos en $[0,1]^4$:
  - $\mathbf{x}^{(0)} = (0, 0, 0, 0)$: localmente asintóticamente estable (autovalores `[-0.00556, -0.02857, -0.07857, -0.50000]`).
  - $\mathbf{x}^{(u)} = (0,0610;\; 0,0661;\; 0,0657;\; 0,0704)$: silla inestable con 1 autovalor positivo y 3 negativos (`[+0.01289, -0.01631, -0.08978, -0.51949]`).
  - $\mathbf{x}^{(c)} = (0,7417;\; 0,8512;\; 0,8460;\; 0,7968)$: localmente asintóticamente estable (`[-0.00549, -0.02550, -0.07976, -0.50194]`).
  En el análisis local uno-a-uno ($\times 0,8$ y $\times 1,2$ sobre 14 parámetros = 28 casos), 23 casos respetan las restricciones de capacidad, 5 las violan, 15 desplazan la coordenada crónica $x_1^*$ y ninguno de los 23 admisibles vuelve inestable el equilibrio crónico. Esto no demuestra unicidad global de raíces, robustez global ni validez fisiológica.
* **Modelos comparadores y experimentos pendientes:** M0 (lineal 1D), M1a (4D estrictamente lineal sin histéresis), M1b (4D Michaelis-Menten $n = 1$ no cooperativo) y M2 (1D biestable autónomo) son comparadores conceptuales; las simulaciones post-pulso (S1), diagramas de bifurcación 2D (S2) e identificabilidad práctica sintética (S3) son **análisis propuestos pendientes de implementación**.

### 2.3. Matriz Propuesta de Contraste Empírico por Bucle (Con Límites de Identificabilidad)

Como hipótesis operativas para estudios futuros —reconociendo expresamente que **una correlación transversal no identifica por sí sola acoplamientos dinámicos $w_{ij}$** y que **los márgenes TOST propuestos son umbrales heurísticos iniciales que requieren justificación metrológica y control de multiplicidad** antes de un protocolo definitivo— se preespecifican los siguientes contrastes candidatos:

| Bucle / Nodo Unificado | Variable en M3 | Observable Candidato | Margen TOST Ilustrativo (IC 90 %) que Refutaría Asociación Relevante | Análisis Etiquetados como **Exploratorios** |
|---|---|---|---|---|
| **Bucle 1 (Precarga / Microperfusión)** | $x_1$ ($w_{14}, w_{13}$) | $y_1$: $\Delta\text{FC}_{\text{orto}}$ basal; $y_4$: déficit IENFD/QSART; $y_3$: $^{23}\text{Na}$-RM en reposo | Correlación parcial $(y_4, y_1)$ con IC 90 % dentro de $[-0,20;\; +0,20]$ o $(y_3, y_1)$ dentro de $[-0,30;\; +0,30]$. | Cociente Ang-(1-7)/Ang II vs. natriuresis 24 h; respuesta a piridostigmina (colinérgico ganglionar pleiotrópico, no selectivo de precarga). |
| **Bucle 2 (Nodo Troncoencefálico AP–NTS / Freno Vagal)** | $x_2$ ($u_2, w_{32}$) | $y_2$: índice vagal-inflamatorio ($\log\text{IL-6}/\text{TNF-}\alpha$ y RMSSD espontáneo $\ge 4$ h post-sesión); subestudio **7T MRS en AP–NTS** | Efecto de taVNS frente a *sham* sobre $y_2$ en Sem 16 con IC 90 % dentro de $[-0,25\text{ DE};\; +0,25\text{ DE}]$; o sobre DSQ-PEM dentro de $[-0,20\text{ DE};\; +0,20\text{ DE}]$ si hubo *target engagement* ($\Delta y_2 \le -0,35\text{ DE}$). | Correlación de metabolitos gliales en **7T MRS de médula dorsolateral (AP–NTS)** con COMPASS-31 y RMSSD (Predicción 1 de NIB-BAT). |
| **Bucle 3 (Bioenergético Muscular / Axonal en PEM)** | $x_3$ | $y_3$: $^{23}\text{Na}$-RM muscular en **reposo supino** y bioensayo *ex vivo* en miotubos | Diferencia estandarizada POTS+PEM vs. controles en $^{23}\text{Na}$-RM en reposo dentro de $[-0,45\text{ DE};\; +0,45\text{ DE}]$ **y** *ex vivo* dentro de $[-0,35\text{ DE};\; +0,35\text{ DE}]$. | Respuesta post-*tilt* en $^{23}\text{Na}$-RM (restringida exclusivamente a participantes sin PEM y controles sanos). |
| **Bucle 4 (Hemodinámica Cerebrovascular)** | Salida acoplada $y_{\text{CBF}} = h(x_1, x_2)$ *(sin EDO $x_5$ propia)* | $\Delta\text{CBFv}\%$ ortostática en ACM por DTC ajustada por $\text{EtCO}_2$ continuo y PAM | Diferencia ajustada en $\Delta\text{CBFv}\%$ entre presencia y ausencia de disfunción cognitiva ortostática aguda dentro de $[-4,0\%;\; +4,0\%]$. | Mediación longitudinal exploratoria del cambio sintomático en Etapa 2 a través de $\Delta\text{CBFv}\%$. |

---

## 3. Pilar II — Detección: Medidas Candidatas y Validación Analítica/Externa Propuesta

### 3.1. Siete Dominios Candidatos Core + Subestudio Troncoencefálico Exploratorio

Ninguna de las medidas siguientes constituye hoy un biomarcador diagnóstico validado para estratificar tratamiento en POTS; se formulan como **dominios candidatos desagregados**:

1. **D1a — Fibras somáticas intraepidérmicas (IENFD):** Biopsia punch distal; requiere umbral normativo por edad/sexo y control de variabilidad técnica.
2. **D1b — Función sudomotora autonómica (QSART):** Complementaria y **no intercambiable** con D1a (Gibbons et al., 2013).
3. **D2 — Actividad experimental IgG anti-GPCR:** Bioensayo celular con IgG purificada; utilidad clínica y reproducibilidad interlaboratorio aún no establecidas (Aboseif et al., 2023).
4. **D3 — Cociente peptidérgico Ang-(1-7)/Ang II (LC-MS/MS con inhibidores inmediatos de proteasas):** Estima equilibrio funcional RAAS/ACE2; no equivale a medir ACE2 soluble directa.
5. **D4 — Genotipado *TPSAB1/TPSB2* por ddPCR multiplex:** Estimación controlada de copias $\alpha$ y $\beta$ sin exigir triptasa basal $> 8\text{ ng/mL}$ (Lyons, 2018; Valent et al., 2023), registrando triptasa y *KIT* D816V como covariables; el rendimiento del cribado universal en POTS es desconocido.
6. **D5 — Velocidad cerebrovascular ortostática ($\Delta\text{CBFv}\%$ por DTC):** Requiere registro simultáneo de $\text{EtCO}_2$ y presión arterial; mide velocidad lineal en ACM, no flujo volumétrico absoluto.
7. **D6 — Sodio tisular muscular ($^{23}\text{Na}$-RM 3T en reposo supino):** Evidencia preliminar ($n = 12$ en Petter et al., 2022); exige fantomas externos y análisis en reposo.
8. **D7 — Neuroimagen espectroscópica troncoencefálica (Subestudio exploratorio NIB-BAT):** **Espectroscopía por RM de alto campo (7T MRS)** focalizada en médula dorsolateral inferior (complejo AP–NTS; cocientes mio-inositol/creatina y colina/creatina como proxies gliales no invasivos). Se prefiere 7T MRS frente a TSPO-PET para evitar radiación ionizante y confusión por el polimorfismo genético de afinidad `rs6971`.

### 3.2. Propuesta de Etapa 0 (Validación Analítica Ciega) y Etapa 1 (Calibración Externa)

* **Etapa 0 propuesta ($N = 160$ muestras ciegas: $60$ POTS, $50$ sanos, $50$ controles con diagnóstico diferencial + $40$ alícuotas interlaboratorio):** Todo ensayo experimental (especialmente D2) debería demostrar $\text{CV} < 15\%$, $\text{ICC} \ge 0,80$ y especificidad evaluada **por separado** en controles sanos y controles diferenciales. El umbral ilustrativo de **$\ge 48/50$ negativos ($96,0\%$)** corresponde a un **intervalo de Wilson del 95 % de `[0,865399; 0,988961]`** (mientras $47/50$ da límite inferior `0,837829`; nota: el intervalo de Wilson es asintótico mejorado, no «exacto» de Clopper-Pearson). Si D2 no supera ambos grupos, se clasifica como *«no validado para este programa»*.
* **Ilustración numérica de Etapa 1 y probabilidad conjunta TOST ([`code/dgp_metrics.py`](../code/dgp_metrics.py) y [`code/gate1_calibration_mc.py`](../code/gate1_calibration_mc.py)):**
  - Bajo el modelo generador simulado $X \sim \mathcal{N}(-0,52;\; 1,45^2)$, $p = \operatorname{expit}(X)$, $Y \sim \text{Bernoulli}(p)$, la cuadratura determinista de Simpson arroja **prevalencia = `0,407547`** y **AUC poblacional = `0,807137`**.
  - Con $N_{\text{ext}} = 200$ y $2.000$ réplicas (`seed = 20261218`), los tests TOST ($\alpha = 0,05$ unilateral $\iff$ IC 90 % de Wald dentro de $[0,50;\; 1,50]$ para pendiente y $[-0,50;\; +0,50]$ para CITL) se cumplen marginalmente en **`84,1 %`** ($\overline{\text{EE}} = 0,1631$, pendiente media `1,0325`) y **`81,0 %`** ($\overline{\text{EE}} = 0,1696$, CITL medio `-0,0044`), pero **ambos simultáneamente en `68,35 %` ($\text{MCSE} = 0,0104$)**.
  - En consecuencia, un estudio real de validación externa debe dimensionar su tamaño muestral conforme a Riley et al. (2021) para alcanzar una **probabilidad conjunta** adecuada (p. ej., $\ge 80\%$) sobre discriminación y calibración, analizando además **IENFD, QSART y $\Delta\text{CBFv}\%$ por separado** en lugar de depender únicamente de un desenlace compuesto heterogéneo.

---

## 4. Pilar III — Solución Propuesta: Arquitectura de Ensayos Condicionada a Piloto y Revisión Externa

> **Condición previa obligatoria:** Ninguno de los ensayos terapéuticos descritos a continuación debe iniciarse directamente. Antes se requiere: (1) revisión externa independiente por especialistas clínicos, comités de ética/regulación (CTIS UE 536/2014 / MDR 2017/745), bioestadísticos y representantes de pacientes; y (2) completar favorablemente el **piloto observacional de viabilidad** descrito en [`docs/protocolo-piloto-propuesto.md`](../docs/protocolo-piloto-propuesto.md).

### 4.1. Salvaguardas Propuestas frente a PEM / ME-CFS y Desconfusión Respiratoria de taVNS

1. **Protección frente a PEM diferido:** Estratificación basal mediante DSQ-PEM y criterios IOM/NICE NG206; **exclusión absoluta del estrato PEM+ de pruebas de mesa basculante (*tilt*) provocadas y de todo programa de ejercicio** durante los ensayos; seguimiento diferido a 24 h, 48 h, 72 h y día 7 tras visitas; supervisión por un comité independiente (DSMB); y rescate médico individualizado bajo prescripción clínica (nunca sueroterapia IV automática).
2. **Integración sin confusión del *gating* troncoencefálico de NIB-BAT:** En NIB-BAT se proponía combinar taVNS con respiración lenta a $0,1\text{ Hz}$, pero acoplar respiración lenta solo al brazo activo confunde la neuromodulación vagal eléctrica con cambios mecánicos/hipocápnicos respiratorios. Para preservar la hipótesis neurofisiológica del NTS sin confusión factorial, en las **cuatro celdas** del diseño propuesto la sesión se realiza bajo **respiración espontánea normocápnica no guiada** (pudiendo sincronizarse el disparo eléctrico de forma pasiva con la fase espiratoria espontánea —*expiratory-gated taVNS*— tanto en *cymba conchae* activa como en el *sham* eléctrico del lóbulo auricular, sin alterar la frecuencia respiratoria).

### 4.2. Especificación Formal Propuesta para Etapa 2 — Fase 2A (Factorial $2 \times 2$, Sinergia Direccional y Grafo de Maurer-Bretz)

Como diseño candidato para evaluar solapamiento terapéutico entre el eje periférico colinérgico (**Factor A:** piridostigmina vs. placebo sobre soporte basal estable) y el eje central vagal (**Factor B:** taVNS activa en *cymba conchae* vs. *sham* activo en lóbulo auricular) durante 16 semanas ($N = 280$ ilustrativo $\to n_{\text{eff}} = 59$/celda, $N_{\text{eff}} = 236$ bajo 15 % de pérdidas):

* **Parametrización factorial e identidades verificadas en Lean 4:** Sea $\Delta Y = Y_{W16} - Y_{W0}$ en COMPASS-31 (0–100, donde **$\Delta Y < 0$ indica mejoría**; co-anclado a nivel individual con PGIC ante la ausencia de un MCID publicado para COMPASS-31). Con efectos simples $\delta_{A0} = \mu_{A0} - \mu_{00}$ y $\delta_{0B} = \mu_{0B} - \mu_{00}$, efectos principales marginales $\theta_A = \frac{1}{2}[(\mu_{A0}-\mu_{00}) + (\mu_{AB}-\mu_{0B})]$ y $\theta_B = \frac{1}{2}[(\mu_{0B}-\mu_{00}) + (\mu_{AB}-\mu_{A0})]$, e interacción:

$$
\theta_{\text{int}} = (\mu_{AB} - \mu_{A0}) - (\mu_{0B} - \mu_{00}) = (\mu_{AB} - \mu_{00}) - (\delta_{A0} + \delta_{0B})
$$

  Si ambas monoterapias tienen efecto simple nulo ($\delta_{A0} = \delta_{0B} = 0$) y la combinación mejora en $\delta = \mu_{AB} - \mu_{00} < 0$, los efectos principales marginales valen $\theta_A = \theta_B = \delta/2 \ne 0$ y $\theta_{\text{int}} = \delta$ (`factorial_null_monotherapies` en Lean). **Solo se declararía sinergia terapéutica si se rechaza $H_3: \theta_{\text{int}} = 0$ en la dirección $\hat{\theta}_{\text{int}} < 0$ con superioridad neta $\hat{\mu}_{AB} - \hat{\mu}_{00} < 0$** (`factorial_synergy_superadditivity`); un rechazo con $\hat{\theta}_{\text{int}} > 0$ representaría subaditividad o antagonismo.

* **Grafo cerrado de multiplicidad de Maurer-Bretz ($\alpha_{\text{global}} = 0,05$ bilateral; Bretz et al., 2009):** Hipótesis $H_1$ ($\theta_A = 0$), $H_2$ ($\theta_B = 0$), **$H_3$ ($\theta_{\text{int}} = 0$, incluida en la familia primaria)**, $H_4$ ($\mu_{AB} - \mu_{00} = 0$ en COMPASS-31) y $H_5$ ($\Delta\text{CBFv}\%$ ajustada por $\text{EtCO}_2$/PAM en $AB$ vs. $00$), con pesos iniciales $\mathbf{w}^{(0)} = (0,25;\; 0,25;\; 0,50;\; 0;\; 0) \implies \boldsymbol{\alpha}^{(0)} = (0,0125;\; 0,0125;\; 0,0250;\; 0;\; 0)$ y matriz de transición:

$$
\mathbf{G}^{(0)} = \begin{pmatrix}
0 & 0,50 & 0,25 & 0,25 & 0 \\
0,50 & 0 & 0,25 & 0,25 & 0 \\
0,25 & 0,25 & 0 & 0,50 & 0 \\
0 & 0 & 0,50 & 0 & 0,50 \\
0 & 0 & 0,50 & 0,50 & 0
\end{pmatrix}
$$

  *(Tras rechazar $H_3$, los pesos actualizados pasan exactamente a $(3/8,\; 3/8,\; 1/4,\; 0)$, sumando $1$, según verifica `maurer_bretz_stage2_H3_update_exact` en Lean).*

* **Aproximaciones normales de potencia reproducidas en [`code/statistical_checks.py`](../code/statistical_checks.py)** (asumiendo $\sigma_{\text{res}} = 11,20$; aproximaciones bajo supuestos que no sustituyen la simulación del MMRM completo con pérdidas y eventos intercurrentes):
  - $H_1, H_2$ ($\alpha = 0,0125$, $\text{EE} = 1,458$): **`94,71 %`** para $|\theta| = 6,0$ y **`97,50 %`** para $|\theta| = 6,5$.
  - $H_3$ ($\alpha_3 = 0,0250$, $\text{EE} = 2,916$): **`80,09 %`** para $|\theta_{\text{int}}| = 9,0$ y **`88,26 %`** para $|\theta_{\text{int}}| = 10,0$.
  - $H_4$ ($AB$ vs. $00$, condicional a reciclar $\alpha_4 = 0,0125$, $\text{EE} = 2,0621$, $|\Delta| = 9,0$): **`96,90 %`**.

### 4.3. Especificación Formal Propuesta para Fase 2B (Retirada Aleatorizada y Regímenes Dinámicos IPW/IPCW)

Para evaluar durabilidad clínica post-tratamiento en Semanas 17–28 (sin equipararla a una demostración matemática de biestabilidad): los no respondedores ($R_{16} = 0$) y los respondedores de doble-placebo ($A_1 = 00$) continúan en su asignación ciega previa (probabilidad $= 1$), mientras los respondedores co-anclados ($\Delta\text{COMPASS-31} \le -10$ y $\text{PGIC} \le 2$) de brazos activos se re-aleatorizan 1:1 a **Continuación ($C$)** o **Retirada ciega a placebo+sham ($W$)** ($\pi_z = 0,50$), con rescate abierto en $< 48$ h ante recaída (tratado como fracaso en el estimando compuesto binario).

Los pesos candidatos IPW/IPCW (Lunceford et al., 2002) para comparar sobre la celda $AB$ los regímenes dinámicos $d_W$ (retirar si responde) y $d_C$ (mantener si responde) frente a $d_{00}$ (doble-placebo continuo), con probabilidad estimada de no censura $\hat{K}_i$, son:

$$
W_i(d_W) = \frac{1 - C_{28,i}}{\hat{K}_i}\left[(1 - R_{16,i}) + R_{16,i}\,\frac{\mathbb{I}(A_{2,i} = W)}{\hat{\pi}_W(AB, \text{PEM}_i)}\right], \qquad W_i(d_C) = \frac{1 - C_{28,i}}{\hat{K}_i}\left[(1 - R_{16,i}) + R_{16,i}\,\frac{\mathbb{I}(A_{2,i} = C)}{\hat{\pi}_C(AB, \text{PEM}_i)}\right]
$$

Su consistencia asintótica depende del cumplimiento estricto de positividad, adherencia, ausencia de censura informativa no medida (MAR longitudinal) y especificación correcta de $\hat{K}_i$. Para el contraste condicional $C$ vs. $W$ (dos proporciones $0,80$ vs. $0,45$, $\alpha = 0,05$), [`code/statistical_checks.py`](../code/statistical_checks.py) reproduce una potencia normal aproximada de **`91,40 %`** con $40$/grupo y de **`63,68 %`** con $20$/grupo.

### 4.4. Especificación Propuesta para Etapa 3 (SCIG Estratificada 9 Meses)

Propuesta restringida a pacientes refractarios tras 16 semanas documentadas de soporte $AB$ que presenten **neuropatía periférica objetivada (IENFD $< \text{P5}$ y/o QSART anormal) más autoinmunidad documentada mediante pruebas de laboratorio clínico** (Cohorte 1A-AI; cualquier subgrupo definido solo por GPCR-fAAbs experimental requeriría un piloto separado si superase Etapa 0). Con $N = 84$ ($N_{\text{eff}} = 70$, $35$/brazo, $\sigma_{\text{res}} = 11,5$, $\text{EE} = 2,7490$), [`code/statistical_checks.py`](../code/statistical_checks.py) reproduce bajo distribución $t$ no central una potencia de **`81,74 %`** ($\Delta = 8,0$) y **`86,09 %`** ($\Delta = 8,5$) con $63$ grados de libertad (o **`81,83 %`** y **`86,17 %`** con $68$ grados de libertad); la ecuación lineal exacta que consume grados de libertad por estratificación (`Fuente × Patrón neuropático × PEM`) y la regla de agrupación de estratos escasos deben preespecificarse en el plan de análisis estadístico definitivo. En las etiquetas regulatorias de SCIG (FDA/DailyMed), el *boxed warning* corresponde específicamente a **trombosis**, mientras meningitis aséptica, hemólisis y disfunción renal figuran en Advertencias y Precauciones.

---

## 5. Reproducibilidad Computacional y Formal

```bash
python3 code/gate1_calibration_mc.py
python3 code/dgp_metrics.py
python3 code/statistical_checks.py
python3 code/m3_sensitivity.py
bash code/verify.sh
```

`bash code/verify.sh` ejecuta **18 pruebas unitarias de regresión**, verifica la coincidencia exacta de las cuatro salidas numéricas con `code/expected-*.txt`, compila `lean/DnivbLemmas.lean` con `-DwarningAsError=true`, rechaza declaraciones `axiom`/`constant`/`admit` y audita los axiomas de los 16 teoremas frente a `lean/expected-axioms.txt`. Véanse [`docs/revision-estadistica-modelo.md`](../docs/revision-estadistica-modelo.md) y [`docs/revision-bibliografica-inicial.md`](../docs/revision-bibliografica-inicial.md).

---

## 6. Limitaciones

- Borrador abierto generado y auditado internamente entre agentes de IA, **sin revisión externa por pares**.
- Revisión bibliográfica estructurada inicial, no sistemática; varios textos completos estaban restringidos.
- Ausencia total de datos propios de pacientes, de estimación empírica de parámetros en M3 y de validación clínica de biomarcadores.
- Raíces numéricas de M3 halladas sobre malla 1D y sensibilidad solo local uno-a-uno; los experimentos S1–S3 están propuestos pero no implementados.
- Las correlaciones transversales no identifican acoplamientos dinámicos $w_{ij}$; los márgenes TOST, la probabilidad conjunta de éxito en validación externa y los grados de libertad estratificados requieren justificación definitiva en un SAP externo.
- Alcance paramétrico de Lean 4 sobre `OrderedFieldInterface` (sin instancia para $\mathbb{R}$ o $\mathbb{Q}$) y conservación de Maurer-Bretz formalizada solo para el rechazo de $H_3$.
- Seguridad, tolerabilidad, dosis crónicas y eficacia clínica no evaluadas.

---

## 7. Referencias y Estado de Auditoría

1. Sivakoti K, Cortez MM, Fedorowski A, et al. *Postural orthostatic tachycardia syndrome (POTS) and dysautonomia: International multidisciplinary expert consensus*. Am J Med. 2026. [DOI `10.1016/j.amjmed.2026.08.012`](https://doi.org/10.1016/j.amjmed.2026.08.012) / PMID `42665152`. Registro indexado identificado; texto completo pendiente.
2. Seeley MC, Wilson G, Ong E, et al. *Biological sex-dependent differences in postural orthostatic tachycardia syndrome*. Eur J Cardiovasc Nurs. 2025;24(5):762–771. [DOI `10.1093/eurjcn/zvaf048`](https://doi.org/10.1093/eurjcn/zvaf048) / PMID `40138180`. Registro y resumen identificados.
3. Dou DR, Zhao Y, Belk JA, et al. *Xist ribonucleoproteins promote female sex-biased autoimmunity*. Cell. 2024;187(3):733–749.e16. [DOI `10.1016/j.cell.2023.12.037`](https://doi.org/10.1016/j.cell.2023.12.037) / PMID `38306984`. Estudio mecanístico en autoinmunidad; extrapolación a POTS hipotética.
4. Blitshteyn S. *Neuroinflammation at the Dorsolateral Inferior Medulla: A Possible Central Nervous System Localization for POTS and Long COVID*. Biomedicines. 2025;13(1):166. [DOI `10.3390/biomedicines13010166`](https://doi.org/10.3390/biomedicines13010166) / PMID `39857750` / [PMC11763110](https://pmc.ncbi.nlm.nih.gov/articles/PMC11763110/). Artículo de hipótesis/comentario.
5. Aboseif A, et al. *Autoimmunity and postural orthostatic tachycardia syndrome: Implications in diagnosis and management*. Cleve Clin J Med. 2023;90(7):439–447. [Texto](https://www.ccjm.org/content/90/7/439). Revisión narrativa consultada.
6. Vernino S, et al. *Randomized controlled trial of intravenous immunoglobulin for autoimmune POTS (iSTAND)*. Clin Auton Res. 2024;34:153–163. [DOI `10.1007/s10286-024-01020-9`](https://doi.org/10.1007/s10286-024-01020-9) / PMID `38311655`. Resumen primario consultado.
7. argenx. *PC-POTS Update* (`NCT05633407`), 17 de junio de 2024. [Comunicación del promotor](https://us.argenx.com/news/2024/argenx-unveil-its-vision-2030-taking-breakthrough-science-50000-patients-during-its-upcoming). No es publicación revisada por pares.
8. Hohberger B, et al. *Safety, tolerability and clinical effects of rovunaptabin, also known as BC007 on fatigue and quality of life in patients with Post-COVID syndrome (reCOVer): a prospective, exploratory, placebo-controlled, double-blind, randomised phase IIa clinical trial*. eClinicalMedicine. 2025. [DOI `10.1016/j.eclinm.2025.103358`](https://doi.org/10.1016/j.eclinm.2025.103358) (contrastado con el anuncio negativo del ensayo Fase 2 BLOC `NCT05911009` en noviembre de 2024). Ensayo exploratorio en síndrome post-COVID, texto completo pendiente de auditoría exhaustiva.
9. NIH RECOVER-AUTONOMIC Platform (`NCT06305780` / `NCT06305793`). Registros de plataforma para POTS post-COVID (apéndices de IVIG e ivabradina). [ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT06305780). Publicación primaria completa pendiente.
10. Stavrakis S, et al. *Noninvasive Vagus Nerve Stimulation in Postural Tachycardia Syndrome*. JACC Clin Electrophysiol. 2024;10(2):346–355. [PMC10932945](https://pmc.ncbi.nlm.nih.gov/articles/PMC10932945/) / PMID `37999672`. Texto completo consultado.
11. `NCT06996314`. Protocolo factorial de taVNS y respiración diafragmática lenta en POTS. [ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT06996314). Registro sin resultados auditados.
12. Joseph P, et al. *Neurovascular Dysregulation and Acute Exercise Intolerance in ME/CFS*. CHEST. 2022;162(5):1116–1126. [PMID `35526605`](https://pubmed.ncbi.nlm.nih.gov/35526605/). Resumen indexado; texto completo pendiente.
13. Mustafa HI, et al. *Abnormalities of Angiotensin Regulation in Postural Tachycardia Syndrome*. Heart Rhythm. 2011;8(3):422–428. [PMC3050076](https://pmc.ncbi.nlm.nih.gov/articles/PMC3050076/) / DOI `10.1016/j.hrthm.2010.11.009` / PMID `21266211`. Texto completo consultado.
14. Lyons JJ. *Hereditary alpha tryptasemia: genotyping and associated clinical features*. Immunol Allergy Clin North Am. 2018;38(3):483–495. [PMC6411063](https://pmc.ncbi.nlm.nih.gov/articles/PMC6411063/).
15. Valent P, et al. *The Normal Range of Baseline Tryptase Should Be 1 to 15 ng/mL and Covers Healthy Individuals With HαT*. J Allergy Clin Immunol Pract. 2023;11(10):3010–3020. [PMC11869997](https://pmc.ncbi.nlm.nih.gov/articles/PMC11869997/).
16. Gibbons CH, Bonyhay I, Benson A, Wang N, Freeman R. *Structural and Functional Small Fiber Abnormalities in the Neuropathic Postural Tachycardia Syndrome*. PLoS ONE. 2013;8(12):e84716. [DOI `10.1371/journal.pone.0084716`](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0084716).
17. Petter E, Scheibenbogen C, Linz P, et al. *Muscle sodium content in patients with Myalgic Encephalomyelitis/Chronic Fatigue Syndrome*. J Transl Med. 2022;20:580. [DOI `10.1186/s12967-022-03616-z`](https://doi.org/10.1186/s12967-022-03616-z). Resumen identificado; texto completo pendiente.
18. Chung TH, Raj SR. *Postural Orthostatic Tachycardia Syndrome (POTS): A Review*. JAMA. 2026;336(13):1149–1164. [PMID `42635998`](https://pubmed.ncbi.nlm.nih.gov/42635998/). Registro identificado; texto completo pendiente.
19. Shinno K, et al. *Clinical characteristics and healthcare utilization of orthostatic dysregulation in Japan*. BioPsychoSoc Med. 2026;20:16. [DOI `10.1186/s13030-026-00363-1`](https://doi.org/10.1186/s13030-026-00363-1) / PMID `42351284`. Resumen identificado; texto completo pendiente.
20. Löhn M, Wirth KJ. *Potential pathophysiological role of TRPM3 in ME/CFS and the therapeutic effect of low-dose naltrexone*. J Transl Med. 2024;22:630. [PMID `38965646`](https://pubmed.ncbi.nlm.nih.gov/38965646/). Artículo de hipótesis, no ECA.
21. Riley RD, et al. *Minimum sample size for external validation of a clinical prediction model with a binary outcome*. Stat Med. 2021;40:4230–4251. [DOI `10.1002/sim.9025`](https://doi.org/10.1002/sim.9025).
22. Bretz F, Maurer W, Brannath W, Posch M. *A graphical approach to sequentially rejective multiple test procedures*. Stat Med. 2009;28:586–604. [DOI `10.1002/sim.3495`](https://doi.org/10.1002/sim.3495).
23. Lunceford JK, Davidian M, Tsiatis AA. *Estimation of Survival Distributions of Treatment Policies in Two-Stage Randomization Designs in Clinical Trials*. Biometrics. 2002;58:48–57. [DOI `10.1111/j.0006-341X.2002.00048.x`](https://doi.org/10.1111/j.0006-341X.2002.00048.x). Referencia metodológica.
24. FDA/DailyMed. Etiquetas regulatorias de inmunoglobulina subcutánea humana (p. ej., [CUVITRU](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=9aad7ec9-6097-4805-8f1b-898bec35f218)). La revisión regulatoria definitiva debe ser específica por producto y jurisdicción.

---

## 8. Conclusión

La unificación **DNIVB–BAT** integra la localización neuroanatómica central en el complejo **Área Postrema–NTS** y la inmunogenética del terreno permisivo con los mecanismos vasculares, mastocitarios, bioenergéticos y de fibra fina periféricos dentro de un único sistema dinámico 4D reproducible (**M3**) y un marco bioestadístico formalizado. Su utilidad actual es servir como **arquitectura de hipótesis auditada y abierta a falsación**, supeditada a revisión clínica y bioestadística externa y a un piloto observacional de viabilidad antes de cualquier aplicación experimental en seres humanos.
