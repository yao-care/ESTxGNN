---
layout: default
title: Topotecan
parent: Solo predicción del modelo (L5)
nav_order: 806
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
monitor_inn: "topotecan"
predicted_indications: ["female breast carcinoma", "adult germ cell tumor"]
description: "Topotecan: nueva indicación predicha, Carcinoma de mama femenino (female breast carcinoma) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 9 (comercializadas: 3; autorizadas no comercializadas: 2)"
---

# Topotecan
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

## Topotecan: Carcinoma de mama femenino (female breast carcinoma)
{: .text-alpha }

## Resumen en Una Frase

Topotecan es un inhibidor de la topoisomerasa I utilizado originalmente en el tratamiento del cáncer de ovario.
El modelo TxGNN predice que podría ser efectivo para **carcinoma de mama femenino**,
con **3 ensayos clínicos** (todos de fase temprana o terminados sin resultados interpretables) y **20 publicaciones** que actualmente respaldan esta dirección de forma limitada.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Carcinoma de mama femenino (female breast carcinoma) |
| Puntaje de Predicción TxGNN | 0.9992 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 3 de 9; autorizadas no comercializadas: 2; revocadas o suspendidas: 4) |
| Número de Autorizaciones | 9 (comercializadas: 3) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Topotecan (traducción no oficial): «La topoisomerasa I alivia la tensión torsional del ADN induciendo roturas reversibles de cadena sencilla. El topotecán se une al complejo topoisomerasa I-ADN e impide la religación de estas roturas de cadena sencilla. Se cree que la citotoxicidad del topotecán se debe al daño del ADN de doble cadena producido durante la síntesis de ADN, cuando las enzimas de replicación interactúan con el complejo ternario formado por el topotecán, la topoisomerasa I y el ADN.» Texto original en inglés: "Topoisomerase I relieves torsional strain in DNA by inducing reversible single-strand breaks. Topotecan binds to the topoisomerase I-DNA complex and prevents re-ligation of these single-strand breaks. The cytotoxicity of topotecan is thought to be due to double-strand DNA damage produced during DNA synthesis, when replication enzymes interact with the ternary complex formed by topotecan, topoisomerase I, and DNA." ([DailyMed: Hycamtin (topotecan) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b23b46f5-c276-47f5-8bbd-940680b3f579), versión del 2023-09-18; consultado el 2026-11-19). Según la información conocida, topotecan es un inhibidor de la topoisomerasa I que provoca roturas de cadena sencilla en el ADN y daño asociado a la replicación en células tumorales en proliferación. Su eficacia en cáncer de ovario está establecida, y mecanísticamente podría ser aplicable a otros tumores de rápida proliferación, como el cáncer de mama.

Hay cierto respaldo preclínico: un estudio (PMID 37987734) sugiere que la inhibición de la topoisomerasa 1 genera letalidad sintética en cánceres dependientes de MYC mediante acumulación anómala de bucles R, incluyendo líneas celulares de cáncer de mama. También se sabe que la proteína de resistencia del cáncer de mama (BCRP/ABCG2) expulsa topotecan de la célula y constituye un posible mecanismo de resistencia.

