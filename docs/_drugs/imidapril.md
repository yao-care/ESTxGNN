---
layout: default
title: Imidapril
parent: Solo predicción del modelo (L5)
nav_order: 407
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
monitor_inn: "IMIDAPRIL"
predicted_indications: ["pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "malignant hypertensive renal disease", "Braddock syndrome"]
description: "Imidapril: nueva indicación predicha, Pulmonary hypertension owing to lung disease and/or hypoxia (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 12 (comercializadas: 9)"
---

# Imidapril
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

## Imidapril: Pulmonary hypertension owing to lung disease and/or hypoxia
{: .text-alpha }

## Resumen en Una Frase

Imidapril es un inhibidor de la enzima convertidora de angiotensina (IECA) utilizado originalmente para el tratamiento de la hipertensión arterial.
El modelo TxGNN predice que podría ser efectivo para **hipertensión pulmonar secundaria a enfermedad pulmonar y/o hipoxia**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata únicamente de una predicción computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Pulmonary hypertension owing to lung disease and/or hypoxia |
| Puntaje de Predicción TxGNN | 0.9978 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 9 de 12; revocadas o suspendidas: 3) |
| Número de Autorizaciones | 12 (comercializadas: 9) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Imidapril es un profármaco IECA cuyo metabolito activo, el imidaprilato, reduce la producción de angiotensina II. Esto puede disminuir la vasoconstricción y el remodelado vascular. Los datos compilados para este informe no incluyen una descripción detallada del mecanismo de acción del fármaco, por lo que este razonamiento se basa en la farmacología general de la clase de los IECA.

La hipertensión sistémica y la hipertensión pulmonar son ambas enfermedades vasculares con alteración del tono y del remodelado vascular, y el sistema renina-angiotensina podría participar en ambas. Sin embargo, en la hipertensión pulmonar por hipoxia los principales factores son la vasoconstricción pulmonar hipóxica y el remodelado, y los IECA no han mostrado un beneficio consistente en este contexto.

## Otras Predicciones del Modelo

| Posición | Indicación Predicha | Puntaje TxGNN | Nivel | Comentario |
|------|------|------|------|------|
| 2 | Hipertensión pulmonar de mecanismo multifactorial poco claro | 0.9978 | L5 | Justificación teórica por el sistema renina-angiotensina; sin ensayos ni literatura |
| 3 | Enfermedad renal hipertensiva maligna | 0.9976 | L5 | La más coherente mecanísticamente (efecto renoprotector de los IECA), pero se maneja de forma aguda con fármacos parenterales; riesgo de lesión renal aguda e hiperpotasemia |
| 4 | Hipertensión renovascular maligna | 0.9976 | L5 | Dependiente de angiotensina II; en estenosis bilateral de arteria renal o de riñón único los IECA pueden precipitar insuficiencia renal aguda |

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 83139 | IMIDAPRIL QUALIGEN 5 MG COMPRIMIDOS EFG | COMPRIMIDO | Neuraxpharm Spain S.L. | Comercializada |
| 63425 | HIPERTENE 5 mg COMPRIMIDOS | COMPRIMIDO | Laboratorios Bial S.A. | Comercializada |
| 83141 | IMIDAPRIL QUALIGEN 20 MG COMPRIMIDOS EFG | COMPRIMIDO | Neuraxpharm Spain S.L. | Comercializada |
| 83179 | IMIDAPRIL DARI PHARMA 20 MG COMPRIMIDOS EFG | COMPRIMIDO | Dari Pharma S.L. | Comercializada |
| 83180 | IMIDAPRIL DARI PHARMA 10 MG COMPRIMIDOS EFG | COMPRIMIDO | Dari Pharma S.L. | Comercializada |
| 83178 | IMIDAPRIL DARI PHARMA 5 MG COMPRIMIDOS EFG | COMPRIMIDO | Dari Pharma S.L. | Comercializada |
| 63426 | HIPERTENE 10 mg COMPRIMIDOS | COMPRIMIDO | Laboratorios Bial S.A. | Comercializada |
| 83140 | IMIDAPRIL QUALIGEN 10 MG COMPRIMIDOS EFG | COMPRIMIDO | Neuraxpharm Spain S.L. | Comercializada |
| 63427 | HIPERTENE 20 mg COMPRIMIDOS | COMPRIMIDO | Laboratorios Bial S.A. | Comercializada |
| 83177 | IMIDAPRIL ASIBILAN 20 MG COMPRIMIDOS EFG | COMPRIMIDO | Neuraxpharm Pharmaceuticals S.L. | Revocada |

