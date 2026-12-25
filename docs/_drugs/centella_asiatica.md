---
layout: default
title: Centella Asiatica
parent: Evidencia moderada (L3-L4)
nav_order: 163
evidence_level: L4
indication_count: 3
last_modified_at: 2026-12-25
description: "Centella Asiatica: nueva indicación predicha, Insomnio (nivel de evidencia L4). Indicación original: No disponible en los datos compilados (los textos de indicación de la…"
monitor_inn: "centella asiatica"
predicted_indications: ["insomnia (disease)", "anxiety", "sleep disorder, initiating and maintaining sleep"]
drugbank_id: DB14256
---

# Centella Asiatica
{: .fs-9 }

Nivel de evidencia: **L4** | Indicaciones predichas: **3** 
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

## Centella asiatica: De Indicación Original No Especificada a Insomnio
{: .text-alpha }

## Resumen en Una Frase

Centella asiatica es un extracto vegetal comercializado en España principalmente en formulaciones tópicas (pomadas, polvo cutáneo, crema) y también en cápsulas; los datos compilados no recogen el texto de su indicación aprobada.
El modelo TxGNN predice que podría ser efectivo para **insomnio**, con **0 ensayos clínicos** y **1 publicación** preclínica (modelo en pez cebra) que respaldan esta dirección.
La evidencia es muy limitada y se basa en una predicción computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los datos compilados (los textos de indicación de las autorizaciones están vacíos) |
| Nueva Indicación Predicha | Insomnio |
| Puntaje de Predicción TxGNN | 0,9994 |
| Nivel de Evidencia | L4 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 3 de 5; revocadas o suspendidas: 2) |
| Número de Autorizaciones | 5 (comercializadas: 3) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Actualmente no se dispone de datos detallados sobre el mecanismo de acción. Según la información conocida, Centella asiatica es una planta medicinal tradicional cuyos triterpenos (como asiaticósido, ácido asiático y madecassósido) se asocian a efectos cicatrizantes, antioxidantes, antiinflamatorios y neuroprotectores, y mecanísticamente podría ser aplicable a trastornos del sueño.

El único respaldo para insomnio es un estudio de 2024 con un extracto etanólico en larvas de pez cebra (PMID 38812527). Ese estudio sugiere que el extracto podría inhibir la vía de la orexina y las rutas ERK, Akt y p38, implicadas en la regulación de la vigilia. Es un modelo no mamífero, sin datos en humanos, por lo que el vínculo mecanístico es plausible pero no está verificado.

Las otras dos predicciones del modelo tienen un perfil similar. La de "trastorno del sueño (inicio y mantenimiento)" (puntaje 0,9903) se solapa con insomnio y se apoya en el mismo estudio, así que no aporta evidencia independiente. La de ansiedad (puntaje 0,9908) cuenta con más literatura, pero mayoritariamente revisiones y estudios en animales. Además, un estudio de 2025 indica que los constituyentes triterpénicos y cafeoilquínicos no explican el efecto ansiolítico.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [38812527](https://pubmed.ncbi.nlm.nih.gov/38812527/) | 2024 | Preclínico (pez cebra in vivo) | F1000Research | El extracto etanólico de Centella asiatica se evaluó en un modelo de insomnio en larvas de pez cebra, con inhibición de la orexina y de las vías ERK, Akt y p38 |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 86442 | BLASTOESTIMULINA 10 MG/G POMADA | POMADA | Almirall S.A. | Comercializada |
| 35908 | BLASTOESTIMULINA 20 MG/G POLVO CUTANEO | POLVO CUTÁNEO | Almirall S.A. | Comercializada |
| 67771 | GRAIL 30 mg CAPSULAS | CÁPSULA DURA | Trepat Chemical | Comercializada |
| 39485 | BLASTOESTIMULINA POMADA | POMADA | Almirall S.A. | Revocada |
| 50543 | CEMALYT 1 mg/g + 10 mg/g CREMA | CREMA | Meda Pharma S.L. | Revocada |

Se muestran las 5 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-centella_asiatica-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de BLASTOESTIMULINA 10 MG/G POMADA (número de registro 86442), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Cicatrización de heridas, fisuras, úlceras, llagas, escaras y demás quiebras de la piel. También está indicada en la cicatrización de quemaduras leves y de heridas post-operatorias.

Fuente: [BLASTOESTIMULINA 10 MG/G POMADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/86442/FT_86442.html), sección 4.1 Indicaciones terapéuticas; número de registro 86442; ficha técnica actualizada: 2022-08-09; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-centella_asiatica-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad. No se dispone de interacciones farmacológicas registradas para este fármaco en los datos compilados.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se sustenta únicamente en un estudio preclínico en pez cebra y en una puntuación computacional alta, sin ensayos clínicos ni datos en humanos (nivel de evidencia L4). Además, faltan los datos de seguridad de la ficha técnica, lo que impide avanzar a un cribado de seguridad.

**Para avanzar se necesita:**
- Obtener las advertencias y contraindicaciones del prospecto de AEMPS (descargando y analizando el PDF).
- Completar los datos del mecanismo de acción (por ejemplo, mediante DrugBank).
- Confirmar las indicaciones aprobadas en cada autorización.
- Estudios preclínicos en mamíferos que confirmen el efecto sobre el sueño.
- Evaluar la compatibilidad de las vías de administración: la mayoría de los productos autorizados son tópicos y solo uno es oral (cápsulas).
- Ensayos clínicos controlados en humanos con insomnio, si los estudios preclínicos son favorables.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de BLASTOESTIMULINA 10 MG/G POMADA | Sección con fuente añadida | [BLASTOESTIMULINA 10 MG/G POMADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/86442/FT_86442.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

