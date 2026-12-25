---
layout: default
title: Tenofovir Alafenamida
parent: Solo predicción del modelo (L5)
nav_order: 1026
evidence_level: L5
indication_count: 3
drugbank_id: DB09299
monitor_inn: "Tenofovir alafenamide"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
last_modified_at: 2026-12-25
description: "Tenofovir Alafenamida: nueva indicación predicha, Síndrome de inmunodeficiencia adquirida felina (feline acquired immunodeficiency syndrome) (nivel de evidencia L5)."
---

# Tenofovir Alafenamida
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

## Tenofovir Alafenamida: Síndrome de inmunodeficiencia adquirida felina (feline acquired immunodeficiency syndrome)
{: .text-alpha }

## Resumen en Una Frase

Tenofovir alafenamida es un profármaco de tenofovir, un análogo nucleotídico que inhibe la transcriptasa inversa viral.
El modelo TxGNN predice que podría ser efectivo para el **síndrome de inmunodeficiencia adquirida felina (feline acquired immunodeficiency syndrome)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta predicción concreta, por lo que se apoya solo en la predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Síndrome de inmunodeficiencia adquirida felina (feline acquired immunodeficiency syndrome) |
| Puntaje de Predicción TxGNN | 0.9989 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Tenofovir Alafenamida (traducción no oficial): «El tenofovir alafenamida es un fármaco antiviral contra el virus de la hepatitis B. […] El tenofovir alafenamida es un profármaco fosfonamidato del tenofovir (análogo del monofosfato de 2'-desoxiadenosina). El tenofovir alafenamida, como compuesto lipofílico permeable a las células, entra en los hepatocitos primarios por difusión pasiva y mediante los transportadores de captación hepática OATP1B1 y OATP1B3.» Texto original en inglés: "Tenofovir alafenamide is an antiviral drug against the hepatitis B virus. […] Tenofovir alafenamide is a phosphonamidate prodrug of tenofovir (2'-deoxyadenosine monophosphate analog). Tenofovir alafenamide as a lipophilic cell-permeant compound enters primary hepatocytes by passive diffusion and by the hepatic uptake transporters OATP1B1 and OATP1B3." ([DailyMed: Vemlidy (tenofovir alafenamide) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=72e6b33c-0351-4070-9172-eeaa186c01d2), versión del 2026-11-20; consultado el 2026-12-21). Según la información conocida, tenofovir alafenamida es un profármaco de tenofovir que, una vez dentro de la célula, se convierte en tenofovir difosfato y actúa como inhibidor de la transcriptasa inversa viral.

El virus de la inmunodeficiencia felina (FIV) es un lentivirus que, al igual que otros retrovirus, depende de la transcriptasa inversa para replicarse. Por ello, mecanísticamente existe una justificación plausible para que un inhibidor de este tipo tenga actividad frente a él.

Sin embargo, esta plausibilidad es solo teórica. La predicción descansa únicamente en la puntuación elevada del modelo. Los datos compilados no respaldan la actividad entre especies ni la farmacocinética en gatos.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para esta indicación.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1161154001 | VEMLIDY 25 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Gilead Sciences Ireland Unlimited Company | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-tenofovir_alafenamida-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de VEMLIDY 25 MG COMPRIMIDOS RECUBIERTOS CON PELICULA (número de registro 1161154001), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Vemlidy está indicado para el tratamiento de la hepatitis B crónica (HBC) en adultos y pacientes pediátricos de 6 años de edad y mayores y con un peso corporal de al menos 25 kg (ver sección 5.1).

Fuente: [VEMLIDY 25 MG COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1161154001/FT_1161154001.html), sección 4.1 Indicaciones terapéuticas; número de registro 1161154001; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-tenofovir_alafenamida-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción no cuenta con ensayos clínicos ni literatura que estudien directamente esta enfermedad, por lo que el nivel de evidencia es L5. Además, se trata de una indicación veterinaria, para la que no se dispone de datos de farmacocinética ni de seguridad en gatos.

**Para avanzar se necesita:**
- Estudios in vitro y en gatos infectados por FIV que confirmen actividad antiviral y eficacia
- Datos de farmacocinética y seguridad en la especie felina
- Datos del mecanismo de acción y de las advertencias y contraindicaciones del prospecto
- Valorar si existe un interés veterinario real que justifique el desarrollo, dado que se trata de un uso fuera del ámbito de la medicina humana

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Vemlidy (tenofovir alafenamide) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=72e6b33c-0351-4070-9172-eeaa186c01d2) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Vemlidy (tenofovir alafenamide) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=72e6b33c-0351-4070-9172-eeaa186c01d2) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de VEMLIDY 25 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | Sección con fuente añadida | [VEMLIDY 25 MG COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1161154001/FT_1161154001.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

