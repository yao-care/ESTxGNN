---
layout: default
title: Temozolomide
parent: Solo predicción del modelo (L5)
nav_order: 772
evidence_level: L5
indication_count: 1
monitor_inn: "Temozolomide"
predicted_indications: ["cauda equina neoplasm"]
last_modified_at: 2026-12-25
description: "Temozolomide: nueva indicación predicha, Neoplasia de la cauda equina (cauda equina neoplasm) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: al menos 20"
---

# Temozolomide
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **1** 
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

## Temozolomide: Neoplasia de la cauda equina (cauda equina neoplasm)
{: .text-alpha }

## Resumen en Una Frase

Temozolomida es un agente alquilante oral, utilizado originalmente según el grafo de conocimiento para el astrocitoma anaplásico, el astrocitoma (excluido el glioblastoma) y el glioblastoma cerebral.
El modelo TxGNN predice que podría ser efectivo para **neoplasia de la cauda equina**, pero hasta ahora solo hay **0 ensayos clínicos** y **3 publicaciones** (todas informes de caso, solo una de ellas con relación directa con la predicción).

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Neoplasia de la cauda equina (cauda equina neoplasm) |
| Puntaje de Prediccion TxGNN | 0.9930 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 2; autorizadas no comercializadas: 15; revocadas o suspendidas: 3) |
| Número de Autorizaciones | al menos 20 |
| Decision Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Temozolomide (traducción no oficial): «La temozolomida no es directamente activa, sino que experimenta una rápida conversión no enzimática a pH fisiológico en el compuesto reactivo 5-(3-metiltriazen-1-il)-imidazol-4-carboxamida (MTIC). Se cree que la citotoxicidad del MTIC se debe principalmente a la alquilación del ADN, sobre todo en las posiciones O 6 y N 7 de la guanina, lo que provoca roturas de doble cadena del ADN y da lugar a muerte celular programada.» Texto original en inglés: "Temozolomide is not directly active but undergoes rapid nonenzymatic conversion at physiologic pH to the reactive compound 5-(3-methyltriazen-1-yl)-imidazole-4-carboxamide (MTIC). The cytotoxicity of MTIC is thought to be primarily due to DNA alkylation, mainly at the O 6 and N 7 positions of guanine, which causes DNA double strand breaks and results in programmed cell death." ([DailyMed: Temodar (temozolomide) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=046a9011-3911-4d3f-a15f-fbb56d5aad56), versión del 2026-02-20; consultado el 2026-11-19). Según el conocimiento farmacológico general, temozolomida es un agente alquilante oral que metila el ADN (O6-guanina, N7-guanina, N3-adenina), lo que produce lesiones citotóxicas y apoptosis. La sensibilidad es mayor en tumores con el promotor de MGMT metilado, por su menor capacidad de reparación.

Sus relaciones registradas en el grafo de conocimiento corresponden a gliomas del sistema nervioso central. La neoplasia de la cauda equina incluye tumores neuroepiteliales, como el ependimoma mixopapilar, de modo que la penetración en el sistema nervioso central y la actividad en gliomas ofrecen una justificación mecanística plausible.

Esta relación es una hipótesis. No se dispone de datos de estado de MGMT ni de otros biomarcadores predictivos para esta indicación.

