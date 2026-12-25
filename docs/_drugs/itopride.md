---
layout: default
title: Itopride
parent: Solo predicción del modelo (L5)
nav_order: 436
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
monitor_inn: "Itopride"
predicted_indications: ["small bowel Crohn disease", "venous insufficiency (disease)", "achlorhydria", "hiatus hernia (disease)"]
description: "Itopride: nueva indicación predicha, Enfermedad de Crohn del intestino delgado (small bowel Crohn disease) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 1 (comercializadas: 0; autorizadas no comercializadas: 1)"
---

# Itopride
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **4** 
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

## Itopride: Enfermedad de Crohn del intestino delgado (small bowel Crohn disease)
{: .text-alpha }

## Resumen en Una Frase

Itopride es un procinético gastrointestinal, originalmente utilizado para el tratamiento de la gastritis.
El modelo TxGNN predice que podría ser efectivo para la **enfermedad de Crohn del intestino delgado**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata únicamente de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Enfermedad de Crohn del intestino delgado (small bowel Crohn disease) |
| Puntaje de Predicción TxGNN | 0.9990 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Autorizado pero no comercializado (registros: 1) |
| Número de Autorizaciones | 1 (comercializadas: 0) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Actualmente no se dispone de datos detallados sobre el mecanismo de acción registrado para este informe. Según la información conocida, itopride es un antagonista del receptor de dopamina D2 e inhibidor de la acetilcolinesterasa que favorece la motilidad gastrointestinal, y su uso en trastornos gástricos como la gastritis está establecido. Mecanísticamente, su aplicabilidad a la enfermedad de Crohn es muy dudosa.

La enfermedad de Crohn es una afección inflamatoria, y la actividad procinética no tiene un papel antiinflamatorio establecido. Cualquier vínculo sería especulativo (por ejemplo, una posible vía antiinflamatoria colinérgica) y no está respaldado por los datos disponibles. Además, los procinéticos podrían estar contraindicados o ser riesgosos en la enfermedad de Crohn con estenosis u obstrucción.

El puntaje TxGNN (0.999) es solo una predicción computacional sin corroboración clínica y no debe interpretarse como evidencia de eficacia.

### Otras indicaciones predichas (solo con fines de contexto)

| Indicación predicha | Puntaje TxGNN | Nivel de evidencia | Comentario |
|------|------|------|------|
| Insuficiencia venosa | 0.9923 | L5 | Sin vínculo mecanístico plausible; la puntuación proviene del modelo TxGNN (deep learning) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica |
| Aclorhidria | 0.9916 | L5 | Relativamente más cercana a la indicación gástrica original, pero el beneficio se limitaría a aliviar síntomas (p. ej., vaciamiento gástrico retrasado o dispepsia), sin corregir la deficiencia de ácido |
| Hernia de hiato | 0.9902 | L5 | Un procinético no corrige el defecto anatómico; posible beneficio sintomático en reflujo o dispepsia asociados |

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 86657 | PROGIT 50 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Kappler Pharma Consult Gmbh | Autorizada, no comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-itopride-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de PROGIT 50 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG (número de registro 86657), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento de los síntomas digestivos de la dispepsia funcional causada por una motilidad gastrointestinal reducida.
> El medicamento está destinado a los adultos.

Fuente: [PROGIT 50 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/86657/FT_86657.html), sección 4.1 Indicaciones terapéuticas; número de registro 86657; ficha técnica actualizada: 2026-03-04; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-itopride-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el puntaje del modelo (nivel L5), sin ensayos clínicos ni literatura, y el vínculo mecanístico entre un procinético y una enfermedad inflamatoria como el Crohn es especulativo, con posibles riesgos en casos con estenosis u obstrucción.

**Para avanzar se necesita:**
- Datos detallados del mecanismo de acción (MOA) y análisis de un posible vínculo antiinflamatorio
- Revisión de la ficha técnica/prospecto de la AEMPS (advertencias y contraindicaciones), indispensable antes de cualquier evaluación de seguridad
- Revisión sistemática de la literatura preclínica y clínica sobre procinéticos o agonismo colinérgico en enfermedad inflamatoria intestinal
- Evaluación de riesgos en pacientes con estenosis u obstrucción intestinal
- Si se prioriza otra indicación, definir un criterio de valoración clínico claro (p. ej., aclorhidria o hernia de hiato con síntomas de dispepsia o reflujo), ya que parecen más plausibles a nivel sintomático

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de PROGIT 50 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | Sección con fuente añadida | [PROGIT 50 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/86657/FT_86657.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

