# Marco Científico y Clínico para la Explicación, Detección y Solución de la Disautonomía: Borrador de Investigación y Programa Falsable de la Hipótesis DNIVB

**Tipo de documento:** Borrador Abierto de Investigación (resultado de un consenso interno de redacción entre dos agentes de auditoría A/B en cuatro rondas iterativas; **no constituye revisión por pares, consenso de sociedad científica ni guía clínica**)  
**Disciplinas integradas:** Neuroinmunología, Fisiología Autonómica, Biofísica Vascular, Bioenergética Mitocondrial, Inmunogenética, Sistemas Dinámicos y Bioestadística Clínica  
**Fecha:** Diciembre de 2026  
**Alcance epistemológico:** Este documento formula un programa científico y clínico falsable, reproducible y metodológicamente coherente derivado de la auditoría crítica de la *Hipótesis del Desacoplamiento Neuro-Inmuno-Vascular y Bioenergético (DNIVB)*. La validez empírica de la hipótesis y la eficacia de las intervenciones propuestas quedan supeditadas a los resultados experimentales preespecificados.

---

## Resumen (*Abstract*)

La disautonomía crónica —con el síndrome de taquicardia postural ortostática (POTS) y la desregulación ortostática (OD) como fenotipos paradigmáticos— presenta una heterogeneidad clínica marcada y una ausencia de superioridad demostrada en ensayos clínicos aleatorizados recientes dirigidos a un único nodo molecular (p. ej., iSTAND con inmunoglobulina intravenosa a 13 semanas o Efgartigimod Fase II a 24 semanas, resultados estadísticamente no significativos que no implican equivalencia con placebo). La hipótesis DNIVB propone explicar esta persistencia mediante un acoplamiento multi-escala de bucles hemodinámicos, inmuno-vagales, bioenergéticos y neuroinflamatorios.

En este trabajo se reformula la hipótesis DNIVB en un programa falsable centrado exclusivamente en tres pilares: **(I) Explicación**, sustituyendo la ecuación escalar original por un sistema dinámico rápido-lento de cuatro variables de estado (**M3**) con invarianza positiva demostrada en $[0, 1]^4$, equilibrios verificados, modelos competidores estrictamente lineales (**M0**, **M1a**) y no lineales sin cooperatividad (**M1b**), y criterios cuantitativos de falsación por equivalencia (TOST) para cada bucle; **(II) Detección**, desagregando siete dominios biológicos independientes (separando neuropatía somática IENFD de disfunción sudomotora QSART, estableciendo el genotipado ddPCR multiplex $\alpha/\beta$ de *TPSAB1/TPSB2* sin exigir triptasa elevada, y exigiendo especificidad separada en controles sanos y diferenciales en Etapa 0 y validación externa $N_{\text{ext}} = 200$ con calibración TOST en Etapa 1); y **(III) Solución**, diseñando un ensayo factorial $2 \times 2$ desconfundido ($N = 280$, piridostigmina $\times$ taVNS sin confusión respiratoria) con procedimiento gráfico cerrado de Maurer-Bretz que incluye la interacción en la familia primaria con regla direccional de sinergia, seguido de una fase de retirada aleatorizada con estimandos dinámicos IPW/IPCW, un ensayo estratificado de 9 meses con inmunoglobulina subcutánea (SCIG, $N = 84$) en el fenotipo neuropático con autoinmunidad documentada mediante pruebas de laboratorio clínico (Cohorte 1A-AI), y salvaguardas estrictas diseñadas para minimizar riesgos en pacientes con malestar post-esfuerzo (PEM/ME-CFS) —con seguridad clínica pendiente de evaluación empírica—, incluyendo la exclusión de pruebas de mesa basculante provocadas y de ejercicio programado.

---

## 1. Introducción y Antecedentes

La investigación sobre la disautonomía ha oscilado entre modelos compartimentalizados (subtipos hipovolémico, neuropático e hiperadrenérgico) y ensayos terapéuticos dirigidos a mecanismos aislados. Entre 2024 y 2026, varios ensayos clínicos aleatorizados de inmunoterapia en POTS y disautonomía post-viral —como el estudio piloto **iSTAND** (inmunoglobulina intravenosa frente a albúmina a 13 semanas, Vernino et al., 2024) y el ensayo Fase II de **Efgartigimod** (inhibidor del receptor FcRn, `NCT05633407`)— no alcanzaron significación estadística frente a su comparador. Es fundamental precisar que un resultado estadísticamente no significativo ($p > 0,05$) en ensayos de superioridad de muestra moderada o pequeña indica **ausencia de superioridad demostrada** (compatible con falta de potencia, heterogeneidad endotípica o efectos modestos dentro de los intervalos de confianza), y **nunca demuestra equivalencia estadística con placebo**.

La *Hipótesis del Desacoplamiento Neuro-Inmuno-Vascular y Bioenergético (DNIVB)* integra evidencia epidemiológica, inmunogenética y fisiológica (laxitud de matriz extracelular, alfa-triptasemia hereditaria, alteración del eje ACE2/Angiotensina II, autoanticuerpos anti-GPCR, fallo de precarga venosa, pérdida del reflejo colinérgico vagal, disfunción de $\text{Na}^+/\text{K}^+$-ATPasa/NCX e hipoperfusión cerebral ortostática) bajo la premisa de que la cronicidad podría obedecer a bucles de retroalimentación acoplados. Sin embargo, para pasar de una síntesis teórica a un programa científico evaluable, resulta indispensable corregir vulnerabilidades estructurales en su formulación matemática, en la validez analítica de sus biomarcadores, en la desconfusión de las intervenciones y en la protección clínica de los pacientes con malestar post-esfuerzo (PEM) y encefalomielitis miálgica/síndrome de fatiga crónica (ME/CFS).

---

## 2. Pilar I — Explicación: Formalización Dinámica Reproducible y Falsación por Bucle

### 2.1. Limitación de la EDO Escalar y Formulación 4D Positivamente Invariante en $[0, 1]^4$

La ecuación diferencial escalar original de DNIVB, $\frac{dD}{dt} = \alpha T(t) + \frac{\beta D^n}{K^n + D^n} - \gamma R(t) D$, es no autónoma mientras varíen en el tiempo el detonante $T(t)$ o la capacidad restauradora $R(t)$; en consecuencia, sus equilibrios fijos y su condición algebraica de biestabilidad solo existen en el límite autónomo post-agudo ($T \equiv 0$, $R \equiv R_0$). Además, una EDO escalar 1D no distingue escalas temporales biológicas dispares (de días a meses) ni permite mapear observables fisiológicos independientes.

