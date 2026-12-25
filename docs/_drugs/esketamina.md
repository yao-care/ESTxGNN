---
layout: default
title: Esketamina
parent: Solo predicción del modelo (L5)
nav_order: 401
evidence_level: L5
indication_count: 2
drugbank_id: DB11823
monitor_inn: "Esketamine"
predicted_indications: ["agoraphobia", "benign paroxysmal torticollis of infancy"]
last_modified_at: 2026-12-25
description: "Esketamina: nueva indicación predicha, agorafobia (agoraphobia) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 1 (comercializadas: 1)"
---

# Esketamina
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **2** 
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

## Esketamina: agorafobia (agoraphobia)
{: .text-alpha }

## Resumen en Una Frase

Esketamina es un fármaco que se comercializa en España como solución para pulverización nasal.
El modelo TxGNN predice que podría ser efectivo para **agorafobia (agoraphobia)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** en los datos compilados que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | agorafobia (agoraphobia) |
| Puntaje de Predicción TxGNN | 0.9957 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Esketamina (traducción no oficial): «La esketamina, el S-enantiómero de la ketamina racémica, es un antagonista no selectivo y no competitivo del receptor de N -metil- D -aspartato (NMDA), un receptor ionotrópico de glutamato. Se desconoce el mecanismo por el cual la esketamina ejerce su efecto antidepresivo.» Texto original en inglés: "Esketamine, the S-enantiomer of racemic ketamine, is a non-selective, non-competitive antagonist of the N -methyl- D -aspartate (NMDA) receptor, an ionotropic glutamate receptor. The mechanism by which esketamine exerts its antidepressant effect is unknown." ([DailyMed: Spravato (esketamine hydrochloride) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d81a6a79-a74a-44b7-822c-0dfa3036eaed), versión del 2026-09-22; consultado el 2026-12-21). Según el conocimiento farmacológico general, la esketamina es un antagonista del receptor NMDA que modula de forma rápida la transmisión glutamatérgica y favorece la plasticidad sináptica.

Estos efectos son relevantes para los trastornos del estado de ánimo y, posiblemente, para los trastornos del espectro de la ansiedad, entre los que se encuentra la agorafobia. Sin embargo, este razonamiento es una hipótesis: no está respaldado por los datos disponibles y no se ha podido contrastar con la farmacología conocida del fármaco dentro de este conjunto de datos.

El único sustento de la predicción es el puntaje del modelo TxGNN (0,9957). No se han aportado ensayos clínicos ni literatura que estudien directamente la agorafobia.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1191410001 | SPRAVATO 28 MG SOLUCION PARA PULVERIZACION NASAL | SOLUCION PARA PULVERIZACION NASAL | Janssen-Cilag International N.V | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-esketamina-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de SPRAVATO 28 MG SOLUCION PARA PULVERIZACION NASAL (número de registro 1191410001), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Spravato, en combinación con un ISRS o IRSN, está indicado en adultos con trastorno depresivo mayor resistente al tratamiento, que no han respondido al menos a dos tratamientos diferentes con antidepresivos en el episodio depresivo moderado o grave actual.
> Spravato, administrado de forma conjunta con terapia antidepresiva oral, está indicado en adultos con un episodio de trastorno depresivo mayor de moderado a grave, como tratamiento agudo a corto plazo, para la rápida reducción de los síntomas depresivos, los cuales de acuerdo al criterio clínico constituyen una emergencia psiquiátrica.

Fuente: [SPRAVATO 28 MG SOLUCION PARA PULVERIZACION NASAL — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1191410001/FT_1191410001.html), sección 4.1 Indicaciones terapéuticas; número de registro 1191410001; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-esketamina-1 -->

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el puntaje del modelo, sin ensayos clínicos ni literatura sobre agorafobia, por lo que el nivel de evidencia es L5. No es posible avanzar con una recomendación más favorable con los datos actuales.

**Para avanzar se necesita:**
- Datos de mecanismo de acción (MOA) verificados, por ejemplo desde DrugBank
- Prospecto de la AEMPS con advertencias y contraindicaciones (no incluidos en los datos compilados) para el cribado de seguridad
- Estudios preclínicos o clínicos que evalúen directamente la esketamina en agorafobia
- Análisis de compatibilidad de vía de administración (la presentación disponible es nasal)

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Spravato (esketamine hydrochloride) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d81a6a79-a74a-44b7-822c-0dfa3036eaed) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Spravato (esketamine hydrochloride) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d81a6a79-a74a-44b7-822c-0dfa3036eaed) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de SPRAVATO 28 MG SOLUCION PARA PULVERIZACION NASAL | Sección con fuente añadida | [SPRAVATO 28 MG SOLUCION PARA PULVERIZACION NASAL — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1191410001/FT_1191410001.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

