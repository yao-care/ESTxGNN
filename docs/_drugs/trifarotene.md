---
layout: default
title: Trifarotene
parent: Solo predicción del modelo (L5)
nav_order: 826
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
monitor_inn: "trifarotene"
predicted_indications: ["zinc, elevated plasma", "pyogenic arthritis-pyoderma gangrenosum-acne syndrome"]
description: "Trifarotene: nueva indicación predicha, Zinc plasmático elevado (zinc, elevated plasma) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 1 (comercializadas: 1)"
---

# Trifarotene
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **2** 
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

## Trifarotene: Zinc plasmático elevado (zinc, elevated plasma)
{: .text-alpha }

## Resumen en Una Frase

Trifaroteno es un retinoide tópico, originalmente utilizado para el tratamiento del acné.
El modelo TxGNN predice que podría ser efectivo para **zinc plasmático elevado**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección; se trata únicamente de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Zinc plasmático elevado (zinc, elevated plasma) |
| Puntaje de Predicción TxGNN | 0.9940 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Trifarotene (traducción no oficial): «El trifaroteno es un agonista de los receptores del ácido retinoico (RAR), con actividad particular en el subtipo gamma de los RAR. La estimulación de los RAR da lugar a la modulación de genes diana que están asociados con diversos procesos, incluidos la diferenciación celular y la mediación de la inflamación.» Texto original en inglés: "Trifarotene is an agonist of retinoic acid receptors (RAR), with particular activity at the gamma subtype of RAR. Stimulation of RAR results in modulation of target genes which are associated with various processes, including cell differentiation and mediation of inflammation." ([DailyMed: Aklief (trifarotene) prescribing information, Galderma Laboratories, L.P.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=62d910db-85a6-4696-b69b-4bd2f3080cfc), versión del 2024-09-16; consultado el 2026-11-19). Según la información conocida, el trifaroteno es un agonista selectivo del receptor del ácido retinoico gamma (RAR-γ) de aplicación tópica, y su eficacia en el acné está respaldada por ensayos de Fase 3. Los datos farmacológicos también lo vinculan con los receptores RAR-α, RAR-β y RAR-γ.

**No se identifica un vínculo mecanístico creíble** con la nueva indicación. El zinc plasmático elevado es un hallazgo metabólico o de laboratorio sistémico (por ejemplo, asociado a suplementación, insuficiencia renal o artefactos del ensayo) y no se conoce dependencia de la señalización por RAR-γ. Además, el trifaroteno presenta una alta inestabilidad metabólica y, aplicado por vía tópica, una exposición sistémica limitada, lo que reduce aún más la plausibilidad de un efecto sobre el zinc plasmático.

El puntaje alto de TxGNN (0,9940) es solo una predicción basada en el modelo y no cuenta con respaldo clínico ni bibliográfico.

**Otra predicción del modelo (rango 2):** el síndrome de artritis piogénica-pioderma gangrenoso-acné (PAPA), con un puntaje de 0,9932, también con nivel de evidencia L5 y recomendación Hold. El vínculo es indirecto y especulativo: el componente de acné cutáneo coincide fenotípicamente con la indicación original, y el RAR-γ podría modular la diferenciación de queratinocitos y la inflamación folicular. Sin embargo, no abordaría la patología subyacente de activación del inflamasoma (mutaciones en PSTPIP1, inflamación dependiente de IL-1), ni la artritis ni el pioderma gangrenoso, cuyo tratamiento estándar se dirige a las vías de IL-1 y TNF.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 85017 | AKLIEF 50 MICROGRAMOS/G CREMA | CREMA | Laboratorios Galderma S.A. | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-trifarotene-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de AKLIEF 50 MICROGRAMOS/G CREMA (número de registro 85017), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Aklief está indicado para el tratamiento cutáneo de acné vulgar en la cara, en el pechoy/o en la espalda en pacientes mayores de 12 años, en presencia de numerosos comedones, pápulas y pústulas.

Fuente: [AKLIEF 50 MICROGRAMOS/G CREMA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/85017/FT_85017.html), sección 4.1 Indicaciones terapéuticas; número de registro 85017; ficha técnica actualizada: 2026-11-17; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-trifarotene-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas:** la consulta se completó y devolvió 3 registros, todos de tipo farmacológico (sin nivel de gravedad asignado), correspondientes a la unión del trifaroteno a los receptores del ácido retinoico RAR-α, RAR-β y RAR-γ. No son interacciones medicamentosas clínicas con otros fármacos. Los datos indican que, por su alta inestabilidad metabólica, la exposición sistémica con uso tópico sería limitada.

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para zinc plasmático elevado se basa únicamente en el modelo (L5), sin ensayos clínicos ni literatura, y no existe un vínculo mecanístico plausible con la agonista RAR-γ tópica, con exposición sistémica baja. La alternativa del síndrome PAPA tampoco tiene respaldo y solo podría abordar de forma teórica el componente de acné.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de la AEMPS (advertencias, contraindicaciones e indicación aprobada), un vacío de datos bloqueante para el cribado de seguridad
- Completar los datos del mecanismo de acción desde DrugBank
- Una hipótesis biológica que explique cómo la señalización por RAR podría influir en el zinc plasmático, y datos de exposición sistémica que la sustenten
- Búsqueda de estudios preclínicos o de series de casos antes de reconsiderar cualquiera de las dos indicaciones predichas

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Aklief (trifarotene) prescribing information, Galderma Laboratories, L.P.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=62d910db-85a6-4696-b69b-4bd2f3080cfc) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de AKLIEF 50 MICROGRAMOS/G CREMA | Sección con fuente añadida | [AKLIEF 50 MICROGRAMOS/G CREMA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/85017/FT_85017.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

