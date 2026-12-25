---
layout: default
title: Clofarabine
parent: Evidencia alta (L1-L2)
nav_order: 194
evidence_level: L1
indication_count: 8
last_modified_at: 2026-12-25
description: "Clofarabine: nueva indicación predicha, Leucemia mieloide (nivel de evidencia L1). Indicación original: Leucemia linfoblástica aguda (según la base de conocimiento del modelo"
monitor_inn: "Clofarabine"
predicted_indications: ["myeloid leukemia", "ganglioneuroblastoma (disease)", "neuroblastoma", "vertebral anomalies and variable endocrine and T-cell dysfunction", "retroperitoneal neoplasm", "blast phase chronic myelogenous leukemia, BCR-ABL1 positive", "chronic lymphocytic leukemia/small lymphocytic lymphoma with immunoglobulin heavy chain variable-region gene somatic hypermutation", "pregerminal center chronic lymphocytic leukemia/small lymphocytic lymphoma"]
---

# Clofarabine
{: .fs-9 }

Nivel de evidencia: **L1** | Indicaciones predichas: **8** 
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

## Clofarabina: De Leucemia Linfoblástica Aguda a Leucemia Mieloide
{: .text-alpha }

## Resumen en Una Frase

Clofarabina es un análogo de nucleósido de purina, utilizado originalmente para el tratamiento de la leucemia linfoblástica aguda (LLA) refractaria o en recaída.
El modelo TxGNN predice que podría ser efectivo para **leucemia mieloide**, con **41 ensayos clínicos** y **18 publicaciones** que actualmente respaldan esta dirección.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Leucemia linfoblástica aguda (según la base de conocimiento del modelo; los textos de indicación de las autorizaciones españolas no están disponibles) |
| Nueva Indicación Predicha | Leucemia mieloide |
| Puntaje de Predicción TxGNN | 0.9988 |
| Nivel de Evidencia | L1 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 10; autorizadas no comercializadas: 2; revocadas o suspendidas: 7) |
| Número de Autorizaciones | 10 (comercializadas: 1) |
| Decisión Recomendada | Proceed with Guardrails |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Clofarabine (traducción no oficial): «La clofarabina se metaboliza secuencialmente a nivel intracelular al metabolito 5’-monofosfato por la desoxicitidina cinasa y por las mono- y difosfocinasas al metabolito activo 5’-trifosfato. La clofarabina tiene una afinidad por la enzima fosforilante activadora, la desoxicitidina cinasa, igual o superior a la del sustrato natural, la desoxicitidina.» Texto original en inglés: "Clofarabine is sequentially metabolized intracellularly to the 5’-monophosphate metabolite by deoxycytidine kinase and mono- and di-phospho-kinases to the active 5’-triphosphate metabolite. Clofarabine has affinity for the activating phosphorylating enzyme, deoxycytidine kinase, equal to or greater than that of the natural substrate, deoxycytidine." ([DailyMed: clofarabine prescribing information, Novadoz Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=26b2de66-6518-49ab-820e-492454cbc873), versión del 2026-08-24; consultado el 2026-11-19). Según la información conocida, clofarabina es un análogo de nucleósido de purina de segunda generación que inhibe la ribonucleótido reductasa (subunidades RRM1 y RRM2, confirmadas entre sus dianas farmacológicas) y la ADN polimerasa, y además induce apoptosis por vía mitocondrial. Esto reduce los desoxinucleótidos disponibles para la replicación del ADN.

Estos mecanismos actúan sobre blastos leucémicos en proliferación independientemente de su linaje. Por ello, resulta plausible que el fármaco, ya comprobado en la LLA, también sea activo en enfermedad mieloide. De hecho, la literatura describe actividad como agente único en leucemias agudas y su uso en leucemia mieloide aguda (LMA) en adultos, aunque fuera de su indicación aprobada. Este vínculo se apoya en el conocimiento general de la clase farmacológica y no en datos de mecanismo específicos del paquete de datos.

---

## Evidencia de Ensayos Clínicos

