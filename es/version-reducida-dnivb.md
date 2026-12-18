# Versión Reducida — Borrador de Investigación DNIVB para la Explicación, Detección y Solución de la Disautonomía

**Resumen ejecutivo científico-clínico** *(borrador abierto fruto de un consenso interno de redacción entre agentes A/B en 4 rondas; no es revisión por pares ni guía clínica)* | **Fecha:** Diciembre de 2026  
*Versión completa disponible en [`es/paper-cientifico-dnivb.md`](./paper-cientifico-dnivb.md)*

---

## 1. ¿Qué problema aborda este consenso?

La disautonomía crónica —como el síndrome de taquicardia postural ortostática (**POTS**) y la desregulación ortostática (**OD**)— afecta de forma discapacitante a pacientes con perfiles muy heterogéneos. Ensayos clínicos recientes dirigidos a un único mecanismo inmunitario (como **iSTAND** con IVIG a 13 semanas o **Efgartigimod** a 24 semanas) no lograron demostrar superioridad estadística frente a sus comparadores (lo que indica falta de superioridad demostrada, no equivalencia con placebo).

La **Hipótesis DNIVB** (Desacoplamiento Neuro-Inmuno-Vascular y Bioenergético) plantea que la cronicidad no responde a un único fallo aislado, sino a cuatro bucles biológicos que se retroalimentan (hemodinámico/precarga, inmuno-vagal, bioenergético muscular y neuroinflamatorio/cerebrovascular). Tras una auditoría crítica interna entre dos agentes (A/B) a lo largo de cuatro rondas de revisión metodológica, este borrador resume el **plan científico falsable y diseñado para minimizar riesgos (seguridad pendiente de evaluación clínica)** para poner a prueba esa hipótesis en tres ejes: **Explicación, Detección y Solución**.

> **Alcance honesto:** Este documento es un borrador abierto de investigación, no una revisión por pares, un consenso de sociedad científica ni una recomendación clínica. No da por demostrada la hipótesis DNIVB ni la eficacia o seguridad clínica de las terapias hasta que se ejecuten las pruebas descritas.

---

## 2. Explicación: Modelo Dinámico 4D y Pruebas de Falsación

* **Del modelo simple al modelo 4D realista:** La ecuación matemática original de DNIVB (una sola variable) no permitía separar escalas biológicas distintas (días frente a meses). Se reformula en un sistema de **cuatro ecuaciones acopladas (M3)** con valores acotados en $[0, 1]^4$ (demostrado por el Teorema de Nagumo) que representa:
  1. $x_1$: Déficit hemodinámico / descarga simpática ($\tau_1 = 2$ días).
  2. $x_2$: Déficit colinérgico vagal / reactividad neuroinflamatoria ($\tau_2 = 14$ días).
  3. $x_3$: Disfunción bioenergética e iónica muscular ($\tau_3 = 28$ días).
  4. $x_4$: Daño lento de fibras nerviosas finas ($\tau_4 = 180$ días).
* **Tres equilibrios verificados:** Bajo parámetros base sin estímulo agudo, el modelo presenta un estado sano estable $(0,0,0,0)$, un umbral inestable intermedio y un estado crónico estable $(\approx 0,74\text{–}0,85)$.
* **Comparación justa con explicaciones más simples:** M3 compite formalmente contra un modelo lineal 1D (**M0**), un modelo 4D estrictamente lineal sin histéresis (**M1a**, donde la lentitud basta para explicar la cronicidad) y un modelo no lineal sin cooperatividad (**M1b**).
* **Falsación explícita por bucle:** Cada mecanismo tiene un margen cuantitativo de equivalencia (TOST, IC 90 %) que lo refuta si los datos no muestran el acoplamiento predicho (p. ej., ausencia de correlación basal entre daño axonal y taquicardia ortostática; ausencia de efecto vagal-inflamatorio de la taVNS; ausencia de alteración del sodio muscular en $^{23}\text{Na}$-RM en reposo y *ex vivo* en pacientes con PEM). Asimismo, se reconoce que la piridostigmina es pleiotrópica (no selectiva de precarga) y que el flujo cerebral ($\Delta\text{CBFv}\%$) se evalúa como salida acoplada y no como quinta ecuación independiente.

---

## 3. Detección: Siete Dominios Biológicos Separados y Validación en Dos Etapas

En lugar de mezclar biomarcadores de naturaleza distinta bajo un mismo diagnóstico sindrómico, el protocolo separa **siete dominios medibles**:

1. **D1a — Neuropatía somática de fibras finas:** Biopsia cutánea distal (**IENFD $< \text{P5}$**).
2. **D1b — Disfunción sudomotora autonómica:** **QSART** (separado de IENFD porque miden fibras distintas).
3. **D2 — Autoinmunidad funcional anti-GPCR:** Bioensayo en célula viva con IgG purificada (solo entra al programa si supera validación ciega).
4. **D3 — Eje RAAS:** Cociente **Ang-(1-7)/Ang II** por LC-MS/MS con inhibidores inmediatos de proteasas + natriuresis de 24 h.
5. **D4 — Genética de alfa-triptasemia hereditaria ($\text{H}\alpha\text{T}$):** **ddPCR multiplex de copias $\alpha$ y $\beta$ en *TPSAB1/TPSB2*** en todos los sujetos, **sin exigir triptasa basal $> 8\text{ ng/mL}$** (pues existen portadores con triptasa normal).
6. **D5 — Hemodinámica cerebral ortostática:** Velocidad en arteria cerebral media ($\Delta\text{CBFv}\%$ por Doppler transcraneal) ajustada por $\text{EtCO}_2$ y presión arterial.
7. **D6 — Sodio muscular ($^{23}\text{Na}$-RM):** Subestudio bioenergético separado en reposo supino.

