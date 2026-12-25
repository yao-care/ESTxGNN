---
layout: default
title: Droperidol
parent: Solo predicción del modelo (L5)
nav_order: 269
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Droperidol: nueva indicación predicha, Síndrome de Tourette (nivel de evidencia L5). Indicación original: No disponible en los datos de las autorizaciones de la AEMPS"
monitor_inn: "DROPERIDOL"
predicted_indications: ["Tourette syndrome", "trichotillomania", "manic bipolar affective disorder", "attention deficit hyperactivity disorder, inattentive type", "nephrogenic syndrome of inappropriate antidiuresis", "attention deficit-hyperactivity disorder", "headache disorder", "common cold", "hypertrichosis (disease)", "specific developmental disorder"]
---

# Droperidol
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

## Droperidol: De Neuroléptico Inyectable a Síndrome de Tourette
{: .text-alpha }

## Resumen en Una Frase

Droperidol es un neuroléptico del grupo de las butirofenonas, comercializado en España como solución inyectable. Los datos compilados para este informe no incluyen el texto de su indicación autorizada.
El modelo TxGNN predice que podría ser efectivo para el **síndrome de Tourette**, pero **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata solo de una predicción del modelo.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los datos de las autorizaciones de la AEMPS |
| Nueva Indicación Predicha | Síndrome de Tourette |
| Puntaje de Predicción TxGNN | 0,9989 |
| Nivel de Evidencia | L5 (solo predicción del modelo) |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 4 de 5; revocadas o suspendidas: 1) |
| Número de Autorizaciones | 5 (comercializadas: 4) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Droperidol es (traducción no oficial): «Antagonista del receptor de serotonina 2a (5-HT2a); antagonista de los receptores de dopamina de tipo D2». Texto original en inglés: "Serotonin 2a (5-HT2a) receptor antagonist; D2-like dopamine receptor antagonist" ([ChEMBL CHEMBL1108 (droperidol): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1108), CC BY-SA 3.0; consultado el 2026-11-19). Según la información farmacológica conocida, droperidol es una butirofenona con potente antagonismo del receptor de dopamina D2.

Otros antagonistas D2 de la misma familia, como haloperidol y pimozida, se utilizan en el síndrome de Tourette. Por eso el mecanismo es plausible: los tics se asocian a una señalización dopaminérgica alterada en los ganglios basales, y bloquear los receptores D2 puede reducirlos.

Esta plausibilidad es solo teórica. No hay estudios con droperidol en esta indicación, y el alto puntaje de TxGNN es únicamente una predicción. El riesgo de prolongación del intervalo QT (advertencia de caja negra) limita además el uso crónico, que es el que requeriría un trastorno como Tourette.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

---

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 90791 | DROPERIDOL AGUETTANT 2,5 MG/ML SOLUCION INYECTABLE EFG | SOLUCIÓN INYECTABLE | Laboratoire Aguettant | Comercializada |
| 69837 | XOMOLIX 2,5 mg/ml SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Substipharm | Comercializada |
| 86009 | DROPERIDOL KALCEKS 2,5 MG/ML SOLUCION INYECTABLE EFG | SOLUCIÓN INYECTABLE | Kalceks As | Comercializada |
| 82997 | DROPERIDOL HIKMA 2,5 MG/ML SOLUCION INYECTABLE EFG | SOLUCIÓN INYECTABLE | Hikma Farmaceutica (Portugal) S.A. | Comercializada |
| 86008 | DROPERIDOL KALCEKS 1,25 MG/ML SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Kalceks As | Revocada |

Se muestran las 5 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Todas son formas inyectables, lo que es poco práctico para el tratamiento crónico de un trastorno de tics.

<!-- review:begin es-lic-20261105-droperidol-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Las cinco autorizaciones están vigentes y son de monofármaco. Todas son formas inyectables, lo que es poco práctico para el tratamiento crónico de un trastorno de tics." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-droperidol-1 -->

