# Revisión estadística y del modelo — borrador DNIVB

**Fecha:** 18 de diciembre de 2026
**Estado:** comprobación computacional independiente realizada por un agente de IA; no sustituye la revisión externa en bioestadística, sistemas dinámicos o medicina clínica.

## 1. Comprobaciones reproducibles

- `bash code/verify.sh` ejecuta dieciocho pruebas de regresión (incluida la protección frente a doble conteo de raíces alineadas con nodos de la malla), compara las salidas de reproducción, cuadratura, estadística y sensibilidad con sus archivos esperados, compila Lean con advertencias tratadas como errores y compara dieciséis auditorías de axiomas. Todas pasaron.
- El ajuste logístico endurecido conserva la salida original en la simulación con semilla 20261218. Ahora rechaza predictores constantes, separación completa, matrices singulares y falta de convergencia.
- El polinomio característico de `diag(1,2,3,4)` produce `[1, −10, 35, −50, 24]`, y el algoritmo recupera las raíces 1, 2, 3 y 4. El Jacobiano M3 coincide con diferencias finitas centrales en el punto de prueba.
- Los intervalos de Wilson del 95 % son `[0,865399; 0,988961]` para 48/50 y tienen límite inferior `0,837829` para 47/50. Los valores del manuscrito son correctos, pero debe decirse «intervalo de Wilson», no «intervalo exacto de Wilson».

## 2. Discrepancias numéricas que exigen corrección

| Elemento | Manuscrito | Comprobación independiente | Acción requerida |
|---|---:|---:|---|
| Prevalencia del proceso generador | 0,4086 | **0,4075474864** | Corregir texto y código; la integración de Gauss-Hermite con 64, 128 y 256 nodos y varias mallas convergentes dio el mismo valor. |
| AUC del proceso generador | 0,8112 | **0,807137188** | Corregir texto y código; se integraron las densidades condicionales con refinado progresivo de malla hasta 1.000.001 puntos. |
| Éxito TOST de pendiente | 0,841 | 0,8410 marginal | Conservar solo como resultado marginal condicional al proceso generador. |
| Éxito TOST de CITL | 0,810 | 0,8100 marginal | Conservar solo como resultado marginal condicional al proceso generador. |
| Éxito de ambos criterios a la vez | No informado; el resumen podía inducir a creer >0,80 | **0,6835** | Informar la probabilidad conjunta y su error de Monte Carlo; no presentar las marginales como éxito conjunto. |
| Media de pendiente estimada | No informada | 1,032538 | Revela sesgo de muestra finita; no debe interpretarse como calibración perfecta en cada réplica. |
| Media de CITL estimado | No informada | −0,004367 | Documentar junto con la variabilidad y el error de Monte Carlo. |

La probabilidad conjunta se calculó con las mismas 2.000 réplicas, `N = 200` y semilla 20261218. Su error típico de Monte Carlo es aproximadamente `sqrt(0,6835 × 0,3165 / 2000) = 0,0104`; por tanto, incluso la incertidumbre de simulación debe informarse junto con cualquier porcentaje.

## 3. Potencia: qué coincide y qué falta justificar

Se recalcularon las aproximaciones normales con la distribución normal estándar:

- H1/H2, `α = 0,0125`, error típico 1,458: potencia 0,947117 para efecto 6 y 0,975029 para 6,5. Coincide con 94,7 % y 97,5 %.
- H3, `α = 0,025`, error típico 2,916: 0,800949 para interacción 9 y 0,882574 para 10. Coincide con 80,1 % y 88,3 %.
- H4, `α = 0,0125`, error típico 2,0621 y efecto 9: 0,969034. Coincide con la aproximación normal del 96,9 %.
- Retirada, dos proporciones 0,80 frente a 0,45: aproximación 0,913957 con 40/40 y 0,636790 con 20/20. Coincide con las cifras normales aproximadas; las variantes conservadoras basadas en la prueba de puntuación necesitan otro cálculo documentado.

Estas coincidencias **no validan el MMRM completo**, las pérdidas, la adherencia, la multiplicidad ni el grafo de Maurer-Bretz. Deben etiquetarse como aproximaciones bajo supuestos, no como potencia garantizada.

Para la etapa 3 se integró la distribución $t$ no central con error típico `11,5 × sqrt(2/35) = 2,7490258`:

- Con 63 grados de libertad, crítico 1,99834054: potencia 0,817408 para efecto 8 y 0,860946 para 8,5. Reproduce 81,7 % y 86,1 %.
- Con 68 grados de libertad, propio de una comparación $t$ simple de 35 por grupo: crítico 1,99546893; potencia 0,818280 y 0,861722.

