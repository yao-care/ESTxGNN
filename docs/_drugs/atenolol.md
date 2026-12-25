---
layout: default
title: Atenolol
parent: Solo predicción del modelo (L5)
nav_order: 73
evidence_level: L5
indication_count: 5
monitor_inn: "ATENOLOL"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome", "chronic pulmonary heart disease"]
last_modified_at: 2026-12-25
description: "Atenolol: nueva indicación predicha, Enfermedad renal hipertensiva maligna (malignant hypertensive renal disease) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: al menos 20"
---

# Atenolol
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

## Atenolol: betabloqueante cardioselectivo β1 → enfermedad renal hipertensiva maligna (malignant hypertensive renal disease)
{: .text-alpha }

## Resumen en Una Frase

Atenolol es un betabloqueante cardioselectivo (β1) que se comercializa en España en comprimidos y solución inyectable.
El modelo TxGNN predice que podría ser efectivo para la **enfermedad renal hipertensiva maligna (malignant hypertensive renal disease)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta indicación concreta; se trata únicamente de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Enfermedad renal hipertensiva maligna (malignant hypertensive renal disease) |
| Puntaje de Predicción TxGNN | 0,9985 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 15; revocadas o suspendidas: 5) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Atenolol (traducción no oficial): «TENORMIN es un bloqueante de los receptores beta-adrenérgicos selectivo beta 1 (cardioselectivo) sin actividad estabilizadora de membrana ni actividad simpaticomimética intrínseca (agonista parcial). Sin embargo, este efecto preferencial no es absoluto y, a dosis más altas, TENORMIN inhibe los adrenorreceptores beta 2, localizados principalmente en la musculatura bronquial y vascular.» Texto original en inglés: "TENORMIN is a beta 1 -selective (cardioselective) beta-adrenergic receptor blocking agent without membrane stabilizing or intrinsic sympathomimetic (partial agonist) activities. This preferential effect is not absolute, however, and at higher doses, TENORMIN inhibits beta 2 -adrenoreceptors, chiefly located in the bronchial and vascular musculature." ([DailyMed: Tenormin (atenolol) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6e850b1e-28a4-4ff8-8ed7-bb0b29faa28a), versión del 2025-09-18; consultado el 2026-11-19). Según la información conocida, atenolol es un bloqueante selectivo de los receptores β1-adrenérgicos que reduce la presión arterial y suprime la liberación de renina.

Esta reducción de la presión arterial y de la actividad de la renina es plausiblemente relevante para el daño renal causado por la hipertensión. El puntaje alto del modelo podría reflejar, en gran parte, la cercanía de esta enfermedad con la hipertensión.

Sin embargo, el vínculo sigue siendo puramente computacional. La hipertensión maligna suele tratarse con fármacos que permiten una reducción de la presión controlada y titulable, y no se aportó ningún estudio que evalúe atenolol en esta enfermedad.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para esta indicación.

## Información de Mercado en España

Hay autorizaciones vigentes y otras canceladas (la lista puede ser parcial). Principales autorizaciones (el estado actual de cada una figura en la tabla):

<!-- review:begin es-lic-20261124c-atenolol-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Se identificaron al menos 20 autorizaciones (la lista puede ser parcial): 15 vigentes y 5 canceladas." Corregido: la cifra solo correspondía a las autorizaciones recogidas para este informe (una parte del total); según el listado completo de CIMA (AEMPS), datos del 2026-11-23, hay más autorizaciones con este principio activo. Las cifras recogidas están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261124c-atenolol-1 -->

<!-- review:begin es-lic-20261201p-atenolol-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Principales autorizaciones vigentes:" Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201p-atenolol-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 56967 | TENORMIN 50 mg COMPRIMIDOS | COMPRIMIDO | Atnahs Pharma Netherlands Bv. | Comercializada |
| 62446 | ATENOLOL ALTER 50 mg COMPRIMIDOS EFG | COMPRIMIDO | Laboratorios Alter S.A. | Comercializada |
| 56777 | TENORMIN 0,5 mg/ml SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Atnahs Pharma Netherlands Bv. | Comercializada |
| 84415 | ATENOLOL AUROVITAS 100 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Aurovitas Spain, S.A.U. | Comercializada |
| 89528 | ATENOLOL COMBIX 100 MG COMPRIMIDOS RECUBIERTOS CON PELÍCULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Combix S.L.U. | Comercializada |
| 61493 | ATENOLOL NORMON 100 mg COMPRIMIDOS RECUBIERTOS EFG | COMPRIMIDO RECUBIERTO | Laboratorios Normon S.A. | Comercializada |
| 61492 | ATENOLOL NORMON 50 mg COMPRIMIDOS RECUBIERTOS EFG | COMPRIMIDO RECUBIERTO | Laboratorios Normon S.A. | Comercializada |
| 84416 | ATENOLOL AUROVITAS 50 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Aurovitas Spain, S.A.U. | Comercializada |
| 63147 | ATENOLOL CINFA 50 mg COMPRIMIDOS EFG | COMPRIMIDO | Laboratorios Cinfa S.A. | Comercializada |
| 62450 | ATENOLOL SANDOZ 100 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO | Sandoz Farmaceutica S.A. | Comercializada |

Se muestran 10 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-atenolol-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de BLOKIUM 50 mg COMPRIMIDOS (número de registro 56695), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento de hipertensión esencial. Angina de pecho. Arritmias cardíacas. Infarto agudo de miocardio.

Fuente: [BLOKIUM 50 mg COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/56695/FT_56695.html), sección 4.1 Indicaciones terapéuticas; número de registro 56695; ficha técnica actualizada: 2026-04-27; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-atenolol-1 -->

## Consideraciones de Seguridad

- **Interacciones farmacológicas**: se registraron 100 interacciones. Entre las de nivel moderado figuran epinefrina, hidrocortisona, hiosciamina, bupropión, triamcinolona, morfina, atropina, betametasona, budesonida y varias sales de calcio. Con ácido acetilsalicílico, hidróxido de aluminio y atapulgita el nivel es menor.

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción no cuenta con ensayos clínicos ni literatura que estudien directamente esta enfermedad (nivel L5), y el puntaje alto del modelo no sustituye a la evidencia clínica.

**Para avanzar se necesita:**
- Estudios clínicos o series de casos de atenolol en enfermedad renal hipertensiva maligna
- Datos detallados del mecanismo de acción
- Revisión de las advertencias y contraindicaciones del prospecto de AEMPS
- Evaluación frente a los tratamientos habituales de la hipertensión maligna, que requieren reducción de presión titulable

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Tenormin (atenolol) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6e850b1e-28a4-4ff8-8ed7-bb0b29faa28a) |
| 2026-11-24 | «al menos 20 … 15 vigentes y 5 canceladas» → sin cifras | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-01 | «principales autorizaciones vigentes» → principales autorizaciones; estado en la tabla | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de BLOKIUM 50 mg COMPRIMIDOS | Sección con fuente añadida | [BLOKIUM 50 mg COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/56695/FT_56695.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