Se muestran los ensayos más relevantes (de un total de 41 registrados para esta indicación):

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT02085408](https://clinicaltrials.gov/study/NCT02085408) | Fase 3 | Completado | 727 | Clofarabina como inducción y postremisión frente a daunorrubicina + citarabina en LMA de adultos mayores (≥60 años), seguida de decitabina o observación |
| [NCT00317642](https://clinicaltrials.gov/study/NCT00317642) | Fase 3 | Completado | 326 | Estudio doble ciego: clofarabina + citarabina frente a citarabina sola en LMA en recaída o refractaria (≥55 años) |
| [NCT00454480](https://clinicaltrials.gov/study/NCT00454480) | Fase 2/3 | Completado | 2000 | Programa de desarrollo de tratamiento en adultos mayores con LMA y SMD de alto riesgo |
| [NCT01295307](https://clinicaltrials.gov/study/NCT01295307) | Fase 2 | Completado | 86 | Clofarabina como terapia de rescate en LMA en recaída o refractaria |
| [NCT01193400](https://clinicaltrials.gov/study/NCT01193400) | Fase 2 | Terminado | 75 | Inducción y consolidación con clofarabina + citarabina a dosis bajas en LMA ≥60 años; la terminación temprana limita la interpretación |
| [NCT00469014](https://clinicaltrials.gov/study/NCT00469014) | Fase 2 | Completado | 72 | Busulfán-fludarabina-clofarabina con trasplante alogénico en LMA refractaria avanzada, SMD y LMC |
| [NCT00067028](https://clinicaltrials.gov/study/NCT00067028) | Fase 2 | Completado | 116 | Clofarabina con Ara-C, con idarrubicina o ambas, en LMA en primera recaída o refractaria |
| [NCT00044889](https://clinicaltrials.gov/study/NCT00044889) | Fase 2 | Completado | 40 | Estudio de un solo brazo de clofarabina en LMA refractaria o en recaída en adultos |
| [NCT01643668](https://clinicaltrials.gov/study/NCT01643668) | Fase 2 | Completado | 34 | Acondicionamiento de intensidad reducida con busulfán/clofarabina antes del trasplante alogénico; un solo brazo |
| [NCT01629082](https://clinicaltrials.gov/study/NCT01629082) | Fase 1 | Completado | 4 | Clofarabina seguida de lenalidomida en SMD de alto riesgo y LMA; muestra demasiado pequeña para concluir |

---

## Evidencia de Literatura

Se muestran las publicaciones más relevantes (de un total de 18 disponibles):

<!-- review:begin es-lic-20261105-clofarabine-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Hay 10 autorizaciones vigentes en total (todas de principio activo único, ninguna cancelada); se listan las 5 primeras." Eliminado: afirmaba que el medicamento no está autorizado o comercializado en España, o que sus autorizaciones están revocadas o suspendidas, lo que no coincide con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-clofarabine-1 -->

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [22957815](https://pubmed.ncbi.nlm.nih.gov/22957815/) | 2013 | Revisión | Leukemia & Lymphoma | Papel de clofarabina en LMA; inhibe la ribonucleótido reductasa y la ADN polimerasa, con mayor resistencia a la desaminación que sus precursores |
| [25457773](https://pubmed.ncbi.nlm.nih.gov/25457773/) | 2015 | Revisión | Critical Reviews in Oncology/Hematology | Papel de clofarabina en adultos con LMA, en monoterapia y en protocolos de primera y segunda línea |
| [19852733](https://pubmed.ncbi.nlm.nih.gov/19852733/) | 2009 | Revisión | Future Oncology | Actividad significativa en LMA del adulto, comparable a los antileucémicos estándar |
| [22170975](https://pubmed.ncbi.nlm.nih.gov/22170975/) | 2012 | Revisión | Annals of Pharmacotherapy | Eficacia y tolerabilidad en LMA de nuevo diagnóstico en adultos mayores |
| [36336258](https://pubmed.ncbi.nlm.nih.gov/36336258/) | 2023 | Estudio clínico | Transplantation and Cellular Therapy | Acondicionamiento mieloablativo con clofarabina y busulfán en neoplasias mieloides activas |
| [16316309](https://pubmed.ncbi.nlm.nih.gov/16316309/) | 2005 | Revisión | Expert Opinion on Pharmacotherapy | Actividad como agente único en leucemias agudas (LMA y LLA) |
| [17852710](https://pubmed.ncbi.nlm.nih.gov/17852710/) | 2007 | Revisión | Leukemia & Lymphoma | Tres mecanismos: inhibición de la ribonucleótido reductasa, incorporación al ADN e inducción de apoptosis; sinergia prevista con otros agentes |
| [19463072](https://pubmed.ncbi.nlm.nih.gov/19463072/) | 2009 | Revisión | Expert Opinion on Pharmacotherapy | Actividad en LLA, LMA y SMD, tanto en monoterapia como en combinación |
| [24081220](https://pubmed.ncbi.nlm.nih.gov/24081220/) | 2014 | Reporte de caso | J Oncol Pharm Pract | Toxicidad renal asociada a clofarabina en un paciente con LMA refractaria |
| [21591997](https://pubmed.ncbi.nlm.nih.gov/21591997/) | 2011 | Revisión | Expert Opin Investig Drugs | Uso en SMD; a dosis bajas podría afectar la metilación del ADN |

---

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 82208 | CLOFARABINA TEVA 1 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Teva Pharma S.L.U. | Comercializada |
| 06334002 | EVOLTRA 1 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Sanofi B.V. | Autorizada, no comercializada |
| 06334005 | EVOLTRA 1 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Sanofi B.V. | Autorizada, no comercializada |
| 83299 | CLOFARABINA ZENTIVA 1 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Zentiva K.S. | Suspendida |
| 86158 | CLOFARABINA AUROVITAS 1 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Aurovitas Spain, S.A.U. | Revocada |
| 82636 | CLOFARABINA BIOORGANICS 1 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Bioorganics B.V. | Revocada |
| 82174 | CLOFARABINA ARISTO 1 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Aristo Pharma Iberia S.L. | Revocada |
| 1191396001 | IVOZALL 1 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Orphelia Pharma | Revocada |
| 84707 | CLOFARABINA KOANAA 1 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Koanaa Healthcare Gmbh | Revocada |
| 84596 | CLOFARABINA ACCORD 1 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Accord Healthcare S.L.U. | Revocada |

Se muestran las 10 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

---

<!-- review:begin es-lsmpc-20261225-clofarabine-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de CLOFARABINA TEVA 1 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION EFG (número de registro 82208), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento de la leucemia linfoblástica aguda (LLA) en pacientes pediátricos que han presentado una recidiva o son refractarios al tratamiento tras haber recibido un mínimo de dos regímenes de tratamiento previos y para los que no existe ninguna otra opción terapéutica con la que se prevea una respuesta duradera. La seguridad y eficacia del fármaco se han evaluado en estudios con pacientes ≤ 21 años de edad en el momento del diagnóstico inicial (ver sección 5.1).

Fuente: [CLOFARABINA TEVA 1 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/82208/FT_82208.html), sección 4.1 Indicaciones terapéuticas; número de registro 82208; ficha técnica actualizada: 2026-10-07; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-clofarabine-1 -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Citotóxico convencional (análogo de nucleósido de purina, antimetabolito) |
| Riesgo de Mielosupresión | Alto: las contraindicaciones del grafo de conocimiento incluyen neutropenia, trombocitopenia, anemia y agranulocitosis, y los ensayos con clofarabina reportan toxicidad hematológica significativa |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Hemograma con diferencial, función hepática y renal (hay reportes de toxicidad renal y asociación con hepatopatía y hiperbilirrubinemia), presión arterial y signos de síndrome de fuga capilar |
| Protección en Manejo | Debe seguir las regulaciones de manejo de fármacos citotóxicos |

---

## Consideraciones de Seguridad

- **Contraindicaciones o condiciones de riesgo (según el grafo de conocimiento, no según el prospecto):** enfermedad hepática, enfermedad de la vesícula biliar, trombocitopenia, neutropenia, agranulocitosis, anemia (incluida la macrocítica), trastornos hipotensivos, hiperbilirrubinemia (incluidos síndrome de Gilbert y formas hereditarias), insuficiencia renal, uremia, síndrome de fuga capilar, infecciones (incluidas las fúngicas y la dermatofitosis).
- **Interacciones farmacológicas:** no se identificaron interacciones con otros fármacos; solo se registran sus dianas farmacológicas, la ribonucleótido reductasa (subunidades catalítica M1 y reguladora M2).

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Hay dos ensayos de Fase 3 completados (NCT02085408 y NCT00317642) y numerosos estudios de Fase 2 en leucemia mieloide, lo que sitúa la evidencia en L1. Aun así, el perfil de toxicidad (mielosupresión, daño renal y hepático) y el hecho de que esta indicación no figure como aprobada en la información disponible exigen salvaguardas.

**Para avanzar se necesita:**
- Revisar el prospecto de la AEMPS (advertencias, contraindicaciones e indicaciones aprobadas), actualmente no disponibles.
- Datos detallados del mecanismo de acción (MOA) desde DrugBank.
- Análisis de los resultados de eficacia y supervivencia de los ensayos de Fase 3 frente al tratamiento estándar.
- Plan de monitoreo de seguridad hematológica, renal y hepática, especialmente en adultos mayores.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "Hay 10 autorizaciones vigentes en total (todas de principio activo único, ninguna cancelada); se listan las 5 primeras" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: clofarabine prescribing information, Novadoz Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=26b2de66-6518-49ab-820e-492454cbc873) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de CLOFARABINA TEVA 1 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | Sección con fuente añadida | [CLOFARABINA TEVA 1 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/82208/FT_82208.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

