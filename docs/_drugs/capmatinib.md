---
layout: default
title: Capmatinib
parent: Solo predicción del modelo (L5)
nav_order: 140
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
description: "Capmatinib: nueva indicación predicha, Artritis reumatoide (nivel de evidencia L5). Indicación original: No disponible en los datos compilados (los textos de indicación de la…"
monitor_inn: "CAPMATINIB"
predicted_indications: ["rheumatoid arthritis", "brachydactyly-syndactyly syndrome"]
---

# Capmatinib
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

## Capmatinib: De Indicación Original No Especificada a Artritis Reumatoide
{: .text-alpha }

## Resumen en Una Frase

Capmatinib es un inhibidor selectivo de la tirosina quinasa MET, un fármaco oncológico comercializado en España como Tabrecta. En los datos compilados para este informe no consta el texto de su indicación aprobada.
El modelo TxGNN predice que podría ser efectivo para **artritis reumatoide**, pero actualmente no hay **ningún ensayo clínico** y solo **1 publicación** (una revisión general de inhibidores de quinasas) relacionada, que no describe actividad de capmatinib en esta enfermedad.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los datos compilados (los textos de indicación de las autorizaciones están vacíos) |
| Nueva Indicación Predicha | Artritis reumatoide |
| Puntaje de Predicción TxGNN | 0,9945 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 2) |
| Número de Autorizaciones | 2 (comercializadas: 2) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Capmatinib (traducción no oficial): «El capmatinib es un inhibidor de cinasas que actúa sobre MET, incluida la variante mutante producida por la omisión del exón 14. La omisión del exón 14 de MET da lugar a una proteína que carece de un dominio regulador, lo que reduce su regulación negativa y conduce a un aumento de la señalización descendente de MET.» Texto original en inglés: "Capmatinib is a kinase inhibitor that targets MET, including the mutant variant produced by exon 14 skipping. MET exon 14 skipping results in a protein with a missing regulatory domain that reduces its negative regulation leading to increased downstream MET signaling." ([DailyMed: Tabrecta (capmatinib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=455892c3-d144-4ba8-9ab4-79cabff9876d), versión del 2026-10-26; consultado el 2026-11-19). Según la información conocida, capmatinib es un inhibidor selectivo de la tirosina quinasa del receptor MET, una clase de fármacos dirigidos usada en oncología.

La vía de MET se ha relacionado con la inflamación sinovial, la angiogénesis y la capacidad invasiva de los sinoviocitos tipo fibroblasto en la artritis reumatoide. Por ello existe un vínculo biológicamente plausible, aunque inferido del conocimiento general de la clase y no de datos propios del fármaco.

Es importante ser prudente: la única publicación disponible es una revisión general de inhibidores de proteína quinasas aprobados por la FDA, que no reporta actividad de capmatinib en artritis reumatoide. El puntaje alto de TxGNN (0,9945) es una predicción computacional y no está respaldado por datos preclínicos ni clínicos para este par fármaco-enfermedad. Tampoco se ha podido establecer la similitud con la indicación original, al no disponerse de ella.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [33513356](https://pubmed.ncbi.nlm.nih.gov/33513356/) | 2021 | Revisión | Pharmacological Research | Actualización 2021 de las propiedades de los inhibidores de proteína quinasas de molécula pequeña aprobados por la FDA (62 agentes, todos orales salvo netarsudil). No aborda capmatinib en artritis reumatoide |

---

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1221650002 | TABRECTA 150 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Novartis Europharm Limited | Comercializada |
| 1221650004 | TABRECTA 200 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Novartis Europharm Limited | Comercializada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

---

<!-- review:begin es-lsmpc-20261225-capmatinib-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TABRECTA 150 MG COMPRIMIDOS RECUBIERTOS CON PELICULA (número de registro 1221650002), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tabrecta en monoterapia está indicado para el tratamiento de pacientes adultos con cáncer de pulmón no microcítico (CPNM) avanzado que presentan alteraciones que producen una omisión del exón 14 del gen del factor de transición mesenquimal-epitelial (METex14), que requieren un tratamiento sistémico tras tratamiento previo con inmunoterapia y/o quimioterapia basada en platino.

Fuente: [TABRECTA 150 MG COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1221650002/FT_1221650002.html), sección 4.1 Indicaciones terapéuticas; número de registro 1221650002; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-capmatinib-1 -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Terapia dirigida (inhibidor de tirosina quinasa MET) |
| Riesgo de Mielosupresión | Consultar las advertencias y precauciones del prospecto |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Consultar las advertencias y precauciones del prospecto |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

---

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 100 interacciones en total; se muestran las de mayor gravedad entre las listadas:
  - **Mayor**: dexametasona, claritromicina.
  - **Moderada**: metformina, alosetrón, loperamida, aprepitant, empagliflozina, fenilbutirato de glicerol, metilnaltrexona, metreleptina, naldemedina, naltrexona.
  - **Menor**: inhibidores de la bomba de protones (rabeprazol, dexlansoprazol, esomeprazol, lansoprazol, omeprazol, pantoprazol), fidaxomicina, naloxegol.

Para advertencias y contraindicaciones, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo computacional (nivel L5), sin ensayos clínicos ni estudios preclínicos que respalden capmatinib en artritis reumatoide. Además, faltan datos básicos de indicación, mecanismo y seguridad del prospecto.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de la AEMPS (advertencias, contraindicaciones e indicaciones aprobadas)
- Completar los datos del mecanismo de acción desde DrugBank
- Estudios preclínicos de inhibición de MET en modelos de artritis reumatoide (sinoviocitos, modelos animales)
- Evaluar la relación beneficio-riesgo de un inhibidor oncológico en una enfermedad inflamatoria crónica, incluyendo las interacciones relevantes (p. ej., corticoides como la dexametasona)

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Tabrecta (capmatinib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=455892c3-d144-4ba8-9ab4-79cabff9876d) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TABRECTA 150 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | Sección con fuente añadida | [TABRECTA 150 MG COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1221650002/FT_1221650002.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

