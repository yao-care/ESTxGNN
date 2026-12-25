---
layout: default
title: Landiolol
parent: Solo predicción del modelo (L5)
nav_order: 449
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
description: "Landiolol: nueva indicación predicha, Discinesia lingual-facial-bucal (nivel de evidencia L5). Indicación original: No disponible en la autorización de AEMPS (el texto de indicación est…"
monitor_inn: "LANDIOLOL"
predicted_indications: ["lingual-facial-buccal dyskinesia", "chronic tic disorder", "psychogenic movement disorders", "benign shuddering attacks", "extrapyramidal and movement disease", "primary orthostatic tremor"]
---

# Landiolol
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **6** 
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

## Landiolol: De Indicación Original No Especificada a Discinesia Lingual-Facial-Bucal
{: .text-alpha }

## Resumen en Una Frase

Landiolol es un antagonista adrenérgico beta-1 altamente selectivo y de acción ultracorta, administrado por vía intravenosa en entorno de cuidados críticos, que se utiliza en taquicardia supraventricular (fibrilación y aleteo auricular).
El modelo TxGNN predice que podría ser efectivo para **discinesia lingual-facial-bucal**,
pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección: se trata de una predicción puramente computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en la autorización de AEMPS (el texto de indicación está vacío); según datos farmacológicos, taquicardia supraventricular |
| Nueva Indicación Predicha | Discinesia lingual-facial-bucal |
| Puntaje de Predicción TxGNN | 0.9911 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Landiolol es un bloqueante beta-1 adrenérgico de acción ultracorta, con una selectividad aproximadamente 250 veces mayor por los receptores β1 que por los β2. Los datos compilados para este informe no incluyen una descripción detallada del mecanismo de acción original, por lo que la predicción no puede anclarse a un mecanismo documentado.

Algunos betabloqueantes (principalmente propranolol) se han empleado en ciertos trastornos hipercinéticos del movimiento, como la discinesia tardía y la acatisia. Sin embargo, no hay evidencia de que el bloqueo selectivo beta-1 actúe sobre la discinesia orofacial, que depende de mecanismos dopaminérgicos y estriatales centrales. Además, landiolol actúa de forma periférica, con penetración limitada en el sistema nervioso central.

En conclusión, el vínculo mecanístico es especulativo y se basa solo en la proximidad dentro de la red de conocimiento del modelo.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 89271 | RAPIBLOC 300 MG POLVO PARA SOLUCION PARA PERFUSION | POLVO PARA SOLUCIÓN PARA PERFUSIÓN | Orpha-Devel Handels Und Vertriebs Gmbh | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-landiolol-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de RAPIBLOC 300 MG POLVO PARA SOLUCION PARA PERFUSION (número de registro 89271), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Landiolol está indicado en adultos para:
> - Taquicardia supraventricular y para el control rápido de la frecuencia ventricular en pacientes con fibrilación auricular o aleteo auricular en circunstancias perioperatorias, posoperatorias u otras circunstancias en las que es deseable el control a corto plazo de la frecuencia ventricular con un agente de acción corta.
> - Taquicardia sinusal no compensatoria donde, a juicio del médico, la frecuencia cardíaca rápida requiere una intervención específica.

Fuente: [RAPIBLOC 300 MG POLVO PARA SOLUCION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/89271/FT_89271.html), sección 4.1 Indicaciones terapéuticas; número de registro 89271; ficha técnica actualizada: 2026-10-01; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-landiolol-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas / Farmacología:** los datos registran su acción sobre el receptor adrenérgico β1 (ADRB1) y, con mucha menor afinidad, sobre el β2 (ADRB2). No se dispone de interacciones con otros fármacos con nivel de gravedad asignado.

Para advertencias y contraindicaciones, consultar el prospecto.

## Otras Predicciones Evaluadas

Todas las predicciones tienen nivel L5 y recomendación Hold, sin ensayos ni literatura:

| Enfermedad Predicha | Puntaje TxGNN | Comentario |
|------|------|------|
| Trastorno de tics crónico | 0.9908 | Los tratamientos adrenérgicos relevantes son agonistas alfa-2 de acción central; vínculo débil |
| Trastornos del movimiento psicógenos | 0.9905 | Sin estándar farmacológico; perfil intravenoso de corta duración poco adecuado para una enfermedad crónica |
| Episodios de estremecimiento benigno | 0.9904 | Condición benigna y autolimitada del lactante; el umbral de seguridad para un betabloqueante intravenoso es alto |
| Enfermedad extrapiramidal y del movimiento | 0.9904 | Categoría amplia; la puntuación proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica |
| Temblor ortostático primario | 0.9900 | Se trata con clonazepam, gabapentina o primidona; improbable efecto sobre el oscilador central |

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo computacional, sin ensayos clínicos ni literatura de apoyo. Además, el mecanismo es biológicamente poco plausible (acción periférica y vía intravenosa frente a una patología de origen central).

**Para avanzar se necesita:**
- Datos detallados del mecanismo de acción (MOA) del fármaco
- Información de seguridad completa del prospecto de AEMPS (advertencias y contraindicaciones)
- Texto de la indicación aprobada en la autorización española
- Estudios preclínicos o de mecanismo que justifiquen un vínculo con trastornos del movimiento
- Evaluación de la compatibilidad de la vía de administración (intravenosa) con las indicaciones propuestas

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de RAPIBLOC 300 MG POLVO PARA SOLUCION PARA PERFUSION | Sección con fuente añadida | [RAPIBLOC 300 MG POLVO PARA SOLUCION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/89271/FT_89271.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

