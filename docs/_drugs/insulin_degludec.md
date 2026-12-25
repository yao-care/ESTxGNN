---
layout: default
title: Insulin Degludec
parent: Solo predicción del modelo (L5)
nav_order: 418
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
monitor_inn: "insulin degludec"
predicted_indications: ["autoimmune oophoritis", "opsismodysplasia", "thiamine-responsive dysfunction syndrome", "classic stiff person syndrome", "focal stiff limb syndrome"]
description: "Insulin Degludec: nueva indicación predicha, Autoimmune oophoritis (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 8 (comercializadas: 3; autorizadas no comercializadas: 5)"
---

# Insulin Degludec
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

## Insulin Degludec: Autoimmune oophoritis
{: .text-alpha }

## Resumen en Una Frase

Insulina degludec es una insulina basal de acción ultra larga, utilizada originalmente para el tratamiento de la diabetes mellitus y la cetoacidosis diabética.
El modelo TxGNN predice que podría ser efectiva para la **diabetes mellitus tipo 1**, con **43 ensayos clínicos** y **19 publicaciones** que actualmente respaldan esta dirección. Cabe señalar que esta predicción es prácticamente una indicación ya establecida (dentro o muy cerca de la ficha técnica) y no un reposicionamiento en sentido estricto.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Autoimmune oophoritis |
| Puntaje de Predicción TxGNN | 0.9923 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 3 de 8; autorizadas no comercializadas: 5) |
| Número de Autorizaciones | 8 (comercializadas: 3) |
| Decisión Recomendada | Proceed with Guardrails |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Insulin Degludec (traducción no oficial): «La actividad principal de la insulina, incluida TRESIBA, es la regulación del metabolismo de la glucosa. La insulina y sus análogos reducen la glucemia al estimular la captación periférica de glucosa, especialmente por el músculo esquelético y el tejido adiposo, y al inhibir la producción hepática de glucosa.» Texto original en inglés: "The primary activity of insulin, including TRESIBA, is regulation of glucose metabolism. Insulin and its analogs lower blood glucose by stimulating peripheral glucose uptake, especially by skeletal muscle and fat, and by inhibiting hepatic glucose production." ([DailyMed: Tresiba (insulin degludec) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e8ccd2f4-6ba9-4839-87f8-4742dc9b1c17), versión del 2024-02-22; consultado el 2026-11-19). Según la información conocida, la insulina degludec es un análogo de insulina basal de acción ultra larga que se une al receptor de insulina y reemplaza la insulina endógena deficiente. Su perfil farmacológico se caracteriza por una vida media de aproximadamente 25 horas y una duración de acción superior a 42 horas, con un efecto hipoglucemiante plano y estable.

La diabetes mellitus tipo 1 se caracteriza por la deficiencia absoluta de insulina, por lo que el mecanismo del fármaco es exactamente el mismo que en su uso original en diabetes mellitus.

Esto debe tenerse en cuenta al interpretar el informe: el valor de esta candidatura no reside en descubrir un nuevo uso, sino en confirmar con evidencia sólida una indicación ya respaldada.

---

## Evidencia de Ensayos Clínicos

