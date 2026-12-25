---
layout: default
title: Chlorpromazine
parent: Solo predicción del modelo (L5)
nav_order: 174
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "Chlorpromazine"
predicted_indications: ["retinal dystrophy with or without extraocular anomalies", "congenital disorder of glycosylation with defective fucosylation", "myopia X-linked", "syndromic myopia", "hydranencephaly (disease)", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "myopia 26, X-linked, female-limited", "Charcot-Marie-Tooth disease, demyelinating, type 1G", "atypical glycine encephalopathy"]
description: "Chlorpromazine: nueva indicación predicha, Distrofia retiniana con o sin anomalías extraoculares (retinal dystrophy with or without extraocular anomalies) (nivel de evidencia L5). Indicación original…"
---

# Chlorpromazine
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

## Chlorpromazine: Distrofia retiniana con o sin anomalías extraoculares (retinal dystrophy with or without extraocular anomalies)
{: .text-alpha }

## Resumen en Una Frase

La clorpromazina es un antipsicótico clásico utilizado originalmente para el tratamiento de la esquizofrenia, los trastornos psicóticos y la fase maníaca del trastorno bipolar.
El modelo TxGNN predice que podría ser efectiva para **distrofia retiniana con o sin anomalías extraoculares**, pero **no existen ensayos clínicos** y solo hay **1 publicación**, que describe reacciones fototóxicas (una señal de efecto adverso, no terapéutica).

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Distrofia retiniana con o sin anomalías extraoculares (retinal dystrophy with or without extraocular anomalies) |
| Puntaje de Predicción TxGNN | 0.9995 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 4 de 4) |
| Número de Autorizaciones | 4 (comercializadas: 4) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Chlorpromazine (traducción no oficial): «No se conoce el mecanismo preciso por el cual se producen los efectos terapéuticos de la clorpromazina. Las principales acciones farmacológicas son psicotrópicas. También ejerce actividad sedante y antiemética. La clorpromazina tiene acciones en todos los niveles del sistema nervioso central –principalmente en los niveles subcorticales–, así como en múltiples sistemas orgánicos.» Texto original en inglés: "The precise mechanism whereby the therapeutic effects of chlorpromazine are produced is not known. The principal pharmacological actions are psychotropic. It also exerts sedative and antiemetic activity. Chlorpromazine has actions at all levels of the central nervous system –primarily at subcortical levels – as well as on multiple organ systems." ([DailyMed: chlorpromazine prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bd02d051-2a34-4cd3-a137-b965c0381267), versión del 2026-11-10; consultado el 2026-11-19). Según la información farmacológica conocida, la clorpromazina actúa como antagonista de múltiples receptores: dopaminérgicos (D1 a D5), serotoninérgicos (5-HT1A, 5-HT2A, 5-HT2C, 5-HT6, 5-HT7), adrenérgicos α2 y de histamina H1. Su efecto antipsicótico se atribuye principalmente al antagonismo del receptor D2.

La relación entre la indicación original (trastornos psiquiátricos) y la distrofia retiniana es muy débil. La única publicación disponible (JAMA, 1967) describe reacciones fototóxicas con dosis altas de clorpromazina y tioridazina. La clorpromazina se acumula en tejidos con melanina, como el epitelio pigmentario de la retina, lo que sugiere un posible **daño** y no un beneficio en esta enfermedad.

