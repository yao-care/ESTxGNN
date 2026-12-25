---
layout: default
title: Codeine
parent: Solo predicción del modelo (L5)
nav_order: 205
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "Codeine"
predicted_indications: ["nasal cavity disease", "trigeminal autonomic cephalalgia", "allergic urticaria"]
description: "Codeine: nueva indicación predicha, Enfermedad de la cavidad nasal (nasal cavity disease) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 6 (comercializadas: 4)"
---

# Codeine
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **3** 
{: .fs-6 .fw-300 }

---

## Índice
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## Informe de evaluación farmacéutica

</div>

## Codeine: Enfermedad de la cavidad nasal (nasal cavity disease)
{: .text-alpha }

## Resumen en Una Frase

La codeína es un opioide natural, comercializado en España en jarabes, soluciones orales y comprimidos, cuyas indicaciones originales en el conocimiento disponible incluyen rinitis alérgica, rinitis vasomotora, faringitis, resfriado común, nasofaringitis y cefalea.
El modelo TxGNN predice que podría ser efectiva para **enfermedad de la cavidad nasal**, con una puntuación muy alta (0,9993).
Sin embargo, no hay ensayos clínicos y la única publicación disponible es un reporte de caso que describe un hallazgo accidental, no un efecto terapéutico, por lo que la evidencia es de **nivel L5**.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Enfermedad de la cavidad nasal (nasal cavity disease) |
| Puntaje de Predicción TxGNN | 0.9993 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 4 de 6; revocadas o suspendidas: 2) |
| Número de Autorizaciones | 6 (comercializadas: 4) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Codeine (traducción no oficial): «El sulfato de codeína es un agonista opioide relativamente selectivo del receptor opioide mu, pero con una afinidad mucho más débil que la morfina. Se ha especulado que las propiedades analgésicas de la codeína provienen de su conversión en morfina, aunque el mecanismo exacto de la acción analgésica sigue sin conocerse.» Texto original en inglés: "Codeine sulfate is an opioid agonist relatively selective for the mu-opioid receptor, but with a much weaker affinity than morphine. The analgesic properties of codeine have been speculated to come from its conversion to morphine, although the exact mechanism of analgesic action remains unknown." ([DailyMed: codeine sulfate prescribing information, Lannett Company, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5819bdf7-300e-45b8-8f3a-447b53656293), versión del 2026-01-16; consultado el 2026-11-19). Según la información conocida, la codeína es un agonista del receptor opioide μ (OPRM1), con uso clínico como analgésico, antitusígeno y antidiarreico.

La predicción del modelo TxGNN (deep learning) puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica: la codeína ya figura para rinitis, resfriado común y nasofaringitis, que afectan a la cavidad nasal. Esto sugiere una extensión de las indicaciones existentes más que una señal de reposicionamiento genuina.

