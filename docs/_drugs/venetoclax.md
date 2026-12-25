---
layout: default
title: Venetoclax
parent: Solo predicción del modelo (L5)
nav_order: 842
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
monitor_inn: "VENETOCLAX"
predicted_indications: ["Hodgkins lymphoma", "chronic myelogenous leukemia, BCR-ABL1 positive", "Ewing sarcoma", "follicular lymphoma", "metastatic neoplasm", "malignant spiradenoma"]
description: "Venetoclax: nueva indicación predicha, Hodgkins lymphoma (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 5 (comercializadas: 5)"
---

# Venetoclax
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

## Venetoclax: Hodgkins lymphoma
{: .text-alpha }

## Resumen en Una Frase

Venetoclax es un inhibidor oral de la proteína BCL-2. En la base de conocimiento del modelo figura asociado a la leucemia linfoblástica aguda y al síndrome de Richter.
El modelo TxGNN predice que podría ser efectivo para la **leucemia linfocítica crónica/linfoma linfocítico pequeño (LLC/LLP) de origen pregerminal (IGHV no mutado)**.
Esta predicción cuenta con **0 ensayos clínicos** y **1 publicación** (una revisión sobre biología del receptor de células B), por lo que la evidencia directa es muy limitada.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Hodgkins lymphoma |
| Puntaje de Predicción TxGNN | 0.9951 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 5 de 5) |
| Número de Autorizaciones | 5 (comercializadas: 5) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Venetoclax actúa inhibiendo BCL-2, una proteína que impide la muerte celular programada (apoptosis). Las células de LLC dependen mucho de BCL-2 para sobrevivir, por lo que bloquearla restablece la apoptosis en las células tumorales. Esta explicación se basa en el conocimiento general de la clase y en la justificación mecanística asociada a la predicción. Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Venetoclax (traducción no oficial): «El venetoclax es un inhibidor de molécula pequeña, selectivo y con biodisponibilidad oral, de BCL-2, una proteína antiapoptótica. Se ha demostrado la sobreexpresión de BCL-2 en células de LLC y LMA, donde media la supervivencia de las células tumorales y se ha asociado con resistencia a los quimioterápicos.» Texto original en inglés: "Venetoclax is a selective and orally bioavailable small-molecule inhibitor of BCL-2, an anti-apoptotic protein. Overexpression of BCL-2 has been demonstrated in CLL and AML cells where it mediates tumor cell survival and has been associated with resistance to chemotherapeutics." ([DailyMed: Venclexta (venetoclax) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b118a40d-6b56-cee3-10f6-ded821a97018), versión del 2026-05-20; consultado el 2026-11-19).

La nueva indicación predicha no es una enfermedad distinta. Es un subtipo molecular de la LLC/LLP, el de IGHV no mutado, que suele tener peor pronóstico. Venetoclax ya está aprobado para la LLC/LLP mediante inhibición de BCL-2, de modo que este subtipo queda cubierto por la indicación de LLC existente.

