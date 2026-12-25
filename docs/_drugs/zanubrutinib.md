---
layout: default
title: Zanubrutinib
parent: Solo predicción del modelo (L5)
nav_order: 864
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
monitor_inn: "ZANUBRUTINIB"
predicted_indications: ["myeloid leukemia", "vertebral anomalies and variable endocrine and T-cell dysfunction", "ganglioneuroblastoma (disease)", "retroperitoneal neoplasm", "Ewing sarcoma", "neuroblastoma"]
description: "Zanubrutinib: nueva indicación predicha, Leucemia mieloide (myeloid leukemia) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 4 (comercializadas: 2; autorizadas no comercializadas: 2)"
---

# Zanubrutinib
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **6** 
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

## Zanubrutinib: Leucemia mieloide (myeloid leukemia)
{: .text-alpha }

## Resumen en Una Frase

Zanubrutinib es un inhibidor de la tirosina quinasa de Bruton (BTK), utilizado originalmente para el tratamiento del linfoma de células del manto y otras neoplasias de células B.
El modelo TxGNN predice que podría ser efectivo para **leucemia mieloide**, pero la evidencia directa es muy limitada: **1 ensayo clínico** (de relevancia baja, centrado en otro fármaco) y publicaciones que tratan sobre neoplasias de células B, no sobre leucemia mieloide.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Leucemia mieloide (myeloid leukemia) |
| Puntaje de Predicción TxGNN | 0.9965 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 4; autorizadas no comercializadas: 2) |
| Número de Autorizaciones | 4 (comercializadas: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Zanubrutinib (traducción no oficial): «El zanubrutinib es un inhibidor de molécula pequeña de la tirosina cinasa de Bruton (BTK). El zanubrutinib forma un enlace covalente con un residuo de cisteína en el sitio activo de la BTK, lo que provoca la inhibición de la actividad de la BTK. La BTK es una molécula de señalización de las vías del receptor de antígenos de los linfocitos B (BCR) y de los receptores de citocinas.» Texto original en inglés: "Zanubrutinib is a small-molecule inhibitor of Bruton's tyrosine kinase (BTK). Zanubrutinib forms a covalent bond with a cysteine residue in the BTK active site, leading to inhibition of BTK activity. BTK is a signaling molecule of the B-cell antigen receptor (BCR) and cytokine receptor pathways." ([DailyMed: Brukinsa (zanubrutinib) prescribing information, BeOne Medicines USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3e08fe23-d70e-424c-bc51-1222e320f902), versión del 2026-09-04; consultado el 2026-11-19). Según la información conocida, zanubrutinib es un inhibidor de BTK de segunda generación con alta selectividad, cuya eficacia en neoplasias de células B (linfoma de células del manto, leucemia linfocítica crónica/linfoma linfocítico de células pequeñas, macroglobulinemia de Waldenström) está respaldada por la literatura.

BTK se expresa también en células de linaje mieloide y participa en vías de señalización independientes del receptor de células B (por ejemplo, receptores tipo Toll y quimiocinas), que podrían favorecer la supervivencia de células de leucemia mieloide aguda o crónica. Por ello existe una justificación mecanística en principio.

Sin embargo, es importante ser prudente: la literatura aportada se refiere a neoplasias de células B, no a leucemia mieloide. El puntaje alto de TxGNN (0.9965) proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica, y **no constituye evidencia clínica**.

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT05665530](https://clinicaltrials.gov/study/NCT05665530) | Fase 1 | Completado | 86 | Estudio de escalada de dosis de PRT2527 (inhibidor de CDK9) en monoterapia y en combinación con zanubrutinib o venetoclax en neoplasias hematológicas en recaída/refractarias. Evalúa seguridad y eficacia preliminar; no aporta evidencia directa de zanubrutinib en leucemia mieloide (relevancia baja). |

## Evidencia de Literatura

Las publicaciones disponibles se refieren principalmente a neoplasias de células B y no abordan leucemia mieloide de forma directa.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [39647999](https://pubmed.ncbi.nlm.nih.gov/39647999/) | 2025 | ECA (Fase 3) | J Clin Oncol | SEQUOIA: zanubrutinib frente a bendamustina + rituximab en LLC/LLCP sin tratamiento previo, seguimiento a 5 años |
| [36400069](https://pubmed.ncbi.nlm.nih.gov/36400069/) | 2023 | Ensayo Fase 2 | Lancet Haematol | Zanubrutinib en neoplasias de células B previamente tratadas con intolerancia a otros inhibidores de BTK |
| [40334067](https://pubmed.ncbi.nlm.nih.gov/40334067/) | 2025 | Ensayo clínico/análisis agrupado | Blood Adv | Buena tolerabilidad y eficacia en LLC/LLCP con intolerancia a ibrutinib/acalabrutinib |
| [40829104](https://pubmed.ncbi.nlm.nih.gov/40829104/) | 2026 | Análisis agrupado de ensayos | Blood Adv | Eficacia y seguridad en LLC/LLCP con del(17p) y/o mutación de TP53 (N = 301) |
| [34959482](https://pubmed.ncbi.nlm.nih.gov/34959482/) | 2021 | Revisión | Pharmaceutics | Papel de los inhibidores de tirosina quinasa en leucemias crónicas (LMC y LLC) |
| [36402930](https://pubmed.ncbi.nlm.nih.gov/36402930/) | 2023 | Revisión | Leukemia | Manejo de la macroglobulinemia de Waldenström con inhibidores de BTK |
| [37150651](https://pubmed.ncbi.nlm.nih.gov/37150651/) | 2023 | Revisión/análisis de seguridad | Clin Lymphoma Myeloma Leuk | Reactivación del virus de la hepatitis B en pacientes tratados con inhibidores de BTK |
| [42192981](https://pubmed.ncbi.nlm.nih.gov/42192981/) | 2026 | Revisión | Cancers | Paradoja inmunológica de los inhibidores de BTK en LLC: hipogammaglobulinemia y riesgo de infección |
| [36325357](https://pubmed.ncbi.nlm.nih.gov/36325357/) | 2022 | Reporte de caso | Front Immunol | Caso de coexistencia de macroglobulinemia de Waldenström y leucemia linfoblástica aguda B |
| [42259539](https://pubmed.ncbi.nlm.nih.gov/42259539/) | 2026 | Reporte de caso | Ann Clin Lab Sci | Caso de LLC/LLCP compuesto con linfoma linfoplasmocítico y neuropatía anti-MAG |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1211576001IP | BRUKINSA 80 MG CAPSULAS DURAS | CÁPSULA DURA | Beone Medicines Ireland Limited | Comercializada |
| 1211576002 | BRUKINSA 160 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Beone Medicines Ireland Limited | Comercializada |
| 1211576001IP1 | BRUKINSA 80 MG CAPSULAS DURAS | CÁPSULA DURA | Beone Medicines Ireland Limited | Autorizada, no comercializada |
| 1211576001 | BRUKINSA 80 MG CAPSULAS DURAS | CÁPSULA DURA | Beone Medicines Ireland Limited | Autorizada, no comercializada |

Se muestran las 4 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lic-20261201s-zanubrutinib-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Las cuatro autorizaciones están vigentes." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-zanubrutinib-1 -->

Titular: Beone Medicines Ireland Limited.

<!-- review:begin es-lsmpc-20261225-zanubrutinib-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de BRUKINSA 160 MG COMPRIMIDOS RECUBIERTOS CON PELICULA (número de registro 1211576002), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> BRUKINSA en monoterapia está indicado para el tratamiento de pacientes adultos con macroglobulinemia de Waldenström (MW) que han recibido al menos una terapia previa o como tratamiento de primera línea en pacientes que no son aptos para quimioinmunoterapia.
> BRUKINSA en monoterapia está indicado para el tratamiento de pacientes adultos con linfoma de la zona marginal (LZM) que han recibido al menos una terapia previa con anticuerpos anti-CD20.

Fuente: [BRUKINSA 160 MG COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1211576002/FT_1211576002.html), sección 4.1 Indicaciones terapéuticas; número de registro 1211576002; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-zanubrutinib-1 -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Terapia dirigida (inhibidor de BTK) |
| Riesgo de Mielosupresión | Consultar las advertencias y precauciones del prospecto |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Hemograma, función hepática y renal; según la literatura, vigilar infecciones, hipogammaglobulinemia y reactivación del virus de la hepatitis B |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 100 interacciones en total. Entre las de nivel **Mayor** figuran aprepitant, ácido acetilsalicílico, dexametasona, claritromicina, cobicistat, deferasirox, deferiprona, samario (153Sm) lexidronam, ibritumomab tiuxetán y tositumomab (I-131). Entre las de nivel **Moderado** figuran cimetidina, metreleptina, miconazol, clotrimazol, dexfenfluramina, fenfluramina, fenilbutirato de glicerol, sibutramina, troglitazona y cloruro de estroncio Sr-89.
- **Otras señales de la literatura**: riesgo de reactivación del virus de la hepatitis B y mayor susceptibilidad a infecciones con inhibidores de BTK.

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa casi exclusivamente en el modelo computacional (nivel L4): no hay ensayos ni publicaciones que evalúen zanubrutinib en leucemia mieloide, y la evidencia disponible corresponde a neoplasias de células B.

**Para avanzar se necesita:**
- Datos del mecanismo de acción y estudios preclínicos que demuestren dependencia de BTK en leucemia mieloide (líneas celulares, modelos in vivo)
- Obtener y revisar el prospecto de la AEMPS (advertencias y contraindicaciones), ya que esta información no está disponible
- Ensayos clínicos que evalúen directamente zanubrutinib en leucemia mieloide
- Plan de monitoreo de seguridad (infecciones, hepatitis B, interacciones con inhibidores/inductores de CYP3A)

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Brukinsa (zanubrutinib) prescribing information, BeOne Medicines USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3e08fe23-d70e-424c-bc51-1222e320f902) |
| 2026-12-01 | «las cuatro vigentes» → eliminado | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de BRUKINSA 160 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | Sección con fuente añadida | [BRUKINSA 160 MG COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1211576002/FT_1211576002.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

