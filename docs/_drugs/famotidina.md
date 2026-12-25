---
layout: default
title: Famotidina
parent: Solo predicción del modelo (L5)
nav_order: 428
evidence_level: L5
indication_count: 4
drugbank_id: DB00927
monitor_inn: "Famotidine"
predicted_indications: ["duodenal obstruction", "abnormality of glucagon secretion", "multiple endocrine neoplasia", "acne (disease)"]
last_modified_at: 2026-12-25
description: "Famotidina: nueva indicación predicha, obstrucción duodenal (duodenal obstruction) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 13 (comercializadas: 9; autorizadas no comercializadas: 4)"
---

# Famotidina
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

## Famotidina: obstrucción duodenal (duodenal obstruction)
{: .text-alpha }

## Resumen en Una Frase

Famotidina es un antagonista de los receptores H2 de la histamina que reduce la secreción de ácido gástrico.
El modelo TxGNN predice que podría ser útil para la **obstrucción duodenal (duodenal obstruction)**,
pero actualmente solo hay **2 publicaciones** (ambas reportes de caso quirúrgicos que no evalúan famotidina) y **ningún ensayo clínico**, por lo que la evidencia es únicamente predictiva.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | obstrucción duodenal (duodenal obstruction) |
| Puntaje de Predicción TxGNN | 0.9999 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 9 de 13; autorizadas no comercializadas: 4) |
| Número de Autorizaciones | 13 (comercializadas: 9) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Famotidina bloquea los receptores H2 de las células parietales del estómago y disminuye la producción de ácido. En los datos compilados para este informe no hay una descripción detallada del mecanismo de acción, por lo que este resumen se basa en la clase farmacológica conocida.

Mecanísticamente, reducir el ácido podría aliviar el daño de la mucosa asociado a úlceras que contribuyen a la estenosis duodenal. Sin embargo, no resolvería una obstrucción mecánica fija. El puntaje tan alto del modelo probablemente refleja la cercanía en la red de relaciones con la enfermedad ulcerosa ácido-péptica y duodenal, más que un efecto terapéutico directo sobre la obstrucción.

Las dos publicaciones recuperadas (úlcera marginal gigante y afectación duodenal en enfermedad de Crohn) son reportes de caso quirúrgicos que no estudian famotidina como tratamiento de la obstrucción. Por ello no constituyen evidencia directa y el nivel se mantiene en L5.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [8165479](https://pubmed.ncbi.nlm.nih.gov/8165479/) | 1994 | Reporte de caso | Surgical Endoscopy | Úlcera marginal gigante como complicación de la gastroenterostomía; puede causar dolor, hemorragia, obstrucción, perforación y fístula. No evalúa famotidina. |
| [9306611](https://pubmed.ncbi.nlm.nih.gov/9306611/) | 1997 | Reporte de caso | Surgery Today | Tratamiento quirúrgico de afectación duodenal por enfermedad de Crohn con obstrucción persistente de la salida gástrica. No evalúa famotidina. |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 63319 | FAMOTIDINA CINFA 20 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO | Laboratorios Cinfa S.A. | Comercializada |
| 66094 | FAMOTIDINA NORMON 40 MG COMPRIMIDOS RECUBIERTOS CON PELÍCULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Normon S.A. | Comercializada |
| 63713 | FAMOTIDINA ARISTO 40 mg COMPRIMIDOS EFG | COMPRIMIDO | Aristo Pharma Iberia S.L. | Comercializada |
| 63317 | FAMOTIDINA CINFA 40 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO | Laboratorios Cinfa S.A. | Comercializada |
| 63712 | FAMOTIDINA ARISTO 20 mg COMPRIMIDOS EFG | COMPRIMIDO | Aristo Pharma Iberia S.L. | Comercializada |

Se muestran 5 de 13 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Hay 13 autorizaciones en total; la tabla muestra solo las 5 principales.

<!-- review:begin es-lsmpc-20261225-famotidina-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de FAMOTIDINA ARISTO 40 mg COMPRIMIDOS EFG (número de registro 63713), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Famotidina está indicada en úlcera duodenal, úlcera gástrica benigna, síndromes hipersecretores tales como el síndrome Zollinger-Ellison, y en la terapia de mantenimiento para reducir la recidiva de la úlcera duodenal y gástrica benigna. Tratamiento sintomático de la enfermedad por reflujo gastroesofágico que no ha respondido a las medidas higiénico-dietéticas y a los antiácidos. Esofagitis por reflujo gastroesofágico.

Fuente: [FAMOTIDINA ARISTO 40 mg COMPRIMIDOS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/63713/FT_63713.html), sección 4.1 Indicaciones terapéuticas; número de registro 63713; ficha técnica actualizada: 2025-11-28; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-famotidina-1 -->

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el modelo: no hay ensayos clínicos ni estudios que evalúen famotidina en obstrucción duodenal, y el mecanismo no explica un efecto sobre una obstrucción mecánica fija.

**Para avanzar se necesita:**
- Estudios clínicos o preclínicos que evalúen directamente famotidina en obstrucción duodenal
- Datos del mecanismo de acción y análisis de su vínculo con la nueva indicación
- Información de seguridad del prospecto de la AEMPS (advertencias y contraindicaciones), actualmente no disponible
- Definir si existe algún subgrupo (por ejemplo, estenosis de origen ulceroso) donde la supresión ácida tenga sentido clínico

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de FAMOTIDINA ARISTO 40 mg COMPRIMIDOS EFG | Sección con fuente añadida | [FAMOTIDINA ARISTO 40 mg COMPRIMIDOS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/63713/FT_63713.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

