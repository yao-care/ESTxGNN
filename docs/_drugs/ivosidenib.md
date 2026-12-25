---
layout: default
title: Ivosidenib
parent: Solo predicción del modelo (L5)
nav_order: 439
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
description: "Ivosidenib: nueva indicación predicha, Poliomielitis bulbar (nivel de evidencia L5). Indicación original: Leucemia mieloide aguda (según los datos compilados"
monitor_inn: "IVOSIDENIB"
predicted_indications: ["bulbar polio"]
---

# Ivosidenib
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

## Ivosidenib: De Leucemia Mieloide Aguda a Bulbar Polio
{: .text-alpha }

## Resumen en Una Frase

Ivosidenib es un inhibidor de la IDH1 mutada, originalmente utilizado para el tratamiento de la leucemia mieloide aguda (LMA) y sus subtipos.
El modelo TxGNN predice que podría ser efectivo para **poliomielitis bulbar**, aunque no hay **ningún ensayo clínico** ni **ninguna publicación** que respalde esta predicción.
Los datos compilados indican que el puntaje alto es probablemente un artefacto del modelo TxGNN (aprendizaje profundo).

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Leucemia mieloide aguda (según los datos compilados; el texto de indicación autorizado en AEMPS no está disponible) |
| Nueva Indicación Predicha | Poliomielitis bulbar |
| Puntaje de Predicción TxGNN | 0,9931 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Ivosidenib es un inhibidor de la isocitrato deshidrogenasa 1 (IDH1) mutada. Reduce los niveles de 2-hidroxiglutarato (2-HG) y alivia el bloqueo de diferenciación en neoplasias mieloides con mutación de IDH1. Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Ivosidenib (traducción no oficial): «El ivosidenib es un inhibidor de molécula pequeña dirigido contra la enzima isocitrato deshidrogenasa 1 (IDH1) mutante. En los pacientes con LMA, las mutaciones de IDH1 susceptibles se definen como aquellas que dan lugar a un aumento de las concentraciones de 2-hidroxiglutarato (2-HG) en las células leucémicas y en las que la eficacia se predice por 1) remisiones clínicamente significativas con la dosis recomendada de ivosidenib y/o 2) la inhibición de la actividad enzimática de la IDH1 mutante a concentraciones de ivosidenib sostenibles con la posología recomendada, según métodos validados.» Texto original en inglés: "Ivosidenib is a small molecule inhibitor that targets the mutant isocitrate dehydrogenase 1 (IDH1) enzyme. In patients with AML, susceptible IDH1 mutations are defined as those leading to increased levels of 2-hydroxyglutarate (2-HG) in the leukemia cells and where efficacy is predicted by 1) clinically meaningful remissions with the recommended dose of ivosidenib and/or 2) inhibition of mutant IDH1 enzymatic activity at concentrations of ivosidenib sustainable at the recommended dosage according to validated methods." ([DailyMed: Tibsovo (ivosidenib) prescribing information, Servier Pharmaceutical LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=65d254c0-67ad-42c4-b972-ad463b755b2d), versión del 2025-12-22; consultado el 2026-11-19).

**En este caso, la predicción no resulta razonable desde el punto de vista biológico.** La poliomielitis bulbar es una infección viral de las neuronas motoras causada por el poliovirus, sin dependencia conocida de mutaciones de IDH1 ni de la señalización por 2-HG. No se identificó ningún vínculo mecanístico creíble con la indicación original. El puntaje elevado (0,9931) se interpreta como un artefacto del modelo TxGNN (aprendizaje profundo) y no está respaldado por una justificación biológica.

### Otras predicciones del modelo con mayor plausibilidad

Los datos compilados incluyen dos predicciones alternativas con un vínculo indirecto plausible. Ambas son neoplasias mieloides relacionadas con tratamientos previos, cercanas a las indicaciones originales de LMA relacionada con terapia:

| Indicación predicha | Puntaje TxGNN | Nivel de Evidencia | Recomendación |
|------|------|------|------|

En ambos casos, la actividad se esperaría únicamente en casos con mutación de IDH1. La evidencia es indirecta (extrapolada de las indicaciones de LMA existentes), no se aportaron ensayos ni literatura específicos, y el componente de síndrome mielodisplásico no está claramente respaldado.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

---

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1231728001 | TIBSOVO 250 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Les Laboratoires Servier | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

---

<!-- review:begin es-lsmpc-20261225-ivosidenib-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TIBSOVO 250 MG COMPRIMIDOS RECUBIERTOS CON PELICULA (número de registro 1231728001), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tibsovo, en combinación con azacitidina, está indicado para el tratamiento de pacientes adultos con leucemia mieloide aguda (LMA) de nuevo diagnóstico con mutación de la isocitrato deshidrogenasa-1 (IDH1) R132, que no son candidatos a quimioterapia de inducción estándar (ver sección 5.1).
> Tibsovo en monoterapia está indicado para el tratamiento de pacientes adultos con colangiocarcinoma localmente avanzado o metastásico con mutación IDH1 R132 que hayan recibido al menos una línea previa de tratamiento sistémico (ver sección 5.1).

Fuente: [TIBSOVO 250 MG COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1231728001/FT_1231728001.html), sección 4.1 Indicaciones terapéuticas; número de registro 1231728001; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-ivosidenib-1 -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Terapia dirigida (inhibidor de IDH1 mutada) |
| Riesgo de Mielosupresión | Consultar las advertencias y precauciones del prospecto |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Consultar las advertencias y precauciones del prospecto |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

---

## Consideraciones de Seguridad

**Interacciones Farmacológicas** (se identificaron 100 interacciones en total; se muestran las de la muestra analizada):

- **Gravedad mayor:** aprepitant, claritromicina, dolasetrón, palonosetrón, cisaprida, granisetrón, levofloxacino.
- **Gravedad moderada:** famotidina, loperamida, bisacodilo, ácido picosulfúrico, polietilenglicol (3350 con electrolitos), saxagliptina, eliglustat, linagliptina, sulfato de sodio, aceite de ricino, glicerina, lactitol, lactulosa.

Para advertencias y contraindicaciones, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para poliomielitis bulbar carece de ensayos, literatura y fundamento mecanístico (nivel L5), y el puntaje alto de TxGNN parece un artefacto del modelo TxGNN (aprendizaje profundo). No se recomienda avanzar con esta indicación.

**Para avanzar se necesita:**
- Descartar esta indicación como candidata o, en su caso, replantear la priorización hacia las neoplasias mieloides relacionadas con radiación o agentes alquilantes (nivel L4, sujetas a estado mutacional de IDH1).
- Obtener y analizar el prospecto de AEMPS (advertencias, contraindicaciones e indicación autorizada), una brecha de datos bloqueante para el cribado de seguridad.
- Completar los datos del mecanismo de acción desde DrugBank.
- Realizar una revisión de la literatura y de registros de ensayos para las indicaciones alternativas de LMA/SMD relacionadas con terapia.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Tibsovo (ivosidenib) prescribing information, Servier Pharmaceutical LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=65d254c0-67ad-42c4-b972-ad463b755b2d) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TIBSOVO 250 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | Sección con fuente añadida | [TIBSOVO 250 MG COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1231728001/FT_1231728001.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

