---
layout: default
title: Hexaminolevulinato
parent: Solo predicción del modelo (L5)
nav_order: 520
evidence_level: L5
indication_count: 1
drugbank_id: DB06261
monitor_inn: "Hexaminolevulinate"
predicted_indications: ["bronchitis"]
last_modified_at: 2026-12-25
description: "Hexaminolevulinato: nueva indicación predicha, Bronquitis (bronchitis) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 1 (comercializadas: 1)"
---

# Hexaminolevulinato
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

## Hexaminolevulinato: Bronquitis (bronchitis)
{: .text-alpha }

## Resumen en Una Frase

Hexaminolevulinato es un fármaco de uso intravesical (polvo y disolvente para solución intravesical) comercializado en España.
El modelo TxGNN predice que podría ser efectivo para **Bronquitis (bronchitis)**,
pero actualmente no hay ensayos clínicos ni publicaciones en los datos compilados para este informe que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Bronquitis (bronchitis) |
| Puntaje de Predicción TxGNN | 0.9906 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Hexaminolevulinato (traducción no oficial): «El hexaminolevulinato es un éster del precursor del hemo, el ácido aminolevulínico. Tras la instilación vesical, el hexaminolevulinato entra en la mucosa de la vejiga y se propone que entra en el espacio intracelular de las células de la mucosa, donde se utiliza como precursor en la formación del intermediario fotoactivo protoporfirina IX (PpIX) y otras porfirinas fotoactivas (PAPs).» Texto original en inglés: "Hexaminolevulinate is an ester of the heme precursor, aminolevulinic acid. After bladder instillation, hexaminolevulinate enters the bladder mucosa and is proposed to enter the intracellular space of mucosal cells where it is used as a precursor in the formation of the photoactive intermediate protoporphyrin IX (PpIX) and other photoactive porphyrins (PAPs)." ([DailyMed: Cysview (hexaminolevulinate hydrochloride) prescribing information, Photocure Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5aeed40d-6841-4adf-8940-f51d439fdfa3), versión del 2026-06-03; consultado el 2026-12-22). Según la información conocida, hexaminolevulinato se presenta únicamente en forma de polvo y disolvente para solución intravesical, es decir, se administra directamente en la vejiga.

Los datos compilados no incluyen un análisis del vínculo mecanístico ni de la similitud con la indicación original, por lo que no es posible explicar por qué el modelo asocia este fármaco con la bronquitis. Además, la única vía de administración disponible (intravesical) no es compatible a priori con una enfermedad de las vías respiratorias, lo que debe evaluarse con cautela.

El puntaje de TxGNN es una salida del modelo y no constituye por sí solo evidencia clínica.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 66925 | HEXVIX 85 mg POLVO Y DISOLVENTE PARA SOLUCION INTRAVESICAL | POLVO Y DISOLVENTE PARA SOLUCIÓN INTRAVESICAL | Photocure Asa | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-hexaminolevulinato-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de HEXVIX 85 mg POLVO Y DISOLVENTE PARA SOLUCION INTRAVESICAL (número de registro 66925), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Este medicamento es únicamente para uso diagnóstico.
> La cistoscopia de fluorescencia con luz azul de Hexvix está indicada como complemento a la cistoscopia con luz blanca estándar para contribuir al diagnóstico y manejo del cáncer de vejiga en pacientes con conocida o elevada sospecha de cáncer de vejiga. Ver 5.1.

Fuente: [HEXVIX 85 mg POLVO Y DISOLVENTE PARA SOLUCION INTRAVESICAL — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/66925/FT_66925.html), sección 4.1 Indicaciones terapéuticas; número de registro 66925; ficha técnica actualizada: 2022-05-05; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-hexaminolevulinato-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo (nivel L5), sin ensayos clínicos ni literatura que estudien la bronquitis con este fármaco. Además, la vía intravesical disponible no es coherente con una enfermedad respiratoria.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (por ejemplo, desde DrugBank) que justifiquen un vínculo con la bronquitis
- Estudios preclínicos o clínicos que evalúen directamente la bronquitis
- Evaluación de la viabilidad de una vía de administración adecuada para vías respiratorias
- Información de seguridad del prospecto de la AEMPS (advertencias y contraindicaciones)

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de HEXVIX 85 mg POLVO Y DISOLVENTE PARA SOLUCION INTRAVESICAL | Sección con fuente añadida | [HEXVIX 85 mg POLVO Y DISOLVENTE PARA SOLUCION INTRAVESICAL — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/66925/FT_66925.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

