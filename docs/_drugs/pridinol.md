---
layout: default
title: Pridinol
parent: Solo predicción del modelo (L5)
nav_order: 661
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
description: "Pridinol: nueva indicación predicha, Insomnio (nivel de evidencia L5). Indicación original: No disponible en los datos compilados"
monitor_inn: "PRIDINOL"
predicted_indications: ["insomnia (disease)"]
drugbank_id: DB13642
---

# Pridinol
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

## Pridinol: De Indicación Original No Registrada a Insomnio
{: .text-alpha }

## Resumen en Una Frase

Pridinol es un fármaco que consta en los datos de CIMA (AEMPS) en comprimidos (MYDITIN), cuya indicación original no figura en los datos compilados para este informe; se conoce de forma general como relajante muscular anticolinérgico de acción central.
El modelo TxGNN predice que podría ser efectivo para **insomnio**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección.

<!-- review:begin es-lic-20261201s-pridinol-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Pridinol es un fármaco no comercializado en España (solo constan autorizaciones canceladas, comprimidos), cuya indicación original no figura en los datos compilados para este informe; se conoce de forma general como relajante muscular anticolinérgico de acción central." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-pridinol-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los datos compilados |
| Nueva Indicación Predicha | Insomnio |
| Puntaje de Predicción TxGNN | 0,9989 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | No comercializado (registros anulados: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 0) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Actualmente no se dispone de datos detallados sobre el mecanismo de acción ni de las indicaciones originales aprobadas. Según la información general conocida, pridinol es un anticolinérgico antimuscarínico de acción central utilizado como relajante muscular.

Un posible vínculo con el insomnio solo podría inferirse de efectos anticolinérgicos centrales o sedantes. Esta hipótesis es especulativa y no está respaldada por la evidencia disponible en los datos compilados.

El puntaje de TxGNN es muy alto (0,9989), pero es únicamente una predicción del modelo, sin ensayos clínicos ni literatura que la sustenten. La similitud con la indicación original no ha podido evaluarse y la compatibilidad de vías de administración está pendiente.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

---

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 85256 | MYDITIN 3 MG COMPRIMIDOS EFG | COMPRIMIDO | Mibe Pharma España S.L.U. | Suspendida |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

---

<!-- review:begin es-lsmpc-20261225-pridinol-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de MYDITIN 3 MG COMPRIMIDOS EFG (número de registro 85256), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Espasmos musculares centrales y periféricos, dolor lumbar, tortícolis, dolor muscular generalizado en adultos.

Fuente: [MYDITIN 3 MG COMPRIMIDOS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/85256/FT_85256.html), sección 4.1 Indicaciones terapéuticas; número de registro 85256; ficha técnica actualizada: 2023-08-11; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-pridinol-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo (nivel de evidencia L5), sin ensayos clínicos, literatura ni mecanismo de acción documentado que la respalden. Además, faltan los datos de seguridad del prospecto.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de AEMPS (advertencias y contraindicaciones), imprescindible para el cribado de seguridad
- Completar los datos del mecanismo de acción (por ejemplo, desde DrugBank)
- Confirmar la indicación original aprobada
- Realizar una búsqueda sistemática de literatura y ensayos sobre pridinol o anticolinérgicos centrales en insomnio
- Evaluar la plausibilidad mecanística y la compatibilidad de vías de administración, considerando el perfil anticolinérgico y sus riesgos

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | «no comercializado; solo canceladas» → consta en CIMA (MYDITIN) | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de MYDITIN 3 MG COMPRIMIDOS EFG | Sección con fuente añadida | [MYDITIN 3 MG COMPRIMIDOS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/85256/FT_85256.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

