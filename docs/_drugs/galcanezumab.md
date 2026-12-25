---
layout: default
title: Galcanezumab
parent: Solo predicción del modelo (L5)
nav_order: 369
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "GALCANEZUMAB"
predicted_indications: ["heparin cofactor 2 deficiency", "antithrombin deficiency type 2", "factor 5 excess with spontaneous thrombosis"]
description: "Galcanezumab: nueva indicación predicha, Deficiencia de cofactor II de la heparina (heparin cofactor 2 deficiency) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 2 (comercializadas: 1; autorizadas no comercializadas: 1)"
---

# Galcanezumab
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

## Galcanezumab: Deficiencia de cofactor II de la heparina (heparin cofactor 2 deficiency)
{: .text-alpha }

## Resumen en Una Frase

Galcanezumab es un anticuerpo monoclonal que neutraliza el péptido relacionado con el gen de la calcitonina (CGRP), originalmente utilizado para el tratamiento de la migraña.
El modelo TxGNN predice que podría ser efectivo para la **deficiencia de cofactor II de la heparina**, pero **no existen ensayos clínicos ni publicaciones** que respalden esta dirección: se trata únicamente de una predicción computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Deficiencia de cofactor II de la heparina (heparin cofactor 2 deficiency) |
| Puntaje de Predicción TxGNN | 0.9950 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 2; autorizadas no comercializadas: 1) |
| Número de Autorizaciones | 2 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Galcanezumab (traducción no oficial): «El galcanezumab-gnlm es un anticuerpo monoclonal humanizado que se une al ligando del péptido relacionado con el gen de la calcitonina (CGRP) y bloquea su unión al receptor.» Texto original en inglés: "Galcanezumab-gnlm is a humanized monoclonal antibody that binds to calcitonin gene-related peptide (CGRP) ligand and blocks its binding to the receptor." ([DailyMed: Emgality (galcanezumab-gnlm) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=33a147be-233a-40e8-a55e-e40936e28db0), versión del 2026-06-05; consultado el 2026-11-19). Según la información conocida, galcanezumab es un anticuerpo monoclonal que neutraliza el CGRP y actúa sobre la vía trigeminovascular, lo que explica su eficacia en la migraña.

**La predicción no resulta biológicamente razonable.** La deficiencia de cofactor II de la heparina es una trombofilia causada por una menor inhibición de la trombina (vía SERPIND1) y no involucra la señalización del CGRP. No se ha identificado ningún vínculo mecanístico creíble entre ambas condiciones.

El puntaje alto (0,995) parece ser un artefacto del modelo TxGNN (aprendizaje profundo), probablemente por proximidad en la red a procesos vasculares o de coagulación. Además, las otras dos predicciones principales (deficiencia de antitrombina tipo 2, con 0,9941, y exceso de factor 5 con trombosis espontánea, con 0,9941) son también trombofilias con puntajes casi idénticos. Esto sugiere un artefacto común del modelo y no señales independientes.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1181330001 | EMGALITY 120 MG SOLUCION INYECTABLE EN PLUMA PRECARGADA | SOLUCIÓN INYECTABLE | Eli Lilly Nederland B.V. | Comercializada |
| 1181330003 | EMGALITY 120 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA | SOLUCIÓN INYECTABLE | Eli Lilly Nederland B.V. | Autorizada, no comercializada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-galcanezumab-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de EMGALITY 120 MG SOLUCION INYECTABLE EN PLUMA PRECARGADA (número de registro 1181330001), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Emgality está indicado para la profilaxis de la migraña en adultos con al menos 4 días de migraña al mes.

Fuente: [EMGALITY 120 MG SOLUCION INYECTABLE EN PLUMA PRECARGADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1181330001/FT_1181330001.html), sección 4.1 Indicaciones terapéuticas; número de registro 1181330001; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-galcanezumab-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el puntaje del modelo (nivel L5), sin ensayos clínicos ni literatura, y no existe un vínculo mecanístico creíble entre el bloqueo del CGRP y las trombofilias hereditarias. Los tres candidatos predichos presentan el mismo patrón, lo que apunta a un artefacto del modelo TxGNN (aprendizaje profundo).

**Para avanzar se necesita:**
- Datos detallados del mecanismo de acción (MOA) del fármaco
- Advertencias y contraindicaciones del prospecto de AEMPS, necesarias para cualquier evaluación de seguridad
- Un fundamento biológico plausible que relacione la vía del CGRP con la inhibición de la trombina
- Estudios preclínicos o de mecanismo que justifiquen reconsiderar la hipótesis
- Valorar la posible consideración de la seguridad vascular y trombótica de los inhibidores del CGRP en estos pacientes antes de cualquier uso

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Emgality (galcanezumab-gnlm) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=33a147be-233a-40e8-a55e-e40936e28db0) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de EMGALITY 120 MG SOLUCION INYECTABLE EN PLUMA PRECARGADA | Sección con fuente añadida | [EMGALITY 120 MG SOLUCION INYECTABLE EN PLUMA PRECARGADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1181330001/FT_1181330001.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

