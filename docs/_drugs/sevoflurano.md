---
layout: default
title: Sevoflurano
parent: Solo predicción del modelo (L5)
nav_order: 974
evidence_level: L5
indication_count: 10
drugbank_id: DB01236
monitor_inn: "Sevoflurane"
predicted_indications: ["Prinzmetal angina", "Tourette syndrome", "fibromyalgia", "tendinitis", "myositis fibrosa", "idiopathic granulomatous myositis", "nephrogenic syndrome of inappropriate antidiuresis", "trichotillomania", "migraine disorder", "inclusion body myositis"]
last_modified_at: 2026-12-25
description: "Sevoflurano: nueva indicación predicha, Angina de Prinzmetal (Prinzmetal angina) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 5 (comercializadas: 3; autorizadas no comercializadas: 1)"
---

# Sevoflurano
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

## Sevoflurano: Angina de Prinzmetal (Prinzmetal angina)
{: .text-alpha }

## Resumen en Una Frase

Sevoflurano es un anestésico general de administración inhalatoria, presente en varios medicamentos comercializados en España.
El modelo TxGNN predice que podría ser efectivo para **Angina de Prinzmetal (Prinzmetal angina)**,
pero **no hay ensayos clínicos ni publicaciones** que respalden esta dirección en los datos compilados para este informe.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Angina de Prinzmetal (Prinzmetal angina) |
| Puntaje de Predicción TxGNN | 0.9978 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 3 de 5; autorizadas no comercializadas: 1; revocadas o suspendidas: 1) |
| Número de Autorizaciones | 5 (comercializadas: 3) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Sevoflurano es (traducción no oficial): «Modulador positivo del receptor de glicina (alfa-1/beta); modulador alostérico positivo del receptor GABA-A, canal aniónico; activador del miembro 10 de la subfamilia K de canales de potasio; activador del miembro 18 de la subfamilia K de canales de potasio». Texto original en inglés: "Glycine receptor (alpha-1/beta) positive modulator; GABA-A receptor; anion channel positive allosteric modulator; Potassium channel subfamily K member 10 opener; Potassium channel subfamily K member 18 opener" ([ChEMBL CHEMBL1200694 (sevoflurane): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200694), CC BY-SA 3.0; consultado el 2026-12-21). Según la información conocida, los anestésicos volátiles como el sevoflurano pueden producir vasodilatación y modular los canales de calcio en el músculo liso vascular, lo que teóricamente podría relacionarse con el vasoespasmo coronario propio de la angina de Prinzmetal.

Esta hipótesis es especulativa y no está respaldada por la evidencia disponible. El puntaje elevado del modelo TxGNN (0,9978) refleja únicamente una predicción computacional, no un hallazgo clínico. Tampoco hay datos que permitan evaluar la similitud entre el uso original del fármaco y la nueva indicación.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 74985 | SEVOFLURANO PIRAMAL 100% LIQUIDO PARA INHALACION DEL VAPOR EFG | LÍQUIDO PARA INHALACIÓN DEL VAPOR | Piramal Critical Care B.V. | Comercializada |
| 61451 | SEVORANE 100% LIQUIDO PARA INHALACION DEL VAPOR | LÍQUIDO PARA INHALACIÓN DEL VAPOR | Abbvie Spain, S.L.U. | Comercializada |
| 72200 | SEVOFLURANO BAXTER 100% LIQUIDO PARA INHALACION DEL VAPOR EFG | LÍQUIDO PARA INHALACIÓN DEL VAPOR | Baxter S.L. | Comercializada |
| 89594 | SEVOFLURANO ELC 100% LIQUIDO PARA INHALACION DEL VAPOR EFG | LÍQUIDO PARA INHALACIÓN DEL VAPOR | Elc Group S.R.O. | Autorizada, no comercializada |
| 79600 | SEVOFLURANO CADIASUN 100% LIQUIDO PARA INHALACION DEL VAPOR EFG | LÍQUIDO PARA INHALACIÓN DEL VAPOR | Cadiasun Pharma Gmbh | Revocada |

Se muestran las 5 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-sevoflurano-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de SEVOFLURANO PIRAMAL 100% LIQUIDO PARA INHALACION DEL VAPOR EFG (número de registro 74985), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Inducción y mantenimiento de la anestesia general en adultos y pacientes pediátricos de todas las edades, incluidos neonatos a término (ver sección 4.2 para más detalles según la edad).

Fuente: [SEVOFLURANO PIRAMAL 100% LIQUIDO PARA INHALACION DEL VAPOR EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/74985/FT_74985.html), sección 4.1 Indicaciones terapéuticas; número de registro 74985; ficha técnica actualizada: 2026-12-04; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-sevoflurano-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad. En los datos compilados no se encontraron interacciones farmacológicas registradas.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el puntaje del modelo TxGNN, sin ensayos clínicos, sin literatura y sin datos de mecanismo de acción que estudien directamente la angina de Prinzmetal. Por ello el nivel de evidencia es L5.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (MOA) del sevoflurano, por ejemplo desde DrugBank
- Revisión del prospecto de la AEMPS (advertencias y contraindicaciones) para el cribado de seguridad
- Estudios preclínicos o de mecanismo sobre vasoespasmo coronario y efectos del sevoflurano en el tono vascular coronario
- Búsqueda dirigida de literatura clínica sobre sevoflurano en pacientes con angina vasoespástica

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL1200694 (sevoflurane): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200694) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL1200694 (sevoflurane): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200694) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de SEVOFLURANO PIRAMAL 100% LIQUIDO PARA INHALACION DEL VAPOR EFG | Sección con fuente añadida | [SEVOFLURANO PIRAMAL 100% LIQUIDO PARA INHALACION DEL VAPOR EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/74985/FT_74985.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

