---
layout: default
title: Pegvaliase
parent: Solo predicción del modelo (L5)
nav_order: 617
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
description: "Pegvaliase: nueva indicación predicha, Retinopatía diabética (nivel de evidencia L5). Indicación original: No disponible en los datos compilados (los textos de indicación de la…"
monitor_inn: "pegvaliase"
predicted_indications: ["diabetic retinopathy", "severe nonproliferative diabetic retinopathy", "diabetic cataract"]
---

# Pegvaliase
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

## Pegvaliasa: De Indicación Original No Especificada a Retinopatía Diabética
{: .text-alpha }

## Resumen en Una Frase

Pegvaliasa es una enzima fenilalanina amoníaco liasa pegilada que degrada la fenilalanina. Los datos compilados para este informe no incluyen el texto de la indicación aprobada.
El modelo TxGNN predice que podría ser efectivo para **retinopatía diabética**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata únicamente de una predicción computacional.

<!-- review:begin es-lic-20261105-pegvaliase-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Pegvaliasa es una enzima fenilalanina amoníaco liasa pegilada que degrada la fenilalanina y está comercializada en España con el nombre PALYNZIQ. Los datos compilados para este informe no incluyen el texto de la indicación aprobada." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-pegvaliase-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los datos compilados (los textos de indicación de las autorizaciones están vacíos) |
| Nueva Indicación Predicha | Retinopatía diabética |
| Puntaje de Predicción TxGNN | 0,9917 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Autorizado pero no comercializado (registros: 3) |
| Número de Autorizaciones | 3 (comercializadas: 0) |
| Decisión Recomendada | Hold |

Otras predicciones del modelo, con el mismo nivel de evidencia (L5) y recomendación (Hold):

| Indicación Predicha | Puntaje TxGNN |
|------|------|
| Retinopatía diabética grave no proliferativa | 0,9916 |
| Catarata diabética | 0,9911 |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Pegvaliase (traducción no oficial): «La pegvaliasa-pqpz es una enzima fenilalanina amoníaco liasa (PAL) pegilada que convierte la fenilalanina en amoníaco y ácido trans -cinámico. Sustituye la actividad deficiente de la enzima fenilalanina hidroxilasa (PAH) en pacientes con PKU y reduce las concentraciones sanguíneas de fenilalanina.» Texto original en inglés: "Pegvaliase-pqpz is a PEGylated phenylalanine ammonia lyase (PAL) enzyme that converts phenylalanine to ammonia and trans -cinnamic acid. It substitutes for the deficient phenylalanine hydroxylase (PAH) enzyme activity in patients with PKU and reduces blood phenylalanine concentrations." ([DailyMed: Palynziq (pegvaliase-pqpz) prescribing information, BioMarin Pharmaceutical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6dba844a-db02-44f8-8593-ce497ed9406c), versión del 2026-03-02; consultado el 2026-11-19). Según la información conocida, pegvaliasa es una fenilalanina amoníaco liasa pegilada que degrada la fenilalanina y se utiliza en la fenilcetonuria. No obstante, la indicación original no figura en los textos de autorización disponibles.

<!-- review:begin es-lic-20261201s-pegvaliase-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Según la información conocida, pegvaliasa es una fenilalanina amoníaco liasa pegilada que degrada la fenilalanina y está comercializada para la fenilcetonuria." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-pegvaliase-1 -->

**Los datos compilados no respaldan un vínculo mecanístico** entre esta enzima y la retinopatía diabética. El puntaje elevado (0,9917) es una predicción del modelo TxGNN (aprendizaje profundo) y no constituye evidencia clínica. Una hipótesis meramente especulativa sería que la alteración del metabolismo de aminoácidos influya en las vías vasculares o neurodegenerativas de la retina, pero no hay datos que la sustenten.

Las tres indicaciones predichas (retinopatía diabética, su forma grave no proliferativa y catarata diabética) son complicaciones diabéticas estrechamente relacionadas. Las puntuaciones proceden del modelo TxGNN (deep learning) y pueden reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica, por lo que **no deben considerarse evidencia independiente**. Tampoco se ha establecido una justificación biológica para la depleción de fenilalanina en enfermedad del cristalino o de la retina.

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
| 1191362004 | PALYNZIQ 20 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Biomarin International Limited | Autorizada, no comercializada |
| 1191362002 | PALYNZIQ 10 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Biomarin International Limited | Autorizada, no comercializada |
| 1191362001 | PALYNZIQ 2,5 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA | SOLUCIÓN INYECTABLE | Biomarin International Limited | Autorizada, no comercializada |

Se muestran las 3 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Titular de las autorizaciones de la tabla: Biomarin International Limited (de tipo monofármaco).

<!-- review:begin es-lic-20261201s-pegvaliase-2 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Titular de las tres autorizaciones: Biomarin International Limited (todas vigentes, de tipo monofármaco)." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-pegvaliase-2 -->

---

<!-- review:begin es-lsmpc-20261225-pegvaliase-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de PALYNZIQ 2,5 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA (número de registro 1191362001), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Palynziq está indicado para el tratamiento de pacientes de 16 años o más con fenilcetonuria (FCU) que no tienen un control adecuado de la fenilalanina en sangre (niveles de fenilalanina en sangre superiores a 600 micromol/l) a pesar del tratamiento previo con las opciones de tratamiento disponibles.

Fuente: [PALYNZIQ 2,5 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1191362001/FT_1191362001.html), sección 4.1 Indicaciones terapéuticas; número de registro 1191362001; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-pegvaliase-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 16 interacciones de nivel **moderado**. Corresponden en su mayoría a otros fármacos pegilados o proteínas terapéuticas:
  - Factores de coagulación: factor antihemofílico recombinante humano, factor IX de coagulación humano.
  - Productos pegilados: certolizumab pegol, pegaptanib (oftálmico), pegloticasa, pegademasa, pegaspargasa, pegfilgrastim, peginesatida, peginterferón alfa-2a, peginterferón alfa-2b, peginterferón beta-1a, pegvisomant.
  - Otros: doxorubicina liposomal, acetato de medroxiprogesterona, naloxegol.
- **Nota de precaución**: pegvaliasa conlleva riesgo de anafilaxia y requiere un manejo de riesgos estricto (tipo REMS), lo que sería una consideración de seguridad relevante para cualquier nuevo uso.

Para advertencias y contraindicaciones, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción es exclusivamente computacional (nivel L5), sin ensayos clínicos ni publicaciones, y sin vínculo mecanístico respaldado por los datos. Además, el riesgo de anafilaxia exige cautela para cualquier nuevo uso.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de la AEMPS (advertencias, contraindicaciones e indicación aprobada).
- Completar los datos del mecanismo de acción (por ejemplo, mediante consulta a DrugBank).
- Realizar una revisión de literatura preclínica sobre el metabolismo de la fenilalanina en la retina y el cristalino.
- Evaluar la compatibilidad de la vía de administración con la enfermedad ocular propuesta (actualmente pendiente).
- Valorar si las tres predicciones del modelo TxGNN (deep learning) representan una única señal de similitud entre enfermedades relacionadas antes de asignar recursos.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "y está comercializada en España con el nombre PALYNZIQ" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Palynziq (pegvaliase-pqpz) prescribing information, BioMarin Pharmaceutical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6dba844a-db02-44f8-8593-ce497ed9406c) |
| 2026-12-01 | «comercializada para la fenilcetonuria» → se utiliza en la fenilcetonuria | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-01 | «las tres, todas vigentes» → solo titular | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de PALYNZIQ 2,5 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA | Sección con fuente añadida | [PALYNZIQ 2,5 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1191362001/FT_1191362001.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

