---
layout: default
title: Carbimazol
parent: Solo predicción del modelo (L5)
nav_order: 191
evidence_level: L5
indication_count: 2
drugbank_id: DB00389
monitor_inn: "Carbimazole"
predicted_indications: ["resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta", "hyperthyroxinemia"]
last_modified_at: 2026-12-25
description: "Carbimazol: nueva indicación predicha, Resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 1 (comercializadas: 1)"
---

# Carbimazol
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

## Carbimazol: Resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta
{: .text-alpha }

## Resumen en Una Frase

Carbimazol es un fármaco antitiroideo comercializado en España. El modelo TxGNN predice que podría ser efectivo para **resistencia a la hormona tiroidea por mutación en el receptor beta de la hormona tiroidea (resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta)**, pero no hay ensayos clínicos y solo existe **1 publicación** indirecta (un caso de diagnóstico diferencial que no evalúa el tratamiento con carbimazol de esta enfermedad).

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta |
| Puntaje de Predicción TxGNN | 0.9971 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Carbimazol es (traducción no oficial): «Inhibidor de la peroxidasa tiroidea». Texto original en inglés: "Thyroid peroxidase inhibitor" ([ChEMBL CHEMBL508102 (carbimazole): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL508102), CC BY-SA 3.0; consultado el 2026-12-21). Según la información conocida, carbimazol es un profármaco que se convierte en metimazol, el cual inhibe la peroxidasa tiroidea y reduce la síntesis de hormonas tiroideas.

Sin embargo, en la resistencia a la hormona tiroidea beta el defecto está en la respuesta tisular a nivel del receptor, con tiroxina libre ya elevada y TSH no suprimida. Reducir la síntesis hormonal elevaría aún más la TSH y podría provocar aumento del bocio y síntomas de hipotiroidismo en los tejidos con respuesta conservada. Por tanto, el mecanismo no encaja de forma racional con la fisiopatología de fondo.

El puntaje alto (0,9971) probablemente refleja la proximidad en la red a términos relacionados con el tiroides (hipertiroxinemia, dianas de fármacos antitiroideos) más que una señal terapéutica real.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [24165508](https://pubmed.ncbi.nlm.nih.gov/24165508/) | 2013 | Caso clínico / discusión diagnóstica | BMJ Case Reports | Varón con tiroxina libre elevada (25–35,7 pmol/L) y TSH no suprimida durante 10 años, tratado de forma intermitente con carbimazol; se discute el diagnóstico diferencial. No informa de tratamiento eficaz de la resistencia a la hormona tiroidea con carbimazol. |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 28996 | NEO-TOMIZOL 5 mg COMPRIMIDOS | COMPRIMIDO | Ferrer Internacional S.A. | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-carbimazol-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de NEO-TOMIZOL 5 mg COMPRIMIDOS (número de registro 28996), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> El carbimazol es un agente antitiroideo. Está indicado en todos los casos en los que es necesaria una reducción de la función tiroidea.
> Hipertiroidismo.
> Preparación pre-operatoria a la tiroidectomía.

Fuente: [NEO-TOMIZOL 5 mg COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/28996/FT_28996.html), sección 4.1 Indicaciones terapéuticas; número de registro 28996; ficha técnica actualizada: 2021-02-04; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-carbimazol-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No hay ensayos clínicos ni estudios que evalúen carbimazol en esta enfermedad (nivel L5), y el mecanismo antitiroideo no es coherente con un defecto de sensibilidad del receptor: reducir la síntesis hormonal podría aumentar la TSH y el bocio.

**Para avanzar se necesita:**
- Datos de advertencias y contraindicaciones del prospecto de la AEMPS
- Datos del mecanismo de acción del fármaco
- Estudios que evalúen directamente carbimazol o metimazol en resistencia a la hormona tiroidea beta
- Revisión de si la señal del modelo se debe solo a la proximidad con términos tiroideos

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL508102 (carbimazole): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL508102) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de NEO-TOMIZOL 5 mg COMPRIMIDOS | Sección con fuente añadida | [NEO-TOMIZOL 5 mg COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/28996/FT_28996.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

