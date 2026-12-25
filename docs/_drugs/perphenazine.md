---
layout: default
title: Perphenazine
parent: Solo predicción del modelo (L5)
nav_order: 628
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "perphenazine"
predicted_indications: ["retinal dystrophy with or without extraocular anomalies", "syndromic myopia", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "hydranencephaly (disease)", "Charcot-Marie-Tooth disease, demyelinating, type 1G", "myopia 26, X-linked, female-limited", "congenital disorder of glycosylation with defective fucosylation", "myopia X-linked", "atypical glycine encephalopathy"]
description: "Perphenazine: nueva indicación predicha, Distrofia retiniana con o sin anomalías extraoculares (retinal dystrophy with or without extraocular anomalies) (nivel de evidencia L5). Indicación original: …"
---

# Perphenazine
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **9** 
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

## Perphenazine: Distrofia retiniana con o sin anomalías extraoculares (retinal dystrophy with or without extraocular anomalies)
{: .text-alpha }

## Resumen en Una Frase

La perfenazina es un antipsicótico fenotiazínico, utilizado originalmente para el tratamiento de la esquizofrenia y del trastorno mixto de ansiedad y depresión.
El modelo TxGNN predice que podría ser efectiva para **distrofia retiniana con o sin anomalías extraoculares**, pero **no hay ensayos clínicos** y solo **1 publicación**, que además describe un efecto adverso de otro fármaco, no un beneficio.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Distrofia retiniana con o sin anomalías extraoculares (retinal dystrophy with or without extraocular anomalies) |
| Puntaje de Predicción TxGNN | 0.9996 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Perphenazine (traducción no oficial): «La perfenazina actúa en todos los niveles del sistema nervioso central, en particular en el hipotálamo. Sin embargo, se desconocen el sitio y el mecanismo de acción de su efecto terapéutico.» Texto original en inglés: "Perphenazine has actions at all levels of the central nervous system, particularly the hypothalamus. However, the site and mechanism of action of therapeutic effect are not known." ([DailyMed: perphenazine prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0e87e78e-d39c-44fc-95a0-70cdb2a91941), versión del 2026-11-11; consultado el 2026-11-19). Según la información conocida, la perfenazina es una fenotiazina de alta potencia, cuya eficacia en esquizofrenia y en cuadros mixtos de ansiedad y depresión está establecida. No se ha podido establecer un vínculo mecanístico con la nueva indicación a partir de los datos compilados.

Los datos compilados no respaldan un vínculo mecanístico creíble. La única publicación disponible (PMID 14129300, de 1964) describe una retinopatía pigmentaria causada por **tioridazina**, otra fenotiazina. Es un reporte de efecto adverso, no una evidencia de beneficio. Sugiere que la toxicidad retiniana de las fenotiazinas es una preocupación de seguridad, no una justificación terapéutica.

El puntaje tan alto del modelo TxGNN (deep learning) (0.9996) proviene del modelo y puede reflejar similitudes que este aprendió entre enfermedades relacionadas, no evidencia biológica ni respaldo de datos clínicos. Debe interpretarse como una hipótesis sin sustento, no como una señal de eficacia.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [14129300](https://pubmed.ncbi.nlm.nih.gov/14129300/) | 1964 | Reporte de caso | The American Journal of Psychiatry | Retinopatía pigmentaria asociada a tioridazina (otro fármaco) con una dosis diaria máxima de 1400 mg. Es un reporte de efecto adverso, no de beneficio terapéutico. |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 29406 | DECENTAN 8 MG COMPRIMIDOS | COMPRIMIDO | Laboratorios Ern S.A. | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-perphenazine-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de DECENTAN 8 MG COMPRIMIDOS (número de registro 29406), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento de síndromes psicóticos agudos.
> Tratamiento de síndromes catatónicos.
> Tratamiento del delirio y otros síndromes psicóticos exógenos.
> Tratamiento de la agitación psicomotriz.

Fuente: [DECENTAN 8 MG COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/29406/FT_29406.html), sección 4.1 Indicaciones terapéuticas; número de registro 29406; ficha técnica actualizada: 2018-06-14; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-perphenazine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento** (relaciones fármaco-enfermedad, no texto del prospecto): síndrome de QT largo (incluido el familiar) y torsades de pointes, paro cardíaco súbito, infarto de miocardio, hipotensión ortostática, epilepsia, enfermedades de los ganglios basales, enfermedad hepática, neutropenia, agranulocitosis, trombocitopenia, glaucoma de ángulo abierto, hiperplasia benigna de próstata, trastorno bipolar maníaco, hiperglucemia, abuso o dependencia de sustancias, entre otras.
- **Interacciones farmacológicas**: se registraron 282 interacciones. Entre las de nivel **mayor** figuran bupropión, morfina y citrato de potasio. Entre las de nivel **moderado** figuran acarbosa, famotidina, epinefrina, metformina, pioglitazona, atropina, claritromicina y loperamida, entre otras.
- **Seguridad ocular**: las fenotiazinas se asocian a toxicidad retiniana (ver PMID 14129300), lo que va en contra de un posible uso en enfermedades de la retina.
- Para las advertencias y contraindicaciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo (L5): no hay ensayos clínicos, la única publicación describe un efecto adverso de otro fármaco, y no existe un mecanismo plausible. Además, la toxicidad retiniana de las fenotiazinas supone un riesgo de seguridad para esta indicación.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (MOA) del fármaco.
- Advertencias y contraindicaciones del prospecto de la AEMPS (hoy faltan).
- Evidencia preclínica que justifique un posible efecto en distrofias retinianas, y un análisis de la toxicidad retiniana.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: perphenazine prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0e87e78e-d39c-44fc-95a0-70cdb2a91941) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de DECENTAN 8 MG COMPRIMIDOS | Sección con fuente añadida | [DECENTAN 8 MG COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/29406/FT_29406.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

