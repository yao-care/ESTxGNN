---
layout: default
title: Nicardipine
parent: Solo predicción del modelo (L5)
nav_order: 563
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
monitor_inn: "nicardipine"
predicted_indications: ["pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "malignant hypertensive renal disease", "Braddock syndrome"]
description: "Nicardipine: nueva indicación predicha, Pulmonary hypertension owing to lung disease and/or hypoxia (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 9 (comercializadas: 5)"
---

# Nicardipine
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

## Nicardipine: Pulmonary hypertension owing to lung disease and/or hypoxia
{: .text-alpha }

## Resumen en Una Frase

Nicardipino es un antagonista del calcio (dihidropiridina) utilizado originalmente para el tratamiento de la hipertensión arterial.
El modelo TxGNN predice que podría ser efectivo para **hipertensión pulmonar secundaria a enfermedad pulmonar y/o hipoxia**,
pero **no existen ensayos clínicos registrados** y la literatura disponible es mayoritariamente indirecta (preclínica o general), por lo que se trata de una hipótesis de investigación.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Pulmonary hypertension owing to lung disease and/or hypoxia |
| Puntaje de Predicción TxGNN | 0.9926 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 5 de 9; revocadas o suspendidas: 4) |
| Número de Autorizaciones | 9 (comercializadas: 5) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Nicardipine (traducción no oficial): «Nicardipino inhibe la entrada transmembrana de iones de calcio en el músculo cardíaco y el músculo liso sin modificar las concentraciones séricas de calcio. Los procesos contráctiles del músculo cardíaco y del músculo liso vascular dependen del movimiento de iones de calcio extracelulares hacia el interior de estas células a través de canales iónicos específicos.» Texto original en inglés: "Nicardipine inhibits the transmembrane influx of calcium ions into cardiac muscle and smooth muscle without changing serum calcium concentrations. The contractile processes of cardiac muscle and vascular smooth muscle are dependent upon the movement of extracellular calcium ions into these cells through specific ion channels." ([DailyMed: Nicardipine Hydrochloride In Sodium Chloride (nicardipine hydrochloride) prescribing information, WG Critical Care, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9ffe6b6f-b8bc-413f-9bec-7639e9d71d3d), versión del 2026-07-31; consultado el 2026-11-19). Según la información conocida, nicardipino es un bloqueador de los canales de calcio tipo L de la clase de las dihidropiridinas, que relaja el músculo liso vascular y reduce la resistencia vascular. Su eficacia en la hipertensión arterial está establecida y, mecanísticamente, podría ser aplicable a la hipertensión pulmonar.

El vínculo plausible es que la vasoconstricción pulmonar hipóxica depende en parte de la entrada de calcio en el músculo liso de las arterias pulmonares. Un estudio fisiológico experimental en perros (PMID 3132192, 1988) examinó el efecto del nicardipino sobre dicha vasoconstricción.

Existen, sin embargo, importantes reservas. Los bloqueadores del calcio pueden empeorar el intercambio gaseoso al atenuar la vasoconstricción hipóxica beneficiosa (agravando el desajuste V/Q), y las guías no los recomiendan para la hipertensión pulmonar por enfermedad pulmonar. La alta puntuación de TxGNN es una predicción computacional, no una confirmación clínica.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Se muestran las publicaciones más cercanas al tema. Ninguna es un ECA y ninguna evalúa nicardipino en hipertensión pulmonar en humanos.

