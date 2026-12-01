---
layout: default
title: Triamterene
parent: Solo predicción del modelo (L5)
nav_order: 824
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
monitor_inn: "triamterene"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome", "chronic pulmonary heart disease"]
description: "Triamterene: nueva indicación predicha, Enfermedad renal hipertensiva maligna (malignant hypertensive renal disease) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 1 (comercializadas: 1)"
---

# Triamterene
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **5** 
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

## Triamterene: Enfermedad renal hipertensiva maligna (malignant hypertensive renal disease)
{: .text-alpha }

## Resumen en Una Frase

Triamtereno es un diurético ahorrador de potasio, utilizado originalmente para el tratamiento de la hipertensión y la insuficiencia cardíaca congestiva.
El modelo TxGNN predice que podría ser efectivo para la **enfermedad renal hipertensiva maligna**,
pero actualmente no hay **ensayos clínicos** ni **publicaciones** que respalden esta dirección: se trata solo de una predicción computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Enfermedad renal hipertensiva maligna (malignant hypertensive renal disease) |
| Puntaje de Predicción TxGNN | 0.9989 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Triamterene es (traducción no oficial): «Bloqueador del canal de sodio sensible a amilorida, ENaC». Texto original en inglés: "Amiloride-sensitive sodium channel, ENaC blocker" ([ChEMBL CHEMBL585 (triamterene): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL585), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, el triamtereno es un diurético ahorrador de potasio que bloquea el canal epitelial de sodio (ENaC) en la nefrona distal, lo que reduce el volumen y la presión arterial. Su eficacia en la hipertensión ha sido comprobada, por lo que un efecto antihipertensivo es plausible.

Sin embargo, la enfermedad renal hipertensiva maligna es una emergencia hipertensiva con daño renal que requiere tratamiento parenteral rápido; un diurético oral de efecto moderado no es un tratamiento primario adecuado.

Otras predicciones del modelo tienen una base igualmente débil: hipertensión renovascular maligna (0.9989), hipertensión pulmonar de mecanismo multifactorial incierto (0.9988), hipertensión pulmonar por enfermedad pulmonar o hipoxia (0.9988), síndrome de Braddock (0.9984) y cor pulmonale crónico (0.9975, nivel L4, con apoyo solo indirecto del manejo de la insuficiencia cardíaca). Ninguna cuenta con ensayos clínicos que evalúen el triamtereno en esas indicaciones.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para la indicación principal predicha. Para otras predicciones se recuperaron artículos, pero no aportan evidencia relevante sobre el triamtereno en esas indicaciones (por ejemplo, un reporte de edema pulmonar asociado a hidroclorotiazida y un estudio de fisiología de colon en ratas).

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 53542 | SALIDUR 77,6 MG / 25 MG COMPRIMIDOS | COMPRIMIDO | Laboratorios Almirall S.L. | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

## Consideraciones de Seguridad

- **Contraindicaciones (según el grafo de conocimiento, no el texto del prospecto)**: enfermedad o insuficiencia hepática, encefalopatía/coma hepático, enfermedad renal, anuria, hipercalcemia, nefrolitiasis, nefrocalcinosis, nefropatía aguda por uratos, gota, diabetes mellitus (tipo 1 y 2), cetoacidosis diabética, acidosis (incluida la acidosis láctica adquirida), lupus eritematoso sistémico, pancreatitis, enfermedad de la vesícula biliar, hiperparatiroidismo, anemia por deficiencia de ácido fólico, ictericia neonatal, entre otras.
- **Interacciones Farmacológicas**: se identificaron 104 interacciones en total. La más relevante entre las mostradas es de nivel **mayor** con **citrato de potasio** (riesgo de hiperpotasemia). Hay varias de nivel moderado (por ejemplo, metformina, corticoides como hidrocortisona, dexametasona, betametasona, triamcinolona y budesonida, bupropión, morfina, canagliflozina, dapagliflozina, dronabinol, bisacodilo, ácido picosulfúrico y polietilenglicol con electrolitos) y otras de nivel menor (famotidina, ranitidina, cimetidina, doxiciclina y minociclina).
- Para las advertencias y contraindicaciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo (nivel L5), sin ensayos ni literatura, y es clínicamente poco plausible: una emergencia hipertensiva con daño renal no se trata con un diurético oral ahorrador de potasio. Además, el perfil de contraindicaciones renales y el riesgo de hiperpotasemia agravan la preocupación.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de la AEMPS (advertencias y contraindicaciones oficiales), imprescindible para el cribado de seguridad.
- Completar los datos del mecanismo de acción desde DrugBank.
- Realizar una revisión de la literatura específica sobre triamtereno en hipertensión maligna y nefropatía hipertensiva.
- Evaluar el riesgo de hiperpotasemia y deterioro renal en este contexto antes de cualquier estudio.
- Considerar priorizar otras predicciones con apoyo indirecto más sólido, como el cor pulmonale crónico (manejo sintomático de la congestión).

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL585 (triamterene): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL585) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

