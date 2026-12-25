---
layout: default
title: Bumetanida
parent: Solo predicción del modelo (L5)
nav_order: 162
evidence_level: L5
indication_count: 1
drugbank_id: DB00887
monitor_inn: "Bumetanide"
predicted_indications: ["acute pulmonary heart disease"]
last_modified_at: 2026-12-25
description: "Bumetanida: nueva indicación predicha, enfermedad cardíaca pulmonar aguda (acute pulmonary heart disease) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 1 (comercializadas: 1)"
---

# Bumetanida
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **1** 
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

## Bumetanida: enfermedad cardíaca pulmonar aguda (acute pulmonary heart disease)
{: .text-alpha }

## Resumen en Una Frase

Bumetanida es un diurético de asa potente que actúa sobre el cotransportador Na-K-2Cl.
El modelo TxGNN predice que podría ser efectivo para **enfermedad cardíaca pulmonar aguda (acute pulmonary heart disease)**,
pero actualmente **no hay ensayos clínicos** y las **5 publicaciones** disponibles tratan de insuficiencia cardíaca en general, sin estudiar directamente esta enfermedad.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | enfermedad cardíaca pulmonar aguda (acute pulmonary heart disease) |
| Puntaje de Predicción TxGNN | 0.9958 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Los datos compilados para este informe no incluyen el mecanismo de acción del fármaco. Según la farmacología general, la bumetanida inhibe el cotransportador Na-K-2Cl (NKCC2) en la rama ascendente gruesa del asa de Henle, lo que produce una natriuresis y diuresis rápidas.

En la enfermedad cardíaca pulmonar aguda (cor pulmonale agudo) hay sobrecarga de volumen del ventrículo derecho y congestión venosa. Reducir la precarga con un diurético ofrece una justificación indirecta y plausible.

Sin embargo, la literatura disponible trata de la diuresis en insuficiencia cardíaca izquierda o general, y ningún estudio examina el cor pulmonale agudo directamente. Además, en la embolia pulmonar aguda el ventrículo derecho suele depender de la precarga, por lo que una diuresis agresiva podría reducir el gasto cardíaco. El puntaje alto del modelo es solo una predicción computacional y no constituye validación clínica.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [6391889](https://pubmed.ncbi.nlm.nih.gov/6391889/) | 1984 | Revisión | Drugs | Revisión de las propiedades farmacodinámicas y farmacocinéticas de la bumetanida y su uso en edema por insuficiencia cardíaca congestiva, enfermedades hepáticas y renales, y congestión pulmonar aguda |
| [19843838](https://pubmed.ncbi.nlm.nih.gov/19843838/) | 2009 | Revisión | The Annals of Pharmacotherapy | Revisión comparativa de farmacocinética, seguridad, eficacia y costes de los diuréticos de asa |
| [19142155](https://pubmed.ncbi.nlm.nih.gov/19142155/) | 2009 | Revisión | American Journal of Therapeutics | Opciones terapéuticas y resultados de ensayos recientes en insuficiencia cardíaca aguda, con el diurético como base del manejo |
| [3304383](https://pubmed.ncbi.nlm.nih.gov/3304383/) | 1987 | Estudio hemodinámico pequeño | British Journal of Clinical Pharmacology | La bumetanida i.v. redujo el índice cardíaco y la presión de oclusión de la arteria pulmonar en 24 pacientes con enfermedad coronaria e insuficiencia cardíaca aguda o crónica |
| [39366035](https://pubmed.ncbi.nlm.nih.gov/39366035/) | 2024 | Cohorte | The American Journal of Emergency Medicine | Epidemiología de las consultas por insuficiencia cardíaca en urgencias de EE. UU. (2016-2023); no evalúa bumetanida |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 52047 | FORDIURAN 1 mg COMPRIMIDOS | COMPRIMIDO | Karo Pharma Ab | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-bumetanida-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de FORDIURAN 1 mg COMPRIMIDOS (número de registro 52047), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Fordiuran 1 mg comprimidos está indicado en el tratamiento del edema y en el tratamiento de la hipertensión arterial en adultos.

Fuente: [FORDIURAN 1 mg COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/52047/FT_52047.html), sección 4.1 Indicaciones terapéuticas; número de registro 52047; ficha técnica actualizada: 2024-12-19; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-bumetanida-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Ningún estudio citado aborda directamente la enfermedad cardíaca pulmonar aguda y no hay ensayos clínicos, por lo que la evidencia se limita a la predicción del modelo (L5). Además, existe un riesgo fisiopatológico: la diuresis intensa puede comprometer el gasto cardíaco en un ventrículo derecho dependiente de la precarga.

**Para avanzar se necesita:**
- Estudios clínicos u observacionales que evalúen directamente la bumetanida en cor pulmonale agudo
- Datos del mecanismo de acción desde una fuente como DrugBank
- Advertencias y contraindicaciones del prospecto de AEMPS para el cribado de seguridad
- Evaluación de seguridad hemodinámica específica del ventrículo derecho

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de FORDIURAN 1 mg COMPRIMIDOS | Sección con fuente añadida | [FORDIURAN 1 mg COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/52047/FT_52047.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

