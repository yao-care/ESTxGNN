---
layout: default
title: Isoprenalina
parent: Solo predicción del modelo (L5)
nav_order: 571
evidence_level: L5
indication_count: 10
drugbank_id: DB01064
monitor_inn: "Isoprenaline"
predicted_indications: ["nasal cavity disease", "headache disorder", "pharyngitis", "acute laryngopharyngitis", "trigeminal autonomic cephalalgia", "bronchial disease", "endobronchial leiomyoma", "allergic urticaria", "endobronchial lipoma", "bronchus adenoma"]
last_modified_at: 2026-12-22
description: "Isoprenalina: nueva indicación predicha, Enfermedad de la cavidad nasal (nasal cavity disease) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 3 (comercializadas: 2; autorizadas no comercializadas: 1)"
---

# Isoprenalina
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **10** 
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

## Isoprenalina: Enfermedad de la cavidad nasal (nasal cavity disease)
{: .text-alpha }

## Resumen en Una Frase

Isoprenalina es un agonista beta-adrenérgico no selectivo.
El modelo TxGNN predice que podría ser efectivo para **enfermedad de la cavidad nasal (nasal cavity disease)**,
pero **no hay ensayos clínicos** y solo **1 publicación** (un reporte de caso que no trata la enfermedad nasal), por lo que la predicción carece de respaldo clínico real.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Enfermedad de la cavidad nasal (nasal cavity disease) |
| Puntaje de Predicción TxGNN | 0.9995 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 3; autorizadas no comercializadas: 1) |
| Número de Autorizaciones | 3 (comercializadas: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Isoprenalina (traducción no oficial): «El isoproterenol es un agonista beta-adrenérgico no selectivo potente con muy baja afinidad por los receptores alfa‑adrenérgicos.» Texto original en inglés: "Isoproterenol is a potent nonselective beta-adrenergic agonist with very low affinity for alpha‑adrenergic receptors." ([DailyMed: isoproterenol hydrochloride prescribing information, KVK-Tech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=051acbc2-7bf8-4059-e063-6394a90a115b), versión del 2026-11-12; consultado el 2026-12-21). Según la información conocida, la isoprenalina es un agonista beta-1/beta-2 adrenérgico no selectivo.

La congestión y la vasoconstricción de la mucosa nasal dependen principalmente de efectos alfa-adrenérgicos, por lo que el vínculo con el agonismo beta es débil. La única publicación disponible describe una taquicardia ventricular perioperatoria con espasmo coronario tras empapar la cavidad nasal con epinefrina; no estudia la enfermedad nasal ni el uso terapéutico de la isoprenalina.

En consecuencia, el puntaje alto del modelo (0,9995) es una predicción sin datos clínicos que la sustenten, y no puede considerarse una señal de eficacia.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [14711196](https://pubmed.ncbi.nlm.nih.gov/14711196/) | 2003 | Reporte de caso | Japanese Heart Journal | Varón de 26 años con taquicardia ventricular perioperatoria y espasmo coronario tras intubación nasal con la cavidad nasal empapada en epinefrina 1:100.000. No aborda el tratamiento de enfermedad nasal. |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 89777 | LABRYCOR 0,2 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Macure Healthcare Limited | Comercializada |
| 47131 | ALEUDRINA 0,2 mg/ml SOLUCIÓN INYECTABLE | SOLUCIÓN INYECTABLE | Laboratorio Reig Jofre, S.A. | Comercializada |
| 91119 | ALEUDRINA 0,2 MG/ML CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Laboratorio Reig Jofre, S.A. | Autorizada, no comercializada |

Se muestran las 3 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existen ensayos clínicos ni estudios que analicen la enfermedad de la cavidad nasal con isoprenalina, y el mecanismo beta-adrenérgico no explica de forma plausible un beneficio nasal. El nivel de evidencia es L5 y la predicción se apoya solo en el modelo.

**Para avanzar se necesita:**
- Datos del mecanismo de acción y de la seguridad del prospecto (advertencias y contraindicaciones)
- Estudios preclínicos o clínicos que evalúen directamente la enfermedad de la cavidad nasal
- Evaluación de la compatibilidad de vía de administración con las formulaciones disponibles (perfusión e inyectable)

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: isoproterenol hydrochloride prescribing information, KVK-Tech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=051acbc2-7bf8-4059-e063-6394a90a115b) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: isoproterenol hydrochloride prescribing information, KVK-Tech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=051acbc2-7bf8-4059-e063-6394a90a115b) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

