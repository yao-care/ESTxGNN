---
layout: default
title: Selumetinib
parent: Solo predicción del modelo (L5)
nav_order: 731
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "SELUMETINIB"
predicted_indications: ["familial generalized lentiginosis", "gastrocutaneous syndrome", "rhabdoid tumor", "congenital multiple café-au-lait macules-increased sister chromatid exchange syndrome", "acromelanosis", "Moynahan syndrome", "leukonychia totalis-acanthosis-nigricans-like lesions-abnormal hair syndrome", "osteopathia striata-pigmentary dermopathy-white forelock syndrome", "peripheral nerve schwannoma", "trigeminal schwannoma"]
description: "Selumetinib: nueva indicación predicha, Lentiginosis generalizada familiar (familial generalized lentiginosis) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 4 (comercializadas: 2; autorizadas no comercializadas: 2)"
---

# Selumetinib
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

## Selumetinib: Lentiginosis generalizada familiar (familial generalized lentiginosis)
{: .text-alpha }

## Resumen en Una Frase

Selumetinib es un inhibidor de MEK1/2 comercializado en España (KOSELUGO), originalmente utilizado para el tratamiento de la neurofibromatosis.
El modelo TxGNN predice que podría ser efectivo para **lentiginosis generalizada familiar** (puntaje 0,9996), pero **no hay ensayos clínicos ni publicaciones** que respalden esta predicción concreta; se trata únicamente de una predicción del modelo.
Entre las demás predicciones de alto puntaje, la mejor respaldada es el **schwannoma de nervio periférico** (3 ensayos clínicos y 6 publicaciones), que se comenta como alternativa de priorización.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Lentiginosis generalizada familiar (familial generalized lentiginosis) |
| Puntaje de Predicción TxGNN | 0.9996 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 4; autorizadas no comercializadas: 2) |
| Número de Autorizaciones | 4 (comercializadas: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Selumetinib (traducción no oficial): «El selumetinib es un inhibidor de las cinasas 1 y 2 de la proteína cinasa activada por mitógenos (MEK1/2). Las proteínas MEK1/2 son reguladores ascendentes de la vía de la cinasa relacionada con señales extracelulares (ERK). Tanto MEK como ERK son componentes fundamentales de la vía RAF-MEK-ERK regulada por RAS, que con frecuencia está activada en distintos tipos de cáncer.» Texto original en inglés: "Selumetinib is an inhibitor of mitogen-activated protein kinase kinases 1 and 2 (MEK1/2). MEK1/2 proteins are upstream regulators of the extracellular signal-related kinase (ERK) pathway. Both MEK and ERK are critical components of the RAS-regulated RAF-MEK-ERK pathway, which is often activated in different types of cancers." ([DailyMed: Koselugo (selumetinib) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7d042c61-f28f-4ab5-ab10-d7558c0d49ff), versión del 2026-05-26; consultado el 2026-11-19). Según la información conocida, selumetinib es un inhibidor de MEK1/2 de la vía RAS/RAF/MEK/ERK. Su eficacia en la neurofibromatosis (tumores del tipo neurofibroma plexiforme) ha sido comprobada y es la base de su comercialización.

Los síndromes de lentiginosis pigmentaria suelen implicar una desregulación de la vía RAS/MAPK, que es una diana plausible de la inhibición de MEK. Además, las manchas café con leche y otros rasgos pigmentarios son característicos de la neurofibromatosis, lo que explica la cercanía fenotípica que probablemente capta el modelo.

Sin embargo, este vínculo es solo conceptual: no se aportaron ensayos ni literatura que lo sustenten, y la similitud con la indicación original no ha sido evaluada. La predicción debe considerarse una hipótesis.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para lentiginosis generalizada familiar.

*Nota sobre otras predicciones con evidencia (no son la indicación principal de este informe):*

| Número de Ensayo | Indicación | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|------|---------|
| [NCT03095248](https://clinicaltrials.gov/study/NCT03095248) | Schwannoma de nervio periférico (NF2) | Fase 2 | Terminado | 10 | Selumetinib en tumores relacionados con NF2; terminado con solo 10 participantes, con poca potencia estadística |
| [NCT07707947](https://clinicaltrials.gov/study/NCT07707947) | Schwannoma de nervio periférico (NF2-SWN) | Fase 2 | Aún no recluta | 20 | Estudio de brazo único de un inhibidor de MEK1/2 en schwannomatosis relacionada con NF2; sin resultados |
| [NCT07713745](https://clinicaltrials.gov/study/NCT07713745) | Schwannoma de nervio periférico (NF2-SWN) | Fase 2 | Aún no recluta | 200 | Plataforma adaptativa (PRIME-NF2); inclusión de selumetinib no confirmada |
| [NCT03155620](https://clinicaltrials.gov/study/NCT03155620) | Tumor rabdoide | Fase 2 | Activo, sin reclutar | 1377 | Protocolo paraguas Pediatric MATCH; apoyo indirecto y no específico |

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para lentiginosis generalizada familiar.

*Literatura de las predicciones alternativas:*

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [37906356](https://pubmed.ncbi.nlm.nih.gov/37906356/) | 2023 | Revisión | Current Oncology Reports | Manejo de tumores del sistema nervioso central y periférico en neurofibromatosis; papel de los inhibidores de MEK |
| [37046591](https://pubmed.ncbi.nlm.nih.gov/37046591/) | 2023 | Consenso de expertos/Revisión | Cancers | Recomendaciones EURACAN para tumores de nervios periféricos y craneales; evidencia escasa por la rareza |
| [38058737](https://pubmed.ncbi.nlm.nih.gov/38058737/) | 2023 | Reporte de caso | Mol Ther Methods Clin Dev | Respuesta parcial a selumetinib en un ependimoma asociado a NF2 |
| [38216572](https://pubmed.ncbi.nlm.nih.gov/38216572/) | 2024 | Preclínico | Nature Communications | Interacciones entre supresores tumorales NF1/NF2 en la desdiferenciación de tumores de células de Schwann y resistencia al tratamiento |
| [25638158](https://pubmed.ncbi.nlm.nih.gov/25638158/) | 2015 | Preclínico | Oncotarget | Importancia de la vía MAPK en tumores teratoides/rabdoides atípicos tras alterar LIN28 |
| [33835000](https://pubmed.ncbi.nlm.nih.gov/33835000/) | 2020 | Reporte de caso | Acta Dermatovenerol Croat | Neurofibroma plexiforme sin neurofibromatosis tipo 1 |
| [40861330](https://pubmed.ncbi.nlm.nih.gov/40861330/) | 2025 | Reporte de caso | Surgical Case Reports | Manejo quirúrgico de un schwannoma mediastínico gigante asociado a NF1 |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1211552001 | KOSELUGO 10 mg CAPSULAS DURAS | CÁPSULA DURA | Astrazeneca Ab | Comercializada |
| 1211552002 | KOSELUGO 25 mg CAPSULAS DURAS | CÁPSULA DURA | Astrazeneca Ab | Comercializada |
| 1211552004 | KOSELUGO 7,5 MG GRANULADO EN CAPSULA PARA ABRIR | GRANULADO EN ENVASE UNIDOSIS | Astrazeneca Ab | Autorizada, no comercializada |
| 1211552003 | KOSELUGO 5 MG GRANULADO EN CAPSULA PARA ABRIR | GRANULADO EN ENVASE UNIDOSIS | Astrazeneca Ab | Autorizada, no comercializada |

Se muestran las 4 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Titular: AstraZeneca AB. Las autorizaciones de la tabla son de monofármaco.

<!-- review:begin es-lic-20261201s-selumetinib-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Las cuatro autorizaciones son de monofármaco y están vigentes." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-selumetinib-1 -->

<!-- review:begin es-lsmpc-20261225-selumetinib-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de KOSELUGO 10 mg CAPSULAS DURAS (número de registro 1211552001), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Koselugo en monoterapia está indicado para el tratamiento de pacientes adultos y pediátricos a partir de 3 años de edad con neurofibromatosis de tipo 1 (NF1) que presenten neurofibromas plexiformes (NP) sintomáticos e inoperables.

Fuente: [KOSELUGO 10 mg CAPSULAS DURAS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1211552001/FT_1211552001.html), sección 4.1 Indicaciones terapéuticas; número de registro 1211552001; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-selumetinib-1 -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Terapia dirigida (inhibidor de MEK1/2) |
| Riesgo de Mielosupresión | Consultar las advertencias y precauciones del prospecto |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Consultar las advertencias y precauciones del prospecto |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 84 interacciones; en la muestra revisada destacan las de nivel **Mayor** con aprepitant, dexametasona, claritromicina y cobicistat (posiblemente relacionadas con el metabolismo por CYP3A4, a confirmar en el prospecto). Entre las de nivel **Moderado** figuran ácido acetilsalicílico, cimetidina, clotrimazol, deferasirox, apixabán, dipiridamol, cilostazol, abciximab, bivalirudina, cangrelor, caplacizumab, betrixabán y antitrombina III humana. Muchas de ellas son antitrombóticos o antiagregantes, por lo que conviene vigilar el riesgo hemorrágico.

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para lentiginosis generalizada familiar es solo del modelo (nivel L5), sin ensayos ni literatura, y los datos de seguridad de la ficha técnica no están disponibles. Si se desea priorizar una línea con respaldo, el schwannoma de nervio periférico (NF2) es más prometedor (nivel L3, ensayos de Fase 2 en curso o terminados), aunque su evidencia sigue siendo temprana.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de AEMPS (advertencias y contraindicaciones), un requisito bloqueante para el cribado de seguridad
- Completar los datos del mecanismo de acción desde DrugBank
- Revisión de literatura específica sobre lentiginosis generalizada familiar y su base molecular (vía RAS/MAPK)
- Evaluar la similitud con la indicación original y la compatibilidad de vías de administración
- Valorar si procede reorientar el análisis hacia el schwannoma de nervio periférico y seguir los resultados de los ensayos NCT07707947 y NCT07713745

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Koselugo (selumetinib) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7d042c61-f28f-4ab5-ab10-d7558c0d49ff) |
| 2026-12-01 | «las cuatro vigentes» → sin estado | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de KOSELUGO 10 mg CAPSULAS DURAS | Sección con fuente añadida | [KOSELUGO 10 mg CAPSULAS DURAS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1211552001/FT_1211552001.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

