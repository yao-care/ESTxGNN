---
layout: default
title: Isoflurano
parent: Solo predicción del modelo (L5)
nav_order: 569
evidence_level: L5
indication_count: 7
drugbank_id: DB00753
monitor_inn: "Isoflurane"
predicted_indications: ["Prinzmetal angina", "Tourette syndrome", "manic bipolar affective disorder", "trichotillomania", "dysthymic disorder", "nephrogenic syndrome of inappropriate antidiuresis", "migraine disorder"]
last_modified_at: 2026-12-25
description: "Isoflurano: nueva indicación predicha, Angina de Prinzmetal (Prinzmetal angina) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 2 (comercializadas: 2)"
---

# Isoflurano
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **7** 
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

## Isoflurano: Angina de Prinzmetal (Prinzmetal angina)
{: .text-alpha }

## Resumen en Una Frase

Isoflurano es un anestésico general inhalatorio comercializado en España en forma de líquido para inhalación del vapor.
El modelo TxGNN predice que podría ser efectivo para **Angina de Prinzmetal (Prinzmetal angina)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata solo de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Angina de Prinzmetal (Prinzmetal angina) |
| Puntaje de Predicción TxGNN | 0.9967 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 2) |
| Número de Autorizaciones | 2 (comercializadas: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Isoflurano es (traducción no oficial): «Modulador positivo del receptor de glicina (alfa-1/beta); modulador alostérico positivo del receptor GABA-A, canal aniónico; activador del miembro 10 de la subfamilia K de canales de potasio; activador del miembro 18 de la subfamilia K de canales de potasio». Texto original en inglés: "Glycine receptor (alpha-1/beta) positive modulator; GABA-A receptor; anion channel positive allosteric modulator; Potassium channel subfamily K member 10 opener; Potassium channel subfamily K member 18 opener" ([ChEMBL CHEMBL1256 (isoflurane): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1256), CC BY-SA 3.0; consultado el 2026-12-21). Por conocimiento general, los anestésicos volátiles producen vasodilatación y modulan los canales de calcio, lo que en teoría podría influir en el vasoespasmo coronario, característico de la angina de Prinzmetal.

Esta hipótesis es especulativa y no está respaldada por ningún estudio incluido en los datos. El puntaje elevado (0,9967) es únicamente el resultado de un modelo computacional y no sustituye a la evidencia clínica. Además, la similitud con la indicación original no ha sido evaluada.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 86293 | SEDACONDA 100 % LIQUIDO PARA INHALACION DEL VAPOR | LÍQUIDO PARA INHALACIÓN DEL VAPOR | Sedana Medical Ab (Publ) | Comercializada |
| 60378 | AERRANE 100% LÍQUIDO PARA INHALACIÓN DEL VAPOR | SOLUCIÓN PARA INHALACIÓN DEL VAPOR | Baxter S.L. | Comercializada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-isoflurano-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de SEDACONDA 100 % LIQUIDO PARA INHALACION DEL VAPOR (número de registro 86293), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Este medicamento está indicado para la sedación de pacientes adultos con ventilación mecánica y pacientes pediátricos a partir de 3 años de edad durante su ingreso en cuidados intensivos.

Fuente: [SEDACONDA 100 % LIQUIDO PARA INHALACION DEL VAPOR — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/86293/FT_86293.html), sección 4.1 Indicaciones terapéuticas; número de registro 86293; ficha técnica actualizada: 2025-06-03; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-isoflurano-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad. No se encontraron interacciones farmacológicas en los datos compilados, pero la ausencia de datos no implica ausencia de riesgo. La anestesia general requiere entorno hospitalario y monitorización, y la hipertermia maligna es un riesgo conocido de los anestésicos halogenados.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existe ningún ensayo ni publicación que estudie directamente la angina de Prinzmetal con isoflurano; la predicción se apoya solo en el puntaje del modelo, por lo que el nivel de evidencia es L5.

**Para avanzar se necesita:**
- Revisión sistemática de la literatura sobre anestésicos volátiles y vasoespasmo coronario
- Datos del mecanismo de acción y de seguridad cardiovascular (prospecto de la AEMPS)
- Estudios preclínicos que respalden un efecto antiespasmódico coronario
- Evaluación de la viabilidad de la vía de administración (inhalatoria, en entorno anestésico) para una indicación crónica o de crisis

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL1256 (isoflurane): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1256) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL1256 (isoflurane): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1256) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de SEDACONDA 100 % LIQUIDO PARA INHALACION DEL VAPOR | Sección con fuente añadida | [SEDACONDA 100 % LIQUIDO PARA INHALACION DEL VAPOR — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/86293/FT_86293.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