Por tanto, el puntaje elevado del modelo no está respaldado por un mecanismo terapéutico identificable: proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [5336672](https://pubmed.ncbi.nlm.nih.gov/5336672/) | 1967 | Revisión / casos (toxicidad) | JAMA | Reacciones fototóxicas inducidas por dosis altas de clorpromazina y tioridazina; señal de seguridad, no de eficacia |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 42934 | LARGACTIL 100 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Neuraxpharm Spain S.L. | Comercializada |
| 23665 | LARGACTIL 25 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Neuraxpharm Spain S.L. | Comercializada |
| 19622 | LARGACTIL 5 mg/ml SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Neuraxpharm Spain S.L. | Comercializada |
| 23661 | LARGACTIL 40mg/ml GOTAS ORALES EN SOLUCION | GOTAS ORALES EN SOLUCIÓN | Neuraxpharm Spain S.L. | Comercializada |

Se muestran las 4 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Las autorizaciones de la tabla son de medicamentos de un solo principio activo y su titular es Neuraxpharm Spain S.L.

<!-- review:begin es-lic-20261201s-chlorpromazine-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Todas las autorizaciones son de medicamentos de un solo principio activo, vigentes, y su titular es Neuraxpharm Spain S.L." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-chlorpromazine-1 -->

<!-- review:begin es-lsmpc-20261225-chlorpromazine-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de LARGACTIL 40mg/ml GOTAS ORALES EN SOLUCION (número de registro 23661), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> - Estados de agitación psicomotriz: psicosis agudas, crisis maniacas, accesos delirantes, síndromes confusionales, procesos psicogeriátricos, etc.
> - Procesos psicóticos: esquizofrenia, síndromes delirantes crónicos.

Fuente: [LARGACTIL 40mg/ml GOTAS ORALES EN SOLUCION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/23661/FT_23661.html), sección 4.1 Indicaciones terapéuticas; número de registro 23661; ficha técnica actualizada: 2023-09-18; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-chlorpromazine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones señaladas en el grafo de conocimiento** (no proceden del texto del prospecto, por lo que deben verificarse): síndrome de QT largo (incluido el familiar), torsades de pointes, parada cardíaca súbita, enfermedad de la conducción cardíaca, infarto de miocardio, hipotensión ortostática, síndrome de taquicardia postural ortostática, atrofia multisistémica, epilepsia, enfermedades de los ganglios basales, distonía focal de la mano, blefaroespasmo, enfermedad hepática, enfermedad de la vesícula biliar, trombocitopenia, neutropenia, agranulocitosis, leucopenia, anemias (incluida la macrocítica), hemoglobinopatías, hiperglucemia, obesidad, hiperplasia benigna de próstata, carcinoma de mama femenino y abuso o dependencia de sustancias.
- **Interacciones farmacológicas**: los datos compilados corresponden a perfiles de afinidad por dianas farmacológicas (receptores dopaminérgicos, serotoninérgicos, adrenérgicos α2 e histaminérgico H1, entre otros) y no a interacciones con otros fármacos concretos. Estas dianas implican posible efecto aditivo con otros depresores del sistema nervioso central, antihipertensivos y fármacos que prolonguen el intervalo QT.
- **Señal específica de esta predicción**: la fototoxicidad y la acumulación en tejidos pigmentados, incluida la retina, aconsejan especial cautela en enfermedades oculares.

Para las advertencias principales y contraindicaciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para distrofia retiniana carece de ensayos clínicos y de un mecanismo terapéutico plausible, y la única publicación apunta a toxicidad retiniana potencial. El puntaje alto del modelo no basta para avanzar.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto oficial de la AEMPS (advertencias, contraindicaciones e indicaciones autorizadas), que es un vacío bloqueante para el cribado de seguridad.
- Completar los datos del mecanismo de acción (por ejemplo, mediante consulta a DrugBank).
- Evaluar la toxicidad ocular y retiniana de la clorpromazina con estudios preclínicos o de mecanismo antes de considerar cualquier uso en enfermedades de la retina.
- Si se quiere priorizar una línea de investigación, considerar la esquizofrenia de inicio temprano como pregunta de investigación, con revisión de seguridad en población joven (síntomas extrapiramidales, sedación, efectos metabólicos) y comparación con antipsicóticos de segunda generación.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: chlorpromazine prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bd02d051-2a34-4cd3-a137-b965c0381267) |
| 2026-12-01 | «todas vigentes» → sin estado | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de LARGACTIL 40mg/ml GOTAS ORALES EN SOLUCION | Sección con fuente añadida | [LARGACTIL 40mg/ml GOTAS ORALES EN SOLUCION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/23661/FT_23661.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

