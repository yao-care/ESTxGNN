---
layout: default
title: Rivastigmina
parent: Solo predicción del modelo (L5)
nav_order: 939
evidence_level: L5
indication_count: 1
drugbank_id: DB00989
monitor_inn: "Rivastigmine"
predicted_indications: ["glaucoma"]
last_modified_at: 2026-12-25
description: "Rivastigmina: nueva indicación predicha, Glaucoma (nivel de evidencia L5). En España, autorizaciones de la AEMPS: al menos 20"
---

# Rivastigmina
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

## Rivastigmina: Glaucoma
{: .text-alpha }

## Resumen en Una Frase

Rivastigmina es un inhibidor pseudo-irreversible de la acetilcolinesterasa y la butirilcolinesterasa, comercializado en España en cápsulas, parches transdérmicos y solución oral.
El modelo TxGNN predice que podría ser efectivo para **glaucoma (glaucoma)**,
pero por ahora solo cuenta con **3 publicaciones** (un estudio preclínico en conejos y dos revisiones) y **ningún ensayo clínico** que estudie directamente esta indicación.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Glaucoma |
| Puntaje de Predicción TxGNN | 0.9927 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 9; autorizadas no comercializadas: 6; revocadas o suspendidas: 5) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Rivastigmina inhibe la acetilcolinesterasa (AChE) y la butirilcolinesterasa (BuChE). Al bloquear la degradación de la acetilcolina, aumenta su concentración en la sinapsis y estimula los receptores muscarínicos del músculo ciliar y de la malla trabecular. Se espera que esto mejore el flujo de salida del humor acuoso y reduzca la presión intraocular (PIO), un mecanismo general similar al de los mióticos colinérgicos como la pilocarpina y la fisostigmina.

Un estudio de 2000 en conejos normotensos indicó que la rivastigmina tópica redujo la PIO. Una revisión de 2024 sobre agentes colinérgicos para reducir la PIO aporta contexto mecanístico y de genética de sistemas, y una revisión de patentes de 2017 menciona que la inhibición leve de la AChE tiene relevancia terapéutica en el glaucoma, entre otras enfermedades.

Conviene tener en cuenta que los datos compilados para este informe no incluyen detalles del mecanismo de acción, por lo que este razonamiento se apoya en la farmacología general de la clase. El puntaje del modelo es solo una predicción computacional y no constituye evidencia clínica. El nivel L4 refleja únicamente el estudio preclínico en animales.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [10673128](https://pubmed.ncbi.nlm.nih.gov/10673128/) | 2000 | Estudio preclínico en animales (conejo, administración tópica) | J Ocul Pharmacol Ther | La rivastigmina tópica, inhibidor selectivo de la AChE, redujo la presión intraocular en conejos normotensos |
| [39130374](https://pubmed.ncbi.nlm.nih.gov/39130374/) | 2024 | Revisión / análisis mecanístico y de genética de sistemas | Front Mol Biosci | Analiza el papel del sistema colinérgico del segmento anterior del ojo en la reducción de la PIO y las limitaciones de los agonistas M3 por sus efectos adversos sistémicos |
| [27967267](https://pubmed.ncbi.nlm.nih.gov/27967267/) | 2017 | Revisión | Expert Opin Ther Pat | Revisión de patentes sobre inhibidores y reactivadores de la AChE; menciona la relevancia terapéutica de la inhibición leve en Alzheimer, miastenia gravis y glaucoma |

## Información de Mercado en España

Según los datos locales, hay licencias válidas y la lista de autorizaciones puede ser parcial (se registran al menos 20). A continuación, las principales:

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 98066025 | EXELON 9,5 mg/24 H PARCHE TRANSDERMICO | PARCHE TRANSDÉRMICO | Novartis Europharm Limited | Comercializada |
| 09599015 | RIVASTIGMINA SANDOZ 6 mg CAPSULAS DURAS EFG | CÁPSULA DURA | Sandoz Gmbh | Comercializada |
| 76596 | RIVASTIGMINA STADAFARMA 1,5 MG CAPSULAS DURAS EFG | CÁPSULA DURA | Laboratorio Stada S.L. | Comercializada |
| 71781 | RIVASTIGMINA ORTODROL 2 mg/ml SOLUCION ORAL EFG | SOLUCIÓN ORAL | Industria Quimica Y Farmaceutica Vir S.A. | Comercializada |
| 79953 | RIVASTIGMINA SANDOZ 13,3 MG/24 H PARCHES TRANSDERMICOS EFG | PARCHE TRANSDÉRMICO | Sandoz Farmaceutica S.A. | Comercializada |
| 09599018 | RIVASTIGMINA SANDOZ 2 mg/ml SOLUCION ORAL EFG | SOLUCIÓN ORAL | Sandoz Gmbh | Comercializada |
| 83150 | RIVANEX 13,3 MG/24 H PARCHES TRANSDERMICOS EFG | PARCHE TRANSDÉRMICO | Neuraxpharm Spain S.L. | Comercializada |
| 98092021 | PROMETAX 4,6 mg/24 H PARCHE TRANSDERMICO | PARCHE TRANSDÉRMICO | Almirall S.A. | Comercializada |
| 09599002 | RIVASTIGMINA SANDOZ 1,5 mg CAPSULAS DURAS EFG | CÁPSULA DURA | Sandoz Gmbh | Comercializada |
| 98092005 | PROMETAX 3 mg CAPSULAS DURAS | CÁPSULA DURA | Almirall S.A. | Autorizada, no comercializada |

Se muestran 10 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-rivastigmina-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de RIVASTIGMINA SANDOZ 13,3 MG/24 H PARCHES TRANSDERMICOS EFG (número de registro 79953), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento sintomático de la demencia de Alzheimer leve a moderadamente grave.

Fuente: [RIVASTIGMINA SANDOZ 13,3 MG/24 H PARCHES TRANSDERMICOS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/79953/FT_79953.html), sección 4.1 Indicaciones terapéuticas; número de registro 79953; ficha técnica actualizada: 2025-03-20; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-rivastigmina-1 -->

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La única evidencia directa sobre glaucoma es un estudio preclínico en conejos con administración tópica. No hay ensayos clínicos en humanos, y las formas farmacéuticas comercializadas (cápsulas, parches y solución oral) no son oftálmicas.

**Para avanzar se necesita:**
- Estudios preclínicos adicionales que confirmen la reducción de la PIO y evalúen la tolerabilidad ocular
- Desarrollo y evaluación de una formulación oftálmica tópica
- Ensayos clínicos en pacientes con glaucoma
- Datos detallados del mecanismo de acción
- Revisión del prospecto para obtener información de seguridad, ya que no hay datos de seguridad en los datos compilados para este informe

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de RIVASTIGMINA SANDOZ 13,3 MG/24 H PARCHES TRANSDERMICOS EFG | Sección con fuente añadida | [RIVASTIGMINA SANDOZ 13,3 MG/24 H PARCHES TRANSDERMICOS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/79953/FT_79953.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

