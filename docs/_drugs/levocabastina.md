---
layout: default
title: Levocabastina
parent: Solo predicción del modelo (L5)
nav_order: 618
evidence_level: L5
indication_count: 2
drugbank_id: DB01106
monitor_inn: "Levocabastine"
predicted_indications: ["allergic urticaria", "rosacea conjunctivitis"]
last_modified_at: 2026-12-25
description: "Levocabastina: nueva indicación predicha, urticaria alérgica (allergic urticaria) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 3 (comercializadas: 2)"
---

# Levocabastina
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

## Levocabastina: urticaria alérgica (allergic urticaria)
{: .text-alpha }

## Resumen en Una Frase

Levocabastina es un antihistamínico que se comercializa en España en colirio y en spray nasal.
El modelo TxGNN predice que podría ser efectivo para **urticaria alérgica (allergic urticaria)**, pero actualmente no hay ensayos clínicos registrados y solo se dispone de **3 publicaciones** relacionadas, ninguna de las cuales estudia directamente esta enfermedad con levocabastina.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | urticaria alérgica (allergic urticaria) |
| Puntaje de Predicción TxGNN | 0.9918 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 3; revocadas o suspendidas: 1) |
| Número de Autorizaciones | 3 (comercializadas: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Levocabastina es (traducción no oficial): «Antagonista del receptor H1 de histamina». Texto original en inglés: "Histamine H1 receptor antagonist" ([ChEMBL CHEMBL1237102 (levocabastine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1237102), CC BY-SA 3.0; consultado el 2026-12-21). Según la información conocida, levocabastina pertenece a la clase de los antihistamínicos H1 de segunda generación, y las publicaciones disponibles la describen en el contexto de la rinitis y la conjuntivitis alérgicas. Mecanísticamente, el bloqueo del receptor H1 podría ser aplicable a la urticaria alérgica, una enfermedad en la que la histamina participa de forma central.

Esta idea es una hipótesis plausible, pero no está demostrada. Las formas farmacéuticas autorizadas en España son tópicas (colirio y spray nasal), lo que limita la compatibilidad de vía de administración para una enfermedad cutánea de carácter sistémico como la urticaria. Esta compatibilidad no ha sido evaluada en los datos disponibles.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [8938880](https://pubmed.ncbi.nlm.nih.gov/8938880/) | 1996 | ECA | Rhinology | Ensayo cruzado, doble ciego y controlado con placebo en 22 pacientes con rinitis alérgica: levocabastina nasal redujo de forma significativa los estornudos y la rinorrea tras la provocación alérgica. No estudia urticaria. |
| [1685361](https://pubmed.ncbi.nlm.nih.gov/1685361/) | 1991 | Revisión | Clinical Pharmacokinetics | Revisión de la farmacocinética y farmacodinamia de los antihistamínicos H1 de segunda generación, usados en rinoconjuntivitis alérgica y urticaria crónica. Es una revisión general de la clase. |
| [42585211](https://pubmed.ncbi.nlm.nih.gov/42585211/) | 2026 | Análisis descriptivo de farmacovigilancia | PLoS One | Describe las reacciones adversas de azelastina y levocabastina en la base WHO-VigiAccess; es un estudio de seguridad, no de eficacia. |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 60920 | REACTINE LEVOCABASTINA 0,5mg/ml COLIRIO EN SUSPENSION | COLIRIO EN SUSPENSIÓN | Jntl Consumer Health (Spain) S.L. | Comercializada |
| 60917 | BILINA 0,5 mg/ml COLIRIO EN SUSPENSIÓN | COLIRIO EN SUSPENSIÓN | Esteve Pharmaceuticals S.A. | Comercializada |
| 60918 | BILINA 0,5 mg/ml SUSPENSIÓN PARA PULVERIZACIÓN NASAL | SOLUCION PARA PULVERIZACION NASAL | Esteve Pharmaceuticals S.A. | Revocada |

Se muestran las 3 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-levocabastina-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de BILINA 0,5 mg/ml COLIRIO EN SUSPENSIÓN (número de registro 60917), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento sintomático de la conjuntivitis alérgica en adultos y en niños y adolescentes de 4 a menos de 18 años de edad.

Fuente: [BILINA 0,5 mg/ml COLIRIO EN SUSPENSIÓN — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/60917/FT_60917.html), sección 4.1 Indicaciones terapéuticas; número de registro 60917; ficha técnica actualizada: 2026-10-13; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-levocabastina-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el modelo TxGNN: no hay ensayos clínicos y ninguna publicación estudia directamente la urticaria alérgica con levocabastina, por lo que el nivel de evidencia es L5. Además, las formulaciones comercializadas son tópicas oculares y nasales, poco adecuadas para esta indicación.

**Para avanzar se necesita:**
- Obtener y revisar las advertencias y contraindicaciones del prospecto de la AEMPS.
- Completar los datos del mecanismo de acción (MOA), por ejemplo desde DrugBank.
- Buscar estudios que evalúen directamente levocabastina en urticaria alérgica.
- Evaluar la viabilidad de una vía de administración adecuada para la urticaria.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL1237102 (levocabastine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1237102) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL1237102 (levocabastine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1237102) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de BILINA 0,5 mg/ml COLIRIO EN SUSPENSIÓN | Sección con fuente añadida | [BILINA 0,5 mg/ml COLIRIO EN SUSPENSIÓN — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/60917/FT_60917.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