Para someter a contraste cuantitativo el acoplamiento multi-escala sin extralimitaciones causales, se formula el modelo candidato no lineal **M3** sobre el vector adimensional de disfunción $\mathbf{x}(t) = (x_1, x_2, x_3, x_4)^T$, con estímulo agudo exógeno normalizado $T(t) \in [0, 1]$, carga ortostática exógena $S(t) \ge 0$ y entradas farmacodinámicas $u_1(t), u_2(t), u_4(t) \ge 0$:

$$
\begin{aligned}
\tau_1 \frac{dx_1}{dt} &= c_{10} T(t) + w_{13} x_3 + w_{14} x_4 - (1 + u_1(t)) x_1 \\
\tau_2 \frac{dx_2}{dt} &= b_2 \frac{x_1^2}{K_2^2 + x_1^2} + w_{23} x_3 - (1 + u_2(t)) x_2 \\
\tau_3 \frac{dx_3}{dt} &= b_3 \frac{(x_1 + \eta S(t))^2}{K_3^2 + (x_1 + \eta S(t))^2} + w_{32} x_2 - x_3 \\
\tau_4 \frac{dx_4}{dt} &= c_{40} T(t) + b_4 \frac{x_2^2}{K_4^2 + x_2^2} - (1 + u_4(t)) x_4
\end{aligned}
$$

**Invarianza positiva de $\Omega = [0, 1]^4$:** Imponiendo parámetros no negativos ($K_i > 0$) y las cuatro restricciones convexas de capacidad:

$$(1)\; c_{10} + w_{13} + w_{14} \le 1, \quad (2)\; b_2 + w_{23} \le 1, \quad (3)\; b_3 + w_{32} \le 1, \quad (4)\; c_{40} + b_4 \le 1,$$

el campo vectorial es globalmente Lipschitz en $\Omega$. En cada cara inferior $x_i = 0$ (con $x_j \in [0,1]$ para $j \ne i$), el término negativo $-(1 + u_i)x_i$ se anula y los términos restantes son $\ge 0$, por lo que $\dot{x}_i|_{x_i=0} \ge 0$. En la cara superior $x_1 = 1$ (con $x_j \le 1$, $T(t) \le 1$, $u_1(t) \ge 0$) se satisface la desigualdad débil $\tau_1 \dot{x}_1|_{x_1=1} \le c_{10} + w_{13} + w_{14} - (1+u_1) \le 0$ (pudiendo el campo ser tangente a $x_1 = 1$ cuando la restricción 1 está saturada y $T = x_3 = x_4 = 1$, $u_1 = 0$), mientras que en las caras $x_2 = 1$, $x_3 = 1$ y $x_4 = 1$, al cumplirse $\frac{z^2}{K_i^2 + z^2} < 1$ para todo $z \ge 0$, se cumple $\tau_i \dot{x}_i|_{x_i=1} < 0$. Por el **Teorema de Subtangencialidad de Nagumo**, toda trayectoria con $\mathbf{x}(0) \in [0,1]^4$ permanece en $[0,1]^4$ para todo $t \ge 0$.

### 2.2. Tabla de Parámetros y Equilibrios de Referencia

| Símbolo | Significado Fisiológico en M3 | Dominio / Restricción | Valor Base | Estado de Identificabilidad |
| :--- | :--- | :--- | :---: | :--- |
| $\tau_1, \tau_2, \tau_3, \tau_4$ | Constantes temporales: hemodinámica, vagal/glial, bioenergética, axonal | $\tau_1 < \tau_2 < \tau_3 \ll \tau_4$ (días) | $2,\; 14,\; 28,\; 180$ | Fijados por *priors* fisiológicos |
| $K_2, K_3, K_4$ | Constantes de semisaturación sigmoidea | $(0,05;\; 0,80]$ | $0,22,\; 0,22,\; 0,22$ | Fijados (análisis de sensibilidad global) |
| $c_{10}, c_{40}$ | Ganancia directa del detonante agudo $T(t)$ | $[0, 1]$ | $0,10,\; 0,15$ | Fijados a 0 en fase crónica ($T \equiv 0$) |
| $w_{13}, w_{14}$ | Acoplamiento bioenergético $\to x_1$ y denervación $\to x_1$ | $\ge 0;\; c_{10}+w_{13}+w_{14} \le 1$ | $0,50,\; 0,40$ | Estimados por *Profile Likelihood* |
| $b_2, w_{23}$ | Activación $x_1 \to x_2$ y acople bioenergético $\to x_2$ | $\ge 0;\; b_2+w_{23} \le 1$ | $0,65,\; 0,30$ | $b_2$ estimado; $w_{23}$ sujeto a test de perfil |
| $b_3, w_{32}, \eta$ | Activación hipoperfusión/estrés $S(t) \to x_3$ y acople $x_2 \to x_3$ | $\ge 0;\; b_3+w_{32} \le 1$ | $0,55,\; 0,40,\; 0,35$ | $b_3, w_{32}$ estimados; $\eta=0$ en reposo |
| $b_4$ | Acoplamiento inflamatorio lento $x_2 \to x_4$ | $\ge 0;\; c_{40}+b_4 \le 1$ | $0,85$ | Estimado en seguimiento de 9 meses (Etapa 3) |
| $u_1, u_2, u_4$ | Entradas farmacodinámicas (piridostigmina, taVNS, SCIG) | $\ge 0$ (0 en placebo/sham) | Calibrados en ECA | Estimados por contraste activo vs. control |

**Equilibrios verificados en régimen autónomo ($T = 0$, $S = 0$, $\mathbf{u} = \mathbf{0}$):** Con los parámetros base, el sistema exhibe exactamente tres puntos fijos en $[0,1]^4$:
1. Atractor sano estable: $\mathbf{x}^{(0)} = (0, 0, 0, 0)$.
2. Punto silla intermedio (una dirección inestable): $\mathbf{x}^{(u)} = (0,0610;\; 0,0661;\; 0,0657;\; 0,0704)$.
3. Atractor crónico estable: $\mathbf{x}^{(c)} = (0,7417;\; 0,8512;\; 0,8460;\; 0,7968)$.

