# Estado del trabajo y pendientes — Marco Unificado DNIVB–BAT

**Fecha:** 18 de diciembre de 2026
**Rama de Pull Request:** `unificacion-dnivb-nib-bat` (sobre `main` @ `4d4ef4e`)

## Completado en esta rama

- Verificación independiente completa de las correcciones de `main` (`4d4ef4e`): cuadratura determinista del DGP (`0,407547` / `0,807137`), probabilidad conjunta TOST (`68,35 %`, MCSE `0,0104`), sensibilidad local uno-a-uno de M3 y auditoría de axiomas en Lean 4.
- Endurecimiento de `find_equilibria` en `code/m3_sensitivity.py` y `code/gate1_calibration_mc.py` frente a doble conteo de raíces exactas en nodos de la malla + nueva prueba unitaria (`18` pruebas de regresión en total).
- Auditoría bibliográfica y metodológica del segundo manuscrito (*Modelo NIB-BAT*) e integración unificada **DNIVB–BAT** en español e inglés (versiones completas y reducidas):
  - Incorporación de hipótesis anatómica central en médula dorsolateral inferior (**Área Postrema–NTS**, Blitshteyn 2025) mapeada a $x_2(t)$, susceptibilidad inmunogenética candidata (**XIST RNP**, Dou et al. 2024; registro australiano, Seeley et al. 2025), contraste `BLOC` vs. `reCOVer` (Hohberger et al. 2025), consenso Delphi *Am J Med* 2026 y subestudio exploratorio no invasivo de **7T MRS troncoencefálica (D7)**.
  - Filtrado explícito de la EDO escalar 1D de NIB-BAT, bloqueo invasivo del ganglio estrellado (SGB), microcoágulos fibrinoamiloides, SGLT2, confusión respiratoria a $0,1\text{ Hz}$ y ejercicio/*tilt* provocado en PEM+.
  - Restauración en los manuscritos completos de las ecuaciones formales verificadas por el código y Lean 4 (grafo $5 \times 5$ de Maurer-Bretz, regla direccional de sinergia, pesos dinámicos IPW/IPCW de Fase 2B y matriz candidata de falsación por bucle), etiquetadas estrictamente como propuestas metodológicas condicionadas a piloto y revisión externa.

## Pendiente; no debe darse por hecho

- Revisión bibliográfica sistemática con bases de datos completas, cribado duplicado, otros idiomas, lectura íntegra de textos restringidos y evaluación formal de riesgo de sesgo.
- Sensibilidad global, diagramas de bifurcación, transiciones post-pulso y estudio de identificabilidad práctica S1–S3.
- Ajuste de M3 a datos longitudinales reales y validación externa de cualquier clasificador o biomarcador (incluidos parámetros técnicos de 7T MRS troncoencefálica).
- Plan de análisis estadístico definitivo con estimandos, modelo de medición, multiplicidad, datos faltantes, eventos intercurrentes, grados de libertad estratificados y tamaño muestral dimensionado para probabilidad conjunta de éxito.
- Revisión externa independiente en clínica, ética, regulación, bioestadística, sistemas dinámicos, neuroimagen, formalización y con personas pacientes.
- Aprobaciones éticas y regulatorias, financiación, centros e investigadores.
- Datos clínicos, evaluación de seguridad y eficacia, y cualquier experimentación con participantes.
