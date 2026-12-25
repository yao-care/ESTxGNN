---
layout: default
title: Ranolazina
parent: Solo predicción del modelo (L5)
nav_order: 908
evidence_level: L5
indication_count: 1
drugbank_id: DB00243
monitor_inn: "Ranolazine"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis"]
last_modified_at: 2026-12-25
description: "Ranolazina: nueva indicación predicha, Síndrome nefrogénico de antidiuresis inapropiada (nephrogenic syndrome of inappropriate antidiuresis) (nivel de evidencia L5)."
---

# Ranolazina
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **1** 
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

## Ranolazina: Síndrome nefrogénico de antidiuresis inapropiada (nephrogenic syndrome of inappropriate antidiuresis)
{: .text-alpha }

## Resumen en Una Frase

Ranolazina es un fármaco que se describe de forma general como inhibidor de la corriente tardía de sodio, comercializado en España en comprimidos de liberación prolongada.
El modelo TxGNN predice que podría ser efectivo para el **síndrome nefrogénico de antidiuresis inapropiada (nephrogenic syndrome of inappropriate antidiuresis)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata solo de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Síndrome nefrogénico de antidiuresis inapropiada (nephrogenic syndrome of inappropriate antidiuresis) |
| Puntaje de Predicción TxGNN | 0.9965 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 12; autorizadas no comercializadas: 6; revocadas o suspendidas: 2) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Ranolazina (traducción no oficial): «No se ha determinado el mecanismo de acción de los efectos antianginosos de la ranolazina. La ranolazina tiene efectos antiisquémicos y antianginosos que no dependen de reducciones de la frecuencia cardíaca ni de la presión arterial. No afecta al producto frecuencia-presión, una medida del trabajo miocárdico, en el ejercicio máximo.» Texto original en inglés: "The mechanism of action of ranolazine's antianginal effects has not been determined. Ranolazine has anti-ischemic and antianginal effects that do not depend upon reductions in heart rate or blood pressure. It does not affect the rate-pressure product, a measure of myocardial work, at maximal exercise." ([DailyMed: ranolazine prescribing information, Umedica Laboratories USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a624dc7f-921d-4554-a813-f72dca0133c3), versión del 2026-10-23; consultado el 2026-12-21). Según la información general conocida, la ranolazina inhibe la corriente tardía de sodio (y, en menor medida, la corriente rectificadora tardía rápida de potasio) y se utiliza en la angina crónica.

El síndrome nefrogénico de antidiuresis inapropiada está causado por variantes de ganancia de función del receptor V2 de la vasopresina (AVPR2), que activan el receptor de forma constitutiva y provocan retención de agua independiente de la vasopresina.

No se identifica una vía directa que conecte la inhibición de la corriente tardía de sodio con la señalización del receptor V2 ni con el manejo renal del agua. Por ello, el puntaje elevado del modelo es una predicción computacional sin corroboración biológica ni clínica en los datos disponibles. Cualquier justificación sería especulativa y requeriría validación independiente a nivel de diana.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

Los datos locales muestran estado de mercado **comercializado**. El recuento de autorizaciones es de al menos 20, por lo que la lista puede ser parcial.

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 88688 | RANOLAZINA KRKA 750 MG COMPRIMIDOS DE LIBERACION PROLONGADA EFG | COMPRIMIDO DE LIBERACIÓN PROLONGADA | Krka D.D. Novo Mesto | Comercializada |
| 87985 | RANOZEK 750 MG COMPRIMIDOS DE LIBERACION PROLONGADA EFG | COMPRIMIDO DE LIBERACIÓN PROLONGADA | Adamed Laboratorios S.L.U. | Comercializada |
| 88005 | RANOLAZINA CINFA 375 MG COMPRIMIDOS DE LIBERACION PROLONGADA EFG | COMPRIMIDO DE LIBERACIÓN PROLONGADA | Laboratorios Cinfa S.A. | Comercializada |
| 08462005 | RANEXA 750 mg COMPRIMIDOS DE LIBERACION PROLONGADA | COMPRIMIDO DE LIBERACIÓN PROLONGADA | Menarini International Operations Luxembourg S.A. | Comercializada |
| 08462005IP3 | RANEXA 750 MG COMPRIMIDOS DE LIBERACION PROLONGADA | COMPRIMIDO DE LIBERACIÓN PROLONGADA | Menarini International Operations Luxembourg S.A. | Comercializada |
| 88322 | RANOLAZINA NORMON 375 MG COMPRIMIDOS DE LIBERACION PROLONGADA EFG | COMPRIMIDO DE LIBERACIÓN PROLONGADA | Laboratorios Normon S.A. | Comercializada |
| 88439 | RANOLAZINA ALTER 375 MG COMPRIMIDOS DE LIBERACIÓN PROLONGADA EFG | COMPRIMIDO DE LIBERACIÓN PROLONGADA | Laboratorios Alter S.A. | Comercializada |
| 88324 | RANOLAZINA NORMON 750 MG COMPRIMIDOS DE LIBERACION PROLONGADA EFG | COMPRIMIDO DE LIBERACIÓN PROLONGADA | Laboratorios Normon S.A. | Comercializada |
| 89169 | RANOLAZINA PENSA 750 MG COMPRIMIDOS DE LIBERACIÓN PROLONGADA EFG | COMPRIMIDO DE LIBERACIÓN PROLONGADA | Towa Pharmaceutical S.A. | Comercializada |
| 08462005IP2 | RANEXA 750 MG COMPRIMIDOS DE LIBERACION PROLONGADA | COMPRIMIDO DE LIBERACIÓN PROLONGADA | Menarini International Operations Luxembourg S.A. | Comercializada |

Se muestran 10 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-ranolazina-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de RANOLAZINA TEVA 375 MG COMPRIMIDOS DE LIBERACIÓN PROLONGADA EFG (número de registro 89226), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Ranolazina Teva está indicado en adultos como terapia complementaria para el tratamiento sintomático de pacientes con angina de pecho estable que sean intolerantes o que no se controlen adecuadamente con las terapias antianginosas de primera línea (como betabloqueantes y/o antagonistas del calcio).

Fuente: [RANOLAZINA TEVA 375 MG COMPRIMIDOS DE LIBERACIÓN PROLONGADA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/89226/FT_89226.html), sección 4.1 Indicaciones terapéuticas; número de registro 89226; ficha técnica actualizada: 2026-10-05; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-ranolazina-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el modelo (nivel L5), sin ensayos ni publicaciones sobre esta enfermedad y sin un vínculo mecanístico plausible entre el fármaco y la fisiopatología del síndrome.

**Para avanzar se necesita:**
- Datos del mecanismo de acción y validación a nivel de diana frente al receptor V2 de vasopresina
- Estudios preclínicos que evalúen un posible efecto sobre la reabsorción renal de agua
- Información de seguridad del prospecto de AEMPS (advertencias y contraindicaciones)

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: ranolazine prescribing information, Umedica Laboratories USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a624dc7f-921d-4554-a813-f72dca0133c3) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: ranolazine prescribing information, Umedica Laboratories USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a624dc7f-921d-4554-a813-f72dca0133c3) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de RANOLAZINA TEVA 375 MG COMPRIMIDOS DE LIBERACIÓN PROLONGADA EFG | Sección con fuente añadida | [RANOLAZINA TEVA 375 MG COMPRIMIDOS DE LIBERACIÓN PROLONGADA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/89226/FT_89226.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

