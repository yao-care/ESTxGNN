---
layout: default
title: Mebendazole
parent: Solo predicción del modelo (L5)
nav_order: 495
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
monitor_inn: "Mebendazole"
predicted_indications: ["acne (disease)"]
description: "Mebendazole: nueva indicación predicha, Acné (acne (disease)) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 2 (comercializadas: 2)"
---

# Mebendazole
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **1** 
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

## Mebendazole: Acné (acne (disease))
{: .text-alpha }

## Resumen en Una Frase

Mebendazol es un antihelmíntico originalmente utilizado para tratar infecciones parasitarias intestinales (enterobiasis, ascariasis y tricuriasis).
El modelo TxGNN predice que podría ser efectivo para **acné**,
pero actualmente **no hay ensayos clínicos** y solo hay **1 publicación** (un reporte de caso sobre esparganosis, no relacionado directamente con acné) que se relaciona con esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Acné (acne (disease)) |
| Puntaje de Predicción TxGNN | 0.9920 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 2) |
| Número de Autorizaciones | 2 (comercializadas: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Mebendazole (traducción no oficial): «El mebendazol, un bencimidazol, es un antihelmíntico. […] El mebendazol interfiere con la formación de tubulina celular en el helminto y causa cambios degenerativos ultraestructurales en su intestino. Como resultado, se alteran su captación de glucosa y sus funciones digestivas y reproductivas, lo que conduce a la inmovilización, la inhibición de la producción de huevos y la muerte del helminto.» Texto original en inglés: "Mebendazole, a benzimidazole, is an anthelmintic. […] Mebendazole interferes with cellular tubulin formation in the helminth and causes ultrastructural degenerative changes in its intestine. As a result, its glucose uptake and the digestive and reproductive functions are disrupted, leading to immobilization, inhibition of egg production and death of the helminth." ([DailyMed: Vermox (mebendazole) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a720c424-517a-461b-8e13-6c37caf8aa3f), versión del 2021-10-05; consultado el 2026-11-19). Mebendazol es un antihelmíntico de uso establecido en parasitosis intestinales, y su eficacia en esas indicaciones es conocida. Generalmente se le describe como inhibidor de la polimerización de la tubulina en los helmintos, aunque esto no figura en los datos compilados y debe verificarse.

No se ha establecido un vínculo mecanístico creíble entre mebendazol y el acné. Cualquier hipótesis, como un efecto antiinflamatorio o antiproliferativo por alteración de los microtúbulos, es especulativa y no está verificada. La similitud entre la indicación original (infecciones parasitarias) y el acné (enfermedad inflamatoria de la piel) no está evaluada.

El puntaje de TxGNN (0.9920) es solo una predicción del modelo y no está respaldado por evidencia clínica ni mecanística.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [7072899](https://pubmed.ncbi.nlm.nih.gov/7072899/) | 1982 | Reporte de caso | The American Journal of Tropical Medicine and Hygiene | Caso de esparganosis proliferativa humana en Venezuela, con lesiones nodulares y papulares de aspecto similar al acné, abscesos subcutáneos, anemia y eosinofilia. No evalúa mebendazol como tratamiento del acné. |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 53775 | LOMPER 20 mg/ml SUSPENSION ORAL | SUSPENSIÓN ORAL | Esteve Pharmaceuticals S.A. | Comercializada |
| 51200 | LOMPER 100 mg COMPRIMIDOS | COMPRIMIDO | Esteve Pharmaceuticals S.A. | Comercializada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-mebendazole-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de LOMPER 100 mg COMPRIMIDOS (número de registro 51200), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Lomper está indicado en el tratamiento de las siguientes parasitosis intestinales, tanto simples como mixtas (ver sección 5.1):
> - Enterobiasis (oxiuriasis)
> - Trichuriasis
> - Ascariasis
> - Anquilostomiasis
> - Necatoriasis

Fuente: [LOMPER 100 mg COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/51200/FT_51200.html), sección 4.1 Indicaciones terapéuticas; número de registro 51200; ficha técnica actualizada: 2026-08-20; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-mebendazole-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones (según el grafo de conocimiento, no del prospecto)**: enfermedad hepática y enfermedad de la vesícula biliar.
- **Interacciones Farmacológicas**: se identificaron 10 interacciones.
  - Moderadas: metronidazol, yoduro I-131, yoduro I-123, fenobarbital, carbamazepina, ritonavir, fosfenitoína, fenitoína y primidona.
  - Leve: cimetidina.

Para las advertencias y contraindicaciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo (nivel L5): no hay ensayos clínicos, la única publicación no respalda el uso en acné y no existe un vínculo mecanístico establecido. Además, falta la información de seguridad del prospecto.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de la AEMPS (advertencias y contraindicaciones) para completar el cribado de seguridad.
- Confirmar el mecanismo de acción en DrugBank y evaluar su plausibilidad en acné.
- Realizar una búsqueda bibliográfica dirigida (estudios preclínicos o clínicos de mebendazol en acné o dermatología).
- Evaluar la compatibilidad de la vía de administración (oral frente a la tópica habitual en acné).
- Valorar la relevancia de las contraindicaciones hepáticas y biliares y las interacciones con inductores enzimáticos.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Vermox (mebendazole) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a720c424-517a-461b-8e13-6c37caf8aa3f) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de LOMPER 100 mg COMPRIMIDOS | Sección con fuente añadida | [LOMPER 100 mg COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/51200/FT_51200.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

