---
layout: default
title: Trimetoprima
parent: Solo predicción del modelo (L5)
nav_order: 1097
evidence_level: L5
indication_count: 1
drugbank_id: DB00440
monitor_inn: "Trimethoprim"
predicted_indications: ["punctate epithelial keratoconjunctivitis"]
last_modified_at: 2026-12-25
description: "Trimetoprima: nueva indicación predicha, queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis) (nivel de evidencia L5)."
---

# Trimetoprima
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

## Trimetoprima: queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis)
{: .text-alpha }

## Resumen en Una Frase

Trimetoprima es un fármaco antibacteriano que cuenta con autorizaciones locales en España.
El modelo TxGNN predice que podría ser efectivo para **queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** en los datos compilados que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis) |
| Puntaje de Predicción TxGNN | 0.9957 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 2; revocadas o suspendidas: 1) |
| Número de Autorizaciones | 2 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Trimetoprima (traducción no oficial): «La trimetoprima bloquea la producción de ácido tetrahidrofólico a partir de ácido dihidrofólico al unirse a la enzima necesaria, la dihidrofolato reductasa, e inhibirla de forma reversible. Esta unión es mucho más fuerte para la enzima bacteriana que para la enzima correspondiente de los mamíferos.» Texto original en inglés: "Trimethoprim blocks the production of tetrahydrofolic acid from dihydrofolic acid by binding to and reversibly inhibiting the required enzyme, dihydrofolate reductase. This binding is very much stronger for the bacterial enzyme than for the corresponding mammalian enzyme." ([DailyMed: trimethoprim prescribing information, SQUARE PHARMACEUTICALS PLC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e53ccf1b-315f-4454-824e-f69769908597), versión del 2026-11-15; consultado el 2026-12-22). Según la información conocida, trimetoprima es un antibacteriano que actúa sobre la vía del folato bacteriano, y su uso en infecciones bacterianas está bien establecido.

Una queratoconjuntivitis epitelial punteada puede tener un componente infeccioso, por lo que una hipótesis posible es una acción antimicrobiana local. Sin embargo, esta hipótesis no está respaldada por datos en este informe: no hay análisis de similitud con la indicación original ni de vínculo mecanístico.

Además, las presentaciones locales disponibles son una cápsula dura y una suspensión oral. No hay una formulación oftálmica registrada, de modo que la compatibilidad de vía de administración con una enfermedad ocular queda sin resolver.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 52547 | TEDIPRIMA 16 MG/ML SUSPENSIÓN ORAL | SUSPENSIÓN ORAL | Laboratorio Estedi S.L. | Comercializada |
| 52548 | TEDIPRIMA 160 MG CÁPSULAS DURAS | CÁPSULA DURA | Laboratorio Estedi S.L. | Revocada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

De las 2 autorizaciones, 1 está vigente (suspensión oral) y 1 está cancelada (cápsula dura).

<!-- review:begin es-lsmpc-20261225-trimetoprima-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TEDIPRIMA 16 MG/ML SUSPENSIÓN ORAL (número de registro 52547), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tedriprima está indicado en adultos, adolescentes, niños y lactantes mayores de un año en el tratamiento de las siguientes infecciones, cuando se considera inapropiado el uso de agentes antibacterianos recomendados normalmente en el tratamiento de primera línea:
> - Tratamiento de la neumonía por Pneumocystis jirovecii en combinación con dapsona.
> - Infecciones agudas no complicadas del tracto urinario.
> - Profilaxis de infección urinaria recurrente.

Fuente: [TEDIPRIMA 16 MG/ML SUSPENSIÓN ORAL — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/52547/FT_52547.html), sección 4.1 Indicaciones terapéuticas; número de registro 52547; ficha técnica actualizada: 2025-12-23; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-trimetoprima-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo (L5), sin ensayos clínicos ni literatura que estudien esta enfermedad, y sin datos de seguridad ni de mecanismo. Además, no existe una formulación oftálmica local.

**Para avanzar se necesita:**
- Obtener y revisar el prospecto de la AEMPS (advertencias y contraindicaciones)
- Datos del mecanismo de acción desde DrugBank
- Búsqueda de estudios preclínicos o clínicos sobre trimetoprima en queratoconjuntivitis epitelial punteada
- Evaluar la viabilidad de una formulación y vía de administración oftálmica

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TEDIPRIMA 16 MG/ML SUSPENSIÓN ORAL | Sección con fuente añadida | [TEDIPRIMA 16 MG/ML SUSPENSIÓN ORAL — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/52547/FT_52547.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

