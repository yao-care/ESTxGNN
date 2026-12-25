---
layout: default
title: Risankizumab
parent: Evidencia alta (L1-L2)
nav_order: 704
evidence_level: L2
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "RISANKIZUMAB"
predicted_indications: ["dermatitis", "neonatal dermatomyositis", "amyopathic dermatomyositis", "acrodermatitis chronica atrophicans", "acne keloid", "secondary interstitial lung disease specific to childhood associated with a connective tissue disease", "hydroa vacciniforme, familial", "severe nonproliferative diabetic retinopathy", "pityriasis lichenoides", "acute lichenoid pityriasis"]
description: "Risankizumab: nueva indicación predicha, Dermatitis (nivel de evidencia L2). En España, autorizaciones de la AEMPS: 6 (comercializadas: 5; autorizadas no comercializadas: 1)"
---

# Risankizumab
{: .fs-9 }

Nivel de evidencia: **L2** | Indicaciones predichas: **10** 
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

## Risankizumab: Dermatitis
{: .text-alpha }

## Resumen en Una Frase

Risankizumab es un anticuerpo monoclonal humanizado que bloquea la subunidad p19 de la IL-23 y se utiliza originalmente para el tratamiento de la psoriasis.
El modelo TxGNN predice que podría ser efectivo para **dermatitis**, con **2 ensayos clínicos** y **20 publicaciones** relacionados.
Sin embargo, el único ensayo controlado de Fase 2 (en dermatitis atópica) no demostró eficacia, por lo que la predicción debe interpretarse con mucha cautela.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Dermatitis |
| Puntaje de Predicción TxGNN | 0.9998 |
| Nivel de Evidencia | L2 (un ECA de Fase 2 completado, con resultado no favorable) |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 5 de 6; autorizadas no comercializadas: 1) |
| Número de Autorizaciones | 6 (comercializadas: 5) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Risankizumab bloquea selectivamente la subunidad p19 de la IL-23, situada aguas arriba de la activación de las células Th17/Th22. Este mecanismo está bien validado en la psoriasis. Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Risankizumab (traducción no oficial): «Risankizumab-rzaa es un anticuerpo monoclonal IgG1 humanizado que se une selectivamente a la subunidad p19 de la citocina IL-23 humana e inhibe su interacción con el receptor de IL-23. La IL-23 es una citocina de origen natural que participa en las respuestas inflamatorias e inmunitarias.» Texto original en inglés: "Risankizumab-rzaa is a humanized IgG1 monoclonal antibody that selectively binds to the p19 subunit of human IL-23 cytokine and inhibits its interaction with the IL-23 receptor. IL-23 is a naturally occurring cytokine that is involved in inflammatory and immune responses." ([DailyMed: Skyrizi (risankizumab-rzaa) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7148c8eb-b39e-e20a-6494-a6df82392858), versión del 2026-10-23; consultado el 2026-11-19).

La dermatitis atópica está impulsada sobre todo por la vía Th2, y el eje IL-23 contribuye solo de forma menor, por lo que el fundamento mecanístico es más débil que en la psoriasis. El ensayo de Fase 2 (NCT03706040) no mostró una eficacia relevante frente a placebo, lo que concuerda con esa limitación. Es probable que el puntaje tan alto de TxGNN proceda del modelo TxGNN (deep learning) y refleje similitudes que el modelo aprendió entre enfermedades relacionadas, como la psoriasis, y no evidencia biológica independiente en dermatitis atópica.

Queda un posible nicho en fenotipos de solapamiento psoriasis/eccema, donde hay reportes de casos con uso combinado con dupilumab. También hay reportes de eccema paradójico durante el tratamiento con inhibidores de IL-23, lo que sugiere que el fármaco incluso podría provocar lesiones eccematosas en algunos pacientes.