---

<!-- review:begin es-lsmpc-20261225-droperidol-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de DROPERIDOL AGUETTANT 2,5 MG/ML SOLUCION INYECTABLE EFG (número de registro 90791), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Prevención y tratamiento de náuseas y vómitos post-operatorios (NVPO) en adultos y, de segunda línea, en niños (2 a 11 años) y adolescentes (12 a 18 años).
> Prevención de náuseas y vómitos inducidos por la morfina y sus derivados durante la analgesia controlada por el paciente (ACP) en el postoperatorio en adultos.

Fuente: [DROPERIDOL AGUETTANT 2,5 MG/ML SOLUCION INYECTABLE EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/90791/FT_90791.html), sección 4.1 Indicaciones terapéuticas; número de registro 90791; ficha técnica actualizada: 2025-11-21; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-droperidol-1 -->

## Consideraciones de Seguridad

- **Advertencia principal**: riesgo de prolongación del intervalo QT (advertencia de caja negra), que limita el uso crónico.
- **Contraindicaciones (según el grafo de conocimiento TxGNN, no el prospecto)**:
  - Cardiovasculares: síndrome de QT largo (incluido el familiar), torsades de pointes, hipertensión, hipotensión ortostática, síndrome de taquicardia postural ortostática.
  - Neurológicas: enfermedad de los ganglios basales, distonía focal de la mano, blefaroespasmo, atrofia multisistémica.
  - Respiratorias: EPOC, insuficiencia respiratoria.
  - Otras: enfermedad renal, enfermedad hepática, feocromocitoma, déficit de potasio.
- **Interacciones farmacológicas**: se registraron 100 interacciones, de las que se muestran 20. Las de nivel **mayor** incluyen:
  - hidrocortisona, morfina, naloxona;
  - claritromicina, dolasetrón;
  - anfotericina B (varias formulaciones);
  - ácido picosulfúrico y polietilenglicol con electrolitos.

  Entre las de nivel **moderado** figuran famotidina, epinefrina, loperamida, lorcaserina, bisacodilo, difenoxina, difenoxilato, dronabinol y aceite de ricino.

El texto de advertencias y contraindicaciones del prospecto de la AEMPS no está disponible en los datos compilados. Debe consultarse el prospecto para la información de seguridad completa.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La indicación se basa solo en la predicción del modelo (L5), sin ensayos clínicos ni literatura. La formulación solo inyectable y el riesgo de QT hacen poco viable el uso crónico en Tourette. Existen alternativas con antagonistas D2 mejor establecidos.

**Para avanzar se necesita:**
- Datos de evidencia clínica o preclínica de droperidol en síndrome de Tourette.
- Texto de advertencias, contraindicaciones e indicación autorizada del prospecto de la AEMPS.
- Datos detallados del mecanismo de acción (MOA).
- Evaluación de compatibilidad de vía y formulación para tratamiento crónico.

**Nota sobre otras indicaciones predichas para droperidol:**
- **Cefalea / migraña** (puntaje 0,9947): nivel L3 y recomendación *Proceed with Guardrails*. Hay un ensayo clínico terminado anticipadamente (NCT01406860, 19 participantes), varias revisiones y un ensayo aleatorizado controlado con placebo publicado (PMID 12552051). El uso se limitaría a urgencias con monitorización del QT.
- **Trastorno bipolar maníaco** (puntaje 0,9982): nivel L3, como pregunta de investigación. La evidencia procede sobre todo de revisiones Cochrane sobre agitación y psicosis aguda, no de tratamiento específico de la manía.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "Las cinco autorizaciones están vigentes y son de monofármaco" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL1108 (droperidol): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1108) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de DROPERIDOL AGUETTANT 2,5 MG/ML SOLUCION INYECTABLE EFG | Sección con fuente añadida | [DROPERIDOL AGUETTANT 2,5 MG/ML SOLUCION INYECTABLE EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/90791/FT_90791.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

