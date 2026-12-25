---
layout: default
title: Pravastatina
parent: Solo predicción del modelo (L5)
nav_order: 866
evidence_level: L5
indication_count: 6
drugbank_id: DB00175
monitor_inn: "Pravastatin"
predicted_indications: ["HIV infectious disease", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "hypoalphalipoproteinemia", "cholesterol-ester transfer protein deficiency"]
last_modified_at: 2026-12-25
description: "Pravastatina: nueva indicación predicha, Infección por VIH (HIV infectious disease) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: al menos 20"
---

# Pravastatina
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **6** 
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

## Pravastatina: Infección por VIH (HIV infectious disease)
{: .text-alpha }

## Resumen en Una Frase

Pravastatina es una estatina de uso oral, comercializada en España en múltiples presentaciones genéricas y de marca.
El modelo TxGNN predice que podría ser útil para la **infección por VIH (HIV infectious disease)**, con **13 ensayos clínicos** y **20 publicaciones** relacionados.
Sin embargo, casi toda esa evidencia estudia el manejo de los lípidos y el riesgo cardiovascular en personas con VIH, no un efecto antiviral de la pravastatina.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Infección por VIH (HIV infectious disease) |
| Puntaje de Predicción TxGNN | 0.9974 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 10; autorizadas no comercializadas: 1; revocadas o suspendidas: 9) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Pravastatina (traducción no oficial): «La pravastatina es un inhibidor reversible de la HMG-CoA reductasa, la enzima limitante de la velocidad que convierte la HMG-CoA en mevalonato, un precursor del colesterol.» Texto original en inglés: "Pravastatin is a reversible inhibitor of HMG-CoA reductase, the rate-limiting enzyme that converts HMG-CoA to mevalonate, a precursor of cholesterol." ([DailyMed: pravastatin sodium prescribing information, Glenmark Pharmaceuticals Inc., USA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6ca01de3-a0f9-4cfb-b36a-723c7c42e2a4), versión del 2026-12-03; consultado el 2026-12-21). Por su clase, la pravastatina inhibe la HMG-CoA reductasa, la enzima clave de la síntesis hepática de colesterol. Además de su efecto sobre los lípidos, las estatinas se han asociado con efectos sobre la inflamación y la función endotelial.

Estos efectos podrían ser relevantes en el VIH. Los estudios publicados describen que las personas con VIH tienen más inflamación, activación inmune y disfunción endotelial, además de más riesgo cardiovascular. La pravastatina tiene además una ventaja práctica: no depende principalmente del citocromo P450, lo que reduce algunas interacciones con antirretrovirales.

