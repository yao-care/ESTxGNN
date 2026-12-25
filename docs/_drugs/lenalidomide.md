---
layout: default
title: Lenalidomide
parent: Evidencia alta (L1-L2)
nav_order: 459
evidence_level: L2
indication_count: 4
last_modified_at: 2026-12-25
monitor_inn: "Lenalidomide"
predicted_indications: ["myeloid leukemia", "refractory cytopenia of childhood", "aregenerative anemia", "severe congenital hypochromic anemia with ringed sideroblasts"]
description: "Lenalidomide: nueva indicación predicha, Leucemia mieloide (myeloid leukemia) (nivel de evidencia L2). En España, autorizaciones de la AEMPS: al menos 20"
---

# Lenalidomide
{: .fs-9 }

Nivel de evidencia: **L2** | Indicaciones predichas: **4** 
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

## Lenalidomide: Leucemia mieloide (myeloid leukemia)
{: .text-alpha }

## Resumen en Una Frase

Lenalidomida es un agente inmunomodulador oral, utilizado originalmente para el tratamiento del mieloma de células plasmáticas, el linfoma de células del manto y el síndrome mielodisplásico.
El modelo TxGNN predice que podría ser efectivo para **leucemia mieloide**,
con **42 ensayos clínicos** y **20 publicaciones** que actualmente respaldan esta dirección, aunque la mayoría son estudios pequeños, de fase temprana y sin grupo control.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Leucemia mieloide (myeloid leukemia) |
| Puntaje de Predicción TxGNN | 0.9949 |
| Nivel de Evidencia | L2 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 11; autorizadas no comercializadas: 3; revocadas o suspendidas: 6) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Proceed with Guardrails |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Lenalidomide (traducción no oficial): «La lenalidomida es un análogo de la talidomida con propiedades inmunomoduladoras, antiangiogénicas y antineoplásicas. Las actividades celulares de la lenalidomida están mediadas por su diana, el cereblón, un componente de un complejo enzimático de ubiquitina ligasa E3 de anillo de culina.» Texto original en inglés: "Lenalidomide is an analogue of thalidomide with immunomodulatory, antiangiogenic, and antineoplastic properties. Cellular activities of lenalidomide are mediated through its target cereblon, a component of a cullin ring E3 ubiquitin ligase enzyme complex." ([DailyMed: Revlimid (lenalidomide) prescribing information, Celgene Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5fa97bf5-28a2-48f1-8955-f56012d296be), versión del 2023-03-24; consultado el 2026-11-19). Según la farmacología general conocida, lenalidomida es un derivado de la talidomida que se une a cereblon (CRBN) y redirige la ligasa E3 CRL4-CRBN para degradar sustratos como IKZF1 e IKZF3, y CK1α (esta última explica la actividad en el SMD con del(5q)). Además, potencia la actividad de las células NK y T.

La leucemia mieloide y el síndrome mielodisplásico (SMD) son neoplasias mieloides biológicamente cercanas, y el SMD con del(5q) es una indicación ya establecida de lenalidomida. Una proporción importante de los ensayos incluye pacientes con SMD de alto riesgo y LMA, a menudo con anomalías del cromosoma 5.

Por ello es mecanísticamente plausible que los efectos inmunomoduladores y de degradación de sustratos se extiendan a la leucemia mieloide. La literatura incluye un estudio preclínico reciente (2025) que apunta a CRBN como mediador del efecto antileucémico de lenalidomida en células de LMA.

## Evidencia de Ensayos Clínicos

