---
layout: default
title: Evolocumab
parent: Solo predicción del modelo (L5)
nav_order: 322
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
description: "Evolocumab: nueva indicación predicha, Forma sintomática de hemofilia en mujeres portadoras (nivel de evidencia L5). Indicación original: Hipercolesterolemia familiar homocigota"
monitor_inn: "EVOLOCUMAB"
predicted_indications: ["symptomatic form of hemophilia in female carriers", "familial apolipoprotein C-II deficiency", "thrombocytopenic purpura", "factor XI deficiency", "hemophilia A with vascular abnormality", "disease of catalytic activity"]
---

# Evolocumab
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

## Evolocumab: Forma sintomática de hemofilia en mujeres portadoras
{: .text-alpha }

## Resumen en Una Frase

Evolocumab es un anticuerpo monoclonal que inhibe PCSK9, utilizado originalmente para el tratamiento de la hipercolesterolemia familiar homocigota y la dislipidemia sindrómica.
El modelo TxGNN predice que podría ser efectivo para la **forma sintomática de hemofilia en mujeres portadoras**, pero actualmente no hay **ningún ensayo clínico ni publicación** que respalde esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Hipercolesterolemia familiar homocigota; dislipidemia sindrómica |
| Nueva Indicación Predicha | Forma sintomática de hemofilia en mujeres portadoras |
| Puntaje de Predicción TxGNN | 0,9982 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 3 de 3) |
| Número de Autorizaciones | 3 (comercializadas: 3) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Evolocumab es un anticuerpo monoclonal dirigido contra PCSK9 (proproteína convertasa subtilisina/kexina tipo 9). Al bloquear esta proteína, aumenta la disponibilidad de receptores de LDL en el hígado y reduce el colesterol LDL. Los datos compilados no incluyen una descripción detallada del mecanismo de acción, pero la diana (PCSK9) está bien identificada.

Con la información disponible, **no se identifica un vínculo mecanístico plausible** entre esta vía y la nueva indicación. La hemofilia en mujeres portadoras se debe a una actividad reducida del factor VIII o IX (herencia ligada al cromosoma X), algo ajeno a la vía PCSK9/receptor de LDL. El puntaje elevado de TxGNN (0,9982) es solo una predicción del modelo TxGNN (aprendizaje profundo) y no está respaldado por una justificación biológica ni por datos clínicos.

Por tanto, esta predicción debe considerarse especulativa. Otras predicciones del modelo (deficiencia familiar de apolipoproteína C-II, púrpura trombocitopénica, deficiencia de factor XI, hemofilia A con anomalía vascular y "enfermedad de actividad catalítica") tampoco cuentan con ensayos ni literatura. Solo la deficiencia de apoC-II guarda una relación conceptual indirecta, por ser un trastorno lipídico, aunque evolocumab no corregiría su defecto principal (la activación de la lipoproteína lipasa). "Enfermedad de actividad catalítica" es una categoría demasiado amplia para ser accionable.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1151016003 | REPATHA 140 MG SOLUCION INYECTABLE EN PLUMA PRECARGADA | SOLUCIÓN INYECTABLE EN PLUMA PRECARGADA | Amgen Europe B.V. | Comercializada |
| 1151016003IP | REPATHA 140 MG SOLUCION INYECTABLE EN PLUMA PRECARGADA | SOLUCIÓN INYECTABLE EN PLUMA PRECARGADA | Amgen Europe B.V. | Comercializada |
| 1151016002 | REPATHA 140 MG SOLUCION INYECTABLE EN PLUMA PRECARGADA | SOLUCIÓN INYECTABLE EN PLUMA PRECARGADA | Amgen Europe B.V. | Comercializada |

Se muestran las 3 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lic-20261201s-evolocumab-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Las tres autorizaciones están vigentes." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-evolocumab-1 -->

Titular: Amgen Europe B.V.

<!-- review:begin es-lsmpc-20261225-evolocumab-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de REPATHA 140 MG SOLUCION INYECTABLE EN PLUMA PRECARGADA (número de registro 1151016002), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Hipercolesterolemia y dislipidemia mixta
> Repatha está indicado en adultos con hipercolesterolemia primaria (familiar heterocigótica y no familiar) o dislipidemia mixta, y en pacientes pediátricos a partir de 10 años con hipercolesterolemia familiar heterocigótica, como complemento a la dieta:
> - en combinación con una estatina o con una estatina y otros tratamientos hipolipemiantes en pacientes que no consiguen alcanzar los niveles objetivo de C‑LDL con la dosis máxima tolerada de estatina, o bien
> - solo o en combinación con otros tratamientos hipolipemiantes en pacientes intolerantes a las estatinas o en los que las estatinas están contraindicadas.

Fuente: [REPATHA 140 MG SOLUCION INYECTABLE EN PLUMA PRECARGADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1151016002/FT_1151016002.html), sección 4.1 Indicaciones terapéuticas; número de registro 1151016002; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-evolocumab-1 -->

## Consideraciones de Seguridad

- **Interacciones farmacológicas**: la consulta se completó y devolvió un único registro, que corresponde a la interacción farmacológica con la diana (PCSK9), no a una interacción con otro medicamento. No se identificaron interacciones con otros fármacos.

Para advertencias y contraindicaciones, consultar el prospecto. Además, el uso de un anticuerpo hipolipemiante en trastornos hemorrágicos plantearía cuestiones de seguridad sin resolver.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo (nivel L5), sin ensayos clínicos, literatura ni un vínculo mecanístico plausible entre la inhibición de PCSK9 y la hemofilia en portadoras. Un puntaje alto en TxGNN no compensa esta falta de respaldo.

**Para avanzar se necesita:**
- Datos detallados del mecanismo de acción y un análisis que justifique un vínculo biológico con la coagulación.
- Revisión del prospecto de la AEMPS (advertencias y contraindicaciones), pendiente y necesaria antes de cualquier cribado de seguridad.
- Estudios preclínicos o de mecanismo que apoyen la hipótesis.
- Valorar priorizar otras candidatas con mayor plausibilidad biológica, como la deficiencia de apoC-II, con una evaluación realista de su beneficio.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | «las tres vigentes» → eliminado | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de REPATHA 140 MG SOLUCION INYECTABLE EN PLUMA PRECARGADA | Sección con fuente añadida | [REPATHA 140 MG SOLUCION INYECTABLE EN PLUMA PRECARGADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1151016002/FT_1151016002.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

