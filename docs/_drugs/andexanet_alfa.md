---
layout: default
title: Andexanet Alfa
parent: Solo predicción del modelo (L5)
nav_order: 58
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
description: "Andexanet Alfa: nueva indicación predicha, Trombastenia de Glanzmann (nivel de evidencia L5). Indicación original: No disponible en los datos de autorización de la AEMPS (texto de indi…"
monitor_inn: "ANDEXANET ALFA"
predicted_indications: ["Glanzmann thrombasthenia", "primary release disorder of platelets", "pseudo-von Willebrand disease", "hemophilia"]
---

# Andexanet Alfa
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **4** 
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

## Andexanet alfa: De Reversión de Anticoagulantes Inhibidores del FXa a Trombastenia de Glanzmann
{: .text-alpha }

## Resumen en Una Frase

Andexanet alfa es una proteína recombinante, señuelo del factor Xa catalíticamente inactivo para revertir el efecto de los inhibidores del factor Xa.
El modelo TxGNN predice que podría ser efectivo para **trombastenia de Glanzmann**, pero **no hay ensayos clínicos ni publicaciones** que respalden esta dirección.
Su puntaje alto parece reflejar cercanía en la red de conocimiento de trastornos hemorrágicos, no un vínculo biológico real.

<!-- review:begin es-lic-20261105-andexanet_alfa-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Andexanet alfa es una proteína recombinante, señuelo del factor Xa catalíticamente inactivo, comercializada en España como ONDEXXYA para revertir el efecto de los inhibidores del factor Xa. / El modelo TxGNN predice que podría ser efectivo para **trombastenia de Glanzmann**, pero **no hay ensayos clínicos ni publicaciones** que respalden esta dirección." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-andexanet_alfa-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los datos de autorización de la AEMPS (texto de indicación vacío) |
| Nueva Indicación Predicha | Trombastenia de Glanzmann |
| Puntaje de Predicción TxGNN | 0,9977 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Autorizado pero no comercializado (registros: 1) |
| Número de Autorizaciones | 1 (comercializadas: 0) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Andexanet Alfa (traducción no oficial): «El factor Xa de coagulación (recombinante), inactivado-zhzo, ejerce su efecto procoagulante al unirse a los inhibidores del FXa, rivaroxabán y apixabán, y secuestrarlos. Otro efecto procoagulante observado de la proteína ANDEXXA es su capacidad de unirse al inhibidor de la vía del factor tisular (TFPI) e inhibir su actividad.» Texto original en inglés: "Coagulation factor Xa (recombinant), inactivated-zhzo exerts its procoagulant effect by binding and sequestering the FXa inhibitors, rivaroxaban and apixaban. Another observed procoagulant effect of the ANDEXXA protein is its ability to bind to, and inhibit the activity of, Tissue Factor Pathway Inhibitor (TFPI)." ([DailyMed: Andexxa (andexanet alfa) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d9d90a6-63e6-46ef-96ff-dd6519ae7b6c), versión del 2025-05-23; consultado el 2026-11-19). Según la información conocida, andexanet alfa es un señuelo recombinante del factor Xa, catalíticamente inactivo, que une y secuestra los inhibidores del FXa (y la actividad de FXa asociada a TFPI). Su uso conocido es la reversión de la anticoagulación.

La trombastenia de Glanzmann se debe a la deficiencia o disfunción de la integrina plaquetaria αIIbβ3 (GPIIb/IIIa), que impide la agregación plaquetaria. Ambos mecanismos no guardan relación: un agente de reversión de inhibidores del FXa no tiene una acción plausible sobre una agregación plaquetaria defectuosa.

En consecuencia, la puntuación proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades hemostáticas relacionadas, no evidencia biológica. **No se identificó una justificación mecanística sólida.**

---

## Otras Indicaciones Predichas (Contexto)

| Rango | Enfermedad | Puntaje TxGNN | Nivel de Evidencia | Recomendación | Comentario |
|---|---|---|---|---|---|
| 1 | Trombastenia de Glanzmann | 0,9977 | L5 | Hold | Sin relación mecanística; sin estudios |
| 2 | Trastorno primario de liberación plaquetaria | 0,9976 | L5 | Hold | Andexanet no modula la secreción plaquetaria; sin estudios |
| 3 | Pseudoenfermedad de von Willebrand | 0,9965 | L5 | Hold | No actúa sobre el eje GPIb-VWF; sin estudios |
| 4 | Hemofilia | 0,9910 | L5 | Hold | Solo literatura indirecta (reversión de anticoagulantes e interferencia en pruebas de laboratorio) |

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Para la trombastenia de Glanzmann (indicación principal) actualmente no hay literatura relacionada disponible.

