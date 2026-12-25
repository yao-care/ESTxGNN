---
layout: default
title: Pixantrone
parent: Solo predicción del modelo (L5)
nav_order: 647
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
description: "Pixantrone: nueva indicación predicha, Catarata diabética (nivel de evidencia L5). Indicación original: No disponible en la autorización de AEMPS (el texto de indicación est…"
monitor_inn: "pixantrone"
predicted_indications: ["diabetic cataract"]
drugbank_id: DB06193
---

# Pixantrone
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

## Pixantrona: De Linfoma No Hodgkin de Células B Agresivo a Catarata Diabética
{: .text-alpha }

## Resumen en Una Frase

Las cifras y el estado actuales de sus autorizaciones en España figuran en el Resumen rápido y en la tabla de Información de Mercado en España.
El modelo TxGNN predice que podría ser efectivo para **catarata diabética**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección; se trata únicamente de una predicción computacional.

<!-- review:begin es-lic-20261201s-pixantrone-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Este medicamento no está comercializado actualmente en España (solo constan autorizaciones canceladas)." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-pixantrone-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en la autorización de AEMPS (el texto de indicación está vacío); según el perfil farmacológico conocido, linfoma no Hodgkin de células B agresivo en recaída o refractario |
| Nueva Indicación Predicha | Catarata diabética |
| Puntaje de Predicción TxGNN | 0,9901 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | No comercializado (registros anulados: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 0) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Pixantrone es (traducción no oficial): «Agente de entrecruzamiento del ADN». Texto original en inglés: "DNA cross-linking agent" ([ChEMBL CHEMBL167731 (pixantrone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL167731), CC BY-SA 3.0; consultado el 2026-11-19). Según la información farmacológica conocida, pixantrona es una aza-antracenodiona que actúa como veneno de la topoisomerasa II e intercalante del ADN, con eficacia demostrada en el linfoma no Hodgkin de células B agresivo en recaída o refractario.

Con la información disponible, **no se identifica un vínculo mecanístico plausible** con la catarata diabética. La formación de catarata en la diabetes se debe principalmente a la activación de la vía de los polioles (aldosa reductasa, acumulación de sorbitol), al estrés oxidativo y a la glicación de proteínas del cristalino. Ninguno de estos procesos es una diana conocida de pixantrona.

Además, su farmacología citotóxica y dañina para el ADN, junto con sus riesgos (mielosupresión, cardiotoxicidad), hace que sea un candidato poco justificado para una enfermedad ocular crónica y no letal. El único respaldo es el puntaje alto de TxGNN, que es una predicción computacional y no evidencia clínica.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

---

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 112764001 | PIXUVRI 29 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION | POLVO PARA CONCENTRADO PARA SOLUCION INYECTABLE Y PARA PERFUSION | Les Laboratoires Servier | Revocada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

---

<!-- review:begin es-lsmpc-20261225-pixantrone-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de PIXUVRI 29 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION (número de registro 112764001), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Pixuvri está indicado como monoterapia para el tratamiento de pacientes adultos con linfomas no hodgkinianos (LNH) de linfocitos B agresivos, multirrecidivantes o resistentes al tratamiento. No se ha establecido el beneficio del tratamiento con pixantrona en pacientes cuando se utiliza como quimioterapia de quinta línea o más en pacientes refractarios al tratamiento anterior.

Fuente: [PIXUVRI 29 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/112764001/FT_112764001.html), sección 4.1 Indicaciones terapéuticas; número de registro 112764001; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-pixantrone-1 -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Citotóxico convencional (aza-antracenodiona, veneno de topoisomerasa II e intercalante del ADN) |
| Riesgo de Mielosupresión | Alto (mielosupresión descrita como riesgo del fármaco; consultar el prospecto para detalles) |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Hemograma completo con diferencial, función cardíaca (fracción de eyección ventricular izquierda), función hepática y renal |
| Protección en Manejo | Debe seguir las regulaciones de manejo de fármacos citotóxicos |

---

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La única base de esta predicción es un puntaje computacional alto (nivel de evidencia L5), sin ensayos clínicos, literatura ni vínculo mecanístico plausible. Además, el perfil de toxicidad de un citotóxico (mielosupresión, cardiotoxicidad) es desproporcionado para una afección ocular crónica y no letal.

**Para avanzar se necesita:**
- Obtener y revisar el prospecto de AEMPS (advertencias y contraindicaciones), lo cual es un requisito bloqueante para cualquier evaluación de seguridad
- Completar los datos del mecanismo de acción desde DrugBank
- Aportar evidencia preclínica que respalde un vínculo mecanístico con la catarata diabética (p. ej., modelos de cristalino o de vía de los polioles)
- Evaluar la viabilidad de una vía de administración compatible con el uso oftálmico, dado que la forma actual es perfusión intravenosa
- Reconsiderar la priorización frente a otras predicciones con mayor plausibilidad biológica

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL167731 (pixantrone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL167731) |
| 2026-12-01 | «no comercializado; solo canceladas» → remite a la tabla | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de PIXUVRI 29 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION | Sección con fuente añadida | [PIXUVRI 29 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/112764001/FT_112764001.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

