---
layout: default
title: Sofosbuvir
parent: Evidencia moderada (L3-L4)
nav_order: 741
evidence_level: L3
indication_count: 8
last_modified_at: 2026-12-25
monitor_inn: "SOFOSBUVIR"
predicted_indications: ["hepatitis B virus infection", "hepatitis E virus infection", "hepatitis, viral, animal", "hepatitis A virus infection", "Omsk hemorrhagic fever", "chronic hepatitis B virus infection", "Kyasanur forest disease", "HIV infectious disease"]
description: "Sofosbuvir: nueva indicación predicha, Infección por el virus de la hepatitis B (hepatitis B virus infection) (nivel de evidencia L3). En España, autorizaciones de la AEMPS: 1 (comercializadas: 1)"
---

# Sofosbuvir
{: .fs-9 }

Nivel de evidencia: **L3** | Indicaciones predichas: **8** 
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

## Sofosbuvir: Infección por el virus de la hepatitis B (hepatitis B virus infection)
{: .text-alpha }

## Resumen en Una Frase

Sofosbuvir es un antiviral de acción directa que actúa como inhibidor nucleotídico de la polimerasa de ARN viral NS5B.
El modelo TxGNN predice que podría ser útil en **infección por el virus de la hepatitis B (hepatitis B virus infection)**.
Esta dirección cuenta con **12 ensayos clínicos** y **19 publicaciones**, pero solo un ensayo de fase 2 pequeño, de un solo brazo, estudia directamente esta enfermedad. Por eso el nivel de evidencia es **L3**.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Infección por el virus de la hepatitis B (hepatitis B virus infection) |
| Puntaje de Predicción TxGNN | 0.9977 |
| Nivel de Evidencia | L3 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Sofosbuvir es un profármaco nucleotídico. Dentro de la célula se convierte en su trifosfato activo, que bloquea la polimerasa de ARN dependiente de ARN NS5B. Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Sofosbuvir (traducción no oficial): «El sofosbuvir es un antiviral de acción directa contra el virus de la hepatitis C. […] El sofosbuvir es un inhibidor de la ARN polimerasa dependiente de ARN NS5B del VHC, que es esencial para la replicación viral. El sofosbuvir es un profármaco nucleotídico que se metaboliza a nivel intracelular para formar el trifosfato análogo de uridina farmacológicamente activo (GS-461203), que puede ser incorporado al ARN del VHC por la polimerasa NS5B y actúa como terminador de cadena.» Texto original en inglés: "Sofosbuvir is a direct-acting antiviral agent against the hepatitis C virus. […] Sofosbuvir is an inhibitor of the HCV NS5B RNA-dependent RNA polymerase, which is essential for viral replication. Sofosbuvir is a nucleotide prodrug that undergoes intracellular metabolism to form the pharmacologically active uridine analog triphosphate (GS-461203), which can be incorporated into HCV RNA by the NS5B polymerase and acts as a chain terminator." ([DailyMed: Sovaldi (sofosbuvir) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=80beab2c-396e-4a37-a4dc-40fdb62859cf), versión del 2024-12-26; consultado el 2026-11-19).

El virus de la hepatitis B se replica de otra manera: usa una polimerasa con actividad de transcriptasa inversa dependiente de ADN. Por eso **no se espera una acción antiviral directa** de sofosbuvir sobre este virus. Los ensayos disponibles incluyen sobre todo a pacientes con coinfección por los virus de la hepatitis C y B. En ellos se vigila la reactivación del virus de la hepatitis B o la cinética del ADN viral y del HBsAg durante el tratamiento antiviral. No demuestran que sofosbuvir trate por sí mismo la infección por el virus de la hepatitis B.

