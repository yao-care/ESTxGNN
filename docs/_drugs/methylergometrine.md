---
layout: default
title: Methylergometrine
parent: Solo predicción del modelo (L5)
nav_order: 514
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Methylergometrine: nueva indicación predicha, Hipertricosis (nivel de evidencia L5). Indicación original: No disponible en los datos compilados (las autorizaciones no incluyen…"
monitor_inn: "methylergometrine"
predicted_indications: ["hypertrichosis (disease)", "pulmonary hypertension", "migraine disorder", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "kyphoscoliotic heart disease", "migraine with brainstem aura", "nephrogenic syndrome of inappropriate antidiuresis"]
drugbank_id: DB00353
---

# Methylergometrine
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **10** 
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

## Metilergometrina: De Indicación Original No Especificada a Hipertricosis
{: .text-alpha }

## Resumen en Una Frase

Metilergometrina es un alcaloide semisintético del cornezuelo del centeno con actividad uterotónica, que consta en los datos de CIMA (AEMPS) como Methergin (comprimidos e inyectable). No se dispone del texto de la indicación aprobada en las autorizaciones.
El modelo TxGNN predice que podría ser efectiva para **hipertricosis**, pero **no hay ensayos clínicos ni publicaciones** que respalden esta dirección, por lo que se trata únicamente de una predicción del modelo.

<!-- review:begin es-lic-20261201s-methylergometrine-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Metilergometrina es un alcaloide semisintético del cornezuelo del centeno con actividad uterotónica, comercializado en España como Methergin (comprimidos e inyectable)." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-methylergometrine-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los datos compilados (las autorizaciones no incluyen texto de indicación) |
| Nueva Indicación Predicha | Hipertricosis |
| Puntaje de Predicción TxGNN | 0,9987 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 2; autorizadas no comercializadas: 1) |
| Número de Autorizaciones | 2 (comercializadas: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Methylergometrine (traducción no oficial): «El maleato de metilergonovina actúa directamente sobre el músculo liso del útero y aumenta el tono, la frecuencia y la amplitud de las contracciones rítmicas. De este modo, induce un efecto uterotónico tetánico rápido y sostenido que acorta el tercer período del parto y reduce la pérdida de sangre.» Texto original en inglés: "Methylergonovine maleate acts directly on the smooth muscle of the uterus and increases the tone, rate, and amplitude of rhythmic contractions. Thus, it induces a rapid and sustained tetanic uterotonic effect which shortens the third stage of labor and reduces blood loss." ([DailyMed: methylergonovine maleate prescribing information, Breckenridge Pharmaceutical, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8bccff44-2a39-400a-b8a4-2eb5249fdbc8), versión del 2026-10-23; consultado el 2026-12-01). Según la información conocida, la metilergometrina es un alcaloide semisintético del cornezuelo que actúa como agonista de receptores serotoninérgicos 5-HT2 y alfa-adrenérgicos, con actividad uterotónica.

**La predicción no resulta razonable desde el punto de vista biológico.** No se ha establecido ningún vínculo mecanístico entre estas acciones y la regulación del crecimiento del folículo piloso. El puntaje elevado procede del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica. Además, la hipertricosis es un efecto adverso conocido de otros fármacos (por ejemplo, minoxidil y ciclosporina), por lo que un papel terapéutico es poco plausible y la dirección del efecto es incierta.

### Otras predicciones del modelo (para contexto)

| Posición | Indicación predicha | Puntaje TxGNN | Nivel | Valoración |
|------|------|------|------|------|
| 2 | Hipertensión pulmonar | 0,9986 | L5 | Sin respaldo; los agonistas 5-HT2B derivados del cornezuelo se asocian a hipertensión arterial pulmonar y valvulopatía, por lo que existe una señal de seguridad |
| 3 | Migraña | 0,9984 | L4 | Biológicamente plausible (la metilergometrina es el metabolito activo de la metisergida), pero con barreras de seguridad cardiovascular y fibrótica |
| 4 | Hipertricosis universal congénita tipo Ambras | 0,9982 | L5 | Sin fundamento mecanístico |
| 9 | Migraña con aura del tronco encefálico | 0,9977 | L5 | Perfil de seguridad desfavorable por riesgo isquémico teórico |

La migraña (posición 3) es la única predicción con alguna plausibilidad biológica y literatura indirecta, aunque los fármacos disponibles actualmente (triptanes, gepantes, anticuerpos anti-CGRP) son más seguros.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para hipertricosis.

---

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 25658 | METHERGIN 0,2 mg/ml SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Essential Pharma Limited | Comercializada |
| 78949 | METHERGIN 0,125 MG COMPRIMIDOS RECUBIERTOS | COMPRIMIDO RECUBIERTO | Essential Pharma Limited | Autorizada, no comercializada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

---

<!-- review:begin es-lsmpc-20261225-methylergometrine-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de METHERGIN 0,2 mg/ml SOLUCION INYECTABLE (número de registro 25658), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Methergín inyectable está indicado en mujeres adultas en el tratamiento de:
> - Atonía y hemorragias del alumbramiento y del posparto.
> - Alumbramiento dirigido, maniobra de Credé.
> - Hemorragias uterinas en el curso de cesáreas.
> - Subinvolución uterina, loquiómetra.
> - Hemorragias tardías del parto.
> - Hemorragias del aborto, abortos iniciados e incompletos.
> - Legrados.

Fuente: [METHERGIN 0,2 mg/ml SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/25658/FT_25658.html), sección 4.1 Indicaciones terapéuticas; número de registro 25658; ficha técnica actualizada: 2023-08-31; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-methylergometrine-1 -->

## Consideraciones de Seguridad

- **Enfermedades asociadas a contraindicación según el grafo de conocimiento** (no proceden del prospecto): hipertensión, epilepsia, enfermedad renal, piouréter, enfermedad hepática, enfermedad de la vesícula biliar, ictus y trastornos cerebrovasculares, infarto cerebral, arteriosclerosis obliterante y síndrome HELLP.
- **Interacciones farmacológicas**: se identificaron 92 interacciones. Entre las de nivel **mayor** figuran isometepteno, epinefrina (incluidas las formas oftálmica y tópica), lorcaserina, claritromicina y efedrina (incluida la nasal). Entre las de nivel **moderado** figuran doxiciclina, tetraciclina, minociclina, aprepitant, dexametasona, cimetidina, eluxadolina, clotrimazol, miconazol, fenilbutirato de glicerol, metreleptina y troglitazona.
- **Señales de seguridad ligadas a las indicaciones predichas**: riesgo de vasoconstricción coronaria, vasoespasmo, fibrosis retroperitoneal y pulmonar (observada con metisergida), y valvulopatía o hipertensión pulmonar por agonismo 5-HT2B.

Consultar el prospecto para las advertencias y contraindicaciones oficiales, que no están disponibles en los datos compilados.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para hipertricosis carece de ensayos, literatura y mecanismo plausible (nivel L5), y el perfil farmacológico sugiere que el efecto podría ser contrario o generar riesgos de seguridad. No se recomienda avanzar.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de la AEMPS (advertencias, contraindicaciones e indicaciones aprobadas), actualmente una laguna bloqueante para el cribado de seguridad.
- Completar los datos del mecanismo de acción desde DrugBank.
- Si se desea explorar alguna dirección, priorizar la migraña con una revisión sistemática del riesgo cardiovascular y fibrótico, frente a alternativas más seguras.
- Evaluar la compatibilidad de vías de administración y la similitud con la indicación original, hoy pendientes.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | «comercializado como Methergin» → consta en CIMA | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: methylergonovine maleate prescribing information, Breckenridge Pharmaceutical, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8bccff44-2a39-400a-b8a4-2eb5249fdbc8) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de METHERGIN 0,2 mg/ml SOLUCION INYECTABLE | Sección con fuente añadida | [METHERGIN 0,2 mg/ml SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/25658/FT_25658.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

