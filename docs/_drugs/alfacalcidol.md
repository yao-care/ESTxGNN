---
layout: default
title: Alfacalcidol
parent: Solo predicción del modelo (L5)
nav_order: 32
evidence_level: L5
indication_count: 3
monitor_inn: "ALFACALCIDOL"
predicted_indications: ["craniofacial conodysplasia", "acromesomelic dysplasia, Campailla Martinelli type", "renal tubular acidosis"]
last_modified_at: 2026-12-25
description: "Alfacalcidol: nueva indicación predicha, Conodisplasia craneofacial (craniofacial conodysplasia) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 3 (comercializadas: 3)"
---

# Alfacalcidol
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

## Alfacalcidol: análogo de la vitamina D (profármaco de calcitriol) → conodisplasia craneofacial (craniofacial conodysplasia)
{: .text-alpha }

## Resumen en Una Frase

Alfacalcidol es un análogo de la vitamina D que se convierte en calcitriol en el organismo y actúa sobre el metabolismo del calcio y el fósforo.
El modelo TxGNN predice que podría ser efectivo para **conodisplasia craneofacial (craniofacial conodysplasia)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; se trata solo de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Conodisplasia craneofacial (craniofacial conodysplasia) |
| Puntaje de Predicción TxGNN | 0,9955 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 3 de 3) |
| Número de Autorizaciones | 3 (comercializadas: 3) |
| Decisión Recomendada | Hold |

## Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Alfacalcidol es (traducción no oficial): «Agonista del receptor de la vitamina D». Texto original en inglés: "Vitamin D receptor agonist" ([ChEMBL CHEMBL1601669 (alfacalcidol): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1601669), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, alfacalcidol es un profármaco de la vitamina D: ya está hidroxilado en posición 1-alfa, por lo que no necesita la activación renal y se transforma en calcitriol, la forma activa. Su función principal es favorecer la absorción de calcio y fosfato y la mineralización ósea.

Esto podría guardar una relación biológica general con un trastorno esquelético. Sin embargo, la conodisplasia craneofacial es una enfermedad estructural esquelética rara, y los datos compilados no muestran que la activación del receptor de la vitamina D pueda modificar su patología de fondo.

Por tanto, la predicción tiene un puntaje de modelo muy alto, pero carece de respaldo mecanístico o clínico. Cualquier justificación basada en el metabolismo óseo es, por ahora, especulativa.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 61022 | ETALPHA 1 microgramo SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Cheplapharm Arzneimittel Gmbh | Comercializada |
| 55906 | ETALPHA 2 microgramos /ml GOTAS ORALES EN SOLUCION | GOTAS ORALES EN SOLUCIÓN | Cheplapharm Arzneimittel Gmbh | Comercializada |
| 61023 | ETALPHA 2 microgramos SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Cheplapharm Arzneimittel Gmbh | Comercializada |

Se muestran las 3 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-alfacalcidol-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ETALPHA 2 microgramos SOLUCION INYECTABLE (número de registro 61023), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Alteraciones del metabolismo del calcio y del fósforo debidas a una producción reducida de 1,25-dihidroxivitamina D en pacientes sometidos a hemodiálisis a largo plazo.

Fuente: [ETALPHA 2 microgramos SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/61023/FT_61023.html), sección 4.1 Indicaciones terapéuticas; número de registro 61023; ficha técnica actualizada: 2022-02-23; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-alfacalcidol-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el puntaje del modelo, sin ensayos clínicos, sin literatura y sin un vínculo mecanístico demostrado con la conodisplasia craneofacial. No hay base suficiente para avanzar.

**Para avanzar se necesita:**
- Datos del mecanismo de acción de alfacalcidol y su posible relación con la fisiopatología de la enfermedad
- Revisión bibliográfica específica sobre conodisplasia craneofacial y vitamina D
- Obtención y análisis del prospecto de la AEMPS (advertencias, contraindicaciones e interacciones)
- Evaluación de la compatibilidad de vías de administración y de la población diana

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL1601669 (alfacalcidol): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1601669) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ETALPHA 2 microgramos SOLUCION INYECTABLE | Sección con fuente añadida | [ETALPHA 2 microgramos SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/61023/FT_61023.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