### 2.3. Modelos Competidores, Experimentos *In Silico* y Criterios de Falsación Derivados de M3

La evaluación comparativa del modelo incluye cuatro competidores parsimoniosos explícitos:
* **M0 (Lineal escalar 1D):** $\tau \dot{x} = c_0 T(t) - (1 + u(t)) x$.
* **M1a (Sistema 4D estrictamente lineal):** $\mathbf{T}\dot{\mathbf{x}} = \mathbf{c}\,T(t) + (\mathbf{A} - \mathbf{I} - \operatorname{diag}(\mathbf{u}(t)))\mathbf{x}$, con matriz constante $\mathbf{A} \in \mathbb{R}_{\ge 0}^{4 \times 4}$ de radio espectral $\rho(\mathbf{A}) < 1$. Posee un único equilibrio globalmente exponencialmente estable; toda persistencia tras $T \to 0$ deriva exclusivamente de la escala lenta $\tau_4 = 180$ días, sin histéresis ni umbrales.
* **M1b (Sistema 4D no lineal monótono sin cooperatividad, Michaelis-Menten $n = 1$):** Sustituye $z^2/(K^2+z^2)$ por $z/(K+z)$; es no lineal pero cóncavo, permitiendo distinguir saturación simple de cooperatividad biestable ($n = 2$).
* **M2 (EDO escalar 1D biestable autónoma).**

Antes de ajustar datos reales se ejecutan tres experimentos *in silico*: **(S1)** transición post-pulso ($T = 1$ durante 14 días, luego $T = 0$); **(S2)** diagrama de bifurcación 2D en $(u_1, u_2)$ durante 16 semanas seguido de retirada en semanas 17–28; y **(S3)** estudio sintético de identificabilidad práctica (*Strike-Goldd* + *Profile Likelihood* sobre 236 trayectorias ruidosas). Dado que $\tau_i$ y $K_i$ se fijan por *priors* y los acoplamientos no identificables se anulan, cualquier ventaja en AICc/BIC acredita únicamente **mejor ajuste predictivo fenomenológico**, nunca causalidad mecanística ni necesidad de orden secuencial terapéutico (que exigiría un ensayo SMART $A \to B$ frente a $B \to A$).

Cada bucle se somete a criterios formales de falsación derivados de M3 mediante pruebas de equivalencia TOST ($\alpha = 0,05$ unilateral por cola $\iff$ IC 90 % bilateral contenido dentro del margen):

| Componente | Estado y Parámetro en M3 | Observable Fisiológico Mapeado | Predicción Necesaria de M3 | Margen de Equivalencia TOST (IC 90 %) que Refuta el Parámetro en M3 | Análisis Separados Etiquetados como **Exploratorios** |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Bucle 1 (Ecuación $x_1$)** | Estado $x_1$ sostenido en equilibrio crónico por $w_{13} x_3^* + w_{14} x_4^*$ | $y_1$: $\Delta\text{FC}_{\text{orto}}$ basal normalizada; $y_4$: índice de déficit axonal ($1 - \text{IENFD}_{\text{norm}}$ / QSART); $y_3$: $^{23}\text{Na}$-RM basal | Si $w_{14} > 0$ o $w_{13} > 0$ sostienen $x_1^*$, debe existir correlación parcial positiva basal entre $y_4 \to y_1$ y entre $y_3 \to y_1$. | **Refutación de $w_{14}$ relevante:** IC 90 % de correlación parcial $(y_4, y_1)$ en $N_{\text{ext}} = 200$ dentro de **$[-0,20;\; +0,20]$**. **Refutación de $w_{13}$ relevante:** IC 90 % de $(y_3, y_1)$ en reposo ($n = 40$ POTS) dentro de **$[-0,30;\; +0,30]$**. | Asociación transversal de **Ang-(1-7)/Ang II** con natriuresis 24 h; y respuesta a **piridostigmina** (inhibidor colinesterásico ganglionar/sinusal pleiotrópico, **no** restaurador selectivo de precarga). |
| **Bucle 2 (Ecuación $x_2$ y acople $w_{32}$)** | Entrada $u_2$ (taVNS) amortigua $x_2$; acople $w_{32}$ transmite $x_2 \to x_3$ | $y_2$: índice compuesto vagal-inflamatorio (z-score $\log\text{IL-6}/\text{TNF-}\alpha$ $-$ z-score RMSSD espontáneo $\ge 4$ h post-sesión); $y_{3,\text{clín}}$: DSQ-PEM | (a) $u_2 > 0$ debe reducir $y_2$ frente a *sham*; (b) si $u_2$ reduce $y_2$ ($\le -0,35\text{ DE}$), $w_{32} > 0$ exige reducción inducida aguas abajo en $y_{3,\text{clín}}$. | **(a) Refutación de $u_2 > 0$:** IC 90 % del efecto principal de taVNS sobre $y_2$ en Sem 16 dentro de **$[-0,25\text{ DE};\; +0,25\text{ DE}]$**. **(b) Refutación de $w_{32}$ (condicionada a $\Delta y_2 \le -0,35\text{ DE}$):** IC 90 % del efecto sobre $y_{3,\text{clín}}$ dentro de **$[-0,20\text{ DE};\; +0,20\text{ DE}]$**. | Cambios en COMPASS-31 global cuando $u_2$ no modifica previamente $y_2$ (sin *target engagement* no es posible falsar $w_{32}$). |
| **Bucle 3 (Ecuación $x_3$)** | Estado $x_3$ de sobrecarga iónica muscular en fenotipo con PEM | $y_3$: concentración aparente de $^{23}\text{Na}$-RM muscular en **reposo supino**; bioensayo *ex vivo* $\text{Na}^+_i / \text{Ca}^{2+}$ en miotubos | En POTS+PEM crónico, $x_3^*$ basal debe superar a controles/POTS sin PEM o ser inducible *ex vivo* por suero/IgG. | **Refutación del estado $x_3$ en PEM:** IC 90 % de diferencia estandarizada en $^{23}\text{Na}$-RM basal en reposo dentro de **$[-0,45\text{ DE};\; +0,45\text{ DE}]$** **Y** IC 90 % *ex vivo* en miotubos dentro de **$[-0,35\text{ DE};\; +0,35\text{ DE}]$**. | Provocación post-*tilt* en $^{23}\text{Na}$-RM (restringida exclusivamente a sujetos PEM-Negativos y controles). |
| **Bucle 4 (Dominio cerebrovascular D5)** | *Sin variable de estado propia $x_5$ en M3* (D5 se trata como salida acoplada $y_{\text{CBF}} = h(x_1, x_2)$) | $y_{\text{CBF}}$: $\Delta\text{CBFv}\%$ ortostática en ACM por DTC ajustada por $\text{EtCO}_2$ continuo y PAM | M3 **no** permite falsar una EDO propia para flujo cerebral; se contrasta relevancia observacional mediante equivalencia. | **Descarte de asociación observacional relevante (Etapa 1, $N_{\text{ext}} = 200$):** IC 90 % de la diferencia en $\Delta\text{CBFv}\%$ ajustada entre sujetos con y sin disfunción cognitiva ortostática aguda dentro de **$[-4,0\%;\; +4,0\%]$**. | **Mediación longitudinal exploratoria (Etapa 2):** proporción del efecto de $AB$ vs. $00$ en Sem 16 mediada por $\Delta\text{CBFv}\%$ en Sem 8 (distinguida de predicción). |

