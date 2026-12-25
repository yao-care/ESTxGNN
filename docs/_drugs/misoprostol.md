---
layout: default
title: Misoprostol
parent: Solo predicción del modelo (L5)
nav_order: 534
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
description: "Misoprostol: nueva indicación predicha, Amenorrea (nivel de evidencia L5). Indicación original: No disponible en los datos compilados (los textos de indicación de la…"
monitor_inn: "MISOPROSTOL"
predicted_indications: ["amenorrhea (disease)", "atypical coarctation of aorta"]
---

# Misoprostol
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

## Misoprostol: De Indicación Original No Especificada a Amenorrea
{: .text-alpha }

## Resumen en Una Frase

Misoprostol es un análogo de la prostaglandina E1 comercializado en España con cinco autorizaciones vigentes. Los datos compilados para este informe no incluyen el texto de su indicación original.
El modelo TxGNN predice que podría ser efectivo para **amenorrea**, pero no hay ensayos clínicos registrados y solo **7 publicaciones** de relación indirecta (aborto médico, aborto retenido, sangrado uterino anormal). La evidencia es esencialmente solo predicción del modelo.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los datos compilados (los textos de indicación de las autorizaciones están vacíos) |
| Nueva Indicación Predicha | Amenorrea |
| Puntaje de Predicción TxGNN | 0,9964 |
| Nivel de Evidencia | L5 (según la clasificación de los datos compilados; estrictamente, la evidencia directa corresponde a L5) |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 5 de 6; autorizadas no comercializadas: 1) |
| Número de Autorizaciones | 6 (comercializadas: 5) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para diclofenac sodium and misoprostol (combinación que contiene Misoprostol) (traducción no oficial): «Misoprostol El misoprostol es un análogo sintético de la PGE1 con propiedades antisecretoras gástricas y protectoras de la mucosa. El misoprostol puede aumentar la producción de bicarbonato y de moco, pero se ha demostrado que esto ocurre con dosis de 200 mcg y superiores, que también son antisecretoras.» Texto original en inglés: "Misoprostol Misoprostol is a synthetic PGE1 analog with gastric antisecretory and mucosal protective properties. Misoprostol can increase bicarbonate and mucus production, but it has been shown at doses 200 mcg and above that are also antisecretory." ([DailyMed: diclofenac sodium and misoprostol prescribing information, Mylan Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a7701e8c-4e16-4165-8b83-de2c08d5ded3), versión del 2026-08-31; consultado el 2026-11-19). Según la información conocida, misoprostol es un análogo de la prostaglandina E1 que induce contracciones uterinas y maduración cervical, y se utiliza para inducir la menstruación o evacuar el útero.

El vínculo con la amenorrea es plausible solo en contextos en los que se busca inducir sangrado, como el fallo precoz del embarazo o la amenorrea relacionada con el embarazo. Misoprostol **no** trata las causas subyacentes de la amenorrea (hipotalámicas, hipofisarias, ováricas o anatómicas).

