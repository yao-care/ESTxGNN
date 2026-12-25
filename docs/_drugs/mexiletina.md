---
layout: default
title: Mexiletina
parent: Solo predicción del modelo (L5)
nav_order: 696
evidence_level: L5
indication_count: 10
drugbank_id: DB00379
monitor_inn: "Mexiletine"
predicted_indications: ["hypertrichosis (disease)", "nephrogenic syndrome of inappropriate antidiuresis", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "migraine disorder", "isolated genetic hair shaft abnormality", "pulmonary hypertension", "migraine with brainstem aura", "headache disorder"]
last_modified_at: 2026-12-25
description: "Mexiletina: nueva indicación predicha, hipertricosis (hypertrichosis (disease)) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 3 (comercializadas: 1; autorizadas no comercializadas: 2)"
---

# Mexiletina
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

## Mexiletina: hipertricosis (hypertrichosis (disease))
{: .text-alpha }

## Resumen en Una Frase

Mexiletina es un antiarrítmico bloqueador de canales de sodio de clase IB, comercializado en España con el nombre Namuscla.
El modelo TxGNN predice que podría ser efectivo para **hipertricosis (hypertrichosis (disease))**, pero **no hay ensayos clínicos ni publicaciones** que respalden esta predicción; se trata únicamente de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | hipertricosis (hypertrichosis (disease)) |
| Puntaje de Predicción TxGNN | 0.9978 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 3; autorizadas no comercializadas: 2) |
| Número de Autorizaciones | 3 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Mexiletina (traducción no oficial): «El clorhidrato de mexiletina es un anestésico local y agente antiarrítmico, estructuralmente similar a la lidocaína, pero activo por vía oral. En estudios en animales, la mexiletina ha demostrado ser eficaz en la supresión de arritmias ventriculares inducidas, incluidas las inducidas por toxicidad por glucósidos y ligadura de la arteria coronaria.» Texto original en inglés: "Mexiletine hydrochloride is a local anesthetic, antiarrhythmic agent, structurally similar to lidocaine, but orally active. In animal studies, mexiletine has been shown to be effective in the suppression of induced ventricular arrhythmias, including those induced by glycoside toxicity and coronary artery ligation." ([DailyMed: mexiletine hydrochloride prescribing information, Ingenus Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6dbf86f7-2b2d-40fb-868b-ee7d7a95556e), versión del 2026-12-08; consultado el 2026-12-21). Según la información conocida, la mexiletina es un bloqueador de canales de sodio de clase IB, y no se aprecia un vínculo mecanístico plausible con la regulación del crecimiento del vello.

La hipertricosis es un efecto adverso conocido de otros fármacos, como el minoxidil, que actúa abriendo canales de potasio dependientes de ATP. Por ello, la predicción podría reflejar artefactos de la red del modelo y no una relevancia terapéutica real. El puntaje alto de TxGNN, por sí solo, no constituye evidencia clínica.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1181325003 | NAMUSCLA 167 MG CAPSULAS DURAS | CÁPSULA DURA | Lupin Europe Gmbh | Comercializada |
| 1181325007 | NAMUSCLA 83 MG CAPSULAS DURAS | CÁPSULA DURA | Lupin Europe Gmbh | Autorizada, no comercializada |
| 1181325012 | NAMUSCLA 62 MG CAPSULAS DURAS | CÁPSULA DURA | Lupin Europe Gmbh | Autorizada, no comercializada |

Se muestran las 3 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Una autorización está vigente y comercializada; las otras dos no se encuentran comercializadas actualmente.

<!-- review:begin es-lsmpc-20261225-mexiletina-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de NAMUSCLA 167 MG CAPSULAS DURAS (número de registro 1181325003), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Namuscla está indicado para el tratamiento sintomático de la miotonía en pacientes adultos con trastornos miotónicos no distróficos.

Fuente: [NAMUSCLA 167 MG CAPSULAS DURAS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1181325003/FT_1181325003.html), sección 4.1 Indicaciones terapéuticas; número de registro 1181325003; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-mexiletina-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el puntaje del modelo, sin ensayos clínicos ni literatura, y sin un vínculo mecanístico plausible entre el bloqueo de canales de sodio y el crecimiento del vello.

**Para avanzar se necesita:**
- Datos del mecanismo de acción de la mexiletina y una hipótesis mecanística creíble para la hipertricosis
- Estudios preclínicos o clínicos que evalúen directamente esta indicación
- Advertencias y contraindicaciones del prospecto de la AEMPS para el análisis de seguridad

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: mexiletine hydrochloride prescribing information, Ingenus Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6dbf86f7-2b2d-40fb-868b-ee7d7a95556e) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de NAMUSCLA 167 MG CAPSULAS DURAS | Sección con fuente añadida | [NAMUSCLA 167 MG CAPSULAS DURAS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1181325003/FT_1181325003.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

