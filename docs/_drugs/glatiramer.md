---
layout: default
title: Glatiramer
parent: Solo predicción del modelo (L5)
nav_order: 377
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
description: "Glatiramer: nueva indicación predicha, Hemoglobinopatía (nivel de evidencia L5). Indicación original: No disponible en las autorizaciones de AEMPS (el texto de indicación…"
monitor_inn: "glatiramer"
predicted_indications: ["hemoglobinopathy"]
---

# Glatiramer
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

## Glatiramero: De Esclerosis Múltiple a Hemoglobinopatía
{: .text-alpha }

## Resumen en Una Frase

Glatiramero (acetato de glatiramero) es un inmunomodulador comercializado en España cuyo uso conocido se centra en la esclerosis múltiple; la ficha de autorización consultada no incluye el texto de indicación.
El modelo TxGNN predice que podría ser efectivo para **hemoglobinopatía**, pero actualmente no hay **ensayos clínicos** registrados y solo hay **1 publicación** con relación indirecta con esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en las autorizaciones de AEMPS (el texto de indicación está vacío); el uso conocido del fármaco es la esclerosis múltiple |
| Nueva Indicación Predicha | Hemoglobinopatía |
| Puntaje de Predicción TxGNN | 0.9903 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 4 de 4) |
| Número de Autorizaciones | 4 (comercializadas: 4) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Glatiramero es un inmunomodulador, una mezcla aleatoria de polímeros de cuatro aminoácidos. Se cree que desvía las respuestas de los linfocitos T hacia fenotipos Th2/reguladores y que compite con los antígenos de la mielina por la presentación en el MHC. Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Glatiramer (traducción no oficial): «No se comprende por completo el mecanismo o los mecanismos por los cuales el acetato de glatirámero ejerce sus efectos en los pacientes con EM. Sin embargo, se cree que el acetato de glatirámero actúa modificando los procesos inmunitarios que se consideran responsables de la patogenia de la EM.» Texto original en inglés: "The mechanism(s) by which glatiramer acetate exerts its effects in patients with MS are not fully understood. However, glatiramer acetate is thought to act by modifying immune processes that are believed to be responsible for the pathogenesis of MS." ([DailyMed: Glatopa (glatiramer acetate) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0679689e-8930-4d6a-b922-5125082b2716), versión del 2026-10-26; consultado el 2026-11-19).

**La predicción no tiene, a día de hoy, un respaldo mecanístico creíble.** Las hemoglobinopatías (por ejemplo, la anemia falciforme y la talasemia) son trastornos causados principalmente por mutaciones en los genes de la globina y por patología del glóbulo rojo. La modulación inmunitaria no es un eje terapéutico reconocido en ellas. El puntaje elevado de TxGNN (0.9903) es únicamente una predicción computacional y no está respaldado por evidencia clínica ni mecanística.

La única publicación vinculada trata sobre trastornos inmunitarios tras suspender natalizumab en esclerosis múltiple, y no evalúa glatiramero en hemoglobinopatía. Su relación con esta indicación probablemente es incidental: la paciente descrita tenía antecedentes de beta talasemia.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [28372806](https://pubmed.ncbi.nlm.nih.gov/28372806/) | 2017 | Revisión / reporte de caso | Revue neurologique | Describe a una mujer de 35 años con esclerosis múltiple y antecedentes de beta talasemia, bulimia y asma, que presentó múltiples trastornos inmunitarios tras suspender natalizumab. No evalúa glatiramero en hemoglobinopatía. |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 80933 | GLATIRAMERO VIATRIS 20 MG/ML SOLUCION INYECTABLE EN JERINGA PRECARGADA | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Viatris Limited | Comercializada |
| 79515 | COPAXONE 40 MG/ML SOLUCION INYECTABLE EN JERINGA PRECARGADA | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Teva Gmbh | Comercializada |
| 82703 | GLATIRAMERO VIATRIS 40 MG/ML SOLUCION INYECTABLE EN JERINGA PRECARGADA | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Viatris Limited | Comercializada |
| 65983 | COPAXONE 20 mg/ml SOLUCION INYECTABLE EN JERINGA PRECARGADA | SOLUCIÓN INYECTABLE | Teva Gmbh | Comercializada |

Se muestran las 4 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-glatiramer-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de COPAXONE 40 MG/ML SOLUCION INYECTABLE EN JERINGA PRECARGADA (número de registro 79515), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Copaxone está indicado para el tratamiento de las formas recurrentes de esclerosis múltiple (EM) (ver sección 5.1 para consultar información importante sobre la población para la que se ha establecido la eficacia).
> Copaxone no está indicado en la EM progresiva primaria o secundaria.

Fuente: [COPAXONE 40 MG/ML SOLUCION INYECTABLE EN JERINGA PRECARGADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/79515/FT_79515.html), sección 4.1 Indicaciones terapéuticas; número de registro 79515; ficha técnica actualizada: 2026-01-02; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-glatiramer-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificó 1 interacción de nivel **Mayor** con **natalizumab** (fuente: DDInter).

Para el resto de la información de seguridad (advertencias y contraindicaciones), consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el modelo (nivel L5), sin ensayos clínicos ni evidencia mecanística, y la única publicación vinculada es incidental. No hay una base razonable para avanzar en hemoglobinopatía por ahora.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (MOA) de glatiramero que permitan evaluar un posible vínculo con la fisiopatología de las hemoglobinopatías
- Estudios preclínicos o de mecanismo que justifiquen un papel de la modulación inmunitaria en esta indicación
- Obtener y revisar el prospecto de AEMPS (advertencias, contraindicaciones e indicaciones aprobadas)
- Aclarar la relación entre la indicación original y la predicha, y la compatibilidad de vía de administración
- Revisión de la relevancia de la literatura vinculada, que actualmente es incidental

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Glatopa (glatiramer acetate) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0679689e-8930-4d6a-b922-5125082b2716) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de COPAXONE 40 MG/ML SOLUCION INYECTABLE EN JERINGA PRECARGADA | Sección con fuente añadida | [COPAXONE 40 MG/ML SOLUCION INYECTABLE EN JERINGA PRECARGADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/79515/FT_79515.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

