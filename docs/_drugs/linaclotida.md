---
layout: default
title: Linaclotida
parent: Solo predicción del modelo (L5)
nav_order: 629
evidence_level: L5
indication_count: 3
drugbank_id: DB08890
monitor_inn: "Linaclotide"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)", "insomnia (disease)"]
last_modified_at: 2026-12-25
description: "Linaclotida: nueva indicación predicha, Síndrome de la cauda equina (cauda equina syndrome) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 1 (comercializadas: 1)"
---

# Linaclotida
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

## Linaclotida: Síndrome de la cauda equina (cauda equina syndrome)
{: .text-alpha }

## Resumen en Una Frase

Linaclotida es un agonista de la guanilato ciclasa-C (GC-C) de acción local en el epitelio intestinal, con una absorción sistémica mínima.
El modelo TxGNN predice que podría ser efectivo para el **síndrome de la cauda equina (cauda equina syndrome)**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Síndrome de la cauda equina (cauda equina syndrome) |
| Puntaje de Predicción TxGNN | 0.9996 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Espana | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## Por qué es Razonable esta Predicción?

Linaclotida activa la guanilato ciclasa-C en el epitelio intestinal y eleva el GMPc intracelular y extracelular. Su absorción sistémica es mínima, por lo que su acción se limita prácticamente al intestino. Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Linaclotida (traducción no oficial): «La linaclotida está relacionada estructuralmente con la guanilina y la uroguanilina humanas y funciona como agonista de la guanilato ciclasa-C (GC-C). Tanto la linaclotida como su metabolito activo se unen a la GC-C y actúan localmente en la superficie luminal del epitelio intestinal.» Texto original en inglés: "Linaclotide is structurally related to human guanylin and uroguanylin and functions as a guanylate cyclase-C (GC-C) agonist. Both linaclotide and its active metabolite bind to GC-C and act locally on the luminal surface of the intestinal epithelium." ([DailyMed: Linzess (linaclotide) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d09771d-69da-4c9d-92b6-74374ffa130f), versión del 2026-10-10; consultado el 2026-12-21).

El síndrome de la cauda equina es una compresión mecánica de las raíces nerviosas lumbosacras. No se identificó un mecanismo directo que conecte la acción de linaclotida con esta fisiopatología. La puntuación alta probablemente refleja proximidad en la red de relaciones, por síntomas compartidos (disfunción intestinal y vesical, estreñimiento), y no una modificación de la enfermedad.

A lo sumo, linaclotida podría considerarse para el manejo sintomático del intestino neurógeno, lo cual no constituye un reposicionamiento para la enfermedad de base.

Otras predicciones de menor rango (vejiga neurógena obsoleta e insomnio) tampoco cuentan con evidencia ni con un vínculo mecanístico creíble, por lo que no se desarrollan aquí.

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

<!-- review:begin es-lsmpc-20261225-linaclotida-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de Constella 290 microgramos capsulas duras (número de registro 112801002), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Constella está indicado para el tratamiento sintomático del síndrome del intestino irritable con estreñimiento (SII-E) entre moderado y grave en adultos.

Fuente: [Constella 290 microgramos capsulas duras — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/112801002/FT_112801002.html), sección 4.1 Indicaciones terapéuticas; número de registro 112801002; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-linaclotida-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el modelo (nivel L5), sin ensayos ni literatura, y no existe un vínculo mecanístico plausible entre una acción intestinal local y la compresión de raíces nerviosas.

**Para avanzar se necesita:**
- Datos de mecanismo de acción y de advertencias/contraindicaciones del prospecto de la AEMPS
- Estudios preclínicos o clínicos que evalúen directamente el síndrome de la cauda equina
- Evaluación, en todo caso, del uso sintomático en intestino neurógeno como línea separada

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Linzess (linaclotide) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d09771d-69da-4c9d-92b6-74374ffa130f) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de Constella 290 microgramos capsulas duras | Sección con fuente añadida | [Constella 290 microgramos capsulas duras — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/112801002/FT_112801002.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