Se muestran los ensayos más relevantes (de un total de 43 registrados), priorizando los que evalúan directamente la insulina degludec en diabetes tipo 1 y los de fases más avanzadas.

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT02034513](https://clinicaltrials.gov/study/NCT02034513) | Fase 3 | Completado | 501 | SWITCH 1: degludec vs. glargina (ambas con aspart) en diabetes tipo 1, estudio doble ciego cruzado de seguridad y eficacia |
| [NCT00978627](https://clinicaltrials.gov/study/NCT00978627) | Fase 3 | Completado | 548 | Degludec/aspart una vez al día vs. detemir más aspart en diabetes tipo 1 (BOOST T1) |
| [NCT01835431](https://clinicaltrials.gov/study/NCT01835431) | Fase 3 | Completado | 362 | Degludec/aspart vs. detemir en niños y adolescentes con diabetes tipo 1 |
| [NCT05463744](https://clinicaltrials.gov/study/NCT05463744) | Fase 3 | Completado | 692 | Insulina efsitora alfa semanal vs. degludec en diabetes tipo 1 con múltiples inyecciones diarias |
| [NCT02500706](https://clinicaltrials.gov/study/NCT02500706) | Fase 3 | Completado | 1108 | Insulina aspart de acción rápida vs. NovoRapid, ambas con degludec, en adultos con diabetes tipo 1 |
| [NCT02670915](https://clinicaltrials.gov/study/NCT02670915) | Fase 3 | Completado | 834 | Insulina aspart de acción rápida vs. NovoRapid, ambas con degludec, en niños y adolescentes |
| [NCT01569841](https://clinicaltrials.gov/study/NCT01569841) | Fase 3 | Completado | 24 | Degludec vs. glargina con monitorización continua de glucosa en diabetes tipo 1 |
| [NCT00612040](https://clinicaltrials.gov/study/NCT00612040) | Fase 2 | Completado | 178 | Dos formulaciones de degludec vs. glargina, con NovoRapid, en régimen basal-bolo durante 16 semanas |
| [NCT04075513](https://clinicaltrials.gov/study/NCT04075513) | Fase 4 | Completado | 343 | Glargina 300 U/ml vs. degludec 100 U/ml: tiempo en rango y variabilidad glucémica con monitorización continua |
| [NCT03838783](https://clinicaltrials.gov/study/NCT03838783) | Fase 4 | Desconocido | 30 | Degludec con infusión subcutánea continua en pacientes con diabetes tipo 1 que hacen ejercicio intenso |

Nota: varios ensayos de fase 3 (por ejemplo, los de LY900014 o los de insulina inhalada) utilizan degludec solo como insulina basal de fondo y no la evalúan directamente. Entre los 43 ensayos, además hay numerosos estudios de fase 1 farmacocinéticos y farmacodinámicos, así como estudios observacionales de práctica clínica real.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [39270686](https://pubmed.ncbi.nlm.nih.gov/39270686/) | 2024 | ECA | Lancet | QWINT-5: ensayo de fase 3 de no inferioridad de efsitora semanal frente a degludec diaria en adultos con diabetes tipo 1 |
| [37863084](https://pubmed.ncbi.nlm.nih.gov/37863084/) | 2023 | ECA | Lancet | ONWARDS 6: icodec semanal vs. degludec diaria en régimen basal-bolo en diabetes tipo 1 (fase 3a, abierto) |
| [36623517](https://pubmed.ncbi.nlm.nih.gov/36623517/) | 2023 | ECA | Lancet Diabetes Endocrinol | EXPECT: degludec vs. detemir (con aspart) en mujeres embarazadas con diabetes tipo 1, no inferioridad |
| [40903851](https://pubmed.ncbi.nlm.nih.gov/40903851/) | 2025 | ECA | Diabetes Obes Metab | Degludec precoz junto con infusión intravenosa de insulina vs. infusión sola en el manejo de la cetoacidosis diabética |
| [36763996](https://pubmed.ncbi.nlm.nih.gov/36763996/) | 2022 | Revisión sistemática / metaanálisis | Clin Ther | Eficacia y tolerabilidad de degludec frente a otros análogos basales de acción prolongada en diabetes tipo 1 y 2 |
| [40627908](https://pubmed.ncbi.nlm.nih.gov/40627908/) | 2025 | Revisión sistemática / metaanálisis | J Diabetes Complications | Comparación de degludec y efsitora en diabetes tipo 1 y 2 |
| [33662147](https://pubmed.ncbi.nlm.nih.gov/33662147/) | 2021 | Revisión sistemática | Cochrane Database Syst Rev | Insulinas análogas de acción (ultra)larga en diabetes tipo 1 |
| [29477399](https://pubmed.ncbi.nlm.nih.gov/29477399/) | 2018 | Revisión sistemática / metaanálisis en red | Value Health | Regímenes de insulina basal en adultos con diabetes tipo 1 |
| [35147781](https://pubmed.ncbi.nlm.nih.gov/35147781/) | 2022 | Estudio observacional | Acta Diabetol | Resultados del embarazo en mujeres con diabetes tipo 1 que usan degludec frente a otros análogos |
| [23620200](https://pubmed.ncbi.nlm.nih.gov/23620200/) | 2013 | Revisión | Drugs | Revisión del uso de degludec y degludec/aspart en el manejo de la diabetes mellitus |

---

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1120807007 | TRESIBA 100 UNIDADES/ML PENFILL SOLUCION INYECTABLE EN CARTUCHO | SOLUCIÓN INYECTABLE EN CARTUCHO | Novo Nordisk A/S | Comercializada |
| 112807004 | TRESIBA 100 UNIDADES/ML FLEXTOUCH SOLUCION INYECTABLE EN PLUMA PRECARGADA | SOLUCIÓN INYECTABLE | Novo Nordisk A/S | Comercializada |
| 112807013 | TRESIBA 200 UNIDADES/ML FLEXTOUCH SOLUCION INYECTABLE EN PLUMA PRECARGADA | SOLUCIÓN INYECTABLE EN PLUMA PRECARGADA | Novo Nordisk A/S | Comercializada |
| 112807004IP | TRESIBA 100 UNIDADES/ML SOLUCION INYECTABLE EN PLUMA PRECARGADA | SOLUCIÓN INYECTABLE | Novo Nordisk A/S | Autorizada, no comercializada |
| 112807004IP1 | TRESIBA 100 UNIDADES/ML SOLUCION INYECTABLE EN PLUMA PRECARGADA | SOLUCIÓN INYECTABLE | Novo Nordisk A/S | Autorizada, no comercializada |
| 114947003 | XULTOPHY 100 U/ML + 3,6 MG/ML SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE EN PLUMA PRECARGADA | Novo Nordisk A/S | Autorizada, no comercializada |
| 12806001 | RYZODEG 100 UNIDADES/ML SOLUCION INYECTABLE EN PLUMA PRECARGADA | SOLUCIÓN INYECTABLE EN PLUMA PRECARGADA | Novo Nordisk A/S | Autorizada, no comercializada |
| 112807013IP | TRESIBA 200 UNIDADES/ML FLEXTOUCH SOLUCION INYECTABLE EN PLUMA PRECARGADA | SOLUCIÓN INYECTABLE EN PLUMA PRECARGADA | Novo Nordisk A/S | Autorizada, no comercializada |

Se muestran las 8 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Las autorizaciones de la tabla son del titular Novo Nordisk A/S; XULTOPHY 100 U/ml + 3,6 mg/ml (nº 114947003, insulina degludec + liraglutida) y RYZODEG 100 unidades/ml (nº 12806001, insulina asparta + insulina degludec) son combinaciones, ambas en pluma precargada.

<!-- review:begin es-lic-20261124-insulin_degludec-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Hay 7 autorizaciones vigentes en total (todas monocomponente, ninguna cancelada), todas del titular Novo Nordisk A/S. Las dos restantes corresponden a XULTOPHY 100 U/ml + 3,6 mg/ml (112807004 no; nº 114947003) y RYZODEG 100 unidades/ml (nº 12806001), ambas en pluma precargada." Corregido: según CIMA (AEMPS), XULTOPHY (insulina degludec + liraglutida) y RYZODEG (insulina asparta + insulina degludec) son combinaciones. La tabla de Información de Mercado en España se genera desde el 2026-11-24 por programa a partir de los datos de CIMA (AEMPS) e incluye ambas. Actualizado el 2026-12-01: se retiran las cifras o el estado de las autorizaciones escritos en el texto; el estado actual figura en el Resumen rápido y en la tabla. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261124-insulin_degludec-1 -->

---

<!-- review:begin es-lsmpc-20261225-insulin_degludec-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TRESIBA 100 UNIDADES/ML PENFILL SOLUCION INYECTABLE EN CARTUCHO (número de registro 1120807007), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento de diabetes mellitus en adultos, adolescentes y niños a partir de 1 año.

Fuente: [TRESIBA 100 UNIDADES/ML PENFILL SOLUCION INYECTABLE EN CARTUCHO — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1120807007/FT_1120807007.html), sección 4.1 Indicaciones terapéuticas; número de registro 1120807007; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-insulin_degludec-1 -->

## Consideraciones de Seguridad

- **Interacciones farmacológicas**: se identificaron 351 posibles interacciones. Entre las más relevantes (nivel moderado) figuran:
  - Otros antidiabéticos: alogliptina, metformina, pioglitazona, albiglutida y alpelisib.
  - Simpaticomiméticos y agonistas beta: epinefrina, fenilefrina, pseudoefedrina, salbutamol y formoterol.
  - Corticoides y hormonas: hidrocortisona, estradiol, levonorgestrel y noretisterona.
  - Otros: acebutolol (betabloqueante, que puede enmascarar los síntomas de hipoglucemia), hidroclorotiazida, doxiciclina y etanol.
  - Nivel leve: hidrocortisona tópica y alclometasona tópica.

Para advertencias y contraindicaciones, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Existen múltiples ECA de fase 3 completados (por ejemplo, SWITCH 1 y BOOST T1), junto con ECA publicados en Lancet y metaanálisis que respaldan el uso de degludec en diabetes tipo 1, lo que corresponde a un nivel de evidencia L1. Dado que se trata de una indicación prácticamente ya establecida y no de un reposicionamiento genuino, las salvaguardas se centran en confirmar la ficha técnica y la seguridad.

**Para avanzar se necesita:**
- Obtener y revisar el prospecto de la AEMPS para confirmar el texto exacto de las indicaciones autorizadas, así como advertencias y contraindicaciones.
- Confirmar si la diabetes tipo 1 ya figura explícitamente en las indicaciones autorizadas en España.
- Completar los datos del mecanismo de acción desde DrugBank.
- Definir un plan de monitorización de hipoglucemia y de interacciones, especialmente con betabloqueantes y otros antidiabéticos.

**Otras predicciones del modelo (no recomendadas por ahora):** cooforitis autoinmune, opsismodisplasia, síndrome de disfunción sensible a la tiamina, síndrome de persona rígida clásico y síndrome de extremidad rígida focal.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Tresiba (insulin degludec) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e8ccd2f4-6ba9-4839-87f8-4742dc9b1c17) |
| 2026-12-01 | «todas monocomponente» → XULTOPHY y RYZODEG son combinaciones; «las dos restantes» (fuera de la tabla anterior) eliminado | Corregido (revisado el 2026-12-01; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TRESIBA 100 UNIDADES/ML PENFILL SOLUCION INYECTABLE EN CARTUCHO | Sección con fuente añadida | [TRESIBA 100 UNIDADES/ML PENFILL SOLUCION INYECTABLE EN CARTUCHO — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1120807007/FT_1120807007.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

