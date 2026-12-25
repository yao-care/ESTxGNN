---
layout: default
title: Sulodexida
parent: Solo predicción del modelo (L5)
nav_order: 999
evidence_level: L5
indication_count: 3
drugbank_id: DB06271
monitor_inn: "Sulodexide"
predicted_indications: ["Glanzmann thrombasthenia", "primary release disorder of platelets", "pseudo-von Willebrand disease"]
last_modified_at: 2026-12-25
description: "Sulodexida: nueva indicación predicha, Trombastenia de Glanzmann (Glanzmann thrombasthenia) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 4 (comercializadas: 2)"
---

# Sulodexida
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

## Sulodexida: Trombastenia de Glanzmann (Glanzmann thrombasthenia)
{: .text-alpha }

## Resumen en Una Frase

Sulodexida es una mezcla de glicosaminoglicanos (heparina de rápido movimiento y sulfato de dermatán) con actividad antitrombótica y profibrinolítica.
El modelo TxGNN predice que podría ser efectivo para **Trombastenia de Glanzmann (Glanzmann thrombasthenia)**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Trombastenia de Glanzmann (Glanzmann thrombasthenia) |
| Puntaje de Predicción TxGNN | 0.9943 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 4; revocadas o suspendidas: 2) |
| Número de Autorizaciones | 4 (comercializadas: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Actualmente no se dispone de datos detallados sobre el mecanismo de acción registrados para este informe. Según la información conocida, la sulodexida es una mezcla de glicosaminoglicanos (heparina de rápido movimiento y sulfato de dermatán) con actividad antitrombótica y profibrinolítica.

La trombastenia de Glanzmann se debe a una deficiencia o disfunción de la integrina plaquetaria alfaIIb-beta3 (GPIIb/IIIa), que altera la agregación plaquetaria. **No se ha establecido un vínculo mecanístico plausible**: la acción anticoagulante de la sulodexida, en todo caso, tendería a empeorar el riesgo de sangrado y no restaura la función de la integrina.

El puntaje elevado de TxGNN (0,9943) procede únicamente de una predicción basada en redes y no está respaldado por ningún ensayo ni publicación. Por tanto, debe interpretarse con mucha cautela.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 82783 | ATERINA 60 MG/2 ML SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Alfasigma Espana S.L. | Comercializada |
| 90202 | ATERINA 25 MG CÁPSULAS BLANDAS | CÁPSULA BLANDA | Alfasigma Espana S.L. | Comercializada |
| 78901 | DOVIDA 30 MG CAPSULAS BLANDAS | CÁPSULA BLANDA | Meiji Pharma Spain S.A. | Suspendida |
| 55545 | ATERINA 15 mg CAPSULAS BLANDAS | CÁPSULA BLANDA | Alfasigma Espana S.L. | Revocada |

Se muestran las 4 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-sulodexida-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ATERINA 25 MG CÁPSULAS BLANDAS (número de registro 90202), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Aterina está indicado en adultos para:
> - Tratamiento de la insuficiencia venosa crónica.
> - Tratamiento de la úlcera venosa crónica.
> - Tratamiento sintomático de la claudicación intermitente en la enfermedad arterial periférica oclusiva (estadio II).

Fuente: [ATERINA 25 MG CÁPSULAS BLANDAS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/90202/FT_90202.html), sección 4.1 Indicaciones terapéuticas; número de registro 90202; ficha técnica actualizada: 2025-09-10; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-sulodexida-1 -->

## Consideraciones de Seguridad

- **Riesgo de sangrado**: por su actividad anticoagulante, la sulodexida podría agravar el sangrado en una población que ya presenta un trastorno hemorrágico como la trombastenia de Glanzmann.

Consultar el prospecto para el resto de la información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo, sin ensayos ni literatura sobre esta enfermedad, y el mecanismo conocido de la sulodexida apunta en sentido contrario (mayor riesgo de sangrado).

**Para avanzar se necesita:**
- Datos del mecanismo de acción y análisis de un posible vínculo mecanístico con la función de la integrina alfaIIb-beta3
- Prospecto de la AEMPS con advertencias y contraindicaciones
- Estudios preclínicos o de literatura que evalúen directamente la sulodexida en esta enfermedad
- Evaluación específica del riesgo hemorrágico antes de considerar cualquier estudio clínico

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ATERINA 25 MG CÁPSULAS BLANDAS | Sección con fuente añadida | [ATERINA 25 MG CÁPSULAS BLANDAS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/90202/FT_90202.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

