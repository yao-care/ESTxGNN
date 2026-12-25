---
layout: default
title: Pegaspargase
parent: Solo predicción del modelo (L5)
nav_order: 615
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
monitor_inn: "pegaspargase"
predicted_indications: ["pregerminal center chronic lymphocytic leukemia/small lymphocytic lymphoma", "chronic lymphocytic leukemia/small lymphocytic lymphoma with immunoglobulin heavy chain variable-region gene somatic hypermutation", "follicular lymphoma", "methylcobalamin deficiency type cblE", "lymphoid neoplasm", "Hodgkins lymphoma", "blast phase chronic myelogenous leukemia, BCR-ABL1 positive"]
description: "Pegaspargase: nueva indicación predicha, Pregerminal center chronic lymphocytic leukemia/small lymphocytic lymphoma (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 2 (comercializadas: 1; autorizadas no comercializadas: 1)"
---

# Pegaspargase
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

## Pegaspargase: Pregerminal center chronic lymphocytic leukemia/small lymphocytic lymphoma
{: .text-alpha }

## Resumen en Una Frase

Pegaspargasa es una forma pegilada de la L-asparaginasa, utilizada originalmente para el tratamiento de la leucemia linfoblástica aguda.
El modelo TxGNN predice que podría ser efectiva para **linfoma/leucemia linfoblástica de precursores**, con **32 ensayos clínicos** y **19 publicaciones** que actualmente respaldan esta dirección.
Cabe señalar que esta predicción es, en esencia, una variante de la indicación ya aprobada, por lo que confirma el uso existente más que una oportunidad de reposicionamiento nueva.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Pregerminal center chronic lymphocytic leukemia/small lymphocytic lymphoma |
| Puntaje de Predicción TxGNN | 0.9995 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 2; autorizadas no comercializadas: 1) |
| Número de Autorizaciones | 2 (comercializadas: 1) |
| Decisión Recomendada | Proceed with Guardrails |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Pegaspargase (traducción no oficial): «La L-asparaginasa es una enzima que cataliza la conversión del aminoácido L-asparagina en ácido aspártico y amoníaco. Se cree que el efecto farmacológico de ONCASPAR se basa en la destrucción de las células leucémicas debido a la depleción de la asparagina plasmática.» Texto original en inglés: "L-asparaginase is an enzyme that catalyzes the conversion of the amino acid L-asparagine into aspartic acid and ammonia. The pharmacological effect of ONCASPAR is thought to be based on the killing of leukemic cells due to depletion of plasma asparagine." ([DailyMed: Oncaspar (pegaspargase) prescribing information, Servier Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ac7b6a6f-6ddb-48c6-8088-d8a8e3fea6ce), versión del 2024-10-07; consultado el 2026-11-19). Según la información conocida, pegaspargasa es una L-asparaginasa de *E. coli* conjugada con polietilenglicol (PEG). Degrada la asparagina circulante, un aminoácido del que dependen los linfoblastos porque expresan poca asparagina sintetasa. Su depleción provoca citotoxicidad selectiva en las células leucémicas.

La indicación original (leucemia linfoblástica aguda) y la predicha (linfoma/leucemia linfoblástica de precursores) son prácticamente el mismo espectro de enfermedad: neoplasias de células linfoides inmaduras. Los linfomas linfoblásticos se tratan con los mismos protocolos que la leucemia linfoblástica aguda, incluidos los que contienen pegaspargasa.

Por ello, el mecanismo es plenamente aplicable. La evidencia es directa, pero **confirma la indicación existente** y no constituye una nueva oportunidad de reposicionamiento.

---

## Evidencia de Ensayos Clínicos

