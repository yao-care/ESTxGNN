---
layout: default
title: Lanreotida
parent: Solo predicción del modelo (L5)
nav_order: 598
evidence_level: L5
indication_count: 5
drugbank_id: DB06791
monitor_inn: "Lanreotide"
predicted_indications: ["hypertrichosis (disease)", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "Ambras type hypertrichosis universalis congenita"]
last_modified_at: 2026-12-22
description: "Lanreotida: nueva indicación predicha, hipertricosis (hypertrichosis (disease)) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 13 (comercializadas: 6; autorizadas no comercializadas: 6)"
---

# Lanreotida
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

## Lanreotida: hipertricosis (hypertrichosis (disease))
{: .text-alpha }

## Resumen en Una Frase

Lanreotida es un análogo de la somatostatina que actúa sobre los receptores SSTR2 y SSTR5 y se comercializa en España en inyectables precargados.
El modelo TxGNN predice que podría ser efectivo para **hipertricosis (hypertrichosis (disease))**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; se trata solo de una predicción computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | hipertricosis (hypertrichosis (disease)) |
| Puntaje de Predicción TxGNN | 0.9997 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 6 de 13; autorizadas no comercializadas: 6; revocadas o suspendidas: 1) |
| Número de Autorizaciones | 13 (comercializadas: 6) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Los datos compilados para este informe no incluyen el mecanismo de acción detallado de lanreotida. Por su clase conocida, es un análogo de la somatostatina que suprime la secreción de la hormona del crecimiento (GH) y del factor de crecimiento similar a la insulina tipo 1 (IGF-1).

Existe un vínculo indirecto y meramente especulativo: la señalización de IGF-1 influye en el crecimiento del folículo piloso, por lo que modular ese eje podría, en teoría, afectar al vello. Sin embargo, no hay evidencia de que los análogos de somatostatina traten la hipertricosis, que suele ser inducida por fármacos (por ejemplo, minoxidil o ciclosporina) o de origen genético.

El puntaje alto del modelo (0,9997) probablemente refleja cercanía en la red de relaciones del modelo y no un efecto terapéutico respaldado biológicamente. Esta predicción debe considerarse hipótesis sin fundamento mecanístico establecido.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

Las principales:

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 64838 | SOMATULINA AUTOGEL 90 mg, SOLUCION INYECTABLE EN JERINGA PRECARGADA | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Ipsen Pharma S.A.U. | Comercializada |
| 86176 | MYRELEZ 60 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA EFG | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Amdipharm Limited | Comercializada |
| 64837 | SOMATULINA AUTOGEL 60 mg SOLUCION INYECTABLE EN JERINGA PRECARGADA | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Ipsen Pharma S.A.U. | Comercializada |
| 86175 | MYRELEZ 90 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA EFG | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Amdipharm Limited | Comercializada |
| 86174 | MYRELEZ 120 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA EFG | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Amdipharm Limited | Comercializada |
| 64839 | SOMATULINA AUTOGEL 120 mg SOLUCION INYECTABLE EN JERINGA PRECARGADA | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Ipsen Pharma S.A.U. | Comercializada |
| 90113 | LANREOTIDA SUN 90 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA EFG | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Sun Pharmaceutical Industries (Europe) B.V. | Autorizada, no comercializada |
| 90111 | LANREOTIDA SUN 120 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA EFG | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Sun Pharmaceutical Industries (Europe) B.V. | Autorizada, no comercializada |
| 90112 | LANREOTIDA SUN 60 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA EFG | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Sun Pharmaceutical Industries (Europe) B.V. | Autorizada, no comercializada |
| 91220 | LANREOTIDA ZENTIVA 90 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA EFG | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Zentiva K.S. | Autorizada, no comercializada |

Se muestran 10 de 13 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existe ningún estudio clínico ni publicación sobre lanreotida en hipertricosis, y el vínculo mecanístico es especulativo. La predicción se apoya solo en el modelo, por lo que el nivel de evidencia es L5.

**Para avanzar se necesita:**
- Datos del mecanismo de acción detallados (por ejemplo, desde DrugBank)
- Advertencias y contraindicaciones del prospecto de la AEMPS, hoy pendientes y que bloquean el cribado de seguridad
- Estudios preclínicos que evalúen si la modulación de GH/IGF-1 con análogos de somatostatina afecta al folículo piloso
- Revisión de la literatura sobre hipertricosis y somatostatina para identificar cualquier señal clínica
## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

