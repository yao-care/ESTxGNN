---
layout: default
title: Lanadelumab
parent: Solo predicción del modelo (L5)
nav_order: 448
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "LANADELUMAB"
predicted_indications: ["serpinopathy with toxic serpin polymerization", "pancreatitis", "pseudo-von Willebrand disease", "primary release disorder of platelets", "immune-mediated necrotizing myopathy", "Glanzmann thrombasthenia", "antisynthetase syndrome", "focal myositis", "Scott syndrome"]
description: "Lanadelumab: nueva indicación predicha, Serpinopathy with toxic serpin polymerization (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 3 (comercializadas: 2; autorizadas no comercializadas: 1)"
---

# Lanadelumab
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

## Lanadelumab: Serpinopathy with toxic serpin polymerization
{: .text-alpha }

## Resumen en Una Frase

Lanadelumab es un anticuerpo monoclonal que inhibe la calicreína plasmática, utilizado originalmente para la prevención de las crisis de angioedema hereditario.
El modelo TxGNN predice que podría ser efectivo para **Deficiencia de C1 inhibidor**, con **5 ensayos clínicos** y **20 publicaciones** que respaldan esta dirección. Cabe señalar que esta predicción coincide con la indicación ya autorizada, por lo que no constituye un reposicionamiento propiamente dicho.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Serpinopathy with toxic serpin polymerization |
| Puntaje de Predicción TxGNN | 0.9999 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 3; autorizadas no comercializadas: 1) |
| Número de Autorizaciones | 3 (comercializadas: 2) |
| Decisión Recomendada | Proceed with Guardrails |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Lanadelumab (traducción no oficial): «Lanadelumab-flyo es un anticuerpo monoclonal totalmente humano (IgG1/cadena ligera κ) que se une a la calicreína plasmática e inhibe su actividad proteolítica. La calicreína plasmática es una proteasa que escinde el cininógeno de alto peso molecular (HMWK) para generar HMWK escindido (cHMWK) y bradicinina, un potente vasodilatador que aumenta la permeabilidad vascular, lo que provoca la hinchazón y el dolor asociados al AEH.» Texto original en inglés: "Lanadelumab-flyo is a fully human monoclonal antibody (IgG1/κ-light chain) that binds plasma kallikrein and inhibits its proteolytic activity. Plasma kallikrein is a protease that cleaves high-molecular-weight-kininogen (HMWK) to generate cleaved HMWK (cHMWK) and bradykinin, a potent vasodilator that increases vascular permeability resulting in swelling and pain associated with HAE." ([DailyMed: Takhzyro (lanadelumab-flyo) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=15f99d8c-efe7-4f7d-aa20-0d0f1e30c6e8), versión del 2026-09-18; consultado el 2026-11-19). Según la información conocida, lanadelumab es un anticuerpo monoclonal humano que inhibe la calicreína plasmática (diana: KLKB1), y su eficacia en la prevención de crisis de angioedema hereditario está comprobada.

En la deficiencia de C1 inhibidor, la pérdida del control sobre la calicreína plasmática genera un exceso de bradicinina, un vasodilatador responsable de los episodios de edema. Inhibir directamente la calicreína actúa sobre esta vía patológica.

Es importante subrayar que esta indicación coincide con la indicación original del fármaco (angioedema hereditario, incluido el asociado a deficiencia de C1-INH). Por tanto, se trata de una predicción "en indicación" (on-label) y no de un candidato de reposicionamiento genuino.