Para este subtipo no hay ensayos listados. La única publicación analiza la estructura y función del receptor de células B tumoral, lo que da un apoyo solo indirecto.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para este subtipo específico.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [35158929](https://pubmed.ncbi.nlm.nih.gov/35158929/) | 2022 | Revisión | Cancers | Analiza el receptor de células B (BCR) en la LLC. Distingue dos grandes subgrupos: IGHV no mutado (origen pregerminal, peor pronóstico) e IGHV mutado (origen postgerminal, mejor pronóstico). Resume lo que el estudio del BCR tumoral aporta a la biología y la clínica. No evalúa venetoclax directamente. |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 161138005 | VENCLYXTO 100 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Abbvie Deutschland Gmbh & Co. Kg | Comercializada |
| 161138007IP1 | VENCLYXTO 100 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Abbvie Deutschland Gmbh & Co. Kg | Comercializada |
| 161138004 | VENCLYXTO 50 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Abbvie Deutschland Gmbh & Co. Kg | Comercializada |
| 161138002 | VENCLYXTO 10 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Abbvie Deutschland Gmbh & Co. Kg | Comercializada |
| 161138007IP | VENCLYXTO 100 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Abbvie Deutschland Gmbh & Co. Kg | Comercializada |

Se muestran las 5 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Las autorizaciones de la tabla corresponden a monofármaco, titular Abbvie Deutschland GmbH & Co. KG.

<!-- review:begin es-lic-20261201s-venetoclax-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Las cinco autorizaciones están vigentes y corresponden a monofármaco, titular Abbvie Deutschland GmbH & Co." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-venetoclax-1 -->

<!-- review:begin es-lsmpc-20261225-venetoclax-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de VENCLYXTO 10 MG COMPRIMIDOS RECUBIERTOS CON PELICULA (número de registro 161138002), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Venclyxto, en combinación con obinutuzumab, está indicado para el tratamiento de pacientes adultos con leucemia linfocítica crónica (LLC) que no han recibido tratamiento previo (ver sección 5.1).
> Venclyxto, en combinación con rituximab, está indicado para el tratamiento de pacientes adultos con LLC que han recibido al menos un tratamiento previo.

Fuente: [VENCLYXTO 10 MG COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/161138002/FT_161138002.html), sección 4.1 Indicaciones terapéuticas; número de registro 161138002; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-venetoclax-1 -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Terapia dirigida (inhibidor selectivo de BCL-2), no citotóxico convencional |
| Riesgo de Mielosupresión | Medio a alto. La literatura compilada señala el síndrome de lisis tumoral y la mielosupresión como los efectos adversos más frecuentes en enfermedades linfoides. Confirmar en el prospecto. |
| Clasificación de Emetogenicidad | Baja a moderada (estimación general para un agente oral dirigido; confirmar en el prospecto) |
| Items de Monitoreo | Hemograma con diferencial, función renal y hepática, electrolitos y ácido úrico (riesgo de lisis tumoral), signos de infección |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: la consulta de interacciones identificó 100 en total. Entre las principales de nivel **Mayor** figuran:
  - Aprepitant
  - Dexametasona
  - Claritromicina
  - Eliglustat
  - Rolapitant
  - Fidaxomicina
  - Cobicistat
  - Deferiprona
  - Samario (153Sm) lexidronam

  Hay además interacciones de nivel **Moderado** con alvimopán, loperamida, cimetidina, naldemedina, metreleptina, miconazol, rifaximina, clotrimazol, troglitazona y deferasirox. Naloxegol figura con nivel **Menor**.
- La literatura compilada indica que los antifúngicos azólicos potentes, como posaconazol, inhiben CYP3A y requieren ajuste de dosis de venetoclax.

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
El subtipo ya está cubierto por la indicación aprobada de LLC/LLP, así que no constituye un reposicionamiento real. Además, no hay ensayos ni literatura específica para este subtipo (solo una revisión indirecta sobre biología del BCR), por lo que el respaldo se limita a la predicción del modelo (nivel L4).

**Para avanzar se necesita:**
- Confirmar con el prospecto de la AEMPS el texto exacto de las indicaciones aprobadas y verificar que incluye la LLC/LLP sin restricción por estado de IGHV.
- Obtener las advertencias y contraindicaciones del prospecto, que no están disponibles en los datos compilados.
- Completar los datos del mecanismo de acción (por ejemplo, desde DrugBank).
- Buscar datos de eficacia estratificados por estado de IGHV en los ensayos de LLC ya existentes, como el MURANO.
- Si se busca un reposicionamiento genuino, centrar el análisis en las indicaciones con más respaldo del listado: leucemia mieloide (L1), leucemia mieloide crónica BCR-ABL1 positiva y linfoma folicular (ambas L2).
- Establecer un plan de monitoreo de seguridad: lisis tumoral, mielosupresión e interacciones con inhibidores de CYP3A.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-20 | "En los datos compilados para este informe no consta una descripción detallada del mecanismo de acción del fármaco. Esta explicación se basa en el conocimiento general de la clase y en la justificación mecanística asociada a la predicción" replaced with a sourced mechanism-of-action statement | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [DailyMed: Venclexta (venetoclax) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b118a40d-6b56-cee3-10f6-ded821a97018) |
| 2026-12-01 | «las cinco vigentes» → sin estado | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de VENCLYXTO 10 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | Sección con fuente añadida | [VENCLYXTO 10 MG COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/161138002/FT_161138002.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