Además, la única publicación recuperada describe un "opioma" (una rinolitiasis formada alrededor de una mezcla endurecida de codeína y opio), es decir, un hallazgo accidental asociado al fármaco, no un beneficio terapéutico. No hay evidencia de que la codeína sea útil para la enfermedad de la cavidad nasal como categoría.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [17315836](https://pubmed.ncbi.nlm.nih.gov/17315836/) | 2007 | Reporte de caso | Ear, Nose, & Throat Journal | Varón de 21 años con rinolito unilateral formado alrededor de un cuerpo extraño compuesto por codeína y opio ("opioma"); se extrajo bajo anestesia local. No describe efecto terapéutico. |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 24797 | HISTAVERIN 2 mg/ml JARABE | JARABE | Laboratorio Estedi S.L. | Comercializada |
| 32357 | TOSEINA 2 mg/ml SOLUCION ORAL | SOLUCIÓN ORAL | Italfarmaco S.A. | Comercializada |
| 5255 | CODEISAN 1,26 mg/ml JARABE | JARABE | Teva Pharma S.L.U. | Comercializada |
| 1778 | CODEISAN 28,7 mg COMPRIMIDOS | COMPRIMIDO | Teva Pharma S.L.U. | Comercializada |
| 65343 | NOTUSIN SOLUCION ORAL | SOLUCIÓN ORAL | Laboratorio Reig Jofre, S.A. | Revocada |
| 20709 | FLUDAN CODEÍNA 10 mg/ 5 ml SOLUCIÓN ORAL | SOLUCIÓN ORAL | Faes Farma S.A. | Revocada |

Se muestran las 6 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Entre las autorizaciones figura una revocada (20709, Fludan Codeína 10 mg/5 ml solución oral, Faes Farma).

<!-- review:begin es-lic-20261105-codeine-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Hay una sexta autorización vigente (20709, Fludan Codeína 10 mg/5 ml solución oral, Faes Farma). Las 6 autorizaciones son de monofármaco y están vigentes." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-codeine-1 -->

<!-- review:begin es-lic-20261112-codeine-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Hay una sexta autorización vigente (20709" Según CIMA (AEMPS), la autorización 20709 (Fludan Codeína 10 mg/5 ml solución oral) figura como revocada; también lo está 65343. La tabla de Información de Mercado en España se genera desde el 2026-11-24 por programa a partir de los datos de CIMA (AEMPS) e incluye ambas. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261112-codeine-1 -->

<!-- review:begin es-lsmpc-20261225-codeine-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de CODEISAN 1,26 mg/ml JARABE (número de registro 5255), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> - Tratamiento sintomático de la tos improductiva.

Fuente: [CODEISAN 1,26 mg/ml JARABE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/5255/FT_5255.html), sección 4.1 Indicaciones terapéuticas; número de registro 5255; ficha técnica actualizada: 2026-11-20; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-codeine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento** (no proceden del texto del prospecto): hipertensión, insuficiencia hepática y hepatopatía, epilepsia, insomnio, EPOC, trastornos de ansiedad y neuróticos, distimia, porfiria, enfermedad renal, pancreatitis, enfermedad de la vesícula biliar, trombocitopenia, hipotiroidismo/mixedema, úlcera péptica, enfermedad inflamatoria intestinal, gastritis, trastornos psicóticos y esquizoafectivos, y dermatitis herpetiforme.
- **Interacciones farmacológicas**: solo consta la interacción farmacodinámica con el receptor μ opioide (OPRM1); no hay datos de interacciones con otros fármacos.
- **Señales de otras predicciones**: la codeína es un liberador no inmunológico de histamina de los mastocitos y puede provocar urticaria. Además, los opioides no se recomiendan en cefalea en racimos por su eficacia limitada y el riesgo de cefalea por abuso de medicación.

Para las advertencias y contraindicaciones del prospecto, consultar la ficha técnica de la AEMPS.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Pese a la puntuación alta del modelo, no existen ensayos clínicos y la única publicación es un reporte de caso sobre un hallazgo accidental, sin valor terapéutico. La predicción refleja la cercanía con las indicaciones ya existentes (rinitis, resfriado), no una nueva oportunidad.

Las otras indicaciones predichas tampoco respaldan el reposicionamiento: laringofaringitis aguda (L5, sin evidencia, extensión de indicaciones actuales), cefalea trigémino-autonómica (L4, evidencia indirecta y preocupación de seguridad) y urticaria alérgica (L4, la codeína la provoca, por lo que estaría mecanísticamente contraindicada).

**Para avanzar se necesita:**
- Obtener los textos de indicación y el prospecto de las autorizaciones de la AEMPS (advertencias y contraindicaciones), actualmente ausentes.
- Datos detallados del mecanismo de acción.
- Definir qué se entiende por "enfermedad de la cavidad nasal" y si existe un beneficio sintomático distinto de las indicaciones actuales.
- Estudios clínicos o revisiones sistemáticas que evalúen eficacia en patología nasal.
- Evaluación de compatibilidad de vías de administración y de la relación beneficio-riesgo de un opioide en esta población.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "Las 6 autorizaciones son de monofármaco y están vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-24 | «Hay una sexta autorización vigente» → figura una revocada (20709) | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: codeine sulfate prescribing information, Lannett Company, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5819bdf7-300e-45b8-8f3a-447b53656293) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de CODEISAN 1,26 mg/ml JARABE | Sección con fuente añadida | [CODEISAN 1,26 mg/ml JARABE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/5255/FT_5255.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

