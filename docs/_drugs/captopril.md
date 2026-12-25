---
layout: default
title: Captopril
parent: Solo predicción del modelo (L5)
nav_order: 142
evidence_level: L5
indication_count: 3
monitor_inn: "CAPTOPRIL"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism"]
last_modified_at: 2026-12-25
description: "Captopril: nueva indicación predicha, hipertensión renal maligna (malignant hypertensive renal disease) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: al menos 20"
---

# Captopril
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

## Captopril: inhibidor de la enzima convertidora de angiotensina (ECA) → hipertensión renal maligna (malignant hypertensive renal disease)
{: .text-alpha }

## Resumen en Una Frase

Captopril es un inhibidor de la enzima convertidora de angiotensina (ECA) utilizado en el tratamiento de la hipertensión.
El modelo TxGNN predice que podría ser efectivo para **hipertensión renal maligna (malignant hypertensive renal disease)**,
pero actualmente **no hay ensayos clínicos** y solo existe **1 publicación** (un reporte de caso diagnóstico) sin evidencia terapéutica directa.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | hipertensión renal maligna (malignant hypertensive renal disease) |
| Puntaje de Predicción TxGNN | 0,9928 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 6; revocadas o suspendidas: 14) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Captopril (traducción no oficial): «El mecanismo de acción de los comprimidos de captopril aún no se ha dilucidado por completo. Sus efectos beneficiosos en la hipertensión y la insuficiencia cardíaca parecen deberse principalmente a la supresión del sistema renina-angiotensina-aldosterona.» Texto original en inglés: "The mechanism of action of captopril tablets have not yet been fully elucidated. Its beneficial effects in hypertension and heart failure appear to result primarily from suppression of the renin-angiotensin-aldosterone system." ([DailyMed: captopril prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ccbffd30-4b21-4522-bdb8-abba8d592017), versión del 2026-11-11; consultado el 2026-11-19). Por conocimiento general de la clase, captopril inhibe la ECA, reduce la formación de angiotensina II y, con ello, la vasoconstricción y la presión intraglomerular.

En la hipertensión maligna con afectación renal el sistema renina-angiotensina suele estar muy activado, por lo que mecanísticamente el bloqueo de este eje es biológicamente plausible. La indicación predicha se solapa conceptualmente con los usos cardiovasculares y renales habituales de la clase.

