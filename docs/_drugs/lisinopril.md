---
layout: default
title: Lisinopril
parent: Solo predicción del modelo (L5)
nav_order: 476
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
monitor_inn: "LISINOPRIL"
predicted_indications: ["pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "malignant hypertensive renal disease", "Braddock syndrome", "chronic pulmonary heart disease", "autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome"]
description: "Lisinopril: nueva indicación predicha, Pulmonary hypertension with unclear multifactorial mechanism (nivel de evidencia L5). En España, autorizaciones de la AEMPS: al menos 20"
---

# Lisinopril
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

## Lisinopril: Pulmonary hypertension with unclear multifactorial mechanism
{: .text-alpha }

## Resumen en Una Frase

Lisinopril es un inhibidor de la enzima convertidora de angiotensina (IECA), utilizado originalmente para el tratamiento de la hipertensión arterial y el infarto de miocardio.
El modelo TxGNN predice que podría ser efectivo para **infarto de miocardio posterolateral**, con una puntuación muy alta, pero **sin ensayos clínicos ni publicaciones** específicas que respalden esta predicción.
Se trata de un subtipo anatómico de una indicación ya conocida, por lo que no constituye un reposicionamiento genuino.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Pulmonary hypertension with unclear multifactorial mechanism |
| Puntaje de Predicción TxGNN | 0.9989 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 13; revocadas o suspendidas: 7) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Lisinopril (traducción no oficial): «El lisinopril inhibe la enzima convertidora de angiotensina (ECA) en seres humanos y en animales. La ECA es una peptidil dipeptidasa que cataliza la conversión de la angiotensina I en la sustancia vasoconstrictora angiotensina II. La angiotensina II también estimula la secreción de aldosterona por la corteza suprarrenal.» Texto original en inglés: "Lisinopril inhibits angiotensin-converting enzyme (ACE) in human subjects and animals. ACE is a peptidyl dipeptidase that catalyzes the conversion of angiotensin I to the vasoconstrictor substance, angiotensin II. Angiotensin II also stimulates aldosterone secretion by the adrenal cortex." ([DailyMed: Qbrelis (lisinopril) prescribing information, Azurity Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9f6e4e57-a489-4b36-b093-b93865d3717c), versión del 2025-12-16; consultado el 2026-11-19). Según la información conocida, lisinopril pertenece a la clase de los IECA: bloquea la conversión de angiotensina I en angiotensina II, lo que reduce la vasoconstricción y la carga hemodinámica sobre el corazón.

El infarto de miocardio ya figura entre las indicaciones originales de lisinopril. El infarto posterolateral es un subtipo anatómico del infarto de miocardio, por lo que el beneficio de la inhibición de la ECA (menor remodelado ventricular y menor mortalidad tras el infarto) se extiende de forma plausible a esta localización.

La puntuación alta del modelo refleja sobre todo la relación ontológica con la enfermedad de origen y no aporta evidencia nueva.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

---

## Información de Mercado en España

Se listan las 5 principales (el texto de indicación aprobada no figura en los datos compilados):

<!-- review:begin es-lic-20261105-lisinopril-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Se identificaron 20 autorizaciones vigentes, todas de monofármaco, en forma de comprimido. Se listan las 5 principales (el texto de indicación aprobada no figura en los datos compilados):" Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-lisinopril-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 64562 | LISINOPRIL CINFA 20 mg COMPRIMIDOS EFG | COMPRIMIDO | Laboratorios Cinfa S.A. | Comercializada |
| 65530 | LISINOPRIL VIATRIS 5 MG COMPRIMIDOS EFG | COMPRIMIDO | Viatris Pharmaceuticals S.L. | Comercializada |
| 59129 | PRINIVIL 20 mg COMPRIMIDOS | COMPRIMIDO | Pan Quimica Farmaceutica S.A. | Comercializada |
| 63961 | LISINOPRIL TEVA-RATIOPHARM 5 mg COMPRIMIDOS EFG | COMPRIMIDO | Teva Pharma S.L.U. | Comercializada |
| 65253 | LISINOPRIL NORMON 5 mg COMPRIMIDOS EFG | COMPRIMIDO | Laboratorios Normon S.A. | Comercializada |

Se muestran 5 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

---

<!-- review:begin es-lsmpc-20261225-lisinopril-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de LISINOPRIL CINFA 20 mg COMPRIMIDOS EFG (número de registro 64562), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Hipertensión
> Tratamiento de la hipertensión.
> Insuficiencia cardiaca
> Tratamiento de la insuficiencia cardiaca sintomática.

Fuente: [LISINOPRIL CINFA 20 mg COMPRIMIDOS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/64562/FT_64562.html), sección 4.1 Indicaciones terapéuticas; número de registro 64562; ficha técnica actualizada: 2026-11-26; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-lisinopril-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones y enfermedades de riesgo (según el grafo de conocimiento, no el prospecto)**: angioedema (adquirido, hereditario o inducido por bloqueadores del sistema renina-angiotensina-aldosterona), enfermedad renal, enfermedad hepática y encefalopatía hepática, pancreatitis, enfermedad de la vesícula biliar, lupus eritematoso sistémico y otras enfermedades del tejido conectivo, diabetes y cetoacidosis diabética, deficiencia de potasio, neutropenia y agranulocitosis, estenosis aórtica, hipotensión, hiperparatiroidismo y enfermedad ósea.
- **Interacciones Farmacológicas**: se registraron 100 interacciones. Entre las principales destacan las de nivel **mayor** con **citrato de potasio** y **bicarbonato de potasio** (riesgo de hiperpotasemia). Las de nivel moderado incluyen corticoides (hidrocortisona, dexametasona, betametasona, budesonida, triamcinolona), antidiabéticos (metformina, alogliptina, saxagliptina, canagliflozina, dapagliflozina, empagliflozina, clorpropamida), ácido acetilsalicílico, morfina, bupropión, dronabinol, ácido picosulfúrico y polietilenglicol con electrolitos.

Para las advertencias del prospecto, consultar la ficha técnica oficial.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción es de alta puntuación, pero corresponde a un subtipo anatómico de una indicación ya aprobada (infarto de miocardio) y no cuenta con ensayos ni literatura específicos; por tanto, no aporta una oportunidad real de reposicionamiento.

**Para avanzar se necesita:**
- Descargar y analizar el prospecto oficial de la AEMPS (advertencias, contraindicaciones e indicaciones aprobadas), ya que su ausencia impide completar el cribado de seguridad.
- Obtener los datos del mecanismo de acción desde DrugBank.
- Confirmar si el infarto posterolateral ya está cubierto por la indicación de infarto de miocardio en la ficha técnica, lo que haría innecesaria una nueva indicación.
- Priorizar, si se busca reposicionamiento real, candidatas mejor respaldadas del mismo conjunto, como la **cardiopatía pulmonar crónica** (nivel L3; dos estudios clínicos antiguos y pequeños con lisinopril, PMID 17047621 y 14524095, de diseño no verificado), que requeriría confirmación con ensayos controlados.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Se identificaron 20 autorizaciones vigentes, todas de monofármaco, en forma de comprimido" | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Qbrelis (lisinopril) prescribing information, Azurity Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9f6e4e57-a489-4b36-b093-b93865d3717c) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de LISINOPRIL CINFA 20 mg COMPRIMIDOS EFG | Sección con fuente añadida | [LISINOPRIL CINFA 20 mg COMPRIMIDOS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/64562/FT_64562.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