Sin embargo, la evidencia clínica directa es débil. Un ensayo de fase II con topotecan en infusión continua en cáncer de mama avanzado y pulmón no microcítico (PMID 9413954) no mostró evidencia de mayor eficacia. El puntaje de 0.9992 es una predicción computacional y no sustituye a la evidencia clínica.

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00006032](https://clinicaltrials.gov/study/NCT00006032) | Fase 2 | Terminado | No disponible | Topotecan a dosis intensiva con ifosfamida/mesna y etopósido (TIME), seguido de rescate con células madre autólogas en cáncer de mama metastásico. Terminado sin datos interpretables de eficacia |
| [NCT02419495](https://clinicaltrials.gov/study/NCT02419495) | Fase 1 | Terminado | 221 | Seguridad de selinexor combinado con varias quimioterapias o inmunoterapias (topotecan es una de ellas) en tumores avanzados; la señal específica en mama no puede aislarse |
| [NCT06840886](https://clinicaltrials.gov/study/NCT06840886) | Fase 1 | Reclutando | 426 | Estudio de primera administración en humanos de PHST001 en tumores sólidos avanzados; relación con topotecan poco clara y sin resultados |

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [9413954](https://pubmed.ncbi.nlm.nih.gov/9413954/) | 1997 | Ensayo fase 2 | Br J Cancer | Topotecan en infusión continua en cáncer de mama y pulmón no microcítico avanzados: sin evidencia de mayor eficacia |
| [11455218](https://pubmed.ncbi.nlm.nih.gov/11455218/) | 2001 | Estudio piloto | Onkologie | Topotecan como quimioterapia primaria en metástasis cerebrales de cáncer de mama |
| [9425961](https://pubmed.ncbi.nlm.nih.gov/9425961/) | 1997 | Revisión | Semin Oncol | Papel potencial de topotecan en cáncer de mama avanzado |
| [9445630](https://pubmed.ncbi.nlm.nih.gov/9445630/) | 1997 | Revisión | Gynakol Geburtshilfliche Rundsch | Nuevos fármacos en el tratamiento del carcinoma de mama |
| [7910993](https://pubmed.ncbi.nlm.nih.gov/7910993/) | 1994 | Revisión | World J Surg | Manejo del cáncer de mama metastásico |
| [37987734](https://pubmed.ncbi.nlm.nih.gov/37987734/) | 2023 | Preclínico | Cancer Res | La inhibición de topoisomerasa 1 induce letalidad sintética en cáncer dependiente de MYC |
| [10472342](https://pubmed.ncbi.nlm.nih.gov/10472342/) | 1999 | Preclínico | Anticancer Res | Eficacia de doxorrubicina, cisplatino, irinotecán y topotecan en xenoinjertos de colon, pulmón y mama |
| [10930538](https://pubmed.ncbi.nlm.nih.gov/10930538/) | 2000 | Preclínico | Biochem Pharmacol | Expresión de BCRP en células de mama resistentes a topotecan |
| [25236865](https://pubmed.ncbi.nlm.nih.gov/25236865/) | 2015 | Revisión | AAPS J | Papel de BCRP/ABCG2 en el transporte de fármacos, incluido topotecan |
| [39657238](https://pubmed.ncbi.nlm.nih.gov/39657238/) | 2024 | Preclínico | ACS Appl Mater Interfaces | Nanopartículas biomiméticas de topotecan y oligonucleótido antisentido de VEGF en cáncer de mama metastásico |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 10633002 | TOPOTECAN HOSPIRA 4 MG/4 ML CONCENTRADO PARA SOLUCION PARA PERFUSION | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Pfizer Europe Ma Eeig | Comercializada |
| 96027001 | HYCAMTIN 4 mg POLVO CONCENTRADO PARA SOLUCION PARA PERFUSION | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Sandoz Pharmaceuticals D.D. | Comercializada |
| 76570 | TOPOTECAN ACCORD 1 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Accord Healthcare S.L.U. | Comercializada |
| 96027006 | HYCAMTIN 0,25 mg CAPSULAS DURAS | CÁPSULA DURA | Sandoz Pharmaceuticals D.D. | Autorizada, no comercializada |
| 96027007 | HYCAMTIN 1 mg CAPSULAS DURAS | CÁPSULA DURA | Sandoz Pharmaceuticals D.D. | Autorizada, no comercializada |
| 09536001 | TOPOTECAN ACTAVIS 1mg POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Actavis Group Ptc Ehf. | Revocada |
| 09536002 | TOPOTECAN ACTAVIS 4 mg POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Actavis Group Ptc Ehf. | Revocada |
| 78445 | TOPOTECAN FARMALIDER 1 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Farmalider S.A. | Revocada |
| 78428 | TOPOTECAN FARMALIDER 4 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Farmalider S.A. | Revocada |

Se muestran las 9 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Las otras corresponden a Topotecan Farmalider (1 mg y 4 mg), Topotecan Hospira 4 mg/4 ml y Topotecan Accord 1 mg/ml.

<!-- review:begin es-lic-20261105-topotecan-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Hay 9 autorizaciones vigentes en total (todas de monofármaco); la tabla muestra las 5 principales. Las otras corresponden a Topotecan Farmalider (1 mg y 4 mg), Topotecan Hospira 4 mg/4 ml y Topotecan Accord 1 mg/ml." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-topotecan-1 -->

<!-- review:begin es-lsmpc-20261225-topotecan-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TOPOTECAN ACCORD 1 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION (número de registro 76570), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Topotecán en monoterapia está indicado para el tratamiento de:
> • pacientes con carcinoma de ovario metastásico después del fracaso del tratamiento de primera línea o posterior.
> • pacientes con carcinoma microcítico de pulmón \[CPMC\] recidivante para los que el re-tratamiento con la pauta terapéutica de primera línea no se considera apropiado (ver sección 5.1).

Fuente: [TOPOTECAN ACCORD 1 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/76570/FT_76570.html), sección 4.1 Indicaciones terapéuticas; número de registro 76570; ficha técnica actualizada: 2025-11-13; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-topotecan-1 -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Citotóxico convencional (inhibidor de la topoisomerasa I, clase camptotecinas) |
| Riesgo de Mielosupresión | Alto (el grafo de conocimiento asocia el fármaco con contraindicación en trombocitopenia, neutropenia, agranulocitosis y anemia) |
| Clasificación de Emetogenicidad | Baja a moderada (según la categoría general del fármaco) |
| Items de Monitoreo | Hemograma completo con diferencial, función hepática y renal, función pulmonar si hay síntomas respiratorios |
| Protección en Manejo | Debe seguir las regulaciones de manejo de fármacos citotóxicos |

## Consideraciones de Seguridad

- **Contraindicaciones o condiciones de riesgo (según el grafo de conocimiento, no el prospecto)**: trombocitopenia, neutropenia, agranulocitosis, anemia (incluida la macrocítica), enfermedad pulmonar intersticial, fibrosis pulmonar (incluida la posinflamatoria), enfermedad diarreica y deterioro de la función renal.
- **Interacciones farmacológicas**: se registraron 296 interacciones. Las de mayor gravedad incluyen:
  - **Mayor**: deferiprona y samario (153Sm) lexidronam (riesgo de mielosupresión aditiva).
  - **Moderada**: eliglustat, rolapitant, iobenguano (I-131), palifermina, cloruro de estroncio Sr-89 e ibritumomab tiuxetán.
  - **Menor**: levofloxacino y cafeína.

Las advertencias y contraindicaciones oficiales del prospecto no están disponibles; consultar el prospecto de la AEMPS.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
El puntaje de TxGNN es muy alto, pero la evidencia clínica es escasa: los ensayos son de fase temprana o terminados sin resultados, y el único estudio de fase II relevante en mama no mostró mayor eficacia. El perfil de toxicidad hematológica es considerable y no hay datos oficiales de seguridad.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de la AEMPS (advertencias y contraindicaciones oficiales).
- Completar los datos del mecanismo de acción desde DrugBank.
- Revisar sistemáticamente los estudios clínicos de topotecan en cáncer de mama (incluidos los subtipos, p. ej., triple negativo y metástasis cerebrales).
- Definir si existe un subgrupo o combinación que justifique un ensayo de fase 2 (p. ej., tumores dependientes de MYC o con baja expresión de BCRP).
- Plan de monitoreo hematológico y de seguridad pulmonar y gastrointestinal para poblaciones específicas.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "Hay 9 autorizaciones vigentes en total (todas de monofármaco); la tabla muestra las 5 principales" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Hycamtin (topotecan) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b23b46f5-c276-47f5-8bbd-940680b3f579) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TOPOTECAN ACCORD 1 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION | Sección con fuente añadida | [TOPOTECAN ACCORD 1 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/76570/FT_76570.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

