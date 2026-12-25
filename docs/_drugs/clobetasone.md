---
layout: default
title: Clobetasone
parent: Solo predicción del modelo (L5)
nav_order: 193
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Clobetasone: nueva indicación predicha, Linfoma cutáneo primario de células T (nivel de evidencia L5). Indicación original: No disponible en los datos de la autorización de AEMPS (texto de indi…"
monitor_inn: "clobetasone"
predicted_indications: ["primary cutaneous T-cell lymphoma", "Sezary syndrome", "primary cutaneous B-cell lymphoma", "granulomatous slack skin disease", "Crohn's colitis", "adrenocortical insufficiency", "primary cutaneous T-cell non-Hodgkin lymphoma", "nephrotic syndrome", "cystic teratoma", "spinal cord dermoid cyst"]
---

# Clobetasone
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

## Clobetasona: De Corticoide Tópico a Linfoma Cutáneo Primario de Células T
{: .text-alpha }

## Resumen en Una Frase

Clobetasona es un corticoide tópico de potencia moderada. En los datos de CIMA (AEMPS) consta EMOVATE CREMA; las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. El modelo TxGNN predice que podría ser efectivo para el **linfoma cutáneo primario de células T**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata únicamente de una predicción del modelo con un racional mecanístico indirecto, basado en la clase farmacológica.

<!-- review:begin es-lic-20261201s-clobetasone-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "No está comercializado en España actualmente (solo constan registros cancelados, entre ellos EMOVATE CREMA)." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-clobetasone-1 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los datos de la autorización de AEMPS (texto de indicación vacío) |
| Nueva Indicación Predicha | Linfoma cutáneo primario de células T |
| Puntaje de Predicción TxGNN | 0.9997 |
| Nivel de Evidencia | L5 (según la clasificación asignada en los datos; no hay estudios clínicos ni publicaciones aportados) |
| Estado de Mercado en España | No comercializado (registros anulados: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 0) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Actualmente no se dispone de datos detallados sobre el mecanismo de acción de clobetasona. Según la información conocida, clobetasona es un corticoide tópico de potencia moderada. Los corticoides tópicos ejercen efectos antiinflamatorios y linfocitolíticos a través de la señalización del receptor de glucocorticoides.

En el linfoma cutáneo primario de células T, en particular en la micosis fungoide en estadio temprano (placas y parches), los corticoides tópicos de mayor potencia se utilizan como terapia dirigida a la piel. Por ello, existe un racional de clase plausible: la acción linfocitolítica y antiinflamatoria podría ser aplicable a esta enfermedad, y la vía de administración cutánea es coherente con la localización de las lesiones.

Es importante subrayar que el vínculo es **indirecto y basado en la clase farmacológica**. No se han aportado datos específicos de clobetasona en esta enfermedad, y la única señal propia del fármaco es el puntaje elevado de TxGNN. Además, clobetasona es de potencia moderada, inferior a los corticoides de alta potencia empleados habitualmente en este contexto.

## Otras Indicaciones Predichas (Resumen)

Además de la predicción principal, el modelo generó otras predicciones, todas sin ensayos clínicos ni literatura:

| Enfermedad | Puntaje TxGNN | Nivel | Recomendación | Valoración |
|------|------|------|------|------|
| Linfoma cutáneo primario de células T no Hodgkin | 0.9970 | L4 | Pregunta de investigación | Categoría que se solapa con la predicción principal; racional de clase indirecto |
| Síndrome de Sézary | 0.9978 | L5 | Hold | Enfermedad leucémica y sistémica; un agente tópico de potencia moderada ofrecería, como mucho, alivio sintomático |
| Linfoma cutáneo primario de células B | 0.9977 | L5 | Hold | Los corticoides tópicos no son terapia establecida (se emplean escisión, radioterapia y rituximab) |
| Enfermedad de la piel laxa granulomatosa | 0.9974 | L5 | Hold | Racional genérico; probablemente refleja proximidad en la red a otros linfomas cutáneos |
| Colitis de Crohn | 0.9972 | L5 | Hold | Fármaco tópico con baja exposición sistémica y sin formulación intestinal |
| Insuficiencia suprarrenal | 0.9971 | L5 | Hold | El uso prolongado puede causar supresión del eje HHA; es un asunto de seguridad, no una oportunidad |
| Síndrome nefrótico | 0.9969 | L5 | Hold | Biodisponibilidad sistémica mínima; no alcanza la exposición requerida |
| Teratoma quístico | 0.9965 | L5 | Hold | Sin racional plausible; la puntuación proviene del modelo TxGNN (deep learning) y puede reflejar similitudes aprendidas entre enfermedades relacionadas, no evidencia biológica |
| Quiste dermoide de médula espinal | 0.9965 | L5 | Hold | Sin racional plausible; probable artefacto de asociaciones en la red |

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 56273 | EMOVATE CREMA | CREMA | Nutricion Medica S.L. | Revocada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

Titular: Nutrición Médica S.L.

<!-- review:begin es-lic-20261105-clobetasone-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Titular: Nutrición Médica S.L. Estado: vigente (monofármaco)." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-clobetasone-1 -->

<!-- review:begin es-lsmpc-20261225-clobetasone-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de EMOVATE CREMA (número de registro 56273), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Emovate crema está indicado para el tratamiento de eczema y dermatitis de todos los tipos, incluyendo:
> Eczema atópico
> Fotodermatitis
> Otitis externa

Fuente: [EMOVATE CREMA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/56273/FT_56273.html), sección 4.1 Indicaciones terapéuticas; número de registro 56273; ficha técnica actualizada: 2017-10-19; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-clobetasone-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

Como consideración derivada de la clase farmacológica: el uso prolongado de corticoides tópicos puede provocar supresión del eje hipotálamo-hipófisis-suprarrenal, lo que es relevante si se contemplara un uso extendido o sobre grandes superficies en enfermedades cutáneas crónicas.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el puntaje del modelo (0.9997) y en un racional de clase indirecto; no hay ensayos clínicos ni publicaciones específicos de clobetasona, y la indicación original no figura en los datos de la autorización disponible. Entre las predicciones, el linfoma cutáneo primario de células T es la más plausible, pero debe tratarse como una pregunta de investigación.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de AEMPS (advertencias, contraindicaciones e indicación aprobada), actualmente ausente.
- Completar los datos del mecanismo de acción desde DrugBank.
- Revisión sistemática de la literatura sobre corticoides tópicos de potencia moderada en micosis fungoide temprana, comparando con corticoides de alta potencia.
- Evaluar la compatibilidad de la vía de administración y la relación con la indicación original (aún pendientes).
- Valorar un estudio exploratorio o preclínico antes de cualquier avance clínico.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "Estado: vigente (monofármaco)" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-01 | «no comercializado; solo cancelados» → consta EMOVATE CREMA y remite a la tabla | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de EMOVATE CREMA | Sección con fuente añadida | [EMOVATE CREMA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/56273/FT_56273.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