Se muestran 10 de 12 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Entre las autorizaciones hay genéricos (EFG) de Neuraxpharm (Qualigen y Asibilan, esta última revocada) y Dari Pharma, en dosis de 5, 10 y 20 mg.

<!-- review:begin es-lic-20261105-imidapril-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Se muestran 5 de las 12 autorizaciones vigentes (todas de monofármaco). El resto corresponde a genéricos (EFG) de Neuraxpharm (Qualigen y Asibilan) y Dari Pharma, en dosis de 5, 10 y 20 mg." Corregido: la frase hablaba de autorizaciones que no figuraban en la tabla anterior; según CIMA (AEMPS), las tres presentaciones de Imidapril Asibilan (83175, 83176, 83177) están revocadas. La tabla de Información de Mercado en España se genera desde el 2026-11-24 por programa a partir de los datos de CIMA (AEMPS). Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-imidapril-1 -->

<!-- review:begin es-lsmpc-20261225-imidapril-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de HIPERTENE 20 mg COMPRIMIDOS (número de registro 63427), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Hipertene está indicado para el tratamiento de la hipertensión esencial en adultos.

Fuente: [HIPERTENE 20 mg COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/63427/FT_63427.html), sección 4.1 Indicaciones terapéuticas; número de registro 63427; ficha técnica actualizada: 2026-07-06; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-imidapril-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: la consulta se completó y devolvió un único registro, relativo a la diana farmacológica de imidapril (la enzima convertidora de angiotensina, ACE), sin nivel de gravedad asignado. No se identificaron interacciones con otros fármacos.
- **Consideraciones específicas de clase** (según el análisis mecanístico de las predicciones): los IECA pueden causar lesión renal aguda e hiperpotasemia, y en estenosis bilateral de arteria renal o de riñón único pueden precipitar insuficiencia renal aguda.

No se dispone de advertencias ni contraindicaciones del prospecto en los datos compilados. Consultar el prospecto para información de seguridad completa.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Todas las predicciones son de nivel L5: solo existe la señal del modelo, sin ensayos clínicos ni literatura. Además, la plausibilidad mecanística para la hipertensión pulmonar hipóxica es débil y los IECA no han mostrado beneficio consistente en ese contexto.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de la AEMPS (advertencias y contraindicaciones), actualmente ausente y bloqueante para el cribado de seguridad.
- Completar los datos del mecanismo de acción de imidapril (por ejemplo, desde DrugBank).
- Realizar una revisión sistemática de la literatura sobre IECA en hipertensión pulmonar y registrar ensayos relevantes.
- Estudios preclínicos o de mecanismo que respalden el vínculo con la hipertensión pulmonar.
- Si se desea una alternativa más cercana a la indicación original, evaluar la enfermedad renal hipertensiva con atención a los riesgos renales y de potasio.
- Verificar la compatibilidad de vía de administración (actualmente pendiente; el fármaco solo está disponible en comprimidos).

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | «El resto corresponde a» → «Entre las autorizaciones hay»; Asibilan revocada | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de HIPERTENE 20 mg COMPRIMIDOS | Sección con fuente añadida | [HIPERTENE 20 mg COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/63427/FT_63427.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