---

## 3. Pilar II — Detección: Siete Dominios Desagregados y Validación Externa

### 3.1. Desagregación de Siete Dominios Biológicos Independientes

Para evitar la fusión indebida de constructos fisiopatológicos distintos, el programa mide por separado siete dominios:

1. **D1a — Neuropatía Somática de Fibras Finas:** Densidad de fibras nerviosas intraepidérmicas (**IENFD** en biopsia punch distal a 10 cm sobre el maléolo externo; corte $< \text{Percentil } 5$ normativo por edad y sexo).
2. **D1b — Disfunción Sudomotora Simpática Postganglionar:** Test cuantitativo del reflejo axónico sudomotor (**QSART** en 4 localizaciones estándar). *Se mantiene separado de D1a: IENFD evalúa fibras aferentes somáticas nociceptivas y QSART fibras eferentes autonómicas sudomotoras, con discordancia clínica frecuente.*
3. **D2 — Actividad Funcional IgG anti-GPCR (condicionado a Puerta 0):** Señalización alostérica en célula viva ($\beta$-arrestina / cAMP sobre receptores $\alpha_1, \beta_1, \beta_2, \text{M2}$) utilizando fracción **IgG purificada** libre de catecolaminas y fármacos séricos.
4. **D3 — Equilibrio Peptidérgico RAAS:** Cociente **Ang-(1-7)/Ang II** extraído directamente en tubo con cóctel inhibidor inmediato de proteasas y cuantificado por **LC-MS/MS** tras 30 min en decúbito supino bajo dieta sódica controlada, junto a natriuresis de 24 h.
5. **D4 — Genotipo de Alfa-Triptasemia Hereditaria ($\text{H}\alpha\text{T}$) y Fenotipo Mastocitario:** Se **elimina la triptasa basal $> 8\text{ ng/mL}$ como requisito de cribado o diagnóstico**, dado que existen portadores genéticos confirmados con triptasa normal e hipertriptasemias clonales o nefrogénicas sin $\text{H}\alpha\text{T}$. En todos los sujetos se realiza **ddPCR multiplex específica de alelo** sobre el locus `16p13.3` que cuantifica por separado el **número exacto de copias alélicas $\alpha$ y $\beta$ en *TPSAB1* y *TPSB2*** (`PMC6411063`, `PMC11869997`), definiendo $\text{H}\alpha\text{T}+$ por copias extra de $\alpha$-triptasa en *TPSAB1* (p. ej., $2\alpha:3\beta$, $3\alpha:2\beta$, $3\alpha:3\beta$ frente a diploides de 4 copias). La triptasa sérica basal y *KIT* D816V por PCR digital se registran como covariables para descartar mastocitosis clonal.
6. **D5 — Hemodinámica Cerebrovascular Ortostática:** Cambio porcentual de velocidad media de flujo en arteria cerebral media (**$\Delta\text{CBFv}\%$** por Doppler transcraneal bilateral) registrado junto a capnografía continua ($\text{EtCO}_2$) y presión arterial latido a latido (PAM). *Nota fisiológica:* $\Delta\text{CBFv}\%$ mide velocidad lineal y no equivale automáticamente a flujo volumétrico absoluto salvo calibre estable de ACM, ni se asume inmune a expectativa o ansiedad.
7. **D6 — Homeostasis Muscular de Sodio ($^{23}\text{Na}$-RM, Subestudio Mecanístico Separado):** Concentración tisular aparente de $^{23}\text{Na}$ en tríceps sural por RM multinuclear 3T calibrada con fantomas externos de NaCl, analizada como dominio independiente (nunca fusionada *a priori* con D5).

### 3.2. Etapa 0 (Validación Analítica Ciega, $N = 160$) y Puerta Go/No-Go 0

Se analizan a ciegas $160$ muestras biobancadas: $60$ pacientes con POTS confirmado, **$50$ controles sanos** pareados por edad y sexo, y **$50$ controles clínicos con diagnóstico diferencial** (15 taquicardia sinusal inapropiada, 15 síncope vasovagal reflejo sin POTS, 10 trastorno de ansiedad/pánico con ortostatismo normal y 10 fatiga post-viral sin taquicardia ortostática), más $40$ alícuotas divididas para replicación ciega inter-laboratorio.

* **Criterios de Puerta 0:**
  1. Precisión analítica (LC-MS/MS RAS, ddPCR $\alpha/\beta$-triptasa y bioensayo IgG-GPCR): $\text{CV inter-ensayo} < 15\%$ e $\text{ICC inter-laboratorio} \ge 0,80$ (IC 95 % inf $\ge 0,70$).
  2. **Especificidad evaluada por separado en cada grupo control para D2 (IgG-GPCR):** Límite inferior del IC 95 % exacto de Wilson **$\ge 85,0\%$ tanto en controles sanos como en controles con diagnóstico diferencial**, lo que exige al menos **$48/50$ negativos ($96,0\%$, IC 95 % Wilson: $[86,54\%;\; 98,90\%]$) en sanos Y al menos $48/50$ negativos ($96,0\%$, IC 95 % Wilson: $[86,54\%;\; 98,90\%]$) en diferenciales** (con $47/50$ el límite inferior cae a $83,78\%$).
  3. **Regla epistémica si D2 falla:** El bioensayo queda clasificado exclusivamente como **«no validado para su uso en este programa»** y se retira de Etapas 1–3, sin sustituirlo por IENFD ni afirmar la falsedad universal de la autoinmunidad anti-GPCR.

