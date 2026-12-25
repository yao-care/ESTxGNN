---
layout: default
title: Perindopril
parent: Solo predicción del modelo (L5)
nav_order: 627
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
monitor_inn: "PERINDOPRIL"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome"]
description: "Perindopril: nueva indicación predicha, Enfermedad renal hipertensiva maligna (malignant hypertensive renal disease) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 13 (comercializadas: 5)"
---

# Perindopril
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

## Perindopril: Enfermedad renal hipertensiva maligna (malignant hypertensive renal disease)
{: .text-alpha }

## Resumen en Una Frase

Perindopril es un inhibidor de la enzima convertidora de angiotensina (IECA), utilizado originalmente para el tratamiento de la hipertensión arterial.
El modelo TxGNN predice que podría ser efectivo para **enfermedad renal hipertensiva maligna**,
pero actualmente no hay ensayos clínicos registrados y solo se dispone de **1 publicación** recuperada, que no aborda directamente esta indicación, por lo que la predicción se apoya únicamente en el modelo computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Enfermedad renal hipertensiva maligna (malignant hypertensive renal disease) |
| Puntaje de Predicción TxGNN | 0.9977 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 5 de 13; revocadas o suspendidas: 8) |
| Número de Autorizaciones | 13 (comercializadas: 5) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Perindopril (traducción no oficial): «El perindopril erbumina es un profármaco del perindoprilat, que inhibe la ECA en seres humanos y en animales. Se cree que el mecanismo por el cual el perindoprilat reduce la presión arterial es principalmente la inhibición de la actividad de la ECA.» Texto original en inglés: "Perindopril erbumine is a pro-drug for perindoprilat, which inhibits ACE in human subjects and animals. The mechanism through which perindoprilat lowers blood pressure is believed to be primarily inhibition of ACE activity." ([DailyMed: perindopril erbumine prescribing information, Aurobindo Pharma Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=87768fbf-7c63-47da-8925-0316f343d6ef), versión del 2024-03-13; consultado el 2026-12-01). Según la información conocida, perindopril es un IECA, su eficacia en hipertensión está establecida, y mecanísticamente podría ser aplicable a la nefropatía hipertensiva maligna.

La inhibición de la ECA reduce la lesión vascular mediada por angiotensina II y la hipertensión glomerular, lo que es biológicamente plausible en la afectación renal de la hipertensión maligna. Sin embargo, se trata más bien de una extensión de la indicación antihipertensiva existente que de una señal de reposicionamiento realmente distinta.

Conviene tener cautela: el puntaje elevado de TxGNN (0,9977) es solo una predicción computacional. La única publicación recuperada (PMID 36382821) trata sobre la función del riñón solitario tras nefrectomía por cáncer renal y no menciona perindopril ni la enfermedad renal hipertensiva maligna.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

