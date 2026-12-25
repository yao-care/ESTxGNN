---
layout: default
title: Vinpocetina
parent: Solo predicción del modelo (L5)
nav_order: 1132
evidence_level: L5
indication_count: 7
drugbank_id: DB12131
monitor_inn: "Vinpocetine"
predicted_indications: ["coronary artery disease", "myocardial ischemia", "anomalous left coronary artery from the pulmonary artery", "lissencephaly", "alexia", "respiratory malformation", "Rienhoff syndrome"]
last_modified_at: 2026-12-25
description: "Vinpocetina: nueva indicación predicha, Enfermedad de la arteria coronaria (coronary artery disease) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 2 (comercializadas: 2)"
---

# Vinpocetina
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

## Vinpocetina: Enfermedad de la arteria coronaria (coronary artery disease)
{: .text-alpha }

## Resumen en Una Frase

Vinpocetina es un fármaco con acción vasodilatadora y de mejora del flujo sanguíneo cerebral, utilizado sobre todo como neuroprotector en enfermedades cerebrovasculares.
El modelo TxGNN predice que podría ser efectivo para **Enfermedad de la arteria coronaria (coronary artery disease)**,
pero actualmente no hay ensayos clínicos registrados y solo se dispone de **2 publicaciones** de relación indirecta (una revisión sobre enfermedad cerebrovascular y un estudio preclínico en vasculatura pulmonar).

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Enfermedad de la arteria coronaria (coronary artery disease) |
| Puntaje de Predicción TxGNN | 0.9990 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 2) |
| Número de Autorizaciones | 2 (comercializadas: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Vinpocetina es un inhibidor de la fosfodiesterasa 1 (PDE1) y bloqueador de canales de sodio dependientes de voltaje, con propiedades vasodilatadoras y de aumento del flujo sanguíneo cerebral. En los datos compilados para este informe no consta una descripción detallada del mecanismo de acción, por lo que esta descripción se basa en el conocimiento farmacológico general.

Mecanísticamente, la vasodilatación mediada por el aumento de AMPc y GMPc podría favorecer, en teoría, la perfusión coronaria. Sin embargo, la literatura disponible se refiere a enfermedad cerebrovascular y a la inhibición de PDE en la vasculatura pulmonar, no a enfermedad coronaria. El vínculo es indirecto y el puntaje elevado es solo una predicción del modelo.

Existen además estudios preclínicos en animales sobre isquemia miocárdica (infarto inducido por isoproterenol y lesión por isquemia/reperfusión en ratones), que sugieren cardioprotección por efectos antioxidantes y antiinflamatorios. Corresponden a otra enfermedad distinta de la predicción principal y no constituyen evidencia directa sobre enfermedad de la arteria coronaria.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [17631470](https://pubmed.ncbi.nlm.nih.gov/17631470/) | 2007 | Revisión | Orvosi hetilap | Revisión del papel de la vinpocetina en enfermedades cerebrovasculares según estudios en humanos; menciona la enfermedad coronaria solo como contexto de mortalidad |
| [15377497](https://pubmed.ncbi.nlm.nih.gov/15377497/) | 2005 | Preclínico | Am J Physiol Lung Cell Mol Physiol | Los inhibidores de PDE potencian el efecto de análogos de prostaciclina en el remodelado vascular pulmonar hipóxico |

Ninguno de estos estudios aborda directamente la enfermedad de la arteria coronaria.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 61827 | VINPOCETINA COVEX 5 mg COMPRIMIDOS | COMPRIMIDO | Covex S.A. | Comercializada |
| 85430 | VINPOCETINA COVEX 10 MG COMPRIMIDOS | COMPRIMIDO | Covex S.A. | Comercializada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-vinpocetina-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de VINPOCETINA COVEX 10 MG COMPRIMIDOS (número de registro 85430), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento de los síntomas de deterioro cognitivo relacionados con patología vascular cerebral.
> Antes de empezar el tratamiento deberá descartarse enfermedad degenerativa de causa no vascular (enfermedad de Alzheimer).

Fuente: [VINPOCETINA COVEX 10 MG COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/85430/FT_85430.html), sección 4.1 Indicaciones terapéuticas; número de registro 85430; ficha técnica actualizada: 2020-09-15; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-vinpocetina-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No hay ensayos clínicos ni estudios que evalúen directamente la enfermedad de la arteria coronaria; la predicción se apoya únicamente en el modelo y en un vínculo mecanístico indirecto, por lo que el nivel de evidencia es L5.

**Para avanzar se necesita:**
- Estudios preclínicos y clínicos que evalúen directamente la vinpocetina en enfermedad de la arteria coronaria
- Datos detallados del mecanismo de acción
- Advertencias y contraindicaciones del prospecto de la AEMPS para el cribado de seguridad
- Evaluación de interacciones farmacológicas relevantes en población cardiovascular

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