### 3.3. Etapa 1 ($N_{\text{deriv}} = 200$ + $N_{\text{ext}} = 200$) y Puerta Go/No-Go 1

* **Desenlace primario fisiológico-estructural de Puerta 1 (libre de COMPASS-31):** Presencia en la Cohorte de Validación Externa Independiente ($N_{\text{ext}} = 200$, Centros 4–5; modelo entrenado exclusivamente en $N_{\text{deriv}} = 200$, Centros 1–3) de compromiso neuro-vascular objetivado: **IENFD $< \text{P5}$**, **QSART patológico** o **$\Delta\text{CBFv} \le -20\%$** ajustada por $\text{EtCO}_2$ (prevalencia esperada $\approx 40\%$, $n_1 \approx 80$, $n_0 \approx 120$).
* **Justificación por varianza analítica y simulación Monte Carlo (DGP en Anexo B, `seed = 20261218`):** Bajo el proceso generador $LP_i \sim \mathcal{N}(-0,52;\; 1,45^2)$, $p_i = (1 + e^{-LP_i})^{-1}$, $Y_i \sim \text{Bernoulli}(p_i)$ (prevalencia $= 40,86\%$, $\text{AUC}_{\text{real}} = 0,8112$), con $R = 2.000$ réplicas de máxima verosimilitud logística (IRLS) en $N_{\text{ext}} = 200$, se obtiene $\overline{\text{EE}}(\hat{b}) = \mathbf{0,1631}$ y $\overline{\text{EE}}(\hat{a}_{\text{CITL}}) = \mathbf{0,1696}$.
* **Criterios de Puerta 1 en $N_{\text{ext}} = 200$:**
  1. **Discriminación externa:** $\text{AUC-ROC}$ con límite inferior del IC 95 % de DeLong $\ge 0,70$ (*assurance* de Hanley-McNeil $= \mathbf{84,9\%}$ si $\text{AUC}_{\text{real}} = 0,80$ y **90,1 %** bajo el DGP $\text{AUC}_{\text{real}} = 0,811$).
  2. **Equivalencia TOST de pendiente de calibración ($\alpha = 0,05$ unilateral por cola):** **IC 90 % bilateral ($\hat{b} \pm 1,6449\,\text{EE}(\hat{b})$) íntegramente contenido en $[0,50;\; 1,50]$** (*assurance* empírica = **84,1 %** bajo calibración perfecta $b = 1,0$).
  3. **Equivalencia TOST de *calibration-in-the-large* (CITL):** **IC 90 % bilateral ($\hat{a}_{\text{CITL}} \pm 1,6449\,\text{EE}(\hat{a}_{\text{CITL}})$) íntegramente contenido en $[-0,50;\; +0,50]$** en escala log-odds (*assurance* empírica = **81,0 %** bajo $a_{\text{CITL}} = 0$).
  4. **Estabilidad de fenotipos no supervisados:** $\text{ARI bootstrap} \ge 0,70$ en derivación y *Prediction Strength* de Tibshirani $\ge 0,75$ en $N_{\text{ext}} = 200$.
  5. **Robustez obligatoria por subcomponentes individuales:** Reporte separado de AUC (IC 95 % DeLong), pendiente y CITL para **IENFD $< \text{P5}$**, **QSART patológico** y **$\Delta\text{CBFv} \le -20\%$**, exigiendo $\text{AUC}_{\text{puntual}} \ge 0,60$ en los tres componentes para evitar que el desenlace compuesto dependa de un único dominio.
  6. **Subestudio $^{23}\text{Na}$-RM en reposo ($n = 60$: 20 POTS+PEM, 20 POTS sin PEM, 20 controles sanos):** Comparación primaria en **reposo supino estricto** controlada por Holm-Bonferroni ($\alpha_{\text{FWE}} = 0,05$); la provocación post-*tilt* se realiza **exclusivamente en los 20 POTS sin PEM y 20 controles sanos**.

---

## 4. Pilar III — Solución: Salvaguardas en PEM+, Ensayo Factorial con Sinergia Primaria y Etapa 3

### 4.1. Protección Operativa en Pacientes con PEM / ME-CFS

1. **Estratificación basal obligatoria:** Cribado con **DSQ-PEM** (frecuencia y gravedad $\ge 2/2$, duración $\ge 14$ h) y criterios **IOM (2015) / NICE NG206 (2021)** en **Estrato PEM+** y **Estrato PEM-**.
2. **Exclusión absoluta de *tilt test* provocado en PEM+ y prohibición de ejercicio:** Los sujetos PEM+ quedan excluidos de toda prueba de mesa basculante provocada en las Etapas 1, 2 y 3 (incluyendo $^{23}\text{Na}$-RM provocada) y se elimina el ejercicio programado de todo el programa. Para elegibilidad en PEM+ sin prueba previa reciente ($< 12$ meses) se emplea un **test ortostático activo breve auto-interrumpible** ($\le 5\text{–}10$ min junto a camilla), justificado éticamente por reproducir la toma asistencial ordinaria de constantes vitales, preservar la bomba muscular venosa y otorgar control inmediato al paciente para regresar a decúbito al primer síntoma prodrómico.
3. **Vigilancia diferida y rescate bajo supervisión médica:** Seguimiento telemático a **24 h, 48 h, 72 h y Día 7** (escala PEM 0–10 + actigrafía pasiva). Ante empeoramiento $\ge 2$ puntos persistente a las 72 h: paso a visitas domiciliarias/remotas y evaluación médica en $< 24$ h (reposo en decúbito y rehidratación oral en primera línea; **la sueroterapia salina isotónica IV nunca es automática**, requiriendo valoración y prescripción médica individualizada bajo protocolo supervisado). Un **DSMB independiente** audita trimestralmente los eventos adversos con regla de modificación/parada si la incidencia de PEM grado $\ge 3$ post-visita alcanza el 10 %.

### 4.2. Etapa 2 — Fase 2A: Factorial $2 \times 2$ Desconfundido ($N = 280$) y Grafo Exacto de Maurer-Bretz

