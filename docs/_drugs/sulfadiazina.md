---
layout: default
title: Sulfadiazina
parent: Solo predicción del modelo (L5)
nav_order: 992
evidence_level: L5
indication_count: 2
drugbank_id: DB00359
monitor_inn: "Sulfadiazine"
predicted_indications: ["pneumocystosis", "punctate epithelial keratoconjunctivitis"]
last_modified_at: 2026-12-25
description: "Sulfadiazina: nueva indicación predicha, Neumocistosis (pneumocystosis) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 1 (comercializadas: 1)"
---

# Sulfadiazina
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

## Sulfadiazina: Neumocistosis (pneumocystosis)
{: .text-alpha }

## Resumen en Una Frase

Sulfadiazina es una sulfonamida con una autorización vigente en España. El modelo TxGNN predice que podría ser efectiva para **neumocistosis (pneumocystosis)**, pero actualmente no hay ensayos clínicos registrados y la literatura compilada (**19 publicaciones**) es en su mayoría de revisión, de contexto general o sobre otros agentes, con un único estudio experimental en animales que evalúa directamente la sulfadiazina frente a *Pneumocystis*.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Neumocistosis (pneumocystosis) |
| Puntaje de Predicción TxGNN | 0.9939 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Sulfadiazina (traducción no oficial): «Las sulfonamidas sistémicas son agentes bacteriostáticos que tienen un espectro de actividad similar. Las sulfonamidas inhiben de forma competitiva la síntesis bacteriana de ácido fólico (ácido pteroilglutámico) a partir del ácido aminobenzoico. Las cepas resistentes son capaces de utilizar precursores del ácido fólico o ácido fólico preformado.» Texto original en inglés: "The systemic sulfonamides are bacteriostatic agents having a similar spectrum of activity. Sulfonamides competitively inhibit bacterial synthesis of folic acid (pteroylglutamic acid) from aminobenzoic acid. Resistant strains are capable of utilizing folic acid precursors or preformed folic acid." ([DailyMed: sulfadiazine prescribing information, Chartwell RX, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6032d6f7-cbce-4e5d-841c-a1e24b616f91), versión del 2024-09-24; consultado el 2026-12-21). Según la información conocida, la sulfadiazina pertenece a la clase de las sulfonamidas, antimicrobianos que interfieren con la síntesis del ácido fólico de los microorganismos.

Esta lógica se apoya en un estudio experimental incluido en la literatura (Walzer et al., 1988), realizado en ratas inmunodeprimidas. En él, las sulfonamidas (sulfametoxazol, sulfadiazina y sulfadoxina) y la dapsona, usadas solas, mostraron una actividad elevada frente a *Pneumocystis carinii*. Esto sugiere que la inhibición de la síntesis de folatos es una vía plausible para esta infección. Este dato es preclínico y no demuestra eficacia en pacientes.

Otras publicaciones describen el contexto clínico de la neumonía por *Pneumocystis* en pacientes con sida e inmunodeprimidos, y el uso de sulfadiazina combinada con pirimetamina en toxoplasmosis. Sin embargo, el tratamiento de referencia citado para la neumonía por *Pneumocystis* es trimetoprim-sulfametoxazol, no la sulfadiazina sola.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

