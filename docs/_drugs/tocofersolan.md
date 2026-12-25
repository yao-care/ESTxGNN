---
layout: default
title: Tocofersolan
parent: Solo predicción del modelo (L5)
nav_order: 802
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
description: "Tocofersolan: nueva indicación predicha, Amenorrea (nivel de evidencia L5). Indicación original: No disponible en los datos de la autorización de AEMPS"
monitor_inn: "tocofersolan"
predicted_indications: ["amenorrhea (disease)", "acne (disease)"]
---

# Tocofersolan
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

## Tocofersolan: De Indicación Original No Especificada a Amenorrea
{: .text-alpha }

## Resumen en Una Frase

Tocofersolan es una forma hidrosoluble de la vitamina E (succinato de polietilenglicol D-alfa-tocoferilo, TPGS), comercializada en España como solución oral. El texto de indicación aprobada no figura en los datos compilados para este informe.
El modelo TxGNN predice que podría ser efectivo para **Amenorrea**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los datos de la autorización de AEMPS |
| Nueva Indicación Predicha | Amenorrea |
| Puntaje de Predicción TxGNN | 0.9931 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 2) |
| Número de Autorizaciones | 2 (comercializadas: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Tocofersolan actúa como antioxidante y como solubilizante que mejora la absorción de vitaminas liposolubles. Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Tocofersolan es (traducción no oficial): «Soporte nutricional». Texto original en inglés: "Nutritional support" ([ChEMBL CHEMBL2108106 (tocofersolan): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108106), CC BY-SA 3.0; consultado el 2026-11-19).

Una posible relación indirecta es que la deficiencia de vitamina E o el estrés oxidativo podrían afectar el equilibrio de las hormonas reproductivas, y que la deficiencia nutricional asociada a malabsorción podría contribuir a alteraciones menstruales. Es una hipótesis sin respaldo directo: no se han recuperado estudios mecanísticos ni clínicos.

El puntaje elevado de TxGNN (0.9931) es únicamente una predicción computacional y debe interpretarse con cautela mientras no exista evidencia que la corrobore.

También se identificó una segunda predicción, **acné** (puntaje 0.9903, nivel L5, decisión Hold), con una justificación igualmente hipotética basada en el estrés oxidativo y la inflamación. Tampoco cuenta con ensayos ni literatura.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 09533002 | VEDROP 50 MG/ML EN SOLUCION ORAL | SOLUCIÓN ORAL | Recordati Rare Diseases | Comercializada |
| 09533003 | VEDROP 50 MG/ML EN SOLUCION ORAL | SOLUCIÓN ORAL | Recordati Rare Diseases | Comercializada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Las autorizaciones de la tabla corresponden a monofármaco y pertenecen a Recordati Rare Diseases. La vía de administración es oral.

<!-- review:begin es-lic-20261201s-tocofersolan-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Ambas autorizaciones corresponden a monofármaco, están vigentes y pertenecen a Recordati Rare Diseases." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-tocofersolan-1 -->

<!-- review:begin es-lsmpc-20261225-tocofersolan-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de VEDROP 50 MG/ML EN SOLUCION ORAL (número de registro 09533002), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Vedrop está indicado en el tratamiento de déficit de vitamina E producido por la malabsorción intestinal en pacientes pediátricos con colestasis congénita crónica o colestasis hereditaria crónica, desde el nacimiento (en los recién nacidos a término) hasta los 18 años de edad.

Fuente: [VEDROP 50 MG/ML EN SOLUCION ORAL — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/09533002/FT_09533002.html), sección 4.1 Indicaciones terapéuticas; número de registro 09533002; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-tocofersolan-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para amenorrea se basa solo en el modelo (nivel L5), sin ensayos clínicos ni literatura, y sin datos de mecanismo de acción ni de seguridad. No hay base suficiente para avanzar.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de AEMPS (advertencias y contraindicaciones), requisito para el cribado de seguridad
- Completar los datos del mecanismo de acción desde DrugBank
- Confirmar la indicación aprobada original
- Realizar una búsqueda sistemática de literatura y ensayos sobre vitamina E/TPGS y amenorrea (y, de forma secundaria, acné)
- Evaluar la compatibilidad de la vía de administración (oral) con la nueva indicación
- Consultar las interacciones farmacológicas, cuya búsqueda no arrojó resultados

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL2108106 (tocofersolan): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108106) |
| 2026-12-01 | «ambas vigentes» → sin estado | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de VEDROP 50 MG/ML EN SOLUCION ORAL | Sección con fuente añadida | [VEDROP 50 MG/ML EN SOLUCION ORAL — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/09533002/FT_09533002.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

