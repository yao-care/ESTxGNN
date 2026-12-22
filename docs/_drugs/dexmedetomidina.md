---
layout: default
title: Dexmedetomidina
parent: Solo predicción del modelo (L5)
nav_order: 317
evidence_level: L5
indication_count: 5
drugbank_id: DB00633
monitor_inn: "Dexmedetomidine"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "migraine disorder", "migraine with brainstem aura", "headache disorder", "trigeminal autonomic cephalalgia"]
last_modified_at: 2026-12-22
description: "Dexmedetomidina: nueva indicación predicha, Síndrome nefrogénico de antidiuresis inadecuada (nephrogenic syndrome of inappropriate antidiuresis) (nivel de evidencia L5)."
---

# Dexmedetomidina
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **5** 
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

## Dexmedetomidina: Síndrome nefrogénico de antidiuresis inadecuada (nephrogenic syndrome of inappropriate antidiuresis)
{: .text-alpha }

## Resumen en Una Frase

Dexmedetomidina es un agonista selectivo de los receptores alfa-2 adrenérgicos, comercializado en España en soluciones para perfusión.
El modelo TxGNN predice que podría ser efectivo para **síndrome nefrogénico de antidiuresis inadecuada (nephrogenic syndrome of inappropriate antidiuresis)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: es solo una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Síndrome nefrogénico de antidiuresis inadecuada (nephrogenic syndrome of inappropriate antidiuresis) |
| Puntaje de Predicción TxGNN | 0.9960 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 9 de 20; autorizadas no comercializadas: 8; revocadas o suspendidas: 3) |
| Número de Autorizaciones | 20 (comercializadas: 9) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Los datos compilados para este informe no incluyen el mecanismo de acción detallado. Según la información conocida, dexmedetomidina es un agonista alfa-2 adrenérgico con efectos sedantes y analgésicos, usado en perfusión intravenosa.

Una hipótesis posible es que la agonía alfa-2 reduzca la liberación central de vasopresina. Sin embargo, esta idea es especulativa y, en realidad, **no se sostiene mecanísticamente**: el síndrome nefrogénico de antidiuresis inadecuada se debe a variantes de ganancia de función del receptor V2 de la vasopresina (AVPR2), que actúan por debajo de la secreción de vasopresina. Reducir la liberación central de esta hormona no corregiría el defecto.

Por tanto, el puntaje alto del modelo no está respaldado por un razonamiento mecanístico y debe interpretarse con mucha cautela.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 89736 | DEXMEDETOMIDINA B. BRAUN 8 MICROGRAMOS/ ML SOLUCION PARA PERFUSION | SOLUCIÓN PARA PERFUSIÓN | B. Braun Melsungen Ag | Comercializada |
| 89735 | DEXMEDETOMIDINA B. BRAUN 4 MICROGRAMOS/ML SOLUCION PARA PERFUSION | SOLUCIÓN PARA PERFUSIÓN | B. Braun Melsungen Ag | Comercializada |
| 11718002 | DEXDOR 100 MICROGRAMOS/ML CONCENTRADO PARA SOLUCION PARA PERFUSION (25X2 ml) | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Orion Corporation | Comercializada |
| 85428 | DEXMEDETOMIDINA B. BRAUN 100 MICROGRAMOS/ML CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | B. Braun Melsungen Ag | Comercializada |
| 84826 | DEXMEDETOMIDINA KALCEKS 100 MICROGRAMOS/ML CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Kalceks As | Comercializada |
| 84372 | DEXMEDETOMIDINA ALTAN 100 MICROGRAMOS/ML CONCENTRADO PARA SOLUCION PARA PERFUSION | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Altan Pharmaceuticals Sa | Comercializada |
| 84902 | DEXMEDETOMIDINA ALTAN 4 MICROGRAMOS/ML SOLUCION PARA PERFUSION | SOLUCIÓN PARA PERFUSIÓN | Altan Pharmaceuticals Sa | Comercializada |
| 82586 | DEXMEDETOMIDINA EVER PHARMA 100 MICROGRAMOS/ML CONCENTRADO PARA SOLUCION PARA PERFUSION | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Ever Valinject Gmbh | Comercializada |
| 11718006 | DEXDOR 100 MICROGRAMOS/ML CONCENTRADO PARA SOLUCION PARA PERFUSION | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Orion Corporation | Comercializada |
| 89216 | DEXMEDETOMIDINA HIKMA 4 MICROGRAMOS/ML SOLUCIÓN PARA PERFUSIÓN | SOLUCIÓN PARA PERFUSIÓN | Hikma Farmaceutica (Portugal) S.A. | Autorizada, no comercializada |

Se muestran 10 de 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo (nivel L5), sin ensayos ni literatura, y el mecanismo propuesto es contrario a la fisiopatología de la enfermedad (defecto en el receptor V2, no en la secreción de vasopresina).

**Para avanzar se necesita:**
- Una justificación mecanística plausible, o datos preclínicos que la respalden
- Datos del mecanismo de acción detallado del fármaco
- Información de seguridad del prospecto de la AEMPS (advertencias y contraindicaciones)
- Estudios clínicos o publicaciones que aborden directamente esta enfermedad
## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