Esta cercanía clínica probablemente explica por qué el modelo asocia el fármaco con el VIH. No hay evidencia en los datos compilados de que la pravastatina actúe sobre el virus ni de que mejore el control de la infección. La predicción refleja más bien una relación de uso conjunto y de complicaciones metabólicas asociadas, y no demuestra eficacia antiviral.

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00006412](https://clinicaltrials.gov/study/NCT00006412) | Fase 3 | Completado | 630 | Fenofibrato vs. pravastatina en personas con VIH y alteraciones lipídicas: comparación de seguridad y eficacia |
| [NCT00227500](https://clinicaltrials.gov/study/NCT00227500) | Fase 4 | Completado | 40 | Pravastatina vs. placebo, doble ciego, en hiperlipidemia de pacientes con VIH tratados con inhibidores de la proteasa |
| [NCT00221754](https://clinicaltrials.gov/study/NCT00221754) | Fase 2 | Completado | 21 | Pravastatina en pacientes con VIH e hipercolesterolemia tratados con inhibidores de la proteasa |
| [NCT00117494](https://clinicaltrials.gov/study/NCT00117494) | Fase 4 | Completado | 86 | Rosuvastatina vs. pravastatina en dislipidemia de pacientes con VIH en tratamiento antirretroviral (ANRS 126) |
| [NCT00843661](https://clinicaltrials.gov/study/NCT00843661) | Fase 4 | Desconocido | 60 | Ezetimiba + fenofibrato vs. pravastatina en hiperlipidemia de pacientes con VIH |
| [NCT02841774](https://clinicaltrials.gov/study/NCT02841774) | Fase 2 | Completado | 10 | Pravastatina 40 mg vs. rosuvastatina en dosis altas en personas con VIH y cardiopatía coronaria |
| [NCT00982189](https://clinicaltrials.gov/study/NCT00982189) | No aplica | Completado | 37 | Estudio piloto de polipíldora para reducir el riesgo cardiovascular en personas con VIH |
| [NCT00630734](https://clinicaltrials.gov/study/NCT00630734) | Fase 4 | Completado | 32 | Interacción entre darunavir/ritonavir y pravastatina; influencia de polimorfismos de SLCO1B1 |
| [NCT00017758](https://clinicaltrials.gov/study/NCT00017758) | Fase 1 | Completado | 56 | Efecto de efavirenz y nelfinavir sobre los niveles de atorvastatina, pravastatina y simvastatina |
| [NCT00039663](https://clinicaltrials.gov/study/NCT00039663) | Fase 1 | Completado | 75 | Disfunción endotelial como factor de riesgo en personas con VIH |

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [28416195](https://pubmed.ncbi.nlm.nih.gov/28416195/) | 2017 | ECA | Lancet HIV | INTREPID: pitavastatina vs. pravastatina en adultos con VIH y dislipidemia (resultados a 12 y 52 semanas) |
| [16603852](https://pubmed.ncbi.nlm.nih.gov/16603852/) | 2006 | ECA | AIDS | Efecto de la pravastatina sobre composición corporal y marcadores cardiovasculares en hombres con VIH, frente a placebo |
| [18991624](https://pubmed.ncbi.nlm.nih.gov/18991624/) | 2008 | ECA abierto | Curr HIV Res | Rosuvastatina, pravastatina y atorvastatina en hipercolesterolemia de pacientes con VIH tratados con inhibidores de la proteasa |
| [28011249](https://pubmed.ncbi.nlm.nih.gov/28011249/) | 2017 | Estudio de intervención | C R Biol | Efecto de rosuvastatina o pravastatina sobre subfracciones de HDL en pacientes con VIH |
| [30174281](https://pubmed.ncbi.nlm.nih.gov/30174281/) | 2018 | Análisis de ECA | EBioMedicine | Efectos de las estatinas sobre vías cardiovasculares en VIH mediante proteómica, con datos de INTREPID |
| [25907504](https://pubmed.ncbi.nlm.nih.gov/25907504/) | 2015 | Revisión sistemática | Am J Cardiol | Utilidad de las estatinas en pacientes con VIH |
| [23703578](https://pubmed.ncbi.nlm.nih.gov/23703578/) | 2013 | Revisión | Clin Pharmacokinet | Interacciones entre estatinas e inhibidores de la proteasa antivirales |
| [32240298](https://pubmed.ncbi.nlm.nih.gov/32240298/) | 2020 | Estudio observacional | J Antimicrob Chemother | Manejo en la práctica real de las interacciones entre antirretrovirales y estatinas |
| [28364370](https://pubmed.ncbi.nlm.nih.gov/28364370/) | 2017 | Revisión | Am J Cardiovasc Drugs | Recomendaciones para manejar interacciones entre estatinas y medicamentos para el VIH |
| [27192322](https://pubmed.ncbi.nlm.nih.gov/27192322/) | 2016 | Revisión | Expert Opin Pharmacother | Tratamientos farmacológicos de los trastornos metabólicos relacionados con el VIH |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 81468 | PRAVASTATINA AUROVITAS 20 MG COMPRIMIDOS EFG | COMPRIMIDO | Aurovitas Spain, S.A.U. | Comercializada |
| 70376 | PRAVASTATINA KORHISPANA 10 mg COMPRIMIDOS EFG | COMPRIMIDO | Korhispana S.L. | Comercializada |
| 68535 | PRAVASTATINA QUALIGEN 10 mg COMPRIMIDOS EFG | COMPRIMIDO | Neuraxpharm Spain S.L. | Comercializada |
| 70154 | PRAVASTATINA CINFAMED 20 mg COMPRIMIDOS EFG | COMPRIMIDO | Laboratorios Cinfa S.A. | Comercializada |
| 67686 | PRAVASTATINA MABO 40 mg COMPRIMIDOS EFG | COMPRIMIDO | Mabo Farma S.A. | Comercializada |
| 81469 | PRAVASTATINA AUROVITAS 40 MG COMPRIMIDOS EFG | COMPRIMIDO | Aurovitas Spain, S.A.U. | Comercializada |
| 65939 | PRAVASTATINA KERN PHARMA 40 mg COMPRIMIDOS EFG | COMPRIMIDO | Kern Pharma S.L. | Comercializada |
| 69330 | PRAVASTATINA CODRAMOL10 mg COMPRIMIDOS EFG | COMPRIMIDO | Farmalider S.A. | Comercializada |
| 69792 | PRAVASTATINA TECNIGEN 20 mg COMPRIMIDOS EFG | COMPRIMIDO | Tecnimede España Industria Farmaceutica S.A. | Comercializada |
| 74542 | PRAVASTATINA TEVA-RATIO 40 mg COMPRIMIDOS EFG | COMPRIMIDO | Teva Pharma S.L.U. | Comercializada |

Se muestran 10 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

La pravastatina figura como **comercializada** en España. Hay varias autorizaciones vigentes de medicamentos con pravastatina como único principio activo, todas en forma de comprimidos. Otras autorizaciones aparecen canceladas o sin comercialización efectiva. El listado de autorizaciones consultado puede ser parcial.

<!-- review:begin es-lsmpc-20261225-pravastatina-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de PRAVASTATINA TEVA-RATIO 40 mg COMPRIMIDOS EFG (número de registro 74542), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Hipercolesterolemia
> Tratamiento de la hipercolesterolemia primaria o dislipemia mixta, junto con la dieta, cuando la respuesta a la dieta y a otros tratamientos no farmacológicos (p. ej., ejercicio, reducción de peso) es inadecuada.

Fuente: [PRAVASTATINA TEVA-RATIO 40 mg COMPRIMIDOS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/74542/FT_74542.html), sección 4.1 Indicaciones terapéuticas; número de registro 74542; ficha técnica actualizada: 2026-10-05; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-pravastatina-1 -->

## Consideraciones de Seguridad

- **Interacciones farmacológicas**: no hay interacciones registradas en la base de datos consultada. Los ensayos y la literatura sí documentan interacciones con antirretrovirales, en especial con inhibidores de la proteasa. Por ejemplo, darunavir/ritonavir puede aumentar los niveles de pravastatina, y la variabilidad depende en parte de polimorfismos del transportador SLCO1B1.
- **Efectos musculares**: la literatura sobre estatinas señala que pueden aparecer desde mialgias hasta rabdomiólisis grave, sobre todo cuando aumenta la exposición por interacciones.

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Los ensayos y publicaciones disponibles estudian la pravastatina en personas con VIH para controlar lípidos y riesgo cardiovascular. Ninguno evalúa un efecto sobre la infección por VIH en sí, por lo que el nivel de evidencia queda en L5. El puntaje alto del modelo (0,9974) no sustituye esa evidencia directa.

**Para avanzar se necesita:**
- Datos de mecanismo de acción que justifiquen un posible efecto sobre la infección por VIH y no solo sobre sus complicaciones metabólicas.
- Estudios con criterios de valoración virológicos o inmunológicos, como carga viral, recuento de CD4 y marcadores de activación inmune.
- Información de seguridad del prospecto (advertencias y contraindicaciones), hoy no disponible.
- Un plan de manejo de interacciones con antirretrovirales, en especial con inhibidores de la proteasa.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: pravastatin sodium prescribing information, Glenmark Pharmaceuticals Inc., USA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6ca01de3-a0f9-4cfb-b36a-723c7c42e2a4) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: pravastatin sodium prescribing information, Glenmark Pharmaceuticals Inc., USA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6ca01de3-a0f9-4cfb-b36a-723c7c42e2a4) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de PRAVASTATINA TEVA-RATIO 40 mg COMPRIMIDOS EFG | Sección con fuente añadida | [PRAVASTATINA TEVA-RATIO 40 mg COMPRIMIDOS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/74542/FT_74542.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

