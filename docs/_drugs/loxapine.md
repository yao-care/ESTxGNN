---
layout: default
title: Loxapine
parent: Solo predicción del modelo (L5)
nav_order: 489
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "Loxapine"
predicted_indications: ["retinal dystrophy with or without extraocular anomalies", "hydranencephaly (disease)", "myopia X-linked", "congenital disorder of glycosylation with defective fucosylation", "Charcot-Marie-Tooth disease, demyelinating, type 1G", "myopia 26, X-linked, female-limited", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "syndromic myopia", "atypical glycine encephalopathy"]
description: "Loxapine: nueva indicación predicha, Retinal dystrophy with or without extraocular anomalies (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 2 (comercializadas: 1; autorizadas no comercializadas: 1)"
---

# Loxapine
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **9** 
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

## Loxapine: Retinal dystrophy with or without extraocular anomalies
{: .text-alpha }

## Resumen en Una Frase

Loxapina es un antipsicótico de primera generación (dibenzoxazepina), originalmente utilizado en el tratamiento de la esquizofrenia, el trastorno bipolar y el trastorno afectivo mayor.
El modelo TxGNN predice que podría ser efectivo para la **distrofia retiniana con o sin anomalías extraoculares**, con **0 ensayos clínicos** registrados y **20 publicaciones** en los datos compilados.
Cabe señalar que el trastorno bipolar ya es una indicación original, por lo que esta predicción no constituye un reposicionamiento en sentido estricto.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Retinal dystrophy with or without extraocular anomalies |
| Puntaje de Predicción TxGNN | 0.9995 |
| Nivel de Evidencia | L5 (asignado por conocimiento externo; ver nota abajo) |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 2; autorizadas no comercializadas: 1) |
| Número de Autorizaciones | 2 (comercializadas: 1) |
| Decisión Recomendada | Proceed with Guardrails |

> **Nota sobre el nivel de evidencia:** los datos compilados no incluyen ensayos clínicos verificados. El nivel L1 se basa en los dos ensayos de Fase 3 con loxapina inhalada para la agitación en trastorno bipolar, conocidos externamente y citados solo de forma indirecta por las revisiones incluidas. Con los datos verificables, el nivel sería más prudente (L3, estudios de revisión).

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Loxapine (traducción no oficial): «Desde el punto de vista farmacológico, la loxapina es un antipsicótico cuyo mecanismo de acción exacto no se ha establecido. Sin embargo, se han observado cambios en el nivel de excitabilidad de las áreas inhibitorias subcorticales en varias especies animales, en asociación con manifestaciones de tranquilización como efectos calmantes y supresión de la conducta agresiva.» Texto original en inglés: "Pharmacologically, loxapine is an antipsychotic for which the exact mode of action has not been established. However, changes in the level of excitability of subcortical inhibitory areas have been observed in several animal species in association with such manifestations of tranquilization as calming effects and suppression of aggressive behavior." ([DailyMed: loxapine prescribing information, Chartwell RX, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3e412c36-66b0-444b-833b-cea79976844e), versión del 2026-11-03; consultado el 2026-11-19). Según la información conocida, loxapina es un antipsicótico de la clase de las dibenzoxazepinas. Los datos farmacológicos compilados indican afinidad por los receptores dopaminérgicos D2, D3 y D4, los serotoninérgicos 5-HT2A, 5-HT2C, 5-HT6 y 5-HT7, y el receptor histaminérgico H1, además del canal de potasio KNa1.1 (KCNT1).

El antagonismo dopaminérgico D2 y serotoninérgico 5-HT2A es coherente con los efectos antimaníacos y antiagitación. La esquizofrenia y el trastorno bipolar comparten sintomatología (psicosis, agitación), y los antipsicóticos se usan de forma establecida en los episodios maníacos.

