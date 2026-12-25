---
layout: default
title: Megestrol Acetate
parent: Solo predicción del modelo (L5)
nav_order: 501
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
monitor_inn: "Megestrol acetate"
predicted_indications: ["hereditary breast ovarian cancer syndrome", "borderline epithelial tumor of ovary", "uterine carcinosarcoma", "placenta cancer", "ovarian clear cell adenocarcinoma", "ovarian cancer", "malignant dysgerminomatous germ cell tumor of ovary"]
description: "Megestrol Acetate: nueva indicación predicha, Hereditary breast ovarian cancer syndrome (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 6 (comercializadas: 3; autorizadas no comercializadas: 1)"
---

# Megestrol Acetate
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **7** 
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

## Megestrol Acetate: Hereditary breast ovarian cancer syndrome
{: .text-alpha }

## Resumen en Una Frase

El acetato de megestrol es un progestágeno sintético, originalmente utilizado en el tratamiento del carcinoma de endometrio.
El modelo TxGNN predice que podría ser efectivo para **carcinoma endometrial de cuerpo uterino**, con **1 ensayo clínico** y **ninguna publicación** que respaldan directamente esta predicción.
Esta nueva indicación coincide en la práctica con la indicación original, por lo que no constituye un reposicionamiento propiamente dicho.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Hereditary breast ovarian cancer syndrome |
| Puntaje de Predicción TxGNN | 0.9989 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 3 de 6; autorizadas no comercializadas: 1; revocadas o suspendidas: 2) |
| Número de Autorizaciones | 6 (comercializadas: 3) |
| Decisión Recomendada | Proceed with Guardrails |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Megestrol Acetate (traducción no oficial): «Varios investigadores han informado sobre la propiedad estimulante del apetito del acetato de megestrol y su posible uso en la caquexia. Actualmente se desconoce el mecanismo preciso por el cual el acetato de megestrol produce efectos en la anorexia y la caquexia.» Texto original en inglés: "Several investigators have reported on the appetite enhancing property of megestrol acetate and its possible use in cachexia. The precise mechanism by which megestrol acetate produces effects in anorexia and cachexia is unknown at the present time." ([DailyMed: megestrol acetate prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2dc921d5-e423-4379-a345-151e87d13651), versión del 2026-04-14; consultado el 2026-11-19). Según la información conocida, el acetato de megestrol es un progestágeno que actúa a través de los receptores de progesterona y glucocorticoides. La terapia con progestágenos es un tratamiento hormonal establecido para el cáncer de endometrio con receptores hormonales positivos.

La nueva indicación predicha es esencialmente la indicación original, de modo que la alta puntuación del modelo es coherente con el uso clínico conocido. Esto respalda la validez de la predicción, pero no aporta un beneficio de reposicionamiento más allá de la indicación existente.