El puntaje tan alto de TxGNN (0,9964) es una predicción computacional sin respaldo clínico directo. La literatura recuperada trata del aborto médico, el aborto retenido y el sangrado uterino anormal. Por ello la asociación es indirecta y probablemente refleja la amenorrea del embarazo más que una verdadera indicación terapéutica.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [27678099](https://pubmed.ncbi.nlm.nih.gov/27678099/) | 2017 | ECA | Reprod Sci | 744 mujeres con embarazo ultra temprano (amenorrea ≤35 días): mifepristona a dosis baja más misoprostol autoadministrado para aborto médico; evalúa eficacia, seguridad y aceptabilidad |
| [25394644](https://pubmed.ncbi.nlm.nih.gov/25394644/) | 2015 | ECA (dosis-respuesta) | Reprod Sci | 2500 mujeres con embarazo ultra temprano; dosis decrecientes de mifepristona (150 a 50 mg) seguidas de 200 µg de misoprostol oral; variable principal: aborto completo sin cirugía |
| [29974571](https://pubmed.ncbi.nlm.nih.gov/29974571/) | 2018 | Cohorte | J Obstet Gynaecol Res | Seguridad y eficacia de mifepristona a dosis baja con misoprostol autoadministrado para la interrupción del embarazo temprano |
| [26405260](https://pubmed.ncbi.nlm.nih.gov/26405260/) | 2015 | Cohorte | Hum Reprod | Prevención de embarazo no deseado con mifepristona a dosis baja y misoprostol antes de la menstruación esperada |
| [26001691](https://pubmed.ncbi.nlm.nih.gov/26001691/) | 2015 | Revisión | J Obstet Gynaecol Can | Ablación endometrial en el manejo del sangrado uterino anormal |
| [1486304](https://pubmed.ncbi.nlm.nih.gov/1486304/) | 1992 | Revisión | BMJ | Manejo médico del aborto retenido y del embarazo anembrionario |
| [37113350](https://pubmed.ncbi.nlm.nih.gov/37113350/) | 2023 | Reporte de caso/revisión | Cureus | Hígado graso agudo del embarazo con amenorrea como síntoma; relación solo tangencial con misoprostol |

*Nota: la clasificación del tipo de estudio proviene de los datos compilados; los estudios de mifepristona más misoprostol se describen como ECA según sus títulos. Todos los trabajos se refieren a amenorrea gestacional, no a tratamiento de la amenorrea patológica.*

---

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 69683 | MISOFAR 200 microgramos COMPRIMIDOS VAGINALES | COMPRIMIDO VAGINAL | Laboratorios Bial S.A. | Comercializada |
| 85394 | ANGUSTA 25 MICROGRAMOS COMPRIMIDOS | COMPRIMIDO | Norgine B.V. | Comercializada |
| 58403 | CYTOTEC 200 MICROGRAMOS COMPRIMIDOS | COMPRIMIDO | Pfizer S.L. | Comercializada |
| 77146 | MISOONE 400 MICROGRAMOS COMPRIMIDOS | COMPRIMIDO | Exelgyn | Comercializada |
| 69682 | MISOFAR 25 microgramos COMPRIMIDOS VAGINALES | COMPRIMIDO VAGINAL | Laboratorios Bial S.A. | Comercializada |
| 91614 | GYXINY 25 MICROGRAMOS COMPRIMIDOS | COMPRIMIDO | Afyx Therapeutics A/S | Autorizada, no comercializada |

Se muestran las 6 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

---

<!-- review:begin es-lsmpc-20261225-misoprostol-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de MISOFAR 200 microgramos COMPRIMIDOS VAGINALES (número de registro 69683), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Misofar 200 es un análogo sintético de la prostaglandina E1 que está indicado:
> - para la dilatación del cérvix de útero no grávido previa a una histeroscopia u otros procedimientos ginecológicos que requieran acceder a la cavidad uterina.
> - para el tratamiento del aborto espontáneo o inducido incompleto sin complicaciones, en monoterapia o asociado con mifepristona.

Fuente: [MISOFAR 200 microgramos COMPRIMIDOS VAGINALES — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/69683/FT_69683.html), sección 4.1 Indicaciones terapéuticas; número de registro 69683; ficha técnica actualizada: 2026-07-20; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-misoprostol-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no texto del prospecto)**: el grafo de conocimiento TxGNN (PrimeKG) asocia misoprostol con contraindicación en: hipertensión, enfermedad hepática e insuficiencia hepática, lesión hepática inducida por fármacos, enfermedad de la vesícula biliar, insuficiencia cardíaca congestiva, enfermedad cardiovascular y cardíaca, infarto de miocardio y trombosis coronaria, ictus y enfermedad cerebrovascular, infarto cerebral, enfermedad inflamatoria intestinal, asma (incluidas formas intrínseca y alérgica), úlcera péptica activa, trastornos de la coagulación, hemoglobinopatías, anemia (incluida la macrocítica), abuso o dependencia de sustancias y meningitis no infecciosa. Deben verificarse con el prospecto oficial.
- **Interacciones farmacológicas** (100 interacciones detectadas; principales):
  - **Mayor**: dinoprostona (tópica).
  - **Moderada**: óxido de magnesio, hidróxido de magnesio, carbonato de magnesio, magaldrato y quinapril.
  - **Leve**: citrato de sodio, hidróxido de aluminio, carbonato de calcio, bicarbonato de sodio y naproxeno.
  - Otras (goserelina, ciclosporina, valsartán, ramipril, lorazepam, entre otras) tienen nivel no clasificado.

No se dispone del texto de advertencias y contraindicaciones del prospecto de la AEMPS; debe consultarse para la información de seguridad completa.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el puntaje computacional; no hay ensayos clínicos y la literatura trata de la amenorrea del embarazo, no de una indicación terapéutica real. El mecanismo no respalda el tratamiento de las causas de la amenorrea y el perfil de contraindicaciones del grafo es amplio.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de la AEMPS (advertencias, contraindicaciones e indicaciones aprobadas), que es un requisito bloqueante.
- Completar los datos del mecanismo de acción.
- Definir qué tipo de amenorrea se pretende tratar y aclarar si la predicción refleja solo la amenorrea gestacional.
- Realizar una revisión de la literatura dirigida y, si procede, estudios clínicos específicos.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: diclofenac sodium and misoprostol prescribing information, Mylan Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a7701e8c-4e16-4165-8b83-de2c08d5ded3) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de MISOFAR 200 microgramos COMPRIMIDOS VAGINALES | Sección con fuente añadida | [MISOFAR 200 microgramos COMPRIMIDOS VAGINALES — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/69683/FT_69683.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

