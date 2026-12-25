---
layout: default
title: Hydroquinone
parent: Solo predicción del modelo (L5)
nav_order: 397
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
description: "Hydroquinone: nueva indicación predicha, Queratosis seborreica (nivel de evidencia L5). Indicación original: No disponible en los datos compilados (los textos de indicación de la…"
monitor_inn: "hydroquinone"
predicted_indications: ["seborrheic keratosis", "vulvar inverted follicular keratosis", "exanthem (disease)", "lichen disease"]
---

# Hydroquinone
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **4** 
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

## Hidroquinona: De Indicación Original No Especificada a Queratosis Seborreica
{: .text-alpha }

## Resumen en Una Frase

La hidroquinona es un agente despigmentante de uso tópico, comercializado en España en cremas y geles para trastornos de la hiperpigmentación. Los datos compiladas para este informe no incluyen el texto de indicación aprobada.
El modelo TxGNN predice que podría ser efectiva para **queratosis seborreica**, pero la evidencia directa es mínima: **ningún ensayo clínico** y **1 publicación** indirecta (un estudio observacional sobre trastornos pigmentarios faciales).

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los datos compilados (los textos de indicación de las autorizaciones están vacíos) |
| Nueva Indicación Predicha | Queratosis seborreica |
| Puntaje de Predicción TxGNN | 0,9973 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 5 de 7; autorizadas no comercializadas: 1; revocadas o suspendidas: 1) |
| Número de Autorizaciones | 7 (comercializadas: 5) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Hydroquinone (traducción no oficial): «La aplicación tópica de hidroquinona produce una despigmentación reversible de la piel mediante la inhibición de la oxidación enzimática de la tirosina a 3,4-dihidroxifenilalanina (dopa) (Denton, C. et al., 1952)1 y la supresión de otros procesos metabólicos de los melanocitos (Jimbow, K. et al., 1974)2. La exposición a la luz solar o a la luz ultravioleta causará la repigmentación de las zonas despigmentadas (Parrish, L.A. et al., 1978)3.» Texto original en inglés: "Topical application of hydroquinone produces a reversible depigmentation of the skin by inhibition of the enzymatic oxidation of tyrosine to 3,4-dihydroxyphenylalanine (dopa) (Denton, C. et al., 1952)1 and suppression of other melanocyte metabolic processes (Jimbow, K. et al., 1974)2. Exposure to sunlight or ultraviolet light will cause repigmentation of bleached areas (Parrish, L.A. et al., 1978)3." ([DailyMed: Hydroquinone 4% (hydroquinone) prescribing information, Acella Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=595dfc50-ee6f-41b5-ab5b-4c293aee342b), versión del 2026-07-10; consultado el 2026-11-19). Según la información conocida, la hidroquinona inhibe la tirosinasa y reduce la síntesis de melanina, por lo que se utiliza para aclarar lesiones hiperpigmentadas como el melasma.

La queratosis seborreica es una proliferación epidérmica benigna con pigmentación variable. Mecanísticamente, la hidroquinona podría aclarar el pigmento de estas lesiones, pero el beneficio se limitaría a un efecto cosmético: no actúa sobre el crecimiento de los queratinocitos, que es la base de la lesión.

