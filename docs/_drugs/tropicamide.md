---
layout: default
title: Tropicamide
parent: Solo predicción del modelo (L5)
nav_order: 831
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "Tropicamide"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)", "irritable bowel syndrome"]
description: "Tropicamide: nueva indicación predicha, Síndrome de la cola de caballo (cauda equina syndrome) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 2 (comercializadas: 2)"
---

# Tropicamide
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

## Tropicamide: Síndrome de la cola de caballo (cauda equina syndrome)
{: .text-alpha }

## Resumen en Una Frase

La tropicamida es un antimuscarínico oftálmico de acción corta, utilizado originalmente para producir cicloplejia y midriasis en exploraciones oculares.
El modelo TxGNN predice que podría ser efectivo para el **síndrome de la cola de caballo**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata únicamente de una predicción computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Síndrome de la cola de caballo (cauda equina syndrome) |
| Puntaje de Predicción TxGNN | 0.9953 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 2) |
| Número de Autorizaciones | 2 (comercializadas: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

La tropicamida es un antagonista muscarínico. Según los datos farmacológicos compilados, se une a los receptores M2, M3, M4 y M5 (la literatura de clase sugiere cierta preferencia por M4). Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Tropicamide (traducción no oficial): «Esta preparación anticolinérgica bloquea las respuestas del músculo esfínter del iris y del músculo ciliar a la estimulación colinérgica, lo que dilata la pupila (midriasis). La preparación más concentrada (1%) también paraliza la acomodación.» Texto original en inglés: "This anticholinergic preparation blocks the responses of the sphincter muscle of the iris and the ciliary muscle to cholinergic stimulation, dilating the pupil (mydriasis). The stronger preparation (1%) also paralyzes accommodation." ([DailyMed: Mydriacyl (tropicamide) prescribing information, Alcon Laboratories, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d4f4a2e-eb00-4c65-b3fa-baf5738d468d), versión del 2023-02-15; consultado el 2026-11-19).

En teoría, la actividad anticolinérgica podría reducir la hiperactividad del detrusor y los síntomas de disfunción vesical asociados al síndrome de la cola de caballo. Sin embargo, esta enfermedad es una urgencia quirúrgica causada por la compresión de raíces nerviosas, y un tratamiento anticolinérgico sintomático no abordaría la causa subyacente.

Además, la tropicamida se presenta como colirio con exposición sistémica mínima, por lo que no está establecida una vía de administración adecuada para este uso. La puntuación alta del modelo (0,9953) es solo una predicción computacional.

**Otras predicciones del modelo (todas con nivel L5 y decisión Hold):**

| Indicación predicha | Puntaje TxGNN | Comentario |
|------|------|------|
| Vejiga neurógena (término obsoleto) | 0,9913 | El antagonismo muscarínico es un mecanismo validado para la hiperactividad neurógena del detrusor (p. ej., oxibutinina, tolterodina). El término figura como obsoleto en la ontología y debería reasignarse a un concepto vigente (p. ej., hiperactividad neurógena del detrusor) antes de evaluarlo. |
| Síndrome del intestino irritable | 0,9912 | Existe un racional por efecto de clase (antiespasmódicos antimuscarínicos como hioscina o diciclomina), pero la formulación oftálmica y la corta duración de acción dificultan la traslación directa. |

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 88867 | MINIMS TROPICAMIDA 10 MG/ML COLIRIO EN SOLUCION EN ENVASE UNIDOSIS | COLIRIO EN SOLUCIÓN | Bausch + Lomb Ireland Limited | Comercializada |
| 57050 | COLIROFTA TROPICAMIDA 10 MG/ML COLIRIO EN SOLUCION | COLIRIO EN SOLUCIÓN | Alcon Healthcare S.A. | Comercializada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-tropicamide-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de MINIMS TROPICAMIDA 10 MG/ML COLIRIO EN SOLUCION EN ENVASE UNIDOSIS (número de registro 88867), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Este medicamento en forma de colirio está indicado como midriático y ciclopléjico tópico de corta duración, para facilitar exploraciones oftalmológicas (monoterapia y terapia combinada) y cirugías (terapia combinada).
> Minims Tropicamida está indicado para su uso en adultos (incluidos pacientes de edad avanzada), adolescentes y niños mayores de 6 años.

Fuente: [MINIMS TROPICAMIDA 10 MG/ML COLIRIO EN SOLUCION EN ENVASE UNIDOSIS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/88867/FT_88867.html), sección 4.1 Indicaciones terapéuticas; número de registro 88867; ficha técnica actualizada: 2024-01-15; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-tropicamide-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no proceden del prospecto):** hipertensión arterial, glaucoma de ángulo abierto, glaucoma de ángulo cerrado, hipertensión ocular, diabetes mellitus, cetoacidosis diabética, paro cardíaco súbito, enfermedad del sistema de conducción cardíaco, hipertiroidismo, enfermedad de Graves, tirotoxicosis, isquemia miocárdica y enfermedad coronaria.
- **Interacciones farmacológicas:** los datos compilados no muestran interacciones con otros fármacos, sino únicamente la unión a los receptores muscarínicos M2, M3, M4 y M5 (actividad farmacológica esperada).
- **Efectos adversos anticolinérgicos a considerar:** estreñimiento, boca seca y visión borrosa.

Las advertencias y contraindicaciones del prospecto de la AEMPS no estaban disponibles; consultar el prospecto para la información de seguridad completa.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el modelo (nivel L5), sin ensayos clínicos ni literatura. Además, la indicación principal (síndrome de la cola de caballo) es una urgencia quirúrgica que un tratamiento sintomático no resolvería, y el fármaco solo existe en forma de colirio.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de la AEMPS (advertencias, contraindicaciones e indicaciones aprobadas), requisito bloqueante para cualquier cribado de seguridad.
- Completar los datos del mecanismo de acción desde DrugBank.
- Remapear el término obsoleto "vejiga neurógena" a un concepto vigente y reevaluar esa predicción.
- Realizar una búsqueda sistemática de literatura y ensayos clínicos para las tres indicaciones predichas.
- Evaluar la viabilidad de una vía de administración sistémica o intravesical, dado que solo existe formulación oftálmica.
- Valorar si el síndrome del intestino irritable o la hiperactividad neurógena del detrusor son candidatas más plausibles que el síndrome de la cola de caballo.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Mydriacyl (tropicamide) prescribing information, Alcon Laboratories, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d4f4a2e-eb00-4c65-b3fa-baf5738d468d) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de MINIMS TROPICAMIDA 10 MG/ML COLIRIO EN SOLUCION EN ENVASE UNIDOSIS | Sección con fuente añadida | [MINIMS TROPICAMIDA 10 MG/ML COLIRIO EN SOLUCION EN ENVASE UNIDOSIS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/88867/FT_88867.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

