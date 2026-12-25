---
layout: default
title: Carbetocin
parent: Solo predicción del modelo (L5)
nav_order: 145
evidence_level: L5
indication_count: 2
monitor_inn: "carbetocin"
predicted_indications: ["isotretinoin-like syndrome", "Goodman syndrome"]
last_modified_at: 2026-12-25
description: "Carbetocin: nueva indicación predicha, Síndrome similar a la isotretinoína (isotretinoin-like syndrome) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 4 (comercializadas: 3; autorizadas no comercializadas: 1)"
---

# Carbetocin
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

## Carbetocina: agonista del receptor de oxitocina → síndrome similar a la isotretinoína (isotretinoin-like syndrome)
{: .text-alpha }

## Resumen en Una Frase

Carbetocina es un análogo peptídico que actúa sobre el receptor de oxitocina y se utiliza para prevenir la hemorragia posparto por atonía uterina.
El modelo TxGNN predice que podría ser efectivo para el **síndrome similar a la isotretinoína (isotretinoin-like syndrome)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; se trata solo de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Síndrome similar a la isotretinoína (isotretinoin-like syndrome) |
| Puntaje de Predicción TxGNN | 0,9915 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 3 de 4; autorizadas no comercializadas: 1) |
| Número de Autorizaciones | 4 (comercializadas: 3) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Carbetocin es (traducción no oficial): «Agonista del receptor de oxitocina». Texto original en inglés: "Oxytocin receptor agonist" ([ChEMBL CHEMBL3301668 (carbetocin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3301668), CC BY-SA 3.0; consultado el 2026-11-19). Según la información farmacológica compilada, carbetocina es un agonista del receptor de oxitocina (OXTR), y su uso clínico conocido es la prevención de la hemorragia posparto por atonía uterina. Además, se está desarrollando una formulación intranasal para reducir el hambre extrema (hiperfagia) en el síndrome de Prader-Willi.

El síndrome similar a la isotretinoína es un trastorno congénito raro de malformaciones. El modelo probablemente lo vincula con carbetocina por rasgos compartidos con otros síndromes del desarrollo o genéticos. Sin embargo, los datos compilados no respaldan ninguna vía biológica que conecte el agonismo del receptor de oxitocina con esta enfermedad, por lo que el vínculo no está verificado.

El puntaje alto (0,9915) es únicamente una salida del modelo y no sustituye a la evidencia experimental o clínica.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 79228 | CARBETOCINA GP-PHARM 100 MICROGRAMOS SOLUCION INYECTABLE EN JERINGA PRECARGADA | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Gp Pharm S.A. | Comercializada |
| 68550 | DURATOBAL 100 microgramos/ml SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Ferring S.A.U. | Comercializada |
| 91641 | CARBETOCINA EVER PHARMA 100 MICROGRAMOS/ML SOLUCION INYECTABLE EFG | SOLUCIÓN INYECTABLE | Ever Valinject Gmbh | Comercializada |
| 91181 | CARBETOCINA FARMAK 100 MICROGRAMOS/ML SOLUCION INYECTABLE EFG | SOLUCIÓN INYECTABLE | Icm Farmak S.L. | Autorizada, no comercializada |

Se muestran las 4 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-carbetocin-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de CARBETOCINA EVER PHARMA 100 MICROGRAMOS/ML SOLUCION INYECTABLE EFG (número de registro 91641), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Carbetocina Ever Pharma está indicada para la prevención de la hemorragia posparto por atonía uterina.

Fuente: [CARBETOCINA EVER PHARMA 100 MICROGRAMOS/ML SOLUCION INYECTABLE EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/91641/FT_91641.html), sección 4.1 Indicaciones terapéuticas; número de registro 91641; ficha técnica actualizada: 2026-10-02; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-carbetocin-1 -->

## Consideraciones de Seguridad

- **Interacciones farmacológicas:** la consulta de interacciones se completó y solo registra la relación farmacológica con su diana, el receptor de oxitocina (OXTR); no se identificaron interacciones con otros fármacos.

Para el resto de la información de seguridad (advertencias y contraindicaciones), consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el modelo TxGNN (nivel de evidencia L5), sin ensayos clínicos ni publicaciones sobre el síndrome similar a la isotretinoína, y sin un vínculo mecanístico demostrado.

**Para avanzar se necesita:**
- Datos detallados del mecanismo de acción y un análisis de su posible relación con la fisiopatología de la enfermedad
- Revisión sistemática de la literatura preclínica y clínica sobre esta enfermedad
- Obtención y análisis del prospecto (advertencias y contraindicaciones) para el cribado de seguridad
- Evaluación de la compatibilidad de la vía de administración (inyectable) con la indicación propuesta

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL3301668 (carbetocin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3301668) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de CARBETOCINA EVER PHARMA 100 MICROGRAMOS/ML SOLUCION INYECTABLE EFG | Sección con fuente añadida | [CARBETOCINA EVER PHARMA 100 MICROGRAMOS/ML SOLUCION INYECTABLE EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/91641/FT_91641.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