La literatura se centra sobre todo en la formulación inhalada (Adasuve) para la agitación aguda asociada a trastorno bipolar o esquizofrenia. Esto es una indicación sintomática más acotada que la manía en general.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Se muestran 10 publicaciones representativas (de 20 disponibles). Todas son revisiones o análisis; ninguna es un ensayo clínico primario.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [27151529](https://pubmed.ncbi.nlm.nih.gov/27151529/) | 2016 | Revisión sistemática y metaanálisis | Human Psychopharmacology | Evalúa intervenciones farmacológicas a corto plazo para la agitación en esquizofrenia o trastorno bipolar |
| [22226343](https://pubmed.ncbi.nlm.nih.gov/22226343/) | 2012 | Análisis de tamaños de efecto de 2 ECA de Fase 3 | Int J Clin Pract | Describe la eficacia de loxapina inhalada en agitación asociada a esquizofrenia o trastorno bipolar |
| [23740380](https://pubmed.ncbi.nlm.nih.gov/23740380/) | 2013 | Revisión | CNS Drugs | Adasuve fue aprobado en EE. UU. y la UE para agitación aguda en bipolar o esquizofrenia; concentración máxima en unos 2 min; resume dos ECA doble ciego |
| [33460070](https://pubmed.ncbi.nlm.nih.gov/33460070/) | 2020 | Revisión | Acta Psychiatr Scand | Opciones basadas en evidencia para la manía bipolar y elección de estabilizador del ánimo y antipsicótico |
| [30721526](https://pubmed.ncbi.nlm.nih.gov/30721526/) | 2019 | Revisión | Drugs in R&D | Revisión de expertos sobre loxapina inhalada en agitación aguda en bipolar y esquizofrenia |
| [31496709](https://pubmed.ncbi.nlm.nih.gov/31496709/) | 2019 | Revisión | Neuropsychiatr Dis Treat | Seguridad, eficacia y aceptabilidad por parte del paciente de loxapina inhalada |
| [38301034](https://pubmed.ncbi.nlm.nih.gov/38301034/) | 2024 | Revisión | Prim Care Companion CNS Disord | Alternativas a la vía intramuscular para la agitación aguda en esquizofrenia y bipolar |
| [35913401](https://pubmed.ncbi.nlm.nih.gov/35913401/) | 2022 | Revisión | Expert Rev Neurother | Cincuenta años de experiencia con loxapina en la tranquilización rápida no coercitiva |
| [28208695](https://pubmed.ncbi.nlm.nih.gov/28208695/) | 2017 | Revisión clínica | Int J Mol Sci | Eficacia y tolerabilidad de loxapina inhalada en la agitación aguda en trastornos psiquiátricos |
| [30497838](https://pubmed.ncbi.nlm.nih.gov/30497838/) | 2019 | Estudio retrospectivo (41 pacientes) | Eur Neuropsychopharmacol | Loxapina inhalada redujo la agitación en 10 minutos en pacientes con trastorno de personalidad |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 113823002 | ADASUVE 9,1 MG POLVO PARA INHALACION (UNIDOSIS) | POLVO PARA INHALACIÓN (UNIDOSIS) | Ferrer Internacional S.A. | Comercializada |
| 113823004 | ADASUVE 9,1 MG POLVO PARA INHALACION (UNIDOSIS) | POLVO PARA INHALACIÓN (UNIDOSIS) | Ferrer Internacional S.A. | Autorizada, no comercializada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Las autorizaciones de la tabla corresponden al titular Ferrer Internacional S.A.

<!-- review:begin es-lic-20261201s-loxapine-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Ambas autorizaciones corresponden al titular Ferrer Internacional S.A. y están vigentes." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-loxapine-1 -->

<!-- review:begin es-lsmpc-20261225-loxapine-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ADASUVE 9,1 MG POLVO PARA INHALACION (UNIDOSIS) (número de registro 113823002), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> ADASUVE está indicado para el control rápido de la agitación de leve a moderada en pacientes adultos con esquizofrenia o trastorno bipolar. Los pacientes deben recibir tratamiento regular inmediatamente después de controlar los síntomas de agitación aguda.

Fuente: [ADASUVE 9,1 MG POLVO PARA INHALACION (UNIDOSIS) — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/113823002/FT_113823002.html), sección 4.1 Indicaciones terapéuticas; número de registro 113823002; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-loxapine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones y condiciones de riesgo (según el grafo de conocimiento, no según el prospecto):** epilepsia, hiperplasia benigna de próstata, abuso o dependencia de sustancias, carcinoma de mama femenino, enfermedad cardiovascular, cardiopatía, glaucoma, síndrome neuroléptico maligno, enfermedad de Alzheimer, discinesia tardía, discinesia linguo-facial-bucal e hiperprolactinemia (incluidas las formas familiar y adquirida, y el tumor hipofisario productor de prolactina).
- **Formulación inhalada:** riesgo de broncoespasmo, por lo que se restringe a pacientes sin enfermedad de las vías respiratorias (programa REMS en EE. UU.).
- **Interacciones farmacológicas:** se identificaron 9 registros, que corresponden a interacciones farmacodinámicas con dianas (receptores 5-HT2A, 5-HT2C, 5-HT6, 5-HT7, D2, D3, D4, H1 y KNa1.1), no a interacciones con otros fármacos. Se requiere revisión específica de la medicación concomitante, especialmente depresores del SNC y otros antipsicóticos.

Para las advertencias y contraindicaciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Loxapina ya tiene como indicación original el trastorno bipolar, y en los datos de CIMA (AEMPS) consta la formulación inhalada (ADASUVE), utilizada para la agitación asociada. La evidencia verificable en los datos son revisiones; el nivel L1 depende de ensayos de Fase 3 conocidos externamente, por lo que debe confirmarse.

<!-- review:begin es-lic-20261201s-loxapine-2 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Loxapina ya tiene como indicación original el trastorno bipolar, y la formulación inhalada está comercializada en España para la agitación asociada." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-loxapine-2 -->

**Para avanzar se necesita:**
- Verificar directamente los ensayos pivotales de Fase 3 de loxapina inhalada (registros y publicaciones primarias).
- Obtener el prospecto de la AEMPS (advertencias, contraindicaciones e indicación autorizada), ya que los textos de indicación están vacíos.
- Completar los datos del mecanismo de acción desde DrugBank.
- Definir criterios de exclusión por enfermedad respiratoria y un plan de monitorización de seguridad (broncoespasmo, sedación, efectos extrapiramidales, prolactina).
- Aclarar si la indicación objetivo es la manía en general o únicamente la agitación aguda asociada, ya que la evidencia disponible respalda sobre todo esta última.

---

### Nota sobre otras predicciones

Las otras nueve predicciones (rangos 2 a 10, p. ej., distrofia retiniana, hidranencefalia, miopía ligada al X, enfermedad de Charcot-Marie-Tooth tipo 1G) tienen puntajes TxGNN altos (≈0.9990), pero carecen de ensayos clínicos y de literatura, y no presentan un vínculo mecanístico plausible. Todas se clasifican como L5 con decisión **Hold**.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: loxapine prescribing information, Chartwell RX, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3e412c36-66b0-444b-833b-cea79976844e) |
| 2026-12-01 | «ambas vigentes» → solo titular | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-01 | «formulación inhalada comercializada» → consta en CIMA (ADASUVE) | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ADASUVE 9,1 MG POLVO PARA INHALACION (UNIDOSIS) | Sección con fuente añadida | [ADASUVE 9,1 MG POLVO PARA INHALACION (UNIDOSIS) — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/113823002/FT_113823002.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

