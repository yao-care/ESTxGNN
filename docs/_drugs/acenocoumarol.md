---
layout: default
title: Acenocoumarol
parent: Solo predicción del modelo (L5)
nav_order: 15
evidence_level: L5
indication_count: 3
monitor_inn: "acenocoumarol"
predicted_indications: ["heparin cofactor 2 deficiency", "factor 5 excess with spontaneous thrombosis", "antithrombin deficiency type 2"]
last_modified_at: 2026-12-25
description: "Acenocoumarol: nueva indicación predicha, Deficiencia de cofactor II de la heparina (heparin cofactor 2 deficiency) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 4 (comercializadas: 4)"
---

# Acenocoumarol
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **3** 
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

## Acenocumarol: antagonista de la vitamina K → Deficiencia de cofactor II de la heparina (heparin cofactor 2 deficiency)
{: .text-alpha }

## Resumen en Una Frase

Acenocumarol es un anticoagulante antagonista de la vitamina K que se comercializa en España en comprimidos.
El modelo TxGNN predice que podría ser efectivo para la **deficiencia de cofactor II de la heparina (heparin cofactor 2 deficiency)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata solo de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Deficiencia de cofactor II de la heparina (heparin cofactor 2 deficiency) |
| Puntaje de Predicción TxGNN | 0,9984 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 4 de 4) |
| Número de Autorizaciones | 4 (comercializadas: 4) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Acenocumarol es un antagonista de la vitamina K que inhibe VKORC1 y reduce la síntesis de los factores de coagulación dependientes de vitamina K (II, VII, IX y X) y de las proteínas C y S. Los datos compilados para este informe no incluyen una descripción detallada del mecanismo de acción; esta explicación se basa en la farmacología conocida del fármaco.

La deficiencia de cofactor II de la heparina es una trombofilia hereditaria en la que la inhibición de la trombina, activada por dermatán sulfato o heparina, está alterada. Una vía plausible es que, al reducir la generación de trombina mediante la disminución de factores de coagulación, se compense la pérdida de este inhibidor natural.

Esta relación se deduce únicamente de la farmacología y de la predicción del modelo. No se aportaron ensayos ni literatura sobre esta enfermedad, y el puntaje alto (0,9984) es una predicción del modelo, no evidencia clínica.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 58994 | SINTROM 1 mg COMPRIMIDOS | COMPRIMIDO | Merus Labs Luxco Ii S.À.R.L. | Comercializada |
| 88278 | ACENOCUMAROL AUROVITAS 1 MG COMPRIMIDOS EFG | COMPRIMIDO | Aurovitas Spain, S.A.U. | Comercializada |
| 88315 | ACENOCUMAROL AUROVITAS 4 MG COMPRIMIDOS EFG | COMPRIMIDO | Aurovitas Spain, S.A.U. | Comercializada |
| 25670 | SINTROM 4 mg COMPRIMIDOS | COMPRIMIDO | Merus Labs Luxco Ii S.À.R.L. | Comercializada |

Se muestran las 4 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-acenocoumarol-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ACENOCUMAROL AUROVITAS 1 MG COMPRIMIDOS EFG (número de registro 88278), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento y profilaxis de las afecciones tromboembólicas

Fuente: [ACENOCUMAROL AUROVITAS 1 MG COMPRIMIDOS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/88278/FT_88278.html), sección 4.1 Indicaciones terapéuticas; número de registro 88278; ficha técnica actualizada: 2025-07-22; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-acenocoumarol-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 117 interacciones potenciales, todas ellas sin nivel de gravedad clasificado en los datos disponibles. Entre las primeras listadas figuran: calcitriol, pantoprazol, morfina, metformina, omeprazol, lansoprazol, vancomicina, prednisona, hidrocortisona, cloruro de potasio, prednisolona, ranitidina, metronidazol, ácido acetilsalicílico, budesonida, dexametasona, rosiglitazona, lactulosa, simvastatina y rosuvastatina.

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el modelo TxGNN y en un razonamiento mecanístico, sin ensayos clínicos ni publicaciones que estudien directamente la deficiencia de cofactor II de la heparina. Por ello el nivel de evidencia es L5.

**Para avanzar se necesita:**
- Revisión sistemática de la literatura sobre antagonistas de la vitamina K en la deficiencia de cofactor II de la heparina
- Datos del mecanismo de acción detallados
- Advertencias y contraindicaciones extraídas del prospecto de la AEMPS
- Evaluación de la gravedad de las interacciones farmacológicas, dado su volumen (117)
- Estudios clínicos u observacionales que evalúen eficacia y seguridad en esta población

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ACENOCUMAROL AUROVITAS 1 MG COMPRIMIDOS EFG | Sección con fuente añadida | [ACENOCUMAROL AUROVITAS 1 MG COMPRIMIDOS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/88278/FT_88278.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

