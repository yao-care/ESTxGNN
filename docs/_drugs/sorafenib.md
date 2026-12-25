---
layout: default
title: Sorafenib
parent: Solo predicción del modelo (L5)
nav_order: 744
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
monitor_inn: "SORAFENIB"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "female breast carcinoma", "renal pelvis carcinoma", "vulva sarcoma", "dermatofibrosarcoma protuberans"]
description: "Sorafenib: nueva indicación predicha, Liposarcoma (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 12 (comercializadas: 5; autorizadas no comercializadas: 3)"
---

# Sorafenib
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

## Sorafenib: Liposarcoma
{: .text-alpha }

## Resumen en Una Frase

Sorafenib es un inhibidor multicinasa que actúa sobre RAF, los receptores VEGFR y PDGFR y KIT, y se comercializa en España en comprimidos recubiertos con película.
El modelo TxGNN predice que podría ser útil para **liposarcoma (liposarcoma)**, pero ningún estudio evalúa sorafenib específicamente en esta enfermedad: solo hay un ensayo de fase 2 en sarcomas de tejidos blandos en general y datos preclínicos en otros tipos de tumor.
Por ello, el nivel de evidencia es **L5**.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Liposarcoma |
| Puntaje de Predicción TxGNN | 0.9982 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 5 de 12; autorizadas no comercializadas: 3; revocadas o suspendidas: 4) |
| Número de Autorizaciones | 12 (comercializadas: 5) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Sorafenib es un inhibidor multicinasa que bloquea la vía RAF/MEK/ERK (MAPK) y los receptores VEGFR y PDGFR, implicados en la angiogénesis y en el crecimiento tumoral. Los datos compilados para este informe no incluyen una descripción detallada del mecanismo de acción, por lo que esta descripción se basa en el conocimiento general del fármaco.

Tanto la angiogénesis como la señalización MAPK se han implicado en el crecimiento de los sarcomas de tejidos blandos, y existen datos preclínicos de inhibición de la vía MAPK en modelos de sarcoma, incluidas líneas celulares de liposarcoma desdiferenciado. Esto ofrece un argumento mecanístico plausible.

Sin embargo, la actividad clínica en sarcoma depende de la histología y parece modesta en liposarcoma. La predicción del modelo debe considerarse una hipótesis de investigación, no una conclusión clínica.

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00217620](https://clinicaltrials.gov/study/NCT00217620) | Fase 2 | Completado | 51 | Sorafenib en sarcomas de tejidos blandos avanzados; estudio de un solo brazo con histologías mixtas, sin aislar la eficacia en liposarcoma |

Este ensayo no estudia el liposarcoma de forma específica, por lo que no permite elevar el nivel de evidencia.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [21751200](https://pubmed.ncbi.nlm.nih.gov/21751200/) | 2012 | Ensayo fase 2 (SWOG S0505) | Cancer | Sorafenib en sarcomas de tejidos blandos avanzados, con histologías mixtas |
| [24554062](https://pubmed.ncbi.nlm.nih.gov/24554062/) | 2014 | Ensayo fase 1 | Ann Surg Oncol | Sorafenib con radioterapia neoadyuvante en sarcoma de tejidos blandos localmente avanzado de extremidad |
| [24712007](https://pubmed.ncbi.nlm.nih.gov/24712007/) | 2014 | Revisión | Magyar Onkologia | Tratamiento médico de sarcomas de tejidos blandos según el subtipo histológico |
| [22987955](https://pubmed.ncbi.nlm.nih.gov/22987955/) | 2012 | Revisión | Ann Oncol | Terapias según histología en sarcomas de tejidos blandos |
| [18413802](https://pubmed.ncbi.nlm.nih.gov/18413802/) | 2008 | Preclínico | Mol Cancer Ther | Sorafenib inhibe el crecimiento y la señalización MAPK en células de tumor maligno de vaina nerviosa periférica; incluye líneas de liposarcoma desdiferenciado |
| [23416162](https://pubmed.ncbi.nlm.nih.gov/23416162/) | 2013 | Preclínico | Am J Pathol | Modelos de xenoinjerto de liposarcoma desdiferenciado y respuesta a la inhibición de la vía PI3K |

## Información de Mercado en España

Sorafenib está comercializado en España: hay 12 autorizaciones registradas, de las cuales 6 están vigentes y 4 canceladas.

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 06342001 | NEXAVAR 200 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Bayer Ag | Comercializada |
| 85665 | SORAFENIB VIATRIS 200 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Viatris Limited | Comercializada |
| 84240 | SORAFENIB TEVA 200 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Teva Pharma S.L.U. | Comercializada |
| 85431 | SORAFENIB STADA 200 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorio Stada S.L. | Comercializada |
| 85957 | SORAFENIB STADA 400 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorio Stada S.L. | Comercializada |
| 06342001IP | NEXAVAR 200 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Bayer Ag | Autorizada, no comercializada |
| 1221696001 | SORAFENIB ACCORD 200 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Accord Healthcare S.L.U. | Autorizada, no comercializada |
| 90146 | SORAFENIB EUGIA 200 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Eugia Pharma (Malta) Limited | Autorizada, no comercializada |
| 86413 | SORAFENIB DR. REDDYS 200 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Reddy Pharma Iberia S.A. | Suspendida |
| 85586 | SORAFENIB SWANPOND INVESTMENTS 200 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Swan Pond Investments Limited | Revocada |

Se muestran 10 de 12 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-sorafenib-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de SORAFENIB TEVA 200 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG (número de registro 84240), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Carcinoma hepatocelular
> Sorafenib Teva está indicado para el tratamiento del carcinoma hepatoceclular (ser sección 5.1).
> Carcinoma de células renales
> Sorafenib Teva está indicado para el tratamiento de pacientes con carcinoma avanzado de células renales en los que ha fracasado la terapia previa con interferón-alfa o interleukina-2 o que se consideran inapropiados para dicha terapia.

Fuente: [SORAFENIB TEVA 200 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/84240/FT_84240.html), sección 4.1 Indicaciones terapéuticas; número de registro 84240; ficha técnica actualizada: 2025-12-11; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-sorafenib-1 -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Terapia dirigida (inhibidor multicinasa) |
| Riesgo de Mielosupresión | Consultar las advertencias y precauciones del prospecto |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Hemograma, función hepática y renal, presión arterial |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 100 interacciones. Entre las principales figura una de nivel mayor con dolasetrón. Hay varias de nivel moderado, por ejemplo con famotidina, loperamida, dexametasona, claritromicina, levofloxacino, palonosetrón y naltrexona. También hay algunas de nivel menor, como dapagliflozina, naloxegol y metronidazol.

Para el resto de la información de seguridad, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Ningún estudio evalúa sorafenib en liposarcoma: los ensayos incluyen sarcomas de tejidos blandos en general y los datos preclínicos proceden de otros tumores. La actividad clínica en liposarcoma parece modesta, por lo que la evidencia no respalda avanzar por ahora.

**Para avanzar se necesita:**
- Estudios clínicos o análisis por subgrupo que evalúen sorafenib de forma específica en liposarcoma.
- Datos detallados del mecanismo de acción.
- Información de seguridad del prospecto (advertencias y contraindicaciones) para completar el cribado de seguridad.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de SORAFENIB TEVA 200 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | Sección con fuente añadida | [SORAFENIB TEVA 200 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/84240/FT_84240.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