Se identificaron 32 ensayos relacionados; se listan los 10 más relevantes (los de mayor grado de relevancia, completados o con mayor inscripción).

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00967057](https://clinicaltrials.gov/study/NCT00967057) | Fase 3 | Completado | 470 | ALLR3: quimioterapia combinada con pegaspargasa en LLA recaída/refractaria pediátrica |
| [NCT00103285](https://clinicaltrials.gov/study/NCT00103285) | Fase 3 | Completado | 5377 | Regímenes con asparaginasa en LLA B-precursora de riesgo estándar |
| [NCT02003222](https://clinicaltrials.gov/study/NCT02003222) | Fase 3 | Activo, sin reclutar | 488 | Blinatumomab añadido a quimioterapia con pegaspargasa en LLA-B de adultos recién diagnosticada |
| [NCT05602194](https://clinicaltrials.gov/study/NCT05602194) | Fase 3 | Activo, sin reclutar | 440 | Levocarnitina para prevenir hepatotoxicidad asociada a asparaginasa (seguridad, no eficacia) |
| [NCT00905034](https://clinicaltrials.gov/study/NCT00905034) | Fase 2 | Completado | 37 | MOAD (metotrexato, vincristina, pegaspargasa, dexametasona) en rescate de LLA |
| [NCT00890656](https://clinicaltrials.gov/study/NCT00890656) | Fase 2 | Completado | 90 | Hyper-CVAD aumentado con pegaspargasa en rescate de LLA |
| [NCT01005914](https://clinicaltrials.gov/study/NCT01005914) | Fase 2 | Terminado | 11 | Adición de PEG-asparaginasa a hyper-CVAD en LLA de adultos recién diagnosticada |
| [NCT03643276](https://clinicaltrials.gov/study/NCT03643276) | Fase 3 | Reclutando | 5000 | Protocolo AIEOP-BFM ALL 2017 en niños y adolescentes con LLA |
| [NCT03914625](https://clinicaltrials.gov/study/NCT03914625) | Fase 3 | Activo, sin reclutar | 6720 | Blinatumomab con quimioterapia (incluye pegaspargasa) en LLA-B de riesgo estándar y linfoma linfoblástico B localizado |
| [NCT01403415](https://clinicaltrials.gov/study/NCT01403415) | Fase 1 | Completado | 13 | Temsirolimus con reinducción intensiva que incluye pegaspargasa en LLA/linfoma no Hodgkin recaído |

En la mayoría de estos ensayos la pegaspargasa forma parte del régimen base y no es la variable evaluada.

---

## Evidencia de Literatura

Se identificaron 19 publicaciones; se listan las más relevantes.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [35271306](https://pubmed.ncbi.nlm.nih.gov/35271306/) | 2022 | ECA | J Clin Oncol | COG AALL1231: bortezomib en LLA-T y linfoma linfoblástico T recién diagnosticados |
| [32813610](https://pubmed.ncbi.nlm.nih.gov/32813610/) | 2020 | ECA | J Clin Oncol | COG AALL0434: nelarabina en LLA-T recién diagnosticada |
| [27114587](https://pubmed.ncbi.nlm.nih.gov/27114587/) | 2016 | ECA | J Clin Oncol | AALL0232: dexametasona y metotrexato a dosis altas mejoran el resultado en LLA-B de alto riesgo |
| [37276451](https://pubmed.ncbi.nlm.nih.gov/37276451/) | 2023 | Cohorte | Blood Adv | GIMEMA LAL1913: programa con pegaspargasa en LLA de adultos |
| [31030380](https://pubmed.ncbi.nlm.nih.gov/31030380/) | 2019 | Revisión | Drugs | Revisión de pegaspargasa en LLA pediátrica y adulta |
| [40109190](https://pubmed.ncbi.nlm.nih.gov/40109190/) | 2025 | Revisión | Haematologica | Consenso de expertos sobre manejo de eventos adversos de asparaginasa en adultos |
| [40858769](https://pubmed.ncbi.nlm.nih.gov/40858769/) | 2025 | Cohorte | Ann Hematol | Tolerabilidad de pegaspargasa en pacientes ≥55 años (LAL1913) |
| [34228505](https://pubmed.ncbi.nlm.nih.gov/34228505/) | 2021 | Estudio clínico | J Clin Oncol | DFCI 11-001: eficacia y toxicidad de pegaspargasa frente a calaspargasa pegol |
| [27643446](https://pubmed.ncbi.nlm.nih.gov/27643446/) | 2017 | Revisión | Leuk Lymphoma | Reacciones de hipersensibilidad: infusión intravenosa frente a inyección intramuscular |
| [30823860](https://pubmed.ncbi.nlm.nih.gov/30823860/) | 2020 | Reporte de caso | J Oncol Pharm Pract | Hipertrigliceridemia inducida por pegaspargasa |

---

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1151070002 | ONCASPAR 750 U/ML POLVO PARA SOLUCION INYECTABLE Y PARA PERFUSION | POLVO PARA SOLUCIÓN INYECTABLE Y PARA PERFUSIÓN | Les Laboratoires Servier | Comercializada |
| 1151070001 | ONCASPAR 750 U/ml SOLUCION INYECTABLE Y PARA PERFUSION | SOLUCIÓN INYECTABLE Y PARA PERFUSIÓN | Les Laboratoires Servier | Autorizada, no comercializada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Las autorizaciones de la tabla pertenecen a Les Laboratoires Servier.

<!-- review:begin es-lic-20261201s-pegaspargase-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Ambas autorizaciones están vigentes y pertenecen a Les Laboratoires Servier." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-pegaspargase-1 -->

---

<!-- review:begin es-lsmpc-20261225-pegaspargase-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ONCASPAR 750 U/ML POLVO PARA SOLUCION INYECTABLE Y PARA PERFUSION (número de registro 1151070002), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Oncaspar está indicado como parte del tratamiento antineoplásico combinado de la leucemia linfoblástica aguda (LLA) en pacientes pediátricos desde recién nacidos hasta adolescentes de 18 años de edad, así como en pacientes adultos.

Fuente: [ONCASPAR 750 U/ML POLVO PARA SOLUCION INYECTABLE Y PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1151070002/FT_1151070002.html), sección 4.1 Indicaciones terapéuticas; número de registro 1151070002; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-pegaspargase-1 -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Agente antineoplásico enzimático (asparaginasa pegilada); actúa por depleción de asparagina, no como citotóxico convencional de ADN |
| Riesgo de Mielosupresión | Bajo como agente individual (la mielosupresión proviene sobre todo de los fármacos asociados en los regímenes) |
| Clasificación de Emetogenicidad | Baja |
| Items de Monitoreo | Función hepática (bilirrubina, transaminasas), amilasa/lipasa, triglicéridos y colesterol, glucemia, parámetros de coagulación (fibrinógeno, antitrombina), actividad de asparaginasa |
| Protección en Manejo | Seguir las regulaciones de manejo de fármacos citotóxicos; consultar las advertencias y precauciones del prospecto |

Las clasificaciones de mielosupresión y emetogenicidad no figuran en los datos compilados y reflejan conocimiento general de la clase. Deben confirmarse en el prospecto.

---

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se registraron 378 interacciones. Las 20 primeras listadas son de nivel moderado, entre ellas acarbosa, doxiciclina, hidrocortisona, albiglutida, alogliptina, metformina, bupropión, triamcinolona, ácido acetilsalicílico, dexametasona, betametasona, tetraciclina, budesonida, canagliflozina, ácido quenodesoxicólico, clorpropamida, claritromicina, dapagliflozina, saxagliptina y dulaglutida. Destacan los antidiabéticos y los corticoides, coherentes con la hiperglucemia asociada a pegaspargasa.
- **Toxicidades descritas en la literatura**: hepatotoxicidad, pancreatitis, trombosis, hipertrigliceridemia, hiperglucemia y reacciones de hipersensibilidad, con mayor riesgo en adultos mayores, personas con obesidad y adolescentes/adultos jóvenes.

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Existen varios ensayos de Fase 3 completados (como NCT00967057 y NCT00103285) con regímenes que incluyen pegaspargasa, lo que respalda un nivel de evidencia L1. Sin embargo, la predicción confirma el uso ya establecido y no aporta una indicación nueva, y la toxicidad exige vigilancia estrecha.

**Para avanzar se necesita:**
- Datos oficiales del prospecto de la AEMPS (advertencias, contraindicaciones e indicaciones aprobadas).
- Datos detallados del mecanismo de acción (MOA).
- Plan de monitoreo de toxicidades asociadas a asparaginasa, con especial atención a adultos mayores.
- Tener en cuenta que otras predicciones del modelo tienen respaldo débil o nulo: la leucemia linfocítica crónica, el linfoma folicular y la deficiencia de metilcobalamina cblE son solo predicciones (L5, Hold). El linfoma NK/T extranodal muestra actividad en la literatura con regímenes de pegaspargasa y debería evaluarse como indicación propia con ensayos específicos.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Oncaspar (pegaspargase) prescribing information, Servier Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ac7b6a6f-6ddb-48c6-8088-d8a8e3fea6ce) |
| 2026-12-01 | «ambas vigentes» → solo titular | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ONCASPAR 750 U/ML POLVO PARA SOLUCION INYECTABLE Y PARA PERFUSION | Sección con fuente añadida | [ONCASPAR 750 U/ML POLVO PARA SOLUCION INYECTABLE Y PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1151070002/FT_1151070002.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

