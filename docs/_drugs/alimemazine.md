---
layout: default
title: Alimemazine
parent: Solo predicción del modelo (L5)
nav_order: 35
evidence_level: L5
indication_count: 3
monitor_inn: "Alimemazine"
predicted_indications: ["IgE responsiveness, atopic", "nasal cavity disease", "recalcitrant atopic dermatitis"]
last_modified_at: 2026-12-25
description: "Alimemazine: nueva indicación predicha, respuesta de IgE atópica (IgE responsiveness, atopic) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 1 (comercializadas: 1)"
---

# Alimemazine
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

## Alimemazina: antihistamínico H1 → IgE responsiveness, atopic (respuesta de IgE atópica)
{: .text-alpha }

## Resumen en Una Frase

Alimemazina es un antihistamínico de tipo H1 (fenotiazina); en los datos de CIMA (AEMPS) figura en forma de gotas orales.
El modelo TxGNN predice que podría ser útil para **respuesta de IgE atópica (IgE responsiveness, atopic)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección.

<!-- review:begin es-lic-20261201s-alimemazine-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Alimemazina es un antihistamínico de tipo H1 (fenotiazina) que se comercializa en España en forma de gotas orales." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-alimemazine-1 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | respuesta de IgE atópica (IgE responsiveness, atopic) |
| Puntaje de Predicción TxGNN | 0,9960 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## Por qué es Razonable esta Predicción

Los datos compilados para este informe no incluyen el mecanismo de acción detallado. Según la información farmacológica disponible, alimemazina antagoniza el receptor H1 de histamina y muestra efectos antimuscarínicos; los datos cuantitativos proceden de preparaciones de cerebro bovino (Ki de 38 nM en la unión muscarínica), por lo que no hay datos de afinidad humana publicados.

La respuesta de IgE atópica es una predisposición o fenotipo, no una enfermedad discreta tratable. Un antihistamínico H1 puede aliviar síntomas posteriores de la enfermedad atópica (rinitis, urticaria, conjuntivitis), pero no modifica la producción de IgE. La puntuación alta probablemente refleja la cercanía con indicaciones alérgicas ya conocidas del fármaco.

Por tanto, la predicción es solo del modelo: no existe evidencia clínica que la sustente y el beneficio, de existir, sería sintomático y no modificador de la enfermedad.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 40002 | VARIARGIL 40MG/ML GOTAS ORALES EN SOLUCIÓN | GOTAS ORALES EN SOLUCIÓN | Laboratorios Farmaceuticos Logogen S.A. | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-alimemazine-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de VARIARGIL 40MG/ML GOTAS ORALES EN SOLUCIÓN (número de registro 40002), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento sintomático de manifestaciones alérgicas: Rinitis alérgica estacional o perenne. Conjuntivitis alérgica, angioedema y urticaria leve.

Fuente: [VARIARGIL 40MG/ML GOTAS ORALES EN SOLUCIÓN — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/40002/FT_40002.html), sección 4.1 Indicaciones terapéuticas; número de registro 40002; ficha técnica actualizada: 2026-06-03; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-alimemazine-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: solo se dispone de información farmacológica sobre el receptor H1 (efectos antihistamínicos y antimuscarínicos observados en tejido bovino); no hay interacciones medicamentosas específicas registradas.

Para el resto de información de seguridad (advertencias y contraindicaciones), consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción carece de ensayos clínicos y literatura, y la respuesta de IgE atópica es un fenotipo más que una enfermedad tratable, por lo que un antihistamínico no modificaría su causa. El nivel de evidencia es L5.

**Para avanzar se necesita:**
- Definir una indicación clínica concreta y medible (por ejemplo, síntomas alérgicos específicos) en lugar del fenotipo de IgE
- Datos del mecanismo de acción en humanos (afinidad por H1 y receptores muscarínicos)
- Estudios clínicos o revisiones que evalúen alimemazina en población atópica
- Obtener y revisar el prospecto de la AEMPS para advertencias y contraindicaciones

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | «se comercializa en gotas orales» → figura en CIMA en gotas orales | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de VARIARGIL 40MG/ML GOTAS ORALES EN SOLUCIÓN | Sección con fuente añadida | [VARIARGIL 40MG/ML GOTAS ORALES EN SOLUCIÓN — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/40002/FT_40002.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

