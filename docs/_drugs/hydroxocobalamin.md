---
layout: default
title: Hydroxocobalamin
parent: Solo predicción del modelo (L5)
nav_order: 398
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
monitor_inn: "Hydroxocobalamin"
predicted_indications: ["esophageal varices with bleeding", "esophageal varices without bleeding"]
description: "Hydroxocobalamin: nueva indicación predicha, Esophageal varices with bleeding (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 4 (comercializadas: 3; autorizadas no comercializadas: 1)"
---

# Hydroxocobalamin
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

## Hydroxocobalamin: Esophageal varices with bleeding
{: .text-alpha }

## Resumen en Una Frase

La hidroxocobalamina es una forma de vitamina B12, utilizada originalmente para tratar la deficiencia de vitamina B12, la anemia perniciosa y la intoxicación por cianuro.
El modelo TxGNN predice que podría ser efectiva para **várices esofágicas con sangrado**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata únicamente de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Esophageal varices with bleeding |
| Puntaje de Predicción TxGNN | 0.9923 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 3 de 4; autorizadas no comercializadas: 1) |
| Número de Autorizaciones | 4 (comercializadas: 3) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Hydroxocobalamin (traducción no oficial): «El cianuro es un veneno extremadamente tóxico. En ausencia de un tratamiento rápido y adecuado, la exposición a una dosis alta de cianuro puede causar la muerte en cuestión de minutos debido a la inhibición de la citocromo oxidasa, que provoca la detención de la respiración celular. […] Cada molécula de hidroxocobalamina puede unirse a un ion cianuro sustituyendo con él al ligando hidroxo unido al ion cobalto trivalente, para formar cianocobalamina, que luego se excreta en la orina.» Texto original en inglés: "Cyanide is an extremely toxic poison. In the absence of rapid and adequate treatment, exposure to a high dose of cyanide can result in death within minutes due to the inhibition of cytochrome oxidase resulting in arrest of cellular respiration. […] Each hydroxocobalamin molecule can bind one cyanide ion by substituting it for the hydroxo ligand linked to the trivalent cobalt ion, to form cyanocobalamin, which is then excreted in the urine." ([DailyMed: Cyanokit (hydroxocobalamin) prescribing information, BTG INTERNATIONAL INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d56fcc8d-bd64-46ab-b0c0-2124bd745a6b), versión del 2023-04-27; consultado el 2026-11-19). Según la información conocida, la hidroxocobalamina es una forma inyectable de vitamina B12 cuya eficacia en la deficiencia de B12, la anemia perniciosa y (en su presentación de perfusión) la intoxicación por cianuro es conocida. Con los datos compilados, no es posible establecer un vínculo mecanístico con las várices esofágicas.

La puntuación del modelo (0.9923) es idéntica para las várices con y sin sangrado.

Existe una hipótesis especulativa basada en farmacología general: la hidroxocobalamina puede unirse al óxido nítrico (NO), un mediador de la vasodilatación esplácnica en la hipertensión portal. Esta hipótesis no procede de los datos compilados y no está validada. El manejo actual de la hemorragia varicosa aguda se basa en fármacos vasoactivos, ligadura endoscópica con bandas y antibióticos, sin papel establecido para la vitamina B12.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 46090 | MEGAMILBEDOCE 5.000 MICROGRAMOS/ML SOLUCIÓN INYECTABLE | SOLUCIÓN INYECTABLE | Aristo Pharma Iberia S.L. | Comercializada |
| 88743 | HIDROXOCOBALAMINA BASI 1 MG/ML SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Laboratorios Basi Industria Farmaceutica S.A. | Comercializada |
| 07420002 | CYANOKIT 5 g POLVO PARA SOLUCION PARA PERFUSION | POLVO PARA SOLUCIÓN PARA PERFUSIÓN | Serb Sa | Comercializada |
| 07420001 | CYANOKIT 2,5 g POLVO PARA SOLUCION PARA PERFUSION | POLVO PARA SOLUCIÓN PARA PERFUSIÓN | Serb Sa | Autorizada, no comercializada |

Se muestran las 4 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-hydroxocobalamin-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de HIDROXOCOBALAMINA BASI 1 MG/ML SOLUCION INYECTABLE (número de registro 88743), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Hidroxocobalamina Basi 1 mg/ml solución inyectable está indicado en adultos, recién nacidos y niños de 1 mes a 17 años para la profilaxis y el tratamiento de la anemia asociada al déficit de vitamina B12. Un ejemplo de déficit de vitamina B12 es la anemia perniciosa de Addison.

Fuente: [HIDROXOCOBALAMINA BASI 1 MG/ML SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/88743/FT_88743.html), sección 4.1 Indicaciones terapéuticas; número de registro 88743; ficha técnica actualizada: 2025-01-16; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-hydroxocobalamin-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento** (no proviene del prospecto): trastorno hipertensivo e hipertensión. Es relevante revisarlo, ya que la hipertensión portal y la situación hemodinámica del paciente con várices requerirían una valoración cuidadosa.
- **Interacciones Farmacológicas**: se identificaron 32 interacciones en total. Las de nivel moderado incluyen trióxido de arsénico, cloranfenicol, yoduro I-131 y yoduro I-123. Otras con nivel no clasificado incluyen omeprazol, lansoprazol, simvastatina, loperamida, prednisolona, ranitidina, ácido acetilsalicílico, budesonida, ácido fólico, valsartán, ramipril, lorazepam, citalopram, paracetamol, mirtazapina y levotiroxina.

Para las advertencias y contraindicaciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el puntaje del modelo, sin ensayos clínicos, literatura ni vínculo mecanístico demostrado. Además, falta la información de seguridad del prospecto, lo que impide avanzar al cribado de seguridad.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de la AEMPS (advertencias y contraindicaciones).
- Completar los datos del mecanismo de acción desde DrugBank.
- Revisar sistemáticamente la literatura preclínica y clínica sobre vitamina B12/captación de óxido nítrico en hipertensión portal.
- Evaluar la compatibilidad de la vía de administración y la relevancia de la contraindicación por hipertensión señalada en el grafo.
- Valorar si existe justificación para un estudio preclínico antes de cualquier ensayo clínico.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Cyanokit (hydroxocobalamin) prescribing information, BTG INTERNATIONAL INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d56fcc8d-bd64-46ab-b0c0-2124bd745a6b) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de HIDROXOCOBALAMINA BASI 1 MG/ML SOLUCION INYECTABLE | Sección con fuente añadida | [HIDROXOCOBALAMINA BASI 1 MG/ML SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/88743/FT_88743.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

