---
layout: default
title: Entacapona
parent: Solo predicción del modelo (L5)
nav_order: 381
evidence_level: L5
indication_count: 10
drugbank_id: DB00494
monitor_inn: "Entacapone"
predicted_indications: ["PLA2G6-associated neurodegeneration", "Rasmussen subacute encephalitis", "myelitis", "paralysis agitans, juvenile, of Hunt", "transaldolase deficiency", "lethal infantile mitochondrial myopathy", "Lewy body dementia", "fructose-1,6-bisphosphatase deficiency", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "progressive supranuclear palsy-corticobasal syndrome"]
last_modified_at: 2026-12-25
description: "Entacapona: nueva indicación predicha, PLA2G6-associated neurodegeneration (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 5 (comercializadas: 3)"
---

# Entacapona
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **10** 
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

## Entacapona: PLA2G6-associated neurodegeneration
{: .text-alpha }

## Resumen en Una Frase

Entacapona es un inhibidor de la catecol-O-metiltransferasa (COMT) que se utiliza junto con levodopa en la enfermedad de Parkinson.
El modelo TxGNN predice que podría ser efectivo para la **neurodegeneración asociada a PLA2G6 (PLA2G6-associated neurodegeneration)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | PLA2G6-associated neurodegeneration |
| Puntaje de Predicción TxGNN | 0.9976 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 3 de 5; revocadas o suspendidas: 2) |
| Número de Autorizaciones | 5 (comercializadas: 3) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Entacapona (traducción no oficial): «La entacapona es un inhibidor selectivo y reversible de la COMT. En los mamíferos, la COMT está distribuida en diversos órganos, con las actividades más altas en el hígado y el riñón. La COMT también se encuentra en el corazón, el pulmón, los músculos liso y esquelético, el tracto intestinal, los órganos reproductores, diversas glándulas, el tejido adiposo, la piel, las células sanguíneas y los tejidos neuronales, especialmente en las células gliales.» Texto original en inglés: "Entacapone is a selective and reversible inhibitor of COMT. In mammals, COMT is distributed throughout various organs with the highest activities in the liver and kidney. COMT also occurs in the heart, lung, smooth and skeletal muscles, intestinal tract, reproductive organs, various glands, adipose tissue, skin, blood cells, and neuronal tissues, especially in glial cells." ([DailyMed: entacapone prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ee02a04a-4b42-4cfa-8d9d-b1459c0ee9fd), versión del 2026-02-16; consultado el 2026-12-21). Según la información conocida, la entacapona pertenece a la clase de los inhibidores de la COMT, que prolongan el efecto de la levodopa al reducir su degradación periférica.

La neurodegeneración asociada a PLA2G6 (espectro PARK14) puede presentarse con distonía y parkinsonismo. Por eso, en teoría, un inhibidor de la COMT podría prolongar el efecto de la levodopa en esos síntomas.

Sin embargo, la enfermedad de fondo es un trastorno neurodegenerativo del metabolismo lipídico que la entacapona no aborda. La predicción se apoya solo en el modelo, sin estudios que la sustenten, por lo que el vínculo mecanístico debe considerarse hipotético.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 76383 | ENTACAPONA VIATRIS 200 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Viatris Limited | Comercializada |
| 10655003 | ENTACAPONA TEVA 200 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Teva B.V. | Comercializada |
| 98081003 | COMTAN 200 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Orion Corporation | Comercializada |
| 82845 | MEDAPIA 200 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Medochemie Iberia S.A. | Suspendida |
| 77488 | ENTACAPONA AUROVITAS 200 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Aurovitas Spain, S.A.U. | Revocada |

Se muestran las 5 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-entacapona-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ENTACAPONA VIATRIS 200 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG (número de registro 76383), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Entacapona está indicado en combinación con preparados convencionales de levodopa/benserazida o levodopa/carbidopa, para el tratamiento de pacientes adultos con enfermedad de Parkinson y con fluctuaciones motoras de final de dosis que no puedan ser estabilizados con estas combinaciones.

Fuente: [ENTACAPONA VIATRIS 200 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/76383/FT_76383.html), sección 4.1 Indicaciones terapéuticas; número de registro 76383; ficha técnica actualizada: 2022-07-09; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-entacapona-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo (nivel L5): no existen ensayos ni publicaciones que estudien esta enfermedad, y el mecanismo de la entacapona no se relaciona con la causa de la neurodegeneración asociada a PLA2G6.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (MOA) del fármaco
- Advertencias y contraindicaciones del prospecto de la AEMPS
- Estudios preclínicos o series de casos en neurodegeneración asociada a PLA2G6
- Evaluación de la plausibilidad biológica por parte de expertos en neurología

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: entacapone prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ee02a04a-4b42-4cfa-8d9d-b1459c0ee9fd) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: entacapone prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ee02a04a-4b42-4cfa-8d9d-b1459c0ee9fd) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ENTACAPONA VIATRIS 200 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | Sección con fuente añadida | [ENTACAPONA VIATRIS 200 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/76383/FT_76383.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

