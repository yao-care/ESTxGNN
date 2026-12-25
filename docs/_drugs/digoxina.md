---
layout: default
title: Digoxina
parent: Solo predicción del modelo (L5)
nav_order: 329
evidence_level: L5
indication_count: 5
drugbank_id: DB00390
monitor_inn: "Digoxin"
predicted_indications: ["Prinzmetal angina", "duodenal obstruction", "duodenal ulcer (disease)", "duodenogastric reflux", "hypoalphalipoproteinemia"]
last_modified_at: 2026-12-25
description: "Digoxina: nueva indicación predicha, Angina de Prinzmetal (Prinzmetal angina) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 4 (comercializadas: 4)"
---

# Digoxina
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

## Digoxina: Angina de Prinzmetal (Prinzmetal angina)
{: .text-alpha }

## Resumen en Una Frase

Digoxina es un glucósido cardiotónico que actúa inhibiendo la Na+/K+-ATPasa.
El modelo TxGNN predice que podría ser efectiva para **Angina de Prinzmetal (Prinzmetal angina)**, pero **no hay ensayos clínicos** y solo se recuperó **1 publicación** (una revisión general sobre cronofarmacología antihipertensiva) que no estudia directamente esta enfermedad, por lo que la predicción carece de respaldo real.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Angina de Prinzmetal (Prinzmetal angina) |
| Puntaje de Predicción TxGNN | 0.9981 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 4 de 4) |
| Número de Autorizaciones | 4 (comercializadas: 4) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Digoxina (traducción no oficial): «Todas las acciones de la digoxina están mediadas por sus efectos sobre la Na-K ATPasa. Esta enzima, la «bomba de sodio», se encarga de mantener el medio intracelular en todo el organismo, desplazando los iones sodio hacia el exterior de las células y los iones potasio hacia su interior.» Texto original en inglés: "All of digoxin’s actions are mediated through its effects on Na-K ATPase. This enzyme, the “sodium pump,” is responsible for maintaining the intracellular milieu throughout the body by moving sodium ions out of and potassium ions into cells." ([DailyMed: Lanoxin (digoxin) prescribing information, Covis Pharma US, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9ec84cac-6ecc-43dc-8006-6ccc029e2707), versión del 2025-10-17; consultado el 2026-12-21). Según la información conocida, la digoxina inhibe la Na+/K+-ATPasa, lo que eleva el calcio intracelular y aumenta la contractilidad del miocardio.

La angina de Prinzmetal (vasoespástica) se debe a un espasmo de las arterias coronarias, y su tratamiento habitual son los antagonistas del calcio y los nitratos. Un aumento del calcio intracelular en el músculo liso vascular tendería a favorecer la vasoconstricción, por lo que el mecanismo no respalda un beneficio y podría sugerir un riesgo.

Por ello, el puntaje elevado de TxGNN probablemente sea un artefacto del modelo, sin un mecanismo plausible que lo sustente. La predicción debe tratarse como una hipótesis sin fundamento mecanístico.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [10736610](https://pubmed.ncbi.nlm.nih.gov/10736610/) | 1999 | Revisión | Acta physiologica et pharmacologica Bulgarica | Revisión sobre cronofarmacología y ritmos circadianos en el tratamiento antihipertensivo; no estudia la digoxina ni la angina de Prinzmetal |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 23850 | DIGOXINA TEOFARMA 0,25 mg COMPRIMIDOS | COMPRIMIDO | Teofarma S.R.L. | Comercializada |
| 34566 | DIGOXINA KERN PHARMA 0,25 mg COMPRIMIDOS | COMPRIMIDO | Kern Pharma S.L. | Comercializada |
| 34753 | DIGOXINA KERN PHARMA 0,25 mg/ml SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Kern Pharma S.L. | Comercializada |
| 34755 | LANACORDIN PEDIATRICO | SOLUCIÓN ORAL | Kern Pharma S.L. | Comercializada |

Se muestran las 4 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-digoxina-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de LANACORDIN PEDIATRICO (número de registro 34755), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Insuficiencia cardíaca:
> Lanacordin Pediátrico está indicado en el tratamiento de insuficiencia cardíaca crónica donde el problema principal es la disfunción sistólica. El mayor beneficio terapéutico se obtiene en pacientes con dilatación ventricular.

Fuente: [LANACORDIN PEDIATRICO — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/34755/FT_34755.html), sección 4.1 Indicaciones terapéuticas; número de registro 34755; ficha técnica actualizada: 2026-10-22; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-digoxina-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existen ensayos clínicos ni estudios que evalúen la digoxina en la angina de Prinzmetal, y el mecanismo conocido (aumento del calcio intracelular) podría incluso agravar el vasoespasmo coronario. La evidencia se limita a la predicción del modelo (nivel L5).

**Para avanzar se necesita:**
- Datos del prospecto de la AEMPS sobre advertencias y contraindicaciones
- Datos detallados del mecanismo de acción (MOA)
- Una revisión mecanística que descarte el riesgo de vasoconstricción coronaria
- Estudios preclínicos o clínicos que evalúen directamente la digoxina en la angina vasoespástica

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Lanoxin (digoxin) prescribing information, Covis Pharma US, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9ec84cac-6ecc-43dc-8006-6ccc029e2707) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Lanoxin (digoxin) prescribing information, Covis Pharma US, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9ec84cac-6ecc-43dc-8006-6ccc029e2707) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de LANACORDIN PEDIATRICO | Sección con fuente añadida | [LANACORDIN PEDIATRICO — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/34755/FT_34755.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

