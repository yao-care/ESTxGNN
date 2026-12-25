---
layout: default
title: Tropicamida
parent: Solo predicción del modelo (L5)
nav_order: 1101
evidence_level: L5
indication_count: 3
drugbank_id: DB00809
monitor_inn: "Tropicamide"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)", "irritable bowel syndrome"]
last_modified_at: 2026-12-25
description: "Tropicamida: nueva indicación predicha, síndrome de la cola de caballo (cauda equina syndrome) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 2 (comercializadas: 2)"
---

# Tropicamida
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

## Tropicamida: síndrome de la cola de caballo (cauda equina syndrome)
{: .text-alpha }

## Resumen en Una Frase

Tropicamida es un antagonista de los receptores muscarínicos que en España se comercializa únicamente como colirio en solución.
El modelo TxGNN predice que podría ser útil para el **síndrome de la cola de caballo (cauda equina syndrome)**,
pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección, por lo que se trata de una predicción puramente computacional.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | síndrome de la cola de caballo (cauda equina syndrome) |
| Puntaje de Predicción TxGNN | 0.9953 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 2) |
| Número de Autorizaciones | 2 (comercializadas: 2) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Tropicamida (traducción no oficial): «Esta preparación anticolinérgica bloquea las respuestas del músculo esfínter del iris y del músculo ciliar a la estimulación colinérgica, lo que dilata la pupila (midriasis). La preparación más concentrada (1%) también paraliza la acomodación.» Texto original en inglés: "This anticholinergic preparation blocks the responses of the sphincter muscle of the iris and the ciliary muscle to cholinergic stimulation, dilating the pupil (mydriasis). The stronger preparation (1%) also paralyzes accommodation." ([DailyMed: Mydriacyl (tropicamide) prescribing information, Alcon Laboratories, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d4f4a2e-eb00-4c65-b3fa-baf5738d468d), versión del 2023-02-15; consultado el 2026-12-21). Según la información conocida, tropicamida pertenece a la clase de los antimuscarínicos (principalmente con actividad sobre el receptor M4 y otros subtipos muscarínicos) y solo existe en forma de colirio.

La posible relación con el síndrome de la cola de caballo sería indirecta. Esta enfermedad suele causar disfunción neurogénica de la vejiga y del intestino, y los fármacos anticolinérgicos actúan sobre la contracción del músculo liso en esos órganos. Por eso, a nivel de clase farmacológica, la predicción tiene cierta plausibilidad biológica, pero solo para el control de síntomas.

Esa plausibilidad tiene límites claros. El síndrome de la cola de caballo es una urgencia quirúrgica causada por la compresión de las raíces nerviosas, y un anticolinérgico oftálmico de uso tópico no tiene un papel plausible en modificar la enfermedad. No existe una formulación sistémica y no hay datos de biodisponibilidad sistémica ni de dosificación. El puntaje alto del modelo es solo una señal computacional y no sustituye a la evidencia clínica.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

---

## Información de Mercado en España

El estado de mercado es **comercializado**, con dos autorizaciones vigentes de producto de un solo principio activo.

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 88867 | MINIMS TROPICAMIDA 10 MG/ML COLIRIO EN SOLUCION EN ENVASE UNIDOSIS | COLIRIO EN SOLUCIÓN | Bausch + Lomb Ireland Limited | Comercializada |
| 57050 | COLIROFTA TROPICAMIDA 10 MG/ML COLIRIO EN SOLUCION | COLIRIO EN SOLUCIÓN | Alcon Healthcare S.A. | Comercializada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

---

<!-- review:begin es-lsmpc-20261225-tropicamida-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de MINIMS TROPICAMIDA 10 MG/ML COLIRIO EN SOLUCION EN ENVASE UNIDOSIS (número de registro 88867), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Este medicamento en forma de colirio está indicado como midriático y ciclopléjico tópico de corta duración, para facilitar exploraciones oftalmológicas (monoterapia y terapia combinada) y cirugías (terapia combinada).
> Minims Tropicamida está indicado para su uso en adultos (incluidos pacientes de edad avanzada), adolescentes y niños mayores de 6 años.

Fuente: [MINIMS TROPICAMIDA 10 MG/ML COLIRIO EN SOLUCION EN ENVASE UNIDOSIS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/88867/FT_88867.html), sección 4.1 Indicaciones terapéuticas; número de registro 88867; ficha técnica actualizada: 2024-01-15; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-tropicamida-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción no cuenta con ensayos clínicos ni publicaciones que estudien directamente esta enfermedad (nivel L5). Además, solo existe una formulación oftálmica tópica, y la enfermedad es una urgencia quirúrgica en la que un antimuscarínico solo podría aliviar síntomas. Existen alternativas antimuscarínicas mejor caracterizadas y dirigidas a la vejiga.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto oficial (advertencias y contraindicaciones), ya que hoy no hay datos de seguridad disponibles.
- Completar los datos del mecanismo de acción y la afinidad por subtipos muscarínicos.
- Disponer de estudios preclínicos o clínicos que evalúen directamente el síndrome de la cola de caballo o sus síntomas urinarios e intestinales.
- Evaluar si sería viable una vía de administración sistémica y cuál sería su perfil de seguridad.
- Comparar con los antimuscarínicos ya establecidos para los síntomas vesicales e intestinales. Las otras predicciones del modelo, la vejiga neurogénica (obsolete neurogenic bladder, 0,9913) y el síndrome del intestino irritable (irritable bowel syndrome, 0,9912), comparten la misma limitación de evidencia.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Mydriacyl (tropicamide) prescribing information, Alcon Laboratories, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d4f4a2e-eb00-4c65-b3fa-baf5738d468d) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Mydriacyl (tropicamide) prescribing information, Alcon Laboratories, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d4f4a2e-eb00-4c65-b3fa-baf5738d468d) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de MINIMS TROPICAMIDA 10 MG/ML COLIRIO EN SOLUCION EN ENVASE UNIDOSIS | Sección con fuente añadida | [MINIMS TROPICAMIDA 10 MG/ML COLIRIO EN SOLUCION EN ENVASE UNIDOSIS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/88867/FT_88867.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