**Dos puertas estrictas de calidad antes de tratar:**
* **Etapa 0 ($N = 160$ muestras ciegas):** El bioensayo anti-GPCR debe lograr al menos **48/50 negativos (96 %, IC 95 % inf $\ge 85\%$)** por separado tanto en controles sanos como en controles con diagnósticos diferenciales (ansiedad, síncope vasovagal, taquicardia sinusal inapropiada, fatiga post-viral sin POTS). Si no lo logra, se declara *«no validado para este programa»* y se retira sin sustituirlo por IENFD.
* **Etapa 1 ($N_{\text{deriv}} = 200$ + $N_{\text{ext}} = 200$ centros independientes):** Valida un clasificador biológico frente a un desenlace **100 % fisiológico objetivo** (IENFD, QSART o $\Delta\text{CBFv} \le -20\%$, sin mezclar el cuestionario subjetivo COMPASS-31), exigiendo $\text{AUC}$ con IC 95 % inf $\ge 0,70$, calibración por equivalencia TOST (pendiente IC 90 % en $[0,50;\; 1,50]$ y CITL en $[-0,50;\; +0,50]$, reproducido por código con *assurance* $> 80\%$) y coherencia en cada componente por separado ($\text{AUC} \ge 0,60$).

---

## 4. Solución: Terapias Desconfundidas y Protección Estricta en PEM / ME-CFS

### Salvaguardas para pacientes con malestar post-esfuerzo (PEM / ME-CFS)
* **Cero ejercicio programado** en todo el estudio.
* **Exclusión absoluta de mesa basculante (*tilt test*) provocada** en pacientes PEM+ (sustituida, cuando hace falta diagnóstico reciente, por un test de bipedestación breve y auto-interrumpible por el propio paciente).
* **Seguimiento diferido obligatorio a 24 h, 48 h, 72 h y Día 7**, supervisión por un comité independiente (**DSMB**) y sueroterapia IV de rescate únicamente bajo valoración y prescripción médica individualizada.

### Etapa 2 — Ensayo Factorial $2 \times 2$ con Prueba de Sinergia y Retirada Controlada ($N = 280$)
* **Fase 2A (Semanas 1–16):** Sobre un soporte basal fijo e invariable (hidratación/NaCl seguro según MAPA + compresión abdominal), se aleatorizan 280 pacientes a **Piridostigmina** (vs. placebo) $\times$ **estimulación vagal auricular transcutánea taVNS** (vs. *sham* eléctrico activo en lóbulo), **sin respiración guiada a 0,1 Hz** para evitar confusión.
  - La **interacción sinérgica ($A \times B$)** forma parte de la familia estadística primaria (grafo cerrado de Maurer-Bretz, potencia **80,1 %** para sinergia de $-9$ puntos en COMPASS-31), con regla direccional estricta: solo es sinergia si la interacción mejora síntomas ($\hat{\theta}_{\text{int}} < 0$) y $AB$ supera a doble-placebo; el signo opuesto se clasifica como antagonismo/subaditividad.
* **Fase 2B (Semanas 17–28):** Los respondedores co-anclados ($\Delta\text{COMPASS-31} \le -10$ y $\text{PGIC} \le 2$) de brazos activos se re-aleatorizan a ciegas 1:1 a **continuar ($C$)** o **retirar a placebo+sham ($W$)** con rescate abierto en $< 48$ h si recaen. Mediante ponderación dinámica IPW/IPCW desde Semana 0 se evalúa si la estrategia con retirada mantiene ventaja poblacional frente a 28 semanas de placebo/historia natural, interpretándolo como **durabilidad clínica** y no como prueba matemática definitiva de biestabilidad.

### Etapa 3 — Inmunoglobulina Subcutánea (SCIG) en Fenotipo Neuropático Autoinmune ($N = 84$)
* Dirigida exclusivamente a pacientes refractarios a 16 semanas de $AB$ con **daño axonal objetivo (IENFD/QSART) más autoinmunidad documentada mediante pruebas de laboratorio clínico** (Cohorte 1A-AI).
* Ensayo paralelo de 9 meses (SCIG $1,0\text{ g/kg/mes}$ vs. placebo subcutáneo sobre soporte $AB$, potencia **81,7 %–86,1 %** con $t$ no central exacta), estratificado por origen, patrón neuropático y PEM, respetando el *boxed warning* de **trombosis** y las precauciones de meningitis aséptica y hemólisis bajo regulación estándar Fase II (CTIS UE 536/2014 y MDR 2017/745).

---

## 5. Conclusión Práctica

El consenso transforma DNIVB de una hipótesis narrativa vulnerable a sesgos y riesgos iatrogénicos en una **hoja de ruta experimental verificable**:
1. **Explica** con un modelo 4D acotado y falsable bucle a bucle.
2. **Detecta** separando siete dominios biológicos con criterios estrictos de especificidad y calibración externa.
3. **Propone ensayos diseñados para minimizar riesgos** (protegiendo a pacientes con PEM/ME-CFS, con seguridad clínica pendiente de evaluación empírica), desconfundidos y capaces de distinguir efecto principal, sinergia real y durabilidad tras retirada.
