---
layout: default
title: Pitolisant
parent: Solo predicción del modelo (L5)
nav_order: 646
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "PITOLISANT"
predicted_indications: ["insomnia (disease)", "attention deficit-hyperactivity disorder", "faciodigitogenital syndrome"]
description: "Pitolisant: nueva indicación predicha, Insomnio (insomnia (disease)) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 4 (comercializadas: 2; autorizadas no comercializadas: 2)"
---

# Pitolisant
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **3** 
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

## Pitolisant: Insomnio (insomnia (disease))
{: .text-alpha }

## Resumen en Una Frase

Pitolisant es un antagonista/agonista inverso del receptor de histamina H3, originalmente utilizado para el tratamiento de la narcolepsia (con o sin cataplejía).
El modelo TxGNN predice que podría ser efectivo para **insomnio**, pero actualmente hay **0 ensayos clínicos** y **10 publicaciones** (ninguna evalúa el insomnio como indicación terapéutica), por lo que la predicción no cuenta con respaldo directo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Insomnio (insomnia (disease)) |
| Puntaje de Predicción TxGNN | 0.9971 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 4; autorizadas no comercializadas: 2) |
| Número de Autorizaciones | 4 (comercializadas: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Pitolisant (traducción no oficial): «El mecanismo de acción de pitolisant en la somnolencia diurna excesiva (SDE) o la cataplejía en pacientes de 6 años o más con narcolepsia no está claro. Sin embargo, su eficacia podría estar mediada por su actividad como antagonista/agonista inverso de los receptores de histamina 3 (H3).» Texto original en inglés: "The mechanism of action of pitolisant in excessive daytime sleepiness (EDS) or cataplexy in patients 6 years and older with narcolepsy is unclear. However, its efficacy could be mediated through its activity as an antagonist/inverse agonist at histamine-3 (H3) receptors." ([DailyMed: Wakix (pitolisant hydrochloride) prescribing information, Harmony Biosciences, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8daa5562-824e-476c-9652-26ceef3d4b0e), versión del 2026-02-13; consultado el 2026-11-19). Según la información conocida, pitolisant es un antagonista/agonista inverso selectivo del receptor de histamina H3: aumenta la neurotransmisión histaminérgica en el cerebro y promueve la vigilia. Su eficacia en la narcolepsia ha sido comprobada.

Sin embargo, **el mecanismo apunta en dirección opuesta a lo que requiere el tratamiento del insomnio**. Un fármaco que promueve la vigilia difícilmente aliviará la dificultad para dormir, y el insomnio es un efecto adverso conocido de pitolisant. El puntaje alto de TxGNN (0.9971) probablemente refleja la proximidad en la red entre trastornos del sueño y la vigilia, y no una relación terapéutica real.

La literatura disponible trata sobre narcolepsia, somnolencia diurna en apnea obstructiva del sueño (AOS) y trastornos del sueño pediátricos, no sobre el tratamiento del insomnio. La evidencia es indirecta y el razonamiento mecanístico argumenta en contra de un beneficio.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [36931805](https://pubmed.ncbi.nlm.nih.gov/36931805/) | 2023 | ECA (Fase 3) | The Lancet Neurology | Seguridad y eficacia de pitolisant en niños ≥6 años con narcolepsia, con o sin cataplejía (no evalúa insomnio) |
| [33121980](https://pubmed.ncbi.nlm.nih.gov/33121980/) | 2021 | ECA | Chest | Pitolisant para somnolencia diurna residual en pacientes con AOS que cumplen con CPAP (no evalúa insomnio) |
| [31917607](https://pubmed.ncbi.nlm.nih.gov/31917607/) | 2020 | ECA | Am J Respir Crit Care Med | Pitolisant para somnolencia diurna en AOS en pacientes que rechazan CPAP (no evalúa insomnio) |
| [34521328](https://pubmed.ncbi.nlm.nih.gov/34521328/) | 2022 | Revisión | Current Neuropharmacology | Cambios del sistema histaminérgico en trastornos neuropsiquiátricos y posibles consecuencias terapéuticas |
| [42525367](https://pubmed.ncbi.nlm.nih.gov/42525367/) | 2026 | Revisión | Neurology and Therapy | Terapias actuales y emergentes para trastornos del sueño pediátricos |
| [30214155](https://pubmed.ncbi.nlm.nih.gov/30214155/) | 2018 | Revisión | Drug Des Devel Ther | Perfil de pitolisant en el manejo de la narcolepsia |
| [34225942](https://pubmed.ncbi.nlm.nih.gov/34225942/) | 2021 | Revisión | Handbook of Clinical Neurology | Receptores de histamina, agonistas y antagonistas en salud y enfermedad |
| [36169322](https://pubmed.ncbi.nlm.nih.gov/36169322/) | 2022 | Cohorte (mundo real) | Revista de Neurología | Estudio WAKE: efectividad y seguridad de pitolisant en narcolepsia tipo 1 sin respuesta a tratamientos previos |
| [41588264](https://pubmed.ncbi.nlm.nih.gov/41588264/) | 2026 | Cohorte (mundo real) | Neurological Sciences | Pitolisant en 40 pacientes pediátricos chinos con narcolepsia |
| [22356925](https://pubmed.ncbi.nlm.nih.gov/22356925/) | 2012 | Revisión/serie clínica | Clinical Neuropharmacology | Pitolisant como estimulante alternativo en adolescentes con narcolepsia-cataplejía y somnolencia refractaria |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1151068001 | WAKIX 4,5 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Bioprojet Pharma | Comercializada |
| 1151068002 | WAKIX 18 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Bioprojet Pharma | Comercializada |
| 1211546002 | OZAWADE 18 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Bioprojet Pharma | Autorizada, no comercializada |
| 1211546001 | OZAWADE 4,5 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Bioprojet Pharma | Autorizada, no comercializada |

Se muestran las 4 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-pitolisant-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de WAKIX 4,5 MG COMPRIMIDOS RECUBIERTOS CON PELICULA (número de registro 1151068001), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Wakix está indicado para el tratamiento de la narcolepsia con o sin cataplejía en adultos, adolescentes y niños mayores de 6 años de edad (ver también sección 5.1).

Fuente: [WAKIX 4,5 MG COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1151068001/FT_1151068001.html), sección 4.1 Indicaciones terapéuticas; número de registro 1151068001; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-pitolisant-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 100 interacciones potenciales. Entre las principales (muestra revisada):
  - **Gravedad mayor**: bupropión y dolasetrón.
  - **Gravedad moderada**: famotidina, hidrocortisona, metformina, loperamida, triamcinolona, morfina, ácido acetilsalicílico, dexametasona, betametasona, budesonida, cimetidina, claritromicina, eliglustat, empagliflozina y metilnaltrexona, entre otros.

Para advertencias y contraindicaciones, consultar el prospecto, ya que no se dispone de esa información en los datos compilados.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existen ensayos clínicos ni literatura que evalúe pitolisant en insomnio, y el mecanismo promotor de la vigilia contradice el beneficio esperado (el insomnio es un efecto adverso conocido). El puntaje de TxGNN parece un artefacto de proximidad en la red.

**Para avanzar se necesita:**
- Datos del mecanismo de acción y del prospecto de AEMPS (advertencias y contraindicaciones), actualmente ausentes.
- Una justificación farmacológica que explique cómo un agente promotor de la vigilia podría tratar el insomnio, o bien descartar esta indicación.
- Evaluar prioritariamente otras predicciones: el **TDAH** (puntaje 0.9936, nivel L4) tiene un racional mecanístico plausible (liberación de histamina, acetilcolina, noradrenalina y dopamina en corteza prefrontal), aunque sin ensayos registrados ni datos directos de eficacia, por lo que se considera una hipótesis de investigación. El **síndrome faciodigitogenital** (0.9929, nivel L5) no tiene vínculo mecanístico identificable ni evidencia, y no se recomienda avanzar.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Wakix (pitolisant hydrochloride) prescribing information, Harmony Biosciences, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8daa5562-824e-476c-9652-26ceef3d4b0e) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de WAKIX 4,5 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | Sección con fuente añadida | [WAKIX 4,5 MG COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1151068001/FT_1151068001.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

