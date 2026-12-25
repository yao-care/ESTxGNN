---
layout: default
title: Procainamida
parent: Solo predicción del modelo (L5)
nav_order: 879
evidence_level: L5
indication_count: 10
drugbank_id: DB01035
monitor_inn: "Procainamide"
predicted_indications: ["Tourette syndrome", "hyperthyroidism", "Prinzmetal angina", "methemoglobinemia, alpha type", "methemoglobinemia", "nephrogenic syndrome of inappropriate antidiuresis", "trichotillomania", "resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta", "methemoglobin reductase deficiency", "rheumatoid arthritis"]
last_modified_at: 2026-12-25
description: "Procainamida: nueva indicación predicha, Síndrome de Tourette (Tourette syndrome) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 1 (comercializadas: 1)"
---

# Procainamida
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

## Procainamida: Síndrome de Tourette (Tourette syndrome)
{: .text-alpha }

## Resumen en Una Frase

Procainamida es un antiarrítmico de clase IA que bloquea los canales de sodio. El modelo TxGNN predice que podría ser útil para el **síndrome de Tourette (Tourette syndrome)**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta predicción; se trata únicamente de una hipótesis computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Síndrome de Tourette (Tourette syndrome) |
| Puntaje de Predicción TxGNN | 0.9946 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Espana | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Procainamida (traducción no oficial): «La procainamida (PA) aumenta el período refractario efectivo de las aurículas y, en menor medida, el del sistema del haz de His-Purkinje y los ventrículos del corazón. Reduce la velocidad de conducción del impulso en las aurículas, las fibras de His-Purkinje y el músculo ventricular, pero tiene efectos variables sobre el nódulo auriculoventricular (A-V): una acción ralentizadora directa y un efecto vagolítico más débil que puede acelerar ligeramente la conducción A-V.» Texto original en inglés: "Procainamide (PA) increases the effective refractory period of the atria, and to a lesser extent the bundle of His-Purkinje system and ventricles of the heart. It reduces impulse conduction velocity in the atria, His-Purkinje fibers, and ventricular muscle, but has variable effects on the atrioventricular (A-V) node, a direct slowing action and a weaker vagolytic effect which may speed A-V conduction slightly." ([DailyMed: procainamide hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1ec3b767-66bb-4634-877e-71f70d501da0), versión del 2026-08-31; consultado el 2026-12-21). Según la información conocida, la procainamida es un bloqueador de canales de sodio de clase IA, usado en el control de arritmias.

El síndrome de Tourette se asocia principalmente con una disfunción de los circuitos dopaminérgicos y cortico-estriatales. No se ha documentado ningún mecanismo plausible que conecte el bloqueo de canales de sodio por parte de la procainamida con esta enfermedad.

Por tanto, el puntaje alto del modelo (0,9946) debe interpretarse solo como una señal computacional. No existe ningún estudio que la respalde, y la predicción debe tratarse con mucha cautela.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 22971 | BIOCORYL 100 MG/ML SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Mana Pharma S.L. | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-procainamida-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de BIOCORYL 100 MG/ML SOLUCION INYECTABLE (número de registro 22971), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Biocoryl está indicado para el tratamiento de las arritmias ventriculares potencialmente malignas en adultos mayores a 18 años.

Fuente: [BIOCORYL 100 MG/ML SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/22971/FT_22971.html), sección 4.1 Indicaciones terapéuticas; número de registro 22971; ficha técnica actualizada: 2024-08-27; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-procainamida-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción no cuenta con ensayos clínicos, publicaciones ni un mecanismo plausible, por lo que se ubica en el nivel L5 (solo predicción del modelo). No hay base suficiente para avanzar.

**Para avanzar se necesita:**
- Datos del mecanismo de acción de la procainamida (por ejemplo, desde DrugBank).
- Advertencias y contraindicaciones del prospecto de la AEMPS, actualmente ausentes y necesarias para cualquier evaluación de seguridad.
- Estudios preclínicos que justifiquen una relación entre el bloqueo de canales de sodio y los circuitos implicados en el síndrome de Tourette.
- Confirmación de la compatibilidad de la vía de administración (la presentación local es inyectable).

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: procainamide hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1ec3b767-66bb-4634-877e-71f70d501da0) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de BIOCORYL 100 MG/ML SOLUCION INYECTABLE | Sección con fuente añadida | [BIOCORYL 100 MG/ML SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/22971/FT_22971.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

