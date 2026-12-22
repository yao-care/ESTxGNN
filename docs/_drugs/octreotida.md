---
layout: default
title: Octreotida
parent: Solo predicción del modelo (L5)
nav_order: 776
evidence_level: L5
indication_count: 2
drugbank_id: DB00104
monitor_inn: "Octreotide"
predicted_indications: ["vulvar inverted follicular keratosis", "seborrheic keratosis"]
last_modified_at: 2026-12-22
description: "Octreotida: nueva indicación predicha, Queratosis folicular invertida vulvar (vulvar inverted follicular keratosis) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 19 (comercializadas: 9; autorizadas no comercializadas: 6)"
---

# Octreotida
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

## Octreotida: Queratosis folicular invertida vulvar (vulvar inverted follicular keratosis)
{: .text-alpha }

## Resumen en Una Frase

Octreótida es un fármaco con múltiples autorizaciones en España, tanto en solución inyectable como en suspensión inyectable de liberación prolongada.
El modelo TxGNN predice que podría ser efectivo para la **queratosis folicular invertida vulvar (vulvar inverted follicular keratosis)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** en los datos compilados que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Queratosis folicular invertida vulvar (vulvar inverted follicular keratosis) |
| Puntaje de Predicción TxGNN | 0.9958 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 9 de 19; autorizadas no comercializadas: 6; revocadas o suspendidas: 4) |
| Número de Autorizaciones | 19 (comercializadas: 9) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Octreotida (traducción no oficial): «Sandostatin Inyectable ejerce acciones farmacológicas similares a las de la hormona natural somatostatina. Es un inhibidor aún más potente de la GH, el glucagón y la insulina que la somatostatina. […] En virtud de estas acciones farmacológicas, la octreotida se ha utilizado para tratar los síntomas asociados con los tumores carcinoides metastásicos (rubefacción y diarrea) y los adenomas secretores de VIP (diarrea acuosa).» Texto original en inglés: "Sandostatin Injection exerts pharmacologic actions similar to the natural hormone, somatostatin. It is an even more potent inhibitor of GH, glucagon, and insulin than somatostatin. […] By virtue of these pharmacological actions, octreotide has been used to treat the symptoms associated with metastatic carcinoid tumors (flushing and diarrhea), and VIP secreting adenomas (watery diarrhea)." ([DailyMed: Sandostatin (octreotide acetate) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4e2c9856-1836-49f0-9472-4dbeeb408f39), versión del 2026-07-22; consultado el 2026-12-21). Octreótida se conoce como análogo sintético de la somatostatina, pero este informe no cuenta con una fuente que permita detallar un vínculo mecanístico con la nueva indicación.

La predicción del modelo TxGNN proviene de patrones computacionales y no de evidencia clínica directa. No se ha podido establecer una relación mecanística o clínica entre el uso original del fármaco y una lesión cutánea benigna vulvar como la queratosis folicular invertida. Por ello, la predicción debe considerarse una hipótesis exploratoria.

## Información de Mercado en España

Las autorizaciones locales incluyen presentaciones de solución inyectable y de polvo y disolvente para suspensión inyectable (incluidas de liberación prolongada). A continuación se listan cinco autorizaciones vigentes principales:

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 62140 | SANDOSTATIN LAR 20 mg POLVO Y DISOLVENTE PARA SUSPENSION INYECTABLE | POLVO Y DISOLVENTE PARA SUSPENSIÓN INYECTABLE | Novartis Farmaceutica S.A. | Comercializada |
| 62141 | SANDOSTATIN LAR 30 mg POLVO Y DISOLVENTE PARA SUSPENSION INYECTABLE | POLVO Y DISOLVENTE PARA SUSPENSIÓN INYECTABLE | Novartis Farmaceutica S.A. | Comercializada |
| 69526 | OCTREOTIDA GP-PHARM 0,5 mg/ml SOLUCION INYECTABLE Y PARA PERFUSION EFG | SOLUCIÓN INYECTABLE Y PARA PERFUSIÓN | Gp Pharm S.A. | Comercializada |
| 62139 | SANDOSTATIN LAR 10 mg POLVO Y DISOLVENTE PARA SUSPENSION INYECTABLE | POLVO Y DISOLVENTE PARA SUSPENSIÓN INYECTABLE | Novartis Farmaceutica S.A. | Comercializada |
| 74584 | OCTREOTIDA SUN 100 MICROGRAMOS/ML SOLUCION INYECTABLE EFG | SOLUCIÓN INYECTABLE | Sun Pharmaceutical Industries (Europe) B.V. | Comercializada |

Se muestran 5 de 19 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción carece de ensayos clínicos, publicaciones y datos mecanísticos, por lo que solo se sustenta en el modelo (nivel L5). Además, no se dispone de información de seguridad del prospecto.

**Para avanzar se necesita:**
- Datos del mecanismo de acción del fármaco y su posible vínculo con la nueva indicación
- Revisión de la literatura y de registros de ensayos sobre la queratosis folicular invertida vulvar
- Información de seguridad (advertencias y contraindicaciones) obtenida del prospecto de la AEMPS
- Evaluación de si la vía de administración inyectable es compatible con una lesión cutánea localizada

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Sandostatin (octreotide acetate) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4e2c9856-1836-49f0-9472-4dbeeb408f39) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Sandostatin (octreotide acetate) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4e2c9856-1836-49f0-9472-4dbeeb408f39) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

