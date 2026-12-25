---
layout: default
title: Rivastigmine
parent: Solo predicción del modelo (L5)
nav_order: 709
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
monitor_inn: "Rivastigmine"
predicted_indications: ["glaucoma"]
description: "Rivastigmine: nueva indicación predicha, Glaucoma (nivel de evidencia L5). En España, autorizaciones de la AEMPS: al menos 20"
---

# Rivastigmine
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

## Rivastigmine: Glaucoma
{: .text-alpha }

## Resumen en Una Frase

Rivastigmina es un inhibidor de la colinesterasa, originalmente utilizado para el tratamiento de la enfermedad de Alzheimer.
El modelo TxGNN predice que podría ser efectivo para **glaucoma**, aunque por ahora solo cuenta con **3 publicaciones** (un estudio preclínico en conejos y dos revisiones) y **ningún ensayo clínico** que respalde esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Glaucoma |
| Puntaje de Predicción TxGNN | 0.9927 |
| Nivel de Evidencia | L5 (solo estudios preclínicos y de mecanismo) |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 9; autorizadas no comercializadas: 6; revocadas o suspendidas: 5) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Rivastigmina inhibe dos enzimas: la acetilcolinesterasa y la butirilcolinesterasa. Al bloquearlas, aumenta la acetilcolina disponible y refuerza la señal colinérgica. Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Rivastigmine (traducción no oficial): «Aunque se desconoce el mecanismo de acción exacto de la rivastigmina, se cree que ejerce su efecto terapéutico potenciando la función colinérgica. Esto se logra aumentando la concentración de acetilcolina mediante la inhibición reversible de su hidrólisis por la colinesterasa.» Texto original en inglés: "Although the precise mechanism of action of rivastigmine is unknown, it is thought to exert its therapeutic effect by enhancing cholinergic function. This is accomplished by increasing the concentration of acetylcholine through reversible inhibition of its hydrolysis by cholinesterase." ([DailyMed: rivastigmine tartrate prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=52781229-ee82-43f9-a113-4419a611978d), versión del 2025-11-11; consultado el 2026-11-19).

En el ojo, un mayor tono colinérgico puede favorecer la contracción del músculo ciliar y facilitar el drenaje del humor acuoso a través de la malla trabecular. Es el mismo principio de los agentes mióticos colinérgicos, como pilocarpina o fisostigmina, usados históricamente para reducir la presión intraocular (PIO). Un estudio preclínico en conejos (2000) observó que la rivastigmina tópica redujo la PIO, lo que apoya la plausibilidad biológica.

Hay que ser prudentes: la relación con la indicación original es sobre todo de clase farmacológica (inhibición de colinesterasas) y no se ha demostrado beneficio sobre el nervio óptico. El puntaje de TxGNN es una predicción computacional, no evidencia clínica.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [10673128](https://pubmed.ncbi.nlm.nih.gov/10673128/) | 2000 | Estudio preclínico (conejo) | J Ocul Pharmacol Ther | La rivastigmina tópica, inhibidor selectivo de la acetilcolinesterasa, redujo la presión intraocular en conejos normotensos |
| [39130374](https://pubmed.ncbi.nlm.nih.gov/39130374/) | 2024 | Revisión | Front Mol Biosci | Analiza los agentes colinérgicos para reducir la PIO (genética de sistemas, modelado molecular y perspectivas in vivo); señala que los agonistas M3 aprobados tienen efectos adversos colinérgicos sistémicos |
| [27967267](https://pubmed.ncbi.nlm.nih.gov/27967267/) | 2017 | Revisión (patentes) | Expert Opin Ther Pat | Repasa inhibidores y reactivadores de la acetilcolinesterasa; menciona que la inhibición leve tiene relevancia terapéutica en Alzheimer, miastenia gravis y glaucoma |

## Información de Mercado en España

Las principales:

<!-- review:begin es-lic-20261105-rivastigmine-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Se registran 20 autorizaciones vigentes, todas de principio activo único. Las principales:" Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-rivastigmine-1 -->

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

Las formas disponibles son cápsulas duras, parches transdérmicos y solución oral. No existe ninguna formulación oftálmica autorizada.

<!-- review:begin es-lsmpc-20261225-rivastigmine-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de RIVASTIGMINA SANDOZ 13,3 MG/24 H PARCHES TRANSDERMICOS EFG (número de registro 79953), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento sintomático de la demencia de Alzheimer leve a moderadamente grave.

Fuente: [RIVASTIGMINA SANDOZ 13,3 MG/24 H PARCHES TRANSDERMICOS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/79953/FT_79953.html), sección 4.1 Indicaciones terapéuticas; número de registro 79953; ficha técnica actualizada: 2025-03-20; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-rivastigmine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento** (no proceden del prospecto): epilepsia, enfermedades de los ganglios basales, distonía focal de la mano, blefaroespasmo, enfermedad pulmonar obstructiva crónica (EPOC), asma (incluidas las formas intrínseca y alérgica), enfermedad diarreica, parada cardíaca súbita, enfermedad de conducción cardíaca, síndrome del seno enfermo, bloqueo auriculoventricular, anorexia nerviosa, úlcera péptica activa, obstrucción del tracto urinario, trastornos parkinsonianos y enfermedad de Parkinson.
- **Interacciones farmacológicas**: no se identificaron interacciones entre fármacos; solo constan las dianas farmacológicas, acetilcolinesterasa y butirilcolinesterasa.
- **Seguridad ocular** (preocupaciones abiertas): miosis, irritación ocular y posibles efectos retinianos o en el cristalino con uso crónico.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La evidencia se limita a un estudio animal y a revisiones, sin ensayos en humanos (nivel L4). El puntaje alto de TxGNN no sustituye a los datos clínicos, y la seguridad ocular y la ausencia de formulación tópica son incógnitas importantes.

**Para avanzar se necesita:**
- Datos curados del mecanismo de acción
- Estudios preclínicos adicionales de eficacia y seguridad ocular, incluido el efecto sobre el nervio óptico
- Desarrollo y evaluación de una formulación oftálmica tópica
- Textos de indicación y advertencias de las fichas técnicas de la AEMPS
- Si los resultados preclínicos son favorables, un ensayo clínico exploratorio en humanos

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Se registran 20 autorizaciones vigentes, todas de principio activo único" | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: rivastigmine tartrate prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=52781229-ee82-43f9-a113-4419a611978d) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de RIVASTIGMINA SANDOZ 13,3 MG/24 H PARCHES TRANSDERMICOS EFG | Sección con fuente añadida | [RIVASTIGMINA SANDOZ 13,3 MG/24 H PARCHES TRANSDERMICOS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/79953/FT_79953.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

