---
layout: default
title: Galantamine
parent: Solo predicción del modelo (L5)
nav_order: 368
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Galantamine: nueva indicación predicha, Trastornos psicógenos del movimiento (nivel de evidencia L5). Indicación original: Enfermedad de Alzheimer"
monitor_inn: "Galantamine"
predicted_indications: ["psychogenic movement disorders", "chronic tic disorder", "primary orthostatic tremor", "benign shuddering attacks", "extrapyramidal and movement disease", "tremor-nystagmus-duodenal ulcer syndrome", "lingual-facial-buccal dyskinesia", "benign paroxysmal tonic upgaze of childhood with ataxia", "acute intermittent porphyria"]
---

# Galantamine
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **9** 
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

## Galantamina: De Enfermedad de Alzheimer a Trastornos Psicógenos del Movimiento
{: .text-alpha }

## Resumen en Una Frase

Galantamina es un inhibidor de la acetilcolinesterasa y modulador alostérico de los receptores nicotínicos, utilizado originalmente para el tratamiento de la enfermedad de Alzheimer.
El modelo TxGNN predice que podría ser efectivo para **trastornos psicógenos del movimiento**, aunque **no existen ensayos clínicos ni publicaciones** que respalden directamente esta predicción.
Entre las demás predicciones del modelo, la mejor respaldada indirectamente es la discinesia lingual-facial-bucal (discinesia tardía), con literatura de nivel L4.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Enfermedad de Alzheimer (según las indicaciones originales registradas en el grafo de conocimiento; los textos de indicación de las autorizaciones españolas no están disponibles) |
| Nueva Indicación Predicha | Trastornos psicógenos del movimiento |
| Puntaje de Predicción TxGNN | 0.9990 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 16; autorizadas no comercializadas: 1; revocadas o suspendidas: 3) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Galantamine (traducción no oficial): «Aunque la etiología del deterioro cognitivo en la enfermedad de Alzheimer (EA) no se comprende por completo, se ha descrito que las neuronas productoras de acetilcolina degeneran en el cerebro de los pacientes con enfermedad de Alzheimer. El grado de esta pérdida colinérgica se ha correlacionado con el grado de deterioro cognitivo y con la densidad de placas amiloides (un rasgo neuropatológico distintivo de la enfermedad de Alzheimer). […] La galantamina, un alcaloide terciario, es un inhibidor competitivo y reversible de la acetilcolinesterasa.» Texto original en inglés: "Although the etiology of cognitive impairment in Alzheimer’s disease (AD) is not fully understood, it has been reported that acetylcholine-producing neurons degenerate in the brains of patients with Alzheimer’s disease. The degree of this cholinergic loss has been correlated with degree of cognitive impairment and density of amyloid plaques (a neuropathological hallmark of Alzheimer’s disease). […] Galantamine, a tertiary alkaloid, is a competitive and reversible inhibitor of acetylcholinesterase." ([DailyMed: galantamine prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=261889d3-41c8-4655-98f7-41317778e7a1), versión del 2026-07-02; consultado el 2026-11-19). Según la información conocida, galantamina inhibe la acetilcolinesterasa (diana ACHE) y actúa además como modulador del receptor nicotínico de acetilcolina α7. Su eficacia en la enfermedad de Alzheimer leve a moderada ha sido comprobada, con un rendimiento comparable al de otros inhibidores de colinesterasa.

La relación con la nueva indicación es débil. Una posible vía sería la modulación colinérgica y nicotínica de los circuitos motores, pero no hay evidencia directa que la respalde. Los trastornos psicógenos del movimiento son afecciones funcionales sin una diana farmacológica establecida, por lo que la predicción se basa únicamente en el modelo TxGNN (aprendizaje profundo).

Cabe destacar que, entre las nueve predicciones evaluadas, la de **discinesia lingual-facial-bucal** (correspondiente a la discinesia tardía) es la que cuenta con más literatura indirecta: revisiones Cochrane sobre fármacos colinérgicos, estudios preclínicos y un ensayo cruzado aleatorizado de galantamina en discinesia tardía (PMID 17388711). Sin embargo, las revisiones Cochrane evalúan los fármacos colinérgicos en conjunto y no demuestran eficacia específica de galantamina. Esta línea merece una revisión focalizada de la literatura antes de diseñar cualquier ensayo.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para trastornos psicógenos del movimiento.

## Información de Mercado en España

Los textos de indicación aprobada no figuran en los datos compilados.

