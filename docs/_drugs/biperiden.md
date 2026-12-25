---
layout: default
title: Biperiden
parent: Solo predicción del modelo (L5)
nav_order: 107
evidence_level: L5
indication_count: 10
monitor_inn: "Biperiden"
predicted_indications: ["Rasmussen subacute encephalitis", "myelitis", "PLA2G6-associated neurodegeneration", "transaldolase deficiency", "fructose-1,6-bisphosphatase deficiency", "progressive supranuclear palsy-corticobasal syndrome", "paralysis agitans, juvenile, of Hunt", "Lewy body dementia", "attention deficit-hyperactivity disorder", "X-linked intellectual disability-ataxia-apraxia syndrome"]
last_modified_at: 2026-12-25
description: "Biperiden: nueva indicación predicha, Encefalitis subaguda de Rasmussen (Rasmussen subacute encephalitis) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 3 (comercializadas: 3)"
---

# Biperiden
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

## Biperideno: anticolinérgico antimuscarínico → Encefalitis subaguda de Rasmussen (Rasmussen subacute encephalitis)
{: .text-alpha }

## Resumen en Una Frase

Biperideno es un anticolinérgico antimuscarínico con selectividad por el receptor muscarínico M1, utilizado en trastornos del movimiento de tipo parkinsoniano.
El modelo TxGNN predice que podría ser efectivo para **Encefalitis subaguda de Rasmussen (Rasmussen subacute encephalitis)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata únicamente de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Encefalitis subaguda de Rasmussen (Rasmussen subacute encephalitis) |
| Puntaje de Predicción TxGNN | 0,9994 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 3 de 3) |
| Número de Autorizaciones | 3 (comercializadas: 3) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Biperideno actúa como antagonista de los receptores muscarínicos (M1 a M5), con mayor afinidad por M1. Los datos compilados para este informe no incluyen una descripción detallada del mecanismo de acción, pero la información farmacológica disponible indica que se emplea para aliviar la rigidez muscular, la sialorrea y el temblor, y para mejorar la marcha en síndromes parkinsonianos.

La encefalitis de Rasmussen es una encefalitis crónica de origen inmunitario, mediada por linfocitos T, que cursa con crisis epilépticas focales. No se conoce un vínculo establecido entre el antagonismo muscarínico y esta enfermedad. Cualquier justificación sería especulativa, por ejemplo una posible modulación de circuitos colinérgicos implicados en las crisis.

Por tanto, la predicción debe considerarse una hipótesis generada por el modelo, sin respaldo mecanístico ni clínico en este momento.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 28994 | AKINETON 5MG/ML SOLUCIÓN INYECTABLE | SOLUCIÓN INYECTABLE | Laboratorio Farmaceutico S.I.T. - Specialita' Igienico Tera… | Comercializada |
| 26692 | AKINETON 2 mg COMPRIMIDOS | COMPRIMIDO | Laboratorio Farmaceutico S.I.T. - Specialita' Igienico Tera… | Comercializada |
| 51224 | AKINETON RETARD 4 MG COMPRIMIDOS DE LIBERACION PROLONGADA | COMPRIMIDO DE LIBERACIÓN PROLONGADA | Laboratorio Farmaceutico S.I.T. - Specialita' Igienico Tera… | Comercializada |

Se muestran las 3 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-biperiden-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de AKINETON 5MG/ML SOLUCIÓN INYECTABLE (número de registro 28994), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> ?
> - Síndromes Parkinsonianos, especialmente con sintomatología de rigidez muscular y temblor;
> - Sintomatología extrapiramidal, como distonía aguda, acatisia y síndrome parkinsoniano, provocada por neurolépticos y fármacos de acción similar.

Fuente: [AKINETON 5MG/ML SOLUCIÓN INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/28994/FT_28994.html), sección 4.1 Indicaciones terapéuticas; número de registro 28994; ficha técnica actualizada: 2019-07-17; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-biperiden-1 -->

## Consideraciones de Seguridad

- **Interacciones farmacológicas:** los datos compilados muestran actividad farmacológica de biperideno sobre los receptores muscarínicos M1, M2, M3, M4 y M5. No se dispone de interacciones con otros fármacos.

Para el resto de la información de seguridad (advertencias y contraindicaciones), consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción tiene un puntaje TxGNN alto (0,9994), pero no existe ningún ensayo clínico ni publicación sobre la encefalitis de Rasmussen, y no hay un vínculo mecanístico plausible. El nivel de evidencia es L5.

**Para avanzar se necesita:**
- Datos del mecanismo de acción de biperideno y una hipótesis mecanística concreta para la encefalitis de Rasmussen (por ejemplo, modelos preclínicos de crisis colinérgicas)
- Revisión sistemática de la literatura específica sobre esta enfermedad
- Ficha técnica y prospecto con advertencias y contraindicaciones, necesarios para el cribado de seguridad
- Evaluación del beneficio-riesgo en una población pediátrica con epilepsia focal de origen inmunitario

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de AKINETON 5MG/ML SOLUCIÓN INYECTABLE | Sección con fuente añadida | [AKINETON 5MG/ML SOLUCIÓN INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/28994/FT_28994.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