Otras predicciones del modelo, con menor respaldo, incluyen el cáncer de ovario (evidencia L2: un estudio de fase 2 con megestrol a dosis altas en cáncer epitelial de ovario refractario a platino, PMID 11593052, y revisiones sobre terapia hormonal) y el carcinosarcoma uterino (L4, solo evidencia indirecta). El resto de predicciones se basan únicamente en el modelo (L5) y quedan en espera (Hold).

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00729586](https://clinicaltrials.gov/study/NCT00729586) | Fase 2 | Completado | 73 | Ensayo aleatorizado de temsirolimus solo o combinado con terapia hormonal (megestrol y tamoxifeno) en carcinoma de endometrio avanzado, persistente o recurrente. El papel exacto del brazo con megestrol debe verificarse |

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para esta indicación.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 58775 | BOREA 160 mg COMPRIMIDOS | COMPRIMIDO | Viatris Healthcare Limited | Comercializada |
| 60783 | MAYGACE ALTAS DOSIS 40 mg/ml SUSPENSION ORAL | SUSPENSIÓN ORAL | Bausch Health Ireland Limited | Comercializada |
| 62011 | BOREA 160 mg GRANULADO PARA SUSPENSION ORAL EN SOBRES | GRANULADO | Viatris Healthcare Limited | Comercializada |
| 4376IP | MAYGACE ALTAS DOSIS 40 MG/ML SUSPENSION ORAL | SUSPENSIÓN ORAL | Bausch Health Ireland Limited | Autorizada, no comercializada |
| 62012 | MEGEFREN SOBRES | GRANULADO | Teva B.V. | Suspendida |
| 58773 | MEGEFREN 160 mg COMPRIMIDOS | COMPRIMIDO | Teva B.V. | Revocada |

Se muestran las 6 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Entre las autorizaciones figura BOREA 160 mg granulado para suspensión oral en sobres (62011).

<!-- review:begin es-lic-20261105-megestrol_acetate-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Hay una sexta autorización vigente (62011, BOREA 160 mg granulado para suspensión oral en sobres). Todas son monofármaco y están vigentes." Corregido: la frase hablaba de autorizaciones que no figuraban en la tabla anterior (por ejemplo, «la sexta», «las restantes» u «otras»). La tabla de Información de Mercado en España se genera desde el 2026-11-24 por programa a partir de los datos de CIMA (AEMPS) y las incluye; las cifras actuales están en el Resumen rápido. Actualizado el 2026-12-01: se retiran las cifras o el estado de las autorizaciones escritos en el texto; el estado actual figura en el Resumen rápido y en la tabla. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-megestrol_acetate-1 -->

<!-- review:begin es-lsmpc-20261225-megestrol_acetate-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de MAYGACE ALTAS DOSIS 40 mg/ml SUSPENSION ORAL (número de registro 60783), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Maygace Altas Dosis 40 mg/ml suspensión oral está indicado en el tratamiento de la anorexia-caquexia, o una significativa pérdida de peso inexplicable tanto en pacientes diagnosticados con el Síndrome de Inmunodeficiencia Adquirida (SIDA), como la asociada a pacientes con neoplasia avanzada.

Fuente: [MAYGACE ALTAS DOSIS 40 mg/ml SUSPENSION ORAL — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/60783/FT_60783.html), sección 4.1 Indicaciones terapéuticas; número de registro 60783; ficha técnica actualizada: 2025-03-21; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-megestrol_acetate-1 -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Terapia hormonal (progestágeno); no es un citotóxico convencional |
| Riesgo de Mielosupresión | Consultar las advertencias y precauciones del prospecto |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Consultar el prospecto; por las contraindicaciones del grafo de conocimiento, conviene vigilar glucemia, presión arterial y función hepática y renal. También se ha descrito supresión suprarrenal secundaria (PMID 10491532) |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

## Consideraciones de Seguridad

- **Contraindicaciones (según el grafo de conocimiento, no texto del prospecto)**: trastorno hipertensivo e hipertensión, enfermedad renal, piouréter, enfermedad hepática, enfermedad de la vesícula biliar, hiperglucemia, diabetes mellitus, cetoacidosis diabética, insuficiencia suprarrenal y enfermedad de Addison, hipogonadismo masculino, eunucoidismo, menopausia prematura y síndrome de insensibilidad a los andrógenos.
- **Interacciones farmacológicas**: se identificaron 100 interacciones, las mostradas son de nivel moderado. Destacan los antidiabéticos (acarbosa, metformina, pioglitazona, glimepirida, repaglinida, sitagliptina, saxagliptina, linagliptina, alogliptina, canagliflozina, dapagliflozina, empagliflozina, clorpropamida), los agonistas del receptor de GLP-1 (albiglutida, dulaglutida, semaglutida), las insulinas (aspart, degludec), el aprepitant y la claritromicina. El patrón sugiere un posible efecto sobre el control glucémico.

Para las advertencias y contraindicaciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
La indicación predicha coincide con la indicación original, y existe un ensayo de fase 2 completado en carcinoma de endometrio avanzado o recurrente. Sin embargo, no aporta valor de reposicionamiento nuevo, y la información de seguridad oficial y del mecanismo no está disponible.

**Para avanzar se necesita:**
- Obtener los datos de advertencias y contraindicaciones del prospecto de la AEMPS (carencia bloqueante para el cribado de seguridad).
- Completar los datos del mecanismo de acción desde DrugBank.
- Confirmar el diseño del brazo con megestrol en NCT00729586.
- Si se busca un reposicionamiento real, priorizar el cáncer de ovario (revisar PMID 11593052 y verificar la aplicabilidad de NCT00005975) y el carcinosarcoma uterino.
- Definir un plan de monitoreo para pacientes con diabetes, hipertensión o enfermedad hepática o renal.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | «Hay una sexta autorización vigente» → «Entre las autorizaciones vigentes figura» | Corregido (revisado el 2026-12-01; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: megestrol acetate prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2dc921d5-e423-4379-a345-151e87d13651) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de MAYGACE ALTAS DOSIS 40 mg/ml SUSPENSION ORAL | Sección con fuente añadida | [MAYGACE ALTAS DOSIS 40 mg/ml SUSPENSION ORAL — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/60783/FT_60783.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

