---
layout: default
title: Fludarabina
parent: Evidencia moderada (L3-L4)
nav_order: 451
evidence_level: L3
indication_count: 10
drugbank_id: DB01073
monitor_inn: "Fludarabine"
predicted_indications: ["plasma cell myeloma", "hyperthyroidism", "autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome", "indolent plasma cell myeloma", "resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta", "brain small vessel disease 1 with or without ocular anomalies", "myelodysplastic syndrome", "unclassified myelodysplastic syndrome", "partial deletion of the long arm of chromosome 5", "diabetic nephropathy"]
last_modified_at: 2026-12-25
description: "Fludarabina: nueva indicación predicha, Mieloma de células plasmáticas (plasma cell myeloma) (nivel de evidencia L3). En España, autorizaciones de la AEMPS: 5 (comercializadas: 3)"
---

# Fludarabina
{: .fs-9 }

Nivel de evidencia: **L3** | Indicaciones predichas: **10** 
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

## Fludarabina: Mieloma de células plasmáticas (plasma cell myeloma)
{: .text-alpha }

## Resumen en Una Frase

Fludarabina es un análogo de nucleósido de purina con acción citotóxica y linfodepletora, comercializado en España en inyectable y en comprimidos.
El modelo TxGNN predice que podría ser útil en el **mieloma de células plasmáticas (plasma cell myeloma)**, sobre todo como componente de regímenes de acondicionamiento y de linfodepleción, no como antimieloma directo.
Los datos compilados incluyen **36 ensayos clínicos** y **20 publicaciones**. La mayoría estudia combinaciones en las que la fludarabina es un componente, no el agente evaluado.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Mieloma de células plasmáticas (plasma cell myeloma) |
| Puntaje de Predicción TxGNN | 0.9982 |
| Nivel de Evidencia | L3 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 3 de 5; revocadas o suspendidas: 2) |
| Número de Autorizaciones | 5 (comercializadas: 3) |
| Decisión Recomendada | Proceed with Guardrails |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Fludarabina (traducción no oficial): «El fosfato de fludarabina se convierte rápidamente en 2-fluoro-ara-ATP activo, que parece inhibir la síntesis de ADN mediante la inhibición de la ADN polimerasa alfa, la ribonucleótido reductasa y la ADN primasa.» Texto original en inglés: "Fludarabine phosphate is rapidly converted to active 2-fluoro-ara-ATP, which appears to inhibit DNA synthesis through inhibition of DNA polymerase alpha, ribonucleotide reductase and DNA primase." ([DailyMed: fludarabine phosphate prescribing information, Hisun Pharmaceuticals USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=291f6ee2-f5d2-ae6c-e063-6294a90a5951), versión del 2026-09-20; consultado el 2026-12-21). Por su clase, la fludarabina es un análogo de purina citotóxico. Su efecto principal es una linfodepleción intensa y una inmunosupresión marcada.

En el mieloma, la fludarabina no actúa como agente antimieloma directo. Se usa como parte del acondicionamiento de intensidad reducida antes del trasplante alogénico de progenitores hematopoyéticos. También se usa en la linfodepleción previa a la terapia CAR-T (por ejemplo, dirigida a BCMA o BCMA/CD19). Su beneficio procede de permitir el injerto o la expansión de las células CAR-T y de favorecer un efecto injerto contra mieloma, más que de destruir directamente las células mielomatosas.

Por tanto, la predicción es razonable en un sentido acotado. Es plausible que la fludarabina forme parte de estrategias de tratamiento del mieloma, pero los datos no respaldan su uso como fármaco único para esta enfermedad.

## Evidencia de Ensayos Clínicos

