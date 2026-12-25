---
layout: default
title: Dantroleno
parent: Solo predicción del modelo (L5)
nav_order: 286
evidence_level: L5
indication_count: 7
drugbank_id: DB01219
monitor_inn: "Dantrolene"
predicted_indications: ["moderate multiminicore disease with hand involvement", "King-Denborough syndrome", "congenital multicore myopathy with external ophthalmoplegia", "central core myopathy", "hypokalemic periodic paralysis", "thyrotoxic periodic paralysis", "myopathy, centronuclear"]
last_modified_at: 2026-12-25
description: "Dantroleno: nueva indicación predicha, Enfermedad de multiminicore moderada con afectación de la mano (moderate multiminicore disease with hand involvement) (nivel de evidencia L5)."
---

# Dantroleno
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **7** 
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

## Dantroleno: Enfermedad de multiminicore moderada con afectación de la mano (moderate multiminicore disease with hand involvement)
{: .text-alpha }

## Resumen en Una Frase

Dantroleno es un fármaco comercializado en España en forma de polvo para solución inyectable.
El modelo TxGNN predice que podría ser efectivo para **enfermedad de multiminicore moderada con afectación de la mano (moderate multiminicore disease with hand involvement)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden directamente esta predicción.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Enfermedad de multiminicore moderada con afectación de la mano (moderate multiminicore disease with hand involvement) |
| Puntaje de Predicción TxGNN | 0.9990 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Dantroleno (traducción no oficial): «En el músculo esquelético, el dantroleno sódico disocia el acoplamiento excitación-contracción, probablemente al interferir con la liberación de Ca ++ del retículo sarcoplásmico. La administración de dantroleno sódico intravenoso a voluntarios humanos se asocia con pérdida de fuerza de prensión y debilidad en las piernas, así como con molestias subjetivas del SNC (véase también PRECAUCIONES, Información para los pacientes).» Texto original en inglés: "In skeletal muscle, dantrolene sodium dissociates the excitation-contraction coupling, probably by interfering with the release of Ca ++ from the sarcoplasmic reticulum. The administration of intravenous dantrolene sodium to human volunteers is associated with loss of grip strength and weakness in the legs, as well as subjective CNS complaints (see also PRECAUTIONS, Information for Patients )." ([DailyMed: Revonto (dantrolene sodium) prescribing information, ProPharma Distribution](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3edcfad5-00ad-7587-e063-6394a90addf3), versión del 2025-12-18; consultado el 2026-12-21). Según la información conocida, dantroleno inhibe la liberación de Ca²⁺ del retículo sarcoplasmático mediada por RyR1, y es el tratamiento establecido de las crisis de hipertermia maligna.

La enfermedad de multiminicore se debe con frecuencia a variantes de RYR1 o SEPN1. Por ello, existe un vínculo mecanístico plausible únicamente para las formas relacionadas con RYR1. Para las formas asociadas a SEPN1 no hay una justificación mecanística equivalente.

Conviene ser prudente: el puntaje alto (0,9990) es una predicción del modelo sin respaldo clínico. Además, dantroleno es un relajante muscular y podría empeorar la debilidad en una miopatía que ya cursa con ella.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1241805001 | AGILUS 120 MG POLVO PARA SOLUCION INYECTABLE | POLVO PARA SOLUCIÓN INYECTABLE | Norgine B.V. | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-dantroleno-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de AGILUS 120 MG POLVO PARA SOLUCION INYECTABLE (número de registro 1241805001), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Agilus está indicado para el tratamiento de la hipertermia maligna en adultos y niños de todas las edades, en combinación con medidas de apoyo adecuadas.

Fuente: [AGILUS 120 MG POLVO PARA SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1241805001/FT_1241805001.html), sección 4.1 Indicaciones terapéuticas; número de registro 1241805001; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-dantroleno-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existe ningún ensayo ni publicación que estudie esta enfermedad con dantroleno, por lo que la evidencia se limita a la predicción del modelo (nivel L5). Además, el efecto relajante muscular del fármaco plantea un riesgo potencial en una miopatía con debilidad.

**Para avanzar se necesita:**
- Confirmar el genotipo (RYR1 frente a SEPN1) de los pacientes candidatos, ya que el vínculo mecanístico solo es plausible en las formas relacionadas con RYR1
- Estudios preclínicos o series de casos que evalúen dantroleno en esta miopatía
- Datos de seguridad del prospecto (advertencias y contraindicaciones) y del mecanismo de acción
- Evaluación del balance beneficio-riesgo frente al riesgo de empeorar la debilidad muscular

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Revonto (dantrolene sodium) prescribing information, ProPharma Distribution](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3edcfad5-00ad-7587-e063-6394a90addf3) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de AGILUS 120 MG POLVO PARA SOLUCION INYECTABLE | Sección con fuente añadida | [AGILUS 120 MG POLVO PARA SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1241805001/FT_1241805001.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

