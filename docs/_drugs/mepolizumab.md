---
layout: default
title: Mepolizumab
parent: Solo predicción del modelo (L5)
nav_order: 504
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
monitor_inn: "MEPOLIZUMAB"
predicted_indications: ["thrombocytopenia due to immune destruction", "primary release disorder of platelets", "pseudo-von Willebrand disease", "autoimmune thrombocytopenic", "Glanzmann thrombasthenia"]
description: "Mepolizumab: nueva indicación predicha, Trombocitopenia por destrucción inmune (thrombocytopenia due to immune destruction) (nivel de evidencia L5). Indicación original: No consta en los datos locale"
---

# Mepolizumab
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

## Mepolizumab: Trombocitopenia por destrucción inmune (thrombocytopenia due to immune destruction)
{: .text-alpha }

## Resumen en Una Frase

Mepolizumab es un anticuerpo monoclonal anti-IL-5, originalmente utilizado en enfermedades eosinofílicas como la neumonía eosinofílica y la eosinofilia pulmonar.
El modelo TxGNN predice que podría ser efectivo para **trombocitopenia por destrucción inmune**,
pero actualmente solo cuenta con **0 ensayos clínicos** y **1 publicación** (un reporte de caso) que respaldan esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Trombocitopenia por destrucción inmune (thrombocytopenia due to immune destruction) |
| Puntaje de Predicción TxGNN | 0.9966 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 3 de 4; autorizadas no comercializadas: 1) |
| Número de Autorizaciones | 4 (comercializadas: 3) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Mepolizumab es un anticuerpo monoclonal que bloquea la interleucina-5 (IL-5) y, con ello, reduce los eosinófilos. Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Mepolizumab (traducción no oficial): «Mepolizumab es un antagonista de la IL-5 (IgG1 kappa). La IL-5 es la principal citocina responsable del crecimiento y la diferenciación, el reclutamiento, la activación y la supervivencia de los eosinófilos. Mepolizumab se une a la IL-5 con una constante de disociación de 100 pM e inhibe la bioactividad de la IL-5 al bloquear su unión a la cadena alfa del complejo del receptor de IL-5 expresado en la superficie celular de los eosinófilos.» Texto original en inglés: "Mepolizumab is an IL-5 antagonist (IgG1 kappa). IL-5 is the major cytokine responsible for the growth and differentiation, recruitment, activation, and survival of eosinophils. Mepolizumab binds to IL-5 with a dissociation constant of 100 pM, inhibiting the bioactivity of IL-5 by blocking its binding to the alpha chain of the IL-5 receptor complex expressed on the eosinophil cell surface." ([DailyMed: Nucala (mepolizumab) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fefb887c-e4ac-431e-8893-e9d1a5a63fea), versión del 2025-08-06; consultado el 2026-11-19).

La relación con la nueva indicación es limitada. Un vínculo plausible solo existiría en el subgrupo de pacientes en que una desregulación inmune impulsada por eosinófilos (por ejemplo, síndrome hipereosinofílico con diátesis inmune resistente a esteroides) contribuya a la destrucción de plaquetas. No hay evidencia de que el bloqueo de IL-5 actúe sobre los mecanismos centrales de la trombocitopenia inmune primaria (aclaramiento plaquetario mediado por autoanticuerpos y receptores Fc, y alteración de la megacariopoyesis).

El puntaje TxGNN muy alto (0.9966) es una predicción computacional y no sustituye a los datos clínicos. Las otras indicaciones predichas (trastorno primario de liberación plaquetaria, pseudo-enfermedad de von Willebrand, trombocitopenia autoinmune y trombastenia de Glanzmann) tienen aún menos respaldo mecanístico; la entrada "trombocitopenia autoinmune" se solapa conceptualmente con la analizada aquí y debería reconciliarse para no duplicar la evaluación de evidencia.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [28648630](https://pubmed.ncbi.nlm.nih.gov/28648630/) | 2018 | Reporte de caso | Blood Cells, Molecules & Diseases | Resolución de una diátesis inmune hipereosinofílica resistente a esteroides con mepolizumab, con mejoría concomitante de una microangiopatía trombótica mixta (contexto de síndrome hemolítico urémico atípico) |

Se trata de un único reporte de caso en un contexto distinto a la trombocitopenia inmune primaria, por lo que constituye evidencia indirecta y de bajo nivel.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1151043003 | NUCALA 100 MG SOLUCION INYECTABLE EN PLUMA PRECARGADA | SOLUCIÓN INYECTABLE EN PLUMA PRECARGADA | Glaxosmithkline Trading Services Limited | Comercializada |
| 1151043009 | NUCALA 40 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Glaxosmithkline Trading Services Limited | Comercializada |
| 1151043005 | NUCALA 100 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Glaxosmithkline Trading Services Limited | Comercializada |
| 1151043001 | NUCALA 100 MG POLVO PARA SOLUCION INYECTABLE | POLVO PARA SOLUCIÓN INYECTABLE | Glaxosmithkline Trading Services Limited | Autorizada, no comercializada |

Se muestran las 4 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-mepolizumab-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de NUCALA 100 MG SOLUCION INYECTABLE EN PLUMA PRECARGADA (número de registro 1151043003), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Asma eosinofílica grave
> Nucala está indicado como tratamiento adicional en pacientes adultos, adolescentes y niños a partir de 6 años con asma eosinofílica refractaria grave (ver sección 5.1).
> Rinosinusitis crónica con pólipos nasales (RSCcPN)

Fuente: [NUCALA 100 MG SOLUCION INYECTABLE EN PLUMA PRECARGADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1151043003/FT_1151043003.html), sección 4.1 Indicaciones terapéuticas; número de registro 1151043003; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-mepolizumab-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en un puntaje computacional y en un único reporte de caso en un contexto distinto; no hay ensayos clínicos y el vínculo mecanístico con la trombocitopenia inmune primaria no está respaldado.

**Para avanzar se necesita:**
- Obtener y revisar el prospecto de AEMPS (advertencias y contraindicaciones), requisito previo para el cribado de seguridad
- Completar los datos del mecanismo de acción desde DrugBank
- Evaluar si existe un subgrupo con inmunodesregulación mediada por eosinófilos donde el bloqueo de IL-5 sea biológicamente relevante
- Reconciliar las entradas "trombocitopenia por destrucción inmune" y "trombocitopenia autoinmune" para evitar duplicidad
- Buscar estudios observacionales o ensayos que justifiquen avanzar a una fase de evaluación posterior

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Nucala (mepolizumab) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fefb887c-e4ac-431e-8893-e9d1a5a63fea) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de NUCALA 100 MG SOLUCION INYECTABLE EN PLUMA PRECARGADA | Sección con fuente añadida | [NUCALA 100 MG SOLUCION INYECTABLE EN PLUMA PRECARGADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1151043003/FT_1151043003.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