A modo de contexto, para la cuarta predicción (hemofilia) se identificaron publicaciones solo indirectamente relacionadas, que tratan sobre reversión de anticoagulantes o interferencia analítica, **no** sobre el uso de andexanet para tratar la hemofilia:

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [38620086](https://pubmed.ncbi.nlm.nih.gov/38620086/) | 2024 | Cohorte | Circulation | Subanálisis de ANNEXA-4: eficacia y seguridad de andexanet alfa en hemorragia gastrointestinal aguda con inhibidores del FXa |
| [31962376](https://pubmed.ncbi.nlm.nih.gov/31962376/) | 2020 | Estudio comparativo de laboratorio | Haemophilia | Andexanet alfa y DOAC Stop reducen la interferencia de rivaroxabán en las pruebas de FVIII y FIX |
| [33742436](https://pubmed.ncbi.nlm.nih.gov/33742436/) | 2021 | Guía/Recomendación | Thromb Haemost | Actualización de las recomendaciones del ICSH para la medición de laboratorio de anticoagulantes orales directos |
| [42033142](https://pubmed.ncbi.nlm.nih.gov/42033142/) | 2026 | Declaración de posición | Br J Haematol | Posición de la Sociedad Británica de Hematología sobre el uso de andexanet alfa |
| [36819179](https://pubmed.ncbi.nlm.nih.gov/36819179/) | 2023 | Revisión | EJHaem | Revisión de protocolos hospitalarios locales del Reino Unido para andexanet alfa |
| [30309890](https://pubmed.ncbi.nlm.nih.gov/30309890/) | 2018 | Revisión | Blood | Reversión de agentes anti-FXa y necesidades no cubiertas en pacientes con trauma |
| [31298165](https://pubmed.ncbi.nlm.nih.gov/31298165/) | 2019 | Revisión | Curr Pharm Des | Nuevos agentes hemostáticos y consideraciones anestésicas perioperatorias |
| [26519420](https://pubmed.ncbi.nlm.nih.gov/26519420/) | 2016 | Revisión | Drug Saf | Estrategias de reversión de los NOAC: estado de desarrollo y perspectivas |
| [27254626](https://pubmed.ncbi.nlm.nih.gov/27254626/) | 2016 | Revisión | Dtsch Med Wochenschr | Novedades en trastornos de la coagulación en cuidados intensivos |

---

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1181345001 | ONDEXXYA 200 MG POLVO PARA SOLUCION PARA PERFUSION | POLVO PARA SOLUCIÓN PARA PERFUSIÓN | Astrazeneca Ab | Autorizada, no comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

---

<!-- review:begin es-lsmpc-20261225-andexanet_alfa-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ONDEXXYA 200 MG POLVO PARA SOLUCION PARA PERFUSION (número de registro 1181345001), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Para pacientes adultos tratados con un inhibidor directo del factor Xa (apixabán o rivaroxabán) cuando es necesario revertir la anticoagulación por una hemorragia potencialmente mortal o descontrolada.

Fuente: [ONDEXXYA 200 MG POLVO PARA SOLUCION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1181345001/FT_1181345001.html), sección 4.1 Indicaciones terapéuticas; número de registro 1181345001; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-andexanet_alfa-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

Como nota de contexto procedente del análisis de la literatura: andexanet alfa conlleva riesgo trombótico y podría interferir teóricamente con TFPI, por lo que su uso en una población con tendencia hemorrágica requeriría una evaluación de seguridad cuidadosa.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para trombastenia de Glanzmann se basa únicamente en el modelo (nivel L5), sin ensayos ni publicaciones, y el mecanismo de acción de andexanet alfa (neutralización de inhibidores del FXa) no guarda relación con el defecto plaquetario de esta enfermedad. Lo mismo ocurre con las demás indicaciones predichas.

**Para avanzar se necesita:**
- Obtener los datos de advertencias y contraindicaciones del prospecto de la AEMPS (descargar y analizar el PDF).
- Obtener los datos detallados del mecanismo de acción desde DrugBank.
- Disponer de evidencia preclínica que respalde un vínculo biológico con la agregación plaquetaria, antes de considerar cualquier estudio clínico.
- Realizar una evaluación del riesgo trombótico si se explorase su uso en poblaciones con trastornos hemorrágicos.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "comercializada en España como ONDEXXYA" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Andexxa (andexanet alfa) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d9d90a6-63e6-46ef-96ff-dd6519ae7b6c) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ONDEXXYA 200 MG POLVO PARA SOLUCION PARA PERFUSION | Sección con fuente añadida | [ONDEXXYA 200 MG POLVO PARA SOLUCION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1181345001/FT_1181345001.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

