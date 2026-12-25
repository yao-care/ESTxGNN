---
layout: default
title: Tazaroteno
parent: Solo predicción del modelo (L5)
nav_order: 1015
evidence_level: L5
indication_count: 3
drugbank_id: DB00799
monitor_inn: "Tazarotene"
predicted_indications: ["seborrheic dermatitis", "seborrheic keratosis", "vulvar inverted follicular keratosis"]
last_modified_at: 2026-12-25
description: "Tazaroteno: nueva indicación predicha, Dermatitis seborreica (seborrheic dermatitis) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 2 (comercializadas: 0)"
---

# Tazaroteno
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

## Tazaroteno: Dermatitis seborreica (seborrheic dermatitis)
{: .text-alpha }

## Resumen en Una Frase

El modelo TxGNN predice que podría ser efectivo para **Dermatitis seborreica (seborrheic dermatitis)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección, por lo que se trata solo de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Dermatitis seborreica (seborrheic dermatitis) |
| Puntaje de Predicción TxGNN | 0.9979 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | No comercializado (registros anulados: 2 de 2) |
| Número de Autorizaciones | 2 (comercializadas: 0) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Tazaroteno (traducción no oficial): «El tazaroteno es un profármaco retinoide que se convierte en su forma activa, el ácido carboxílico del tazaroteno, mediante desesterificación. El ácido tazaroténico se une a los tres miembros de la familia de receptores del ácido retinoico (RAR): RARα, RARβ y RARɣ, pero muestra una selectividad relativa por RARβ y RARɣ y puede modificar la expresión génica.» Texto original en inglés: "Tazarotene is a retinoid prodrug which is converted to its active form, the carboxylic acid of tazarotene, by deesterification. Tazarotenic acid binds to all three members of the retinoic acid receptor (RAR) family: RARα, RARβ, and RARɣ, but shows relative selectivity for RARβ, and RARɣ and may modify gene expression." ([DailyMed: Tazorac (tazarotene) prescribing information, Almirall, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=021744d1-a6d7-4ad6-99c2-7187c24e64c6), versión del 2026-11-04; consultado el 2026-12-21). Según el conocimiento general, tazaroteno es un profármaco del ácido tazaroténico, un retinoide selectivo para los receptores RAR-beta y RAR-gamma. Estos receptores regulan la diferenciación y la proliferación de los queratinocitos, así como señales inflamatorias en la piel.

La dermatitis seborreica depende sobre todo de tres factores: la levadura *Malassezia*, el sebo y la respuesta inflamatoria del propio paciente. Tazaroteno no tiene acción antifúngica conocida, por lo que el vínculo mecanístico con esta enfermedad es **débil y potencialmente desfavorable**. Además, sus efectos locales habituales (eritema, ardor, descamación e irritación) podrían empeorar una piel ya inflamada.

El puntaje alto del modelo refleja una asociación estadística aprendida por TxGNN. No sustituye a la evidencia clínica, y el mecanismo conocido no la respalda de forma clara.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 61862 | ZORAC 0,05%, GEL | GEL | Allergan Pharmaceuticals International Limited | Revocada |
| 61861 | ZORAC 0,1%, GEL | GEL | Allergan Pharmaceuticals International Limited | Revocada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Todas las autorizaciones locales registradas para tazaroteno son de medicamentos de un solo principio activo, en forma de gel de uso tópico, y están **canceladas**.

<!-- review:begin es-lsmpc-20261225-tazaroteno-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ZORAC 0,05%, GEL (número de registro 61862), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> ZORAC gel está indicado para el tratamiento tópico de la psoriasis en placas de leve a moderada, que afectan hasta un 10% de la superficie corporal.

Fuente: [ZORAC 0,05%, GEL — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/61862/FT_61862.html), sección 4.1 Indicaciones terapéuticas; número de registro 61862; ficha técnica actualizada: 2021-04-19; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-tazaroteno-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad. Los datos compilados no incluyen advertencias ni contraindicaciones del prospecto, y no se encontraron interacciones farmacológicas registradas.

Como precaución general, la irritación cutánea local propia de los retinoides tópicos es especialmente relevante en una enfermedad inflamatoria como la dermatitis seborreica.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el modelo (nivel L5), sin ensayos clínicos ni literatura sobre esta enfermedad. El mecanismo conocido de tazaroteno es poco compatible con la causa de la dermatitis seborreica y podría agravar los síntomas por irritación. Además, no hay ninguna autorización vigente en España.

**Para avanzar se necesita:**
- Obtener datos del mecanismo de acción desde DrugBank y analizar un posible vínculo con la dermatitis seborreica.
- Descargar y revisar el prospecto de la AEMPS para completar advertencias y contraindicaciones, un paso bloqueante para el cribado de seguridad.
- Buscar estudios preclínicos o clínicos que evalúen un retinoide tópico en dermatitis seborreica, con atención especial a la tolerabilidad.
- Aclarar la compatibilidad de la vía de administración (gel tópico) y la situación regulatoria, dado que las autorizaciones locales están canceladas.
- Las otras predicciones del modelo (queratosis seborreica y queratosis folicular invertida vulvar) pueden evaluarse por separado y no modifican esta decisión.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Tazorac (tazarotene) prescribing information, Almirall, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=021744d1-a6d7-4ad6-99c2-7187c24e64c6) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Tazorac (tazarotene) prescribing information, Almirall, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=021744d1-a6d7-4ad6-99c2-7187c24e64c6) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ZORAC 0,05%, GEL | Sección con fuente añadida | [ZORAC 0,05%, GEL — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/61862/FT_61862.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

