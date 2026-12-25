---
layout: default
title: Bempedoic Acid
parent: Solo predicción del modelo (L5)
nav_order: 91
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Bempedoic Acid: nueva indicación predicha, Hipertiroidismo (nivel de evidencia L5). Indicación original: Hipercolesterolemia (conocimiento general"
monitor_inn: "bempedoic acid"
predicted_indications: ["hyperthyroidism", "resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta", "malignant catarrh", "infectious bovine rhinotracheitis", "cytomegalovirus infection", "hyperthyroxinemia", "drug-induced osteoporosis", "multiple endocrine neoplasia", "pregnancy associated osteoporosis"]
---

# Bempedoic Acid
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

## Ácido bempedoico: De Hipercolesterolemia a Hipertiroidismo
{: .text-alpha }

## Resumen en Una Frase

El ácido bempedoico es un hipolipemiante que inhibe la enzima ATP-citrato liasa (ACLY) y se comercializa en España para reducir el colesterol LDL (esta indicación original es conocimiento general del fármaco; los datos compilados no incluyen el texto de indicación de las autorizaciones).
El modelo TxGNN predice que podría ser efectivo para **hipertiroidismo**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección, por lo que se trata de una predicción puramente computacional.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Hipercolesterolemia (conocimiento general; el texto de indicación de las autorizaciones españolas no está disponible en los datos compilados) |
| Nueva Indicación Predicha | Hipertiroidismo |
| Puntaje de Predicción TxGNN | 0.9961 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 2) |
| Número de Autorizaciones | 2 (comercializadas: 2) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

El ácido bempedoico inhibe la ATP-citrato liasa (ACLY), una enzima situada por encima de la HMG-CoA reductasa en la síntesis hepática de colesterol. Una vez activado, reduce el colesterol LDL al aumentar la expresión de los receptores de LDL.

**No se ha identificado un vínculo mecanístico establecido con el hipertiroidismo.** El fármaco no tiene acción conocida sobre la síntesis ni la secreción de hormonas tiroideas. El puntaje elevado proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica, clínica ni bibliográfica. Por ello debe interpretarse con mucha cautela: un puntaje alto no equivale a plausibilidad biológica.

Un posible nexo indirecto sería el metabolismo lipídico, ya que las hormonas tiroideas influyen en el manejo hepático del colesterol. Sin embargo, no hay datos que demuestren que la inhibición de ACLY modifique la función tiroidea.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

---

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1201425002 | NILEMDO 180 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Daiichi Sankyo Europe Gmbh | Comercializada |
| 1201424002 | NUSTENDI 180 mg/10 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Daiichi Sankyo Europe Gmbh | Comercializada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Las autorizaciones de la tabla pertenecen a Daiichi Sankyo Europe GmbH.

<!-- review:begin es-lic-20261201s-bempedoic_acid-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Ambas autorizaciones están vigentes y pertenecen a Daiichi Sankyo Europe GmbH." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-bempedoic_acid-1 -->

---

<!-- review:begin es-lsmpc-20261225-bempedoic_acid-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de NILEMDO 180 mg COMPRIMIDOS RECUBIERTOS CON PELICULA (número de registro 1201425002), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Hipercolesterolemia y dislipidemia mixta
> Nilemdo está indicado en adultos con hipercolesterolemia primaria (familiar heterocigótica y no familiar) o dislipidemia mixta, como adyuvante a la dieta:
> - en combinación con una estatina o una estatina con otros tratamientos para la reducción de los lípidos en pacientes que no puedan alcanzar sus objetivos de colesterol de lipoproteínas de baja densidad (C-LDL) con la dosis máxima tolerada de una estatina (ver las secciones 4.2, 4.3 y 4.4), o
> - en monoterapia o en combinación con otros tratamientos para la reducción de los lípidos en pacientes intolerantes a las estatinas o en los que esté contraindicada una estatina.

Fuente: [NILEMDO 180 mg COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1201425002/FT_1201425002.html), sección 4.1 Indicaciones terapéuticas; número de registro 1201425002; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-bempedoic_acid-1 -->

## Consideraciones de Seguridad

- **Interacciones farmacológicas:** se consultaron las bases de datos de interacciones y se registraron 23 interacciones en total; en los datos compilados se detallan 20.
  - **Gravedad mayor (12):** corticosteroides (hidrocortisona, triamcinolona, dexametasona, betametasona, budesonida, prednisolona, prednisona, metilprednisolona, deflazacort, fludrocortisona), levofloxacino y simvastatina.
  - **Gravedad moderada (8):** empagliflozina, gliburida, repaglinida, rifaximina, rosuvastatina, selexipag, fexofenadina y revefenacina.

Para advertencias y contraindicaciones, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para hipertiroidismo se basa solo en el modelo (L5), sin ensayos, sin literatura y sin un mecanismo plausible. Por ahora no justifica una inversión de investigación.

**Para avanzar se necesita:**
- Una hipótesis mecanística que justifique la relación entre la inhibición de ACLY y la función tiroidea, con estudios preclínicos que la apoyen.
- Revisión del prospecto de la AEMPS para completar advertencias, contraindicaciones e indicaciones autorizadas.
- Evaluar como alternativa prioritaria la hipercolesterolemia familiar homocigota, que cuenta con evidencia L3 y un mecanismo coherente. Requeriría estudios prospectivos frente a evinacumab, lomitapida y terapias dirigidas a PCSK9.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | «ambas vigentes» → solo titular | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de NILEMDO 180 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | Sección con fuente añadida | [NILEMDO 180 mg COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1201425002/FT_1201425002.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

