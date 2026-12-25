---
layout: default
title: Moclobemida
parent: Solo predicción del modelo (L5)
nav_order: 718
evidence_level: L5
indication_count: 2
drugbank_id: DB01171
monitor_inn: "Moclobemide"
predicted_indications: ["agoraphobia", "benign paroxysmal torticollis of infancy"]
last_modified_at: 2026-12-25
description: "Moclobemida: nueva indicación predicha, Agorafobia (agoraphobia) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 2 (comercializadas: 2)"
---

# Moclobemida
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

## Moclobemida: Agorafobia (agoraphobia)
{: .text-alpha }

## Resumen en Una Frase

Moclobemida es un fármaco de una sola sustancia activa que se comercializa actualmente en España y que, por su clase, se conoce como inhibidor de la monoaminooxidasa A.
El modelo TxGNN predice que podría ser efectivo para **Agorafobia (agoraphobia)**, pero en los datos compilados para este informe hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección, por lo que por ahora es solo una hipótesis del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Agorafobia (agoraphobia) |
| Puntaje de Predicción TxGNN | 0.9943 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 2) |
| Número de Autorizaciones | 2 (comercializadas: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Moclobemida es (traducción no oficial): «Inhibidor de la monoaminooxidasa A». Texto original en inglés: "Monoamine oxidase A inhibitor" ([ChEMBL CHEMBL86304 (moclobemide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL86304), CC BY-SA 3.0; consultado el 2026-12-22). Por la clase farmacológica conocida, moclobemida actúa sobre la degradación de neurotransmisores monoaminérgicos (serotonina, noradrenalina y dopamina) mediante la inhibición reversible de la MAO-A. Esta información proviene de conocimiento general de la clase y no de los datos compilados.

La agorafobia es un trastorno de ansiedad en el que los sistemas monoaminérgicos se consideran relevantes. Por eso, mecanísticamente, un fármaco que modula estos sistemas podría ser aplicable. Se trata de un razonamiento plausible pero no verificado: el análisis de vínculo mecanístico y de similitud con la indicación original aún está pendiente.

El puntaje de 0,9943 es una salida del modelo TxGNN y no equivale a evidencia clínica. Para valorar la predicción hay que contrastarla con estudios reales, que hoy no figuran en los datos.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 59169 | MANERIX 150 COMPRIMIDOS RECUBIERTOS CON PELICULA. | COMPRIMIDO RECUBIERTO | Viatris Healthcare Limited | Comercializada |
| 60824 | MANERIX 300 COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO | Viatris Healthcare Limited | Comercializada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Las dos autorizaciones son de una sola sustancia activa y están vigentes.

<!-- review:begin es-lsmpc-20261225-moclobemida-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de MANERIX 300 COMPRIMIDOS RECUBIERTOS CON PELICULA (número de registro 60824), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento de la depresión mayor.

Fuente: [MANERIX 300 COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/60824/FT_60824.html), sección 4.1 Indicaciones terapéuticas; número de registro 60824; ficha técnica actualizada: 2025-06-12; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-moclobemida-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción no tiene respaldo en ensayos clínicos ni en literatura, por lo que el nivel de evidencia es L5. Tampoco hay datos de seguridad ni de mecanismo de acción que permitan evaluar el riesgo-beneficio.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de la AEMPS (advertencias y contraindicaciones), un vacío de datos bloqueante para el cribado de seguridad.
- Completar los datos del mecanismo de acción (por ejemplo, desde DrugBank) para analizar el vínculo mecanístico con la agorafobia.
- Buscar de forma sistemática ensayos clínicos y literatura sobre moclobemida en agorafobia y trastornos de ansiedad relacionados.
- Evaluar la compatibilidad de la vía de administración y la población diana si aparece evidencia directa.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de MANERIX 300 COMPRIMIDOS RECUBIERTOS CON PELICULA | Sección con fuente añadida | [MANERIX 300 COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/60824/FT_60824.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

