---
layout: default
title: Dobutamina
parent: Solo predicción del modelo (L5)
nav_order: 337
evidence_level: L5
indication_count: 10
drugbank_id: DB00841
monitor_inn: "Dobutamine"
predicted_indications: ["alopecia", "hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "diffuse alopecia areata", "open-angle glaucoma", "Raynaud disease", "primary hereditary glaucoma", "headache disorder", "hypertrichosis (disease)", "migraine disorder"]
last_modified_at: 2026-12-25
description: "Dobutamina: nueva indicación predicha, Alopecia (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 2 (comercializadas: 1)"
---

# Dobutamina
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

## Dobutamina: Alopecia
{: .text-alpha }

## Resumen en Una Frase

Dobutamina es un agente inotrópico agonista beta-1 adrenérgico administrado por perfusión intravenosa.
El modelo TxGNN predice que podría ser útil para **alopecia (alopecia)**, pero no hay ensayos clínicos ni estudios que evalúen directamente esta relación.
La única publicación recuperada trata de una intoxicación por minoxidil en un gato, no de dobutamina, por lo que la predicción se basa solo en el modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Alopecia |
| Puntaje de Predicción TxGNN | 0.9985 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 2; revocadas o suspendidas: 1) |
| Número de Autorizaciones | 2 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Dobutamina (traducción no oficial): «El clorhidrato de dobutamina es un agente inotrópico de acción directa cuya actividad principal resulta de la estimulación de los receptores beta del corazón, a la vez que produce efectos cronotrópicos, hipertensivos, arritmogénicos y vasodilatadores comparativamente leves. No provoca la liberación de norepinefrina endógena, como sí lo hace la dopamina.» Texto original en inglés: "Dobutamine hydrochloride is a direct-acting inotropic agent whose primary activity results from stimulation of the beta-receptors of the heart while producing comparatively mild chronotropic, hypertensive, arrhythmogenic, and vasodilative effects. It does not cause the release of endogenous norepinephrine, as does dopamine." ([DailyMed: Dobutamine Hydrochloride In Dextrose (dobutamine hydrochloride) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6b17b98b-e06d-42ed-925f-69aa2699dead), versión del 2023-09-08; consultado el 2026-12-21). Por conocimiento farmacológico general, la dobutamina estimula los receptores beta-1 adrenérgicos y aumenta la contractilidad cardiaca; no se le conoce actividad que estimule el folículo piloso.

No se identifica un vínculo mecanístico creíble con la alopecia. Es probable que el puntaje alto del modelo refleje la cercanía en la red de relaciones con el minoxidil (un vasodilatador con efecto sobre el crecimiento del cabello) y no una propiedad farmacológica de la dobutamina. Por ello, la predicción debe considerarse una hipótesis sin respaldo mecanístico ni clínico.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [41046802](https://pubmed.ncbi.nlm.nih.gov/41046802/) | 2025 | Reporte de caso (veterinario) | Journal of Veterinary Cardiology | Insuficiencia cardiaca por intoxicación con minoxidil en un gato; la dobutamina se usó solo para tratar la hipotensión. No aporta evidencia de eficacia de dobutamina en alopecia. |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 85914 | DOBUTAMINA HIKMA 12,5 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Hikma Farmaceutica (Portugal) S.A. | Comercializada |
| 61952 | DOBUTAMINA HOSPIRA 12,5 mg/ml CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Hospira Invicta S.A. | Revocada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-dobutamina-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de DOBUTAMINA HIKMA 12,5 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION EFG (número de registro 85914), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Dobutamina Hikma está indicada en adultos que requieren apoyo inotrópico en el tratamiento de insuficiencia cardíaca de bajo gasto normalmente asociada con infarto de miocardio, cirugía a corazón abierto, miocardiopatías, choque séptico y choque cardiogénico
> La dobutamina Hikma también se puede utilizar para la prueba de esfuerzo cardíaco como una alternativa al ejercicio en pacientes para quienes el ejercicio de rutina no se puede realizar satisfactoriamente.

Fuente: [DOBUTAMINA HIKMA 12,5 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/85914/FT_85914.html), sección 4.1 Indicaciones terapéuticas; número de registro 85914; ficha técnica actualizada: 2025-11-17; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-dobutamina-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el modelo (nivel L5): no hay ensayos clínicos, la única publicación no estudia dobutamina y no existe un mecanismo plausible que conecte un inotrópico intravenoso de acción corta con la alopecia.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (por ejemplo, desde DrugBank).
- Advertencias y contraindicaciones del prospecto de la AEMPS.
- Estudios preclínicos que muestren algún efecto de la dobutamina sobre el folículo piloso.
- Justificar la viabilidad de una vía de administración adecuada para una indicación capilar crónica, dado que el producto disponible es de perfusión intravenosa.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Dobutamine Hydrochloride In Dextrose (dobutamine hydrochloride) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6b17b98b-e06d-42ed-925f-69aa2699dead) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Dobutamine Hydrochloride In Dextrose (dobutamine hydrochloride) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6b17b98b-e06d-42ed-925f-69aa2699dead) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de DOBUTAMINA HIKMA 12,5 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | Sección con fuente añadida | [DOBUTAMINA HIKMA 12,5 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/85914/FT_85914.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

