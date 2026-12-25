---
layout: default
title: Eplerenone
parent: Solo predicción del modelo (L5)
nav_order: 298
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
monitor_inn: "eplerenone"
predicted_indications: ["pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "malignant hypertensive renal disease", "Braddock syndrome"]
description: "Eplerenone: nueva indicación predicha, Pulmonary hypertension owing to lung disease and/or hypoxia (nivel de evidencia L5). En España, autorizaciones de la AEMPS: al menos 20"
---

# Eplerenone
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **4** 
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

## Eplerenone: Pulmonary hypertension owing to lung disease and/or hypoxia
{: .text-alpha }

## Resumen en Una Frase

Eplerenona es un antagonista selectivo del receptor de mineralocorticoides, utilizado originalmente para el tratamiento de la hipertensión arterial.
El modelo TxGNN predice que podría ser efectivo para **hipertensión pulmonar debida a enfermedad pulmonar y/o hipoxia**,
pero actualmente no existen ensayos clínicos registrados y solo hay **13 publicaciones**, en su mayoría preclínicas o indirectas, que respaldan esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Pulmonary hypertension owing to lung disease and/or hypoxia |
| Puntaje de Predicción TxGNN | 0.9950 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 14; autorizadas no comercializadas: 2; revocadas o suspendidas: 4) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Eplerenone (traducción no oficial): «La eplerenona se une al receptor de mineralocorticoides y bloquea la unión de la aldosterona, un componente del sistema renina-angiotensina-aldosterona (SRAA). La síntesis de aldosterona, que tiene lugar principalmente en la glándula suprarrenal, está modulada por múltiples factores, entre ellos la angiotensina II y mediadores ajenos al SRAA, como la hormona adrenocorticotropa (ACTH) y el potasio.» Texto original en inglés: "Eplerenone binds to the mineralocorticoid receptor and blocks the binding of aldosterone, a component of the renin-angiotensin-aldosterone-system (RAAS). Aldosterone synthesis, which occurs primarily in the adrenal gland, is modulated by multiple factors, including angiotensin II and non-RAAS mediators such as adrenocorticotropic hormone (ACTH) and potassium." ([DailyMed: Inspra (eplerenone) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1a52bedc-8e2c-4116-a296-a87770676b4a), versión del 2025-06-23; consultado el 2026-11-19). Según la información conocida, eplerenona es un antagonista selectivo del receptor de mineralocorticoides (MR), su eficacia en hipertensión arterial está establecida, y mecanísticamente podría ser aplicable a la hipertensión pulmonar asociada a hipoxia.

La hipoxia crónica activa la señalización del MR y la síntesis de aldosterona. Estudios preclínicos muestran que la hipoxia intermitente crónica induce fibrosis renal mediada por MR (PMID 35346763) y remodelado auricular, que eplerenona atenuó en ratas (PMID 35568141). Otros trabajos indican que la hipoxia aumenta la síntesis de aldosterona en células endoteliales de arteria pulmonar y favorece la fibrosis vascular pulmonar (PMID 25001622), y que eplerenona atenúa el remodelado vascular pulmonar en modelos de hipertensión arterial pulmonar (PMID 29499691, 35043674).

Sin embargo, el vínculo es indirecto: la evidencia procede de modelos animales y de estudios en apnea obstructiva del sueño con hipertensión sistémica, no de pacientes con hipertensión pulmonar por enfermedad pulmonar o hipoxia. El alto puntaje de TxGNN (0.995) es una predicción computacional, no una confirmación clínica.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

