---
layout: default
title: Raloxifene
parent: Solo predicción del modelo (L5)
nav_order: 677
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
monitor_inn: "Raloxifene"
predicted_indications: ["duodenal ulcer (disease)", "hypoalphalipoproteinemia", "duodenal obstruction", "duodenogastric reflux"]
description: "Raloxifene: nueva indicación predicha, Úlcera duodenal (duodenal ulcer (disease)) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 15 (comercializadas: 6; autorizadas no comercializadas: 4)"
---

# Raloxifene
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

## Raloxifene: Úlcera duodenal (duodenal ulcer (disease))
{: .text-alpha }

## Resumen en Una Frase

Raloxifeno es un modulador selectivo de los receptores de estrógenos (SERM), utilizado originalmente para el tratamiento de la osteoporosis posmenopáusica.
El modelo TxGNN predice que podría ser efectivo para **úlcera duodenal**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata únicamente de una predicción computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Úlcera duodenal (duodenal ulcer (disease)) |
| Puntaje de Predicción TxGNN | 0.9972 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 6 de 15; autorizadas no comercializadas: 4; revocadas o suspendidas: 5) |
| Número de Autorizaciones | 15 (comercializadas: 6) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Raloxifene (traducción no oficial): «El raloxifeno es un agonista/antagonista estrogénico, comúnmente denominado modulador selectivo de los receptores de estrógenos (SERM). Las acciones biológicas del raloxifeno están mediadas en gran parte por su unión a los receptores de estrógenos. Esta unión da lugar a la activación de las vías estrogénicas en algunos tejidos (agonismo) y al bloqueo de las vías estrogénicas en otros (antagonismo).» Texto original en inglés: "Raloxifene is an estrogen agonist/antagonist, commonly referred to as a selective estrogen receptor modulator (SERM). The biological actions of raloxifene are largely mediated through binding to estrogen receptors. This binding results in activation of estrogenic pathways in some tissues (agonism) and blockade of estrogenic pathways in others (antagonism)." ([DailyMed: Evista (raloxifene hydrochloride) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fcaaa6dc-74e8-4fb8-800c-5574bf0f8de9), versión del 2026-02-11; consultado el 2026-11-19). Según la información conocida, raloxifeno es un SERM que interactúa con los receptores de estrógenos alfa (ESR1) y beta (ESR2), además del receptor acoplado a proteína G GPER1. También figura como sustrato de la aldehído oxidasa 1 (AOX1). Su eficacia en la osteoporosis posmenopáusica está bien establecida.

Sin embargo, **los datos no respaldan un vínculo mecanístico claro** con la úlcera duodenal. No se identifica una vía establecida hacia su fisiopatología (infección por *H. pylori*, secreción ácida, lesión por AINE). El puntaje alto del modelo (0.9972) refleja una predicción del modelo TxGNN (aprendizaje profundo), no una relación terapéutica verificada. La similitud con la indicación original está pendiente de evaluación.

Por ello, esta predicción debe considerarse una hipótesis exploratoria. Entre las otras predicciones del modelo, la hipoalfalipoproteinemia tiene una justificación biológica algo más plausible (efecto de raloxifeno sobre los lípidos), aunque tampoco cuenta con evidencia clínica en los datos compilados.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

Los textos de indicación aprobada no estaban disponibles en los datos compilados.

<!-- review:begin es-lic-20261105-raloxifene-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Se listan 5 de las 15 autorizaciones vigentes (todas de principio activo único). Los textos de indicación aprobada no estaban disponibles en los datos compilados." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-raloxifene-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 87122 | RALOXIFENO CINFAMED 60 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Cinfa S.A. | Comercializada |
| 75525 | RALOXIFENO KERN PHARMA 60 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Kern Pharma S.L. | Comercializada |
| 82373 | RALOXIFENO AUROVITAS 60 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Aurovitas Spain, S.A.U. | Comercializada |
| 10627002 | RALOXIFENO TEVA COMPRIMIDOS RECUBIERTOS EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Teva B.V. | Comercializada |
| 75432 | RALOXIFENO STADA 60 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorio Stada S.L. | Comercializada |
| 98073002 | EVISTA 60 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO | Substipharm | Comercializada |
| 76962 | RALOXIFENO TARBIS 60 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Tarbis Farma S.L. | Autorizada, no comercializada |
| 98073003 | EVISTA 60 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO | Substipharm | Autorizada, no comercializada |
| 98073001 | EVISTA 60 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO | Substipharm | Autorizada, no comercializada |
| 98074002 | OPTRUMA 60 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO | Eli Lilly Nederland B.V. | Autorizada, no comercializada |

Se muestran 10 de 15 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-raloxifene-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de RALOXIFENO CINFAMED 60 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG (número de registro 87122), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> raloxifeno cinfamed está indicado para el tratamiento y la prevención de la osteoporosis en mujeres posmenopáusicas. Raloxifeno reduce de forma significativa el riesgo de fracturas vertebrales osteoporóticas, pero no de fracturas de cadera.

Fuente: [RALOXIFENO CINFAMED 60 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/87122/FT_87122.html), sección 4.1 Indicaciones terapéuticas; número de registro 87122; ficha técnica actualizada: 2026-10-07; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-raloxifene-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones señaladas en el grafo de conocimiento** (no provienen del texto del prospecto, por lo que deben confirmarse): enfermedades tromboembólicas y vasculares (tromboflebitis, embolia pulmonar, trombofilia, síndrome antifosfolípido, oclusión de la arteria retiniana, accidente cerebrovascular, infarto cerebral, ataque isquémico transitorio, insuficiencia vertebrobasilar, trastornos cerebrovasculares, enfermedad coronaria), hipertensión, fibrilación auricular, hipertrigliceridemia, enfermedad hepática, enfermedad de la vesícula biliar y deterioro de la función renal.
- **Interacciones farmacológicas**: los datos compilados muestran únicamente interacciones farmacodinámicas con dianas (GPER1, ESR1, ESR2 y AOX1), no interacciones con otros fármacos de relevancia clínica.

Para las advertencias y contraindicaciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción es de nivel L5: solo se apoya en el modelo, sin ensayos ni literatura, y no existe un vínculo mecanístico plausible entre un SERM y la úlcera duodenal. Además, el perfil de contraindicaciones vasculares y hepáticas exige cautela.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (MOA) del fármaco para analizar un posible vínculo mecanístico
- Revisión de las advertencias y contraindicaciones del prospecto de la AEMPS
- Búsqueda sistemática de literatura y ensayos preclínicos sobre raloxifeno y patología gastroduodenal
- Considerar priorizar otras predicciones con mayor plausibilidad biológica (p. ej., hipoalfalipoproteinemia) antes de invertir en esta indicación

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "Se listan 5 de las 15 autorizaciones vigentes (todas de principio activo único)" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Evista (raloxifene hydrochloride) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fcaaa6dc-74e8-4fb8-800c-5574bf0f8de9) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de RALOXIFENO CINFAMED 60 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | Sección con fuente añadida | [RALOXIFENO CINFAMED 60 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/87122/FT_87122.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

