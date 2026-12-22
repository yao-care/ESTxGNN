---
layout: default
title: Exemestano
parent: Solo predicción del modelo (L5)
nav_order: 424
evidence_level: L5
indication_count: 7
drugbank_id: DB00990
monitor_inn: "Exemestane"
predicted_indications: ["antithrombin deficiency type 2", "amenorrhea (disease)", "factor 5 excess with spontaneous thrombosis", "heparin cofactor 2 deficiency", "thrombophilia", "migraine disorder", "migraine with brainstem aura"]
last_modified_at: 2026-12-22
description: "Exemestano: nueva indicación predicha, Antithrombin deficiency type 2 (nivel de evidencia L5). En España, autorizaciones de la AEMPS: al menos 20"
---

# Exemestano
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

## Exemestano: Antithrombin deficiency type 2
{: .text-alpha }

## Resumen en Una Frase

Exemestano es un inhibidor esteroideo de la aromatasa que reduce los niveles de estrógenos.
El modelo TxGNN predice que podría ser efectivo para **deficiencia de antitrombina tipo 2 (antithrombin deficiency type 2)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata de una señal basada solo en la predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Antithrombin deficiency type 2 |
| Puntaje de Predicción TxGNN | 0.9983 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Español | Comercializado (autorizaciones comercializadas: al menos 17; autorizadas no comercializadas: 1; revocadas o suspendidas: 2) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Exemestano (traducción no oficial): «El crecimiento de las células del cáncer de mama puede ser dependiente de estrógenos. La aromatasa es la principal enzima que convierte los andrógenos en estrógenos tanto en mujeres premenopáusicas como posmenopáusicas. […] El exemestano es un inactivador esteroideo irreversible de la aromatasa, estructuralmente relacionado con el sustrato natural androstenediona.» Texto original en inglés: "Breast cancer cell growth may be estrogen-dependent. Aromatase is the principal enzyme that converts androgens to estrogens both in pre- and postmenopausal women. […] Exemestane is an irreversible, steroidal aromatase inactivator, structurally related to the natural substrate androstenedione." ([DailyMed: Aromasin (exemestane) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cf066b7a-032a-416c-8d40-15ba581423e3), versión del 2025-12-24; consultado el 2026-12-21). Según la información conocida, exemestano es un inhibidor esteroideo de la aromatasa: bloquea la conversión de andrógenos en estrógenos y reduce los niveles de estradiol.

La deficiencia de antitrombina tipo 2 es un trastorno hereditario del gen SERPINC1 que altera la función de la antitrombina. No se ha identificado una vía mecanística plausible que conecte la inhibición de la aromatasa con la corrección de esta función. A lo sumo, la reducción de estrógenos podría modular de forma indirecta el riesgo trombótico.

El puntaje elevado probablemente refleja un artefacto de la topología de la red entre nodos relacionados con trombofilia, y no una relación biológica demostrada. Esta predicción no debe interpretarse como evidencia de eficacia.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

Según los datos locales, el medicamento figura como comercializado. Los textos de indicación aprobada no están registrados en los datos locales.

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 4400501C | AROMASIL 25 mg COMPRIMIDOS RECUBIERTOS | COMPRIMIDO RECUBIERTO | Pfizer S.L. | Comercializada |
| 73273 | EXEMESTANO KERN PHARMA 25 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Kern Pharma S.L. | Comercializada |
| LT-1-2000-1224-001 | AROMASIL 25 MG COMPRIMIDOS RECUBIERTOS | COMPRIMIDO RECUBIERTO | Pfizer Europe Ma Eeig | Comercializada |
| 63029 | AROMASIL 25 mg COMPRIMIDOS RECUBIERTOS | COMPRIMIDO RECUBIERTO | Pfizer S.L. | Comercializada |
| 180322053786 | AROMASIL 25 MG COMPRIMIDOS RECUBIERTOS | COMPRIMIDO RECUBIERTO | Pfizer Hellas S.A. | Comercializada |
| 73748 | EXEMESTANO NORMON 25 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Normon S.A. | Comercializada |
| 74307 | GEPEX 25 mg COMPRIMIDOS RECUBIERTOS EFG | COMPRIMIDO RECUBIERTO | Gp Pharm S.A. | Comercializada |
| 76699 | EXEMESTANO CINFA 25 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Cinfa S.A. | Comercializada |
| 14189-08-01-09-2009IP | AROMASIL 25 MG COMPRIMIDOS RECUBIERTOS | COMPRIMIDO RECUBIERTO | Pfizer Hellas S.A. | Comercializada |
| 73240 | EXEMESTANO STADA 25 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorio Stada S.L. | Comercializada |

Se muestran 10 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Terapia hormonal (inhibidor de la aromatasa); no es un citotóxico convencional |
| Riesgo de Mielosupresión | Consultar las advertencias y precauciones del prospecto |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Consultar las advertencias y precauciones del prospecto |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

Como contexto adicional, el análisis de la predicción señala que exemestano tiene una advertencia de eventos tromboembólicos, lo que hace que una indicación relacionada con trombosis o coagulación sea direccionalmente poco plausible y suponga una preocupación de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el puntaje del modelo (0,9983), sin ensayos clínicos ni literatura que estudien directamente esta enfermedad, y no existe un vínculo mecanístico plausible. Además, la advertencia tromboembólica del fármaco supone una preocupación de seguridad.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (MOA) del fármaco
- Evidencia mecanística nueva que relacione la inhibición de la aromatasa con la función de la antitrombina
- Estudios preclínicos o clínicos que evalúen directamente esta enfermedad
- Revisión de las advertencias y contraindicaciones del prospecto de la AEMPS

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Aromasin (exemestane) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cf066b7a-032a-416c-8d40-15ba581423e3) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Aromasin (exemestane) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cf066b7a-032a-416c-8d40-15ba581423e3) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