**Nivel de evidencia L5:** el único estudio con relación directa es un informe de caso de ependimoma mixopapilar espinal recurrente. Aunque describe una respuesta notable, es un caso aislado y no sustenta un nivel superior. Los otros dos informes tratan de otras enfermedades (carcinoma NUT nasal y criptococosis en un paciente con glioma pontino).

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [29270703](https://pubmed.ncbi.nlm.nih.gov/29270703/) | 2018 | Informe de caso | European Spine Journal | Eficacia notable de temozolomida en un ependimoma mixopapilar espinal recurrente con diseminación en el líquido cefalorraquídeo; incluye revisión de la literatura |
| [42760727](https://pubmed.ncbi.nlm.nih.gov/42760727/) | 2026 | Informe de caso | Medicine | Carcinoma NUT nasal con respuestas repetidas a tratamiento multimodal con radioterapia; relación indirecta con la indicación predicha |
| [18706663](https://pubmed.ncbi.nlm.nih.gov/18706663/) | 2009 | Informe de caso | Neuro-Chirurgie | Criptococosis neuromeníngea atípica en un niño tratado por glioma pontino; no estudia la eficacia en la indicación predicha |

## Información de Mercado en España

Se muestran 5 de las al menos 20 autorizaciones registradas (la lista puede ser parcial). Los datos disponibles no incluyen texto de indicación aprobada.

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 110615031 | TEMOZOLOMIDA ACCORD 140 mg CAPSULAS DURAS EFG | CÁPSULA DURA | Accord Healthcare S.L.U. | Comercializada |
| 111697021 | Temozolomida SUN 180 mg capsulas duras EFG | CÁPSULA DURA | Sun Pharmaceutical Industries (Europe) B.V. | Comercializada |
| 11697001 | TEMOZOLOMIDA SUN 5 mg CAPSULAS DURAS EFG | CÁPSULA DURA | Sun Pharmaceutical Industries (Europe) B.V. | Autorizada, no comercializada |
| 98096023 | TEMODAL 2,5 MG/ML POLVO PARA SOLUCION PARA PERFUSION | POLVO PARA SOLUCIÓN PARA PERFUSIÓN | Merck Sharp & Dohme B.V. | Autorizada, no comercializada |
| 09606005 | TEMOZOLOMIDA TEVA 100 mg CAPSULAS DURAS EFG | CÁPSULA DURA | Teva B.V. | Autorizada, no comercializada |

Se muestran 5 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-temozolomide-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TEMOZOLOMIDA ACCORD 140 mg CAPSULAS DURAS EFG (número de registro 110615031), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Temozolomida Accord está indicado en el tratamiento de:
> pacientes adultos con glioblastoma multiforme de nuevo diagnóstico concomitante con radioterapia (RT) y posteriormente como tratamiento en monoterapia.

Fuente: [TEMOZOLOMIDA ACCORD 140 mg CAPSULAS DURAS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/110615031/FT_110615031.html), sección 4.1 Indicaciones terapéuticas; número de registro 110615031; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-temozolomide-1 -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Citotóxico convencional (agente alquilante, clase de las imidazotetrazinas) |
| Riesgo de Mielosupresión | Medio a alto. El grafo de conocimiento registra relaciones de contraindicación con neutropenia, trombocitopenia, pancitopenia y anemia aplásica |
| Clasificación de Emetogenicidad | Media |
| Items de Monitoreo | Hemograma completo con fórmula leucocitaria, función hepática y renal. Consultar las advertencias y precauciones del prospecto |
| Protección en Manejo | Debe seguir las regulaciones de manejo de fármacos citotóxicos |

## Consideraciones de Seguridad

- **Contraindicaciones registradas en el grafo de conocimiento** (no proceden del texto del prospecto): insuficiencia hepática, trombocitopenia, neutropenia, agranulocitosis, anemia, anemia macrocítica, neumocistosis, pancitopenia, linfopenia, síndrome mielodisplásico, anemia aplásica idiopática y anemia aplásica.
- **Interacciones farmacológicas:** se identificaron 100 interacciones. Entre las listadas, naltrexona es de nivel moderado y levofloxacino de nivel menor. El resto (por ejemplo calcitriol, pantoprazol, doxiciclina, morfina, metformina, omeprazol, prednisona) tiene nivel desconocido.

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en un informe de caso directamente relevante y en un razonamiento mecanístico general, sin ensayos clínicos, por lo que corresponde a un nivel L5. Además, falta la información de seguridad del prospecto, que es un requisito previo.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de la AEMPS (advertencias y contraindicaciones)
- Completar los datos del mecanismo de acción
- Revisión sistemática de la literatura sobre temozolomida en ependimoma mixopapilar y otros tumores de la cauda equina
- Datos de estado de MGMT y otros biomarcadores en estos tumores
- Series de casos o estudios prospectivos que evalúen eficacia y tolerabilidad en esta indicación

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Temodar (temozolomide) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=046a9011-3911-4d3f-a15f-fbb56d5aad56) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TEMOZOLOMIDA ACCORD 140 mg CAPSULAS DURAS EFG | Sección con fuente añadida | [TEMOZOLOMIDA ACCORD 140 mg CAPSULAS DURAS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/110615031/FT_110615031.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

