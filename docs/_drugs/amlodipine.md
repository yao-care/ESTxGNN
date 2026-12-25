---
layout: default
title: Amlodipine
parent: Solo predicción del modelo (L5)
nav_order: 52
evidence_level: L5
indication_count: 9
monitor_inn: "Amlodipine"
predicted_indications: ["brain stem infarction", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "malignant hypertensive renal disease", "cerebral artery occlusion", "Braddock syndrome", "MRI defined brain infarct", "ABri amyloidosis", "intracerebral hemorrhage"]
last_modified_at: 2026-12-25
description: "Amlodipine: nueva indicación predicha, infarto del tronco encefálico (brain stem infarction) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: al menos 20"
---

# Amlodipine
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **9** 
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

## Amlodipino: bloqueador de canales de calcio dihidropiridínico → infarto del tronco encefálico (brain stem infarction)
{: .text-alpha }

## Resumen en Una Frase

Amlodipino es un bloqueador de los canales de calcio de tipo dihidropiridina, utilizado como antihipertensivo y antianginoso.
El modelo TxGNN predice que podría ser efectivo para **infarto del tronco encefálico (brain stem infarction)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden específicamente esta predicción.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | infarto del tronco encefálico (brain stem infarction) |
| Puntaje de Predicción TxGNN | 0,9994 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 12; autorizadas no comercializadas: 1; revocadas o suspendidas: 7) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

## Por qué es Razonable esta Predicción

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Amlodipine (traducción no oficial): «La amlodipina es un antagonista del calcio de tipo dihidropiridínico (antagonista de los iones calcio o bloqueante de los canales lentos) que inhibe el flujo transmembrana de entrada de iones calcio al músculo liso vascular y al músculo cardíaco. Los datos experimentales sugieren que la amlodipina se une tanto a los sitios de unión dihidropiridínicos como a los no dihidropiridínicos.» Texto original en inglés: "Amlodipine is a dihydropyridine calcium antagonist (calcium ion antagonist or slow-channel blocker) that inhibits the transmembrane influx of calcium ions into vascular smooth muscle and cardiac muscle. Experimental data suggest that amlodipine binds to both dihydropyridine and nondihydropyridine binding sites." ([DailyMed: Sdamlo (amlodipine) prescribing information, Pangea Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=886a7f97-60a4-4206-a6c7-5206069ed487), versión del 2026-09-28; consultado el 2026-11-19). Según la información farmacológica conocida, amlodipino actúa como modulador de la apertura de los canales de calcio dependientes de voltaje (Cav1.2 y Cav1.3), con efecto vasodilatador y reductor de la presión arterial.

El infarto del tronco encefálico es un tipo de infarto cerebral isquémico. Dado que el control de la presión arterial es un factor central en la prevención del ictus, es plausible que esta entidad sea un subtipo de las enfermedades cerebrovasculares en las que el fármaco ya se emplea por su efecto antihipertensivo.

Esta plausibilidad es solo conceptual: no se recuperaron ensayos ni literatura sobre esta entidad concreta, de modo que la puntuación del modelo es la única base de la predicción.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Espana

Según CIMA (AEMPS), hay más autorizaciones de amlodipino en monofármaco que las recogidas para este informe, con autorizaciones vigentes y otras revocadas; el listado del informe es parcial. El fármaco se comercializa en España en forma de comprimidos.

