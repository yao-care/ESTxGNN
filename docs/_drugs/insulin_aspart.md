---
layout: default
title: Insulin Aspart
parent: Solo predicción del modelo (L5)
nav_order: 417
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
description: "Insulin Aspart: nueva indicación predicha, Ooforitis autoinmune (nivel de evidencia L5). Indicación original: Diabetes mellitus (según la base de conocimiento"
monitor_inn: "insulin aspart"
predicted_indications: ["autoimmune oophoritis", "opsismodysplasia", "thiamine-responsive dysfunction syndrome", "classic stiff person syndrome", "focal stiff limb syndrome", "pancreatic agenesis", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy"]
---

# Insulin Aspart
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **8** 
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

## Insulina Aspart: De Diabetes Mellitus a Ooforitis autoinmune
{: .text-alpha }

## Resumen en Una Frase

Insulina aspart es un análogo de insulina de acción rápida, utilizado originalmente para el tratamiento de la diabetes mellitus y la cetoacidosis diabética.
El modelo TxGNN predice que podría ser efectivo para la **diabetes mellitus tipo 1**,
con **30 ensayos clínicos** y **20 publicaciones** que respaldan actualmente esta dirección. Cabe señalar que se trata de un uso ya establecido (on-label) más que de un reposicionamiento en sentido estricto.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Diabetes mellitus (según la base de conocimiento; el texto de indicación de las autorizaciones españolas está vacío) |
| Nueva Indicación Predicha | Diabetes mellitus tipo 1 |
| Puntaje de Predicción TxGNN | 0.9992 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 8 de 10; autorizadas no comercializadas: 2) |
| Número de Autorizaciones | 10 (comercializadas: 8) |
| Decisión Recomendada | Proceed with Guardrails |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Insulin Aspart (traducción no oficial): «La actividad principal de la insulina, incluida NOVOLOG MIX 70/30, es la regulación del metabolismo de la glucosa. La insulina y su análogo reducen la glucemia al estimular la captación periférica de glucosa, especialmente por el músculo esquelético y el tejido adiposo, y al inhibir la producción hepática de glucosa.» Texto original en inglés: "The primary activity of insulin, including NOVOLOG MIX 70/30 is the regulation of glucose metabolism. Insulin and its analog lower blood glucose by stimulating peripheral glucose uptake, especially by skeletal muscle and fat, and by inhibiting hepatic glucose production." ([DailyMed: Novolog Mix 70/30 (insulin aspart) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=66da64f7-ca50-47d2-95fa-de37005eef85), versión del 2026-05-18; consultado el 2026-11-19). Según la información conocida, la insulina aspart es un análogo de insulina de acción rápida que se une al receptor de insulina y sustituye a la insulina endógena deficiente, favoreciendo la captación de glucosa y reduciendo la glucemia posprandial.

La diabetes mellitus tipo 1 se caracteriza por una deficiencia absoluta de insulina, por lo que es el escenario clínico central en el que se emplea la insulina de acción rápida dentro de regímenes basal-bolo. La indicación original (diabetes mellitus) incluye este subtipo, de modo que la predicción del modelo es coherente con el uso clínico establecido.

Por lo tanto, la predicción es muy razonable, aunque no representa una indicación realmente nueva. Los hallazgos de los ensayos y revisiones confirman eficacia y seguridad en esta población.

## Evidencia de Ensayos Clínicos

