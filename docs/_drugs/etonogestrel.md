---
layout: default
title: Etonogestrel
parent: Solo predicción del modelo (L5)
nav_order: 317
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
description: "Etonogestrel: nueva indicación predicha, Amenorrea (nivel de evidencia L5). Indicación original: No disponible en los datos compilados (la autorización no incluye tex…"
monitor_inn: "ETONOGESTREL"
predicted_indications: ["amenorrhea (disease)", "breast fibrocystic disease", "apocrine adenosis of breast", "blunt duct adenosis of breast", "benign mammary dysplasia"]
---

# Etonogestrel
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

## Etonogestrel: De Anticoncepción (implante) a Amenorrea
{: .text-alpha }

## Resumen en Una Frase

Etonogestrel es un progestágeno (metabolito activo del desogestrel); en los datos de CIMA (AEMPS) consta como implante subdérmico (Implanon NXT).
El modelo TxGNN predice que podría ser efectivo para **amenorrea**, pero actualmente hay **0 ensayos clínicos** y solo **1 publicación** sin relación directa con esta indicación, por lo que la evidencia se limita a la predicción del modelo.

<!-- review:begin es-lic-20261201s-etonogestrel-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Etonogestrel es un progestágeno (metabolito activo del desogestrel) que se comercializa en España como implante subdérmico (Implanon NXT)." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-etonogestrel-1 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los datos compilados (la autorización no incluye texto de indicación) |
| Nueva Indicación Predicha | Amenorrea |
| Puntaje de Predicción TxGNN | 0.9984 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Etonogestrel (traducción no oficial): «El efecto anticonceptivo de NEXPLANON se logra mediante la supresión de la ovulación, el aumento de la viscosidad del moco cervical y alteraciones en el endometrio.» Texto original en inglés: "The contraceptive effect of NEXPLANON is achieved by suppression of ovulation, increased viscosity of the cervical mucus, and alterations in the endometrium." ([DailyMed: Nexplanon (etonogestrel) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=487f8a62-e142-457c-97cc-2e398fde7594), versión del 2026-05-28; consultado el 2026-11-19). Según la información conocida, etonogestrel es un progestágeno potente que suprime la ovulación y adelgaza el endometrio.

La amenorrea es un efecto frecuente y conocido del implante de etonogestrel, por lo que la asociación es biológicamente plausible. Sin embargo, se trata de un efecto esperado sobre el patrón de sangrado, no de una indicación terapéutica: el fármaco no está establecido como tratamiento de la amenorrea (de hecho, la amenorrea es un efecto secundario o resultado de su uso).

El puntaje alto de TxGNN probablemente refleja esta asociación farmacológica y no una verdadera señal de reposicionamiento. Otras predicciones del modelo (enfermedad fibroquística de la mama, adenosis apocrina, adenosis de conductos romos y displasia mamaria benigna, con puntajes de 0.9961, 0.9929, 0.9929 y 0.9921, respectivamente) se apoyan en una justificación hormonal teórica, también sin datos clínicos. Estos puntajes provienen del modelo TxGNN (aprendizaje profundo) y pueden reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [33430924](https://pubmed.ncbi.nlm.nih.gov/33430924/) | 2021 | Protocolo de ECA (tema no relacionado) | Trials | Protocolo del estudio COVA sobre BIO101 para prevenir el deterioro respiratorio en COVID-19; no guarda relación con etonogestrel ni con amenorrea |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 62628 | IMPLANON NXT 68 mg IMPLANTE | IMPLANTE | Organon Salud S.L. | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-etonogestrel-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de IMPLANON NXT 68 mg IMPLANTE (número de registro 62628), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Anticoncepción. Se ha establecido su eficacia y seguridad en mujeres entre 18 y 40 años de edad.

Fuente: [IMPLANON NXT 68 mg IMPLANTE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/62628/FT_62628.html), sección 4.1 Indicaciones terapéuticas; número de registro 62628; ficha técnica actualizada: 2026-11-18; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-etonogestrel-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones señaladas en el grafo de conocimiento (no proceden del prospecto)**: hipertensión, epilepsia, trastornos de ansiedad y neuróticos, distimia, porfirias, enfermedad renal, enfermedad hepática, enfermedad de la vesícula biliar, lupus eritematoso sistémico, asma, diabetes mellitus y cetoacidosis diabética, hipertrigliceridemia, hiperlipidemia, carcinoma de mama femenino, tromboflebitis, migraña, enfermedad coronaria y obesidad, entre otras.
- **Interacciones Farmacológicas** (100 registradas; interacciones de nivel moderado, entre ellas): antidiabéticos (acarbosa, metformina, glimepirida, clorpropamida, inhibidores de SGLT2 como canagliflozina, dapagliflozina y empagliflozina, inhibidores de DPP-4 como alogliptina y saxagliptina, agonistas de GLP-1 como semaglutida, dulaglutida y albiglutida), insulinas (aspart, degludec, detemir, glargina, glulisina), aprepitant, claritromicina y linaclotida.

Para la información de seguridad completa, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo (L5), sin ensayos clínicos ni literatura relevante. Además, la amenorrea es un efecto esperado del implante y no una indicación terapéutica, por lo que el puntaje alto probablemente no representa una oportunidad real de reposicionamiento.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de la AEMPS (advertencias, contraindicaciones e indicación autorizada), ya que su ausencia impide el cribado de seguridad.
- Completar los datos del mecanismo de acción desde DrugBank.
- Definir si se busca un beneficio terapéutico (p. ej., en sangrado uterino anómalo o patología mamaria benigna) distinto del efecto secundario conocido.
- Buscar literatura y ensayos específicos para las indicaciones predichas de patología mamaria benigna.
- Evaluar la compatibilidad de la vía de administración (implante) con las indicaciones propuestas.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Nexplanon (etonogestrel) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=487f8a62-e142-457c-97cc-2e398fde7594) |
| 2026-12-01 | «se comercializa como implante» → consta en CIMA | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de IMPLANON NXT 68 mg IMPLANTE | Sección con fuente añadida | [IMPLANON NXT 68 mg IMPLANTE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/62628/FT_62628.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

