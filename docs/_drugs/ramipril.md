---
layout: default
title: Ramipril
parent: Solo predicción del modelo (L5)
nav_order: 680
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "RAMIPRIL"
predicted_indications: ["pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "malignant hypertensive renal disease", "Braddock syndrome", "brain stem infarction", "Prinzmetal angina", "intracerebral hemorrhage", "ABri amyloidosis", "cerebral artery occlusion"]
description: "Ramipril: nueva indicación predicha, Pulmonary hypertension owing to lung disease and/or hypoxia (nivel de evidencia L5). En España, autorizaciones de la AEMPS: al menos 20"
---

# Ramipril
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

## Ramipril: Pulmonary hypertension owing to lung disease and/or hypoxia
{: .text-alpha }

## Resumen en Una Frase

Ramipril es un inhibidor de la enzima convertidora de angiotensina (ECA), utilizado originalmente para el tratamiento de la hipertensión arterial y de trastornos cerebrovasculares como el ictus.
El modelo TxGNN predice que podría ser efectivo para la **hipertensión pulmonar secundaria a enfermedad pulmonar y/o hipoxia**,
pero actualmente **no hay ensayos clínicos** y solo **un estudio preclínico en animales** apoya de forma directa esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Pulmonary hypertension owing to lung disease and/or hypoxia |
| Puntaje de Predicción TxGNN | 0.9993 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 15; revocadas o suspendidas: 5) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Ramipril inhibe la ECA y, con ello, reduce la formación de angiotensina II, un potente vasoconstrictor implicado también en el remodelado vascular. Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Ramipril (traducción no oficial): «El ramipril y el ramiprilato inhiben la ECA en seres humanos y en animales. La enzima convertidora de angiotensina es una peptidil dipeptidasa que cataliza la conversión de la angiotensina I en la sustancia vasoconstrictora angiotensina II. La angiotensina II también estimula la secreción de aldosterona por la corteza suprarrenal.» Texto original en inglés: "Ramipril and ramiprilat inhibit ACE in human subjects and animals. Angiotensin converting enzyme is a peptidyl dipeptidase that catalyzes the conversion of angiotensin I to the vasoconstrictor substance, angiotensin II. Angiotensin II also stimulates aldosterone secretion by the adrenal cortex." ([DailyMed: ramipril prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=245d3580-77c6-4c0f-b324-c8514b792c59), versión del 2026-11-11; consultado el 2026-11-19).

La hipertensión arterial sistémica y la hipertensión pulmonar comparten la participación del sistema renina-angiotensina en el tono y el remodelado vascular. Un estudio preclínico de 1996 en ratas (PMID 9200213) mostró que el ramipril atenuó los efectos de la hipoxia crónica sobre los vasos pulmonares, con menor presión de perfusión basal. Esto es biológicamente plausible para la hipertensión pulmonar asociada a hipoxia.

