---
layout: default
title: Ifosfamida
parent: Solo predicción del modelo (L5)
nav_order: 534
evidence_level: L5
indication_count: 10
drugbank_id: DB01181
monitor_inn: "Ifosfamide"
predicted_indications: ["female breast carcinoma", "unclassified myelodysplastic syndrome", "partial deletion of the long arm of chromosome 5", "refractory cytopenia of childhood", "severe congenital hypochromic anemia with ringed sideroblasts", "aregenerative anemia", "rhabdomyosarcoma (disease)", "myelodysplastic syndrome", "monocytic leukemia", "botryoid-type embryonal rhabdomyosarcoma of the vagina"]
last_modified_at: 2026-12-25
description: "Ifosfamida: nueva indicación predicha, Carcinoma de mama femenino (female breast carcinoma) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 1 (comercializadas: 1)"
---

# Ifosfamida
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

## Ifosfamida: Carcinoma de mama femenino (female breast carcinoma)
{: .text-alpha }

## Resumen en Una Frase

Ifosfamida es un agente alquilante citotóxico que se comercializa en España como polvo para solución de perfusión.
El modelo TxGNN predice que podría ser efectivo para **carcinoma de mama femenino (female breast carcinoma)**,
con **6 ensayos clínicos** (1 de ellos directamente en cáncer de mama metastásico) y **20 publicaciones** recuperadas, en su mayoría estudios de fase 2 antiguos y combinaciones.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Carcinoma de mama femenino (female breast carcinoma) |
| Puntaje de Predicción TxGNN | 0.9991 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Ifosfamida es un profármaco alquilante. Tras su activación hepática (CYP3A4/2B6) genera la mostaza de isofosforamida, que forma enlaces cruzados en el ADN y desencadena apoptosis en células tumorales en proliferación. Los datos compilados para este informe no incluyen una descripción detallada del mecanismo de acción, por lo que esta explicación se basa en el conocimiento farmacológico general.

Este mecanismo citotóxico es plausible en tumores quimiosensibles como algunos cánceres de mama. Existen estudios de fase 2 antiguos con ifosfamida combinada con vinorelbina, etopósido, mitoxantrona o metotrexato/5-fluorouracilo en cáncer de mama avanzado, con tasas de respuesta variables.