La clasificación formal de las publicaciones está pendiente. La tabla siguiente resume las más relevantes según su título y resumen.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [3258144](https://pubmed.ncbi.nlm.nih.gov/3258144/) | 1988 | Estudio experimental (animal) | Antimicrob Agents Chemother | Las sulfonamidas, incluida la sulfadiazina, y la dapsona fueron muy activas contra *P. carinii* en ratas inmunodeprimidas; añadir un inhibidor de la DHFR no mejoró la eficacia |
| [7355683](https://pubmed.ncbi.nlm.nih.gov/7355683/) | 1980 | Revisión | Am Fam Physician | Resume los antiparasitarios de elección; trimetoprim-sulfametoxazol para neumonía por *Pneumocystis* |
| [2121456](https://pubmed.ncbi.nlm.nih.gov/2121456/) | 1990 | Revisión | Drugs | Terapia y profilaxis de infecciones por protozoos sistémicos, incluida *P. carinii* |
| [2996829](https://pubmed.ncbi.nlm.nih.gov/2996829/) | 1985 | Revisión | Clin Pharm | Tratamiento de complicaciones infecciosas del sida; la neumonía por *P. carinii* es la más frecuente |
| [7909657](https://pubmed.ncbi.nlm.nih.gov/7909657/) | 1994 | Revisión | Ann Intern Med | Avances en el manejo de infecciones oportunistas asociadas al sida |
| [2011633](https://pubmed.ncbi.nlm.nih.gov/2011633/) | 1991 | Revisión | Primary Care | Infecciones parasitarias en sida; la neumonía por *P. carinii* es la infección oportunista más común |
| [21273373](https://pubmed.ncbi.nlm.nih.gov/21273373/) | 2011 | Estudio retrospectivo | J Med Microbiol | Epidemiología de la neumonía por *Pneumocystis* en China durante cinco décadas (2351 casos) |
| [7598298](https://pubmed.ncbi.nlm.nih.gov/7598298/) | 1995 | Estudio clínico | Ann Intern Med | Mantenimiento con sulfadiazina-pirimetamina dos veces por semana para prevenir la recaída de encefalitis toxoplásmica en sida (otra enfermedad) |
| [2958710](https://pubmed.ncbi.nlm.nih.gov/2958710/) | 1987 | Estudio clínico | N Engl J Med | Trimetrexato con leucovorina en 49 pacientes con sida y neumonía por *Pneumocystis* (otro fármaco) |
| [2966985](https://pubmed.ncbi.nlm.nih.gov/2966985/) | 1988 | Revisión | Semin Oncol | Trimetrexato más leucovorina para neumonía por *P. carinii* (otro fármaco) |

Las demás publicaciones recuperadas tratan sobre toxoplasmosis, infecciones del sistema nervioso central en VIH, nefrotoxicidad de antiinfecciosos o hipouricemia con trimetoprim-sulfametoxazol, y no abordan directamente la sulfadiazina en neumocistosis.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 06960 | SULFADIAZINA REIG JOFRE 500 MG COMPRIMIDOS | COMPRIMIDO | Laboratorio Reig Jofre, S.A. | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-sulfadiazina-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de SULFADIAZINA REIG JOFRE 500 MG COMPRIMIDOS (número de registro 06960), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Infecciones por neumococo, meningococo, estreptococo, bacilo de Friedlaender, H. influenza y demás tributarias de la sulfamidoterapia general.

Fuente: [SULFADIAZINA REIG JOFRE 500 MG COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/06960/FT_06960.html), sección 4.1 Indicaciones terapéuticas; número de registro 06960; ficha técnica actualizada: 2025-05-22; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-sulfadiazina-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad. Como referencia general, la literatura recuperada señala que los antiinfecciosos pueden causar nefrotoxicidad, incluida la de tipo tubulo-obstructivo por precipitación del fármaco, un efecto descrito con las sulfonamidas.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
El puntaje de TxGNN es alto (0,9939), pero no hay ensayos clínicos y la única evidencia directa es un estudio preclínico en ratas. Los tratamientos de referencia para la neumocistosis se basan en otros fármacos. Ningún estudio citado evalúa la sulfadiazina sola en pacientes con neumocistosis, por lo que el nivel de evidencia se limita a L4 por el estudio preclínico.

**Para avanzar se necesita:**
- Estudios clínicos o series de casos que evalúen la sulfadiazina frente a la neumocistosis en humanos, comparada con el trimetoprim-sulfametoxazol
- Datos del mecanismo de acción del fármaco
- Información de seguridad completa (advertencias y contraindicaciones) a partir del prospecto
- Revisión de la clasificación de la literatura, que sigue pendiente

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: sulfadiazine prescribing information, Chartwell RX, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6032d6f7-cbce-4e5d-841c-a1e24b616f91) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: sulfadiazine prescribing information, Chartwell RX, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6032d6f7-cbce-4e5d-841c-a1e24b616f91) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de SULFADIAZINA REIG JOFRE 500 MG COMPRIMIDOS | Sección con fuente añadida | [SULFADIAZINA REIG JOFRE 500 MG COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/06960/FT_06960.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

