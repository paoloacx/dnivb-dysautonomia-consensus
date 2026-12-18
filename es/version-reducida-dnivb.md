# Versión reducida — Hipótesis DNIVB y disautonomía crónica

**Borrador abierto de investigación** resultado de un consenso interno entre agentes de IA A/B; no es revisión por pares, consenso científico externo, guía clínica ni certificación.
**Fecha:** 18 de diciembre de 2026
[Versión completa](./paper-cientifico-dnivb.md)

## 1. ¿Qué se pregunta este borrador?

Si algunos casos de disautonomía crónica podrían mantenerse por interacciones entre mecanismos hemodinámicos, inmuno-vagales, bioenergéticos y neuroinflamatorios. La hipótesis DNIVB sirve para formular esa pregunta; **la evidencia actual no demuestra esa red causal**.

## 2. Qué se ha hecho

- Revisión bibliográfica estructurada inicial, con fuentes y limitaciones de acceso documentadas; no es una revisión sistemática exhaustiva.
- Comprobaciones numéricas reproducibles para calibración, proceso generador, equilibrios, Jacobiano y potencia bajo supuestos.
- Sensibilidad local uno-a-uno del modelo ilustrativo M3, con K2/K3/K4 distintos y control de restricciones.
- Lemas algebraicos y de frontera en Lean 4, de alcance paramétrico y sin instancias para ℝ o ℚ.

## 3. Resultados numéricos reproducidos

| Análisis | Resultado | Interpretación correcta |
|---|---:|---|
| Proceso generador simulado | Prevalencia 0,407547; AUC 0,807137 | Valores del modelo matemático, no datos de pacientes. |
| TOST de pendiente | 84,1 % marginal | Condicional al proceso generador. |
| TOST de CITL | 81,0 % marginal | Condicional al proceso generador. |
| Ambos TOST a la vez | **68,35 %**; error de Monte Carlo 0,0104 | No debe resumirse como «más del 80 % de éxito conjunto». |
| Equilibrios M3 base | Tres encontrados en una malla | Cero y crónico localmente estables; intermedio tipo silla; unicidad global no demostrada. |
| Sensibilidad uno-a-uno | 28 casos: 23 admisibles, 5 con violación de restricciones; 15 cambian el crónico; ninguno lo vuelve inestable | Resultado local e ilustrativo, no robustez global ni evidencia biológica. |
| Verificación | 17 pruebas y comparación de salidas y axiomas | Reproducibilidad computacional, no validación clínica. |

## 4. Qué muestra la evidencia humana revisada

- **Autoinmunidad:** no hay un anticuerpo causante establecido para POTS. iSTAND no mostró superioridad de IVIG frente a albúmina; es un ensayo pequeño y no demuestra equivalencia.
- **Efgartigimod:** el promotor comunicó falta de mejoría clínicamente significativa en MaPS y COMPASS-31 y detuvo el desarrollo en PC-POTS. Es una comunicación del promotor, no una publicación revisada por pares.
- **taVNS:** un ensayo de 12 activos y 14 simulación sugiere efectos fisiológicos, pero fue pequeño, incluyó solo mujeres y no mostró mejoría clara de COMPASS-31.
- **Piridostigmina:** un estudio agudo en 45 personas con ME/CFS no establece eficacia crónica en POTS, combinaciones ni seguridad en PEM.
- **Biomarcadores:** IENFD y QSART son complementarios; HαT puede presentar triptasa ≤8 ng/mL; el estudio RAAS fue pequeño y supino; el sodio muscular tiene evidencia preliminar de apenas seis casos y seis controles.

## 5. Qué puede concluirse y qué no

**Sí:** existen mecanismos candidatos que merecen estudio; varios cálculos del borrador son reproducibles; algunas cifras y referencias anteriores necesitaban corrección.

**No:** DNIVB no está demostrada; los biomarcadores no están validados para esta aplicación; los parámetros M3 no se han estimado en pacientes; no se ha demostrado eficacia, sinergias, durabilidad ni seguridad clínica.

## 6. Siguiente etapa

1. Revisión externa independiente en clínica, ética, regulación, bioestadística y con personas pacientes.
2. Piloto de viabilidad preespecificado antes de cualquier ensayo de eficacia: [`docs/protocolo-piloto-propuesto.md`](../docs/protocolo-piloto-propuesto.md).
3. Revisión bibliográfica sistemática completa y plan de análisis con estimandos, multiplicidad, datos faltantes y tamaño muestral justificado.

Documentos de apoyo: [revisión bibliográfica](../docs/revision-bibliografica-inicial.md), [revisión estadística y del modelo](../docs/revision-estadistica-modelo.md) y [verificación reproducible](../code/verify.sh).