Conviene ser prudente: la única publicación recuperada describe una renografía con captopril en un paciente cuya hipertensión dependiente de renina se debía a un carcinoma renal de células cromófobas. Es un reporte diagnóstico, no terapéutico. Ninguna publicación estudia directamente el tratamiento de esta enfermedad con captopril, por lo que el puntaje alto refleja la proximidad con usos conocidos y no evidencia nueva.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [28902735](https://pubmed.ncbi.nlm.nih.gov/28902735/) | 2017 | Reporte de caso | Clinical Nuclear Medicine | Renografía con captopril positiva sin estenosis de la arteria renal; la causa fue un carcinoma renal de células cromófobas y la hipertensión remitió tras la nefrectomía |

## Información de Mercado en España

Se registran autorizaciones de medicamentos con captopril como único principio activo (la lista puede ser parcial); unas figuran como vigentes y la mayoría como canceladas. Principales autorizaciones:

<!-- review:begin es-lic-20261124c-captopril-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Se registran 20 autorizaciones de medicamentos con captopril como único principio activo (la lista puede ser parcial); 6 figuran como vigentes y 14 como canceladas." Corregido: la cifra solo correspondía a las autorizaciones recogidas para este informe (una parte del total); según el listado completo de CIMA (AEMPS), datos del 2026-11-23, hay más autorizaciones con este principio activo. Las cifras recogidas están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261124c-captopril-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 62304 | CAPTOPRIL CINFA 25 mg COMPRIMIDOS EFG | COMPRIMIDO | Laboratorios Cinfa S.A. | Comercializada |
| 61471 | CAPTOPRIL NORMON 50 mg COMPRIMIDOS EFG | COMPRIMIDO | Laboratorios Normon S.A. | Comercializada |
| 62305 | CAPTOPRIL CINFA 50 mg COMPRIMIDOS EFG | COMPRIMIDO | Laboratorios Cinfa S.A. | Comercializada |
| 61470 | CAPTOPRIL NORMON 25 mg COMPRIMIDOS EFG | COMPRIMIDO | Laboratorios Normon S.A. | Comercializada |
| 62318 | CAPTOPRIL ALTER 25 mg COMPRIMIDOS EFG | COMPRIMIDO | Laboratorios Alter S.A. | Comercializada |
| 62319 | CAPTOPRIL ALTER 50 mg COMPRIMIDOS EFG | COMPRIMIDO | Laboratorios Alter S.A. | Comercializada |
| 61620 | CAPTOPRIL MYLAN 50 mg COMPRIMIDOS EFG | COMPRIMIDO | Mylan Pharmaceuticals S.L. | Revocada |
| 64762 | CAPTOPRIL MABO 50 mg COMPRIMIDOS EFG | COMPRIMIDO | Mabo Farma S.A. | Revocada |
| 55939 | CAPTOPRIL QUALIGEN 50 mg COMPRIMIDOS | COMPRIMIDO | Neuraxpharm Spain S.L. | Revocada |
| 64764 | CAPTOPRIL TARBIS 25 mg COMPRIMIDOS EFG | COMPRIMIDO | Tarbis Farma S.L. | Revocada |

Se muestran 10 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-captopril-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de CAPTOPRIL CINFA 50 mg COMPRIMIDOS EFG (número de registro 62305), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Hipertensión: captopril está indicado en el tratamiento de la hipertensión.
> Insuficiencia cardíaca: captopril está indicado en el tratamiento de la insuficiencia cardíaca crónica con reducción de la función ventricular sistólica, en combinación con diuréticos y, cuando sea apropiado, con digitálicos y betabloqueantes.

Fuente: [CAPTOPRIL CINFA 50 mg COMPRIMIDOS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/62305/FT_62305.html), sección 4.1 Indicaciones terapéuticas; número de registro 62305; ficha técnica actualizada: 2026-10-26; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-captopril-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas** (nivel moderado, entre otras): hidrocortisona, dexametasona, betametasona, triamcinolona, budesonida, metformina, alogliptina, canagliflozina, dapagliflozina, empagliflozina, ertugliflozina, exenatida, bupropión, morfina, ácido acetilsalicílico, dronabinol, clorpropamida y acetohexamida. Con nivel menor: hidróxido de aluminio y carbonato de calcio. Se identificaron 100 interacciones en total; aquí se muestran las primeras 20.
- **Condiciones de precaución** (relaciones de contraindicación recogidas en bases de datos, no texto de prospecto): angioedema (incluido el hereditario y el inducido por bloqueadores del sistema renina-angiotensina-aldosterona), enfermedad renal, enfermedad hepática y encefalopatía hepática, pancreatitis, enfermedad de la vesícula biliar, lupus eritematoso sistémico, diabetes y cetoacidosis diabética, deficiencia de potasio, neutropenia y agranulocitosis, estenosis aórtica, hipotensión, hiperparatiroidismo y enfermedades del tejido conectivo y óseas.

No se dispone de advertencias ni contraindicaciones del prospecto; consultar el prospecto para la información de seguridad completa.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No hay ensayos clínicos y la única publicación es un reporte de caso diagnóstico que no estudia el tratamiento de la hipertensión renal maligna con captopril. El puntaje del modelo (0,9928) no sustituye la evidencia clínica.

**Para avanzar se necesita:**
- Estudios clínicos u observacionales que evalúen captopril directamente en hipertensión renal maligna
- Datos del mecanismo de acción y del prospecto (advertencias y contraindicaciones) de la AEMPS
- Revisión de seguridad renal específica (función renal, potasio, riesgo de hipotensión) en esta población

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: captopril prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ccbffd30-4b21-4522-bdb8-abba8d592017) |
| 2026-11-24 | «20 … 6 vigentes y 14 canceladas» → sin cifras | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de CAPTOPRIL CINFA 50 mg COMPRIMIDOS EFG | Sección con fuente añadida | [CAPTOPRIL CINFA 50 mg COMPRIMIDOS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/62305/FT_62305.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

