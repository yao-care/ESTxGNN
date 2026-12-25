---
layout: default
title: Adenosina
parent: Solo predicción del modelo (L5)
nav_order: 29
evidence_level: L5
indication_count: 1
drugbank_id: DB00640
monitor_inn: "Adenosine"
predicted_indications: ["obsolete bundle branch block"]
last_modified_at: 2026-12-25
description: "Adenosina: nueva indicación predicha, bloqueo de rama obsoleto (obsolete bundle branch block) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 7 (comercializadas: 5)"
---

# Adenosina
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

## Adenosina: bloqueo de rama obsoleto (obsolete bundle branch block)
{: .text-alpha }

## Resumen en Una Frase

Adenosina es un fármaco comercializado en España en varias presentaciones inyectables y de perfusión.
El modelo TxGNN predice que podría ser efectivo para **bloqueo de rama obsoleto (obsolete bundle branch block)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata solo de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | bloqueo de rama obsoleto (obsolete bundle branch block) |
| Puntaje de Predicción TxGNN | 0.9994 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 5 de 7; revocadas o suspendidas: 2) |
| Número de Autorizaciones | 7 (comercializadas: 5) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Los datos compilados para este informe no incluyen el mecanismo de acción del fármaco. Según el conocimiento farmacológico general, la adenosina actúa sobre los receptores A1 del nodo auriculoventricular y del tejido auricular: activa canales de potasio GIRK y reduce el AMPc. Esto enlentece la conducción por el nodo AV, base de su uso para terminar taquicardias supraventriculares.

El bloqueo de rama implica una alteración de la conducción en el sistema His-Purkinje, por debajo del nodo AV, por lo que el mecanismo de la adenosina no se vincula directamente con esta condición. Además, la adenosina puede desenmascarar o empeorar bloqueos de conducción, por lo que un papel terapéutico no tiene respaldo biológico.

Por otra parte, el término de la enfermedad figura como «obsoleto» en la ontología, lo que sugiere un concepto descartado o fusionado y debilita la fiabilidad de la predicción. La evaluación mecanística descansa en conocimiento farmacológico general y no en los datos suministrados.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 36189 | ATEPODIN 100 mg POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE | POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE | Medix S.A. | Comercializada |
| 86371 | ADENOSINA HIKMA 6 MG/2ML SOLUCION INYECTABLE EFG | SOLUCIÓN INYECTABLE | Hikma Farmaceutica (Portugal) S.A. | Comercializada |
| 61732 | ADENOSCAN 30 mg/10 ml SOLUCION PARA PERFUSION | SOLUCIÓN PARA PERFUSIÓN | Sanofi Aventis S.A. | Comercializada |
| 81604 | ADENOSINA KABI 3 MG/ML SOLUCION INYECTABLE EN JERINGA PRECARGADA | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Fresenius Kabi España, S.A.U. | Comercializada |
| 60375 | ADENOCOR 6 mg/2 ml SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Sanofi Aventis S.A. | Comercializada |
| 81545 | ADENOSINA ACCORD 6 MG/2 ML SOLUCION INYECTABLE EFG | SOLUCIÓN INYECTABLE | Accord Healthcare S.L.U. | Revocada |
| 81546 | ADENOSINA ACCORD 30 MG/10 ML SOLUCION PARA PERFUSION EFG | SOLUCIÓN PARA PERFUSIÓN | Accord Healthcare S.L.U. | Revocada |

Se muestran las 7 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-adenosina-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ADENOSINA KABI 3 MG/ML SOLUCION INYECTABLE EN JERINGA PRECARGADA (número de registro 81604), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Sólo para adultos
> Conversión rápida a ritmo sinusal normal de taquicardias paroxísticas supraventriculares, incluyendo aquellas asociadas a vías de conducción anómalas (Síndrome de Wolff – Parkinson – White).

Fuente: [ADENOSINA KABI 3 MG/ML SOLUCION INYECTABLE EN JERINGA PRECARGADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/81604/FT_81604.html), sección 4.1 Indicaciones terapéuticas; número de registro 81604; ficha técnica actualizada: 2024-08-22; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-adenosina-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existe ningún estudio que evalúe la adenosina en esta indicación, el mecanismo no la respalda y puede incluso agravar los trastornos de conducción. El término de la enfermedad está además marcado como obsoleto.

**Para avanzar se necesita:**
- Confirmar si el concepto de enfermedad fue sustituido por un término vigente en la ontología y reevaluar la predicción con ese término
- Obtener las advertencias y contraindicaciones del prospecto de la AEMPS
- Completar los datos del mecanismo de acción
- Revisar la literatura sobre el efecto de la adenosina en la conducción His-Purkinje antes de plantear cualquier estudio

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ADENOSINA KABI 3 MG/ML SOLUCION INYECTABLE EN JERINGA PRECARGADA | Sección con fuente añadida | [ADENOSINA KABI 3 MG/ML SOLUCION INYECTABLE EN JERINGA PRECARGADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/81604/FT_81604.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

