---
layout: default
title: Etravirina
parent: Solo predicción del modelo (L5)
nav_order: 420
evidence_level: L5
indication_count: 8
drugbank_id: DB06414
monitor_inn: "Etravirine"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "fibroma of prostate", "Brenner tumor", "benign reproductive system neoplasm", "benign prostate phyllodes tumor", "obsolete familial combined hyperlipidemia"]
last_modified_at: 2026-12-22
description: "Etravirina: nueva indicación predicha, síndrome de inmunodeficiencia adquirida felina (feline acquired immunodeficiency syndrome) (nivel de evidencia L5)."
---

# Etravirina
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **8** 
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

## Etravirina: síndrome de inmunodeficiencia adquirida felina (feline acquired immunodeficiency syndrome)
{: .text-alpha }

## Resumen en Una Frase

Etravirina es un inhibidor no nucleosídico de la transcriptasa inversa (ITINN) del VIH-1.
El modelo TxGNN predice que podría ser efectivo para la **síndrome de inmunodeficiencia adquirida felina (feline acquired immunodeficiency syndrome)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; se trata solo de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | síndrome de inmunodeficiencia adquirida felina (feline acquired immunodeficiency syndrome) |
| Puntaje de Predicción TxGNN | 0.9998 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Español | Comercializado (autorizaciones comercializadas: 1 de 2; autorizadas no comercializadas: 1) |
| Número de Autorizaciones | 2 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## Por qué es Razonable esta Predicción

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Etravirina (traducción no oficial): «La etravirina es un fármaco antirretroviral. […] La etravirina es un INNTI del VIH-1. La etravirina se une directamente a la transcriptasa inversa (TI) y bloquea las actividades de ADN polimerasa dependientes de ARN y dependientes de ADN al provocar una alteración del sitio catalítico de la enzima. La etravirina no inhibe las ADN polimerasas humanas α, β y γ.» Texto original en inglés: "Etravirine is an antiretroviral drug. […] Etravirine is an NNRTI of HIV-1. Etravirine binds directly to reverse transcriptase (RT) and blocks the RNA-dependent and DNA-dependent DNA polymerase activities by causing a disruption of the enzyme's catalytic site. Etravirine does not inhibit the human DNA polymerases α, β, and γ." ([DailyMed: Intelence (etravirine) prescribing information, Janssen Products LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6a9cbc29-9f15-4b24-8d86-206b82887f3d), versión del 2023-08-15; consultado el 2026-12-21). Según la información conocida, etravirina es un ITINN que bloquea la transcriptasa inversa del VIH-1, una enzima esencial para la replicación del virus.

El virus de la inmunodeficiencia felina (VIF) es un lentivirus que también depende de una transcriptasa inversa, por lo que existe un fundamento mecanístico plausible para la predicción: un fármaco que inhibe la enzima de un lentivirus podría actuar sobre la de otro lentivirus emparentado.

Sin embargo, este vínculo es débil. Se sabe que la transcriptasa inversa del VIF es naturalmente poco sensible a muchos ITINN. La puntuación alta del modelo es solo una predicción y no está respaldada por ningún ensayo ni publicación en los datos compilados.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 08468002 | INTELENCE 200 MG COMPRIMIDOS | COMPRIMIDO | Janssen-Cilag International N.V | Comercializada |
| 08468001 | INTELENCE 100 MG COMPRIMIDOS | COMPRIMIDO | Janssen-Cilag International N.V | Autorizada, no comercializada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción no cuenta con ningún ensayo clínico ni publicación que estudie directamente la enfermedad, y el mecanismo es débil porque la transcriptasa inversa del VIF es naturalmente poco sensible a muchos ITINN. Además, se trata de una enfermedad animal, no de una indicación humana.

**Para avanzar se necesita:**
- Datos del mecanismo de acción del fármaco
- Estudios in vitro de actividad de etravirina frente a la transcriptasa inversa del VIF
- Información de seguridad del prospecto (advertencias y contraindicaciones)
- Evaluación de la pertinencia veterinaria de esta línea de investigación

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Intelence (etravirine) prescribing information, Janssen Products LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6a9cbc29-9f15-4b24-8d86-206b82887f3d) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Intelence (etravirine) prescribing information, Janssen Products LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6a9cbc29-9f15-4b24-8d86-206b82887f3d) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

