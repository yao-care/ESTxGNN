---
layout: default
title: Chlorambucil
parent: Solo predicción del modelo (L5)
nav_order: 169
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
monitor_inn: "chlorambucil"
predicted_indications: ["ALK-positive large B-cell lymphoma", "primary pulmonary lymphoma", "well-differentiated fetal adenocarcinoma of the lung", "pulmonary blastoma", "small cell lung carcinoma"]
description: "Chlorambucil: nueva indicación predicha, ALK-positive large B-cell lymphoma (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 2 (comercializadas: 1)"
---

# Chlorambucil
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **5** 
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

## Chlorambucil: ALK-positive large B-cell lymphoma
{: .text-alpha }

## Resumen en Una Frase

Clorambucilo es un agente alquilante, originalmente utilizado en el tratamiento del linfoma de Hodgkin, el linfoma folicular, la leucemia linfoblástica aguda y otras neoplasias de células B maduras.
El modelo TxGNN predice que podría ser efectivo para **leucemia linfocítica crónica/linfoma linfocítico pequeño de centro pregerminal**, pero actualmente no hay ensayos clínicos registrados y solo **1 publicación** (una revisión general) respalda esta dirección.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | ALK-positive large B-cell lymphoma |
| Puntaje de Predicción TxGNN | 0.9961 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 2; revocadas o suspendidas: 1) |
| Número de Autorizaciones | 2 (comercializadas: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Chlorambucil (traducción no oficial): «El clorambucilo, un derivado aromático de la mostaza nitrogenada, es un agente alquilante. El clorambucilo interfiere en la replicación del ADN e induce la apoptosis celular mediante la acumulación de p53 citosólica y la posterior activación de Bax, un promotor de la apoptosis.» Texto original en inglés: "Chlorambucil, an aromatic nitrogen mustard derivative, is an alkylating agent. Chlorambucil interferes with DNA replication and induces cellular apoptosis via the accumulation of cytosolic p53 and subsequent activation of Bax, an apoptosis promoter." ([DailyMed: Leukeran (chlorambucil) prescribing information, Waylis Therapeutics LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=58a3c995-5ad6-465d-8437-5970c9088213), versión del 2025-01-08; consultado el 2026-11-19). Según la información conocida, clorambucilo es un agente alquilante de la clase de las mostazas nitrogenadas, que daña el ADN de las células tumorales e impide su proliferación. Su eficacia en neoplasias linfoides de células B está establecida.

La leucemia linfocítica crónica (LLC) es una neoplasia de células B maduras muy cercana a las indicaciones originales del fármaco. El subtipo predicho, de centro pregerminal (con genes de inmunoglobulina no mutados), es una subclasificación molecular de la LLC/LLP. Por ello, la eficacia podría heredarse de la indicación principal, y el alto puntaje del modelo refleja esa proximidad en la red de conocimiento.

Conviene matizar que esto no es un reposicionamiento en sentido estricto, sino más bien un subtipo de una indicación ya existente. La única publicación recuperada es una revisión de 2003 que aboga por un tratamiento adaptado al riesgo en la LLC, y no constituye evidencia directa para este subtipo.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [12577769](https://pubmed.ncbi.nlm.nih.gov/12577769/) | 2003 | Revisión | Nederlands tijdschrift voor geneeskunde | La LLC de células B es la leucemia más frecuente en Occidente y no es tan indolente como se supone; existen dos subtipos (centro pregerminal con genes no mutados y otro mutado), lo que justifica un enfoque adaptado al riesgo |

---

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 85506 | CLORAMBUCILO ASPEN 2 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Aspen Pharma Trading Limited | Comercializada |
| 33209 | LEUKERAN 2 MG COMPRIMIDOS RECUBIERTOS CON PELÍCULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Aspen Pharma Trading Limited | Revocada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

---

<!-- review:begin es-lsmpc-20261225-chlorambucil-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de CLORAMBUCILO ASPEN 2 MG COMPRIMIDOS RECUBIERTOS CON PELICULA (número de registro 85506), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Clorambucilo está indicado en el tratamiento de:
> - la enfermedad de Hodgkin;
> - ciertas formas de linfoma no Hodgkin;
> - leucemia linfocítica crónica;
> - macroglobulinemia de Waldenström.

Fuente: [CLORAMBUCILO ASPEN 2 MG COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/85506/FT_85506.html), sección 4.1 Indicaciones terapéuticas; número de registro 85506; ficha técnica actualizada: 2020-10-09; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-chlorambucil-1 -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Citotóxico convencional (agente alquilante, mostaza nitrogenada) |
| Riesgo de Mielosupresión | Alto (el grafo de conocimiento registra contraindicación en neutropenia, trombocitopenia, leucopenia, anemia y linfopenia) |
| Clasificación de Emetogenicidad | Baja a moderada (según la categoría del fármaco) |
| Items de Monitoreo | Hemograma con diferencial, función hepática y renal |
| Protección en Manejo | Debe seguir las regulaciones de manejo de fármacos citotóxicos |

---

## Consideraciones de Seguridad

- **Contraindicaciones señaladas en el grafo de conocimiento** (no proceden del texto del prospecto): epilepsia, trombocitopenia, síndrome nefrótico (incluidas las formas familiar y de lesiones mínimas), neutropenia, agranulocitosis, anemia (incluida la macrocítica), enfermedad pulmonar intersticial, fibrosis pulmonar, lesión hepática inducida por fármacos, leucopenia, linfopenia y leucemia aguda (incluidas las formas bifenotípica y de linaje ambiguo).
- **Interacciones farmacológicas**: se identificaron 167 interacciones en total. Entre las principales:
  - Gravedad **mayor**: deferiprona y lexidronam de samario (153Sm).
  - Gravedad **moderada**: anfotericina B (y sus formulaciones lipídicas), palifermina, cloruro de estroncio Sr-89, mercaptopurina, roflumilast y cloranfenicol.
  - Gravedad **menor**: levofloxacino.
- **Señal de seguridad adicional**: los estudios recuperados sobre neoplasias secundarias tras el tratamiento del linfoma de Hodgkin sugieren un riesgo relevante de segundas neoplasias con la exposición a alquilantes.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
El puntaje del modelo es muy alto, pero no existen ensayos clínicos para este subtipo y la única publicación es una revisión general. La plausibilidad deriva de la indicación principal (LLC), no de datos específicos del subtipo.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de la AEMPS (advertencias y contraindicaciones), actualmente ausente
- Datos detallados del mecanismo de acción (MOA)
- Confirmar si el subtipo ya queda cubierto por la indicación de LLC de las autorizaciones españolas
- Evidencia clínica específica del subtipo (por ejemplo, datos de ensayos con clorambucilo en LLC según estado mutacional de IGHV)
- Plan de monitoreo hematológico y de segundas neoplasias

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Leukeran (chlorambucil) prescribing information, Waylis Therapeutics LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=58a3c995-5ad6-465d-8437-5970c9088213) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de CLORAMBUCILO ASPEN 2 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | Sección con fuente añadida | [CLORAMBUCILO ASPEN 2 MG COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/85506/FT_85506.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