Sin embargo, el resto de los artículos recuperados tratan sobre remodelado cardíaco, expresión de ECA2, capilares renales o necrosis cerebral, y no son específicos de esta indicación. El puntaje elevado de TxGNN es solo una predicción computacional.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [9200213](https://pubmed.ncbi.nlm.nih.gov/9200213/) | 1996 | Preclínico (animal) | Physiological Research | En ratas expuestas 3 semanas a hipoxia, ramipril (10 mg/kg/día) redujo la presión de perfusión pulmonar basal y atenuó los efectos de la hipoxia crónica en los vasos pulmonares |
| [15671045](https://pubmed.ncbi.nlm.nih.gov/15671045/) | 2005 | Preclínico / tejido humano | European Heart Journal | La expresión de ECA2 aumenta tras infarto de miocardio en rata y en corazones humanos con insuficiencia; relación indirecta |
| [19380417](https://pubmed.ncbi.nlm.nih.gov/19380417/) | 2009 | Preclínico (animal) | Cardiovascular Research | La inhibición de la ECA favorece las células progenitoras endoteliales y la neoangiogénesis en sobrecarga de presión cardíaca; relación indirecta |
| [12069940](https://pubmed.ncbi.nlm.nih.gov/12069940/) | 2002 | Preclínico (rata transgénica) | Am J Physiol Regul Integr Comp Physiol | Menor susceptibilidad de la función cardíaca a la hipoxia-reoxigenación en ratas con sistema renina-angiotensinógeno transgénico |
| [24907870](https://pubmed.ncbi.nlm.nih.gov/24907870/) | 2014 | Preclínico (animal) | Basic Research in Cardiology | La activación de la guanilil ciclasa soluble mejora el remodelado cardíaco tras infarto, con beneficio adicional frente a la inhibición de la ECA |
| [18464162](https://pubmed.ncbi.nlm.nih.gov/18464162/) | 2008 | Preclínico (animal, renal) | Microcirculation | Ramipril o valsartán reducen la pérdida de capilares peritubulares; efecto renoprotector |
| [32822951](https://pubmed.ncbi.nlm.nih.gov/32822951/) | 2020 | Preclínico (animal) | World Neurosurgery | Comparación de ramipril y bevacizumab para mitigar la necrosis cerebral inducida por radiación |
| [22068445](https://pubmed.ncbi.nlm.nih.gov/22068445/) | 2011 | Observacional clínico (caso) | Dtsch Med Wochenschr | Microangiopatía retiniana en hipertensión arterial como marcador precoz de macroangiopatía cerebral; ramipril solo como tratamiento concomitante |

Nota: varias publicaciones recuperadas (por ejemplo, sobre enfermedad de Cushing con etomidato o toxoplasmosis amazónica) no guardan relación con la indicación y se han omitido.

<!-- review:begin es-lic-20261105-ramipril-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Hay 20 autorizaciones vigentes en total (todas de principio activo único); aquí se muestran las 5 principales." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-ramipril-1 -->

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 73549 | RAMIPRIL TECNIGEN 2.5 mg COMPRIMIDOS EFG | COMPRIMIDO | Tecnimede España Industria Farmaceutica S.A. | Comercializada |
| 65104 | ACOVIL 10 mg COMPRIMIDOS | COMPRIMIDO | Sanofi Aventis S.A. | Comercializada |
| 89630 | RAMIPRIL ALTER GENÉRICOS 5 MG COMPRIMIDOS EFG | COMPRIMIDO | Laboratorios Alter S.A. | Comercializada |
| 65824 | RAMIPRIL SANDOZ 2,5 mg COMPRIMIDOS EFG | COMPRIMIDO | Sandoz Farmaceutica S.A. | Comercializada |
| 90368 | RAMIPRIL CINFAMED 5 MG COMPRIMIDOS EFG | COMPRIMIDO | Laboratorios Cinfa S.A. | Comercializada |
| 71992 | RAMIPRIL AUROVITAS SPAIN 2.5 mg COMPRIMIDOS EFG | COMPRIMIDO | Aurovitas Spain, S.A.U. | Comercializada |
| 65825 | RAMIPRIL SANDOZ 5 mg COMPRIMIDOS EFG | COMPRIMIDO | Sandoz Farmaceutica S.A. | Comercializada |
| 73547 | RAMIPRIL TECNIGEN 5 mg COMPRIMIDOS EFG | COMPRIMIDO | Tecnimede España Industria Farmaceutica S.A. | Comercializada |
| 78052 | RAMIPRIL TEVAGEN 5 MG COMPRIMIDOS EFG | COMPRIMIDO | Teva Pharma S.L.U. | Comercializada |
| LT1971617003 | ACOVIL 5 mg COMPRIMIDOS | COMPRIMIDO | Sanofi Winthrop Industrie | Comercializada |

Se muestran 10 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-ramipril-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ACOVIL 10 mg COMPRIMIDOS (número de registro 65104), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> - Tratamiento de la hipertensión.
> - Prevención cardiovascular: reducción de la morbilidad y mortalidad cardiovascular en pacientes con:
> - enfermedad cardiovascular aterotrombótica manifiesta (antecedentes de cardiopatía coronaria, ictus o enfermedad vascular periférica), o
> - diabetes con como mínimo un factor de riesgo cardiovascular (ver sección 5.1).
> - Tratamiento de la enfermedad renal:
> - Nefropatía glomerular diabética incipiente que esta definida por la presencia de microalbuminuria,
> - Nefropatía glomerular diabética manifiesta que esta definida por la macroproteinuria en pacientes con como mínimo un factor de riesgo cardiovascular (ver sección 5.1),
> - Nefropatía glomerular no diabética manifiesta que esta definida por la macroproteinuria =3 g/día (ver sección 5.1).

Fuente: [ACOVIL 10 mg COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/65104/FT_65104.html), sección 4.1 Indicaciones terapéuticas; número de registro 65104; ficha técnica actualizada: 2026-12-11; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-ramipril-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones (según el grafo de conocimiento, no el texto del prospecto)**: enfermedad renal, enfermedad hepática, enfermedad de la vesícula biliar, lupus eritematoso sistémico (incluido el pediátrico), neutropenia, agranulocitosis, angioedema hereditario (incluido el asociado a deficiencia de C1 inhibidor), trastornos hipotensivos, enfermedades del tejido conectivo, enfermedades óseas y cartilaginosas, obstrucción de la arteria renal, esclerodermia (localizada y sistémica) y piónefrosis/pioureter.
- **Interacciones Farmacológicas** (se consultaron 100 interacciones; se destacan las principales):
  - **Mayor**: citrato de potasio y bicarbonato de potasio (riesgo de hiperpotasemia).
  - **Moderadas**: corticoides (hidrocortisona, dexametasona, betametasona, budesonida, triamcinolona), antidiabéticos (metformina, glimepirida, clorpropamida, alogliptina, canagliflozina, dapagliflozina, empagliflozina), ácido acetilsalicílico, morfina, bupropión, dronabinol, ácido picosulfúrico y polietilenglicol con electrolitos.

Las advertencias principales del prospecto no están disponibles en los datos compilados; consultar el prospecto de la AEMPS para la información de seguridad completa.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en un estudio preclínico en ratas de 1996 y en el puntaje computacional de TxGNN, sin ensayos clínicos ni estudios en humanos (nivel L4). Además, no se dispone del prospecto con advertencias y contraindicaciones, por lo que no puede avanzarse al cribado de seguridad.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de la AEMPS (advertencias y contraindicaciones), un vacío de datos bloqueante.
- Completar los datos del mecanismo de acción desde DrugBank.
- Replicar los hallazgos preclínicos en modelos modernos de hipertensión pulmonar por hipoxia, y evaluar después estudios en humanos de fase temprana.
- Evaluar el perfil de seguridad en pacientes con enfermedad pulmonar, considerando hipotensión, función renal y potasio.
- Valorar otras indicaciones predichas con mayor respaldo, como los trastornos cerebrovasculares (por ejemplo, oclusión de arteria cerebral e infarto cerebral), que están más cerca de las indicaciones originales del fármaco.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Hay 20 autorizaciones vigentes en total (todas de principio activo único); aquí se muestran las 5 principales" | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: ramipril prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=245d3580-77c6-4c0f-b324-c8514b792c59) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ACOVIL 10 mg COMPRIMIDOS | Sección con fuente añadida | [ACOVIL 10 mg COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/65104/FT_65104.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

