# Dossier para revisión externa independiente — Marco Unificado DNIVB–BAT

**Estado:** preparado para envío a revisores; **no se ha obtenido ninguna revisión externa**. Debe declararse que los cálculos y los textos fueron generados y auditados internamente por agentes de IA.

**Rama de Pull Request:** `unificacion-dnivb-nib-bat`
**Commit base (`main`):** `4d4ef4e`
**Fecha del paquete:** 18 de diciembre de 2026

## 1. Documentos que deben revisarse

1. [`es/paper-cientifico-dnivb.md`](../es/paper-cientifico-dnivb.md) y [`en/scientific-paper-dnivb.md`](../en/scientific-paper-dnivb.md).
2. [`docs/revision-bibliografica-inicial.md`](./revision-bibliografica-inicial.md).
3. [`docs/revision-estadistica-modelo.md`](./revision-estadistica-modelo.md).
4. [`docs/protocolo-piloto-propuesto.md`](./protocolo-piloto-propuesto.md) y [`docs/pilot-protocol-draft.md`](./pilot-protocol-draft.md).
5. [`code/gate1_calibration_mc.py`](../code/gate1_calibration_mc.py), [`code/dgp_metrics.py`](../code/dgp_metrics.py), [`code/statistical_checks.py`](../code/statistical_checks.py) y [`code/m3_sensitivity.py`](../code/m3_sensitivity.py).
6. [`lean/DnivbLemmas.lean`](../lean/DnivbLemmas.lean) y [`code/verify.sh`](../code/verify.sh).

## 2. Matriz de afirmaciones y evidencia

| Afirmación | Estado actual | Qué debe comprobar el revisor |
|---|---|---|
| Prevalencia 0,407547 y AUC 0,807137 | Reproducido por cuadratura determinista | DGP, integración, condiciones de contorno y interpretación. |
| TOST marginal 84,1 % y 81,0 %; conjunto 68,35 % | Reproducido por Monte Carlo bajo supuestos | Ajuste logístico, intervalos, dependencia entre criterios y error de simulación. |
| Tres equilibrios M3 | Encontrados numéricamente en una malla | Posibles raíces adicionales, estabilidad y límites de la búsqueda. |
| Sensibilidad 23/28 admisibles; 15 cambios; ningún caso vuelve inestable el equilibrio crónico | Análisis local uno-a-uno | Restricciones, cobertura paramétrica y necesidad de análisis global. |
| Potencias del borrador anterior | Aproximaciones reproducidas bajo fórmulas explícitas | MMRM, multiplicidad, abandonos, grados de libertad y supuestos clínicos. |
| Lemas Lean | Compilan; dieciséis auditorías sin axiomas | Interfaz propia sin instancias ℝ/ℚ, alcance paramétrico y formalización limitada a H3. |
| Mecanismos DNIVB–BAT (incluido nodo troncoencefálico AP–NTS) y biomarcadores (D1a–D7) | Hipótesis no demostrada | Evidencia directa e indirecta, viabilidad técnica de 7T MRS medular, validez de constructo y riesgos de sobreinterpretación. |
| Seguridad y eficacia | No evaluadas | No debe inferirse de simulaciones, potencia o formalización. |

## 3. Encargos por especialidad

### Clínica y ética

- ¿Son apropiadas la población, los procedimientos y las medidas propuestas?
- ¿Qué riesgos faltan, especialmente en PEM y procedimientos provocados?
- ¿Son suficientes las reglas de exclusión, rescate, parada y hallazgos incidentales?
- ¿Qué cambios son obligatorios antes de cualquier piloto?

### Bioestadística

- ¿Son correctos el DGP, la prevalencia, el AUC y el cálculo TOST conjunto?
- ¿Qué tamaño muestral exigen los criterios de calibración y discriminación?
- ¿Cómo deben preespecificarse estimandos, multiplicidad, datos faltantes y eventos intercurrentes?
- ¿De dónde deben salir los grados de libertad y qué potencia es defendible?

### Sistemas dinámicos y identificabilidad

- ¿El argumento de invarianza es válido bajo todos sus supuestos?
- ¿Qué análisis global y de sensibilidad faltan?
- ¿Pueden los observables propuestos identificar los acoplamientos dinámicos?
- ¿Qué modelos de medición y datos longitudinales serían necesarios?

### Bibliografía y métodos

- ¿La revisión inicial omite evidencia clave o fuentes en otros idiomas?
- ¿Son correctas las referencias y los límites de cada cita?
- ¿Qué afirmaciones deben eliminarse o reformularse?

### Formalización

- ¿Es adecuada una interfaz algebraica propia frente a Mathlib?
- ¿Qué instancia concreta y qué teoremas adicionales serían necesarios?
- ¿La formalización de Maurer-Bretz debe ampliarse antes de afirmar conservación general?

### Personas pacientes

- ¿La carga, el consentimiento y los resultados propuestos son aceptables y relevantes?
- ¿Qué lenguaje resulta confuso o excesivamente optimista?
- ¿Qué medidas de protección y comunicación faltan?

## 4. Criterios para cerrar la revisión

- [ ] Informe clínico y ético independiente recibido.
- [ ] Informe bioestadístico independiente recibido.
- [ ] Revisión de sistemas dinámicos e identificabilidad recibida.
- [ ] Revisión bibliográfica ampliada y referencias pendientes resueltas.
- [ ] Revisión de formalización recibida.
- [ ] Comentarios de personas pacientes recibidos.
- [ ] Problemas de gravedad alta resueltos o justificados documentalmente.
- [ ] Nueva versión con cambios y respuesta a cada comentario.
- [ ] Aprobaciones éticas y regulatorias obtenidas antes de reclutar.

## 5. Plantilla de comentarios

```text
Revisor/a y rol:
Independencia y conflictos de interés:
Fecha y versión revisada:
Archivo y línea/sección:
Gravedad (crítica/alta/media/baja):
Problema observado:
Evidencia que lo respalda:
Cambio propuesto:
¿El cambio resuelve el problema?:
```

## 6. Declaración requerida

Los revisores deben poder escribir y publicar sus conclusiones de forma independiente. Este dossier no debe presentarse como evidencia de que han participado, aprobado el protocolo o respaldado DNIVB.