<!-- review:begin es-lic-20261124b-amlodipine-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Los datos compilados registran 20 autorizaciones de amlodipino en monofármaco, de las cuales 11 están vigentes y 6 canceladas; el listado puede ser parcial." Corregido: la cifra solo correspondía a parte de las autorizaciones recogidas para este informe; según el listado completo de CIMA (AEMPS), datos del 2026-11-23, hay más autorizaciones con este principio activo. Las cifras recogidas están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261124b-amlodipine-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 90902 | AMLODIPINO TEVA-RATIOPHARM 5 MG COMPRIMIDOS EFG | COMPRIMIDO | Teva B.V. | Comercializada |
| 85522 | AMLODIPINO MABO 5 MG COMPRIMIDOS EFG | COMPRIMIDO | Mabo Farma S.A. | Comercializada |
| 59160 | NORVAS 10 mg COMPRIMIDOS | COMPRIMIDO | Viatris Healthcare Limited | Comercializada |
| 72814 | AMLODIPINO COMBIX 10 mg COMPRIMIDOS EFG | COMPRIMIDO | Laboratorios Combix S.L.U. | Comercializada |
| 68425 | AMLODIPINO RATIOPHARM 5 mg COMPRIMIDOS EFG | COMPRIMIDO | Teva Pharma S.L.U. | Comercializada |
| 85521 | AMLODIPINO MABO 10 MG COMPRIMIDOS EFG | COMPRIMIDO | Mabo Farma S.A. | Comercializada |
| 75710 | AMLODIPINO TEVAGEN 10 mg COMPRIMIDOS EFG | COMPRIMIDO | Teva Pharma S.L.U. | Comercializada |
| 69813 | AMLODIPINO ORTODROL 10 MG COMPRIMIDOS EFG | COMPRIMIDO | Industria Quimica Y Farmaceutica Vir S.A. | Comercializada |
| 68760 | AMLODIPINO SANDOZ 5 MG COMPRIMIDOS EFG | COMPRIMIDO | Sandoz Farmaceutica S.A. | Comercializada |
| 68426 | AMLODIPINO RATIOPHARM 10 mg COMPRIMIDOS EFG | COMPRIMIDO | Teva Pharma S.L.U. | Comercializada |

Se muestran 10 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-amlodipine-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de AMLODIPINO TEVA-RATIOPHARM 5 MG COMPRIMIDOS EFG (número de registro 90902), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Hipertensión.
> Angina de pecho crónica estable.
> Angina vasoespástica (angina de Prinzmetal).

Fuente: [AMLODIPINO TEVA-RATIOPHARM 5 MG COMPRIMIDOS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/90902/FT_90902.html), sección 4.1 Indicaciones terapéuticas; número de registro 90902; ficha técnica actualizada: 2026-09-16; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-amlodipine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones y condiciones de precaución**: los datos compilados señalan relaciones de contraindicación con enfermedades como insuficiencia hepática, enfermedad renal, pancreatitis, hipotiroidismo, angioedema, lupus eritematoso sistémico, miopatías, diabetes mellitus, neutropenia, hiperparatiroidismo y trastornos hipotensivos. Estas relaciones no proceden del texto del prospecto y deben verificarse en él.
- **Interacciones farmacológicas**: los datos de farmacología describen actividad sobre los canales Cav1.2 y Cav1.3 y sobre el receptor P2X4. No se registraron interacciones con otros fármacos con nivel de gravedad.

Consultar el prospecto para la información de advertencias completa.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el puntaje del modelo (0,9994), sin ensayos clínicos ni literatura que estudien directamente el infarto del tronco encefálico. Por ello, el nivel de evidencia es L5.

**Para avanzar se necesita:**
- Búsqueda de estudios específicos sobre infarto del tronco encefálico o infarto cerebral isquémico con amlodipino
- Datos detallados del mecanismo de acción (MOA)
- Revisión de advertencias y contraindicaciones del prospecto de la AEMPS
- Evaluar si el beneficio sería distinto del efecto antihipertensivo ya conocido en prevención cerebrovascular

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Sdamlo (amlodipine) prescribing information, Pangea Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=886a7f97-60a4-4206-a6c7-5206069ed487) |
| 2026-11-24 | «20 autorizaciones…, 11 vigentes y 6 canceladas» → sin cifras | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de AMLODIPINO TEVA-RATIOPHARM 5 MG COMPRIMIDOS EFG | Sección con fuente añadida | [AMLODIPINO TEVA-RATIOPHARM 5 MG COMPRIMIDOS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/90902/FT_90902.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

