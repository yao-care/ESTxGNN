---
layout: default
title: Terlipressin
parent: Solo predicción del modelo (L5)
nav_order: 783
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
monitor_inn: "terlipressin"
predicted_indications: ["open-angle glaucoma", "primary hereditary glaucoma", "pulmonary hypertension", "kyphoscoliotic heart disease", "esotropia", "glaucoma 1, open angle", "headache disorder"]
description: "Terlipressin: nueva indicación predicha, Open-angle glaucoma (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 8 (comercializadas: 5)"
---

# Terlipressin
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

## Terlipressin: Open-angle glaucoma
{: .text-alpha }

## Resumen en Una Frase

Terlipresina es un análogo sintético de la vasopresina (profármaco de la lisina-vasopresina) que se comercializa en España en forma inyectable, aunque los datos compilados no incluyen el texto de su indicación aprobada.
El modelo TxGNN predice que podría ser efectivo para **hipertensión pulmonar**, con **0 ensayos clínicos** y **20 publicaciones** recuperadas, de las cuales solo unas pocas (pequeños estudios hemodinámicos y casos clínicos) son directamente relevantes.
La evidencia es limitada y la predicción debe considerarse una pregunta de investigación.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Open-angle glaucoma |
| Puntaje de Predicción TxGNN | 0.9978 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 5 de 8; revocadas o suspendidas: 3) |
| Número de Autorizaciones | 8 (comercializadas: 5) |
| Decisión Recomendada | Hold (mantener en estudio como pregunta de investigación) |

**Nota sobre la selección:** la indicación con mayor puntaje TxGNN es el glaucoma de ángulo abierto (0.9978), pero carece de ensayos y literatura (L5). Esta evaluación se centra en la hipertensión pulmonar (tercera predicción), la primera con evidencia publicada. Las demás predicciones (glaucoma primario hereditario, cardiopatía cifoescoliótica, esotropía, glaucoma 1 de ángulo abierto y cefalea) son solo predicciones del modelo, sin respaldo clínico (L5), y se recomienda mantenerlas en espera (Hold).

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Terlipressin (traducción no oficial): «La terlipresina es un análogo sintético de la vasopresina con el doble de selectividad por los receptores V 1 de vasopresina frente a los receptores V 2. La terlipresina actúa como profármaco de la lisina-vasopresina y, además, tiene actividad farmacológica propia.» Texto original en inglés: "Terlipressin is a synthetic vasopressin analogue with twice the selectivity for vasopressin V 1 receptors versus V 2 receptors. Terlipressin acts as both a prodrug for lysine-vasopressin, as well as having pharmacologic activity on its own." ([DailyMed: Terlivaz (terlipressin) prescribing information, Keenova Hospital Products Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3a35b86c-f451-4fac-8499-43019e4da354), versión del 2026-10-23; consultado el 2026-11-19). Según la información conocida, terlipresina es un agonista de los receptores V1 de vasopresina, profármaco de la lisina-vasopresina, con acción principalmente vasoconstrictora esplácnica y sistémica.

La hipertensión pulmonar es una enfermedad vascular con aumento de la resistencia vascular pulmonar. Aunque un vasoconstrictor podría parecer contraproducente, los estudios hemodinámicos publicados describen efectos diferenciales de terlipresina sobre la circulación pulmonar y la sistémica: en pacientes cirróticos con hipertensión pulmonar redujo la resistencia vascular pulmonar y las presiones pulmonares, mientras elevaba la resistencia sistémica.

