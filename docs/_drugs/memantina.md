---
layout: default
title: Memantina
parent: Solo predicción del modelo (L5)
nav_order: 671
evidence_level: L5
indication_count: 4
drugbank_id: DB01043
monitor_inn: "Memantine"
predicted_indications: ["pulmonary hypertension", "migraine disorder", "kyphoscoliotic heart disease", "migraine with brainstem aura"]
last_modified_at: 2026-12-25
description: "Memantina: nueva indicación predicha, hipertensión pulmonar (pulmonary hypertension) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: al menos 20"
---

# Memantina
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **4** 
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

## Memantina: hipertensión pulmonar (pulmonary hypertension)
{: .text-alpha }

## Resumen en Una Frase

Memantina es un antagonista del receptor NMDA con múltiples autorizaciones en España.
El modelo TxGNN predice que podría ser efectivo para **hipertensión pulmonar (pulmonary hypertension)**, pero actualmente **no hay ensayos clínicos** y las **2 publicaciones** recuperadas no estudian directamente esta enfermedad con memantina, por lo que la predicción se apoya solo en el modelo computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | hipertensión pulmonar (pulmonary hypertension) |
| Puntaje de Predicción TxGNN | 0.9954 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 13; autorizadas no comercializadas: 3; revocadas o suspendidas: 4) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Memantina (traducción no oficial): «Se ha planteado la hipótesis de que la activación persistente de los receptores de N-metil-D-aspartato (NMDA) del sistema nervioso central por el aminoácido excitador glutamato contribuye a la sintomatología de la enfermedad de Alzheimer. Se postula que la memantina ejerce su efecto terapéutico mediante su acción como antagonista no competitivo (de canal abierto) de los receptores NMDA, de afinidad baja a moderada, que se une preferentemente a los canales catiónicos operados por receptores NMDA.» Texto original en inglés: "Persistent activation of central nervous system N-methyl-D-aspartate (NMDA) receptors by the excitatory amino acid glutamate has been hypothesized to contribute to the symptomatology of Alzheimer’s disease. Memantine is postulated to exert its therapeutic effect through its action as a low to moderate affinity uncompetitive (open-channel) NMDA receptor antagonist which binds preferentially to the NMDA receptor-operated cation channels." ([DailyMed: memantine hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0e6977ef-6a0a-4bd9-b500-6ceb15abbd5e), versión del 2026-11-20; consultado el 2026-12-21). Por conocimiento general, memantina es un antagonista del receptor NMDA de glutamato.

Un estudio preclínico recuperado menciona que el eje glutamato/NMDAR se ha vinculado con lesión pulmonar aguda, hipertensión arterial pulmonar y diabetes. Es una mención contextual dentro de un trabajo sobre sensibilidad a la insulina y metabolismo lipídico, no una prueba de que memantina sea útil en hipertensión pulmonar.

Por tanto, la relación mecanicista es solo plausible en teoría. Ningún dato aportado conecta directamente memantina con esta enfermedad; se trata de una predicción computacional.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [33500723](https://pubmed.ncbi.nlm.nih.gov/33500723/) | 2021 | Investigación preclínica/básica | Theranostics | La activación del receptor NMDA regula la sensibilidad a la insulina y el metabolismo lipídico; menciona de forma general el eje glutamato/NMDAR en la hipertensión arterial pulmonar. No evalúa memantina en esta enfermedad. |
| [41739394](https://pubmed.ncbi.nlm.nih.gov/41739394/) | 2026 | Fase 1 de farmacocinética y seguridad | Clinical Drug Investigation | Estudio en voluntarios sanos chinos de MN-08, un derivado nitrato de memantina en desarrollo para hipertensión arterial pulmonar. Es un compuesto distinto de memantina. |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 89400 | MEMANTINA FLAS COMBIX 20 MG COMPRIMIDOS BUCODISPERSABLE EFG | COMPRIMIDO BUCODISPERSABLE | Laboratorios Combix S.L.U. | Comercializada |
| 89161 | MEMANTINA FLAS NORMON 20 MG COMPRIMIDOS BUCODISPERSABLES EFG | COMPRIMIDO BUCODISPERSABLE | Laboratorios Normon S.A. | Comercializada |
| 77748 | MEMANTINA MABO 10 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Mabo Farma S.A. | Comercializada |
| 79080 | NABILA 20 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Exeltis Healthcare S.L. | Comercializada |
| 77446 | MEMANTINA KERN PHARMA 10 MG COMPRIMIDOS EFG | COMPRIMIDO | Kern Pharma S.L. | Comercializada |
| 83051 | NABILA 10 MG/ML SOLUCION ORAL EFG | SOLUCIÓN ORAL | Exeltis Healthcare S.L. | Comercializada |
| 77553 | MEMANTINA KERN PHARMA 10 MG/ML SOLUCION ORAL EFG | SOLUCIÓN ORAL | Kern Pharma S.L. | Comercializada |
| 78352 | MEMANTINA PHARMA COMBIX 20 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Combix S.L.U. | Comercializada |
| 77950 | MEMANTINA SANDOZ 20 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Sandoz Farmaceutica S.A. | Comercializada |
| 02219027IP3 | EBIXA 20 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | H. Lundbeck A/S | Comercializada |

Se muestran 10 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

La lista de autorizaciones puede ser parcial: hay al menos 20 autorizaciones, de las cuales 13 están vigentes.

<!-- review:begin es-lsmpc-20261225-memantina-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de MEMANTINA KERN PHARMA 10 MG/ML SOLUCION ORAL EFG (número de registro 77553), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento de pacientes con enfermedad de Alzheimer de moderada a grave.

Fuente: [MEMANTINA KERN PHARMA 10 MG/ML SOLUCION ORAL EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/77553/FT_77553.html), sección 4.1 Indicaciones terapéuticas; número de registro 77553; ficha técnica actualizada: 2026-06-18; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-memantina-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción es solo computacional (nivel L5): no hay ensayos clínicos y ninguna publicación estudia directamente memantina en hipertensión pulmonar. El estudio de MN-08 se refiere a otro compuesto y no puede extrapolarse.

**Para avanzar se necesita:**
- Datos del mecanismo de acción de memantina y su posible relación con la vasculatura pulmonar
- Estudios preclínicos de memantina en modelos de hipertensión pulmonar
- Datos de seguridad del prospecto de la AEMPS (advertencias y contraindicaciones)
- Revisión de los resultados de desarrollo de MN-08 como señal indirecta, sin asumir equivalencia con memantina

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: memantine hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0e6977ef-6a0a-4bd9-b500-6ceb15abbd5e) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: memantine hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0e6977ef-6a0a-4bd9-b500-6ceb15abbd5e) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de MEMANTINA KERN PHARMA 10 MG/ML SOLUCION ORAL EFG | Sección con fuente añadida | [MEMANTINA KERN PHARMA 10 MG/ML SOLUCION ORAL EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/77553/FT_77553.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

