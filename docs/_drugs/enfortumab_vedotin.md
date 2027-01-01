---
layout: default
title: Enfortumab Vedotin
parent: Solo predicción del modelo (L5)
nav_order: 289
evidence_level: L5
indication_count: 9
last_modified_at: 2027-01-01
description: "Enfortumab Vedotin: nueva indicación predicha, Lepra (nivel de evidencia L5). Indicación original: No disponible en los datos compilados (el texto de indicación de las…"
monitor_inn: "enfortumab vedotin"
predicted_indications: ["leprosy", "multiple endocrine neoplasia", "cytomegalovirus infection", "candidiasis", "cerebral infarction", "HIV infectious disease", "homozygous familial hypercholesterolemia", "malignant catarrh", "infectious bovine rhinotracheitis"]
---

# Enfortumab Vedotin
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

## Enfortumab Vedotin: De Indicación No Registrada en los Datos a Lepra
{: .text-alpha }

## Resumen en Una Frase

Enfortumab vedotin es un conjugado anticuerpo-fármaco dirigido a Nectin-4 (con carga citotóxica MMAE), comercializado en España como PADCEV; los datos compilados para este informe no incluyen el texto de su indicación aprobada.
El modelo TxGNN (aprendizaje profundo) predice que podría ser efectivo para **lepra**, pero no existen **ensayos clínicos** ni **publicaciones** que respalden esta dirección: se trata de una predicción del modelo que puede reflejar similitudes aprendidas entre enfermedades relacionadas, no evidencia biológica.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los datos compilados (el texto de indicación de las autorizaciones está vacío) |
| Nueva Indicación Predicha | Lepra |
| Puntaje de Predicción TxGNN | 0,9953 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 3 de 7; autorizadas no comercializadas: 4) |
| Número de Autorizaciones | 7 (comercializadas: 3) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Enfortumab Vedotin (traducción no oficial): «El enfortumab vedotina-ejfv es un ADC. El anticuerpo es una IgG1 kappa humana dirigida contra la nectina-4, una proteína de adhesión ubicada en la superficie de las células. La molécula pequeña, MMAE, es un agente que altera los microtúbulos, unido al anticuerpo mediante un conector escindible por proteasas.» Texto original en inglés: "Enfortumab vedotin-ejfv is an ADC. The antibody is a human IgG1 kappa directed against Nectin-4, an adhesion protein located on the surface of cells. The small molecule, MMAE, is a microtubule-disrupting agent, attached to the antibody via a protease-cleavable linker." ([DailyMed: Padcev Ejfv (enfortumab vedotin) prescribing information, SEAGEN INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b5631d3e-4604-4363-8f20-11dfc5a4a8ed), versión del 2026-08-04; consultado el 2026-11-19). Según la información conocida, enfortumab vedotin es un conjugado anticuerpo-fármaco dirigido contra Nectin-4, que libera monometil auristatina E (MMAE), un agente citotóxico, y está aprobado para el carcinoma urotelial.

Sin embargo, la predicción para lepra **no resulta mecanísticamente razonable** con la información disponible. No se identifica un vínculo plausible entre la diana Nectin-4 y la infección por *Mycobacterium leprae*. Además, una terapia citotóxica con ADC sería una opción poco adecuada para una enfermedad infecciosa que ya dispone de tratamiento antimicrobiano eficaz.

El puntaje alto (0,9953, posición 5704 en el ranking del modelo) proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica; no hay respaldo clínico ni bibliográfico. Debe interpretarse con mucha cautela.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1211615001 | PADCEV 20 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Astellas Pharma Europe B.V. | Comercializada |
| 1211615002 | PADCEV 30 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Astellas Pharma Europe B.V. | Comercializada |
| 1211615002IP1 | PADCEV 30 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Astellas Pharma Europe B.V. | Comercializada |
| 1211615001IP | PADCEV 20 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Astellas Pharma Europe B.V. | Autorizada, no comercializada |
| 1211615002IP | PADCEV 30 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Astellas Pharma Europe B.V. | Autorizada, no comercializada |
| 1211615001IP1 | PADCEV 20 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Astellas Pharma Europe B.V. | Autorizada, no comercializada |
| 1211615002IP2 | PADCEV 30 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Astellas Pharma Europe B.V. | Autorizada, no comercializada |