<!-- review:begin es-lic-20261105-eplerenone-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Se registran 20 autorizaciones vigentes (todas de monofármaco); se muestran las 5 primeras." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-eplerenone-1 -->

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [27230560](https://pubmed.ncbi.nlm.nih.gov/27230560/) | 2016 | Estudio clínico | Pol Arch Med Wewn | Efecto de eplerenona sobre la gravedad de la apnea obstructiva del sueño y la rigidez arterial en hipertensión resistente |
| [41483355](https://pubmed.ncbi.nlm.nih.gov/41483355/) | 2026 | Revisión | Curr Hypertens Rep | Bloqueo de aldosterona en hipertensión asociada a apnea del sueño |
| [15199296](https://pubmed.ncbi.nlm.nih.gov/15199296/) | 2004 | Revisión | Curr Opin Nephrol Hypertens | Activación del MR por glucocorticoides e hipertensión |
| [35043674](https://pubmed.ncbi.nlm.nih.gov/35043674/) | 2022 | Preclínico | Am J Physiol Lung Cell Mol Physiol | Antagonistas del MR (eplerenona y espironolactona) mejoran la interdependencia interventricular en HAP establecida (rata SU5416-hipoxia) |
| [29499691](https://pubmed.ncbi.nlm.nih.gov/29499691/) | 2018 | Preclínico | BMC Pulm Med | Eplerenona atenúa el remodelado vascular pulmonar más que el remodelado del ventrículo derecho en HAP |
| [25001622](https://pubmed.ncbi.nlm.nih.gov/25001622/) | 2014 | Preclínico | Circulation | La hipoxia regula al alza StAR y estimula la síntesis de aldosterona en células endoteliales pulmonares, promoviendo fibrosis vascular |
| [27006450](https://pubmed.ncbi.nlm.nih.gov/27006450/) | 2016 | Preclínico | FASEB J | La aldosterona regula al alza Raptor (mTORC1) y promueve la supervivencia anómala de células musculares lisas pulmonares |
| [35568141](https://pubmed.ncbi.nlm.nih.gov/35568141/) | 2022 | Preclínico | Cardiovasc Pathol | Eplerenona mejora el remodelado auricular inducido por hipoxia intermitente crónica en ratas |
| [35346763](https://pubmed.ncbi.nlm.nih.gov/35346763/) | 2022 | Preclínico | Exp Gerontol | La hipoxia intermitente crónica induce fibrosis renal mediante activación del MR |
| [39707386](https://pubmed.ncbi.nlm.nih.gov/39707386/) | 2024 | Preclínico | Cell Commun Signal | Eplerenona reduce alteraciones del metabolismo hepatocitario en cirrosis, con activación del MR inducida por hipoxia |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 75755 | EPLERENONA AUROVITAS SPAIN 50 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Aurovitas Spain, S.A.U. | Comercializada |
| 77916 | EPLERENONA ALTER 50 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Alter S.A. | Comercializada |
| 76350 | EPLERENONA COMBIX 25 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Combix S.L.U. | Comercializada |
| 83418 | EPLERENONA KRKA 50 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Krka D.D. Novo Mesto | Comercializada |
| 76182 | EPLERENONA STADA 25 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorio Stada S.L. | Comercializada |
| 77324 | EPLERENONA TEVA-RATIO 25 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Teva Pharma S.L.U. | Comercializada |
| 75725 | EPLERENONA VIR 50 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Industria Quimica Y Farmaceutica Vir S.A. | Comercializada |
| 75764 | EPLERENONA TECNIGEN 25 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Tecnimede España Industria Farmaceutica S.A. | Comercializada |
| 78658 | EPLERENONA VIATRIS 50 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Viatris Limited | Comercializada |
| 89225 | EPLERENONA TARBIS FARMA 25 MG COMPRIMIDOS RECUBIERTOS CON PELÍCULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Tarbis Farma S.L. | Comercializada |

Se muestran 10 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-eplerenone-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de EPLERENONA TEVA-RATIO 25 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG (número de registro 77324), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Eplerenona está indicado:
> - añadido a la terapia estándar incluyendo beta-bloqueantes, para reducir el riesgo de mortalidad y morbilidad cardiovascular (CV) en pacientes estables con disfunción ventricular izquierda (FEVI ≤ 40 %) y signos clínicos de insuficiencia cardiaca después de un infarto de miocardio (IM) reciente.
> - Para reducir el riesgo de mortalidad y morbilidad CV en pacientes adultos con insuficiencia cardiaca (crónica) de clase II de la New York Heart Associaton (NYHA) y disfunción sistólica ventricular izquierda (FEVI ≤ 30%) añadido a la terapia estándar óptima (ver sección 5.1).

Fuente: [EPLERENONA TEVA-RATIO 25 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/77324/FT_77324.html), sección 4.1 Indicaciones terapéuticas; número de registro 77324; ficha técnica actualizada: 2026-10-05; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-eplerenone-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento** (no proceden del prospecto): enfermedad hepática, enfermedad de la vesícula biliar, nefropatía diabética y enfermedad con función renal alterada.
- **Interacciones farmacológicas**: se identificaron 108 interacciones. Entre las de nivel **Mayor** figuran aprepitant, citrato de potasio, claritromicina, bicarbonato de potasio, cloruro de potasio y clotrimazol (riesgo relevante de hiperpotasemia con suplementos de potasio y de aumento de exposición con inhibidores de CYP3A4). Entre las de nivel **Moderado** figuran corticoides (hidrocortisona, dexametasona, betametasona, budesonida, prednisona, triamcinolona), ácido acetilsalicílico, bupropión, inhibidores de SGLT2 (canagliflozina, dapagliflozina, empagliflozina), dronabinol, nabilona y miconazol.

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La evidencia es de nivel L4: se basa en estudios preclínicos y estudios indirectos en apnea del sueño, sin ensayos clínicos ni datos en pacientes con hipertensión pulmonar por enfermedad pulmonar o hipoxia. El puntaje de TxGNN es alto, pero no sustituye a la evidencia clínica.

**Para avanzar se necesita:**
- Datos del mecanismo de acción desde fuentes oficiales (p. ej., DrugBank) para fortalecer el análisis mecanístico
- Advertencias y contraindicaciones del prospecto oficial de AEMPS (pendientes de obtener), requisito previo para cualquier cribado de seguridad
- Estudios clínicos exploratorios o ensayos de fase 2 en hipertensión pulmonar asociada a hipoxia o enfermedad pulmonar, con hemodinámica pulmonar como criterio de valoración
- Evaluación específica del riesgo de hiperpotasemia y deterioro de la función renal en esta población, así como de las interacciones de nivel mayor

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Se registran 20 autorizaciones vigentes (todas de monofármaco); se muestran las 5 primeras" | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Inspra (eplerenone) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1a52bedc-8e2c-4116-a296-a87770676b4a) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de EPLERENONA TEVA-RATIO 25 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | Sección con fuente añadida | [EPLERENONA TEVA-RATIO 25 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/77324/FT_77324.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