La fórmula es reproducible, pero el manuscrito no deriva los 63 grados de libertad del modelo estratificado. Deben preespecificarse la ecuación del análisis, los parámetros que consumen grados de libertad y la regla ante estratos escasos.

## 4. Problemas de inferencia y del modelo M3

1. **Parámetros presentados como estimados sin ajuste documentado.** La tabla debe llamarlos «valores ilustrativos fijados para simulación». No hay datos, funciones de verosimilitud, perfiles ni intervalos que respalden «estimado por verosimilitud de perfil».
2. **Experimentos S1–S3 no reproducidos.** El repositorio contiene la simulación de calibración y los equilibrios, pero no los diagramas de bifurcación, las 236 trayectorias ni los perfiles de identificabilidad descritos. Deben marcarse como propuestos o implementarse.
3. **Búsqueda de equilibrios limitada.** Los cambios de signo en una malla no excluyen raíces tangentes ni demuestran unicidad global. La redacción ya se corrigió en ese sentido.
4. **Constantes de semisaturación.** El script usa un único `K` para K2, K3 y K4; solo coincide con el manuscrito porque los tres valores base son 0,22. Un análisis de sensibilidad debe permitir constantes distintas.
5. **Restricciones saturadas.** En los valores base, `c10 + w13 + w14 = 1` y `c40 + b4 = 1`; otras sumas son 0,95. Toda perturbación debe comprobar las restricciones antes de interpretar invarianza o estabilidad.
6. **Asociación transversal no identifica acoplamientos dinámicos.** Una correlación basal entre observables no estima por sí sola `w13`, `w14` o `w32`. Se necesitarían modelos de medición, diseño longitudinal y análisis de identificabilidad.
7. **Márgenes TOST sin justificación empírica suficiente.** Equivalencia de una correlación no refuta todo un mecanismo; como máximo refuta una magnitud de asociación bajo el modelo de medición y los supuestos indicados. Deben justificarse los márgenes y controlar la multiplicidad.
8. **Desenlace compuesto heterogéneo.** IENFD, QSART y velocidad cerebral miden constructos y errores distintos. Deben preespecificarse la regla de combinación, los análisis por componente y las limitaciones metrológicas.
9. **Resultados no implementados.** el AUC con el método de DeLong, el ARI mediante bootstrap, la fuerza de predicción de Tibshirani y el aseguramiento de Hanley-McNeil citado no se reproducen con el script actual. No deben presentarse como verificados hasta disponer de código y pruebas.
10. **Alcance de Lean.** Los teoremas son paramétricos sobre una interfaz propia, sin instancia para ℝ o ℚ; Maurer-Bretz está formalizado solo para H3 bajo supuestos concretos. La redacción y la CI ya reflejan estos límites.

## 5. Trabajo prioritario y estado de implementación

1. **Implementado:** `code/dgp_metrics.py` reproduce prevalencia 0,407547 y AUC 0,807137; `code/gate1_calibration_mc.py` añade éxito conjunto 0,6835 y error de Monte Carlo 0,0104; `code/statistical_checks.py` reproduce Wilson y las potencias documentadas. Las salidas se comparan en CI.
2. **Implementado localmente:** `code/m3_sensitivity.py` permite K2/K3/K4 distintos y comprueba restricciones. En 28 perturbaciones uno-a-uno, 23 son admisibles y 5 las violan; 15 cambian el equilibrio crónico y ninguna lo vuelve inestable. Falta una sensibilidad global y la interpretación clínica, que no debe inferirse de este resultado local.
3. **Consolidado en la unificación DNIVB–BAT:** separar en los manuscritos «resultado reproducido», «aproximación bajo supuestos» y «análisis propuesto no ejecutado», restaurando las fórmulas explícitas del grafo $5 \times 5$ de Maurer-Bretz, la regla direccional de sinergia y los pesos dinámicos IPW/IPCW de Fase 2B para mantener correspondencia 1-a-1 con `code/statistical_checks.py` y `lean/DnivbLemmas.lean`.
4. **Pendiente:** redactar un plan de análisis que preespecifique estimandos, modelo de medición, multiplicidad, datos faltantes, eventos intercurrentes, criterio de tamaño muestral y probabilidad conjunta de éxito.
5. **Pendiente y no sustituible por este informe:** someter el plan y los cálculos a revisión bioestadística y clínica externa antes de cualquier estudio con participantes.