* **Intervenciones (Semanas 1–16 tras *run-in* estable de 4 semanas; $70$/celda $\to n_{\text{eff}} = 59$/celda, $N_{\text{eff}} = 236$ tras 15 % pérdidas):**
  - *Soporte basal invariable (Semanas -4 a 28 en las 4 celdas):* Agua/NaCl fijo ajustado por MAPA basal (excluida carga sódica si PA supina $> 130/80$ mmHg), prenda de compresión abdominal diurna (20–30 mmHg) y medicación previa estable $\ge 8$ semanas sin cambios. Prohibido iniciar LDN, vasoconstrictores, ivabradina, respiración a 0,1 Hz o ejercicio.
  - *Factor A:* Piridostigmina sobreencapsulada frente a placebo idéntico (titulación ciega común: 30 mg BID $\to$ 30 mg TID $\to$ 60 mg TID o dosis máxima tolerada $\ge 30$ mg TID).
  - *Factor B:* **taVNS activa** (*cymba conchae*, 20 Hz, 200 $\mu$s, 30 min/día) frente a **taVNS *sham* eléctrica activa en lóbulo auricular** (inervación C2–C3, idéntico umbral perceptivo táctil + *Bang Blinding Index*), realizadas en las **4 celdas** en reposo con **respiración espontánea normocápnica no guiada** (desconfundiendo completamente la respiración).
* **Codificación, terminología factorial y regla direccional de sinergia:**
  - Sea $\Delta Y = Y_{W16} - Y_{W0}$ en COMPASS-31 (0–100), donde **valores negativos ($\Delta Y < 0$) representan mejoría clínica**.
  - Los **efectos simples** son $\delta_{A0} = \mu_{A0} - \mu_{00}$ y $\delta_{0B} = \mu_{0B} - \mu_{00}$. Los **efectos principales marginales factoriales** son $\theta_A = \frac{1}{2}[(\mu_{A0} - \mu_{00}) + (\mu_{AB} - \mu_{0B})]$ y $\theta_B = \frac{1}{2}[(\mu_{0B} - \mu_{00}) + (\mu_{AB} - \mu_{A0})]$. Si los efectos simples de ambas monoterapias son nulos ($\delta_{A0} = \delta_{0B} = 0$) y solo $AB$ mejora en $\delta < 0$, los efectos principales marginales son $\theta_A = \theta_B = \delta/2 \ne 0$ (atenuados a la mitad frente a $\theta_{\text{int}} = \delta$).
  - El parámetro de interacción es $\theta_{\text{int}} = (\mu_{AB} - \mu_{A0}) - (\mu_{0B} - \mu_{00}) = (\mu_{AB} - \mu_{00}) - (\delta_{A0} + \delta_{0B})$. Dado que la mejoría es negativa, **solo se declarará sinergia terapéutica confirmada si se rechaza $H_3: \theta_{\text{int}} = 0$ en la dirección $\hat{\theta}_{\text{int}} < 0$ acompañada de superioridad neta $\hat{\mu}_{AB} - \hat{\mu}_{00} < 0$** (un rechazo con $\hat{\theta}_{\text{int}} > 0$ se clasifica como subaditividad o antagonismo).
  - Dado que **no existe un MCID publicado y consensuado para COMPASS-31 en POTS**, el criterio continuo se complementa a nivel individual con **PGIC** (*Patient Global Impression of Change*), estimando además el MCID anclado por curva ROC como objetivo psicométrico secundario.
* **Procedimiento gráfico cerrado exacto de Maurer-Bretz ($\alpha_{\text{global}} = 0,05$ bilateral):**
  Hipótesis en Semana 16: $H_1$ ($\theta_A = 0$), $H_2$ ($\theta_B = 0$), **$H_3$ ($\theta_{\text{int}} = 0$, en Familia Primaria)**, $H_4$ ($\mu_{AB} - \mu_{00} = 0$ en COMPASS-31) y $H_5$ ($\Delta\text{CBFv}\%$ en ACM ajustada por $\text{EtCO}_2$/PAM en $AB$ vs. $00$).
  - Pesos iniciales: $\mathbf{w}^{(0)} = (0,25;\; 0,25;\; 0,50;\; 0;\; 0) \implies \boldsymbol{\alpha}^{(0)} = (0,0125;\; 0,0125;\; 0,0250;\; 0;\; 0)$.
  - Matriz de transición dirigida $\mathbf{G}^{(0)}$:

$$
\mathbf{G}^{(0)} = \begin{pmatrix}
0 & 0,50 & 0,25 & 0,25 & 0 \\
0,50 & 0 & 0,25 & 0,25 & 0 \\
0,25 & 0,25 & 0 & 0,50 & 0 \\
0 & 0 & 0,50 & 0 & 0,50 \\
0 & 0 & 0,50 & 0,50 & 0
\end{pmatrix}
$$

  Con actualización secuencial estándar (Bretz et al., *Stat Med* 2009): al rechazar $H_i$ con $p_i \le \alpha_{\text{global}} w_i$, $w_j \leftarrow w_j + w_i g_{ij}$ y $g_{jk} \leftarrow (g_{jk} + g_{ji} g_{ik}) / (1 - g_{ji} g_{ij})$ para $j \ne k$.
* **Potencia estadística (MMRM con $\sigma = 14,0$, $r = 0,60 \implies \sigma_{\text{res}} = 11,20$; estimando ICH E9(R1) con sensibilidad MNAR *jump-to-reference*):**
  - $H_1, H_2$ ($\alpha = 0,0125$ bilateral, $\text{EE}_{\text{main}} = 1,458$): **94,7 %** para $|\theta| = 6,0$ (**97,5 %** para $|\theta| = 6,5$).
  - $H_3$ ($\alpha_3 = 0,0250$ bilateral, $\text{EE}_{\text{int}} = 2,916$): **80,1 %** para $\theta_{\text{int}} = -9,0$ (**88,3 %** para $\theta_{\text{int}} = -10,0$).
  - $H_4$ ($AB$ vs. $00$, $n_{\text{eff}} = 59$/celda, $\text{EE} = 2,0621$, $\Delta = -9,0$): **potencia condicional a reciclar $\alpha_4 = 0,0125$** igual a **96,9 %** (normal) / **96,7 %** ($t$ no central exacta, $gl = 231$).
  - La **HRV** (RMSSD en respiración espontánea $\ge 4$ h fuera de sesión de taVNS) se clasifica exclusivamente como marcador fisiológico **exploratorio**.

