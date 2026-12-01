---
layout: default
title: Vincamine
parent: Solo predicción del modelo (L5)
nav_order: 849
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Vincamine: nueva indicación predicha, Hemorragia subaracnoidea (nivel de evidencia L5). Indicación original: No disponible en los datos de la licencia"
monitor_inn: "vincamine"
predicted_indications: ["subarachnoid hemorrhage (disease)"]
drugbank_id: DB13374
---

# Vincamine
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

## Vincamina: De Indicación Original No Especificada a Hemorragia Subaracnoidea
{: .text-alpha }

## Resumen en Una Frase

Vincamina es un derivado de los alcaloides de la vinca, conocido como vasodilatador cerebral y potenciador metabólico, que consta en los datos de CIMA (AEMPS) en la presentación ANACERVIX 20 mg/400 mg cápsulas duras. En la licencia de la AEMPS no consta un texto de indicación aprobada.
El modelo TxGNN predice que podría ser efectivo para **hemorragia subaracnoidea**, pero actualmente **no hay ensayos clínicos ni publicaciones** en los datos compilados que respalden esta dirección; la única base es la predicción del modelo.

<!-- review:begin es-lic-20261201s-vincamine-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Vincamina es un derivado de los alcaloides de la vinca, conocido como vasodilatador cerebral y potenciador metabólico, comercializado en España en la presentación ANACERVIX 20 mg/400 mg cápsulas duras." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-vincamine-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los datos de la licencia |
| Nueva Indicación Predicha | Hemorragia subaracnoidea |
| Puntaje de Predicción TxGNN | 0,9916 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Vincamine es (traducción no oficial): «Desconocido». Texto original en inglés: "Unknown" ([ChEMBL CHEMBL1165342 (vincamine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1165342), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, la vincamina es un derivado de los alcaloides de la vinca que se ha utilizado como vasodilatador cerebral y potenciador metabólico. Se le atribuye mejorar el flujo sanguíneo cerebral y el aprovechamiento de oxígeno y glucosa por parte de las neuronas, además de cierta actividad de bloqueo de canales de sodio y antioxidante.

Estas propiedades podrían relacionarse, en teoría, con el vasoespasmo cerebral y la isquemia cerebral tardía que aparecen tras una hemorragia subaracnoidea. Sin embargo, este vínculo es **hipotético** y no se ha verificado con los datos aportados. Que el nimodipino, un fármaco relacionado con la circulación cerebral, tenga un papel establecido en este contexto no constituye por sí mismo un respaldo para la vincamina.

Además, conviene señalar una tensión importante: el grafo de conocimiento del modelo registra contraindicaciones de la vincamina en enfermedades hemorrágicas (véase la sección de seguridad), lo que exige cautela especial en una indicación basada en una hemorragia.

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
| 54852 | ANACERVIX 20 mg/400 mg CAPSULAS DURAS | CÁPSULA DURA | Angelini Pharma Espana S.L. | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

---

## Consideraciones de Seguridad

- **Contraindicaciones señaladas por el grafo de conocimiento** (relaciones fármaco-enfermedad del modelo, no texto del prospecto): trastorno de la coagulación sanguínea, hemorragia intracraneal, hemorragia intracerebral, trombastenia de Glanzmann y defecto plaquetario cualitativo.
- **Interacciones farmacológicas**: no se encontraron interacciones registradas en la consulta realizada.

Consultar el prospecto para el resto de la información de seguridad.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el puntaje del modelo (nivel L5), sin ensayos ni literatura. Además, las contraindicaciones del grafo en hemorragia intracraneal e intracerebral plantean una señal de seguridad relevante para una indicación hemorrágica.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de la AEMPS (advertencias y contraindicaciones) y confirmar la indicación aprobada.
- Completar los datos del mecanismo de acción desde DrugBank.
- Realizar una revisión sistemática de la literatura y de registros de ensayos sobre vincamina en hemorragia subaracnoidea.
- Evaluar el riesgo hemorrágico y la señal de contraindicación del grafo antes de cualquier estudio.
- Valorar estudios preclínicos que sustenten el vínculo mecanístico con el vasoespasmo y la isquemia cerebral tardía.
- Comprobar la compatibilidad de vías de administración con el uso propuesto (actualmente solo hay forma oral en cápsula).

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL1165342 (vincamine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1165342) |
| 2026-12-01 | «comercializado como ANACERVIX» → consta en CIMA | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

