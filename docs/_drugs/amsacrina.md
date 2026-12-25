---
layout: default
title: Amsacrina
parent: Solo predicción del modelo (L5)
nav_order: 72
evidence_level: L5
indication_count: 5
drugbank_id: DB00276
monitor_inn: "Amsacrine"
predicted_indications: ["hyperthyroidism", "plasma cell myeloma", "indolent plasma cell myeloma", "resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta", "bronchitis"]
last_modified_at: 2026-12-25
description: "Amsacrina: nueva indicación predicha, hipertiroidismo (hyperthyroidism) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 1 (comercializadas: 0)"
---

# Amsacrina
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **5** 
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

## Amsacrina: hipertiroidismo (hyperthyroidism)
{: .text-alpha }

## Resumen en Una Frase

Amsacrina es un agente citotóxico antineoplásico que actúa intercalándose en el ADN e inhibiendo la topoisomerasa II.
El modelo TxGNN predice que podría ser efectivo para **hipertiroidismo (hyperthyroidism)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; se trata únicamente de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | hipertiroidismo (hyperthyroidism) |
| Puntaje de Predicción TxGNN | 0.9937 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | No comercializado (registros anulados: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 0) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Amsacrina es (traducción no oficial): «Inhibidor de la ADN topoisomerasa II». Texto original en inglés: "DNA topoisomerase II inhibitor" ([ChEMBL CHEMBL43 (amsacrine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL43), CC BY-SA 3.0; consultado el 2026-12-21). Según la información conocida, la amsacrina es un intercalante del ADN que envenena la topoisomerasa II, provocando roturas de cadena en células de proliferación rápida. Es un mecanismo coherente con su uso como citotóxico en neoplasias hematológicas.

Sin embargo, no se identifica un vínculo mecanístico plausible entre este mecanismo y la síntesis o secreción de hormonas tiroideas. El puntaje elevado del modelo parece un artefacto de la predicción, sin respaldo clínico ni bibliográfico. Por ello, esta predicción debe tomarse con mucha cautela.

Además, un fármaco citotóxico con toxicidad relevante (mielosupresión, cardiotoxicidad) resultaría poco apropiado para una enfermedad tiroidea no maligna, para la que existen tratamientos establecidos.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

Según los datos compilados para este informe, la única autorización registrada figura como cancelada; no hay autorizaciones vigentes.

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 80607 | AMEKRIN 75 MG/1,5 ML CONCENTRADO Y DISOLVENTE PARA CONCENTRADO PARA SOLUCION PARA PERFUSION | CONCENTRADO Y DISOLVENTE PARA SOLUCIÓN PARA PERFUSIÓN | Eurocept International B.V. | Revocada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-amsacrina-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de AMEKRIN 75 MG/1,5 ML CONCENTRADO Y DISOLVENTE PARA CONCENTRADO PARA SOLUCION PARA PERFUSION (número de registro 80607), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento de rescate para la leucemia mieloide aguda (LMA) refractaria/en recaída, en combinación con otros tratamientos quimioterápicos.

Fuente: [AMEKRIN 75 MG/1,5 ML CONCENTRADO Y DISOLVENTE PARA CONCENTRADO PARA SOLUCION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/80607/FT_80607.html), sección 4.1 Indicaciones terapéuticas; número de registro 80607; ficha técnica actualizada: 2021-12-20; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-amsacrina-1 -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Citotóxico convencional (intercalante del ADN e inhibidor de topoisomerasa II) |
| Riesgo de Mielosupresión | Alto (toxicidad severa descrita en los estudios de fase II en mieloma) |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Hemograma con diferencial, función hepática y renal, función cardíaca (riesgo de cardiotoxicidad descrito para intercalantes del ADN) |
| Protección en Manejo | Debe seguir las regulaciones de manejo de fármacos citotóxicos |

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para hipertiroidismo se basa solo en el modelo, sin ensayos ni literatura, y no existe un vínculo mecanístico plausible. Además, el perfil de toxicidad de un citotóxico es desfavorable para una enfermedad no maligna y el producto local está cancelado.

**Para avanzar se necesita:**
- Datos del mecanismo de acción que conecten el fármaco con la fisiopatología tiroidea
- Estudios preclínicos que sustenten un efecto sobre el eje tiroideo
- Revisión de advertencias y contraindicaciones del prospecto de la AEMPS
- Evaluación comparativa de riesgo-beneficio frente a los tratamientos establecidos para el hipertiroidismo

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL43 (amsacrine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL43) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de AMEKRIN 75 MG/1,5 ML CONCENTRADO Y DISOLVENTE PARA CONCENTRADO PARA SOLUCION PARA PERFUSION | Sección con fuente añadida | [AMEKRIN 75 MG/1,5 ML CONCENTRADO Y DISOLVENTE PARA CONCENTRADO PARA SOLUCION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/80607/FT_80607.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

