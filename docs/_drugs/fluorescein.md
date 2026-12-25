---
layout: default
title: Fluorescein
parent: Solo predicción del modelo (L5)
nav_order: 343
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Fluorescein: nueva indicación predicha, Angina de Prinzmetal (nivel de evidencia L5). Indicación original: No disponible en los datos de las autorizaciones (uso diagnóstico oft…"
monitor_inn: "fluorescein"
predicted_indications: ["Prinzmetal angina", "antithrombin deficiency type 2", "rheumatoid arthritis", "factor 5 excess with spontaneous thrombosis", "hemoglobinopathy", "heparin cofactor 2 deficiency", "thrombophilia", "hyperthyroidism", "partial deletion of the short arm of chromosome 16", "beta-thalassemia with other manifestations"]
---

# Fluorescein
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

## Fluoresceína: De Agente Diagnóstico a Angina de Prinzmetal
{: .text-alpha }

## Resumen en Una Frase

La fluoresceína es un colorante fluorescente utilizado como agente diagnóstico en oftalmología (angiografía y tinción de la superficie ocular).
El modelo TxGNN predice que podría ser efectiva para **angina de Prinzmetal**,
pero **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata de una predicción puramente computacional.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los datos de las autorizaciones (uso diagnóstico oftalmológico según las formas farmacéuticas: solución inyectable y colirios) |
| Nueva Indicación Predicha | Angina de Prinzmetal |
| Puntaje de Predicción TxGNN | 0.9981 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 4; autorizadas no comercializadas: 1; revocadas o suspendidas: 1) |
| Número de Autorizaciones | 4 (comercializadas: 2) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Fluorescein (traducción no oficial): «La fluoresceína sódica responde a la radiación electromagnética y a la luz de longitudes de onda de 465 a 490 nm y emite fluorescencia, es decir, emite luz de longitudes de onda de 520 a 530 nm. Así, el hidrocarburo es excitado por la luz azul y emite una luz que se percibe de color verde amarillento.» Texto original en inglés: "Fluorescein sodium responds to electromagnetic radiation and light between the wavelengths of 465 to 490 nm and fluoresces, i.e., emits light at wavelengths of 520 to 530 nm. Thus, the hydrocarbon is excited by blue light and emits light that appears yellowish green." ([DailyMed: Ak-Fluor (fluorescein) prescribing information, Long Grove Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=73511e79-c050-4dc0-aa2f-a79ed320b5b0), versión del 2026-02-26; consultado el 2026-11-19). Según la información conocida, la fluoresceína es un colorante diagnóstico que se emplea en angiografía de retina y en la tinción de la superficie ocular, y no tiene una acción terapéutica establecida.

El análisis de los datos compilados no identifica ningún vínculo mecanístico entre la fluoresceína y la angina de Prinzmetal. La fluoresceína no tiene actividad vasodilatadora ni antivasoespástica conocida. El alto puntaje de TxGNN (0.9981) proviene del modelo TxGNN (deep learning) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica; no hay ensayos ni literatura que lo respalden.

Por tanto, esta predicción debe considerarse con mucha cautela: no hay una base farmacológica que justifique su reposicionamiento. Las otras nueve indicaciones predichas (deficiencias de antitrombina y del cofactor II de la heparina, artritis reumatoide, hemoglobinopatía, trombofilia, hipertiroidismo, entre otras) tampoco cuentan con vínculo terapéutico plausible. En los casos con literatura asociada, la fluoresceína aparece solo como herramienta diagnóstica (angiografía o tinción ocular).

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para la angina de Prinzmetal.

---

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 65458 | FLUORESCEINA OCULOS 10% SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Serb Sa | Comercializada |
| 82030 | MINIMS FLUORESCEINA SODICA 20 MG/ML COLIRIO EN SOLUCION | COLIRIO EN SOLUCIÓN | Bausch + Lomb Ireland Limited | Comercializada |
| 89809 | MINIMS LIDOCAINA/FLUORESCEINA 40 MG/ML + 2,5 MG/ML COLIRIO EN SOLUCION EN ENVASE UNIDOSIS | COLIRIO EN SOLUCIÓN EN ENVASE UNIDOSIS | Bausch + Lomb Ireland Limited | Autorizada, no comercializada |
| 59104 | COLIROFTA FLUOTEST 2,5 MG/ML + 4 MG/ML COLIRIO EN SOLUCIÓN | COLIRIO EN SOLUCIÓN | Alcon Healthcare S.A. | Revocada |

Se muestran las 4 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

---

<!-- review:begin es-lsmpc-20261225-fluorescein-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de FLUORESCEINA OCULOS 10% SOLUCION INYECTABLE (número de registro 65458), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Angiografía por fluorescencia del fondo de ojo y de la vascularización del iris en adultos. Este medicamento es únicamente para uso diagnóstico.

Fuente: [FLUORESCEINA OCULOS 10% SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/65458/FT_65458.html), sección 4.1 Indicaciones terapéuticas; número de registro 65458; ficha técnica actualizada: 2024-09-30; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-fluorescein-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo (nivel L5), sin ensayos clínicos, sin literatura y sin vínculo mecanístico plausible. La fluoresceína es un agente diagnóstico sin actividad vasodilatadora conocida.

**Para avanzar se necesita:**
- Datos del mecanismo de acción que sustenten una posible actividad en vasoespasmo coronario
- Estudios preclínicos que justifiquen la hipótesis
- Información de seguridad del prospecto de la AEMPS (advertencias y contraindicaciones), imprescindible antes de cualquier evaluación de seguridad
- Texto de las indicaciones aprobadas en las autorizaciones españolas
- Evaluación de compatibilidad de vías de administración (la fluoresceína se presenta como inyectable y colirio)

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Ak-Fluor (fluorescein) prescribing information, Long Grove Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=73511e79-c050-4dc0-aa2f-a79ed320b5b0) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de FLUORESCEINA OCULOS 10% SOLUCION INYECTABLE | Sección con fuente añadida | [FLUORESCEINA OCULOS 10% SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/65458/FT_65458.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