<!-- review:begin es-lic-20261105-perindopril-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Se muestran 5 de las 13 autorizaciones vigentes (todas de monofármaco, ninguna cancelada)." Eliminado: afirmaba que el medicamento no está autorizado o comercializado en España, o que sus autorizaciones están revocadas o suspendidas, lo que no coincide con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-perindopril-1 -->

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [36382821](https://pubmed.ncbi.nlm.nih.gov/36382821/) | 2022 | Estudio clínico/observacional (sin clasificar con certeza) | Urologiia | Función del riñón solitario tras nefrectomía por cáncer renal; no aborda perindopril ni la nueva indicación predicha |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 68827 | PERINDOPRIL KRKA 4 mg COMPRIMIDOS EFG | COMPRIMIDO | Krka D.D. Novo Mesto | Comercializada |
| 72240 | PERINDOPRIL TECNIGEN 4 mg COMPRIMIDOS EFG | COMPRIMIDO | Tecnimede España Industria Farmaceutica S.A. | Comercializada |
| 74813 | PERINDOPRIL AUROVITAS 4 MG COMPRIMIDOS EFG | COMPRIMIDO | Aurovitas Spain, S.A.U. | Comercializada |
| 70143 | PERINDOPRIL KRKA 8 mg COMPRIMIDOS EFG | COMPRIMIDO | Krka D.D. Novo Mesto | Comercializada |
| 72239 | PERINDOPRIL TECNIGEN 8 mg COMPRIMIDOS EFG | COMPRIMIDO | Tecnimede España Industria Farmaceutica S.A. | Comercializada |
| 74661 | PERINDOPRIL MARIPER 2 MG COMPRIMIDOS | COMPRIMIDO | Krka D.D. Novo Mesto | Revocada |
| 71941 | COVERSORAL 10 mg COMPRIMIDOS BUCODISPERSABLES | COMPRIMIDO BUCODISPERSABLE | Les Laboratoires Servier | Revocada |
| 58636 | COVERSYL 4 mg COMPRIMIDOS | COMPRIMIDO | Les Laboratoires Servier | Revocada |
| 71940 | COVERSORAL, 5 mg COMPRIMIDOS BUCODISPERSABLES | COMPRIMIDO BUCODISPERSABLE | Les Laboratoires Servier | Revocada |
| 69692 | PERINDOPRIL SUN 4 mg COMPRIMIDOS EFG | COMPRIMIDO | Sun Pharmaceutical Industries (Europe) B.V. | Revocada |

Se muestran 10 de 13 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-perindopril-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de PERINDOPRIL AUROVITAS 4 MG COMPRIMIDOS EFG (número de registro 74813), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Hipertensión
> Tratamiento de la hipertensión.
> Insuficiencia cardíaca
> Tratamiento de la insuficiencia cardiaca sintomática.

Fuente: [PERINDOPRIL AUROVITAS 4 MG COMPRIMIDOS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/74813/FT_74813.html), sección 4.1 Indicaciones terapéuticas; número de registro 74813; ficha técnica actualizada: 2023-03-14; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-perindopril-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones / condiciones de riesgo (según relaciones del grafo de conocimiento, no texto del prospecto)**: enfermedad renal, enfermedad hepática, enfermedad de la vesícula biliar, angioedema (incluido el hereditario, el adquirido y el inducido por bloqueadores del sistema renina-angiotensina-aldosterona), neutropenia, agranulocitosis, trastorno hipotensivo, enfermedad del tejido conectivo, enfermedades óseas y del cartílago, obstrucción de la arteria renal y piouréter.
- **Interacciones Farmacológicas**: se identificaron 100 interacciones potenciales. Las de nivel **mayor** incluyen **citrato de potasio** y **bicarbonato de potasio** (riesgo de hiperpotasemia). Entre las de nivel moderado figuran corticoides (hidrocortisona, dexametasona, betametasona, budesonida, triamcinolona), antidiabéticos (metformina, alogliptina, saxagliptina, canagliflozina, dapagliflozina, empagliflozina, clorpropamida), ácido acetilsalicílico, morfina, bupropión, dronabinol, ácido picosulfúrico y polietilenglicol con electrolitos.
- **Consideración específica de la nueva indicación**: en la hipertensión renovascular, los IECA conllevan riesgo de deterioro agudo de la función renal en estenosis bilateral de arteria renal o de riñón único, lo cual es especialmente relevante.
- Consultar el prospecto de la AEMPS para las advertencias y contraindicaciones oficiales, que no figuran en los datos compilados.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo (nivel L5): no hay ensayos clínicos y la única publicación recuperada no es pertinente. Además, existen riesgos renales relevantes con los IECA en ciertos contextos de enfermedad renovascular.

**Para avanzar se necesita:**
- Obtener y analizar las advertencias y contraindicaciones del prospecto de la AEMPS (dato bloqueante para el cribado de seguridad).
- Completar los datos de mecanismo de acción desde DrugBank.
- Realizar una búsqueda bibliográfica dirigida sobre IECA en nefropatía hipertensiva maligna y registros de ensayos.
- Evaluar el riesgo renal en estenosis de arteria renal y la monitorización de potasio y función renal.

### Otras predicciones de menor prioridad (para referencia)

- **Hipertensión renovascular maligna** (0.9977, L5, Hold): plausible por dependencia del sistema renina-angiotensina, sin ensayos ni literatura.
- **Hipertensión pulmonar de mecanismo multifactorial incierto** (0.9975, L5, Hold): vínculo débil e inespecífico; los IECA no son terapia recomendada.
- **Hipertensión pulmonar por enfermedad pulmonar o hipoxia** (0.9975, L4, pregunta de investigación): solo datos preclínicos en ratas hipóxicas (PMID 11282121 y 10602319), sin ensayos en humanos.
- **Síndrome de Braddock** (0.9966, L5, Hold): sin fundamento mecanístico identificable.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "Se muestran 5 de las 13 autorizaciones vigentes (todas de monofármaco, ninguna cancelada)" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: perindopril erbumine prescribing information, Aurobindo Pharma Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=87768fbf-7c63-47da-8925-0316f343d6ef) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de PERINDOPRIL AUROVITAS 4 MG COMPRIMIDOS EFG | Sección con fuente añadida | [PERINDOPRIL AUROVITAS 4 MG COMPRIMIDOS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/74813/FT_74813.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

