---
layout: default
title: Propafenona
parent: Solo predicción del modelo (L5)
nav_order: 886
evidence_level: L5
indication_count: 6
drugbank_id: DB01182
monitor_inn: "Propafenone"
predicted_indications: ["manic bipolar affective disorder", "periodic paralysis with transient compartment-like syndrome", "Prinzmetal angina", "arrhythmogenic right ventricular cardiomyopathy", "nephrogenic syndrome of inappropriate antidiuresis", "trichotillomania"]
last_modified_at: 2026-12-25
description: "Propafenona: nueva indicación predicha, Trastorno afectivo bipolar maníaco (manic bipolar affective disorder) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 5 (comercializadas: 3)"
---

# Propafenona
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **6** 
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

## Propafenona: Trastorno afectivo bipolar maníaco (manic bipolar affective disorder)
{: .text-alpha }

## Resumen en Una Frase

Propafenona es un antiarrítmico de clase 1C, bloqueador de canales de sodio con cierta actividad betabloqueante, comercializado en España.
El modelo TxGNN predice una posible utilidad en **trastorno afectivo bipolar maníaco (manic bipolar affective disorder)**, pero no hay ensayos clínicos y la literatura disponible (3 publicaciones: una revisión y dos informes de caso) describe a la propafenona como posible **causa** de manía o de toxicidad neuropsiquiátrica, no como tratamiento.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Trastorno afectivo bipolar maníaco (manic bipolar affective disorder) |
| Puntaje de Predicción TxGNN | 0.9980 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 3 de 5; revocadas o suspendidas: 2) |
| Número de Autorizaciones | 5 (comercializadas: 3) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Propafenona (traducción no oficial): «La propafenona es un fármaco antiarrítmico de clase 1C con efectos anestésicos locales y una acción estabilizadora directa sobre las membranas miocárdicas. El efecto electrofisiológico de la propafenona se manifiesta en una reducción de la velocidad de ascenso (fase 0) del potencial de acción monofásico.» Texto original en inglés: "Propafenone is a Class 1C antiarrhythmic drug with local anesthetic effects, and a direct stabilizing action on myocardial membranes. The electrophysiological effect of propafenone manifests itself in a reduction of upstroke velocity (Phase 0) of the monophasic action potential." ([DailyMed: propafenone hydrochloride prescribing information, Northstar Rx LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2ecd6452-ccc3-493f-9a4a-69f0fbf67a42), versión del 2026-06-04; consultado el 2026-12-21). Según la información conocida, la propafenona es un antiarrítmico de clase 1C que bloquea los canales de sodio y tiene actividad betabloqueante leve. Ninguna de estas propiedades respalda un efecto antimaníaco.

La literatura recuperada apunta en sentido contrario al terapéutico. Un informe de caso de 1985 describe un episodio de manía secundario a propafenona; los autores sugieren, por su parecido químico con el bupropión, una posible actividad antidepresiva que produciría efectos afectivos adversos. Otro informe de caso (2001) describe una psicosis orgánica por interacción entre venlafaxina y propafenona en un paciente con trastorno bipolar. Una revisión de 2020 trata las interacciones entre antipsicóticos y fármacos cardiovasculares en pacientes con comorbilidad.

Por tanto, el puntaje elevado probablemente refleja una asociación de red con eventos adversos psiquiátricos, y no una señal terapéutica. La predicción debe interpretarse con mucha cautela.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [32124390](https://pubmed.ncbi.nlm.nih.gov/32124390/) | 2020 | Revisión | Pharmacological Reports | Evalúa interacciones dañinas entre antipsicóticos y fármacos cardiovasculares en pacientes con trastorno bipolar o esquizofrenia y comorbilidad cardiovascular |
| [11949740](https://pubmed.ncbi.nlm.nih.gov/11949740/) | 2001 | Reporte de caso | International Journal of Psychiatry in Medicine | Psicosis orgánica por interacción venlafaxina-propafenona en un paciente con trastorno bipolar |
| [2579063](https://pubmed.ncbi.nlm.nih.gov/2579063/) | 1985 | Reporte de caso | Journal of Clinical Psychiatry | Caso de manía secundaria a propafenona; complicación no reconocida previamente |

Ninguna de estas publicaciones muestra un beneficio terapéutico de la propafenona en la manía.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 55538 | RYTMONORM 150 mg COMPRIMIDOS RECUBIERTOS | COMPRIMIDO RECUBIERTO | Teva B.V. | Comercializada |
| 55541 | RYTMONORM 300 mg COMPRIMIDOS RECUBIERTOS | COMPRIMIDO RECUBIERTO | Teva B.V. | Comercializada |
| 58275 | RYTMONORM 3,5 mg/ml SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Teva B.V. | Comercializada |
| 82299 | PROPAFENONA HIDROCLORURO ACCORD 300 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Accord Healthcare S.L.U. | Revocada |
| 82298 | PROPAFENONA HIDROCLORURO ACCORD 150 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Accord Healthcare S.L.U. | Revocada |

Se muestran las 5 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Tres autorizaciones están vigentes y dos (las de Accord) figuran como canceladas.

<!-- review:begin es-lsmpc-20261225-propafenona-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de RYTMONORM 300 mg COMPRIMIDOS RECUBIERTOS (número de registro 55541), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento y prevención de la taquicardia paroxística supraventricular que incluye fibrilación auricular y flutter paroxístico y taquicardia paroxística por fenómenos de reentrada que afectan al nodo auriculo- ventricular o vías accesorias (síndrome de Wolff-Parkinson-White).Tratamiento y prevención de arritmias ventriculares que incluyen extrasístoles ventriculares sintomáticas y/o taquicardia ventricular no sostenida y sostenida.

Fuente: [RYTMONORM 300 mg COMPRIMIDOS RECUBIERTOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/55541/FT_55541.html), sección 4.1 Indicaciones terapéuticas; número de registro 55541; ficha técnica actualizada: 2019-03-20; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-propafenona-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

Los datos compilados sí muestran señales de seguridad relevantes en la literatura: casos de manía inducida por propafenona y toxicidad neuropsiquiátrica por interacción con venlafaxina (inhibición de CYP2D6).

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existe ningún estudio que evalúe la propafenona como tratamiento de la manía; la literatura disponible solo describe riesgos psiquiátricos, y ni el mecanismo conocido ni los datos clínicos respaldan un efecto antimaníaco. La evidencia se limita a la predicción del modelo (L5).

**Para avanzar se necesita:**
- Datos del mecanismo de acción y una hipótesis biológica plausible para un efecto antimaníaco
- Estudios preclínicos que respalden la dirección del efecto
- Obtener y revisar el prospecto de la AEMPS (advertencias y contraindicaciones)
- Reevaluar la señal de manía inducida por el fármaco antes de cualquier consideración clínica

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: propafenone hydrochloride prescribing information, Northstar Rx LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2ecd6452-ccc3-493f-9a4a-69f0fbf67a42) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: propafenone hydrochloride prescribing information, Northstar Rx LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2ecd6452-ccc3-493f-9a4a-69f0fbf67a42) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de RYTMONORM 300 mg COMPRIMIDOS RECUBIERTOS | Sección con fuente añadida | [RYTMONORM 300 mg COMPRIMIDOS RECUBIERTOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/55541/FT_55541.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