### 4.3. Etapa 2 — Fase 2B (Semanas 17–28): Retirada Aleatorizada y Regímenes Dinámicos IPW/IPCW

* **Reglas de transición:** Respondedor en Semana 16 ($R_{16} = 1$) si $\Delta\text{COMPASS-31}_{W16-W0} \le -10$ **y** $\text{PGIC} \le 2$ sin rescate previo.
  - **No respondedores ($R_{16} = 0$ en cualquier brazo $A_1$):** Continúan sin re-aleatorización en su asignación ciega de Fase 2A hasta Semana 28 (probabilidad $= 1,0$).
  - **Respondedores de $00$ ($R_{16} = 1, A_1 = 00$):** Continúan en doble-placebo ciego hasta Semana 28 (probabilidad $= 1,0$).
  - **Respondedores de brazos activos ($R_{16} = 1, A_1 \in \{A0, 0B, AB\}$):** Re-aleatorizados 1:1 de forma ciega estratificada por `Celda × PEM` a **Continuación activa ($C$)** o **Retirada ciega a placebo+sham ($W$, desescalada en Sem 17, libres de estímulo activo en Sem 18–28)**, con $\pi_z(A_1, \text{PEM}) = 0,50$.
  - **Recaída y rescate ético:** Pérdida $\ge 50\%$ de la mejoría en COMPASS-31 (mínimo $+6$ puntos, confirmada a 7 días) **y** empeoramiento $\ge 1$ punto en PGIC/CGI-S $\to$ **rescate abierto en $< 48$ h** (contabilizado como fracaso en el estimando compuesto binario).
* **Pesos dinámicos IPW/IPCW (Lunceford et al., *Biometrics* 2002):** Para cada sujeto $i$ con $A_{1,i} = AB$ y no censurado en Semana 28 ($C_{28,i} = 0$), con probabilidad de permanencia $\hat{K}_i = \hat{P}(C_{28,i} = 0 \mid \mathbf{X}_{0,i}, A_{1,i}, Y_{W16,i}, R_{16,i}, A_{2,i})$ y varianza robusta *sandwich*:

$$
W_i(d_W) = \frac{1 - C_{28,i}}{\hat{K}_i}\left[(1 - R_{16,i}) + R_{16,i}\,\frac{\mathbb{I}(A_{2,i} = W)}{\hat{\pi}_W(AB, \text{PEM}_i)}\right], \qquad W_i(d_C) = \frac{1 - C_{28,i}}{\hat{K}_i}\left[(1 - R_{16,i}) + R_{16,i}\,\frac{\mathbb{I}(A_{2,i} = C)}{\hat{\pi}_C(AB, \text{PEM}_i)}\right]
$$

* **Tres contrastes diferenciados y alcance inferencial:**
  1. **$d_W$ vs. $d_{00}$:** Evalúa si una estrategia de 16 semanas de $AB$ seguida de retirada en respondedores (y continuación en no respondedores) produce un beneficio poblacional en Semana 28 superior a 28 semanas de placebo/historia natural.
  2. **$d_C$ vs. $d_{00}$:** Evalúa el beneficio poblacional a 28 semanas manteniendo $AB$ en los respondedores frente a placebo/historia natural.
  3. **$C$ vs. $W$ condicional en respondedores ($R_{16} = 1$):** Estima exclusivamente la pérdida de efecto al retirar frente a mantener en quienes ya respondieron. Para detectar una caída de remisión del 80 % ($C$) al 45 % ($W$) ($\alpha = 0,05$ bilateral): agrupando respondedores de brazos activos estratificados por brazo (**escenario $40\text{ vs. }40$**), potencia = **91,4 %** (score / **90,6 %** conservador); restringido a respondedores de $AB$ (**escenario $20\text{ vs. }20$**), potencia = **63,7 %** (**62,8 %** conservador, potencia moderada).
  - *Propiedades estadísticas:* Los estimadores $d_W$ vs. $d_{00}$ y $d_C$ vs. $d_{00}$ son **asintóticamente consistentes** bajo probabilidades de re-aleatorización conocidas por diseño, positividad, adherencia a la transición y ausencia de abandono o censura informativa no medida (MAR longitudinal con modelo IPCW $\hat{K}_i$ correctamente especificado). La persistencia clínica post-retirada mide durabilidad clínica, **no demuestra por sí sola biestabilidad matemática**. La comparación directa no ponderada de respondedores $W$ frente a respondedores de $00$ se restringe a análisis **descriptivo/exploratorio** (IC 95 % sin valor $p$).

### 4.4. Etapa 3: ECA Estratificado de 9 Meses con SCIG en Cohorte 1A-AI ($N = 84$) y Marco Regulatorio

