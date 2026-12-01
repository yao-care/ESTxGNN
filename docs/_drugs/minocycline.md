---
layout: default
title: Minocycline
parent: Solo predicción del modelo (L5)
nav_order: 531
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "minocycline"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "exposure keratitis"]
description: "Minocycline: nueva indicación predicha, Queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 1 (comercializadas: 1)"
---

# Minocycline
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

## Minocycline: Queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis)
{: .text-alpha }

## Resumen en Una Frase

La minociclina es un antibiótico del grupo de las tetraciclinas, utilizado originalmente para tratar infecciones como las del tracto urinario, bronquitis, acné, ántrax, gonorrea y periodontitis.
El modelo TxGNN predice que podría ser efectiva para la **queratoconjuntivitis epitelial punteada**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata únicamente de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis) |
| Puntaje de Predicción TxGNN | 0.9963 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Minocycline es (traducción no oficial): «Inhibidor del ribosoma 70S bacteriano». Texto original en inglés: "Bacterial 70S ribosome inhibitor" ([ChEMBL CHEMBL1200881 (minocycline hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200881), CC BY-SA 3.0; consultado el 2026-12-01). Según la información conocida, la minociclina es una tetraciclina de uso sistémico, con eficacia comprobada en infecciones bacterianas y en acné, y mecanísticamente podría ser aplicable a patologías inflamatorias de la superficie ocular.

Una justificación plausible es que la minociclina posee propiedades antiinflamatorias y de inhibición de metaloproteinasas de matriz (MMP). Las tetraciclinas se emplean en inflamación de la superficie ocular, como la disfunción de las glándulas de Meibomio y la blefaritis. La queratoconjuntivitis epitelial punteada implica inflamación de la superficie ocular, por lo que existe un solapamiento teórico.

Este vínculo es hipotético y no está respaldado por los datos compilados para este informe. La ausencia de datos del mecanismo de acción original limita además la evaluación mecanística.

Como segunda predicción, el modelo propone la **queratitis por exposición** (puntaje 0,9920), también sin evidencia clínica. Su manejo principal es mecánico (lubricación, protección palpebral, corrección de la exposición), por lo que el posible beneficio de la minociclina es especulativo.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 51179 | MINOCIN 100 MG CÁPSULAS DURAS | CÁPSULA DURA | Teofarma S.R.L. | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

## Consideraciones de Seguridad

- **Contraindicaciones / enfermedades de riesgo según el grafo de conocimiento** (no proceden del texto del prospecto): enfermedad renal, piouréter, enfermedad hepática, enfermedad de la vesícula biliar, colitis por *Clostridium difficile*, enterocolitis necrosante perinatal, pseudotumor cerebral, hipertensión intracraneal y discinesia esofágica.
- **Interacciones Farmacológicas**: se identificaron 272 interacciones en total. Entre las de la muestra revisada, destacan las de nivel **mayor** con **isotretinoína** y **acitretina**. Entre las de nivel moderado figuran etinilestradiol, amoxicilina, ampicilina, ácido aminolevulínico tópico, citrato de sodio, asparaginasas, balsalazida, subcitrato de bismuto y potasio, fosfato y acetato de calcio, brentuximab vedotina y cannabidiol. Entre las de nivel menor: acetazolamida, hidroclorotiazida, amilorida y bumetanida.

Las advertencias y contraindicaciones del prospecto de AEMPS no están disponibles; consultar el prospecto para la información de seguridad completa.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo (nivel L5), sin ensayos clínicos ni literatura, y faltan los datos de seguridad del prospecto y el mecanismo de acción, por lo que no es posible avanzar a un cribado de seguridad.

**Para avanzar se necesita:**
- Descargar y analizar el prospecto de AEMPS (advertencias y contraindicaciones)
- Obtener los datos del mecanismo de acción desde DrugBank
- Revisión sistemática de la literatura sobre tetraciclinas/minociclina en queratoconjuntivitis y patologías de la superficie ocular
- Evaluar la compatibilidad de la vía de administración (la presentación autorizada es una cápsula oral; no hay datos de formulación oftálmica)
- Estudios preclínicos o piloto que respalden eficacia y seguridad ocular

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-12-01; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL1200881 (minocycline hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200881) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

