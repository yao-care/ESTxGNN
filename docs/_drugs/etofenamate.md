---
layout: default
title: Etofenamate
parent: Solo predicción del modelo (L5)
nav_order: 316
evidence_level: L5
indication_count: 9
monitor_inn: "Etofenamate"
predicted_indications: ["ankylosing spondylitis", "rheumatoid vasculitis", "hypermobility of coccyx", "acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "pseudoachondroplasia", "myosclerosis", "polyarticular juvenile rheumatoid arthritis", "Kummell disease"]
last_modified_at: 2026-12-25
description: "Etofenamate: nueva indicación predicha, Espondilitis anquilosante (nivel de evidencia L5). Indicación original: Relación registrada en el grafo de conocimiento: artrosis y artropatí…"
---

# Etofenamate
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

## Etofenamato: De Artropatía/Artrosis a Espondilitis Anquilosante
{: .text-alpha }

## Resumen en Una Frase

Etofenamato es un antiinflamatorio no esteroideo (AINE) de uso tópico, registrado en el grafo de conocimiento con relaciones con la artrosis y la artropatía.
El modelo TxGNN predice que podría ser efectivo para **espondilitis anquilosante**,
pero no hay **ningún ensayo clínico** y solo **1 publicación** (un estudio farmacocinético que no evalúa eficacia en esta enfermedad), por lo que la predicción carece de respaldo clínico directo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Relación registrada en el grafo de conocimiento: artrosis y artropatía (los textos de indicación de las autorizaciones locales están vacíos) |
| Nueva Indicación Predicha | Espondilitis anquilosante |
| Puntaje de Predicción TxGNN | 1,0000 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 4 de 5; revocadas o suspendidas: 1) |
| Número de Autorizaciones | 5 (comercializadas: 4) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Actualmente no se dispone de datos detallados sobre el mecanismo de acción registrado para este fármaco. Según la información conocida, el etofenamato es un éster del ácido flufenámico, un AINE tópico que inhibe la ciclooxigenasa y reduce la inflamación mediada por prostaglandinas.

Los AINE son tratamiento sintomático de primera línea en la espondilitis anquilosante, por lo que la hipótesis es biológicamente verosímil. La relación con la artrosis y la artropatía registrada en el grafo de conocimiento comparte el componente de dolor e inflamación articular.

Sin embargo, existen limitaciones importantes. La única publicación disponible muestra que el etofenamato alcanza suero y líquido sinovial tras iontoforesis, lo que indica penetración tisular, pero no eficacia en espondiloartritis axial. Además, es poco probable que la vía tópica alcance concentraciones suficientes en las articulaciones axiales.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [11455681](https://pubmed.ncbi.nlm.nih.gov/11455681/) | 2001 | Estudio farmacocinético | Arzneimittel-Forschung | Tras 5 días de iontoforesis con gel de etofenamato en 11 pacientes con lumbalgia y 13 con sinovitis de rodilla, se midieron concentraciones en suero y líquido sinovial. No evalúa eficacia en espondilitis anquilosante. |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 55701 | FLOGOPROFEN 50 mg/ml SOLUCION PARA PULVERIZACION CUTANEA | SOLUCIÓN PARA PULVERIZACIÓN CUTÁNEA | Chiesi España S.A.U. | Comercializada |
| 84578 | FLOGOPATCH 70 MG APOSITO ADHESIVO MEDICAMENTOSO | PARCHE CUTÁNEO | Chiesi España S.A.U. | Comercializada |
| 55380 | FLOGOPROFEN 50 mg/g Gel | GEL | Chiesi España S.A.U. | Comercializada |
| 54646 | ZENAVAN 50 MG/G GEL | GEL | Laboratorios Bial S.A. | Comercializada |
| 56338 | ACTROMAGEL 50 mg/g GEL | GEL | Bayer Hispania S.L. | Revocada |

Se muestran las 5 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-etofenamate-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ZENAVAN 50 MG/G GEL (número de registro 54646), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Zenavan está indicado en adultos y adolescentes mayores de 12 años, para el alivio local del dolor y de la inflamación leves y ocasionales producidos por: pequeñas contusiones, golpes, distensiones, tortícolis u otras contracturas, lumbalgias y esguinces leves producidos como consecuencia de una torcedura.

Fuente: [ZENAVAN 50 MG/G GEL — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/54646/FT_54646.html), sección 4.1 Indicaciones terapéuticas; número de registro 54646; ficha técnica actualizada: 2026-07-20; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-etofenamate-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No hay ensayos clínicos ni estudios que evalúen el etofenamato en espondilitis anquilosante; la puntuación alta proviene del modelo TxGNN (deep learning) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica ni respaldo clínico. Además, la vía tópica limita su utilidad en articulaciones axiales.

**Para avanzar se necesita:**
- Estudios clínicos o preclínicos que evalúen directamente la eficacia en espondilitis anquilosante
- Datos de mecanismo de acción detallados
- Análisis de la viabilidad de la vía tópica para estructuras axiales profundas
- Información de seguridad (advertencias y contraindicaciones) obtenida de los prospectos de la AEMPS
- Textos de indicación aprobada de las autorizaciones locales

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ZENAVAN 50 MG/G GEL | Sección con fuente añadida | [ZENAVAN 50 MG/G GEL — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/54646/FT_54646.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

