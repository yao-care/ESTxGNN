---
layout: default
title: Fluocinonida
parent: Solo predicción del modelo (L5)
nav_order: 455
evidence_level: L5
indication_count: 7
drugbank_id: DB01047
monitor_inn: "Fluocinonide"
predicted_indications: ["alopecia mucinosa", "telogen effluvium", "alopecia areata", "Quinquaud's folliculitis decalvans", "hereditary hypotrichosis with recurrent skin vesicles", "alopecia antibody deficiency", "alopecia-intellectual disability-hypergonadotropic hypogonadism syndrome"]
last_modified_at: 2026-12-25
description: "Fluocinonida: nueva indicación predicha, Alopecia mucinosa (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 1 (comercializadas: 1)"
---

# Fluocinonida
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **7** 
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

## Fluocinonida: Alopecia mucinosa
{: .text-alpha }

## Resumen en Una Frase

Fluocinonida es un corticosteroide tópico de alta potencia con actividad antiinflamatoria e inmunosupresora.
El modelo TxGNN predice que podría ser efectivo para **alopecia mucinosa (alopecia mucinosa)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden directamente esta predicción.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Alopecia mucinosa |
| Puntaje de Predicción TxGNN | 0.9961 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Fluocinonida (traducción no oficial): «Los corticosteroides desempeñan un papel en la señalización celular, la función inmunitaria, la inflamación y la regulación de proteínas; sin embargo, se desconoce el mecanismo de acción preciso de Fluocinonide Cream USP, 0.1% en las dermatosis que responden a los corticosteroides.» Texto original en inglés: "Corticosteroids play a role in cellular signaling, immune function, inflammation, and protein regulation; however, the precise mechanism of action of Fluocinonide Cream USP, 0.1% in corticosteroid responsive dermatoses is unknown." ([DailyMed: Fluocinol Pak (fluocinonide) prescribing information, PureTek Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a9c88a41-3ff8-78f7-e053-2995a90adb8f), versión del 2023-01-11; consultado el 2026-12-21). Por su naturaleza como corticosteroide tópico de alta potencia, fluocinonida actúa como agonista del receptor de glucocorticoides, reduciendo las citocinas inflamatorias y la infiltración linfocitaria.

Estos efectos antiinflamatorios e inmunosupresores son plausiblemente relevantes para trastornos inflamatorios del folículo piloso, grupo al que pertenece la alopecia mucinosa. Esto proporciona un racional biológico, aunque general.

Conviene subrayar que el puntaje elevado es una predicción computacional. Para esta enfermedad no se aportaron ensayos clínicos ni literatura, por lo que el respaldo es únicamente teórico.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para alopecia mucinosa.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para alopecia mucinosa.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 54036 | NOVOTER 0,5 MG/G CREMA | CREMA | Teofarma S.R.L. | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-fluocinonida-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de NOVOTER 0,5 MG/G CREMA (número de registro 54036), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Eccema agudo exógeno de leve a moderado (dermatitis de contacto alérgica, dermatitis de contacto irritativa, eccema dishidrótico, eccema vulgar) y eccema endógeno (dermatitis atópica, neurodermatitis), eccema seborreico. Coadyuvante en el tratamiento de la psoriasis.

Fuente: [NOVOTER 0,5 MG/G CREMA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/54036/FT_54036.html), sección 4.1 Indicaciones terapéuticas; número de registro 54036; ficha técnica actualizada: 2024-07-29; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-fluocinonida-1 -->

## Citotoxicidad

No aplica: fluocinonida no es un fármaco antineoplásico, por lo que esta sección se omite.

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo TxGNN (nivel L5), sin ensayos clínicos ni publicaciones que estudien directamente la alopecia mucinosa con este fármaco. Además, faltan los datos de seguridad del prospecto, que constituyen una brecha bloqueante.

**Para avanzar se necesita:**
- Descargar y analizar el prospecto de la AEMPS para obtener advertencias y contraindicaciones
- Obtener los datos del mecanismo de acción (por ejemplo, desde DrugBank)
- Revisión de la literatura y búsqueda de estudios clínicos o series de casos sobre corticosteroides tópicos en alopecia mucinosa
- Evaluar si un diseño de estudio exploratorio está justificado antes de reconsiderar la decisión

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Fluocinol Pak (fluocinonide) prescribing information, PureTek Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a9c88a41-3ff8-78f7-e053-2995a90adb8f) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Fluocinol Pak (fluocinonide) prescribing information, PureTek Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a9c88a41-3ff8-78f7-e053-2995a90adb8f) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de NOVOTER 0,5 MG/G CREMA | Sección con fuente añadida | [NOVOTER 0,5 MG/G CREMA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/54036/FT_54036.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

