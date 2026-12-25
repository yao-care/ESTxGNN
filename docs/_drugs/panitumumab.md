---
layout: default
title: Panitumumab
parent: Solo predicción del modelo (L5)
nav_order: 608
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
description: "Panitumumab: nueva indicación predicha, Osteoporosis inducida por fármacos (nivel de evidencia L5). Indicación original: Neoplasia maligna metastásica de colon (según la base de conocimiento…"
monitor_inn: "PANITUMUMAB"
predicted_indications: ["drug-induced osteoporosis", "severe nonproliferative diabetic retinopathy"]
---

# Panitumumab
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

## Panitumumab: De Neoplasia Maligna Metastásica de Colon a Osteoporosis Inducida por Fármacos
{: .text-alpha }

## Resumen en Una Frase

Panitumumab es un anticuerpo monoclonal dirigido contra el receptor del factor de crecimiento epidérmico (EGFR), utilizado originalmente para el tratamiento de la neoplasia maligna metastásica de colon.
El modelo TxGNN predice que podría ser efectivo para **osteoporosis inducida por fármacos**,
pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección; la predicción se basa únicamente en el modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Neoplasia maligna metastásica de colon (según la base de conocimiento TxGNN; los textos de indicación de las autorizaciones españolas no están disponibles) |
| Nueva Indicación Predicha | Osteoporosis inducida por fármacos |
| Puntaje de Predicción TxGNN | 0.9913 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 3; revocadas o suspendidas: 1) |
| Número de Autorizaciones | 3 (comercializadas: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Panitumumab (traducción no oficial): «El EGFR es una glucoproteína transmembrana que pertenece a una subfamilia de receptores tirosina-cinasa de tipo I, que incluye EGFR, HER2, HER3 y HER4. El EGFR se expresa de forma constitutiva en los tejidos epiteliales normales, incluidos la piel y el folículo piloso. […] El panitumumab se une específicamente al EGFR tanto en las células normales como en las tumorales, e inhibe de forma competitiva la unión de los ligandos del EGFR.» Texto original en inglés: "The EGFR is a transmembrane glycoprotein that is a member of a subfamily of type I receptor tyrosine kinases, including EGFR, HER2, HER3, and HER4. EGFR is constitutively expressed in normal epithelial tissues, including the skin and hair follicle. […] Panitumumab binds specifically to EGFR on both normal and tumor cells, and competitively inhibits the binding of ligands for EGFR." ([DailyMed: Vectibix (panitumumab) prescribing information, Amgen, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e0fa4bca-f245-4d92-ae29-b0c630a315c2), versión del 2026-06-23; consultado el 2026-11-19). Según la información conocida, panitumumab es un anticuerpo monoclonal anti-EGFR, su uso en cáncer colorrectal metastásico está establecido y, mecanísticamente, el bloqueo de EGFR podría influir en el metabolismo óseo.

La señalización de EGFR participa de forma plausible en la diferenciación de los osteoblastos y en la remodelación ósea, por lo que su bloqueo podría afectar teóricamente al hueso. Sin embargo, este vínculo es especulativo y podría apuntar hacia un perjuicio en lugar de un beneficio: la hipomagnesemia y la hipocalcemia son efectos adversos conocidos de panitumumab y podrían afectar negativamente al hueso.

No existe evidencia clínica directa ni indirecta que respalde este reposicionamiento. Además, la puntuación proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica ni un verdadero efecto terapéutico.

**Otra predicción de TxGNN (rango 2):** retinopatía diabética no proliferativa grave (puntaje 0.9905, nivel L5, Hold). El vínculo mecanístico es débil: la diana validada en esta enfermedad es VEGF, el perfil de toxicidad sistémica del anti-EGFR es conocido y no hay datos que respalden su uso intravítreo. Tampoco hay ensayos ni literatura.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 07423001 | VECTIBIX 20 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Amgen Europe B.V. | Comercializada |
| 07423003 | VECTIBIX 20 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Amgen Europe B.V. | Comercializada |
| 07423002 | VECTIBIX 20 mg/ml CONCENTRADO PARA SOLUCION PARA PERFUSION | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Amgen Europe B.V. | Revocada |

Se muestran las 3 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Titular: Amgen Europe B.V.

<!-- review:begin es-lic-20261105-panitumumab-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Titular: Amgen Europe B.V. Las tres autorizaciones son vigentes y de principio activo único." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-panitumumab-1 -->

<!-- review:begin es-lsmpc-20261225-panitumumab-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de VECTIBIX 20 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION (número de registro 07423001), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Vectibix está indicado para el tratamiento de pacientes adultos con carcinoma colorrectal metastásico (CCRm) con RAS no mutado (wild-type):
> - en primera línea en combinación con FOLFOX o FOLFIRI.
> - en segunda línea en combinación con FOLFIRI en pacientes que han recibido primera línea con quimioterapia basada en fluoropirimidinas (excepto irinotecán).
> - en monoterapia tras el fracaso de regímenes de quimioterapia que contengan fluoropirimidina, oxaliplatino e irinotecán.

Fuente: [VECTIBIX 20 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/07423001/FT_07423001.html), sección 4.1 Indicaciones terapéuticas; número de registro 07423001; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-panitumumab-1 -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Terapia dirigida (anticuerpo monoclonal anti-EGFR) |
| Riesgo de Mielosupresión | Bajo como agente único (no es un citotóxico convencional); puede aumentar al combinarse con quimioterapia |
| Clasificación de Emetogenicidad | Baja |
| Items de Monitoreo | Electrolitos (magnesio, calcio, potasio), piel y mucosas, reacciones a la perfusión; hemograma y función hepática y renal cuando se use con quimioterapia |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

## Consideraciones de Seguridad

- **Interacciones Farmacológicas** (27 interacciones registradas; se muestran las principales):
  - **Mayores:** amiodarona, trióxido de arsénico, bevacizumab, dofetilida, dronedarona, droperidol, ácido aminolevulínico, irinotecán (incluido el liposomal), levacetilmetadol.
  - **Moderadas:** inhibidores de la bomba de protones (rabeprazol, omeprazol, dexlansoprazol, esomeprazol, lansoprazol, pantoprazol), metoxaleno, ácido aminolevulínico tópico, disopiramida, idelalisib.
- Efectos adversos conocidos relevantes para esta predicción: hipomagnesemia e hipocalcemia.

Para el resto de la información de seguridad (advertencias y contraindicaciones), consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el puntaje del modelo (nivel L5), sin ensayos ni literatura. El vínculo mecanístico es especulativo y podría implicar daño óseo por alteraciones electrolíticas.

**Para avanzar se necesita:**
- Datos detallados del mecanismo de acción (MOA)
- Obtención y análisis del prospecto de la AEMPS (advertencias y contraindicaciones), requisito previo para cualquier evaluación de seguridad
- Estudios preclínicos que evalúen el efecto del bloqueo de EGFR sobre el metabolismo óseo
- Revisión de literatura sobre la relación entre anti-EGFR, hipomagnesemia/hipocalcemia y salud ósea
- Evaluación de la compatibilidad de vías de administración y de la similitud con la indicación original

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "Las tres autorizaciones son vigentes y de principio activo único" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Vectibix (panitumumab) prescribing information, Amgen, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e0fa4bca-f245-4d92-ae29-b0c630a315c2) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de VECTIBIX 20 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION | Sección con fuente añadida | [VECTIBIX 20 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/07423001/FT_07423001.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

