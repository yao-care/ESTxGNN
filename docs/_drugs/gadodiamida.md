---
layout: default
title: Gadodiamida
parent: Solo predicción del modelo (L5)
nav_order: 487
evidence_level: L5
indication_count: 1
drugbank_id: DB00225
monitor_inn: "Gadodiamide"
predicted_indications: ["rheumatoid arthritis"]
last_modified_at: 2026-12-22
description: "Gadodiamida: nueva indicación predicha, artritis reumatoide (rheumatoid arthritis) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 2 (comercializadas: 0)"
---

# Gadodiamida
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **1** 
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

## Gadodiamida: artritis reumatoide (rheumatoid arthritis)
{: .text-alpha }

## Resumen en Una Frase

Gadodiamida es un agente de contraste de gadolinio lineal que se utiliza en resonancia magnética para mejorar la imagen.
El modelo TxGNN predice que podría ser efectivo para **artritis reumatoide (rheumatoid arthritis)**, pero actualmente no hay ensayos clínicos y las 3 publicaciones disponibles son estudios de diagnóstico por imagen, sin evidencia terapéutica.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | artritis reumatoide (rheumatoid arthritis) |
| Puntaje de Predicción TxGNN | 0.9916 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Español | No comercializado (registros anulados: 2 de 2) |
| Número de Autorizaciones | 2 (comercializadas: 0) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Gadodiamida es (traducción no oficial): «Agente de diagnóstico». Texto original en inglés: "Diagnostic agent" ([ChEMBL CHEMBL1200346 (gadodiamide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200346), CC BY-SA 3.0; consultado el 2026-12-21). Según el conocimiento farmacológico general, la gadodiamida es un contraste de gadolinio lineal que modifica la relajación de los protones para realzar las imágenes de resonancia magnética. No tiene actividad inmunomoduladora, antiinflamatoria ni modificadora de la enfermedad.

No se conoce un mecanismo terapéutico plausible para la artritis reumatoide. El vínculo más probable es diagnóstico: la resonancia con contraste se usa para visualizar la sinovitis en las articulaciones afectadas. El puntaje alto (0,9916) probablemente refleja esa coocurrencia entre fármaco y enfermedad, y no un efecto de tratamiento.

Además, la seguridad pesa en contra del reposicionamiento. Los agentes de gadolinio lineales se asocian con retención de gadolinio y, en el caso de la gadodiamida, con fibrosis sistémica nefrogénica, sobre todo en pacientes con insuficiencia renal grave. La Agencia Europea de Medicamentos recomendó en 2017 suspender su autorización de comercialización por problemas de retención. Una dosificación terapéutica repetida o crónica no sería justificable.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [11669155](https://pubmed.ncbi.nlm.nih.gov/11669155/) | 2001 | Estudio de imagen diagnóstica | The Journal of Rheumatology | Describe las características de la resonancia magnética de muñeca y articulaciones de los dedos en artritis reumatoide temprana y establecida, otras artritis y artralgia. |
| [11419149](https://pubmed.ncbi.nlm.nih.gov/11419149/) | 2001 | Comparación de métodos diagnósticos | European Radiology | Compara la resonancia de extremidades (0,2 T) con la de campo alto (1,5 T) en articulaciones pequeñas con artritis, en 103 pacientes. |
| [11976868](https://pubmed.ncbi.nlm.nih.gov/11976868/) | 2002 | Estudio de seguimiento por imagen | European Radiology | Evalúa si el volumen sinovial y el edema de médula ósea en resonancia predicen la progresión de erosiones óseas a un año en 84 pacientes. |

Los tres estudios son de diagnóstico por imagen y ninguno evalúa un efecto terapéutico de la gadodiamida.

## Información de Mercado en España

Las dos autorizaciones registradas están canceladas; no hay autorizaciones vigentes.

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 60331 | OMNISCAN 0,5 mmol/ml SOLUCION INYECTABLE EN JERINGA PRECARGADA | SOLUCIÓN INYECTABLE | Ge Healthcare Bio-Sciences, S.A.U. | Revocada |
| 62699 | OMNISCAN 0,5 mmol/ml SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Ge Healthcare Bio-Sciences, S.A.U. | Revocada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existe ningún ensayo clínico ni estudio terapéutico en artritis reumatoide; la literatura disponible es solo diagnóstica. No hay un mecanismo terapéutico plausible, y el perfil de seguridad (retención de gadolinio, fibrosis sistémica nefrogénica) desaconseja un uso terapéutico repetido.

**Para avanzar se necesita:**
- Datos del mecanismo de acción que justifiquen un posible efecto terapéutico
- Información de seguridad del prospecto (advertencias y contraindicaciones), que no está disponible en los datos compilados
- Estudios preclínicos que demuestren algún efecto antiinflamatorio o modificador de la enfermedad
- Una justificación de seguridad para cualquier dosificación repetida, dado el riesgo de retención de gadolinio

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL1200346 (gadodiamide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200346) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

