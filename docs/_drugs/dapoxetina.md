---
layout: default
title: Dapoxetina
parent: Solo predicción del modelo (L5)
nav_order: 287
evidence_level: L5
indication_count: 3
drugbank_id: DB04884
monitor_inn: "Dapoxetine"
predicted_indications: ["migraine disorder", "dysthymic disorder", "migraine with brainstem aura"]
last_modified_at: 2026-12-25
description: "Dapoxetina: nueva indicación predicha, Trastorno de migraña (migraine disorder) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 2 (comercializadas: 2)"
---

# Dapoxetina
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

## Dapoxetina: Trastorno de migraña (migraine disorder)
{: .text-alpha }

## Resumen en Una Frase

Dapoxetina es un inhibidor selectivo de la recaptación de serotonina (ISRS) comercializado en España.
El modelo TxGNN predice que podría ser efectivo para el **trastorno de migraña (migraine disorder)**,
pero actualmente solo hay **0 ensayos clínicos** y **2 publicaciones**, ninguna de las cuales estudia directamente la migraña con dapoxetina.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Trastorno de migraña (migraine disorder) |
| Puntaje de Predicción TxGNN | 0.9934 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 2) |
| Número de Autorizaciones | 2 (comercializadas: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Actualmente no se dispone de datos detallados sobre el mecanismo de acción en los datos compilados para este informe. Según la información conocida, dapoxetina pertenece a la clase de los ISRS, que actúan aumentando la disponibilidad de serotonina en la sinapsis.

La serotonina interviene en la regulación del dolor y de la función vascular cerebral, y por ello otros fármacos que modulan este sistema se han estudiado en la migraña. Esto ofrece un argumento mecanístico plausible, aunque indirecto, para la predicción del modelo.

Conviene subrayar que esta razonabilidad es solo teórica. Una de las publicaciones identificadas es una revisión general sobre usos fuera de indicación de los ISRS como clase, que menciona la migraña entre otras aplicaciones, pero no evalúa dapoxetina en esta enfermedad.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [33998993](https://pubmed.ncbi.nlm.nih.gov/33998993/) | 2022 | Revisión | Current Neuropharmacology | Revisión del estado actual de los usos fuera de indicación de los ISRS como clase, incluida la migraña; no evalúa dapoxetina específicamente |
| [23504864](https://pubmed.ncbi.nlm.nih.gov/23504864/) | 2013 | Estudio de cumplimiento terapéutico | Urologia | Cumplimiento del tratamiento con dapoxetina en pacientes con eyaculación precoz; no está relacionado con la migraña |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 70875 | PRILIGY 60 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Phoenix Labs Unlimited Company | Comercializada |
| 70874 | PRILIGY 30 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Phoenix Labs Unlimited Company | Comercializada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-dapoxetina-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de PRILIGY 60 mg COMPRIMIDOS RECUBIERTOS CON PELICULA (número de registro 70875), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Priligy está indicado en el tratamiento de la eyaculación precoz (EP) en varones adultos de 18 a 64 años de edad.
> Priligy debe prescribirse únicamente a pacientes que cumplan todos los criterios siguientes:
> - Un tiempo de latencia eyaculatoria intravaginal (TLEI) de menos de 2 minutos; y
> - Eyaculación con estimulación sexual mínima antes, durante o poco después de la penetración, y antes de lo que le gustaría al paciente, de forma persistente o recurrente; y
> - Angustia personal marcada o dificultad interpersonal a consecuencia de la EP; y
> - Escaso control de la eyaculación; y
> - Antecedentes de eyaculación precoz en la mayor parte de las relaciones sexuales en los 6 últimos meses.

Fuente: [PRILIGY 60 mg COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/70875/FT_70875.html), sección 4.1 Indicaciones terapéuticas; número de registro 70875; ficha técnica actualizada: 2025-12-10; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-dapoxetina-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el modelo, sin ensayos clínicos ni estudios que evalúen dapoxetina en la migraña, por lo que el nivel de evidencia es L5.

**Para avanzar se necesita:**
- Datos del mecanismo de acción de dapoxetina y su vínculo con la fisiopatología de la migraña
- Revisión sistemática de la literatura sobre ISRS y dapoxetina en migraña
- Información de seguridad del prospecto de la AEMPS (advertencias y contraindicaciones)
- Evaluación de la plausibilidad clínica antes de plantear estudios exploratorios

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de PRILIGY 60 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | Sección con fuente añadida | [PRILIGY 60 mg COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/70875/FT_70875.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