Se muestran las 7 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Titular: Astellas Pharma Europe B.V. Las autorizaciones de la tabla son de medicamento único.

<!-- review:begin es-lic-20261201s-enfortumab_vedotin-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Las 5 autorizaciones son de medicamento único y están vigentes." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-enfortumab_vedotin-1 -->

<!-- review:begin es-lsmpc-20261225-enfortumab_vedotin-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de PADCEV 20 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION (número de registro 1211615001), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Cáncer de vejiga músculo invasivo (CVMI)
> Padcev, en combinación con pembrolizumab, como tratamiento neoadyuvante y continuado después de la cistectomía radical como tratamiento adyuvante, está indicado para el tratamiento de pacientes adultos con cáncer de vejiga músculo invasivo (CVMI) resecable.

Fuente: [PADCEV 20 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1211615001/FT_1211615001.html), sección 4.1 Indicaciones terapéuticas; número de registro 1211615001; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-enfortumab_vedotin-1 -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Conjugado anticuerpo-fármaco (ADC) dirigido a Nectin-4 con carga citotóxica MMAE (terapia dirigida con componente citotóxico) |
| Riesgo de Mielosupresión | Consultar las advertencias y precauciones del prospecto |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Hemograma, función hepática y renal, glucemia (véase interacciones); confirmar con el prospecto |
| Protección en Manejo | Consultar el prospecto; se recomienda seguir las normas de manejo de fármacos citotóxicos |

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se registraron 147 interacciones en total. Entre las 20 mostradas:
  - **Mayor**: claritromicina.
  - **Moderada**: antidiabéticos como acarbosa, metformina, pioglitazona, glimepirida, glipizida, gliburida, clorpropamida y acetohexamida; inhibidores de DPP-4 (alogliptina, saxagliptina, linagliptina); inhibidores de SGLT2 (canagliflozina, dapagliflozina, empagliflozina, ertugliflozina); agonistas de GLP-1 (albiglutida, dulaglutida, exenatida); y aprepitant.
- **Señales de seguridad en la literatura recuperada**: un reporte de caso (PMID 42647281, 2026) describe esofagitis ulcerativa grave tras enfortumab vedotin más pembrolizumab, y un estudio farmacovigilancia FAERS (PMID 41341429, 2025) analiza señales de riesgo de ADC en cáncer de vejiga. Ambos tratan eventos adversos, no beneficio terapéutico.

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para lepra es solo una asociación del modelo (nivel L5), sin ensayos, sin literatura de apoyo y sin vínculo mecanístico plausible. Un ADC citotóxico tendría una relación riesgo-beneficio desfavorable frente a los tratamientos antimicrobianos existentes.

**Para avanzar se necesita:**
- Obtener el texto de la indicación aprobada y el prospecto de la AEMPS (advertencias y contraindicaciones).
- Obtener datos del mecanismo de acción desde DrugBank.
- Demostrar, si procede, un fundamento biológico (por ejemplo, expresión de Nectin-4 en la patología) antes de cualquier estudio preclínico.
- Valorar las otras predicciones del ranking (todas L5 y sin evidencia terapéutica); varias, como la fiebre catarral maligna y la rinotraqueítis bovina infecciosa, son enfermedades veterinarias y probablemente reflejan similitudes aprendidas por el modelo, no evidencia biológica.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Padcev Ejfv (enfortumab vedotin) prescribing information, SEAGEN INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b5631d3e-4604-4363-8f20-11dfc5a4a8ed) |
| 2026-12-01 | «las 5 vigentes» → sin estado | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de PADCEV 20 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION | Sección con fuente añadida | [PADCEV 20 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1211615001/FT_1211615001.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

