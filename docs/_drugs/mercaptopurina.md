---
layout: default
title: Mercaptopurina
parent: Evidencia moderada (L3-L4)
nav_order: 675
evidence_level: L3
indication_count: 8
drugbank_id: DB01033
monitor_inn: "Mercaptopurine"
predicted_indications: ["myeloid leukemia", "chronic lymphocytic leukemia/small lymphocytic lymphoma with immunoglobulin heavy chain variable-region gene somatic hypermutation", "pregerminal center chronic lymphocytic leukemia/small lymphocytic lymphoma", "pulmonary blastoma", "Hodgkins lymphoma", "primary pulmonary lymphoma", "small cell lung carcinoma", "well-differentiated fetal adenocarcinoma of the lung"]
last_modified_at: 2026-12-25
description: "Mercaptopurina: nueva indicación predicha, leucemia mieloide (myeloid leukemia) (nivel de evidencia L3). En España, autorizaciones de la AEMPS: 5 (comercializadas: 3; autorizadas no comercializadas: 1)"
---

# Mercaptopurina
{: .fs-9 }

Nivel de evidencia: **L3** | Indicaciones predichas: **8** 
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

## Mercaptopurina: leucemia mieloide (myeloid leukemia)
{: .text-alpha }

## Resumen en Una Frase

Mercaptopurina es un antimetabolito análogo de las purinas que cuenta con autorizaciones locales en España. El modelo TxGNN predice que podría ser eficaz para **leucemia mieloide (myeloid leukemia)**, con **15 ensayos clínicos** y **20 publicaciones** recuperados, la mayoría de ellos centrados en leucemia promielocítica aguda (LPA), donde la mercaptopurina forma parte del tratamiento de mantenimiento, y no en un estudio aislado del fármaco.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | leucemia mieloide (myeloid leukemia) |
| Puntaje de Predicción TxGNN | 0.9994 |
| Nivel de Evidencia | L3 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 3 de 5; autorizadas no comercializadas: 1; revocadas o suspendidas: 1) |
| Número de Autorizaciones | 5 (comercializadas: 3) |
| Decisión Recomendada | Proceed with Guardrails |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Mercaptopurina (traducción no oficial): «La mercaptopurina es un análogo de las purinas que experimenta transporte y activación intracelulares para formar metabolitos, entre ellos los nucleótidos de tioguanina (TGN). La incorporación de los TGN al ADN o al ARN da lugar a la detención del ciclo celular y a la muerte celular.» Texto original en inglés: "Mercaptopurine is a purine analog that undergoes intracellular transport and activation to form metabolites including thioguanine nucleotides (TGNs). Incorporation of TGNs into DNA or RNA results in cell-cycle arrest and cell death." ([DailyMed: mercaptopurine prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a366cf3-91f0-4aa4-8f34-a7a27cad8f15), versión del 2026-07-22; consultado el 2026-12-21). Según la información conocida, la mercaptopurina es un antimetabolito purínico: se convierte en nucleótidos de tioguanina que se incorporan al ADN y ARN e inhiben la síntesis de novo de purinas, un proceso plausiblemente activo en los blastos mieloides, que proliferan con rapidez.

En la práctica, su papel mejor establecido en enfermedad mieloide es como componente del mantenimiento (junto con metotrexato y ATRA) en la leucemia promielocítica aguda, un subtipo de leucemia mieloide aguda. Los datos recopilados no respaldan actividad como agente único en la leucemia mieloide aguda no promielocítica.

Por ello, la predicción es mecanísticamente coherente, pero la evidencia procede sobre todo de regímenes combinados. Un aspecto de seguridad relevante es la farmacogenómica de NUDT15/TPMT (PMID 34442422), que influye en el riesgo de mielosupresión.

## Evidencia de Ensayos Clínicos