<!-- review:begin es-lic-20261105-nicardipine-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Hay 9 autorizaciones vigentes en total, todas de medicamentos de un solo principio activo; aquí se muestran las 5 principales." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-nicardipine-1 -->

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [3132192](https://pubmed.ncbi.nlm.nih.gov/3132192/) | 1988 | Estudio fisiológico experimental (perros) | British Journal of Anaesthesia | Evalúa el efecto del nicardipino sobre la vasoconstricción pulmonar hipóxica regional en 14 perros; dosis altas aumentaron el gasto cardíaco |
| [19035721](https://pubmed.ncbi.nlm.nih.gov/19035721/) | 2008 | Estudio clínico | Journal of Neurosurgery | Nicardipino intravenoso en emergencias hipertensivas por enfermedad cerebral aguda y su efecto sobre la oxigenación cerebral (no es hipertensión pulmonar) |
| [2693295](https://pubmed.ncbi.nlm.nih.gov/2693295/) | 1989 | Revisión | Fundamental & Clinical Pharmacology | Neurofarmacología clínica de los antagonistas del calcio; uso en isquemia cerebral, vasoespasmo e hipoxia |
| [3288055](https://pubmed.ncbi.nlm.nih.gov/3288055/) | 1988 | Revisión | Annals of the New York Academy of Sciences | Fisiopatología general de los cardiomiocitos aislados; relevancia indirecta |
| [1735870](https://pubmed.ncbi.nlm.nih.gov/1735870/) | 1992 | Revisión | Journal of Post Anesthesia Nursing | Hipertensión postoperatoria aguda en pacientes hipertensos; relevancia indirecta |
| [14751848](https://pubmed.ncbi.nlm.nih.gov/14751848/) | 2004 | Preclínico | Am J Physiol Lung Cell Mol Physiol | Entrada de calcio inducida por 5-HT en arteria intrapulmonar de rata; contexto de vasoconstricción pulmonar |
| [22366846](https://pubmed.ncbi.nlm.nih.gov/22366846/) | 2012 | Preclínico (ratones) | Anesthesia and Analgesia | Hipotensión inducida por nimodipino/nicardipino y memoria; fármaco y contexto distintos |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 60975 | VASONASE 1 mg/ml SOLUCIÓN PARA PERFUSIÓN | SOLUCIÓN PARA PERFUSIÓN | Laboratoire X.O | Comercializada |
| 58330 | VASONASE 30 mg CÁPSULAS DURAS | CÁPSULA DURA | Laboratoire X.O | Comercializada |
| 56305 | VASONASE 20 mg COMPRIMIDOS RECUBIERTOS | COMPRIMIDO RECUBIERTO | Laboratoire X.O | Comercializada |
| 56464 | FLUSEMIDE 20 mg COMPRIMIDOS | COMPRIMIDO | Laboratorios Q Pharma S.L. | Comercializada |
| 60976 | NERDIPINA RETARD 40 mg CAPSULAS DURAS DE LIBERACION PROLONGADA | CÁPSULA DURA DE LIBERACIÓN PROLONGADA | Ferrer Internacional S.A. | Comercializada |
| 56321 | NERDIPINA 20 MG COMPRIMIDOS RECUBIERTOS | COMPRIMIDO RECUBIERTO CON PELÍCULA | Ferrer Internacional S.A. | Revocada |
| 59130 | LINCIL 30 mg COMPRIMIDOS | COMPRIMIDO | Kern Pharma S.L. | Revocada |
| 56370 | LINCIL 20 mg COMPRIMIDOS | COMPRIMIDO | Kern Pharma S.L. | Revocada |
| 60943 | VASONASE RETARD 40 mg CÁPSULAS DURAS DE LIBERACIÓN MODIFICADA | CÁPSULA DURA DE LIBERACIÓN PROLONGADA | Laboratoire X.O | Revocada |

Se muestran las 9 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-nicardipine-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de VASONASE 1 mg/ml SOLUCIÓN PARA PERFUSIÓN (número de registro 60975), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Nicardipino por vía intravenosa está indicado en el tratamiento de la hipertensión aguda potencialmente mortal, especialmente en caso de:
> - Hipertensión arterial maligna/encefalopatía hipertensiva
> - Disección aórtica, cuando el tratamiento con betabloqueantes de acción corta no resulte adecuado, o en combinación con un betabloqueante cuando el agonista beta-adrenérgico en monoterapia no sea eficaz
> - Preeclampsia grave, cuando no se recomienden o estén contraindicados otros agentes antihipertensivos intravenosos

Fuente: [VASONASE 1 mg/ml SOLUCIÓN PARA PERFUSIÓN — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/60975/FT_60975.html), sección 4.1 Indicaciones terapéuticas; número de registro 60975; ficha técnica actualizada: 2026-05-06; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-nicardipine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no proceden del prospecto):** enfermedad hepática, enfermedad de la vesícula biliar, trastornos hipotensivos, insuficiencia renal, hemorragia intracerebral, infarto cerebral, susceptibilidad a ictus isquémico, trastornos cerebrovasculares, oclusión de arteria cerebral e infarto del tronco encefálico.
- **Interacciones farmacológicas:** se identificaron 162 interacciones. Entre las principales:
  - **Mayor:** dolasetrón.
  - **Moderadas:** hidrocortisona, bupropión, aprepitant, triamcinolona, morfina, ácido acetilsalicílico, dexametasona, betametasona, cimetidina, miconazol, sulfato de magnesio, canagliflozina, dapagliflozina y empagliflozina, entre otras.
- Para advertencias y contraindicaciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el modelo y en estudios preclínicos o indirectos, sin ensayos clínicos. Además, los bloqueadores del calcio pueden empeorar el intercambio gaseoso en la hipertensión pulmonar por enfermedad pulmonar y las guías no los recomiendan, de modo que el balance actual no justifica avanzar.

**Para avanzar se necesita:**
- Datos de mecanismo de acción detallados y una evaluación del riesgo de desajuste V/Q por pérdida de vasoconstricción hipóxica.
- Estudios preclínicos y de fisiología humana específicos del nicardipino en hipertensión pulmonar por hipoxia.
- Obtener del prospecto de la AEMPS las advertencias y contraindicaciones oficiales, necesarias para el cribado de seguridad.
- Revisar con prioridad las demás predicciones. La de enfermedad renal hipertensiva maligna está muy próxima a la indicación ya existente y aporta poca novedad. La de síndrome de Braddock carece de fundamento mecanístico; su puntuación proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "Hay 9 autorizaciones vigentes en total, todas de medicamentos de un solo principio activo; aquí se muestran las 5 principales" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Nicardipine Hydrochloride In Sodium Chloride (nicardipine hydrochloride) prescribing information, WG Critical Care, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9ffe6b6f-b8bc-413f-9bec-7639e9d71d3d) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de VASONASE 1 mg/ml SOLUCIÓN PARA PERFUSIÓN | Sección con fuente añadida | [VASONASE 1 mg/ml SOLUCIÓN PARA PERFUSIÓN — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/60975/FT_60975.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

