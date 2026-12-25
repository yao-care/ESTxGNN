---
layout: default
title: Vinpocetine
parent: Solo predicción del modelo (L5)
nav_order: 853
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
monitor_inn: "Vinpocetine"
predicted_indications: ["coronary artery disease", "myocardial ischemia", "anomalous left coronary artery from the pulmonary artery", "lissencephaly", "alexia", "respiratory malformation", "Rienhoff syndrome"]
description: "Vinpocetine: nueva indicación predicha, Enfermedad de las arterias coronarias (coronary artery disease) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 2 (comercializadas: 2)"
---

# Vinpocetine
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **7** 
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

## Vinpocetine: Enfermedad de las arterias coronarias (coronary artery disease)
{: .text-alpha }

## Resumen en Una Frase

Vinpocetina es un derivado sintético utilizado originalmente en trastornos cerebrovasculares y en el deterioro de la memoria asociado a la edad, con la demencia como indicación de partida.
El modelo TxGNN predice que podría ser efectivo para **enfermedad de las arterias coronarias**,
pero actualmente no hay **ningún ensayo clínico** registrado y solo se dispone de **2 publicaciones** de apoyo indirecto (una revisión sobre enfermedad cerebrovascular y un estudio preclínico sobre PDE en circulación pulmonar).

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Enfermedad de las arterias coronarias (coronary artery disease) |
| Puntaje de Predicción TxGNN | 0.9990 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 2) |
| Número de Autorizaciones | 2 (comercializadas: 2) |
| Decisión Recomendada | Hold |

> Nota: en la fila de mercado, léase "Estado de Mercado en España".

## ¿Por qué es Razonable esta Predicción?

Los datos compilados para este informe no incluyen una descripción detallada del mecanismo de acción. Según la información farmacológica disponible, la vinpocetina interactúa con las fosfodiesterasas PDE1A y PDE1C humanas. Se le atribuye la capacidad de aumentar el flujo sanguíneo cerebral y un efecto neuroprotector. La evaluación mecanística preliminar la describe además como bloqueante de canales de sodio dependientes de voltaje, con actividad vasodilatadora y antiinflamatoria (por ejemplo, inhibición de IKK).

La relación entre la indicación original (demencia y trastornos cerebrovasculares) y la nueva (enfermedad coronaria) es de tipo vascular: en ambos casos hay un déficit de perfusión tisular. Mecanísticamente, la inhibición de PDE1 eleva los niveles de AMPc y GMPc, lo que produce vasodilatación y podría favorecer la función vascular coronaria.

Sin embargo, no existe evidencia directa en enfermedad coronaria. La literatura aportada trata sobre enfermedad cerebrovascular y sobre inhibidores de PDE en vasorreactividad pulmonar, por lo que solo respalda el mecanismo de forma indirecta. El puntaje de 0,999 es una predicción computacional y no sustituye a los datos clínicos.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [17631470](https://pubmed.ncbi.nlm.nih.gov/17631470/) | 2007 | Revisión | Orvosi Hetilap | Revisa el papel de la vinpocetina en enfermedades cerebrovasculares a partir de estudios en humanos; el aumento del flujo sanguíneo cerebral beneficia a pacientes con hipoperfusión crónica |
| [15377497](https://pubmed.ncbi.nlm.nih.gov/15377497/) | 2005 | Preclínico | Am J Physiol Lung Cell Mol Physiol | Los inhibidores de PDE de AMPc potencian los efectos de los análogos de prostaciclina en el remodelado vascular pulmonar hipóxico (evidencia indirecta) |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 61827 | VINPOCETINA COVEX 5 mg COMPRIMIDOS | COMPRIMIDO | Covex S.A. | Comercializada |
| 85430 | VINPOCETINA COVEX 10 MG COMPRIMIDOS | COMPRIMIDO | Covex S.A. | Comercializada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-vinpocetine-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de VINPOCETINA COVEX 10 MG COMPRIMIDOS (número de registro 85430), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento de los síntomas de deterioro cognitivo relacionados con patología vascular cerebral.
> Antes de empezar el tratamiento deberá descartarse enfermedad degenerativa de causa no vascular (enfermedad de Alzheimer).

Fuente: [VINPOCETINA COVEX 10 MG COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/85430/FT_85430.html), sección 4.1 Indicaciones terapéuticas; número de registro 85430; ficha técnica actualizada: 2020-09-15; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-vinpocetine-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: los datos compilados describen interacciones farmacológicas con los blancos PDE1A y PDE1C (inhibición de fosfodiesterasas); no se dispone de interacciones con otros fármacos ni de niveles de gravedad.

Para advertencias y contraindicaciones, consultar el prospecto. No se evaluó el perfil de seguridad en pacientes con enfermedad cardíaca.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción tiene un puntaje muy alto, pero no existen ensayos clínicos ni estudios en humanos en enfermedad coronaria, y la literatura disponible solo apoya el mecanismo de forma indirecta (nivel L4).

**Para avanzar se necesita:**
- Obtener el prospecto de la AEMPS para completar advertencias y contraindicaciones, requisito previo al cribado de seguridad.
- Completar los datos del mecanismo de acción desde DrugBank.
- Evidencia preclínica directa en modelos de enfermedad coronaria y, posteriormente, estudios clínicos exploratorios.
- Evaluar la seguridad en pacientes con enfermedad cardíaca y posibles interacciones con fármacos cardiovasculares.

**Otras indicaciones predichas (contexto):** el puntaje de la isquemia miocárdica (0,9990) cuenta con dos estudios preclínicos directos (modelos de rata y ratón) y podría ser una línea de investigación más sólida (L4, "pregunta de investigación"). Las demás predicciones (anomalía de la arteria coronaria izquierda, lisencefalia, alexia, malformación respiratoria y síndrome de Rienhoff) carecen de evidencia y de plausibilidad mecanística (L5, Hold).

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de VINPOCETINA COVEX 10 MG COMPRIMIDOS | Sección con fuente añadida | [VINPOCETINA COVEX 10 MG COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/85430/FT_85430.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