Esta plausibilidad biológica se apoya en estudios pequeños, fisiológicos o de casos. Buena parte de la literatura recuperada trata de hipertensión portal, una condición distinta que no debe contarse como evidencia para hipertensión pulmonar. Además, la vasoconstricción pulmonar es un riesgo teórico en ciertos contextos, por lo que la seguridad requiere una evaluación cuidadosa.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Se muestran las publicaciones más relevantes para hipertensión pulmonar (priorizando estudios directos).

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [22893473](https://pubmed.ncbi.nlm.nih.gov/22893473/) | 2012 | Estudio hemodinámico intervencionista (7 pacientes) | Hepatobiliary & Pancreatic Diseases International | La primera dosis de terlipresina (2 mg) redujo la resistencia vascular pulmonar en cirróticos con hipertensión pulmonar y hemorragia varicosa o síndrome hepatorrenal |
| [21733953](https://pubmed.ncbi.nlm.nih.gov/21733953/) | 2012 | Estudio hemodinámico intervencionista | Angiology | Efectos diferenciales sobre la hemodinámica pulmonar y sistémica en cirróticos con y sin hipertensión pulmonar |
| [18280605](https://pubmed.ncbi.nlm.nih.gov/18280605/) | 2008 | Reporte de caso | Journal of Hepatology | Mejoría significativa de la hipertensión portopulmonar tras 1 semana de tratamiento con terlipresina |
| [15259082](https://pubmed.ncbi.nlm.nih.gov/15259082/) | 2004 | Estudio ecocardiográfico | World Journal of Gastroenterology | Efecto de terlipresina sobre la presión sistólica de la arteria pulmonar en pacientes cirróticos |
| [30971593](https://pubmed.ncbi.nlm.nih.gov/30971593/) | 2019 | Estudio comparativo | Annals of Cardiac Anaesthesia | Terlipresina frente a noradrenalina para prevenir la hipotensión inducida por milrinona en cirugía cardíaca con hipertensión pulmonar |
| [32999121](https://pubmed.ncbi.nlm.nih.gov/32999121/) | 2020 | Reporte de caso | Indian Pediatrics | Tratamiento de rescate en hipertensión pulmonar persistente y shock refractario en un prematuro |
| [21292065](https://pubmed.ncbi.nlm.nih.gov/21292065/) | 2011 | Reporte de caso | Journal of Pediatric Surgery | Rescate en hipertensión pulmonar refractaria en un neonato con hernia diafragmática congénita |
| [19624374](https://pubmed.ncbi.nlm.nih.gov/19624374/) | 2009 | Serie/reporte clínico | Paediatric Anaesthesia | Papel de terlipresina en la hipertensión pulmonar grave en hernia diafragmática congénita |
| [34179513](https://pubmed.ncbi.nlm.nih.gov/34179513/) | 2021 | Protocolo de revisión sistemática | BMJ Paediatrics Open | Eficacia y seguridad de vasopresina y terlipresina en neonatos prematuros con hipotensión o hipertensión pulmonar persistente |
| [37811089](https://pubmed.ncbi.nlm.nih.gov/37811089/) | 2023 | Revisión sistemática y metaanálisis | Annals of Medicine and Surgery | Infusión continua frente a intermitente en hipertensión portal (evidencia indirecta, no pulmonar) |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 82806 | TERLIPRESINA ACETATO EVER PHARMA 1 MG SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Ever Valinject Gmbh | Comercializada |
| 78203 | TERLIPRESINA SUN 1 MG SOLUCION INYECTABLE EFG | SOLUCIÓN INYECTABLE | Sun Pharmaceutical Industries (Europe) B.V. | Comercializada |
| 79485 | TERLIPRESINA ALTAN 1 MG SOLUCION INYECTABLE EFG | SOLUCIÓN INYECTABLE | Altan Pharmaceuticals Sa | Comercializada |
| 72359 | GLYPRESSIN 1 mg SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Ferring S.A.U. | Comercializada |
| 61412 | GLYPRESSIN 1mg POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE | POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE | Ferring S.A.U. | Comercializada |
| 71539 | VARIQUEL 1 mg POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE EFG | POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE | Alliance Pharma (Ireland) Limited | Revocada |
| 82807 | TERLIPRESINA ACETATO EVER PHARMA 2 MG SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Ever Valinject Gmbh | Revocada |
| 85432 | TERLIPRESINA ALTAN PHARMA 1 MG SOLUCION INYECTABLE EFG | SOLUCIÓN INYECTABLE | Altan Pharma Limited | Revocada |

Se muestran las 8 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Otras: Glypressin 1 mg solución inyectable (72359), Glypressin 1 mg polvo y disolvente (61412) y Terlipresina Altan Pharma 1 mg (85432).

<!-- review:begin es-lic-20261105-terlipressin-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Hay 8 autorizaciones vigentes en total (todas de principio activo único); aquí se listan las 5 principales. Otras: Glypressin 1 mg solución inyectable (72359), Glypressin 1 mg polvo y disolvente (61412) y Terlipresina Altan Pharma 1 mg (85432)." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-terlipressin-1 -->

<!-- review:begin es-lsmpc-20261225-terlipressin-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de GLYPRESSIN 1 mg SOLUCION INYECTABLE (número de registro 72359), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> - Tratamiento de las hemorragias digestivas por rotura de varices esofagogástricas.
> - Tratamiento de urgencia del síndrome hepatorrenal de tipo 1, definido según el criterio del CIA (Club Internacional de Ascitis).

Fuente: [GLYPRESSIN 1 mg SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/72359/FT_72359.html), sección 4.1 Indicaciones terapéuticas; número de registro 72359; ficha técnica actualizada: 2026-07-08; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-terlipressin-1 -->

## Consideraciones de Seguridad

- **Riesgo teórico**: la vasoconstricción pulmonar podría ser problemática en algunos contextos clínicos, por lo que la seguridad debe evaluarse con cuidado antes de cualquier uso en hipertensión pulmonar.
- **Interacciones farmacológicas**: no se encontraron interacciones registradas en la consulta realizada.

Para el resto de la información de seguridad (advertencias y contraindicaciones), consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Existe plausibilidad biológica y algunos estudios hemodinámicos pequeños y casos clínicos (nivel L3), pero no hay ensayos clínicos registrados ni estudios controlados en hipertensión pulmonar. El resto de las predicciones (glaucoma, esotropía, cefalea, etc.) carecen de evidencia y deben mantenerse en espera.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de la AEMPS (advertencias, contraindicaciones e indicación aprobada)
- Datos del mecanismo de acción desde DrugBank
- Estudios controlados con muestras mayores que evalúen la hemodinámica pulmonar de forma específica, separados de la evidencia en hipertensión portal
- Evaluación de seguridad centrada en el riesgo de vasoconstricción pulmonar y la compatibilidad de vías de administración

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "Hay 8 autorizaciones vigentes en total (todas de principio activo único); aquí se listan las 5 principales" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Terlivaz (terlipressin) prescribing information, Keenova Hospital Products Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3a35b86c-f451-4fac-8499-43019e4da354) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de GLYPRESSIN 1 mg SOLUCION INYECTABLE | Sección con fuente añadida | [GLYPRESSIN 1 mg SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/72359/FT_72359.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