Sin embargo, el puntaje alto del modelo (0,9991) no se corresponde con la solidez de la evidencia clínica: no hay ensayos de fase 3 en cáncer de mama y la ifosfamida no es un agente estándar en esta enfermedad. La mayoría de los ensayos la incluyen solo como parte de regímenes de múltiples fármacos.

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00026078](https://clinicaltrials.gov/study/NCT00026078) | Fase 2 | Desconocido | 42 | Docetaxel + ifosfamida como primera línea en cáncer de mama metastásico; directamente relevante, sin control aleatorizado |
| [NCT00006032](https://clinicaltrials.gov/study/NCT00006032) | Fase 2 | Terminado | No informada | Topotecán, ifosfamida/mesna y etopósido en dosis intensivas con rescate de células madre en cáncer de mama metastásico |
| [NCT00012311](https://clinicaltrials.gov/study/NCT00012311) | Fase 2 | Desconocido | No informada | Quimioterapia de alta dosis multiciclo frente a quimioterapia convencional optimizada en cáncer de mama metastásico |
| [NCT00002854](https://clinicaltrials.gov/study/NCT00002854) | Fase 1 | Completado | 33 | Ciclos secuenciales de alta dosis con cisplatino, ciclofosfamida, etopósido e ifosfamida con soporte de células madre; solo viabilidad y toxicidad |
| [NCT00003086](https://clinicaltrials.gov/study/NCT00003086) | Fase 1/2 | Terminado | 12 | Samario-153 con doble trasplante autólogo en cáncer de mama estadio IV; ifosfamida, como mucho, en el régimen de base |
| [NCT00020722](https://clinicaltrials.gov/study/NCT00020722) | Fase 2 | Terminado | 7 | Células T activadas tras trasplante de células madre en cáncer de mama estadio IV; ifosfamida incidental |

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [8918497](https://pubmed.ncbi.nlm.nih.gov/8918497/) | 1996 | Ensayo fase 2 | J Clin Oncol | Ifosfamida + vinorelbina como primera línea en cáncer de mama metastásico |
| [2112056](https://pubmed.ncbi.nlm.nih.gov/2112056/) | 1990 | Ensayo fase 2 | Cancer Chemother Pharmacol | Ifosfamida/etopósido con mesna en 44 pacientes con cáncer de mama avanzado refractario |
| [8445421](https://pubmed.ncbi.nlm.nih.gov/8445421/) | 1993 | Ensayo fase 2 | J Clin Oncol | Ifosfamida + mitoxantrona como primera línea en cáncer de mama metastásico |
| [10602903](https://pubmed.ncbi.nlm.nih.gov/10602903/) | 1999 | Estudio prospectivo | Cancer Chemother Pharmacol | Ifosfamida + vinorelbina en cáncer de mama metastásico con tratamiento previo con antraciclinas |
| [2347057](https://pubmed.ncbi.nlm.nih.gov/2347057/) | 1990 | Estudio clínico | Cancer Chemother Pharmacol | Ifosfamida, metotrexato y 5-fluorouracilo en 25 pacientes con cáncer de mama resistente a CMF |
| [1749582](https://pubmed.ncbi.nlm.nih.gov/1749582/) | 1991 | Estudio clínico | Oncology | Ifosfamida + mesna, metotrexato y 5-FU en 51 pacientes con cáncer de mama avanzado muy pretratado |
| [14586149](https://pubmed.ncbi.nlm.nih.gov/14586149/) | 2003 | Revisión | Oncology | Ifosfamida en cáncer de mama avanzado: respuestas de 7 a 30 % en monoterapia en pacientes pretratadas |
| [9578055](https://pubmed.ncbi.nlm.nih.gov/9578055/) | 1998 | Estudios fase I/II | Semin Oncol | Regímenes novedosos de alta dosis (incluye ifosfamida/carboplatino/etopósido) en cáncer de mama de alto riesgo |
| [11138456](https://pubmed.ncbi.nlm.nih.gov/11138456/) | 2000 | Estudio farmacológico | Cancer Chemother Pharmacol | Metabolismo de ifosfamida y daño al ADN en tumor y linfocitos de pacientes con cáncer de mama |
| [3286879](https://pubmed.ncbi.nlm.nih.gov/3286879/) | 1988 | Revisión | J Natl Cancer Inst | Revisión general de ifosfamida; actividad demostrada en sarcoma de partes blandas y carcinoma testicular |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 55577 | TRONOXAL 1.000 MG POLVO PARA SOLUCIÓN PARA PERFUSIÓN | POLVO PARA SOLUCIÓN PARA PERFUSIÓN | Baxter S.L. | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-ifosfamida-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TRONOXAL 1.000 MG POLVO PARA SOLUCIÓN PARA PERFUSIÓN (número de registro 55577), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tronoxal está indicado para pacientes adultos, en monoterapia o en combinación con otros citotóxicos, radioterapia y/o cirugía en:
> Tumores germinales de testículo
> Para quimioterapia combinada en pacientes con tumores avanzados en estadios II a IV según la clasificación TNM (seminomas y no seminomas), que no responden o bien responden de manera insuficiente a la quimioterapia inicial o, en primera línea, en pacientes no candidatos a otros regímenes.

Fuente: [TRONOXAL 1.000 MG POLVO PARA SOLUCIÓN PARA PERFUSIÓN — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/55577/FT_55577.html), sección 4.1 Indicaciones terapéuticas; número de registro 55577; ficha técnica actualizada: 2024-07-03; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-ifosfamida-1 -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Citotóxico convencional (agente alquilante, oxazafosforina) |
| Riesgo de Mielosupresión | Alto (la ifosfamida es mielosupresora) |
| Clasificación de Emetogenicidad | Moderada a alta, según la dosis |
| Items de Monitoreo | Hemograma con diferencial, función renal y hepática, electrolitos, análisis de orina (hematuria) y estado neurológico |
| Protección en Manejo | Debe seguir las regulaciones de manejo de fármacos citotóxicos |

## Consideraciones de Seguridad

Los datos compilados no incluyen advertencias ni contraindicaciones del prospecto. Consultar el prospecto para la información de seguridad.

Según la literatura revisada, deben vigilarse especialmente la nefrotoxicidad (con lesión renal a largo plazo documentada en niños), la neurotoxicidad y la cistitis hemorrágica (con uroprotección con mesna), además de la mielosupresión y el riesgo de neoplasias secundarias.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Hay estudios de fase 2 directos en cáncer de mama (un ensayo registrado de docetaxel + ifosfamida y varias publicaciones antiguas), pero ninguno es de fase 3 y la ifosfamida casi siempre forma parte de combinaciones. El puntaje del modelo (0,9991) supera con mucho lo que respalda la evidencia clínica, y faltan datos de seguridad del prospecto.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de la AEMPS (advertencias y contraindicaciones)
- Completar los datos del mecanismo de acción
- Evaluar la ventaja frente a los tratamientos estándar actuales en cáncer de mama
- Datos comparativos más recientes que aíslen la contribución de la ifosfamida

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TRONOXAL 1.000 MG POLVO PARA SOLUCIÓN PARA PERFUSIÓN | Sección con fuente añadida | [TRONOXAL 1.000 MG POLVO PARA SOLUCIÓN PARA PERFUSIÓN — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/55577/FT_55577.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

