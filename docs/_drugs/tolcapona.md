---
layout: default
title: Tolcapona
parent: Solo predicción del modelo (L5)
nav_order: 1064
evidence_level: L5
indication_count: 10
drugbank_id: DB00323
monitor_inn: "Tolcapone"
predicted_indications: ["Rasmussen subacute encephalitis", "myelitis", "PLA2G6-associated neurodegeneration", "transaldolase deficiency", "fructose-1,6-bisphosphatase deficiency", "Lewy body dementia", "X-linked intellectual disability-ataxia-apraxia syndrome", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "X-linked intellectual disability-cerebellar hypoplasia syndrome", "paralysis agitans, juvenile, of Hunt"]
last_modified_at: 2026-12-22
description: "Tolcapona: nueva indicación predicha, Encefalitis subaguda de Rasmussen (Rasmussen subacute encephalitis) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 2 (comercializadas: 1; autorizadas no comercializadas: 1)"
---

# Tolcapona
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

## Tolcapona: Encefalitis subaguda de Rasmussen (Rasmussen subacute encephalitis)
{: .text-alpha }

## Resumen en Una Frase

Tolcapona es un inhibidor de la enzima catecol-O-metiltransferasa (COMT) que se utiliza como tratamiento adyuvante en la enfermedad de Parkinson.
El modelo TxGNN predice que podría ser efectivo para **Encefalitis subaguda de Rasmussen (Rasmussen subacute encephalitis)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; se trata únicamente de una predicción computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Encefalitis subaguda de Rasmussen (Rasmussen subacute encephalitis) |
| Puntaje de Predicción TxGNN | 0.9993 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 2; autorizadas no comercializadas: 1) |
| Número de Autorizaciones | 2 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Tolcapona (traducción no oficial): «Tolcapona es un inhibidor selectivo y reversible de la catecol- O -metiltransferasa (COMT). En los mamíferos, la COMT se distribuye en diversos órganos. Las actividades más altas se encuentran en el hígado y el riñón. La COMT también está presente en el corazón, el pulmón, los músculos liso y esquelético, el tracto intestinal, los órganos reproductores, diversas glándulas, el tejido adiposo, la piel, las células sanguíneas y los tejidos neuronales, especialmente en las células gliales.» Texto original en inglés: "Tolcapone is a selective and reversible inhibitor of catechol- O -methyltransferase (COMT). In mammals, COMT is distributed throughout various organs. The highest activities are in the liver and kidney. COMT also occurs in the heart, lung, smooth and skeletal muscles, intestinal tract, reproductive organs, various glands, adipose tissue, skin, blood cells and neuronal tissues, especially in glial cells." ([DailyMed: Tasmar (tolcapone) prescribing information, Bausch Health US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a0e47a9d-78e7-4523-983a-aa259f221736), versión del 2020-10-02; consultado el 2026-12-21). Según la información conocida, la tolcapona inhibe la COMT, tanto a nivel periférico como central, y prolonga el efecto de la levodopa en la enfermedad de Parkinson.

La encefalitis de Rasmussen es una encefalitis focal crónica de origen inmunitario, mediada por linfocitos T. La inhibición de la COMT no tiene relevancia conocida en su fisiopatología, por lo que no se ha podido establecer un vínculo mecanístico entre el fármaco y esta enfermedad.

El puntaje alto (0,9993) es únicamente una salida computacional del modelo y probablemente refleje artefactos de proximidad en los datos de entrenamiento. Por ello, esta predicción debe considerarse una hipótesis sin respaldo y no una recomendación terapéutica.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 97044003 | TASMAR 100 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Viatris Healthcare Limited | Comercializada |
| 97044006 | TASMAR 200 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Viatris Healthcare Limited | Autorizada, no comercializada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

Como aspecto a tener en cuenta, la evaluación del modelo señala que la tolcapona tiene un riesgo conocido de hepatotoxicidad, que exigiría una vigilancia hepática estricta en cualquier desarrollo futuro.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción carece de ensayos clínicos, de literatura y de un vínculo mecanístico plausible, y el perfil de hepatotoxicidad del fármaco añade un riesgo sin beneficio demostrado. El nivel de evidencia es L5.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (por ejemplo, desde DrugBank) y un análisis de su posible relación con la patogenia inmunitaria de la encefalitis de Rasmussen
- Estudios preclínicos que muestren un efecto biológico en modelos de la enfermedad
- Obtención y análisis de las advertencias y contraindicaciones del prospecto de la AEMPS
- Revisión de la seguridad hepática antes de considerar cualquier estudio clínico

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Tasmar (tolcapone) prescribing information, Bausch Health US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a0e47a9d-78e7-4523-983a-aa259f221736) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Tasmar (tolcapone) prescribing information, Bausch Health US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a0e47a9d-78e7-4523-983a-aa259f221736) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

