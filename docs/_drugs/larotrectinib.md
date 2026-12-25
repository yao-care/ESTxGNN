---
layout: default
title: Larotrectinib
parent: Solo predicción del modelo (L5)
nav_order: 454
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
description: "Larotrectinib: nueva indicación predicha, Neoplasia endocrina múltiple (nivel de evidencia L5). Indicación original: No disponible en los textos de autorización compilados (el fármaco es…"
monitor_inn: "LAROTRECTINIB"
predicted_indications: ["multiple endocrine neoplasia", "HER2 positive breast carcinoma"]
---

# Larotrectinib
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

## Larotrectinib: De Tumores Sólidos con Fusión NTRK a Neoplasia Endocrina Múltiple
{: .text-alpha }

## Resumen en Una Frase

Larotrectinib es un inhibidor selectivo de los receptores TRK (TRKA/B/C), comercializado en España como VITRAKVI para tumores sólidos con fusión del gen NTRK. El modelo TxGNN predice que podría ser efectivo para **neoplasia endocrina múltiple**, pero la evidencia es muy limitada: **1 ensayo clínico** de apoyo indirecto y **2 publicaciones** que no evalúan directamente esta indicación.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los textos de autorización compilados (el fármaco está autorizado como inhibidor de TRK para tumores sólidos con fusión NTRK) |
| Nueva Indicación Predicha | Neoplasia endocrina múltiple |
| Puntaje de Predicción TxGNN | 0,9924 |
| Nivel de Evidencia | L5 (según la clasificación de los datos compilados; en la práctica, evidencia indirecta y débil) |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 3 de 4; revocadas o suspendidas: 1) |
| Número de Autorizaciones | 4 (comercializadas: 3) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Los datos compilados no incluyen el mecanismo de acción detallado. Según la información conocida, larotrectinib es un inhibidor pan-TRK altamente selectivo (TRKA, TRKB y TRKC), autorizado de forma agnóstica al tumor para cánceres sólidos con fusión NTRK.

La neoplasia endocrina múltiple (en particular la MEN2) está causada por mutaciones germinales activadoras de **RET**, una quinasa distinta de TRK. Larotrectinib no tiene actividad relevante sobre RET, por lo que no existe un vínculo mecanístico directo. Solo podría haberlo en los poco frecuentes tumores con fusión NTRK que aparecen en tejidos relacionados (por ejemplo, tiroides).

El puntaje alto del modelo TxGNN (aprendizaje profundo) (0,9924) proviene del modelo y puede reflejar similitudes que este aprendió entre enfermedades relacionadas, no evidencia biológica ni una relación validada entre fármaco y diana. La literatura disponible lo confirma: un trabajo trata la resistencia a inhibidores selectivos de RET y la otra es una revisión general sobre inhibidores de quinasas en cáncer de tiroides. Esta predicción debe considerarse una pregunta de investigación, no una hipótesis respaldada.

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT02465060](https://clinicaltrials.gov/study/NCT02465060) | Fase 2 | Activo, sin reclutamiento | 6452 | NCI-MATCH: ensayo "basket" de oncología de precisión con tratamiento dirigido por pruebas genéticas en tumores sólidos, linfomas y mieloma refractarios. No presenta datos de eficacia específicos para neoplasia endocrina múltiple; apoyo solo indirecto. |

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [31322645](https://pubmed.ncbi.nlm.nih.gov/31322645/) | 2019 | Revisión | Endocrine Reviews | Terapia dirigida con inhibidores de quinasas en cáncer de tiroides avanzado; incluye indicaciones específicas por mutación, sin evidencia directa sobre larotrectinib en neoplasia endocrina múltiple. |
| [38438731](https://pubmed.ncbi.nlm.nih.gov/38438731/) | 2024 | Estudio preclínico/mecanístico | NPJ Precision Oncology | Mecanismos de resistencia a inhibidores selectivos de RET (selpercatinib) en un paciente con carcinoma medular de tiroides; no involucra larotrectinib. |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1191385004 | VITRAKVI 20 MG/ML SOLUCION ORAL, 2 frascos de 50 ml | SOLUCIÓN ORAL | Bayer Ag | Comercializada |
| 1191385001 | VITRAKVI 25 MG CAPSULAS DURAS | CÁPSULA DURA | Bayer Ag | Comercializada |
| 1191385002 | VITRAKVI 100 MG CAPSULAS DURAS | CÁPSULA DURA | Bayer Ag | Comercializada |
| 1191385003 | VITRAKVI 20 MG/ML SOLUCION ORAL, 1 frasco de 100 ml | SOLUCIÓN ORAL | Bayer Ag | Revocada |

Se muestran las 4 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-larotrectinib-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de VITRAKVI 25 MG CAPSULAS DURAS (número de registro 1191385001), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> VITRAKVI en monoterapia está indicado para el tratamiento de pacientes adultos y pediátricos con tumores sólidos que presentan una fusión del gen del receptor de tirosina quinasa neurotrófico (Neurotrophic Tyrosine Receptor Kinase \[NTRK\]),
> - con una enfermedad localmente avanzada, metastática o cuya resección quirúrgica probablemente genere una elevada morbilidad, y

Fuente: [VITRAKVI 25 MG CAPSULAS DURAS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1191385001/FT_1191385001.html), sección 4.1 Indicaciones terapéuticas; número de registro 1191385001; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-larotrectinib-1 -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Terapia dirigida (inhibidor de quinasas TRK) |
| Riesgo de Mielosupresión | Consultar las advertencias y precauciones del prospecto |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Consultar el prospecto (en general, hemograma y función hepática y renal) |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 100 interacciones en total; entre las 20 detalladas, la mayoría son de nivel moderado.
  - **Mayor**: claritromicina.
  - **Moderado**: hidrocortisona, dexametasona, betametasona, triamcinolona, budesonida, pioglitazona, aprepitant, omeprazol, cimetidina, saxagliptina, dolasetrón, dronabinol, eliglustat, naldemedina, naltrexona, cisaprida y clotrimazol.
  - **Menor**: naloxegol.

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No hay un vínculo mecanístico directo entre la inhibición de TRK y la neoplasia endocrina múltiple (impulsada por RET). El único ensayo es un estudio "basket" genérico y la literatura no evalúa larotrectinib en esta indicación. El puntaje alto de TxGNN parece reflejar proximidad en la red y no una relación biológica validada.

**Para avanzar se necesita:**
- Datos del mecanismo de acción y de las indicaciones autorizadas por la AEMPS.
- Advertencias y contraindicaciones del prospecto de la AEMPS (bloqueante para el cribado de seguridad).
- Identificar si existen pacientes con neoplasias endocrinas y fusión NTRK confirmada, que sería el único escenario plausible.
- Evidencia clínica específica (series de casos o resultados por cohorte de NCI-MATCH) en tumores endocrinos con fusión NTRK.
- Revisión de las interacciones, en especial con inhibidores potentes de CYP3A4 como la claritromicina.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de VITRAKVI 25 MG CAPSULAS DURAS | Sección con fuente añadida | [VITRAKVI 25 MG CAPSULAS DURAS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1191385001/FT_1191385001.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

