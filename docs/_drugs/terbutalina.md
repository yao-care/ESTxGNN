---
layout: default
title: Terbutalina
parent: Solo predicción del modelo (L5)
nav_order: 1031
evidence_level: L5
indication_count: 2
drugbank_id: DB00871
monitor_inn: "Terbutaline"
predicted_indications: ["respiratory malformation", "Rienhoff syndrome"]
last_modified_at: 2026-12-25
description: "Terbutalina: nueva indicación predicha, malformación respiratoria (respiratory malformation) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 2 (comercializadas: 2)"
---

# Terbutalina
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **2** 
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

## Terbutalina: malformación respiratoria (respiratory malformation)
{: .text-alpha }

## Resumen en Una Frase

Terbutalina es un agonista beta-2 adrenérgico selectivo, utilizado como broncodilatador.
El modelo TxGNN predice que podría ser efectivo para **malformación respiratoria (respiratory malformation)**,
pero solo hay **1 ensayo clínico** de relevancia baja y **12 publicaciones** sin estudios que evalúen directamente esta enfermedad, por lo que la evidencia es muy limitada.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | malformación respiratoria (respiratory malformation) |
| Puntaje de Predicción TxGNN | 0.9952 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 2) |
| Número de Autorizaciones | 2 (comercializadas: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Terbutalina es un agonista beta-2 adrenérgico selectivo que relaja el músculo liso bronquial y favorece el aclaramiento mucociliar (PMID 6314736). Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Terbutalina (traducción no oficial): «Los estudios farmacológicos in vitro e in vivo han demostrado que la terbutalina ejerce un efecto preferente sobre los receptores beta 2 -adrenérgicos. Si bien se reconoce que los receptores beta 2 -adrenérgicos son los receptores predominantes en el músculo liso bronquial, los datos indican que existe una población de receptores beta 2 en el corazón humano, presente en una concentración de entre el 10% y el 50%.» Texto original en inglés: "In vitro and in vivo pharmacologic studies have demonstrated that terbutaline exerts a preferential effect on beta 2 -adrenergic receptors. While it is recognized that beta 2 -adrenergic receptors are the predominant receptors in bronchial smooth muscle, data indicate that there is a population of beta 2 -receptors in the human heart, existing in a concentration between 10% to 50%." ([DailyMed: terbutaline sulfate prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d810a15b-3e10-4f6c-a36e-8ddecbaba9c3), versión del 2026-12-04; consultado el 2026-12-21).

Mecanísticamente, la broncodilatación podría aliviar la obstrucción del flujo aéreo o los síntomas asociados a anomalías estructurales de la vía aérea (por ejemplo, la estenosis central de las vías aéreas que simula asma). Sin embargo, el efecto sería solo sintomático y no corregiría la malformación subyacente.

El puntaje alto del modelo (0,9952) es una predicción computacional y no está respaldado por evidencia clínica directa. Por ello, el nivel de evidencia se establece en L5: ninguno de los estudios citados evalúa directamente la malformación respiratoria como enfermedad tratada con terbutalina.

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT04278404](https://clinicaltrials.gov/study/NCT04278404) | N/A | Activo, sin reclutamiento | 5000 | Estudio pediátrico de farmacocinética y seguridad de fármacos poco estudiados; no está diseñado para evaluar eficacia en malformación respiratoria |

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [3281307](https://pubmed.ncbi.nlm.nih.gov/3281307/) | 1988 | ECA | Thorax | Adrenalina subcutánea frente a terbutalina en asma aguda grave (20 pacientes); no es malformación |
| [1629507](https://pubmed.ncbi.nlm.nih.gov/1629507/) | 1992 | ECA | J Allergy Clin Immunol | Budesonida frente a terbutalina inhalada sobre la inflamación de la vía aérea en asma de reciente diagnóstico (14 pacientes) |
| [12061354](https://pubmed.ncbi.nlm.nih.gov/12061354/) | 2002 | Serie de casos | Acta Paediatr | Estenosis central de vías aéreas en escolares (14 pacientes), diagnóstico diferencial con asma |
| [42303000](https://pubmed.ncbi.nlm.nih.gov/42303000/) | 2026 | Observacional | Respir Med | Evaluación multidimensional del tratamiento de bronquiolitis obliterante postinfecciosa en lactantes |
| [1620986](https://pubmed.ncbi.nlm.nih.gov/1620986/) | 1992 | Estudio fisiológico | Respiration | En bronquitis crónica, la terbutalina inhalada revirtió de forma aguda las alteraciones de impedancia respiratoria |
| [11813927](https://pubmed.ncbi.nlm.nih.gov/11813927/) | 2001 | Serie de casos | Cardiol Young | Terbutalina oral en bloqueo cardíaco completo fetal; indicación distinta |
| [9628312](https://pubmed.ncbi.nlm.nih.gov/9628312/) | 1998 | Reporte de caso | Acta Paediatr | Múltiples anomalías con parálisis hipopotasémica y alivio sintomático parcial con terbutalina |
| [6314736](https://pubmed.ncbi.nlm.nih.gov/6314736/) | 1983 | Mecanístico/experimental | Acta Otolaryngol Suppl | El estimulante beta-adrenérgico aumenta la acción ciliar y el transporte mucociliar |
| [8327281](https://pubmed.ncbi.nlm.nih.gov/8327281/) | 1993 | Análisis fisiológico | Pediatr Pulmonol | Análisis de curvas flujo-volumen en prematuros intubados tras administrar terbutalina |
| [19793774](https://pubmed.ncbi.nlm.nih.gov/19793774/) | 2009 | Revisión/hipótesis | Toxicol Ind Health | Terbutalina, exposición a moho y alteraciones cerebrales y pulmonares en relación con el autismo |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 52616 | TERBASMIN 0,3 mg/ml SOLUCION ORAL | SOLUCIÓN ORAL | Laboratorios Ern S.A. | Comercializada |
| 58859 | TERBASMIN TURBUHALER 500 microgramos/inhalacion POLVO PARA INHALACION | POLVO PARA INHALACIÓN | Laboratorio Lailan S.A. | Comercializada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-terbutalina-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TERBASMIN TURBUHALER 500 microgramos/inhalacion POLVO PARA INHALACION (número de registro 58859), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Asma bronquial. Bronquitis crónica, enfisema y otras afecciones respiratorias que cursan con broncoconstricción.

Fuente: [TERBASMIN TURBUHALER 500 microgramos/inhalacion POLVO PARA INHALACION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/58859/FT_58859.html), sección 4.1 Indicaciones terapéuticas; número de registro 58859; ficha técnica actualizada: 2024-10-29; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-terbutalina-1 -->

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo computacional. Ningún estudio aborda directamente la malformación respiratoria y, aunque la broncodilatación podría aliviar síntomas, no corregiría la malformación.

**Para avanzar se necesita:**
- Estudios clínicos o de cohortes que evalúen terbutalina específicamente en malformaciones respiratorias
- Datos del mecanismo de acción y análisis de la relación mecanística con la nueva indicación
- Revisión de advertencias y contraindicaciones del prospecto de la AEMPS (actualmente sin datos de seguridad)
- Evaluación de la compatibilidad de las vías de administración disponibles (oral e inhalatoria) con la población diana

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: terbutaline sulfate prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d810a15b-3e10-4f6c-a36e-8ddecbaba9c3) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TERBASMIN TURBUHALER 500 microgramos/inhalacion POLVO PARA INHALACION | Sección con fuente añadida | [TERBASMIN TURBUHALER 500 microgramos/inhalacion POLVO PARA INHALACION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/58859/FT_58859.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