---

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT03706040](https://clinicaltrials.gov/study/NCT03706040) | Fase 2 | Completado | 172 | Estudio aleatorizado, doble ciego y controlado con placebo de risankizumab en dermatitis atópica moderada-grave en adultos y adolescentes; la publicación asociada indica que no se demostró eficacia |
| [NCT07352566](https://clinicaltrials.gov/study/NCT07352566) | Fase 4 | Aún sin reclutar | 10 | Estudio de un microdispositivo cutáneo in situ para probar fármacos en dermatitis atópica y psoriasis; relevancia limitada para la eficacia |

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [36588137](https://pubmed.ncbi.nlm.nih.gov/36588137/) | 2023 | ECA | Dermatol Ther | Fase 2 aleatorizada, doble ciego y controlada con placebo de risankizumab en dermatitis atópica moderada-grave |
| [40856907](https://pubmed.ncbi.nlm.nih.gov/40856907/) | 2025 | Revisión sistemática | Am J Clin Dermatol | Manejo de la psoriasis eritrodérmica con terapias sistémicas |
| [40794374](https://pubmed.ncbi.nlm.nih.gov/40794374/) | 2025 | Revisión sistemática | Inflammopharmacology | Efectos terapéuticos y paradójicos de los inhibidores de interleucinas en el liquen plano |
| [41822639](https://pubmed.ncbi.nlm.nih.gov/41822639/) | 2026 | Revisión sistemática | Cureus | Resultados cardiovasculares de los biológicos en enfermedades dermatológicas inflamatorias |
| [39201826](https://pubmed.ncbi.nlm.nih.gov/39201826/) | 2024 | Revisión | Children (Basel) | Biológicos y moléculas pequeñas en alopecia areata, psoriasis, dermatitis atópica e hidradenitis pediátricas |
| [31098898](https://pubmed.ncbi.nlm.nih.gov/31098898/) | 2019 | Revisión | Drugs | Primera aprobación global de risankizumab (Japón, 2019) en psoriasis y variantes |
| [33078990](https://pubmed.ncbi.nlm.nih.gov/33078990/) | 2020 | Revisión | Expert Opin Biol Ther | Biológicos actuales y emergentes en dermatitis atópica pediátrica |
| [39668419](https://pubmed.ncbi.nlm.nih.gov/39668419/) | 2025 | Cohorte | Int J Dermatol | Efectividad y seguridad de dupilumab combinado con risankizumab en dermatitis atópica y psoriasis concomitantes |
| [41645692](https://pubmed.ncbi.nlm.nih.gov/41645692/) | 2026 | Reporte de caso | Dermatol Rep | Upadacitinib para el eccema paradójico inducido por inhibidores de IL-23 |
| [33185530](https://pubmed.ncbi.nlm.nih.gov/33185530/) | 2020 | Reporte de caso | Eur J Dermatol | Erupción eccematosa en pacientes con psoriasis durante el tratamiento con risankizumab |

---

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1191361005 | SKYRIZI 360 MG SOLUCION INYECTABLE EN CARTUCHO | SOLUCIÓN INYECTABLE EN CARTUCHO | Abbvie Deutschland Gmbh & Co. Kg | Comercializada |
| 1191361004 | SKYRIZI 600 MG CONCENTRADO PARA SOLUCION PARA PERFUSION | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Abbvie Deutschland Gmbh & Co. Kg | Comercializada |
| 1191361002 | SKYRIZI 150 mg SOLUCION INYECTABLE EN PLUMA PRECARGADA | SOLUCIÓN INYECTABLE EN PLUMA PRECARGADA | Abbvie Deutschland Gmbh & Co. Kg | Comercializada |
| 1191361007 | SKYRIZI 180 MG SOLUCION INYECTABLE EN CARTUCHO | SOLUCIÓN INYECTABLE EN CARTUCHO | Abbvie Deutschland Gmbh & Co. Kg | Comercializada |
| 1191361003 | SKYRIZI 150 mg SOLUCION INYECTABLE EN JERINGA PRECARGADA | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Abbvie Deutschland Gmbh & Co. Kg | Comercializada |
| 1191361001 | SKYRIZI 75 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Abbvie Deutschland Gmbh & Co. Kg | Autorizada, no comercializada |

Se muestran las 6 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

---

<!-- review:begin es-lsmpc-20261225-risankizumab-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de SKYRIZI 150 mg SOLUCION INYECTABLE EN PLUMA PRECARGADA (número de registro 1191361002), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Psoriasis en placas
> Skyrizi está indicado para el tratamiento de la psoriasis en placas de moderada a grave en adultos que sean candidatos a tratamiento sistémico.
> Artritis psoriásica
> Skyrizi, solo o en combinación con metotrexato (MTX), está indicado para el tratamiento de la artritis psoriásica activa en adultos que han tenido una respuesta inadecuada o que han sido intolerantes a uno o más fármacos antirreumáticos modificadores de la enfermedad (FAMEs).

Fuente: [SKYRIZI 150 mg SOLUCION INYECTABLE EN PLUMA PRECARGADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1191361002/FT_1191361002.html), sección 4.1 Indicaciones terapéuticas; número de registro 1191361002; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-risankizumab-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 78 interacciones. Entre las principales:
  - **Mayor**: adalimumab, baricitinib, certolizumab pegol, cladribina.
  - **Moderada**: roflumilast, tacrolimus, azatioprina, ciclosporina, alefacept, alemtuzumab, anakinra, canakinumab, denosumab, y algunas vacunas (toxoide tetánico, ántrax, cólera de cepa viva).
  - **Menor**: sales de zinc (sulfato, acetato, gluconato, cloruro).
  
  En general se trata de riesgo aditivo de inmunosupresión; las vacunas de microorganismos vivos requieren especial atención.
- Reportes de la literatura describen eccema paradójico durante el tratamiento con inhibidores de IL-23, incluido risankizumab (incidencia estimada del 1-3% en pacientes con psoriasis tratados con biológicos).

Para advertencias y contraindicaciones, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
El único ensayo controlado de Fase 2 en dermatitis atópica no demostró eficacia frente a placebo y el fundamento mecanístico es débil (enfermedad dominada por Th2). El alto puntaje de TxGNN parece reflejar la vecindad con la psoriasis más que evidencia propia.

**Para avanzar se necesita:**
- Datos detallados del mecanismo de acción y de las advertencias y contraindicaciones del prospecto de la AEMPS.
- Análisis completo del ensayo NCT03706040 y de sus subgrupos, para evaluar si algún fenotipo se beneficia.
- Estudios específicos en fenotipos de solapamiento psoriasis/eccema, si se quiere explorar ese nicho.
- Evaluación del riesgo de eccema paradójico y de las interacciones con otros inmunosupresores.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Skyrizi (risankizumab-rzaa) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7148c8eb-b39e-e20a-6494-a6df82392858) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de SKYRIZI 150 mg SOLUCION INYECTABLE EN PLUMA PRECARGADA | Sección con fuente añadida | [SKYRIZI 150 mg SOLUCION INYECTABLE EN PLUMA PRECARGADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1191361002/FT_1191361002.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

