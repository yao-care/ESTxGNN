---
layout: default
title: Linaclotide
parent: Solo predicción del modelo (L5)
nav_order: 471
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "Linaclotide"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)", "insomnia (disease)"]
description: "Linaclotide: nueva indicación predicha, Síndrome de la cola de caballo (cauda equina syndrome) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 1 (comercializadas: 1)"
---

# Linaclotide
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **3** 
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

## Linaclotide: Síndrome de la cola de caballo (cauda equina syndrome)
{: .text-alpha }

## Resumen en Una Frase

Linaclotida es un agonista de la guanilato ciclasa-C, utilizado originalmente para el tratamiento del síndrome del intestino irritable (con estreñimiento) y el estreñimiento crónico.
El modelo TxGNN predice que podría ser efectivo para el **síndrome de la cola de caballo**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata únicamente de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Síndrome de la cola de caballo (cauda equina syndrome) |
| Puntaje de Predicción TxGNN | 0.9996 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Linaclotida es un agonista de la guanilato ciclasa-C (GC-C, gen GUCY2C) que actúa localmente sobre el epitelio intestinal y se absorbe de forma mínima a nivel sistémico. Los datos compilados para este informe no incluyen una descripción detallada del mecanismo de acción, pero la farmacología conocida indica que su uso clínico se centra en el estreñimiento crónico y el síndrome del intestino irritable con estreñimiento (SII-E).

El síndrome de la cola de caballo es un trastorno neurológico por compresión de las raíces nerviosas lumbosacras, que provoca disfunción intestinal y vesical, incluido el estreñimiento neurógeno. Teóricamente, linaclotida podría aliviar el síntoma intestinal (estreñimiento) secundario a esta condición, pero **no actuaría sobre la compresión nerviosa de fondo**.

No se identificó un vínculo mecanístico directo con la patología de la enfermedad. El puntaje tan alto (0.9996) es solo una predicción del modelo y probablemente refleja asociaciones a nivel de síntomas (estreñimiento, disfunción intestinal) y no un efecto modificador de la enfermedad. Por ello, esta predicción debe interpretarse como potencial uso sintomático.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 112801002 | Constella 290 microgramos capsulas duras | CÁPSULA DURA | Abbvie Deutschland Gmbh & Co. Kg | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-linaclotide-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de Constella 290 microgramos capsulas duras (número de registro 112801002), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Constella está indicado para el tratamiento sintomático del síndrome del intestino irritable con estreñimiento (SII-E) entre moderado y grave en adultos.

Fuente: [Constella 290 microgramos capsulas duras — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/112801002/FT_112801002.html), sección 4.1 Indicaciones terapéuticas; número de registro 112801002; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-linaclotide-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: la consulta se completó y solo se registró una interacción de tipo farmacológico (no una interacción con otro medicamento): la unión de linaclotida con su diana, la guanilato ciclasa-C (GUCY2C), que corresponde a su mecanismo de acción. No se identificaron interacciones con otros fármacos con nivel de gravedad asignado.

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo (nivel L5), sin ensayos clínicos ni literatura, y no existe un vínculo mecanístico directo con la patología de la enfermedad. El beneficio plausible se limitaría al alivio sintomático del estreñimiento neurógeno.

**Para avanzar se necesita:**
- Obtener y revisar el prospecto de la AEMPS (advertencias, contraindicaciones e indicaciones autorizadas)
- Completar los datos del mecanismo de acción desde DrugBank
- Buscar evidencia clínica o preclínica en estreñimiento neurógeno o disfunción intestinal por lesión de la cola de caballo
- Definir si el objetivo sería únicamente sintomático (manejo del intestino neurógeno) y evaluar su relevancia clínica
- Evaluar la compatibilidad de la vía de administración (oral) con el escenario clínico propuesto

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de Constella 290 microgramos capsulas duras | Sección con fuente añadida | [Constella 290 microgramos capsulas duras — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/112801002/FT_112801002.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