El único artículo vinculado es un estudio observacional prospectivo de tratamiento combinado en trastornos pigmentarios faciales; es evidencia indirecta y no evalúa específicamente la hidroquinona en la queratosis seborreica. El puntaje elevado de TxGNN es una predicción computacional que no está respaldada por datos clínicos directos.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para queratosis seborreica.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [33046430](https://pubmed.ncbi.nlm.nih.gov/33046430/) | 2021 | Estudio de cohorte (observacional prospectivo) | J Plast Reconstr Aesthet Surg | Algoritmo de tratamiento combinado para trastornos pigmentarios faciales en pacientes asiáticos; la mayoría presenta varios trastornos a la vez. No evalúa la hidroquinona de forma específica en queratosis seborreica. |

---

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 66899 | LICOFORTE 40 mg/g GEL | GEL | Industrial Farmaceutica Cantabria S.A. | Comercializada |
| 81390 | HQUIN 40 MG/G CREMA | CREMA | Galenicum Derma S.L.U. | Comercializada |
| 63558 | LICOSTRATA 20 mg/g GEL | GEL | Industrial Farmaceutica Cantabria S.A. | Comercializada |
| 64023 | MELANASA 20 mg/g CREMA | CREMA | Laboratorios Vinas S.A. | Comercializada |
| 64736 | PIGMENTASA 40 MG/G CREMA | CREMA | Laboratorios Vinas S.A. | Comercializada |
| 63945 | NADONA 20 mg/g CREMA | CREMA | Laboratorio Reig Jofre, S.A. | Autorizada, no comercializada |
| 63695 | SOLUMELAN 20 mg/g GEL | GEL | Arafarma Group S.A. | Revocada |

Se muestran las 7 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

---

<!-- review:begin es-lsmpc-20261225-hydroquinone-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de HQUIN 40 MG/G CREMA (número de registro 81390), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> HQUIN está indicado en el tratamiento de las hiperpigmentaciones cutáneas tales como el melasma o cloasma, lentigos, pecas ó efélides.

Fuente: [HQUIN 40 MG/G CREMA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/81390/FT_81390.html), sección 4.1 Indicaciones terapéuticas; número de registro 81390; ficha técnica actualizada: 2025-03-06; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-hydroquinone-1 -->

## Consideraciones de Seguridad

- **Posibles enfermedades contraindicadas según el grafo de conocimiento** (relaciones fármaco-enfermedad de TxGNN, no texto del prospecto): quemadura solar, insuficiencia suprarrenal, enfermedad de Addison, atrofia cutánea, telangiectasia, enfermedad capilar, telangiectasia hemorrágica hereditaria, enfermedad vascular periférica, claudicación vascular intermitente, enfermedad arterial periférica, eccema atópico y dermatitis.
- **Interacciones farmacológicas**: no se encontraron interacciones registradas.
- Consideraciones adicionales señaladas en el análisis: el uso de hidroquinona durante el embarazo requiere precaución, y aplicar un agente potencialmente irritante sobre mucosa vulvar plantea preocupaciones de seguridad.

<!-- review:begin es-lic-20261105-hydroquinone-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Hay 7 autorizaciones vigentes en total, todas de monofármaco; aquí se muestran las 5 principales." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-hydroquinone-1 -->

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya en un puntaje computacional alto, pero solo hay un estudio observacional indirecto y ningún ensayo clínico. El beneficio, de existir, sería meramente cosmético y no tratamiento de la lesión subyacente.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de la AEMPS (advertencias, contraindicaciones e indicaciones aprobadas), pues su ausencia impide el cribado de seguridad.
- Obtener datos del mecanismo de acción desde DrugBank.
- Evidencia clínica directa (estudios de hidroquinona tópica en queratosis seborreica).
- Evaluar si la lesión justifica un tratamiento despigmentante frente a las opciones habituales (observación, crioterapia, curetaje).
- Valorar los riesgos de seguridad frente a las contraindicaciones señaladas por el grafo de conocimiento.

---

### Otras indicaciones predichas (para referencia)

| Indicación | Puntaje TxGNN | Nivel | Observación |
|------|------|------|------|
| Queratosis folicular invertida vulvar | 0,9964 | L5 | Sin ensayos ni literatura; sin justificación mecanística clara y con preocupaciones de seguridad en mucosa vulvar. |
| Exantema | 0,9942 | L4 | Un ensayo de Fase 4 (NCT02138539) sobre un sistema despigmentante herbal, sin relación directa; sin mecanismo plausible. |
| Enfermedad liquenoide | 0,9907 | L4 | Solo una revisión y un caso clínico; la hidroquinona podría ayudar únicamente con la hiperpigmentación postinflamatoria, no con la inflamación subyacente. |

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "Hay 7 autorizaciones vigentes en total, todas de monofármaco; aquí se muestran las 5 principales" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Hydroquinone 4% (hydroquinone) prescribing information, Acella Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=595dfc50-ee6f-41b5-ab5b-4c293aee342b) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de HQUIN 40 MG/G CREMA | Sección con fuente añadida | [HQUIN 40 MG/G CREMA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/81390/FT_81390.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

