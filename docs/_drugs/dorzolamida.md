---
layout: default
title: Dorzolamida
parent: Solo predicción del modelo (L5)
nav_order: 344
evidence_level: L5
indication_count: 7
drugbank_id: DB00869
monitor_inn: "Dorzolamide"
predicted_indications: ["hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "alopecia", "diffuse alopecia areata", "congestive heart failure", "acute pulmonary heart disease", "respiratory failure"]
last_modified_at: 2026-12-25
description: "Dorzolamida: nueva indicación predicha, hipotricosis simple del cuero cabelludo (hypotrichosis simplex of the scalp) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 5 (comercializadas: 4; autorizadas no comercializadas: 1)"
---

# Dorzolamida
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

## Dorzolamida: hipotricosis simple del cuero cabelludo (hypotrichosis simplex of the scalp)
{: .text-alpha }

## Resumen en Una Frase

Dorzolamida es un inhibidor tópico de la anhidrasa carbónica II que se presenta en colirio y reduce la presión intraocular al disminuir la producción de humor acuoso.
El modelo TxGNN predice que podría ser efectivo para **hipotricosis simple del cuero cabelludo (hypotrichosis simplex of the scalp)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | hipotricosis simple del cuero cabelludo (hypotrichosis simplex of the scalp) |
| Puntaje de Predicción TxGNN | 0.9995 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 4 de 5; autorizadas no comercializadas: 1) |
| Número de Autorizaciones | 5 (comercializadas: 4) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Dorzolamida (traducción no oficial): «La anhidrasa carbónica (AC) es una enzima presente en muchos tejidos del organismo, incluido el ojo. Cataliza la reacción reversible que comprende la hidratación del dióxido de carbono y la deshidratación del ácido carbónico. […] La solución oftálmica de clorhidrato de dorzolamida contiene clorhidrato de dorzolamida, un inhibidor de la anhidrasa carbónica II humana.» Texto original en inglés: "Carbonic anhydrase (CA) is an enzyme found in many tissues of the body including the eye. It catalyzes the reversible reaction involving the hydration of carbon dioxide and the dehydration of carbonic acid. […] Dorzolamide hydrochloride ophthalmic solution contains dorzolamide hydrochloride, an inhibitor of human carbonic anhydrase II." ([DailyMed: Dorzolamide Hydrochloride Ophthalmic Solution (dorzolamide hydrochloride) prescribing information, Micro Labs Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4698e4e1-c5f6-4db1-9328-74464a85afea), versión del 2026-11-14; consultado el 2026-12-21). Por conocimiento general, la dorzolamida inhibe la anhidrasa carbónica II en el ojo y así reduce la formación de humor acuoso.

La hipotricosis simple es un trastorno genético del folículo piloso, asociado a variantes en genes como CDSN, APCDD1 o RPL21. No se conoce que dependa de la actividad de la anhidrasa carbónica, por lo que no se identifica un vínculo mecanístico plausible.

El puntaje elevado del modelo (0,9995) es solo una predicción computacional, probablemente debida a la proximidad en la red de relaciones con fenotipos relacionados con el cabello. No debe interpretarse como indicio de eficacia clínica.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 77776 | ARZOLAN 20 MG/ML COLIRIO EN SOLUCION | COLIRIO EN SOLUCIÓN | Tiedra Farmaceutica S.L. | Comercializada |
| 86764 | DIMAZ 20 MG/ML COLIRIO EN SOLUCION | COLIRIO EN SOLUCIÓN | Brill Pharma S.L. | Comercializada |
| 60651 | TRUSOPT 20 mg/ml COLIRIO EN SOLUCION | COLIRIO EN SOLUCIÓN | Santen Oy | Comercializada |
| 72752 | DORZOLAMIDA ARISTO 20 mg/ml COLIRIO EN SOLUCION | COLIRIO EN SOLUCIÓN | Aristo Pharma Iberia S.L. | Comercializada |
| 75621 | DORZOLAMIDA FARMALIDER 20 mg/ml COLIRIO EN SOLUCION | COLIRIO EN SOLUCIÓN | Farmalider S.A. | Autorizada, no comercializada |

Se muestran las 5 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-dorzolamida-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de DIMAZ 20 MG/ML COLIRIO EN SOLUCION (número de registro 86764), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Dimaz está indicado para el tratamiento de la presión intraocular elevada en el caso de:
> - hipertensión ocular,
> - glaucoma de ángulo abierto,
> - glaucoma pseudoexfoliativo.

Fuente: [DIMAZ 20 MG/ML COLIRIO EN SOLUCION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/86764/FT_86764.html), sección 4.1 Indicaciones terapéuticas; número de registro 86764; ficha técnica actualizada: 2026-08-24; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-dorzolamida-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el puntaje del modelo, sin ensayos ni publicaciones sobre esta enfermedad y sin vínculo mecanístico plausible; la vía de administración (colirio) tampoco es evidentemente compatible con una afección del cuero cabelludo.

**Para avanzar se necesita:**
- Datos de mecanismo de acción que justifiquen un vínculo con el folículo piloso
- Estudios preclínicos que muestren algún efecto sobre el crecimiento del cabello
- Evaluación de la compatibilidad de la vía y la formulación (el producto disponible es oftálmico)
- Revisión del prospecto de la AEMPS para completar la información de advertencias y contraindicaciones

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Dorzolamide Hydrochloride Ophthalmic Solution (dorzolamide hydrochloride) prescribing information, Micro Labs Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4698e4e1-c5f6-4db1-9328-74464a85afea) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Dorzolamide Hydrochloride Ophthalmic Solution (dorzolamide hydrochloride) prescribing information, Micro Labs Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4698e4e1-c5f6-4db1-9328-74464a85afea) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de DIMAZ 20 MG/ML COLIRIO EN SOLUCION | Sección con fuente añadida | [DIMAZ 20 MG/ML COLIRIO EN SOLUCION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/86764/FT_86764.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

