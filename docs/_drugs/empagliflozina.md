---
layout: default
title: Empagliflozina
parent: Solo predicción del modelo (L5)
nav_order: 376
evidence_level: L5
indication_count: 3
drugbank_id: DB09038
monitor_inn: "Empagliflozin"
predicted_indications: ["focal stiff limb syndrome", "classic stiff person syndrome", "opsismodysplasia"]
last_modified_at: 2026-12-25
description: "Empagliflozina: nueva indicación predicha, síndrome de la extremidad rígida focal (focal stiff limb syndrome) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 16 (comercializadas: 2; autorizadas no comercializadas: 14)"
---

# Empagliflozina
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

## Empagliflozina: síndrome de la extremidad rígida focal (focal stiff limb syndrome)
{: .text-alpha }

## Resumen en Una Frase

Empagliflozina es un inhibidor del cotransportador sodio-glucosa tipo 2 (SGLT2) que reduce la reabsorción renal de glucosa y se comercializa actualmente en España.
El modelo TxGNN predice que podría ser efectivo para el **síndrome de la extremidad rígida focal (focal stiff limb syndrome)**,
pero **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; se trata solo de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | síndrome de la extremidad rígida focal (focal stiff limb syndrome) |
| Puntaje de Predicción TxGNN | 0.9906 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 16; autorizadas no comercializadas: 14) |
| Número de Autorizaciones | 16 (comercializadas: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Empagliflozina (traducción no oficial): «La empagliflozina es un inhibidor del SGLT2, el transportador predominante responsable de la reabsorción de la glucosa desde el filtrado glomerular de vuelta a la circulación. Al inhibir el SGLT2, la empagliflozina reduce la reabsorción renal de la glucosa filtrada y disminuye el umbral renal de glucosa, con lo que aumenta la excreción urinaria de glucosa.» Texto original en inglés: "Empagliflozin is an inhibitor of SGLT2, the predominant transporter responsible for reabsorption of glucose from the glomerular filtrate back into the circulation. By inhibiting SGLT2, empagliflozin reduces renal reabsorption of filtered glucose and lowers the renal threshold for glucose, and thereby increases urinary glucose excretion." ([DailyMed: Jardiance (empagliflozin) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5777b8a8-ada6-4950-8548-43a1de11f075), versión del 2026-12-01; consultado el 2026-12-21). Según la información conocida, empagliflozina actúa sobre SGLT2 en el túbulo proximal renal y reduce la reabsorción de glucosa.

**No se ha establecido un vínculo mecanístico directo con la nueva indicación.** El síndrome de la extremidad rígida focal es una variante localizada del espectro de la persona rígida. Se cree que implica una alteración de la inhibición GABAérgica y autoinmunidad, a menudo con anticuerpos anti-GAD65 o anti-anfifisina. Empagliflozina no tiene un efecto conocido sobre la señalización GABAérgica ni sobre el mecanismo autoinmune.

La única conexión plausible es indirecta: la diabetes autoinmune puede coexistir con este espectro de enfermedades. Sería una asociación por comorbilidad, no un mecanismo terapéutico. El puntaje de 0,9906 refleja únicamente la predicción del modelo, sin respaldo clínico ni bibliográfico.

Otras predicciones del modelo para este fármaco son el síndrome de la persona rígida clásico (0,9906) y la opsismodisplasia (0,9903). Ambas tienen el mismo nivel de evidencia (L5) y tampoco cuentan con vínculo mecanístico respaldado. El puntaje idéntico de las dos primeras sugiere que el modelo se guía por la proximidad entre enfermedades y no por la biología.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

El estado de mercado es **comercializado**. Hay 2 autorizaciones vigentes comercializadas (Jardiance) y 16 autorizaciones sin comercialización efectiva, en su mayoría genéricos (EFG). Se muestran las 5 principales:

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 114930014 | JARDIANCE 10 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Boehringer Ingelheim International Gmbh | Comercializada |
| 114930005 | JARDIANCE 25 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Boehringer Ingelheim International Gmbh | Comercializada |
| 89672 | GLUSOD 10 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Medochemie Limited | Autorizada, no comercializada |
| 89671 | GLUSOD 25 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Medochemie Limited | Autorizada, no comercializada |
| 91043 | EMPAGLIFLOZINA KERN PHARMA 25 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Kern Pharma S.L. | Autorizada, no comercializada |

Se muestran 5 de 16 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-empagliflozina-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de JARDIANCE 25 MG COMPRIMIDOS RECUBIERTOS CON PELICULA (número de registro 114930005), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Diabetes mellitus tipo 2
> Jardiance está indicado en adultos y niños a partir de 10 años de edad para el tratamiento de la diabetes mellitus tipo 2 no suficientemente controlada asociado a dieta y ejercicio

Fuente: [JARDIANCE 25 MG COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/114930005/FT_114930005.html), sección 4.1 Indicaciones terapéuticas; número de registro 114930005; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-empagliflozina-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

Como nota de precaución, los pacientes con espectro de persona rígida suelen presentar diabetes tipo 1 u otra enfermedad autoinmune. Los inhibidores de SGLT2 conllevan riesgo de cetoacidosis en la diabetes tipo 1, por lo que esta comorbilidad supone un problema de seguridad y no un argumento a favor del uso.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo (nivel L5), sin ensayos clínicos ni publicaciones y sin un vínculo mecanístico respaldado. Además, existe una posible preocupación de seguridad en la población con diabetes autoinmune asociada.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (MOA) de empagliflozina para analizar un posible vínculo con la inhibición GABAérgica o la autoinmunidad
- Estudios preclínicos o mecanísticos que evalúen el efecto en modelos de síndrome de la persona rígida
- Revisión de las advertencias y contraindicaciones del prospecto de la AEMPS
- Evaluación del riesgo de cetoacidosis en pacientes con diabetes autoinmune coexistente
- Al menos un estudio clínico o publicación que investigue directamente esta enfermedad antes de reconsiderar la decisión

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Jardiance (empagliflozin) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5777b8a8-ada6-4950-8548-43a1de11f075) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Jardiance (empagliflozin) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5777b8a8-ada6-4950-8548-43a1de11f075) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de JARDIANCE 25 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | Sección con fuente añadida | [JARDIANCE 25 MG COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/114930005/FT_114930005.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

