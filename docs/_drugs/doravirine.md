---
layout: default
title: Doravirine
parent: Solo predicción del modelo (L5)
nav_order: 261
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "Doravirine"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
description: "Doravirine: nueva indicación predicha, Síndrome de inmunodeficiencia adquirida felina (feline acquired immunodeficiency syndrome) (nivel de evidencia L5). Indicación original: No consta en los datos …"
---

# Doravirine
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **3** 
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

## Doravirine: Síndrome de inmunodeficiencia adquirida felina (feline acquired immunodeficiency syndrome)
{: .text-alpha }

## Resumen en Una Frase

Doravirina es un inhibidor no nucleosídico de la transcriptasa inversa (ITINN), utilizado originalmente para el tratamiento de la infección por VIH y el SIDA.
El modelo TxGNN predice que podría ser efectivo para el **síndrome de inmunodeficiencia adquirida felina**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden directamente esta predicción.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Síndrome de inmunodeficiencia adquirida felina (feline acquired immunodeficiency syndrome) |
| Puntaje de Predicción TxGNN | 0.9993 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Doravirine (traducción no oficial): «La doravirina es un fármaco antirretroviral. […] La doravirina es un inhibidor no nucleosídico de la transcriptasa inversa del VIH-1 de tipo piridinona, e inhibe la replicación del VIH-1 mediante la inhibición no competitiva de la transcriptasa inversa (RT) del VIH-1. La concentración inhibitoria al 50 % (IC 50 ) de la doravirina para la polimerización del ADN dependiente de ARN de la RT recombinante del VIH-1 de tipo salvaje en un ensayo bioquímico fue de 12,2±2,0 nM (n=3).» Texto original en inglés: "Doravirine is an antiretroviral drug. […] Doravirine is a pyridinone non-nucleoside reverse transcriptase inhibitor of HIV-1 and inhibits HIV-1 replication by non-competitive inhibition of HIV-1 reverse transcriptase (RT). The inhibitory concentration at 50% (IC 50 ) of doravirine for RNA-dependent DNA polymerization of recombinant wild-type HIV-1 RT in a biochemical assay was 12.2±2.0 nM (n=3)." ([DailyMed: Pifeltro (doravirine) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ff06e5cc-f47a-4779-816b-0e5b13e88a25), versión del 2026-07-09; consultado el 2026-11-19). Según la información conocida, doravirina pertenece a la clase de los inhibidores no nucleosídicos de la transcriptasa inversa (ITINN), con actividad comprobada frente al VIH-1. Su eficacia en la infección por VIH está establecida, y en los datos de CIMA (AEMPS) consta como PIFELTRO.

<!-- review:begin es-lic-20261201s-doravirine-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Su eficacia en la infección por VIH está establecida, y es un fármaco comercializado en España." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-doravirine-1 -->

El virus de la inmunodeficiencia felina (VIF) es un lentivirus emparentado con el VIH, lo que explica que el modelo asigne un puntaje alto por proximidad en la red de conocimiento a las indicaciones de VIH/SIDA. Sin embargo, esta cercanía refleja más una similitud entre enfermedades que una actividad demostrada del fármaco.

Existen razones para ser cautos: los ITINN suelen tener poca o ninguna actividad frente al VIF por diferencias en el bolsillo de unión de la transcriptasa inversa. Además, se trata de una indicación veterinaria, con escasa relevancia para el reposicionamiento en humanos. El puntaje elevado debe interpretarse como una señal del modelo y no como evidencia de eficacia.

### Otras predicciones del modelo

- **Infección por el virus de inmunodeficiencia simia (VIS)** (puntaje 0.9993): lentivirus de primates estrechamente relacionado con el VIH, pero los ITINN suelen ser inactivos frente al VIS y al VIH-2. Es una indicación de modelo animal/preclínica con escaso valor de reposicionamiento clínico.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Para la indicación principal (síndrome de inmunodeficiencia adquirida felina) actualmente no hay literatura relacionada disponible.

Para la segunda predicción (VIS), el modelo vinculó una publicación, que no aporta evidencia directa sobre doravirina:

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [31658118](https://pubmed.ncbi.nlm.nih.gov/31658118/) | 2020 | Revisión | Current Opinion in HIV and AIDS | Analiza el papel potencial de islatravir, un inhibidor de la translocación de la transcriptasa inversa (fármaco distinto), en el tratamiento y la prevención del VIH-1 |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1181332001 | PIFELTRO 100 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Merck Sharp & Dohme B.V. | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-doravirine-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de PIFELTRO 100 MG COMPRIMIDOS RECUBIERTOS CON PELICULA (número de registro 1181332001), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Pifeltro está indicado, en combinación con otros medicamentos antirretrovirales, para el tratamiento de adultos y adolescentes a partir de 12 años con un peso de al menos 35 kg infectados por el virus de la inmunodeficiencia humana de tipo 1 (VIH-1) sin evidencia pasada o presente de resistencia a inhibidores de la transcriptasa inversa no nucleósidos (ITINN) (ver las secciones 4.4 y 5.1).

Fuente: [PIFELTRO 100 MG COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1181332001/FT_1181332001.html), sección 4.1 Indicaciones terapéuticas; número de registro 1181332001; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-doravirine-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 59 interacciones conocidas. Entre las de la muestra compilada destacan:
  - **Mayores**: dexametasona y lumacaftor.
  - **Moderadas**: fenilbutirato de glicerol, metreleptina, troglitazona, deferasirox, praziquantel y griseofulvina.
  - **Menores**: aprepitant, cimetidina, claritromicina, clotrimazol, miconazol, cobicistat, ticagrelor, ivacaftor, zafirlukast, cloranfenicol, eritromicina y fluconazol.

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo (nivel L5), sin ensayos clínicos ni literatura directa. Además, los ITINN suelen carecer de actividad frente a lentivirus no humanos, y la indicación principal es veterinaria, con escasa relevancia para el reposicionamiento en humanos.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (MOA) del fármaco.
- Advertencias y contraindicaciones del prospecto de la AEMPS, así como el texto de la indicación autorizada.
- Estudios in vitro de actividad de doravirina frente a VIF/VIS para validar la señal del modelo.
- Evaluar si existe interés real en una indicación veterinaria, o priorizar otras predicciones con mayor plausibilidad clínica.
- Revisión de las interacciones farmacológicas (especialmente las mayores) si se avanzara hacia cualquier uso adicional.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Pifeltro (doravirine) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ff06e5cc-f47a-4779-816b-0e5b13e88a25) |
| 2026-12-01 | «comercializado en España» → consta en CIMA (PIFELTRO) | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de PIFELTRO 100 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | Sección con fuente añadida | [PIFELTRO 100 MG COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1181332001/FT_1181332001.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

