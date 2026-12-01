---
layout: default
title: Midecamycin
parent: Solo predicción del modelo (L5)
nav_order: 526
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Midecamycin: nueva indicación predicha, Candidiasis (nivel de evidencia L5). Indicación original: No disponible en los datos compilados (el texto de indicación de las…"
monitor_inn: "midecamycin"
predicted_indications: ["candidiasis"]
---

# Midecamycin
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

## Midecamicina: De Indicación Original No Registrada a Candidiasis
{: .text-alpha }

## Resumen en Una Frase

Midecamicina es un antibiótico macrólido de 16 miembros; las cifras y el estado actuales en España figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Los datos disponibles no recogen el texto de su indicación aprobada.
El modelo TxGNN predice que podría ser efectivo para **candidiasis**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección: es una predicción puramente computacional.

<!-- review:begin es-lic-20261201s-midecamycin-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Midecamicina es un antibiótico macrólido de 16 miembros; actualmente no está comercializada en este país (solo constan registros cancelados)." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-midecamycin-1 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los datos compilados (el texto de indicación de las autorizaciones está vacío) |
| Nueva Indicación Predicha | Candidiasis |
| Puntaje de Predicción TxGNN | 0.9902 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | No comercializado (registros anulados: 3 de 3) |
| Número de Autorizaciones | 3 (comercializadas: 0) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Actualmente no se dispone de datos detallados sobre el mecanismo de acción registrado. Según la información conocida, midecamicina es un antibiótico macrólido de 16 miembros que inhibe la síntesis proteica bacteriana al unirse a la subunidad ribosomal 50S, y su uso establecido es antibacteriano.

Los macrólidos no se consideran, en general, agentes antifúngicos, y los datos compilados no respaldan un mecanismo directo de actividad frente a *Candida*. El puntaje elevado del modelo TxGNN (deep learning) (0,9902) puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica.

Cualquier mecanismo plausible (inhibición ribosomal débil en hongos, efectos inmunomoduladores de los macrólidos o sinergia con azoles) es especulativo y no tiene evidencia aquí. Además, la exposición a antibióticos es un factor de riesgo conocido de candidiasis, por lo que la asociación predicha podría estar confundida en sentido contrario.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

<!-- review:begin es-lic-20261105-midecamycin-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Las tres autorizaciones corresponden a monofármacos vigentes del Laboratorio Menarini S.A." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-midecamycin-1 -->

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 64153 | MYOXAM 600 mg, GRANULADO PARA SUSPENSION ORAL | GRANULADO PARA SUSPENSIÓN ORAL | Laboratorios Menarini S.A. | Revocada |
| 61271 | MYOXAM 900 mg GRANULADO PARA SUSPENSION ORAL | GRANULADO PARA SUSPENSIÓN ORAL | Laboratorios Menarini S.A. | Revocada |
| 57810 | MYOXAM 600 mg COMPRIMIDOS RECUBIERTOS | COMPRIMIDO RECUBIERTO | Laboratorios Menarini S.A. | Revocada |

Se muestran las 3 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad. No se encontraron interacciones farmacológicas en la consulta realizada.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo (L5), sin ensayos ni literatura, y no hay un fundamento mecanístico plausible para un macrólido frente a *Candida*; además, el uso de antibióticos es un factor de riesgo de candidiasis.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de la AEMPS (advertencias, contraindicaciones e indicaciones aprobadas), requisito bloqueante para el cribado de seguridad
- Completar los datos del mecanismo de acción desde DrugBank
- Estudios preclínicos in vitro de actividad frente a *Candida* (solo o combinado con azoles)
- Revisión de literatura sobre efectos antifúngicos o inmunomoduladores de los macrólidos
- Evaluar la compatibilidad de vías de administración con las formas de candidiasis de interés

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "Las tres autorizaciones corresponden a monofármacos vigentes del Laboratorio Menarini S.A" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-01 | «no comercializada; solo cancelados» → remite a la tabla | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

