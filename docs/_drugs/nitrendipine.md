---
layout: default
title: Nitrendipine
parent: Solo predicción del modelo (L5)
nav_order: 571
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
description: "Nitrendipine: nueva indicación predicha, Migraña (trastorno migrañoso) (nivel de evidencia L5). Indicación original: Hipertensión arterial de leve a moderada (según la información farmac…"
monitor_inn: "nitrendipine"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "pulmonary hypertension"]
drugbank_id: DB01054
---

# Nitrendipine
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

## Nitrendipino: De Hipertensión Arterial a Migraña
{: .text-alpha }

## Resumen en Una Frase

Nitrendipino es un antagonista del calcio de tipo dihidropiridina, utilizado en el tratamiento de la hipertensión de leve a moderada.
El modelo TxGNN predice que podría ser efectivo para **migraña (trastorno migrañoso)**,
pero **no hay ensayos clínicos** y solo **3 publicaciones** de carácter general, por lo que la predicción carece de respaldo directo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Hipertensión arterial de leve a moderada (según la información farmacológica compilada; los textos de indicación de las autorizaciones españolas no están disponibles) |
| Nueva Indicación Predicha | Migraña (trastorno migrañoso) |
| Puntaje de Predicción TxGNN | 0,9942 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 3; revocadas o suspendidas: 1) |
| Número de Autorizaciones | 3 (comercializadas: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Nitrendipino bloquea los canales de calcio de tipo L (dihidropiridina), lo que relaja el músculo liso vascular y reduce la presión arterial. Los datos compilados lo relacionan además con otros canales de calcio dependientes de voltaje (Cav1.1 a Cav1.4) y con el canal KCa3.1. No se dispone de un texto detallado sobre el mecanismo de acción, por lo que esta descripción se basa en la clase farmacológica.

La relación con la migraña es de tipo clase: otros bloqueadores de canales de calcio, como la flunarizina, se usan en profilaxis migrañosa, y la excitabilidad neuronal y los mecanismos vasomotores podrían intervenir. Sin embargo, no hay datos de nitrendipino específicos para migraña y el razonamiento no es propio del fármaco.

Las dos publicaciones más afines con el fármaco son revisiones generales (interacciones con pomelo, dihidropiridinas de segunda generación), y la tercera es un caso de migraña abdominal en adultos que no evalúa nitrendipino. Ninguna aporta evidencia directa.

### Otras predicciones del modelo (contexto)

| Indicación predicha | Puntaje TxGNN | Nivel | Observación |
|------|------|------|------|
| Migraña con aura del tronco encefálico | 0,9929 | L5 | Sin ensayos ni literatura; subtipo raro, no verificable |
| Hipertensión pulmonar | 0,9914 | L3 | Estudios hemodinámicos pequeños y antiguos (1986-1992) y datos preclínicos |

Las dos últimas cuentan con más respaldo que la migraña, aunque ambas siguen siendo preguntas de investigación.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para migraña.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [15449971](https://pubmed.ncbi.nlm.nih.gov/15449971/) | 2004 | Revisión | Am J Cardiovasc Drugs | Interacciones del zumo de pomelo con fármacos cardiovasculares (inhibición de CYP3A4 y aumento de biodisponibilidad); no aborda migraña |
| [3319491](https://pubmed.ncbi.nlm.nih.gov/3319491/) | 1987 | Revisión | Drugs | Dihidropiridinas de segunda generación (incluido nitrendipino): selectividad vascular e indicaciones clínicas |
| [9760558](https://pubmed.ncbi.nlm.nih.gov/9760558/) | 1998 | Reporte de caso | Neurol Neurochir Pol | Migraña abdominal en una mujer adulta de 35 años; no evalúa nitrendipino |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 64506 | ENIT 10 mg/20 mg COMPRIMIDOS | COMPRIMIDO | Ferrer Internacional S.A. | Comercializada |
| 64505 | ENEAS 10 mg/20 mg COMPRIMIDOS | COMPRIMIDO | Ferrer Internacional S.A. | Comercializada |
| 58172 | NITRENDIPINO STADA 20 mg COMPRIMIDOS EFG | COMPRIMIDO | Laboratorio Stada S.L. | Revocada |

Se muestran las 3 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-nitrendipine-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de NITRENDIPINO STADA 20 mg COMPRIMIDOS EFG (número de registro 58172), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento de la hipertensión arterial y de la hipertensión arterial sistólica aislada del anciano

Fuente: [NITRENDIPINO STADA 20 mg COMPRIMIDOS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/58172/FT_58172.html), sección 4.1 Indicaciones terapéuticas; número de registro 58172; ficha técnica actualizada: 2018-07-18; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-nitrendipine-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: no se identificaron interacciones fármaco-fármaco clínicas. Los 5 registros compilados describen interacciones con dianas farmacológicas (canales KCa3.1, Cav1.1, Cav1.2, Cav1.3 y Cav1.4), coherentes con su acción como bloqueador de canales de calcio.
- La literatura revisada señala que el zumo de pomelo puede aumentar la biodisponibilidad oral de dihidropiridinas por inhibición de CYP3A4.

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para migraña se apoya solo en el modelo (L5), sin ensayos clínicos ni literatura específica de nitrendipino, y el razonamiento mecanístico es de clase. Entre las predicciones, hipertensión pulmonar y angina de Prinzmetal tienen más respaldo (L3), pero también son preguntas de investigación.

**Para avanzar se necesita:**
- Revisión del prospecto de la AEMPS (advertencias, contraindicaciones e indicaciones autorizadas), que no estaba disponible.
- Datos detallados del mecanismo de acción del fármaco.
- Estudios preclínicos o clínicos de nitrendipino en migraña, o una comparación con bloqueadores de calcio usados en profilaxis (p. ej., flunarizina).
- Si se desea priorizar, evaluar primero hipertensión pulmonar y angina de Prinzmetal, donde existen datos específicos de nitrendipino.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de NITRENDIPINO STADA 20 mg COMPRIMIDOS EFG | Sección con fuente añadida | [NITRENDIPINO STADA 20 mg COMPRIMIDOS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/58172/FT_58172.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