---

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT05460325](https://clinicaltrials.gov/study/NCT05460325) | Fase 3 | Completado | 20 | Estudio abierto multicéntrico de seguridad, farmacocinética y eficacia en pacientes chinos con angioedema hereditario (26 semanas) |
| [NCT04070326](https://clinicaltrials.gov/study/NCT04070326) | Fase 3 | Completado | 21 | Estudio SPRING: seguridad, farmacocinética y farmacodinámica en niños de 2 a <12 años |
| [NCT04180163](https://clinicaltrials.gov/study/NCT04180163) | Fase 3 | Completado | 12 | Estudio abierto de eficacia y seguridad en pacientes japoneses con angioedema hereditario tipo I o II |
| [NCT05397431](https://clinicaltrials.gov/study/NCT05397431) | N/A | Activo, sin reclutamiento | 155 | Encuesta poscomercialización en Japón sobre seguridad y efectividad a largo plazo de TAKHZYRO 300 mg |
| [NCT04583007](https://clinicaltrials.gov/study/NCT04583007) | N/A | Ya no disponible | N/D | Programa de acceso ampliado en niños de 2 a <12 años; aporta acceso, no evidencia de eficacia |

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [30480729](https://pubmed.ncbi.nlm.nih.gov/30480729/) | 2018 | ECA | JAMA | Ensayo aleatorizado de lanadelumab frente a placebo en la prevención de crisis de angioedema hereditario |
| [40434599](https://pubmed.ncbi.nlm.nih.gov/40434599/) | 2025 | Metaanálisis en red | Drugs in R&D | Comparación de eficacia, seguridad y calidad de vida entre terapias de profilaxis a largo plazo |
| [34287942](https://pubmed.ncbi.nlm.nih.gov/34287942/) | 2022 | Extensión abierta | Allergy | Estudio HELP OLE: efectividad y seguridad a largo plazo en pacientes ≥12 años |
| [40504359](https://pubmed.ncbi.nlm.nih.gov/40504359/) | 2025 | Estudio en práctica real | Advances in Therapy | Estudio EMPOWER: efectividad y seguridad sostenidas hasta 36 meses |
| [39836016](https://pubmed.ncbi.nlm.nih.gov/39836016/) | 2025 | Comparación indirecta | J Comp Eff Res | Lanadelumab frente a un concentrado de C1-INH en población pediátrica |
| [30539362](https://pubmed.ncbi.nlm.nih.gov/30539362/) | 2019 | Revisión | BioDrugs | Revisión de estudios preclínicos y de fase I en angioedema hereditario con deficiencia de C1-INH |
| [31560114](https://pubmed.ncbi.nlm.nih.gov/31560114/) | 2019 | Revisión | Drugs | Lanadelumab redujo significativamente las crisis frente a placebo en el ensayo pivotal HELP |
| [39508959](https://pubmed.ncbi.nlm.nih.gov/39508959/) | 2024 | Revisión sistemática | Clin Rev Allergy Immunol | Crisis en pacientes que reciben profilaxis a largo plazo |
| [39655944](https://pubmed.ncbi.nlm.nih.gov/39655944/) | 2024 | Revisión | Pediatr Allergy Immunol | Manejo clínico del angioedema hereditario en niños |
| [33556593](https://pubmed.ncbi.nlm.nih.gov/33556593/) | 2021 | Comunicación clínica | J Allergy Clin Immunol Pract | Eficacia de lanadelumab en angioedema adquirido con deficiencia de C1-INH |

---

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1181340004 | TAKHZYRO 300 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA | SOLUCIÓN INYECTABLE | Takeda Pharmaceuticals International Ag Ireland Branch | Comercializada |
| 1181340007 | TAKHZYRO 150 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA | SOLUCIÓN INYECTABLE | Takeda Pharmaceuticals International Ag Ireland Branch | Comercializada |
| 1181340001 | TAKHZYRO 300 MG SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Takeda Pharmaceuticals International Ag Ireland Branch | Autorizada, no comercializada |

Se muestran las 3 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

---

<!-- review:begin es-lsmpc-20261225-lanadelumab-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TAKHZYRO 300 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA (número de registro 1181340004), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> TAKHZYRO está indicado para la prevención rutinaria de las crisis recurrentes de angioedema hereditario (AEH) en pacientes a partir de los 2 años de edad.

Fuente: [TAKHZYRO 300 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1181340004/FT_1181340004.html), sección 4.1 Indicaciones terapéuticas; número de registro 1181340004; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-lanadelumab-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se registró una interacción de tipo farmacológico con la calicreína plasmática (KLKB1), que es la diana terapéutica del fármaco (no se trata de una interacción con otro medicamento). No se dispone de nivel de gravedad.

Para el resto de la información de seguridad (advertencias y contraindicaciones), consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Existe evidencia sólida (ECA pivotal, ensayos de fase 3 completados, extensión abierta y estudios en práctica real) que respalda el uso de lanadelumab en el angioedema hereditario por deficiencia de C1-INH. Sin embargo, al coincidir con la indicación ya autorizada, no aporta un reposicionamiento nuevo; las otras nueve predicciones (p. ej., serpinopatía, pancreatitis, trastornos plaquetarios, miopatías inmunomediadas) carecen de ensayos y literatura y no tienen un fundamento mecanístico claro, por lo que se mantienen en **Hold**.

**Para avanzar se necesita:**
- Revisar el prospecto de la AEMPS para completar advertencias, contraindicaciones y texto de indicación autorizada
- Confirmar los datos del mecanismo de acción desde fuentes primarias
- Decidir si el interés está en la indicación ya autorizada o en buscar candidatos de reposicionamiento reales entre las predicciones de menor rango
- Plan de monitoreo de seguridad en poblaciones específicas (p. ej., pediátrica)

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Takhzyro (lanadelumab-flyo) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=15f99d8c-efe7-4f7d-aa20-0d0f1e30c6e8) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TAKHZYRO 300 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA | Sección con fuente añadida | [TAKHZYRO 300 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1181340004/FT_1181340004.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

