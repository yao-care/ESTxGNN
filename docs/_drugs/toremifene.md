---
layout: default
title: Toremifene
parent: Solo predicción del modelo (L5)
nav_order: 807
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
monitor_inn: "toremifene"
predicted_indications: ["HIV infectious disease"]
description: "Toremifene: nueva indicación predicha, Infección por VIH (HIV infectious disease) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 2 (comercializadas: 0; autorizadas no comercializadas: 2)"
---

# Toremifene
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **1** 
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

## Toremifene: Infección por VIH (HIV infectious disease)
{: .text-alpha }

## Resumen en Una Frase

Toremifeno es un modulador selectivo de los receptores de estrógenos. Según la información conocida de la clase, se emplea en cáncer de mama, aunque el texto de indicación de la autorización no está disponible en los datos compilados.
El modelo TxGNN predice que podría ser efectivo para **infección por VIH**, pero actualmente solo hay **0 ensayos clínicos** y **1 publicación preclínica** (sobre criptococosis) que se relacionan indirectamente con esta dirección.

<!-- review:begin es-lic-20261105-toremifene-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Toremifeno es un modulador selectivo de los receptores de estrógenos, comercializado en España como FARESTON 60 mg comprimidos. Según la información conocida de la clase, se emplea en cáncer de mama, aunque el texto de indicación de la autorización no está disponible en los datos compilados." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-toremifene-1 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Infección por VIH (HIV infectious disease) |
| Puntaje de Predicción TxGNN | 0.9941 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Autorizado pero no comercializado (registros: 2) |
| Número de Autorizaciones | 2 (comercializadas: 0) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Toremifene (traducción no oficial): «Toremifeno es un derivado no esteroideo del trifeniletileno. Toremifeno se une a los receptores de estrógenos y puede ejercer actividad estrogénica, antiestrogénica o ambas, según la duración del tratamiento, la especie animal, el sexo, el órgano diana o el criterio de valoración seleccionado.» Texto original en inglés: "Toremifene is a nonsteroidal triphenylethylene derivative. Toremifene binds to estrogen receptors and may exert estrogenic, antiestrogenic, or both activities, depending upon the duration of treatment, animal species, gender, target organ, or endpoint selected." ([DailyMed: Fareston (toremifene citrate) prescribing information, Kyowa Kirin, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2cab8dd1-3a10-48e6-86ce-0e5275ed49e5), versión del 2024-11-13; consultado el 2026-11-19). Según la información conocida, toremifeno es un antagonista/modulador de receptores de estrógenos de la misma familia que el tamoxifeno, y su eficacia en cáncer de mama hormonodependiente está establecida. Mecanísticamente, su aplicabilidad a VIH no está demostrada.

La única publicación disponible (PMID 24520056, 2014) describe que los antagonistas de receptores de estrógenos, incluidos tamoxifeno y toremifeno, son fungicidas frente a *Cryptococcus*, se unen a proteínas con dominio EF-hand (como la calmodulina) y presentan sinergia con fluconazol y anfotericina B in vitro. La criptococosis es una infección oportunista importante en personas con VIH avanzado, por lo que el vínculo con VIH es **indirecto**: apuntaría, en todo caso, a un posible adyuvante frente a una infección oportunista asociada, no a una actividad antiviral contra el VIH.

La alta puntuación de TxGNN (0,9941) proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica; por sí misma no constituye evidencia clínica. Los datos compilados no establecen ningún mecanismo de acción antiviral directa.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [24520056](https://pubmed.ncbi.nlm.nih.gov/24520056/) | 2014 | Estudio preclínico (in vitro / animal) | mBio | Los antagonistas de receptores de estrógenos relacionados con tamoxifeno y toremifeno son fungicidas frente a *Cryptococcus*, se unen a proteínas EF-hand y presentan sinergia con fluconazol y anfotericina B |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 96004001 | FARESTON 60 mg COMPRIMIDOS | COMPRIMIDO | Orion Corporation | Autorizada, no comercializada |
| 96004002 | FARESTON 60 mg COMPRIMIDOS | COMPRIMIDO | Orion Corporation | Autorizada, no comercializada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Las autorizaciones de la tabla son de monofármaco y su titular es Orion Corporation.

<!-- review:begin es-lic-20261201s-toremifene-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Ambas autorizaciones están vigentes, son de monofármaco y su titular es Orion Corporation." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-toremifene-1 -->

<!-- review:begin es-lsmpc-20261225-toremifene-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de FARESTON 60 mg COMPRIMIDOS (número de registro 96004001), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento hormonal de primera línea del cáncer de mama metastásico hormono-dependiente en pacientes post-menopáusicas.
> Fareston no está recomendado para pacientes con tumores con receptores de estrógenos negativos.

Fuente: [FARESTON 60 mg COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/96004001/FT_96004001.html), sección 4.1 Indicaciones terapéuticas; número de registro 96004001; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-toremifene-1 -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Terapia hormonal (modulador selectivo de receptores de estrógenos); no es un citotóxico convencional |
| Clasificación de Emetogenicidad | Baja |
| Items de Monitoreo | Hemograma, función hepática, calcemia, electrolitos (potasio) y ECG (intervalo QT) |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

## Consideraciones de Seguridad

- **Contraindicaciones señaladas en el grafo de conocimiento (no proceden del prospecto)**: síndrome de QT largo (incluido el familiar), torsades de pointes, trombocitopenia, déficit de potasio, hipercalcemia, nefrocalcinosis, trastornos del metabolismo del fósforo, leucopenia e hiperplasia endometrial.
- **Interacciones farmacológicas**: se identificaron 350 interacciones. Entre las de nivel **mayor** figuran dexametasona, claritromicina, levofloxacino, dolasetrón, palonosetrón, ácido picosulfúrico, polietilenglicol 3350 con electrolitos y sulfato de sodio. Entre las de nivel moderado figuran famotidina, cimetidina, pioglitazona, loperamida, aprepitant, bisacodilo, metreleptina, miconazol, nateglinida, lactitol y lactulosa. Metronidazol es de nivel menor.
- **Relevancia para VIH**: el elevado número de interacciones sugiere un riesgo sustancial con regímenes antirretrovirales (sustratos o inhibidores de CYP3A4 y fármacos que prolongan el QT).

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el modelo (L5) y en un estudio preclínico sobre criptococosis, sin ensayos clínicos ni evidencia de actividad antiviral contra el VIH. Además, el riesgo de interacciones y de prolongación del QT es relevante en pacientes con tratamiento antirretroviral.

**Para avanzar se necesita:**
- Obtener el prospecto de la AEMPS (advertencias y contraindicaciones) y la indicación autorizada, actualmente ausentes.
- Completar los datos del mecanismo de acción (por ejemplo, mediante DrugBank).
- Estudios in vitro de actividad anti-VIH, o bien reformular la hipótesis hacia infecciones oportunistas asociadas (criptococosis).
- Análisis detallado de interacciones con antirretrovirales y evaluación del riesgo de QT.
- Revisión de la relevancia de las contraindicaciones del grafo de conocimiento frente a la información oficial del prospecto.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "comercializado en España como FARESTON 60 mg comprimidos" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Fareston (toremifene citrate) prescribing information, Kyowa Kirin, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2cab8dd1-3a10-48e6-86ce-0e5275ed49e5) |
| 2026-12-01 | «ambas vigentes» → sin estado | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de FARESTON 60 mg COMPRIMIDOS | Sección con fuente añadida | [FARESTON 60 mg COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/96004001/FT_96004001.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

