---
layout: default
title: Fostamatinib
parent: Solo predicción del modelo (L5)
nav_order: 361
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
description: "Fostamatinib: nueva indicación predicha, Trombocitopenia autosómica con plaquetas normales (nivel de evidencia L5). Indicación original: Trombocitopenia por destrucción inmune"
monitor_inn: "FOSTAMATINIB"
predicted_indications: ["autosomal thrombocytopenia with normal platelets", "non-syndromic esophageal malformation"]
---

# Fostamatinib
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

## Fostamatinib: De Trombocitopenia por Destrucción Inmune a Trombocitopenia Autosómica con Plaquetas Normales
{: .text-alpha }

## Resumen en Una Frase

Fostamatinib es un inhibidor de la tirosina quinasa SYK, originalmente utilizado para el tratamiento de la trombocitopenia por destrucción inmune.
El modelo TxGNN predice que podría ser efectivo para **trombocitopenia autosómica con plaquetas normales**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata únicamente de una predicción computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Trombocitopenia por destrucción inmune |
| Nueva Indicación Predicha | Trombocitopenia autosómica con plaquetas normales |
| Puntaje de Predicción TxGNN | 0.9945 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 2) |
| Número de Autorizaciones | 2 (comercializadas: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Fostamatinib (traducción no oficial): «El fostamatinib es un inhibidor de la tirosina cinasa con actividad demostrada contra la tirosina cinasa esplénica (SYK). El metabolito principal del fostamatinib, R406, inhibe la transducción de señales de los receptores Fc activadores y del receptor de células B.» Texto original en inglés: "Fostamatinib is a tyrosine kinase inhibitor with demonstrated activity against spleen tyrosine kinase (SYK). The major metabolite of fostamatinib, R406, inhibits signal transduction of Fc-activating receptors and B-cell receptor." ([DailyMed: Tavalisse (fostamatinib) prescribing information, Rigel Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=21149cc3-049b-43e2-b141-c9499160556c), versión del 2025-11-05; consultado el 2026-11-19). Según la información conocida, fostamatinib es un inhibidor de SYK cuyo metabolito activo (R406) reduce la destrucción de plaquetas mediada por anticuerpos en los macrófagos, lo que explica su eficacia en la trombocitopenia inmune.

La nueva indicación predicha es una trombocitopenia hereditaria (autosómica), cuyo origen no es la destrucción inmune de plaquetas. Por ello, el vínculo mecanístico es débil. El puntaje elevado del modelo (0.9945) probablemente refleja la cercanía en la red de conocimiento con el fenotipo de trombocitopenia, más que un mecanismo patogénico compartido.

En conclusión, la predicción debe considerarse con cautela: no hay estudios que respalden un vínculo real y la similitud entre ambas indicaciones está pendiente de evaluar.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1191405002 | TAVLESSE 150 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Instituto Grifols S.A. | Comercializada |
| 1191405001 | TAVLESSE 100 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Instituto Grifols S.A. | Comercializada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Las autorizaciones de la tabla son de Instituto Grifols S.A. y de principio activo único.

<!-- review:begin es-lic-20261201s-fostamatinib-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Ambas autorizaciones son de Instituto Grifols S.A., vigentes y de principio activo único." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-fostamatinib-1 -->

<!-- review:begin es-lsmpc-20261225-fostamatinib-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TAVLESSE 100 MG COMPRIMIDOS RECUBIERTOS CON PELICULA (número de registro 1191405001), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> TAVLESSE está indicado para el tratamiento de la trombocitopenia inmunitaria (TPI) crónica en pacientes adultos que son resistentes a otros tratamientos (ver sección 5.1).

Fuente: [TAVLESSE 100 MG COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1191405001/FT_1191405001.html), sección 4.1 Indicaciones terapéuticas; número de registro 1191405001; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-fostamatinib-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 100 interacciones en total. Entre las principales:
  - **Mayor**: claritromicina.
  - **Moderadas**: inhibidores de la bomba de protones y antiácidos (rabeprazol, omeprazol, dexlansoprazol, cimetidina), corticoides (hidrocortisona, betametasona, budesonida, triamcinolona, dexametasona), aprepitant, alosetrón, alvimopán, dolasetrón, dronabinol, eliglustat, empagliflozina, loperamida, pioglitazona y morfina.

Para advertencias y contraindicaciones, consultar el prospecto. Para el uso en una condición del desarrollo o hereditaria, el análisis previo señala posibles preocupaciones como hipertensión, hepatotoxicidad y toxicidad embrio-fetal.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo (nivel L5), sin ensayos ni literatura, y el mecanismo de acción de fostamatinib (frenar la destrucción inmune de plaquetas) no se corresponde con una trombocitopenia hereditaria. No hay base suficiente para avanzar.

**Para avanzar se necesita:**
- Datos detallados del mecanismo de acción (MOA), por ejemplo desde DrugBank
- Revisión de advertencias y contraindicaciones del prospecto de AEMPS
- Evidencia preclínica o clínica que vincule la inhibición de SYK con la trombocitopenia autosómica
- Evaluación del perfil de seguridad (hipertensión, hepatotoxicidad, toxicidad embrio-fetal) en la población objetivo
- Análisis de similitud con la indicación original y de compatibilidad de vía de administración

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Tavalisse (fostamatinib) prescribing information, Rigel Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=21149cc3-049b-43e2-b141-c9499160556c) |
| 2026-12-01 | «ambas vigentes» → sin estado | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TAVLESSE 100 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | Sección con fuente añadida | [TAVLESSE 100 MG COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1191405001/FT_1191405001.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

