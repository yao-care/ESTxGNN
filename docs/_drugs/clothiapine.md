---
layout: default
title: Clothiapine
parent: Solo predicción del modelo (L5)
nav_order: 201
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
description: "Clothiapine: nueva indicación predicha, Insomnio (nivel de evidencia L5). Indicación original: No disponible en los datos compilados (el texto de indicación de la a…"
monitor_inn: "clothiapine"
predicted_indications: ["insomnia (disease)"]
drugbank_id: DB13256
---

# Clothiapine
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **1** 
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

## Clotiapina: De Indicación Original No Registrada a Insomnio
{: .text-alpha }

## Resumen en Una Frase

Clotiapina (clothiapine) es un antipsicótico tricíclico de la familia de las dibenzotiazepinas, que consta en los datos de CIMA (AEMPS) como ETUMINA 40 mg comprimidos; la ficha de autorización consultada no incluye el texto de la indicación original.
El modelo TxGNN predice que podría ser efectivo para **insomnio**, con un puntaje muy alto (0.9984).
Actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección, por lo que se trata únicamente de una predicción del modelo.

<!-- review:begin es-lic-20261201s-clothiapine-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Clotiapina (clothiapine) es un antipsicótico tricíclico de la familia de las dibenzotiazepinas, comercializado en España como ETUMINA 40 mg comprimidos; la ficha de autorización consultada no incluye el texto de la indicación original." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-clothiapine-1 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los datos compilados (el texto de indicación de la autorización está vacío) |
| Nueva Indicación Predicha | Insomnio |
| Puntaje de Predicción TxGNN | 0.9984 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Actualmente no se dispone de datos detallados sobre el mecanismo de acción. Según la información conocida, la clotiapina es un antipsicótico tricíclico de tipo dibenzotiazepina, estructuralmente relacionado con la quetiapina. No se dispone de una indicación original verificada en los datos compilados, por lo que no es posible establecer de forma documentada la relación entre ésta y el insomnio.

Una hipótesis plausible es que el efecto sedante asociado al antagonismo de los receptores de histamina H1 y de serotonina 5-HT2A, y posiblemente al bloqueo alfa-1 adrenérgico, podría mejorar el sueño. Esta es una inferencia basada en la clase y la estructura del fármaco, no en los datos aportados, y no ha sido verificada para la clotiapina.

El puntaje del modelo es el único respaldo de esta predicción y, por sí solo, no demuestra eficacia ni seguridad.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 46584 | ETUMINA 40 MG COMPRIMIDOS | COMPRIMIDO | Laboratoires Juvise Pharmaceuticals | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-clothiapine-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ETUMINA 40 MG COMPRIMIDOS (número de registro 46584), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Etumina está indicado para el tratamiento agudo o crónico de la esquizofrenia y de otros trastornos psicóticos.

Fuente: [ETUMINA 40 MG COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/46584/FT_46584.html), sección 4.1 Indicaciones terapéuticas; número de registro 46584; ficha técnica actualizada: 2020-11-11; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-clothiapine-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad. No se identificaron interacciones farmacológicas registradas ni contraindicaciones adicionales en los datos compilados para este informe.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el puntaje del modelo (nivel L5), sin ensayos clínicos ni literatura, y sin datos de mecanismo de acción ni de seguridad del prospecto. No hay base suficiente para avanzar.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de la AEMPS (advertencias y contraindicaciones), requisito previo para cualquier cribado de seguridad.
- Confirmar la indicación aprobada de ETUMINA 40 mg.
- Completar los datos del mecanismo de acción (por ejemplo, desde DrugBank) y verificar la hipótesis de antagonismo H1/5-HT2A/alfa-1.
- Revisar la literatura y los registros de ensayos sobre clotiapina en insomnio.
- Evaluar la compatibilidad de vía de administración y la similitud con la indicación original.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | «comercializado como ETUMINA» → consta en CIMA como ETUMINA | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ETUMINA 40 MG COMPRIMIDOS | Sección con fuente añadida | [ETUMINA 40 MG COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/46584/FT_46584.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