<!-- review:begin es-lic-20261105-galantamine-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Se listan 5 de las 20 autorizaciones vigentes, todas de principio activo único. Los textos de indicación aprobada no figuran en los datos compilados." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-galantamine-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 74331 | GALNORA 24 mg CAPSULAS DURAS DE LIBERACION PROLONGADA EFG | CÁPSULA DURA DE LIBERACIÓN PROLONGADA | Krka D.D. Novo Mesto | Comercializada |
| 66652 | REMINYL 24 mg CAPSULAS DURAS DE LIBERACION PROLONGADA | CÁPSULA DURA DE LIBERACIÓN PROLONGADA | Essential Pharma Limited | Comercializada |
| 74688 | GALANTAMINA VIATRIS 24 MG CAPSULAS DURAS DE LIBERACION PROLONGADA EFG | CÁPSULA DURA DE LIBERACIÓN PROLONGADA | Viatris Limited | Comercializada |
| 74351 | GALANTAMINA KERN PHARMA 8 mg CAPSULAS DURAS DE LIBERACION PROLONGADA EFG | CÁPSULA DURA DE LIBERACIÓN PROLONGADA | Kern Pharma S.L. | Comercializada |
| 77472 | GALANTAMINA TEVA-RATIO 16 MG CAPSULAS DURAS DE LIBERACION PROLONGADA EFG | CÁPSULA DURA DE LIBERACIÓN PROLONGADA | Teva Pharma S.L.U. | Comercializada |
| 66651 | REMINYL 16 mg CAPSULAS DURAS DE LIBERACION PROLONGADA | CÁPSULA DURA DE LIBERACIÓN PROLONGADA | Essential Pharma Limited | Comercializada |
| 74353 | GALANTAMINA KERN PHARMA 24 mg CAPSULAS DURAS DE LIBERACION PROLONGADA EFG | CÁPSULA DURA DE LIBERACIÓN PROLONGADA | Kern Pharma S.L. | Comercializada |
| 74330 | GALNORA 16 mg CAPSULAS DURAS DE LIBERACION PROLONGADA EFG | CÁPSULA DURA DE LIBERACIÓN PROLONGADA | Krka D.D. Novo Mesto | Comercializada |
| 78444 | GALANTAMINA NORMON 24 MG CAPSULAS DURAS DE LIBERACION PROLONGADA EFG | CÁPSULA DURA DE LIBERACIÓN PROLONGADA | Laboratorios Normon S.A. | Comercializada |
| 78443 | GALANTAMINA NORMON 16 MG CAPSULAS DURAS DE LIBERACION PROLONGADA EFG | CÁPSULA DURA DE LIBERACIÓN PROLONGADA | Laboratorios Normon S.A. | Comercializada |

Se muestran 10 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-galantamine-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de GALANTAMINA CINFA 8 MG CAPSULAS DURAS DE LIBERACION PROLONGADA EFG (número de registro 77288), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> galantamina cinfa está indicada en el tratamiento sintomático de la demencia de tipo Alzheimer de leve a moderadamente grave.

Fuente: [GALANTAMINA CINFA 8 MG CAPSULAS DURAS DE LIBERACION PROLONGADA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/77288/FT_77288.html), sección 4.1 Indicaciones terapéuticas; número de registro 77288; ficha técnica actualizada: 2026-12-22; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-galantamine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones señaladas en el grafo de conocimiento** (no proceden del texto del prospecto): síndrome de QT largo familiar, insuficiencia hepática, enfermedad hepática, epilepsia, enfermedad pulmonar obstructiva crónica (incluida la de inicio precoz grave), enfermedad renal, piouréter, enfermedad de la vesícula biliar, úlcera péptica, úlcera duodenal, asma (intrínseca y alérgica), obstrucción del cuello vesical y bloqueo auriculoventricular.
- **Interacciones farmacológicas**: la consulta se completó y devolvió un único registro, correspondiente a la diana farmacológica principal (acetilcolinesterasa), sin interacciones medicamentosas específicas con otros fármacos.
- **Señal de seguridad relevante para la nueva indicación**: una revisión sistemática de 2025 (PMID 40224553) y un estudio de farmacovigilancia (PMID 24127392) señalan que los inhibidores de colinesterasa pueden inducir o empeorar trastornos del movimiento, incluido el síndrome de Pisa. Esto es especialmente importante al considerar su uso en trastornos del movimiento.
- Las advertencias y contraindicaciones del prospecto no se han podido consultar; se recomienda revisar el prospecto oficial.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción principal (trastornos psicógenos del movimiento) es solo computacional (L5), sin ensayos ni literatura, y existe una señal de seguridad de que los inhibidores de colinesterasa pueden empeorar los trastornos del movimiento. La dirección del efecto es incierta.

**Para avanzar se necesita:**
- Revisión focalizada de la literatura sobre galantamina en discinesia tardía, incluido el ensayo cruzado PMID 17388711, como candidata alternativa mejor respaldada (L4)
- Obtener y analizar el prospecto de la AEMPS (advertencias y contraindicaciones), dado que es un vacío de datos bloqueante para el cribado de seguridad
- Datos detallados del mecanismo de acción (MOA) y análisis de similitud con la indicación original
- Evaluación de compatibilidad de vías de administración
- Evaluación del equilibrio riesgo-beneficio frente a la señal de trastornos del movimiento inducidos por inhibidores de colinesterasa

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Se listan 5 de las 20 autorizaciones vigentes, todas de principio activo único" | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: galantamine prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=261889d3-41c8-4655-98f7-41317778e7a1) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de GALANTAMINA CINFA 8 MG CAPSULAS DURAS DE LIBERACION PROLONGADA EFG | Sección con fuente añadida | [GALANTAMINA CINFA 8 MG CAPSULAS DURAS DE LIBERACION PROLONGADA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/77288/FT_77288.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

