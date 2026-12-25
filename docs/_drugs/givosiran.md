---
layout: default
title: Givosiran
parent: Solo predicción del modelo (L5)
nav_order: 376
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "GIVOSIRAN"
predicted_indications: ["hepatopulmonary syndrome", "early-onset familial noncirrhotic portal hypertension", "hepatoportal sclerosis", "primitive portal vein thrombosis", "idiopathic copper-associated cirrhosis", "chronic hepatitis C virus infection", "glycogen storage disease due to hepatic glycogen synthase deficiency", "chronic hepatitis B virus infection", "disorder of phenylalanine metabolism"]
description: "Givosiran: nueva indicación predicha, Hepatopulmonary syndrome (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 1 (comercializadas: 1)"
---

# Givosiran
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

## Givosiran: Hepatopulmonary syndrome
{: .text-alpha }

## Resumen en Una Frase

Givosiran es un ARN interferente pequeño (siRNA) conjugado con GalNAc, originalmente utilizado para el tratamiento de la porfiria hepática.
El modelo TxGNN predice que podría ser efectivo para **síndrome hepatopulmonar**, pero **no existe ningún ensayo clínico ni publicación** que respalde esta dirección; se trata de una predicción puramente computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Hepatopulmonary syndrome |
| Puntaje de Predicción TxGNN | 1.0000 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Givosiran (traducción no oficial): «El givosirán es un ARN pequeño de interferencia bicatenario que provoca la degradación del ARNm de la aminolevulinato sintasa 1 ( ALAS1 ) en los hepatocitos mediante interferencia de ARN, lo que reduce los niveles elevados de ARNm de ALAS1 hepático. Esto conduce a una reducción de los niveles circulantes de los intermediarios neurotóxicos ácido aminolevulínico (ALA) y porfobilinógeno (PBG), factores asociados a las crisis y a otras manifestaciones de la enfermedad de la PHA.» Texto original en inglés: "Givosiran is a double-stranded small interfering RNA that causes degradation of aminolevulinate synthase 1 ( ALAS1 ) mRNA in hepatocytes through RNA interference, reducing the elevated levels of liver ALAS1 mRNA. This leads to reduced circulating levels of neurotoxic intermediates aminolevulinic acid (ALA) and porphobilinogen (PBG), factors associated with attacks and other disease manifestations of AHP." ([DailyMed: Givlaari (givosiran sodium) prescribing information, Alnylam Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=167e663c-11e1-497b-a3fc-951d65d58eaa), versión del 2025-09-10; consultado el 2026-11-19). Según la información conocida, givosiran es un siRNA conjugado con GalNAc que se dirige al hígado y silencia el ARNm de la ALAS1 hepática, reduciendo los precursores neurotóxicos ALA y PBG. Su eficacia en la porfiria hepática aguda ha sido comprobada en el ensayo de Fase 3 ENVISION.

El síndrome hepatopulmonar se debe a una dilatación vascular intrapulmonar asociada a enfermedad hepática. No se identifica un vínculo mecanístico entre la supresión de ALAS1 y esta patología. Lo más probable es que el puntaje elevado (1.0000) provenga del modelo TxGNN (aprendizaje profundo) y refleje similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica.

Por tanto, esta predicción debe considerarse con mucha cautela: carece de sustento mecanístico y de evidencia clínica o bibliográfica. Las otras predicciones de mayor puntaje (hipertensión portal familiar no cirrótica, esclerosis hepatoportal, trombosis portal primitiva, cirrosis asociada al cobre) presentan la misma limitación.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para el síndrome hepatopulmonar.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1201428001 | GIVLAARI 189 MG/ML SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Alnylam Netherlands B.V. | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-givosiran-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de GIVLAARI 189 MG/ML SOLUCION INYECTABLE (número de registro 1201428001), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Givlaari está indicado para el tratamiento de la porfiria hepática aguda (PHA) en adultos y adolescentes a partir de 12 años.

Fuente: [GIVLAARI 189 MG/ML SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1201428001/FT_1201428001.html), sección 4.1 Indicaciones terapéuticas; número de registro 1201428001; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-givosiran-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 87 interacciones registradas. Entre las mostradas, la de nivel **Mayor** es con **eliglustat**; el resto son de nivel **Moderado**, por ejemplo: anfotericina B (y sus formulaciones lipídicas), aminoglucósidos (kanamicina, neomicina, estreptomicina), vancomicina, mesalazina, sulfasalazina, balsalazida, olsalazina, alosetrón, naltrexona, metoclopramida, exenatida, fenfluramina, dexfenfluramina y cafeína.

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para síndrome hepatopulmonar es solo computacional (nivel L5), sin ensayos, sin literatura y sin vínculo mecanístico plausible con la supresión de ALAS1.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (MOA) y del prospecto de la AEMPS (advertencias y contraindicaciones), que siguen pendientes
- Una hipótesis fisiopatológica que conecte el metabolismo del hemo con la dilatación vascular intrapulmonar, apoyada en estudios preclínicos
- Valorar priorizar la indicación de porfiria por deficiencia de ALA deshidratasa, que tiene mayor respaldo mecanístico y bibliográfico, y aclarar la discordancia entre los casos publicados (genotipo y contribución eritroide a la producción de ALA)
- Revisión del perfil de interacciones, en especial con eliglustat

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Givlaari (givosiran sodium) prescribing information, Alnylam Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=167e663c-11e1-497b-a3fc-951d65d58eaa) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de GIVLAARI 189 MG/ML SOLUCION INYECTABLE | Sección con fuente añadida | [GIVLAARI 189 MG/ML SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1201428001/FT_1201428001.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

