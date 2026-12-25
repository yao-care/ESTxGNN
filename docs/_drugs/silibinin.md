---
layout: default
title: Silibinin
parent: Solo predicción del modelo (L5)
nav_order: 734
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Silibinin: nueva indicación predicha, Hemoglobinopatía (nivel de evidencia L5). Indicación original: No disponible (los textos de indicación de las autorizaciones están v…"
monitor_inn: "silibinin"
predicted_indications: ["hemoglobinopathy", "thrombotic disease", "antithrombin deficiency type 2", "heparin cofactor 2 deficiency", "rheumatoid arthritis", "factor 5 excess with spontaneous thrombosis", "beta-thalassemia with other manifestations", "thrombophilia", "partial deletion of the short arm of chromosome 16", "severe nonproliferative diabetic retinopathy"]
drugbank_id: DB09298
---

# Silibinin
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **10** 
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

## Silibinina: De Indicación No Especificada a Hemoglobinopatía
{: .text-alpha }

## Resumen en Una Frase

Silibinina es un compuesto derivado del cardo mariano (silimarina) que consta en los datos de CIMA (AEMPS) en perfusión intravenosa y en cápsulas; los datos compilados no incluyen el texto de la indicación aprobada.
El modelo TxGNN predice que podría ser efectivo para **hemoglobinopatía**, con **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección actualmente.
Se trata únicamente de una predicción computacional.

<!-- review:begin es-lic-20261201s-silibinin-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Silibinina es un compuesto derivado del cardo mariano (silimarina), comercializado en España en perfusión intravenosa y en cápsulas;" Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-silibinin-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible (los textos de indicación de las autorizaciones están vacíos) |
| Nueva Indicación Predicha | Hemoglobinopatía |
| Puntaje de Predicción TxGNN | 0,9977 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 2) |
| Número de Autorizaciones | 2 (comercializadas: 2) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Actualmente no se dispone de datos detallados sobre el mecanismo de acción. Según la información conocida, silibinina es el principal componente activo de la silimarina, se utiliza como hepatoprotector y se le atribuyen propiedades antioxidantes y antiinflamatorias.

El enlace con la hemoglobinopatía es especulativo. Una hipótesis plausible, pero no verificada, es que su actividad antioxidante y hepatoprotectora podría ser relevante en estados de sobrecarga de hierro asociados a estas enfermedades. Los datos compilados no contienen ensayos ni literatura que lo respalden, y el puntaje alto (0,9977) proviene del modelo TxGNN (deep learning) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica.

Cabe señalar que otras indicaciones predichas tienen mayor respaldo. La **artritis reumatoide** (puntaje 0,9973, nivel L3) cuenta con 5 publicaciones, entre ellas un estudio piloto clínico (2016) sobre silibinina junto con metotrexato y una revisión sistemática (2024). Esta indicación se menciona como referencia, pero el informe se centra en la predicción de mayor puntaje.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para hemoglobinopatía.

---

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 59430 | SILIBININA VIATRIS 350 mg LIOFILIZADO PARA SOLUCION PARA PERFUSION | POLVO PARA SOLUCIÓN PARA PERFUSIÓN | Viatris Healthcare Limited | Comercializada |
| 52190 | LEGALON 150 mg CAPSULAS | CÁPSULA DURA | Cooper Consumer Health B.V. | Comercializada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

---

<!-- review:begin es-lsmpc-20261225-silibinin-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de SILIBININA VIATRIS 350 mg LIOFILIZADO PARA SOLUCION PARA PERFUSION (número de registro 59430), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento de la intoxicación por Amanita phalloides.

Fuente: [SILIBININA VIATRIS 350 mg LIOFILIZADO PARA SOLUCION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/59430/FT_59430.html), sección 4.1 Indicaciones terapéuticas; número de registro 59430; ficha técnica actualizada: 2025-11-29; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-silibinin-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para hemoglobinopatía es solo computacional (nivel L5), sin ensayos ni literatura, y no se dispone de datos de seguridad ni de mecanismo de acción.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de AEMPS (advertencias y contraindicaciones) y la indicación aprobada de cada autorización
- Completar los datos del mecanismo de acción desde DrugBank
- Realizar estudios preclínicos que evalúen un posible efecto en hemoglobinopatías, por ejemplo en sobrecarga de hierro
- Valorar, como alternativa con más respaldo, la artritis reumatoide, donde un ensayo controlado aleatorizado con potencia adecuada podría ser el siguiente paso

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | «comercializado en perfusión y cápsulas» → consta en CIMA | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de SILIBININA VIATRIS 350 mg LIOFILIZADO PARA SOLUCION PARA PERFUSION | Sección con fuente añadida | [SILIBININA VIATRIS 350 mg LIOFILIZADO PARA SOLUCION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/59430/FT_59430.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

