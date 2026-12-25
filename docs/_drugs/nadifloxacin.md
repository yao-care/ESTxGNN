---
layout: default
title: Nadifloxacin
parent: Solo predicción del modelo (L5)
nav_order: 548
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
description: "Nadifloxacin: nueva indicación predicha, Malaria (nivel de evidencia L5). Indicación original: Acné (según la base de conocimiento del modelo"
monitor_inn: "nadifloxacin"
predicted_indications: ["malaria"]
---

# Nadifloxacin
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

## Nadifloxacino: De Acné a Malaria
{: .text-alpha }

## Resumen en Una Frase

Nadifloxacino es una fluoroquinolona de uso tópico; en los datos de CIMA (AEMPS) consta en crema al 1% y se utilizó originalmente para el tratamiento del acné.
El modelo TxGNN predice que podría ser efectivo para **malaria**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: la predicción se basa únicamente en el modelo.

<!-- review:begin es-lic-20261201s-nadifloxacin-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Nadifloxacino es una fluoroquinolona de uso tópico, comercializada en España en crema al 1% y utilizada originalmente para el tratamiento del acné." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-nadifloxacin-1 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Acné (según la base de conocimiento del modelo; el texto de indicación de la autorización de AEMPS no está disponible) |
| Nueva Indicación Predicha | Malaria |
| Puntaje de Predicción TxGNN | 0.9916 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Actualmente no se dispone de datos detallados sobre el mecanismo de acción registrado para este fármaco. Según la información conocida, nadifloxacino es una fluoroquinolona tópica que inhibe la ADN girasa y la topoisomerasa IV bacterianas, y su uso en acné está relacionado con su actividad antibacteriana sobre la piel.

Un vínculo mecanístico plausible, pero no verificado, es que los parásitos *Plasmodium* poseen una ADN girasa localizada en el apicoplasto, que es una diana conocida de fluoroquinolonas como el ciprofloxacino en estudios preclínicos antipalúdicos. Esto sugeriría una posible actividad teórica frente al parásito.

Sin embargo, nadifloxacino está formulado para uso tópico en acné, por lo que la exposición sistémica probablemente sea demasiado baja para alcanzar concentraciones antipalúdicas. Ningún dato compilado para este informe respalda esta hipótesis, que sigue siendo especulativa. La relación entre la indicación original (infección/inflamación cutánea) y la malaria (infección parasitaria sistémica) es, además, distante.

<!-- review:begin es-lic-20261201s-nadifloxacin-2 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Sin embargo, nadifloxacino está formulado y comercializado para uso tópico en acné, por lo que la exposición sistémica probablemente sea demasiado baja para alcanzar concentraciones antipalúdicas." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-nadifloxacin-2 -->

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 64291 | NADIXA 1% CREMA | CREMA | Ferrer Internacional S.A. | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-nadifloxacin-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de NADIXA 1% CREMA (número de registro 64291), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento tópico de las formas inflamatorias leves o moderadas del acné vulgaris (acné papulopustular, grado I-II).

Fuente: [NADIXA 1% CREMA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/64291/FT_64291.html), sección 4.1 Indicaciones terapéuticas; número de registro 64291; ficha técnica actualizada: 2024-11-11; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-nadifloxacin-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad. No se encontraron interacciones farmacológicas registradas en los datos compilados.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en un puntaje alto del modelo (nivel L5), sin ensayos clínicos ni literatura. Además, la vía tópica del producto autorizado probablemente no permita alcanzar concentraciones sistémicas antipalúdicas.

**Para avanzar se necesita:**
- Obtener y revisar el prospecto de AEMPS (advertencias y contraindicaciones), actualmente sin datos y que bloquea el cribado de seguridad
- Completar los datos del mecanismo de acción desde DrugBank
- Estudios preclínicos in vitro de actividad de nadifloxacino frente a *Plasmodium* (p. ej., inhibición de la girasa del apicoplasto)
- Evaluar la viabilidad de exposición sistémica y la compatibilidad de vías de administración (hoy pendiente)

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | «comercializada en crema» → consta en CIMA en crema | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-01 | «formulado y comercializado» → formulado | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de NADIXA 1% CREMA | Sección con fuente añadida | [NADIXA 1% CREMA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/64291/FT_64291.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

