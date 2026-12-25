---
layout: default
title: Vernakalant
parent: Solo predicción del modelo (L5)
nav_order: 844
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
description: "Vernakalant: nueva indicación predicha, Trastorno cerebrovascular (ictus) (nivel de evidencia L5). Indicación original: Fibrilación auricular"
monitor_inn: "VERNAKALANT"
predicted_indications: ["stroke disorder", "sick sinus syndrome 2, autosomal dominant", "sarcoglycanopathy", "Wildervanck syndrome", "ABri amyloidosis"]
---

# Vernakalant
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **5** 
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

## Vernakalant: De Fibrilación Auricular a Trastorno Cerebrovascular (Ictus)
{: .text-alpha }

## Resumen en Una Frase

Vernakalant es un antiarrítmico de acción selectiva sobre la aurícula, utilizado originalmente para el tratamiento de la fibrilación auricular.
El modelo TxGNN predice que podría ser efectivo para **trastorno cerebrovascular (ictus)**, pero actualmente no hay ensayos clínicos registrados y solo hay **7 publicaciones** de contexto (principalmente revisiones sobre fibrilación auricular, sin evidencia directa en ictus).

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Fibrilación auricular |
| Nueva Indicación Predicha | Trastorno cerebrovascular (ictus) |
| Puntaje de Predicción TxGNN | 0,9983 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Vernakalant es un antiarrítmico selectivo auricular que bloquea varios canales iónicos, entre ellos canales de sodio y de potasio con predominio auricular. Está indicado para la cardioversión de la fibrilación auricular de inicio reciente. Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Vernakalant es (traducción no oficial): «Bloqueador de Kir3.1/Kir3.4; bloqueador de la subunidad Kv1.5 del canal de potasio dependiente de voltaje; bloqueador de HERG; bloqueador de la subunidad Kv4.3 del canal de potasio dependiente de voltaje». Texto original en inglés: "Kir3.1/Kir3.4 blocker; Voltage-gated potassium channel subunit Kv1.5 blocker; HERG blocker; Voltage-gated potassium channel subunit Kv4.3 blocker" ([ChEMBL CHEMBL2107383 (vernakalant hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107383), CC BY-SA 3.0; consultado el 2026-12-01).

La relación entre ambas indicaciones es indirecta: la fibrilación auricular es un importante factor de riesgo de ictus cardioembólico, por lo que el control del ritmo podría vincularse plausiblemente con la prevención del ictus. Sin embargo, la propia cardioversión conlleva un riesgo tromboembólico, y no existe evidencia de que vernakalant prevenga o trate el ictus.

El puntaje elevado del modelo TxGNN (aprendizaje profundo) puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, como la fibrilación auricular y el ictus, y no evidencia biológica ni un efecto terapéutico directo. Por ello, la predicción debe interpretarse con cautela.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Se incluyen las publicaciones disponibles (ninguna es un ECA; todas tratan de fibrilación auricular en general):

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [27292602](https://pubmed.ncbi.nlm.nih.gov/27292602/) | 2016 | Cohorte | Am J Emerg Med | Seguridad y eficacia de la cardioversión farmacológica de la FA de inicio reciente en urgencias, con seguimiento de tromboembolia y mortalidad a 30 días |
| [22166900](https://pubmed.ncbi.nlm.nih.gov/22166900/) | 2012 | Revisión | Lancet | Manejo de la FA: anticoagulantes orales y estratificación del riesgo de ictus |
| [17371199](https://pubmed.ncbi.nlm.nih.gov/17371199/) | 2007 | Revisión | Expert Opin Investig Drugs | Propiedades mecanísticas y desarrollo de vernakalant para la conversión aguda de FA a ritmo sinusal |
| [19678722](https://pubmed.ncbi.nlm.nih.gov/19678722/) | 2009 | Revisión | J Manag Care Pharm | Opciones farmacológicas establecidas y emergentes para la FA |
| [22576674](https://pubmed.ncbi.nlm.nih.gov/22576674/) | 2012 | Revisión | Curr Hypertens Rep | Ensayos recientes de FA en pacientes hipertensos, incluyendo antiarrítmicos como dronedarona y vernakalant |
| [23553811](https://pubmed.ncbi.nlm.nih.gov/23553811/) | 2013 | Revisión | Pharmacotherapy | Actualización clínica sobre el manejo de la FA |
| [25024989](https://pubmed.ncbi.nlm.nih.gov/25024989/) | 2014 | Revisión | Heart Lung Vessels | Avances en el manejo de la FA, incluyendo oclusión de la orejuela izquierda para reducir el ictus |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 10645002 | BRINAVESS 20 mg/ml, CONCENTRADO PARA SOLUCION PARA PERFUSION | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Advanz Pharma Limited | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-vernakalant-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de BRINAVESS 20 mg/ml, CONCENTRADO PARA SOLUCION PARA PERFUSION (número de registro 10645002), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Brinavess está indicado en adultos para la conversión rápida de la fibrilación auricular de inicio reciente al ritmo sinusal
> - En pacientes no quirúrgicos: fibrilación auricular ≤ 7 días de duración
> - En pacientes después de cirugía cardiaca: fibrilación auricular ≤ 3 días de duración

Fuente: [BRINAVESS 20 mg/ml, CONCENTRADO PARA SOLUCION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/10645002/FT_10645002.html), sección 4.1 Indicaciones terapéuticas; número de registro 10645002; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-vernakalant-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, como la fibrilación auricular y el ictus, no evidencia biológica. No hay ensayos clínicos ni estudios que demuestren un efecto de vernakalant sobre el ictus, y la cardioversión conlleva un riesgo tromboembólico propio.

**Para avanzar se necesita:**
- Datos del mecanismo de acción para evaluar el vínculo mecanístico
- Información de seguridad del prospecto de la AEMPS (advertencias y contraindicaciones), indispensable antes de cualquier evaluación de seguridad
- Estudios clínicos u observacionales que evalúen directamente el efecto de vernakalant sobre la incidencia de ictus
- Evaluación del riesgo tromboembólico asociado a la cardioversión

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL2107383 (vernakalant hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107383) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de BRINAVESS 20 mg/ml, CONCENTRADO PARA SOLUCION PARA PERFUSION | Sección con fuente añadida | [BRINAVESS 20 mg/ml, CONCENTRADO PARA SOLUCION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/10645002/FT_10645002.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

