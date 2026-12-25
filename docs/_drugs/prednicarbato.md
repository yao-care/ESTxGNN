---
layout: default
title: Prednicarbato
parent: Solo predicción del modelo (L5)
nav_order: 868
evidence_level: L5
indication_count: 7
drugbank_id: DB01130
monitor_inn: "Prednicarbate"
predicted_indications: ["vulvar inverted follicular keratosis", "lichen planus pigmentosus", "hypertrophic lichen planus", "annular atrophic lichen planus", "lichen planus pemphigoides", "2-hydroxyethyl methacrylate sensitization", "primary cutaneous B-cell lymphoma"]
last_modified_at: 2026-12-25
description: "Prednicarbato: nueva indicación predicha, Queratosis folicular invertida vulvar (vulvar inverted follicular keratosis) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 8 (comercializadas: 6)"
---

# Prednicarbato
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **7** 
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

## Prednicarbato: Queratosis folicular invertida vulvar (vulvar inverted follicular keratosis)
{: .text-alpha }

## Resumen en Una Frase

Prednicarbato es un corticosteroide tópico de potencia media, con actividad antiinflamatoria, antiproliferativa e inmunosupresora.
El modelo TxGNN predice que podría ser útil para **queratosis folicular invertida vulvar (vulvar inverted follicular keratosis)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; se trata solo de una predicción computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Queratosis folicular invertida vulvar (vulvar inverted follicular keratosis) |
| Puntaje de Predicción TxGNN | 0.9988 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 6 de 8; revocadas o suspendidas: 2) |
| Número de Autorizaciones | 8 (comercializadas: 6) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Prednicarbato es (traducción no oficial): «Agonista del receptor de glucocorticoides». Texto original en inglés: "Glucocorticoid receptor agonist" ([ChEMBL CHEMBL1200386 (prednicarbate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200386), CC BY-SA 3.0; consultado el 2026-12-21). Según la información conocida, prednicarbato es un agonista del receptor de glucocorticoides de uso cutáneo, con efectos antiinflamatorios, antiproliferativos e inmunosupresores.

Mecanísticamente, existe un vínculo plausible con una lesión queratinocítica inflamatoria o hiperproliferativa. Sin embargo, la queratosis folicular invertida es, en general, una lesión benigna que se trata mediante escisión u observación, por lo que el beneficio real de un corticosteroide tópico es incierto.

El puntaje elevado (0,9988) es únicamente una predicción computacional y probablemente refleja la asociación general de esta clase de fármacos con las dermatosis. No sustituye a la evidencia clínica.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 60458 | BATMEN 2,5 MG/G CREMA | CREMA | A. Menarini Latin America S.L. | Comercializada |
| 60370 | PEITEL 2,5 MG/G POMADA | POMADA | Galenicum Derma S.L. | Comercializada |
| 60372 | PEITEL 2,5 MG/G CREMA | CREMA | Galenicum Derma S.L. | Comercializada |
| 60456 | BATMEN 2,5 MG/G POMADA | POMADA | A. Menarini Latin America S.L. | Comercializada |
| 60393 | PEITEL 2,5 MG/G SOLUCION CUTANEA | SOLUCIÓN CUTÁNEA | Galenicum Derma S.L. | Comercializada |

Se muestran 5 de 8 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Se muestran 5 de las 8 autorizaciones; 6 están vigentes y 2 canceladas.

<!-- review:begin es-lsmpc-20261225-prednicarbato-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de PEITEL 2,5 MG/G CREMA (número de registro 60372), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Peitel está indicado para el tratamiento sintomático de afecciones cutáneas inflamatorias que responden al tratamiento tópico con corticosteriodes, como la dermatitis atópica y la psoriasis (excluyendo la psoriasis en placas extensas).

Fuente: [PEITEL 2,5 MG/G CREMA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/60372/FT_60372.html), sección 4.1 Indicaciones terapéuticas; número de registro 60372; ficha técnica actualizada: 2024-11-29; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-prednicarbato-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el modelo y en razonamiento de clase farmacológica, sin ensayos ni publicaciones sobre esta enfermedad (nivel L5). Además, la lesión suele ser benigna y de manejo quirúrgico u observacional.

**Para avanzar se necesita:**
- Búsqueda sistemática de literatura y series de casos sobre corticosteroides tópicos en queratosis folicular invertida
- Datos de mecanismo de acción (MOA) y advertencias/contraindicaciones del prospecto de la AEMPS
- Valoración clínica de la necesidad real de tratamiento farmacológico frente a la escisión u observación
- Evaluación de la compatibilidad de vía y formulación para uso vulvar (mucosa y piel fina), incluido el riesgo de atrofia

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL1200386 (prednicarbate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200386) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL1200386 (prednicarbate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200386) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de PEITEL 2,5 MG/G CREMA | Sección con fuente añadida | [PEITEL 2,5 MG/G CREMA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/60372/FT_60372.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

