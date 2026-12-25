---
layout: default
title: Domperidona
parent: Solo predicción del modelo (L5)
nav_order: 340
evidence_level: L5
indication_count: 1
drugbank_id: DB01184
monitor_inn: "Domperidone"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis"]
last_modified_at: 2026-12-25
description: "Domperidona: nueva indicación predicha, Síndrome nefrogénico de antidiuresis inapropiada (nephrogenic syndrome of inappropriate antidiuresis) (nivel de evidencia L5)."
---

# Domperidona
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **1** 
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

## Domperidona: Síndrome nefrogénico de antidiuresis inapropiada (nephrogenic syndrome of inappropriate antidiuresis)
{: .text-alpha }

## Resumen en Una Frase

Domperidona es un fármaco comercializado en España en varias presentaciones orales.
El modelo TxGNN predice que podría ser efectivo para el **síndrome nefrogénico de antidiuresis inapropiada (nephrogenic syndrome of inappropriate antidiuresis)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: es una predicción puramente computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Síndrome nefrogénico de antidiuresis inapropiada (nephrogenic syndrome of inappropriate antidiuresis) |
| Puntaje de Predicción TxGNN | 0.9908 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 4 de 5; revocadas o suspendidas: 1) |
| Número de Autorizaciones | 5 (comercializadas: 4) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Domperidona es (traducción no oficial): «Antagonista del receptor de dopamina D2». Texto original en inglés: "Dopamine D2 receptor antagonist" ([ChEMBL CHEMBL219916 (domperidone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL219916), CC BY-SA 3.0; consultado el 2026-12-21). Según la información conocida, la domperidona es un antagonista periférico de los receptores de dopamina D2/D3. Un vínculo posible, pero no verificado, sería que el antagonismo dopaminérgico influya en la homeostasis hídrica hipotálamo-hipofisaria o en la señalización de prolactina y AMPc.

Sin embargo, el síndrome nefrogénico de antidiuresis inapropiada se debe a mutaciones con ganancia de función del receptor V2 de la vasopresina (AVPR2) o, en algunos casos, a mutaciones activadoras de GNAS. Esto produce retención de agua e hiponatremia con vasopresina indetectable. Como la actividad constitutiva del receptor V2 en el riñón es independiente de la liberación de vasopresina, un antagonista D2 no tiene una acción directa establecida sobre esta diana.

Por ello, la predicción probablemente sea un artefacto del modelo (por ejemplo, vínculos compartidos a través de nodos de hiponatremia o SIADH) y no una hipótesis respaldada mecanísticamente. Además, la domperidona se asocia con prolongación del intervalo QT e hiperprolactinemia, lo que añade consideraciones de seguridad ante cualquier reposicionamiento.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 55410 | MOTILIUM 10 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Esteve Pharmaceuticals S.A. | Comercializada |
| 55411 | MOTILIUM 1 mg/ml SUSPENSION ORAL | SUSPENSIÓN ORAL | Esteve Pharmaceuticals S.A. | Comercializada |
| 67523 | DOMPERIDONA PENSA 10 mg COMPRIMIDOS EFG | COMPRIMIDO | Towa Pharmaceutical S.A. | Comercializada |
| 57096 | DOMPERIDONA GAMIR 10 mg, CÁPSULAS DURAS | CÁPSULA DURA | Viatris Healthcare Limited | Comercializada |
| 57151 | DOMPERIDONA GAMIR 1mg/ml SUSPENSION ORAL | SUSPENSIÓN ORAL | Meda Pharma S.L. | Revocada |

Se muestran las 5 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-domperidona-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de DOMPERIDONA GAMIR 10 mg, CÁPSULAS DURAS (número de registro 57096), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Domperidona Gamir está indicado para el alivio de los síntomas de náuseas y vómitos en adultos y adolescentes de 12 años o mayores y que pesen 35 kg o más.

Fuente: [DOMPERIDONA GAMIR 10 mg, CÁPSULAS DURAS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/57096/FT_57096.html), sección 4.1 Indicaciones terapéuticas; número de registro 57096; ficha técnica actualizada: 2025-11-26; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-domperidona-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad. Como aspectos generales asociados a la domperidona, se señalan la prolongación del intervalo QT y la hiperprolactinemia.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
El único respaldo es un puntaje alto del modelo (0,9908), sin ensayos clínicos ni literatura, y sin un vínculo mecanístico plausible con la causa del síndrome (activación constitutiva del receptor V2). El nivel de evidencia es L5.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (MOA) de la domperidona
- Prospecto de la AEMPS con advertencias y contraindicaciones
- Estudios preclínicos que evalúen un efecto sobre la señalización del receptor V2/AVPR2 o de GNAS
- Evaluación de seguridad cardiaca (QT) y endocrina (prolactina) para esta población

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL219916 (domperidone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL219916) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de DOMPERIDONA GAMIR 10 mg, CÁPSULAS DURAS | Sección con fuente añadida | [DOMPERIDONA GAMIR 10 mg, CÁPSULAS DURAS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/57096/FT_57096.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