El puntaje alto del modelo parece reflejar sobre todo la cercanía en la red de relaciones con enfermedades hepáticas virales, más que una base mecanística sólida. La señal clínica más directa es un estudio piloto de fase 2 con ledipasvir/sofosbuvir en personas con infección por el virus de la hepatitis B. En ese estudio se observó una reducción del HBsAg y del ADN viral, pero fue pequeño, sin grupo control y con beneficio no establecido.

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT03312023](https://clinicaltrials.gov/study/NCT03312023) | Fase 2 | Completado | 21 | Ledipasvir/sofosbuvir durante 12 semanas en personas con infección por el virus de la hepatitis B; estudio abierto de un solo brazo, el más directamente relevante |
| [NCT02555943](https://clinicaltrials.gov/study/NCT02555943) | Fase 2/3 | Completado | 23 | Antivirales de acción directa en coinfección C/B; evalúa la reactivación del virus de la hepatitis B durante el tratamiento |
| [NCT04997564](https://clinicaltrials.gov/study/NCT04997564) | Fase 4 | Desconocido | 120 | Sofosbuvir/velpatasvir con tenofovir alafenamida profiláctico en coinfección C/B; el agente activo frente al virus de la hepatitis B es el tenofovir |
| [NCT03186313](https://clinicaltrials.gov/study/NCT03186313) | Fase 3 | Completado | 72 | Combinación a dosis fija con sofosbuvir y daclatasvir en adultos egipcios con genotipo 4; la eficacia específica frente al virus de la hepatitis B no está clara |
| [NCT02483156](https://clinicaltrials.gov/study/NCT02483156) | Fase 2/3 | Completado | 80 | Sofosbuvir más ribavirina frente a una combinación a dosis única en genotipo 4; resultados sobre el virus de la hepatitis B poco claros |
| [NCT03549312](https://clinicaltrials.gov/study/NCT03549312) | Fase 4 | Desconocido | 25 | Cambio de tratamiento antirretroviral seguido de sofosbuvir/velpatasvir en coinfección VIH-VHC; el componente activo frente al virus de la hepatitis B es el tenofovir alafenamida |
| [NCT03261349](https://clinicaltrials.gov/study/NCT03261349) | Fase 2 | Desconocido | 21 | Estudio piloto con ledipasvir/sofosbuvir en linfoma B indolente asociado al virus de la hepatitis C; relevancia indirecta |
| [NCT02363517](https://clinicaltrials.gov/study/NCT02363517) | Fase 3 | Desconocido | 420 | Tratamiento comunitario en personas que se inyectan drogas; sin señal sobre el virus de la hepatitis B |

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [36045503](https://pubmed.ncbi.nlm.nih.gov/36045503/) | 2023 | Ensayo fase 2 abierto | J Med Virol | Ledipasvir/sofosbuvir 12 semanas en infección por el virus de la hepatitis B; evalúa el descenso de HBsAg y ADN viral |
| [35268497](https://pubmed.ncbi.nlm.nih.gov/35268497/) | 2022 | Cohorte | J Clin Med | Cinética del ADN viral y del HBsAg en coinfectados durante el tratamiento antiviral de acción directa |
| [42558970](https://pubmed.ncbi.nlm.nih.gov/42558970/) | 2026 | Estudio multicéntrico | J Clin Transl Hepatol | Seguridad y eficacia de sofosbuvir/velpatasvir con pretratamiento con tenofovir alafenamida en coinfección |
| [33523503](https://pubmed.ncbi.nlm.nih.gov/33523503/) | 2021 | Estudio observacional prospectivo | J Viral Hepat | Reactivación del virus de la hepatitis B en pacientes con cáncer tratados con antivirales de acción directa |
| [26967675](https://pubmed.ncbi.nlm.nih.gov/26967675/) | 2016 | Revisión | J Clin Virol | Reactivación del virus de la hepatitis B como desafío del tratamiento antiviral de acción directa |
| [25027705](https://pubmed.ncbi.nlm.nih.gov/25027705/) | 2014 | Revisión | Minerva Gastroenterol Dietol | Antivirales para hepatitis B y C y sus efectos sobre la función renal |
| [34092970](https://pubmed.ncbi.nlm.nih.gov/34092970/) | 2021 | Revisión | World J Gastroenterol | Avances y retos en hepatitis viral pediátrica |
| [31542053](https://pubmed.ncbi.nlm.nih.gov/31542053/) | 2019 | Reporte de caso | J Med Case Rep | Reactivación del virus de la hepatitis B durante el tratamiento con sofosbuvir/velpatasvir |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 113894001 | SOVALDI 400mg comprimidos recubiertos con pelicula | COMPRIMIDO RECUBIERTO CON PELÍCULA | Gilead Sciences Ireland Unlimited Company | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-sofosbuvir-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de SOVALDI 400mg comprimidos recubiertos con pelicula (número de registro 113894001), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Sovaldi está indicado en combinación con otros medicamentos para el tratamiento de la hepatitis C crónica (HCC) en adultos y en adolescentes de 12 a &lt;18 años de edad (ver las secciones 4.2, 4.4 y 5.1).
> Para conocer la actividad específica de los genotipos del virus de la hepatitis C (VHC), ver las secciones 4.4 y 5.1.

Fuente: [SOVALDI 400mg comprimidos recubiertos con pelicula — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/113894001/FT_113894001.html), sección 4.1 Indicaciones terapéuticas; número de registro 113894001; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-sofosbuvir-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas** (8 registradas):
  - **Mayor**: apalutamida, enzalutamida, lorlatinib.
  - **Moderada**: fostamatinib, warfarina, dicumarol, encorafenib.
  - **Menor**: ciclosporina.
- **Reactivación del virus de la hepatitis B**: la literatura describe este riesgo durante el tratamiento antiviral de acción directa en personas coinfectadas. En este contexto es una cuestión de seguridad y monitorización, no un beneficio terapéutico.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La evidencia directa se limita a un único estudio piloto de fase 2, pequeño y sin grupo control. Además, no se espera una acción antiviral directa sobre el virus de la hepatitis B, y el resto de los estudios apuntan más a un riesgo de reactivación que a un beneficio.

**Para avanzar se necesita:**
- Ensayos controlados y de mayor tamaño en infección por el virus de la hepatitis B sin coinfección, con criterios de valoración virológicos (ADN viral, HBsAg).
- Datos sobre el mecanismo de acción que expliquen cualquier efecto sobre este virus.
- Información de seguridad del prospecto, incluidas advertencias y contraindicaciones, y un plan de monitorización de la reactivación viral.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Sovaldi (sofosbuvir) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=80beab2c-396e-4a37-a4dc-40fdb62859cf) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de SOVALDI 400mg comprimidos recubiertos con pelicula | Sección con fuente añadida | [SOVALDI 400mg comprimidos recubiertos con pelicula — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/113894001/FT_113894001.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

