---
layout: default
title: Biperideno
parent: Solo predicción del modelo (L5)
nav_order: 143
evidence_level: L5
indication_count: 10
drugbank_id: DB00810
monitor_inn: "Biperiden"
predicted_indications: ["Rasmussen subacute encephalitis", "myelitis", "PLA2G6-associated neurodegeneration", "transaldolase deficiency", "fructose-1,6-bisphosphatase deficiency", "progressive supranuclear palsy-corticobasal syndrome", "paralysis agitans, juvenile, of Hunt", "Lewy body dementia", "attention deficit-hyperactivity disorder", "X-linked intellectual disability-ataxia-apraxia syndrome"]
last_modified_at: 2026-12-25
description: "Biperideno: nueva indicación predicha, Encefalitis subaguda de Rasmussen (Rasmussen subacute encephalitis) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 3 (comercializadas: 3)"
---

# Biperideno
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

## Biperideno: Encefalitis subaguda de Rasmussen (Rasmussen subacute encephalitis)
{: .text-alpha }

## Resumen en Una Frase

Biperideno es un anticolinérgico muscarínico con selectividad M1 que actúa a nivel central.
El modelo TxGNN predice que podría ser efectivo para **encefalitis subaguda de Rasmussen (Rasmussen subacute encephalitis)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: la predicción se basa únicamente en el modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Encefalitis subaguda de Rasmussen (Rasmussen subacute encephalitis) |
| Puntaje de Predicción TxGNN | 0.9994 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 3 de 3) |
| Número de Autorizaciones | 3 (comercializadas: 3) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Biperideno es (traducción no oficial): «Antagonista del receptor muscarínico de acetilcolina M1». Texto original en inglés: "Muscarinic acetylcholine receptor M1 antagonist" ([ChEMBL CHEMBL1201035 (biperiden hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201035), CC BY-SA 3.0; consultado el 2026-12-21). Según la información conocida, biperideno es un anticolinérgico muscarínico con selectividad M1 de acción central.

La encefalitis de Rasmussen es un síndrome epiléptico inflamatorio, de base inmunomediada. No se ha podido establecer un vínculo mecanístico entre el bloqueo muscarínico y el proceso inflamatorio que caracteriza esta enfermedad. El antagonismo colinérgico no es un enfoque conocido de modificación de la enfermedad en este contexto.

El puntaje alto (0,9994) refleja solo la salida del modelo y no está corroborado por estudios clínicos ni por literatura. Por ello, esta predicción debe considerarse una hipótesis sin respaldo, no una recomendación terapéutica.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 28994 | AKINETON 5MG/ML SOLUCIÓN INYECTABLE | SOLUCIÓN INYECTABLE | Laboratorio Farmaceutico S.I.T. - Specialita' Igienico Tera… | Comercializada |
| 26692 | AKINETON 2 mg COMPRIMIDOS | COMPRIMIDO | Laboratorio Farmaceutico S.I.T. - Specialita' Igienico Tera… | Comercializada |
| 51224 | AKINETON RETARD 4 MG COMPRIMIDOS DE LIBERACION PROLONGADA | COMPRIMIDO DE LIBERACIÓN PROLONGADA | Laboratorio Farmaceutico S.I.T. - Specialita' Igienico Tera… | Comercializada |

Se muestran las 3 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Las tres autorizaciones son de monofármaco y están vigentes.

<!-- review:begin es-lsmpc-20261225-biperideno-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de AKINETON 5MG/ML SOLUCIÓN INYECTABLE (número de registro 28994), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> ?
> - Síndromes Parkinsonianos, especialmente con sintomatología de rigidez muscular y temblor;
> - Sintomatología extrapiramidal, como distonía aguda, acatisia y síndrome parkinsoniano, provocada por neurolépticos y fármacos de acción similar.

Fuente: [AKINETON 5MG/ML SOLUCIÓN INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/28994/FT_28994.html), sección 4.1 Indicaciones terapéuticas; número de registro 28994; ficha técnica actualizada: 2019-07-17; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-biperideno-1 -->

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existe ningún ensayo clínico ni publicación que estudie biperideno en la encefalitis de Rasmussen, y no se identifica un mecanismo plausible. El puntaje del modelo por sí solo no basta para avanzar.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (por ejemplo, desde DrugBank) y análisis de un posible vínculo con la neuroinflamación de esta enfermedad
- Prospecto de la AEMPS con advertencias y contraindicaciones, que hoy no están disponibles en los datos compilados
- Evidencia preclínica o clínica que estudie directamente esta enfermedad
- Evaluación de la compatibilidad de vías de administración y del perfil de seguridad, en particular los efectos cognitivos de los anticolinérgicos en pacientes neurológicos

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL1201035 (biperiden hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201035) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL1201035 (biperiden hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201035) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de AKINETON 5MG/ML SOLUCIÓN INYECTABLE | Sección con fuente añadida | [AKINETON 5MG/ML SOLUCIÓN INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/28994/FT_28994.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