Se identificaron 42 ensayos; se listan los 10 más relevantes. Solo uno de los listados es de fase 3 y ninguno está completado con resultados comparativos concluyentes.

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT02126553](https://clinicaltrials.gov/study/NCT02126553) | Fase 2 | Completado | 29 | Mantenimiento con lenalidomida en LMA de alto riesgo en remisión; directamente relevante, pequeño y no aleatorizado |
| [NCT00360672](https://clinicaltrials.gov/study/NCT00360672) | Fase 2 | Completado | 27 | Lenalidomida en monoterapia en LMA recaída/refractaria o SMD de alto riesgo con anomalías del cromosoma 5; brazo único |
| [NCT00831766](https://clinicaltrials.gov/study/NCT00831766) | Fase 1/2 | Completado | 51 | Idarrubicina + citarabina seguidas de lenalidomida en SMD (RAEB-2) o LMA no tratada; viabilidad |
| [NCT01358734](https://clinicaltrials.gov/study/NCT01358734) | Fase 2 | Completado | 88 | Aleatorizado: lenalidomida, azacitidina + lenalidomida secuencial o azacitidina sola en LMA de nuevo diagnóstico en ≥65 años |
| [NCT01301820](https://clinicaltrials.gov/study/NCT01301820) | Fase 2 | Completado | 120 | Mantenimiento alternando lenalidomida y azacitidina tras inducción LIA en LMA de mal pronóstico en ancianos |
| [NCT01038635](https://clinicaltrials.gov/study/NCT01038635) | Fase 1/2 | Completado | 94 | Azacitidina + lenalidomida en SMD de alto riesgo y LMA; dosis y respuesta |
| [NCT00352001](https://clinicaltrials.gov/study/NCT00352001) | Fase 1/2 | Completado | 37 | Lenalidomida + azacitidina en SMD avanzado |
| [NCT01681537](https://clinicaltrials.gov/study/NCT01681537) | Fase 1 | Completado | 36 | Lenalidomida + MEC (mitoxantrona, etopósido, citarabina) en reinducción de LMA; seguridad y dosis |
| [NCT00843882](https://clinicaltrials.gov/study/NCT00843882) | Fase 3 | Activo, no reclutando | 247 | Lenalidomida con o sin epoetina alfa en SMD de riesgo bajo/intermedio-1 con anemia sintomática |
| [NCT04490707](https://clinicaltrials.gov/study/NCT04490707) | Fase 3 | Desconocido | 60 | Azacitidina + lenalidomida como mantenimiento guiado por EMR en LMA de ancianos o no aptos |

## Evidencia de Literatura

La literatura disponible es mayoritariamente de revisiones; no se dispone de ECA que evalúen lenalidomida en leucemia mieloide.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [23316859](https://pubmed.ncbi.nlm.nih.gov/23316859/) | 2013 | Revisión | Expert Opin Investig Drugs | Lenalidomida como tratamiento novedoso en LMA; aprobada en SMD con del(5q) y mieloma, con ensayos en SMD de alto riesgo y LMA |
| [32899586](https://pubmed.ncbi.nlm.nih.gov/32899586/) | 2020 | Revisión | Cancers | Fármacos inmunomoduladores en LMA: propiedades inmunomoduladoras, antiangiogénicas y proapoptóticas |
| [39881283](https://pubmed.ncbi.nlm.nih.gov/39881283/) | 2025 | Preclínico | Cell Mol Biol Lett | KDM5C aumenta la sensibilidad de células de LMA a lenalidomida al estabilizar cereblon |
| [37288607](https://pubmed.ncbi.nlm.nih.gov/37288607/) | 2023 | Revisión | Am J Hematol | Actualización 2023 sobre diagnóstico, estratificación de riesgo y manejo del SMD |
| [42400116](https://pubmed.ncbi.nlm.nih.gov/42400116/) | 2026 | Revisión | Am J Hematol | Actualización 2026 sobre SMD |
| [37874917](https://pubmed.ncbi.nlm.nih.gov/37874917/) | 2023 | Revisión | Blood | Toma de decisiones clínicas y tratamiento del SMD |
| [41348013](https://pubmed.ncbi.nlm.nih.gov/41348013/) | 2025 | Revisión | Hematology ASH Educ Program | Novedades en SMD de riesgo bajo/intermedio |
| [38066862](https://pubmed.ncbi.nlm.nih.gov/38066862/) | 2023 | Revisión | Hematology ASH Educ Program | Terapias de nueva generación para SMD de menor riesgo |
| [29795386](https://pubmed.ncbi.nlm.nih.gov/29795386/) | 2018 | Revisión | Blood Cancer J | Algoritmo de tratamiento actual del SMD |
| [17488990](https://pubmed.ncbi.nlm.nih.gov/17488990/) | 2007 | Revisión | J Clin Oncol | LMA y SMD en pacientes mayores |

## Información de Mercado en España

Los textos de indicación aprobada no están disponibles en los datos compilados. Se listan las 5 primeras.

<!-- review:begin es-lic-20261105-lenalidomide-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Existen 20 autorizaciones vigentes (todas monofármaco, formas de cápsula dura, genéricos EFG). Los textos de indicación aprobada no están disponibles en los datos compilados." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-lenalidomide-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1181316004 | LENALIDOMIDA ACCORD 5 MG CAPSULAS DURAS EFG | CÁPSULA DURA | Accord Healthcare S.L.U. | Comercializada |
| 87788 | LENALIDOMIDA TECNIGEN 10 MG CAPSULAS DURAS EFG | CÁPSULA DURA | Tecnimede España Industria Farmaceutica S.A. | Comercializada |
| 86240 | LENALIDOMIDA SUN 20 MG CAPSULAS DURAS EFG | CÁPSULA DURA | Sun Pharmaceutical Industries (Europe) B.V. | Comercializada |
| 86075 | LENALIDOMIDA GRINDEKS 5 MG CAPSULAS DURAS EFG | CÁPSULA DURA | Grindeks As | Comercializada |
| 83624 | LENALIDOMIDA SANDOZ 25 MG CAPSULAS DURAS EFG | CÁPSULA DURA | Sandoz Farmaceutica S.A. | Comercializada |

Se muestran 5 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-lenalidomide-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de LENALIDOMIDA SANDOZ 25 MG CAPSULAS DURAS EFG (número de registro 83624), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Mieloma múltiple
> Lenalidomida en monoterapia está indicado en el tratamiento de mantenimiento de pacientes adultos con mieloma múltiple de nuevo diagnóstico que se han sometido a un trasplante autólogo de células madre.

Fuente: [LENALIDOMIDA SANDOZ 25 MG CAPSULAS DURAS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/83624/FT_83624.html), sección 4.1 Indicaciones terapéuticas; número de registro 83624; ficha técnica actualizada: 2026-12-10; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-lenalidomide-1 -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Inmunomodulador antineoplásico (análogo de talidomida); no es un citotóxico convencional |
| Riesgo de Mielosupresión | Alto (las contraindicaciones del grafo de conocimiento incluyen trombocitopenia, neutropenia y agranulocitosis) |
| Clasificación de Emetogenicidad | Baja |
| Items de Monitoreo | Hemograma completo con diferencial (neutrófilos y plaquetas), función renal y hepática, función tiroidea; vigilancia de eventos tromboembólicos |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto (análogo de talidomida, con riesgo teratogénico y programa de prevención de embarazo) |

## Consideraciones de Seguridad

- **Contraindicaciones (grafo de conocimiento, no texto del prospecto)**: trombocitopenia, neutropenia, agranulocitosis, embolia pulmonar, insuficiencia renal, cáncer y embrioma.
- **Interacciones Farmacológicas**: solo se registra la interacción farmacológica con su diana, cereblon (CRBN), que constituye su mecanismo de acción; no se dispone de interacciones con otros fármacos.

Consultar el prospecto para las advertencias y contraindicaciones oficiales.

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Existen varios ensayos de fase 2 (uno aleatorizado) y un respaldo mecanístico plausible, sobre todo en LMA/SMD con anomalías del cromosoma 5, pero los estudios son pequeños, mayormente de brazo único o fase 1, y no hay ECA de fase 3 completados específicos para leucemia mieloide. El nivel de evidencia L2 es modesto y la mielosupresión es un riesgo relevante.

**Para avanzar se necesita:**
- Datos oficiales de advertencias y contraindicaciones del prospecto de la AEMPS (hueco de datos bloqueante para el cribado de seguridad)
- Datos del mecanismo de acción desde DrugBank
- Resultados de los ensayos aleatorizados de fase 2/3 en LMA y SMD de alto riesgo
- Delimitar la población diana (por ejemplo, del(5q), ancianos, mantenimiento postrasplante)
- Plan de monitoreo hematológico y de prevención de tromboembolismo y teratogenicidad

### Otras indicaciones predichas (contexto)

Las demás predicciones tienen menor respaldo y no se recomienda priorizarlas:

| Indicación | Puntaje TxGNN | Nivel | Recomendación |
|------|------|------|------|
| Citopenia refractaria de la infancia | 0,9935 | L3 | Hold |
| Anemia aregenerativa | 0,9932 | L3 | Hold |
| Anemia hipocrómica congénita grave con sideroblastos en anillo | 0,9928 | L5 | Hold |

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Existen 20 autorizaciones vigentes (todas monofármaco, formas de cápsula dura, genéricos EFG)" | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Revlimid (lenalidomide) prescribing information, Celgene Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5fa97bf5-28a2-48f1-8955-f56012d296be) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de LENALIDOMIDA SANDOZ 25 MG CAPSULAS DURAS EFG | Sección con fuente añadida | [LENALIDOMIDA SANDOZ 25 MG CAPSULAS DURAS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/83624/FT_83624.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