Se muestran los 10 ensayos más relevantes de los 36 identificados. En casi todos, la fludarabina es un componente del régimen y su contribución específica en mieloma no está aislada.

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00134004](https://clinicaltrials.gov/study/NCT00134004) | Fase 2 | Completado | 210 | Acondicionamiento no mieloablativo (fludarabina + ciclofosfamida + radioterapia) y trasplante de médula parcialmente HLA-incompatible en neoplasias hematológicas, incluido el mieloma |
| [NCT01231412](https://clinicaltrials.gov/study/NCT01231412) | Fase 3 | Completado | 174 | Ensayo aleatorizado de inmunosupresión posinjerto para prevenir la EICH tras acondicionamiento no mieloablativo; la variable evaluada no es la fludarabina |
| [NCT00028600](https://clinicaltrials.gov/study/NCT00028600) | Fase 2 | Completado | 60 | Trasplante autólogo seguido de alogénico no mieloablativo en mieloma múltiple |
| [NCT00027560](https://clinicaltrials.gov/study/NCT00027560) | Fase 2 | Completado | 51 | Melfalán, fludarabina y alemtuzumab antes de trasplante en neoplasias linfohematopoyéticas |
| [NCT01163357](https://clinicaltrials.gov/study/NCT01163357) | Fase 1 | Completado | 18 | Bortezomib con o sin irradiación medular total, más fludarabina y melfalán, como acondicionamiento en mieloma de alto riesgo |
| [NCT03524235](https://clinicaltrials.gov/study/NCT03524235) | Fase 1 | Completado | 20 | Acondicionamiento con bendamustina, fludarabina y rituximab para trasplante haploidéntico en linfoma, mieloma y LLC |
| [NCT04674813](https://clinicaltrials.gov/study/NCT04674813) | Fase 1 | Completado | 130 | CC-95266 (CAR-T dirigido a BCMA) en mieloma en recaída o refractario; la fludarabina se usa probablemente como linfodepleción |
| [NCT03706547](https://clinicaltrials.gov/study/NCT03706547) | Fase 1 | Desconocido | 20 | CAR-T biespecífico anti-CD19/BCMA en mieloma en recaída o refractario; la fludarabina actúa solo como linfodepleción |
| [NCT03128359](https://clinicaltrials.gov/study/NCT03128359) | Fase 2 | Completado | 38 | Ciclofosfamida postrasplante para profilaxis de EICH en neoplasias hematológicas; la fludarabina forma parte del acondicionamiento |
| [NCT04205240](https://clinicaltrials.gov/study/NCT04205240) | Fase 2 | Terminado | 1 | Trasplante alogénico con acondicionamiento de intensidad reducida en mieloma en recaída; la inscripción es demasiado pequeña para inferir eficacia |

## Evidencia de Literatura

No se identificó ningún ensayo aleatorizado sobre fludarabina en mieloma. La literatura disponible son cohortes y revisiones, sobre todo de terapia CAR-T y trasplante.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [42144192](https://pubmed.ncbi.nlm.nih.gov/42144192/) | 2026 | Estudio clínico | Transplantation and Cellular Therapy | Impacto de la insuficiencia renal y del régimen de linfodepleción en CAR-T en mieloma; compara fludarabina/ciclofosfamida (estándar) con bendamustina, que podría ser más segura en insuficiencia renal |
| [35333600](https://pubmed.ncbi.nlm.nih.gov/35333600/) | 2022 | Cohorte | Journal of Clinical Oncology | Seguimiento a largo plazo de CAR-T anti-BCMA y anti-CD19 combinados en mieloma en recaída o refractario |
| [39365257](https://pubmed.ncbi.nlm.nih.gov/39365257/) | 2025 | Cohorte | Blood | Seguridad y eficacia de ciltacabtagén autoleucel en práctica asistencial real en mieloma en recaída o refractario |
| [38659046](https://pubmed.ncbi.nlm.nih.gov/38659046/) | 2024 | Cohorte | Journal of Hematology & Oncology | Seguimiento a 5 años del ensayo LEGEND-2 de CAR-T LCAR-B38M en mieloma |
| [40154960](https://pubmed.ncbi.nlm.nih.gov/40154960/) | 2025 | Estudio clínico | Journal for ImmunoTherapy of Cancer | Resultados a largo plazo de CAR-T anti-BCMA en mieloma en recaída o refractario |
| [41019073](https://pubmed.ncbi.nlm.nih.gov/41019073/) | 2025 | Estudio clínico | Frontiers in Immunology | Seguimiento prolongado tras CAR-T anti-BCMA en mieloma en recaída o refractario |
| [10553260](https://pubmed.ncbi.nlm.nih.gov/10553260/) | 1999 | Revisión | Hematology/Oncology Clinics of North America | El efecto injerto contra neoplasia es clave para prevenir recaídas tras el trasplante alogénico; el mieloma puede responder |
| [38645784](https://pubmed.ncbi.nlm.nih.gov/38645784/) | 2024 | Revisión | Tzu Chi Medical Journal | Avances recientes del trasplante de progenitores hematopoyéticos en Taiwán |
| [31058154](https://pubmed.ncbi.nlm.nih.gov/31058154/) | 2019 | Revisión | Frontiers in Medicine | [18F]-fludarabina como trazador de PET en neoplasias hematológicas; es un uso de imagen, no terapéutico |
| [31024917](https://pubmed.ncbi.nlm.nih.gov/31024917/) | 2019 | Revisión | Frontiers in Medicine | Utilidad de la imagen PET en el mieloma múltiple; no evalúa fludarabina |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 69052 | FLUDARABINA TEVA 25 mg/ml CONCENTRADO PARA SOLUCION PARA PERFUSION O INYECCION EFG | CONCENTRADO PARA SOLUCIÓN INYECTABLE Y PARA PERFUSIÓN | Teva Pharma S.L.U. | Comercializada |
| 79829 | FLUDARABINA ACCORD 25 MG/ML CONCENTRADO PARA SOLUCION INYECTABLE Y PARA PERFUSION | CONCENTRADO PARA SOLUCIÓN INYECTABLE Y PARA PERFUSIÓN | Accord Healthcare S.L.U. | Comercializada |
| 64900 | BENEFLUR 10 mg COMPRIMIDOS RECUBIERTOS | COMPRIMIDO RECUBIERTO | Sanofi B.V. | Comercializada |
| 60616 | BENEFLUR 50 mg POLVO PARA SOLUCION INYECTABLE Y PARA PERFUSION | POLVO PARA SOLUCIÓN INYECTABLE Y PARA PERFUSIÓN | Genzyme B.V. | Revocada |
| 77766 | FLUDARABINA AUROVITAS 25 MG/ML CONCENTRADO PARA SOLUCION INYECTABLE Y PARA PERFUSION | CONCENTRADO PARA SOLUCIÓN INYECTABLE Y PARA PERFUSIÓN | Aurovitas Spain, S.A.U. | Revocada |

Se muestran las 5 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

La fludarabina está **comercializada** en España. Hay autorizaciones vigentes de medicamentos con fludarabina como único principio activo, en concentrado para solución inyectable y para perfusión y en comprimidos recubiertos. El detalle de cada autorización lo incorpora el programa del sitio a partir de los registros locales.

<!-- review:begin es-lsmpc-20261225-fludarabina-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de FLUDARABINA TEVA 25 mg/ml CONCENTRADO PARA SOLUCION PARA PERFUSION O INYECCION EFG (número de registro 69052), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento de leucemia linfocítica crónica de células B (LLC) en pacientes adultos con suficiente reserva medular.
> El tratamiento en primera línea con fludarabina debe instaurarse sólo en pacientes adultos con enfermedad avanzada, estadios de Rai III/IV (estadio de Binet C), o en estadios de Rai I/II (estadío de Binet A/B) si el paciente presenta síntomas relacionados con la enfermedad o evidencia de enfermedad progresiva.

Fuente: [FLUDARABINA TEVA 25 mg/ml CONCENTRADO PARA SOLUCION PARA PERFUSION O INYECCION EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/69052/FT_69052.html), sección 4.1 Indicaciones terapéuticas; número de registro 69052; ficha técnica actualizada: 2026-09-28; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-fludarabina-1 -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Citotóxico convencional (análogo de nucleósido de purina) |
| Riesgo de Mielosupresión | Alto (neutropenia, trombocitopenia, anemia y linfopenia prolongada con riesgo de infecciones oportunistas) |
| Clasificación de Emetogenicidad | Baja |
| Items de Monitoreo | Hemograma con diferencial, función renal (la fludarabina se elimina por vía renal), función hepática, signos neurológicos y signos de hemólisis autoinmune |
| Protección en Manejo | Seguir la normativa de manejo de medicamentos citotóxicos |

Estos datos son de clase y no proceden de las fichas técnicas locales. Consultar las advertencias y precauciones del prospecto.

## Consideraciones de Seguridad

No se dispone de datos de advertencias, contraindicaciones ni interacciones en los datos compilados. Consultar el prospecto para información de seguridad.

La literatura incluida señala dos riesgos relevantes para el contexto de mieloma:
- **Neurotoxicidad:** descrita con dosis altas de fludarabina (PMID 7525188).
- **Síndrome mielodisplásico y leucemia mieloide aguda secundarios:** descritos tras combinaciones con fludarabina (PMID 20962860).

Además, la insuficiencia renal condiciona la elección del régimen de linfodepleción en CAR-T.

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Hay un volumen considerable de ensayos y cohortes en mieloma en los que la fludarabina forma parte del acondicionamiento o de la linfodepleción. El respaldo se limita a ese papel de apoyo, no a eficacia antimieloma propia. Por ello se propone avanzar solo dentro de esos contextos, con salvaguardas. El nivel de evidencia es L3: no hay ECA que aísle la contribución de la fludarabina en mieloma.

**Para avanzar se necesita:**
- Obtener y revisar las advertencias y contraindicaciones del prospecto, hoy no disponibles.
- Documentar el mecanismo de acción desde fuentes farmacológicas.
- Comparar la fludarabina con alternativas (p. ej., bendamustina en insuficiencia renal) en la linfodepleción para CAR-T en mieloma.
- Definir un plan de monitoreo hematológico, renal y neurológico, con ajuste de dosis según función renal.
- Delimitar el uso propuesto al acondicionamiento y a la linfodepleción, sin sugerir monoterapia antimieloma.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: fludarabine phosphate prescribing information, Hisun Pharmaceuticals USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=291f6ee2-f5d2-ae6c-e063-6294a90a5951) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: fludarabine phosphate prescribing information, Hisun Pharmaceuticals USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=291f6ee2-f5d2-ae6c-e063-6294a90a5951) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de FLUDARABINA TEVA 25 mg/ml CONCENTRADO PARA SOLUCION PARA PERFUSION O INYECCION EFG | Sección con fuente añadida | [FLUDARABINA TEVA 25 mg/ml CONCENTRADO PARA SOLUCION PARA PERFUSION O INYECCION EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/69052/FT_69052.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