Se muestran los 10 ensayos más relevantes de los 15 recuperados. En la mayoría, la mercaptopurina no es la pregunta aleatorizada.

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00003934](https://clinicaltrials.gov/study/NCT00003934) | Fase 3 | Completado | 420 | ATRA y quimioterapia con o sin trióxido de arsénico en LPA sin tratamiento previo; mercaptopurina y metotrexato en el mantenimiento |
| [NCT05506332](https://clinicaltrials.gov/study/NCT05506332) | Fase 1 | Reclutando | 10 | Venetoclax y 6-mercaptopurina por vía oral en LMA en recaída o refractaria |
| [NCT06199557](https://clinicaltrials.gov/study/NCT06199557) | Fase 1/2 | Reclutando | 48 | Hidroxiurea o 6-mercaptopurina, con ácido valproico, en LMA o SMD de alto riesgo no aptos para terapia estándar |
| [NCT00482833](https://clinicaltrials.gov/study/NCT00482833) | Fase 3 | Completado | 276 | Trióxido de arsénico con ATRA frente a ATRA y antraciclinas (AIDA) en LPA de riesgo no alto |
| [NCT02688140](https://clinicaltrials.gov/study/NCT02688140) | Fase 3 | Completado | 133 | Trióxido de arsénico con ATRA e idarrubicina frente a AIDA en LPA de alto riesgo |
| [NCT00002701](https://clinicaltrials.gov/study/NCT00002701) | Fase 3 | Desconocido | 750 | ATRA con idarrubicina y consolidación intensiva en LPA, con mantenimiento aleatorizado |
| [NCT00866918](https://clinicaltrials.gov/study/NCT00866918) | Fase 3 | Completado | 106 | Tratamiento adaptado al riesgo en LPA pediátrica con trióxido de arsénico |
| [NCT00492856](https://clinicaltrials.gov/study/NCT00492856) | Fase 3 | Completado | 105 | Mantenimiento frente a observación en LPA de riesgo bajo e intermedio |
| [NCT00136084](https://clinicaltrials.gov/study/NCT00136084) | Fase 3 | Completado | 238 | Dos regímenes multiagente con distintas dosis de citarabina en LMA o mielodisplasia |
| [NCT00276601](https://clinicaltrials.gov/study/NCT00276601) | Fase 2 | Completado | No disponible | Estudio piloto de consolidación con trióxido de arsénico en LPA |

## Evidencia de Literatura

Se muestran las publicaciones más relevantes de las 20 recuperadas. No se identificó ningún ensayo aleatorizado centrado en mercaptopurina en leucemia mieloide.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [31283407](https://pubmed.ncbi.nlm.nih.gov/31283407/) | 2019 | ECA fase 3 | J Clin Oncol | Protocolo Interfant-06 en lactantes con leucemia linfoblástica aguda; consolidación de estilo mieloide frente a linfoide (enfermedad distinta) |
| [22715121](https://pubmed.ncbi.nlm.nih.gov/22715121/) | 2012 | Cohorte | Blood | ATRA, idarrubicina y trióxido de arsénico intravenoso como tratamiento inicial en LPA |
| [27275453](https://pubmed.ncbi.nlm.nih.gov/27275453/) | 2016 | Estudio piloto prospectivo | South Asian J Cancer | Terapia metronómica con 6-mercaptopurina oral en LMA de personas mayores |
| [32459546](https://pubmed.ncbi.nlm.nih.gov/32459546/) | 2020 | Estudio retrospectivo | Pediatr Hematol Oncol | Resultados en leucemia mielomonocítica juvenil tras terapia secuencial con citarabina y 6-mercaptopurina |
| [3513537](https://pubmed.ncbi.nlm.nih.gov/3513537/) | 1986 | Estudio clínico | Am J Clin Oncol | Hidroxiurea y 6-mercaptopurina en leucemia granulocítica crónica |
| [12057059](https://pubmed.ncbi.nlm.nih.gov/12057059/) | 2000 | Revisión | Curr Treat Options Oncol | Tratamiento de la LPA con ATRA y quimioterapia |
| [33183436](https://pubmed.ncbi.nlm.nih.gov/33183436/) | 2021 | Revisión | J Nanosci Nanotechnol | Nanomedicina de 6-mercaptopurina en el tratamiento de la leucemia |
| [34442422](https://pubmed.ncbi.nlm.nih.gov/34442422/) | 2021 | Revisión | J Pers Med | Importancia de los polimorfismos de NUDT15 en el tratamiento con tiopurinas |
| [39123476](https://pubmed.ncbi.nlm.nih.gov/39123476/) | 2024 | Revisión retrospectiva | Cancers | Observación y manejo de leucemia mielomonocítica juvenil y trastorno mieloproliferativo asociado al síndrome de Noonan |
| [11008002](https://pubmed.ncbi.nlm.nih.gov/11008002/) | 2000 | Revisión | Pharmacol Ther | Bases de la quimioterapia combinada eficaz con antimetabolitos |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 80570 | MERCAPTOPURINA SILVER 50 MG COMPRIMIDOS | COMPRIMIDO | Silver Pharma S.L. | Comercializada |
| 34565 | MERCAPTOPURINA ASPEN 50 MG COMPRIMIDOS | COMPRIMIDO | Aspen Pharma Trading Limited | Comercializada |
| 85931 | MERCAPTOPURINA ZENTIVA 50 MG COMPRIMIDOS EFG | COMPRIMIDO | Zentiva K.S. | Comercializada |
| 11727001 | XALUPRINE 20 mg/ml SUSPENSION ORAL | SOLUCIÓN ORAL | Nova Laboratories Limited | Autorizada, no comercializada |
| 84602 | MERCAPTOPURINA SILVER PHARMA 50 MG COMPRIMIDOS EFG | COMPRIMIDO | Silver Pharma S.L. | Revocada |

Se muestran las 5 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-mercaptopurina-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de MERCAPTOPURINA QUALIX 50 MG COMPRIMIDOS EFG (número de registro 85931), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Mercaptopurina Qualix está indicado para el tratamiento de la leucemia aguda en adultos, adolescentes y niños. Puede utilizarse para:
> • Leucemia linfoblástica aguda (LLA)
> • Leucemia promielocítica aguda (LPA) / leucemia mielógena aguda M3 (LMA M3).

Fuente: [MERCAPTOPURINA QUALIX 50 MG COMPRIMIDOS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/85931/FT_85931.html), sección 4.1 Indicaciones terapéuticas; número de registro 85931; ficha técnica actualizada: 2026-08-07; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-mercaptopurina-1 -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Citotóxico convencional (antimetabolito, análogo de purinas) |
| Riesgo de Mielosupresión | Alto; la supresión de médula ósea es un efecto conocido de las tiopurinas y el riesgo aumenta con variantes de NUDT15/TPMT |
| Clasificación de Emetogenicidad | Baja |
| Items de Monitoreo | Hemograma con diferencial, función hepática y renal; valorar genotipo de NUDT15/TPMT |
| Protección en Manejo | Seguir las normas de manejo de fármacos citotóxicos |

## Consideraciones de Seguridad

- **Farmacogenómica**: los polimorfismos de NUDT15 y TPMT se asocian con mielosupresión grave y pérdida de cabello con tiopurinas (PMID 34442422).

Para el resto de la información de seguridad, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
La mercaptopurina se usa en el mantenimiento de la LPA dentro de varios ensayos de fase 3, pero en esos estudios no se evalúa de forma aislada y no hay evidencia de actividad como agente único en la leucemia mieloide aguda no promielocítica. La evidencia es por tanto indirecta y justifica avanzar solo con salvaguardas.

**Para avanzar se necesita:**
- Revisar los protocolos de los ensayos de LPA para confirmar el papel exacto de la mercaptopurina.
- Seguir los resultados de los estudios en LMA en recaída o refractaria (NCT05506332 y NCT06199557).
- Obtener datos del mecanismo de acción y del prospecto (advertencias y contraindicaciones).
- Definir un plan de monitoreo hematológico y de genotipado de NUDT15/TPMT.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: mercaptopurine prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a366cf3-91f0-4aa4-8f34-a7a27cad8f15) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: mercaptopurine prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a366cf3-91f0-4aa4-8f34-a7a27cad8f15) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de MERCAPTOPURINA QUALIX 50 MG COMPRIMIDOS EFG | Sección con fuente añadida | [MERCAPTOPURINA QUALIX 50 MG COMPRIMIDOS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/85931/FT_85931.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

