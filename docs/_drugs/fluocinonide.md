---
layout: default
title: Fluocinonide
parent: Solo predicción del modelo (L5)
nav_order: 342
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
monitor_inn: "Fluocinonide"
predicted_indications: ["alopecia mucinosa", "telogen effluvium", "alopecia areata", "Quinquaud's folliculitis decalvans", "hereditary hypotrichosis with recurrent skin vesicles", "alopecia antibody deficiency", "alopecia-intellectual disability-hypergonadotropic hypogonadism syndrome"]
description: "Fluocinonide: nueva indicación predicha, Alopecia mucinosa (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 1 (comercializadas: 1)"
---

# Fluocinonide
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

## Fluocinonide: Alopecia mucinosa
{: .text-alpha }

## Resumen en Una Frase

Fluocinonida es un corticosteroide tópico de alta potencia, utilizado originalmente para tratar afecciones inflamatorias y pruriginosas de la piel, como la dermatitis atópica, la dermatitis de contacto y la dermatitis seborreica.
El modelo TxGNN predice que podría ser efectivo para **alopecia mucinosa**, pero **no hay ensayos clínicos ni publicaciones** que respalden esta predicción; se apoya únicamente en el puntaje del modelo.

---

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

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Fluocinonide (traducción no oficial): «Los corticosteroides desempeñan un papel en la señalización celular, la función inmunitaria, la inflamación y la regulación de proteínas; sin embargo, se desconoce el mecanismo de acción preciso de Fluocinonide Cream USP, 0.1% en las dermatosis que responden a los corticosteroides.» Texto original en inglés: "Corticosteroids play a role in cellular signaling, immune function, inflammation, and protein regulation; however, the precise mechanism of action of Fluocinonide Cream USP, 0.1% in corticosteroid responsive dermatoses is unknown." ([DailyMed: Fluocinol Pak (fluocinonide) prescribing information, PureTek Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a9c88a41-3ff8-78f7-e053-2995a90adb8f), versión del 2023-01-11; consultado el 2026-11-19). Según la información conocida, la fluocinonida es un corticosteroide tópico de alta potencia que actúa sobre el receptor de glucocorticoides (NR3C1) y ejerce efectos antiinflamatorios e inmunosupresores. Su eficacia en dermatosis inflamatorias está establecida.

La alopecia mucinosa (mucinosis folicular) es un trastorno inflamatorio del folículo piloso. Por ello, existe un vínculo mecanístico plausible: reducir la inflamación folicular local mediante un corticosteroide tópico. Aun así, este vínculo se basa solo en la predicción de TxGNN y en un razonamiento general; no hay estudios que lo hayan comprobado con fluocinonida.

Otras predicciones del modelo (efluvio telógeno, alopecia areata, foliculitis decalvante y varios síndromes genéticos raros) muestran puntajes similares. Algunas tienen una relación mecanística débil, como el efluvio telógeno (generalmente no inflamatorio) o los síndromes genéticos del desarrollo capilar. Esto sugiere cautela al interpretar el puntaje por sí solo. La alopecia areata, de base autoinmune, es la que presenta un vínculo biológico más plausible, aunque con evidencia solo indirecta.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para alopecia mucinosa.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para alopecia mucinosa.

---

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 54036 | NOVOTER 0,5 MG/G CREMA | CREMA | Teofarma S.R.L. | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

---

<!-- review:begin es-lsmpc-20261225-fluocinonide-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de NOVOTER 0,5 MG/G CREMA (número de registro 54036), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Eccema agudo exógeno de leve a moderado (dermatitis de contacto alérgica, dermatitis de contacto irritativa, eccema dishidrótico, eccema vulgar) y eccema endógeno (dermatitis atópica, neurodermatitis), eccema seborreico. Coadyuvante en el tratamiento de la psoriasis.

Fuente: [NOVOTER 0,5 MG/G CREMA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/54036/FT_54036.html), sección 4.1 Indicaciones terapéuticas; número de registro 54036; ficha técnica actualizada: 2024-07-29; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-fluocinonide-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones señaladas por el grafo de conocimiento** (no provienen del prospecto): hiperglucemia, diabetes mellitus, cetoacidosis diabética, síndrome de Cushing e hiperfunción de la glándula suprarrenal, así como diversas deficiencias hipofisarias (hipopituitarismo, déficit de hormona del crecimiento, hipogonadismo hipogonadotrópico, síndrome de Kallmann, síndrome de Sheehan) y enfermedad del timo.
- **Interacciones farmacológicas**: solo se identificó la interacción farmacológica con el receptor de glucocorticoides (NR3C1), que es su diana terapéutica; no hay interacciones con otros fármacos documentadas.

Consultar el prospecto para las advertencias y contraindicaciones oficiales, ya que no se dispone de ellas en los datos compilados.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para alopecia mucinosa tiene un puntaje alto (0,9961), pero no cuenta con ensayos clínicos ni literatura (nivel L5). El vínculo mecanístico es plausible, pero no está verificado.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de la AEMPS (advertencias y contraindicaciones oficiales), pues su ausencia impide completar el cribado de seguridad.
- Completar los datos del mecanismo de acción desde DrugBank.
- Revisión de la literatura sobre corticosteroides tópicos en mucinosis folicular (series de casos, informes publicados).
- Evaluar la compatibilidad de la vía de administración (crema tópica) con la localización de las lesiones, por ejemplo, el cuero cabelludo.
- Si se desea priorizar otra indicación, la alopecia areata (nivel L4, evidencia solo indirecta) podría ser una pregunta de investigación más fundamentada.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Fluocinol Pak (fluocinonide) prescribing information, PureTek Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a9c88a41-3ff8-78f7-e053-2995a90adb8f) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de NOVOTER 0,5 MG/G CREMA | Sección con fuente añadida | [NOVOTER 0,5 MG/G CREMA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/54036/FT_54036.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