Se muestran los 10 ensayos más relevantes (de 30 identificados), priorizando los de Fase 3 con relación directa con la insulina aspart.

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00097071](https://clinicaltrials.gov/study/NCT00097071) | Fase 3 | Completado | 299 | Insulina aspart vs. insulina lispro en bombas de insulina en niños y adolescentes con DM1 |
| [NCT02825251](https://clinicaltrials.gov/study/NCT02825251) | Fase 3 | Completado | 472 | Aspart de acción más rápida en infusión subcutánea continua vs. NovoRapid® en adultos con DM1 |
| [NCT00595374](https://clinicaltrials.gov/study/NCT00595374) | Fase 3 | Completado | 114 | Detemir + aspart vs. NPH + aspart en adultos con DM1; la comparación se centra en la insulina basal |
| [NCT01999322](https://clinicaltrials.gov/study/NCT01999322) | Fase 3 | Completado | 37 | Compatibilidad y seguridad de FIAsp y aspart con sistema de infusión continua en adultos con DM1 |
| [NCT00322257](https://clinicaltrials.gov/study/NCT00322257) | Fase 3 | Terminado | 596 | Insulina inhalada prandial vs. aspart subcutánea, ambas con detemir, en DM1 (eficacia y seguridad pulmonar) |
| [NCT00725036](https://clinicaltrials.gov/study/NCT00725036) | Fase 3 | Completado | 305 | Seguridad a 24 meses de insulina humana inhalada vs. aspart subcutánea, con NPH, en DM1 |
| [NCT01467323](https://clinicaltrials.gov/study/NCT01467323) | Fase 3 | Completado | 303 | Aspart bifásica 30 vs. insulina humana bifásica 30/70 en DM1 y DM2 |
| [NCT01520818](https://clinicaltrials.gov/study/NCT01520818) | Fase 3 | Completado | 666 | Aspart bifásica 50 y 70 vs. insulina humana bifásica 30 en DM1 o DM2 |
| [NCT00447382](https://clinicaltrials.gov/study/NCT00447382) | Fase 3 | Completado | 330 | Seguridad de detemir con dos procesos de producción, con aspart como insulina en bolo |
| [NCT01486381](https://clinicaltrials.gov/study/NCT01486381) | Fase 3 | Completado | 22 | Extensión abierta de seguridad a largo plazo de aspart bifásica 30 en jóvenes con DM1 |

## Evidencia de Literatura

Se muestran las 10 publicaciones más relevantes (de 20 identificadas), priorizando ECA y revisiones sistemáticas.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [36623517](https://pubmed.ncbi.nlm.nih.gov/36623517/) | 2023 | ECA | The Lancet Diabetes & Endocrinology | Degludec vs. detemir, ambas con aspart, en embarazadas con DM1 (ensayo de no inferioridad) |
| [37863084](https://pubmed.ncbi.nlm.nih.gov/37863084/) | 2023 | ECA | Lancet | Icodec semanal vs. degludec diaria en régimen basal-bolo en DM1 (ONWARDS 6) |
| [40445776](https://pubmed.ncbi.nlm.nih.gov/40445776/) | 2025 | ECA | Diabetes Technology & Therapeutics | Asa cerrada completa con aspart rápida (Fiasp) en adolescentes con DM1 y HbA1c por encima del objetivo |
| [27362975](https://pubmed.ncbi.nlm.nih.gov/27362975/) | 2016 | Revisión sistemática (Cochrane) | Cochrane Database of Systematic Reviews | Análogos de acción corta vs. insulina humana regular en adultos con DM1 |
| [23243636](https://pubmed.ncbi.nlm.nih.gov/23243636/) | 2012 | Revisión sistemática | Drugs of Today | Análogos de insulina en niños y adolescentes con DM1 |
| [25644227](https://pubmed.ncbi.nlm.nih.gov/25644227/) | 2015 | Revisión sistemática y metanálisis | Polskie Archiwum Medycyny Wewnetrznej | Eficacia y seguridad de aspart vs. insulina humana regular en DM1 y DM2 |
| [21333580](https://pubmed.ncbi.nlm.nih.gov/21333580/) | 2011 | Revisión sistemática | Diabetes & Metabolism | Comparación de aspart y insulina humana regular en DM1 y DM2 |
| [12215068](https://pubmed.ncbi.nlm.nih.gov/12215068/) | 2002 | Revisión | Drugs | Aspart logra HbA1c medias más bajas y mejor control posprandial que la insulina humana regular en DM1 |
| [31902063](https://pubmed.ncbi.nlm.nih.gov/31902063/) | 2020 | Revisión narrativa | Diabetes Therapy | Opciones y estrategias de insulinoterapia en adultos con DM1 |
| [29978361](https://pubmed.ncbi.nlm.nih.gov/29978361/) | 2019 | Revisión | Clinical Pharmacokinetics | Farmacocinética y farmacodinamia de aspart de acción más rápida (Fiasp) como nueva opción en bolo |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1161160001 | FIASP 100 UNIDADES/ML FLEXTOUCH SOLUCION INYECTABLE EN PLUMA PRECARGADA | SOLUCIÓN INYECTABLE EN PLUMA PRECARGADA | Novo Nordisk A/S | Comercializada |
| 99119001 | NOVORAPID 100 U/ML SOLUCION INYECTABLE EN VIAL | SOLUCIÓN INYECTABLE | Novo Nordisk A/S | Comercializada |
| 99119009 | NOVORAPID FLEXPEN 100 U/ML SOLUCION INYECTABLE EN UNA PLUMA PRECARGADA | SOLUCIÓN INYECTABLE EN PLUMA PRECARGADA | Novo Nordisk A/S | Comercializada |
| 1161160007 | FIASP 100 UNIDADES/ML SOLUCION INYECTABLE EN VIAL | SOLUCIÓN INYECTABLE | Novo Nordisk A/S | Comercializada |
| 1161160012 | FIASP 100 UNIDADES/ML PUMPCART SOLUCION INYECTABLE EN CARTUCHO | SOLUCIÓN INYECTABLE EN CARTUCHO | Novo Nordisk A/S | Comercializada |
| 1161160010 | FIASP 100 UNIDADES/ML PENFILL SOLUCION INYECTABLE EN CARTUCHO | SOLUCIÓN INYECTABLE EN CARTUCHO | Novo Nordisk A/S | Comercializada |
| 199119024 | NOVORAPID PUMPCART 100 U/ML SOLUCION INYECTABLE EN CARTUCHO | SOLUCIÓN INYECTABLE EN CARTUCHO | Novo Nordisk A/S | Comercializada |
| 199119003 | NOVORAPID PENFILL 100 U/ML SOLUCION INYECTABLE EN CARTUCHO | SOLUCIÓN INYECTABLE | Novo Nordisk A/S | Comercializada |
| 12806001 | RYZODEG 100 UNIDADES/ML SOLUCION INYECTABLE EN PLUMA PRECARGADA | SOLUCIÓN INYECTABLE EN PLUMA PRECARGADA | Novo Nordisk A/S | Autorizada, no comercializada |
| 1262029002 | DAZPARDA 100 UNIDADES/ML SOLUCION INYECTABLE EN PLUMA PRECARGADA | SOLUCIÓN INYECTABLE EN PLUMA PRECARGADA | Sandoz Gmbh | Autorizada, no comercializada |

Se muestran las 10 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Todas las autorizaciones son de Novo Nordisk A/S, salvo DAZPARDA (Sandoz GmbH).

<!-- review:begin es-lic-20261124b-insulin_aspart-1 -->

> **Corrección de revisión (2026-11-25)**: Texto original: "Hay 9 autorizaciones vigentes en total, todas de Novo Nordisk A/S; la tabla muestra las 5 principales." Corregido: se elimina la descripción de las filas de la tabla anterior y el número de autorizaciones; se conserva el resto del contenido. La tabla de Información de Mercado en España se genera desde el 2026-11-24 por programa a partir de los datos de CIMA (AEMPS); las cifras actuales están en el Resumen rápido y bajo la tabla. Actualizado el 2026-11-25: se incorporan a los datos las autorizaciones de CIMA (AEMPS) posteriores a marzo de 2026 (incluidas importaciones paralelas) con el mismo criterio de recogida, y la frase anterior ya no coincidía con ellas. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261124b-insulin_aspart-1 -->

<!-- review:begin es-lsmpc-20261225-insulin_aspart-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de FIASP 100 UNIDADES/ML FLEXTOUCH SOLUCION INYECTABLE EN PLUMA PRECARGADA (número de registro 1161160001), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento de la diabetes mellitus en adultos, adolescentes y niños a partir de 1 año de edad.

Fuente: [FIASP 100 UNIDADES/ML FLEXTOUCH SOLUCION INYECTABLE EN PLUMA PRECARGADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1161160001/FT_1161160001.html), sección 4.1 Indicaciones terapéuticas; número de registro 1161160001; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-insulin_aspart-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

Como aspecto de vigilancia general, entre las predicciones de menor rango figura la lipodistrofia localizada inducida por fármacos, que es un efecto adverso conocido de la insulina inyectada en los mismos sitios de forma repetida; se recomienda la rotación de los puntos de inyección.

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Múltiples ECA de Fase 3 completados y revisiones Cochrane respaldan la eficacia y seguridad de la insulina aspart en la diabetes mellitus tipo 1 (nivel de evidencia L1). Al ser un uso ya establecido, no constituye un reposicionamiento real, por lo que se aplican salvaguardas sobre la calidad de los datos regulatorios y de seguridad.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de la AEMPS (advertencias y contraindicaciones), actualmente no disponible y necesario para el cribado de seguridad
- Completar los datos del mecanismo de acción desde DrugBank
- Confirmar el texto de indicación aprobada de cada autorización en España
- Considerar que las demás indicaciones predichas (p. ej., diabetes neonatal permanente, agenesia pancreática) carecen de evidencia específica para aspart y requieren investigación adicional; las de nivel L5 deben mantenerse en espera (Hold)

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Novolog Mix 70/30 (insulin aspart) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=66da64f7-ca50-47d2-95fa-de37005eef85) |
| 2026-11-25 | Eliminado: descripción de la tabla anterior y número de autorizaciones; se conserva el resto | Corregido (revisado el 2026-11-25; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de FIASP 100 UNIDADES/ML FLEXTOUCH SOLUCION INYECTABLE EN PLUMA PRECARGADA | Sección con fuente añadida | [FIASP 100 UNIDADES/ML FLEXTOUCH SOLUCION INYECTABLE EN PLUMA PRECARGADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1161160001/FT_1161160001.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

