---
layout: default
title: Darolutamida
parent: Solo predicción del modelo (L5)
nav_order: 292
evidence_level: L5
indication_count: 3
drugbank_id: DB12941
monitor_inn: "Darolutamide"
predicted_indications: ["homozygous familial hypercholesterolemia", "multiple endocrine neoplasia", "HIV infectious disease"]
last_modified_at: 2026-12-25
description: "Darolutamida: nueva indicación predicha, Hipercolesterolemia familiar homocigota (homozygous familial hypercholesterolemia) (nivel de evidencia L5)."
---

# Darolutamida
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

## Darolutamida: Hipercolesterolemia familiar homocigota (homozygous familial hypercholesterolemia)
{: .text-alpha }

## Resumen en Una Frase

Darolutamida es un antagonista no esteroideo del receptor de andrógenos. El modelo TxGNN predice que podría ser útil para la **hipercolesterolemia familiar homocigota (homozygous familial hypercholesterolemia)**, pero actualmente no hay ensayos clínicos ni publicaciones que respalden esta dirección; se trata solo de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Hipercolesterolemia familiar homocigota (homozygous familial hypercholesterolemia) |
| Puntaje de Predicción TxGNN | 0.9911 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Darolutamida (traducción no oficial): «La darolutamida es un inhibidor del receptor de andrógenos (AR). La darolutamida inhibe de forma competitiva la unión de los andrógenos, la translocación nuclear del AR y la transcripción mediada por el AR. Un metabolito principal, la cetodarolutamida, mostró una actividad in vitro similar a la de la darolutamida.» Texto original en inglés: "Darolutamide is an androgen receptor (AR) inhibitor. Darolutamide competitively inhibits androgen binding, AR nuclear translocation, and AR-mediated transcription. A major metabolite, ketodarolutamide, exhibited similar in vitro activity to darolutamide." ([DailyMed: Nubeqa (darolutamide) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1a7cb212-56e4-4b9d-a73d-bfee7fe4735e), versión del 2026-09-28; consultado el 2026-12-21). Por lo que se conoce, darolutamida bloquea la señalización del receptor de andrógenos, un mecanismo relevante en el cáncer de próstata.

La hipercolesterolemia familiar homocigota se debe a defectos en la vía del receptor de LDL (genes LDLR, APOB, PCSK9, LDLRAP1). No se identificó un vínculo mecanístico creíble: el bloqueo androgénico no corrige el aclaramiento de LDL y, en general, la privación androgénica se asocia más bien con cambios lipídicos adversos.

Debe interpretarse con mucha cautela.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1201432001 | NUBEQA 300 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Bayer Ag | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-darolutamida-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de NUBEQA 300 MG COMPRIMIDOS RECUBIERTOS CON PELICULA (número de registro 1201432001), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> NUBEQA está indicado para el tratamiento de hombres adultos con
> - cáncer de próstata resistente a la castración no metastásico (CPRCnm) con alto riesgo de desarrollar cáncer con enfermedad metastásica (ver sección 5.1).

Fuente: [NUBEQA 300 MG COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1201432001/FT_1201432001.html), sección 4.1 Indicaciones terapéuticas; número de registro 1201432001; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-darolutamida-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción carece de ensayos clínicos, de literatura y de un vínculo mecanístico plausible; el nivel de evidencia es L5 (solo predicción del modelo).

**Para avanzar se necesita:**
- Una hipótesis mecanística creíble que relacione el bloqueo del receptor de andrógenos con el metabolismo del LDL
- Datos de mecanismo de acción detallados (DrugBank)
- Advertencias y contraindicaciones del prospecto de la AEMPS para el cribado de seguridad
- Evidencia preclínica o clínica que estudie directamente esta enfermedad

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Nubeqa (darolutamide) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1a7cb212-56e4-4b9d-a73d-bfee7fe4735e) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de NUBEQA 300 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | Sección con fuente añadida | [NUBEQA 300 MG COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1201432001/FT_1201432001.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