* **Cohorte Primaria 1A-AI (sin sustitución encubierta si falla D2):** Pacientes con daño axonal periférico objetivo (**IENFD $< \text{P5}$ y/o QSART patológico**) **más** autoinmunidad sistémica u órgano-específica documentada mediante pruebas de laboratorio clínico (anti-gAChR $\alpha_3$, SSA/SSB, ANA $\ge 1:160$ con clínica autoinmunológica u otra autoinmunidad documentada). Si el bioensayo D2 superara Puerta 0, los pacientes IgG-GPCR+ sin criterios 1A-AI conformarían un **piloto exploratorio independiente**, nunca mezclado ni intercambiado con la Cohorte 1A-AI.
* **Homogeneización y estratificación:** Todos los candidatos (Fuente S1 post-Etapa 2 y Fuente S2 red multicéntrica) deben haber completado exactamente **16 semanas documentadas de régimen activo $AB$** y persistir refractarios ($\text{COMPASS-31} \ge 35$ y $\text{PGIC} \ge 3$). Aleatorización 1:1 ($42$ SCIG $1,0\text{ g/kg/mes}$ + $AB$ vs. $42$ placebo subcutáneo + $AB$, 9 meses) estratificada por `Fuente (S1/S2) × Patrón neuropático (IENFD/QSART) × PEM (+/-)`, con test preespecificado de heterogeneidad `Tratamiento × Fuente` ($p < 0,10$ obliga a reportar estimaciones separadas).
* **Potencia exacta bajo distribución $t$ no central ($N = 84 \to N_{\text{eff}} = 70$, $35$/brazo tras 15 % pérdidas, $gl = 63$, $t_{0,975;\; 63} = 1,99834$, $\sigma_{\text{res}} = 11,50$, $\alpha = 0,05$ bilateral):** **81,7 %** para $\Delta = -8,0$ puntos y **86,1 %** para $\Delta = -8,5$ puntos en $\Delta\text{COMPASS-31}_{M9-M0}$ (secundario jerarquizado 1: $\Delta\text{IENFD}$ en biopsia pareada al Mes 9).
* **Seguridad de SCIG y clasificación regulatoria:** En las fichas técnicas regulatorias de SCIG, la **advertencia recuadrada (*boxed warning*) se refiere específicamente al riesgo de trombosis** (arterial y venosa), mientras que el **síndrome de meningitis aséptica**, la **hemólisis / anemia hemolítica**, la **disfunción renal** y la anafilaxia figuran en **Advertencias y Precauciones especiales de empleo**. Se excluyen pacientes con antecedente tromboembólico o trombofilia y se elimina toda referencia a microcoágulos no validados como justificación terapéutica. Las Etapas 2 y 3 se tramitan como **Ensayos Clínicos Estándar Fase II con Medicamento vía CTIS (Reglamento UE 536/2014)** coordinado con **MDR (UE) 2017/745** para el dispositivo taVNS activo/*sham*.

---

## 5. Referencias Comprobadas (Borrador Pendiente de Auditoría Bibliográfica Exhaustiva)

*Nota metodológica:* Se han comprobado los identificadores primarios (DOI/PMID/NCT) listados abajo; antes de cualquier envío regulatorio o publicación formal, los resultados completos de cada ensayo y las fichas técnicas regulatorias deben someterse a auditoría bibliográfica exhaustiva.

| Referencia | Contenido Científico Citado | Identificador Primario Comprobado | Nota de Revisión |
| :--- | :--- | :--- | :--- |
| **Chung TH, Raj SR.** *JAMA* (2026) | Revisión clínica y fisiopatológica de POTS | `doi:10.1001/jama.2026.14809` / `PMID: 42635998` | Verificada. |
| **Shinno K, et al.** *BioPsychoSoc Med* (2026;20:16) | Cohorte nacional japonesa pediátrica OD ($N = 7.213$) | `doi:10.1186/s13030-026-00363-1` | Verificada. |
| **Löhn M, Wirth KJ.** *J Transl Med* (2024;22:630) | Hipótesis de canal TRPM3 y LDN en ME/CFS | `doi:10.1186/s12967-024-05412-3` / `PMID: 38965646` | Verificada (artículo teórico, no ECA). |
| **Stavrakis S, et al.** *JACC Clin Electrophysiol* (2024) + ECA Viena | ECA sham-controlado de taVNS en POTS y factorial respiratorio | `doi:10.1016/j.jacep.2023.10.015` / `PMID: 37999672`; `NCT06996314` | Verificados. |
| **Vernino S, et al.** *Clin Auton Res* (2024) — **iSTAND** | ECA piloto IVIG vs. albúmina en POTS autoinmune | `doi:10.1007/s10286-024-01020-9` / `PMID: 38311655` | Corregida frente al comentario editorial de Chémali et al. (`35(2):335-337`). |
| **argenx / NIH RECOVER-AUTONOMIC** | ECA Fase II Efgartigimod y plataforma IVIG 9 meses | `NCT05633407` y `NCT06305793` (`NCT06305780`) | Verificados en ClinicalTrials.gov. |
| **Joseph P, Systrom DM, et al.** *Chest* (2022;162:1) | ECA agudo invasivo (iCPET) de piridostigmina | `doi:10.1016/j.chest.2022.04.146` / `PMID: 35526605` | Verificada (población ME/CFS, dosis única). |
| **Mustafa HI, Raj SR, et al.** *Heart Rhythm* (2011;8:422-428) | Ang II elevada, baja ACE2 y paradoja renina-aldosterona | `doi:10.1016/j.hrthm.2010.11.025` / `PMID: 21156230` | Corregida revista respecto al borrador inicial. |
| **Lyons JJ, et al. / Revisiones $\text{H}\alpha\text{T}$** | Genotipado ddPCR $\alpha/\beta$-triptasa en *TPSAB1/TPSB2* | `PMC6411063` y `PMC11869997` | Base metodológica del dominio D4. |
| **Bretz F, Maurer W, et al.** *Stat Med* (2009;28:586-604) | Procedimientos gráficos cerrados de multiplicidad | `doi:10.1002/sim.3495` | Base del grafo de Etapa 2. |
| **Lunceford JK, Davidian M, Tsiatis AA.** *Biometrics* (2002;58:48-57) | Estimación IPW de regímenes dinámicos en dos etapas | `doi:10.1111/j.0006-341X.2002.00048.x` | Base de Fase 2B. |
| **Riley RD, et al.** *Stat Med* (2021;40:4230-4251) | Cálculo muestral para validación externa y calibración | `doi:10.1002/sim.9025` | Base de $N_{\text{ext}} = 200$ en Etapa 1. |

*Nota documental:* Las citas truncadas o no verificables del borrador inicial (p. ej., referencias genéricas a *"Cell (2026)"* sin autor ni DOI) quedan excluidas del sustento probatorio.

---

## Anexo: Reproducción Numérica y Formalización Matemática (Lean 4)

* **Script de reproducción numérica:** [`code/gate1_calibration_mc.py`](../code/gate1_calibration_mc.py) (Python 3 estándar, `seed = 20261218`). Reproduce la simulación Monte Carlo de Puerta 1, localiza numéricamente los equilibrios de M3 en $[0, 1]^4$ y calcula los cuatro autovalores del Jacobiano $4 \times 4$ en cada equilibrio. *Alcance:* es un script de reproducción numérica; no demuestra unicidad global de raíces, invarianza analítica ni validez empírica o clínica.
* **Lemas matemáticos formalizados en Lean 4:** [`lean/DnivbLemmas.lean`](../lean/DnivbLemmas.lean). Verifica formalmente lemas algebraicos y de frontera (subtangencialidad de M3 en $[0, 1]^4$, identidades factoriales $\theta_A = \theta_B = \delta/2$ y conservación de pesos del grafo de Maurer-Bretz). *Alcance:* Lean verifica únicamente estos lemas matemáticos; **no** certifica la veracidad biológica de DNIVB ni la eficacia o seguridad clínica de ninguna intervención.
