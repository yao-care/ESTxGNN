---
layout: default
title: Acetazolamida
parent: Solo predicción del modelo (L5)
nav_order: 19
evidence_level: L5
indication_count: 10
drugbank_id: DB00819
monitor_inn: "Acetazolamide"
predicted_indications: ["exercise-induced malignant hyperthermia", "hypertrophic cardiomyopathy", "congenital myopathy with excess of thin filaments", "hypertrophic cardiomyopathy due to intensive athletic training", "distal myopathy, Tateyama type", "cirrhotic cardiomyopathy", "cardiomyopathy", "intestinal obstruction", "glycogen storage disease due to acid maltase deficiency, late-onset", "unclassified intestinal pseudoobstruction"]
last_modified_at: 2026-12-25
description: "Acetazolamida: nueva indicación predicha, hipertermia maligna inducida por el ejercicio (exercise-induced malignant hyperthermia) (nivel de evidencia L5)."
---

# Acetazolamida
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

## Acetazolamida: hipertermia maligna inducida por el ejercicio (exercise-induced malignant hyperthermia)
{: .text-alpha }

## Resumen en Una Frase

Acetazolamida es un fármaco comercializado en España en forma de comprimidos. El modelo TxGNN predice que podría ser útil para la **hipertermia maligna inducida por el ejercicio (exercise-induced malignant hyperthermia)**, pero no hay **ningún ensayo clínico ni publicación** que respalde esta dirección; se trata de una predicción puramente computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | hipertermia maligna inducida por el ejercicio (exercise-induced malignant hyperthermia) |
| Puntaje de Predicción TxGNN | 0.9995 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 2; autorizadas no comercializadas: 1) |
| Número de Autorizaciones | 2 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Acetazolamida (traducción no oficial): «La acetazolamida es un potente inhibidor de la anhidrasa carbónica, eficaz en el control de la secreción de líquidos (p. ej., algunos tipos de glaucoma), en el tratamiento de ciertos trastornos convulsivos (p. ej., epilepsia) y en la promoción de la diuresis en casos de retención anormal de líquidos (p. ej., edema cardíaco). La acetazolamida no es un diurético mercurial.» Texto original en inglés: "Acetazolamide is a potent carbonic anhydrase inhibitor, effective in the control of fluid secretion (e.g., some types of glaucoma), in the treatment of certain convulsive disorders (e.g., epilepsy), and in the promotion of diuresis in instances of abnormal fluid retention (e.g., cardiac edema). Acetazolamide is not a mercurial diuretic." ([DailyMed: acetazolamide prescribing information, Aarkish Pharmaceuticals NJ Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ddfd44dc-3136-4dda-8ed0-eb2991c2a0b6), versión del 2026-12-11; consultado el 2026-12-21). Según la información conocida, acetazolamida pertenece a la clase de los inhibidores de la anhidrasa carbónica, enzima que interviene en el equilibrio ácido-base.

Una hipótesis plausible, pero no validada, es que la inhibición de la anhidrasa carbónica modifique el estado ácido-base y el manejo de iones en el músculo. Sin embargo, acetazolamida no es un modulador establecido del receptor de rianodina, y el tratamiento estándar de la hipertermia maligna es el dantroleno.

Por tanto, la predicción carece de respaldo clínico o mecanístico directo en los datos compilados para este informe y debe considerarse especulativa.

## Informacion de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 24408 | EDEMOX 250 mg COMPRIMIDOS | COMPRIMIDO | Chiesi España S.A.U. | Comercializada |
| 91497 | ACETAZOLAMIDA ASPIRE 250 MG COMPRIMIDOS EFG | COMPRIMIDO | Aspire Pharma (Malta) Limited | Autorizada, no comercializada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-acetazolamida-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de EDEMOX 250 mg COMPRIMIDOS (número de registro 24408), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Está indicado en:
> - el tratamiento de edemas asociados a insuficiencia cardíaca congestiva, edemas de origen medicamentoso y otros cuadros de retención hidrosalina. Puede administrarse en asociación con otros diuréticos cuando se necesite actuar a distintos niveles de la nefrona,
> - el tratamiento adyuvante del glaucoma de ángulo abierto y glaucoma secundario,
> - el tratamiento preoperatorio del glaucoma agudo de ángulo cerrado,
> - el tratamiento adyuvante de la epilepsia (petit mal).

Fuente: [EDEMOX 250 mg COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/24408/FT_24408.html), sección 4.1 Indicaciones terapéuticas; número de registro 24408; ficha técnica actualizada: 2024-10-21; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-acetazolamida-1 -->

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción (puntaje 0,9995) no cuenta con ensayos clínicos ni literatura que estudien esta enfermedad, por lo que el nivel de evidencia es L5. Además, el tratamiento establecido es el dantroleno y el vínculo mecanístico con acetazolamida es especulativo.

**Para avanzar se necesita:**
- Datos del mecanismo de acción y estudios preclínicos que relacionen la inhibición de la anhidrasa carbónica con la fisiopatología de la hipertermia maligna inducida por el ejercicio
- Revisión del prospecto de la AEMPS para obtener las advertencias y contraindicaciones, ya que no están disponibles en los datos compilados
- Búsqueda sistemática de literatura y ensayos específicos para esta enfermedad

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: acetazolamide prescribing information, Aarkish Pharmaceuticals NJ Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ddfd44dc-3136-4dda-8ed0-eb2991c2a0b6) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: acetazolamide prescribing information, Aarkish Pharmaceuticals NJ Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ddfd44dc-3136-4dda-8ed0-eb2991c2a0b6) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de EDEMOX 250 mg COMPRIMIDOS | Sección con fuente añadida | [EDEMOX 250 mg COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/24408/FT_24408.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

