---
layout: default
title: Guaifenesina
parent: Solo predicción del modelo (L5)
nav_order: 511
evidence_level: L5
indication_count: 4
drugbank_id: DB00874
monitor_inn: "Guaifenesin"
predicted_indications: ["nasal cavity disease", "faucial diphtheria", "cervical disc degenerative disorder", "papillary conjunctivitis"]
last_modified_at: 2026-12-25
description: "Guaifenesina: nueva indicación predicha, Enfermedad de la cavidad nasal (nasal cavity disease) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 3 (comercializadas: 3)"
---

# Guaifenesina
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **4** 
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

## Guaifenesina: Enfermedad de la cavidad nasal (nasal cavity disease)
{: .text-alpha }

## Resumen en Una Frase

Guaifenesina es un expectorante de uso oral comercializado en España en jarabes y soluciones orales.
El modelo TxGNN predice que podría ser efectivo para **enfermedad de la cavidad nasal (nasal cavity disease)**,
con **0 ensayos clínicos** y **1 publicación** que actualmente respaldan esta dirección, de modo que la evidencia es muy limitada.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Enfermedad de la cavidad nasal (nasal cavity disease) |
| Puntaje de Predicción TxGNN | 0.9998 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 3 de 3) |
| Número de Autorizaciones | 3 (comercializadas: 3) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Guaifenesina es (traducción no oficial): «Desconocido». Texto original en inglés: "Unknown" ([ChEMBL CHEMBL980 (guaifenesin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL980), CC BY-SA 3.0; consultado el 2026-12-21). Según la información conocida, la guaifenesina es un expectorante que se utiliza en preparados orales para la mucosidad, y mecanísticamente podría ser aplicable a trastornos de la vía respiratoria superior en los que haya secreciones espesas.

Esta idea es solo una hipótesis. Los datos compilados para este informe no incluyen un análisis que conecte el mecanismo del fármaco con la enfermedad de la cavidad nasal, ni una evaluación formal de su similitud con el uso original. El puntaje alto del modelo, por sí solo, no demuestra eficacia clínica.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [12487405](https://pubmed.ncbi.nlm.nih.gov/12487405/) | 2002 | Revisión narrativa / opinión clínica | Logopedics, Phoniatrics, Vocology | Aborda las alergias respiratorias ocultas en usuarios de la voz. Menciona que los descongestionantes con guaifenesina pueden ser útiles y que se suelen evitar los antihistamínicos. No es un estudio que evalúe directamente la guaifenesina en la enfermedad de la cavidad nasal. |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 60356 | FORMULAEXPEC 13,33 mg/ml JARABE SABOR MIEL | JARABE | Laboratorios Vicks S.L. | Comercializada |
| 75546 | INISTON MUCOSIDAD 20mg/ml SOLUCION ORAL SABOR MENTA | JARABE | Jntl Consumer Health (Spain) S.L. | Comercializada |
| 44990 | FRISPEC 6,5 mg/ml JARABE | SOLUCIÓN ORAL | Farline Comercializadora De Productos Farmaceuticos S.A. | Comercializada |

Se muestran las 3 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-guaifenesina-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de FORMULAEXPEC 13,33 mg/ml JARABE SABOR MIEL (número de registro 60356), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> FormulaExpec es un expectorante que está indicado para ayudar a disminuir las flemas
> y las secreciones bronquiales, asociadas con las formas productivas de tos para adultos
> y niños a partir de 6 años.

Fuente: [FORMULAEXPEC 13,33 mg/ml JARABE SABOR MIEL — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/60356/FT_60356.html), sección 4.1 Indicaciones terapéuticas; número de registro 60356; ficha técnica actualizada: 2026-07-14; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-guaifenesina-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No hay ensayos clínicos y la única publicación disponible no estudia directamente la guaifenesina en la enfermedad de la cavidad nasal. Por ello el nivel de evidencia es L5 y la predicción se apoya solo en el modelo.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (por ejemplo, desde DrugBank)
- Advertencias y contraindicaciones del prospecto de la AEMPS
- Estudios clínicos o literatura que evalúen directamente la guaifenesina en enfermedad de la cavidad nasal
- Análisis de la relación mecanística con el uso original del fármaco

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL980 (guaifenesin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL980) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL980 (guaifenesin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL980) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de FORMULAEXPEC 13,33 mg/ml JARABE SABOR MIEL | Sección con fuente añadida | [FORMULAEXPEC 13,33 mg/ml JARABE SABOR MIEL — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/60356/FT_60356.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

