---
layout: default
title: Metformin
parent: Solo predicción del modelo (L5)
nav_order: 510
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
monitor_inn: "Metformin"
predicted_indications: ["classic stiff person syndrome", "focal stiff limb syndrome", "opsismodysplasia", "thiamine-responsive dysfunction syndrome", "drug-induced localized lipodystrophy"]
description: "Metformin: nueva indicación predicha, Classic stiff person syndrome (nivel de evidencia L5). En España, autorizaciones de la AEMPS: al menos 20"
---

# Metformin
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **5** 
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

## Metformin: Classic stiff person syndrome
{: .text-alpha }

## Resumen en Una Frase

Metformina es un antidiabético oral utilizado originalmente para el tratamiento de la diabetes mellitus tipo 2.
El modelo TxGNN predice que podría ser efectivo para el **síndrome de la persona rígida clásico**,
pero actualmente **no hay ensayos clínicos ni publicaciones** en los datos compilados que respalden esta dirección; se trata únicamente de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Classic stiff person syndrome |
| Puntaje de Predicción TxGNN | 0.9945 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 8; autorizadas no comercializadas: 6; revocadas o suspendidas: 6) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Metformin (traducción no oficial): «La metformina es un antihiperglucemiante que mejora la tolerancia a la glucosa en pacientes con diabetes mellitus de tipo 2 y reduce tanto la glucosa plasmática basal como la posprandial. La metformina disminuye la producción hepática de glucosa, disminuye la absorción intestinal de glucosa y mejora la sensibilidad a la insulina al aumentar la captación y la utilización periféricas de glucosa.» Texto original en inglés: "Metformin is an antihyperglycemic agent which improves glucose tolerance in patients with type 2 diabetes mellitus, lowering both basal and postprandial plasma glucose. Metformin decreases hepatic glucose production, decreases intestinal absorption of glucose, and improves insulin sensitivity by increasing peripheral glucose uptake and utilization." ([DailyMed: Metformin Hydrochloride Er (metformin hydrochloride) prescribing information, Leading Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3dca884d-ec44-496f-9eeb-31fd8fa3f574), versión del 2026-09-21; consultado el 2026-11-19). Según la información conocida, metformina es un fármaco de uso consolidado en la diabetes tipo 2, y su eficacia en esa indicación está comprobada, pero no existe un vínculo mecanístico claro con la nueva indicación.

El síndrome de la persona rígida es un trastorno neurológico autoinmune, típicamente asociado a anticuerpos anti-GAD65, que afecta a la neurotransmisión GABAérgica. La activación de AMPK y los posibles efectos inmunomoduladores de metformina solo constituyen una conexión especulativa.

El puntaje elevado (0.994) es únicamente una predicción del modelo.

## Otras Indicaciones Predichas

Todas con nivel de evidencia L5 y recomendación Hold, sin ensayos clínicos ni literatura:

| Enfermedad | Puntaje TxGNN | Comentario |
|---|---|---|
| Opsismodisplasia | 0.9940 | Displasia esquelética por mutaciones de INPPL1; posible conexión a nivel de vía PI3K/AKT, puramente hipotética |
| Síndrome de disfunción sensible a tiamina | 0.9940 | Posible vínculo especulativo con transportadores de tiamina; se trata con suplementos de tiamina |
| Lipodistrofia localizada inducida por fármacos | 0.9906 | Racional metabólico plausible pero indirecto; el mecanismo local difiere de la resistencia sistémica a la insulina |

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

El texto de indicación aprobada no figura en los datos compilados.

<!-- review:begin es-lic-20261105-metformin-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Se muestran 5 de las 20 autorizaciones vigentes (todas de formulación única; ninguna cancelada). El texto de indicación aprobada no figura en los datos compilados." Eliminado: afirmaba que el medicamento no está autorizado o comercializado en España, o que sus autorizaciones están revocadas o suspendidas, lo que no coincide con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-metformin-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 83866 | METFORMINA VIR 1000 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Industria Quimica Y Farmaceutica Vir S.A. | Comercializada |
| 71269 | METFORMINA SANDOZ 850 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Sandoz Farmaceutica S.A. | Comercializada |
| 83863 | METFORMINA KERN PHARMA 1000 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Kern Pharma S.L. | Comercializada |
| 74969 | METFORMINA AUROVITAS 850 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Aurovitas Spain, S.A.U. | Comercializada |
| 76579 | METFORMINA TARBIS 850 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Tarbis Farma S.L. | Comercializada |
| 83165 | METFORMINA ALMUS PHARMA 850 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Almus Farmaceutica S.A.U. | Comercializada |
| 88536 | METFORMINA PENSA 850 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Towa Pharmaceutical S.A. | Comercializada |
| 85976 | BROTMIN 1000 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Medochemie Iberia S.A. | Comercializada |
| 89159 | METFORMINA ADAIR 850 MG COMPRIMIDOS RECUBIERTOS CON PELÍCULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Galenicum Health S.L.U. | Autorizada, no comercializada |
| 85981 | METFORMINA PHARMCONSUL 1000 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Pharmconsul S.R.O. | Autorizada, no comercializada |

Se muestran 10 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-metformin-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de METFORMINA TARBIS 850 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG (número de registro 76579), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento de la diabetes mellitus tipo 2, especialmente en pacientes con sobrepeso, cuando la dieta prescrita y el ejercicio por si solos no sean suficientes para un control glucémico adecuado.
> - En adultos, Metformina Tarbis puede utilizarse en monoterapia o en combinación con otros antidiabéticos orales, o con insulina.

Fuente: [METFORMINA TARBIS 850 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/76579/FT_76579.html), sección 4.1 Indicaciones terapéuticas; número de registro 76579; ficha técnica actualizada: 2026-06-11; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-metformin-1 -->

## Consideraciones de Seguridad

- **Enfermedades asociadas a contraindicación (según el grafo de conocimiento, no el prospecto)**: insuficiencia hepática, enfermedad hepática, enfermedad renal, pancreatitis, enfermedad de la vesícula biliar, insuficiencia cardíaca congestiva, insuficiencia suprarrenal (adrenocortical), hipopituitarismo y deficiencias hormonales hipofisarias (incluido el síndrome de Sheehan), hipogonadismo hipogonadotrópico (incluido el síndrome de Kallmann), enfermedad del timo y piouréter.
- **Interacciones Farmacológicas**: se identificaron 100 interacciones; entre las mostradas destacan las de nivel **mayor** con **acetazolamida** y **etanol**. Hay además numerosas interacciones moderadas (por ejemplo, dolutegravir, abemaciclib, fenilefrina, ranitidina, formoterol, pseudoefedrina, ketorolaco, nifedipino, epinefrina, ibuprofeno, etinilestradiol, hidrocortisona, salbutamol, hidroclorotiazida y acetohexamida) y algunas menores (acarbosa y corticoides tópicos).

Las advertencias y contraindicaciones del prospecto no están disponibles; consultar el prospecto para la información de seguridad completa.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo (nivel L5), sin ensayos clínicos ni literatura, y sin un vínculo mecanístico claro entre metformina y el síndrome de la persona rígida.

**Para avanzar se necesita:**
- Datos del mecanismo de acción de metformina para evaluar el vínculo mecanístico
- Revisión de la literatura y búsqueda de ensayos clínicos o estudios preclínicos en síndrome de la persona rígida
- Obtención y análisis del prospecto de la AEMPS (advertencias y contraindicaciones) para el cribado de seguridad
- Evaluación de compatibilidad de vía de administración y de la población diana, considerando las contraindicaciones señaladas y las interacciones mayores

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Se muestran 5 de las 20 autorizaciones vigentes (todas de formulación única; ninguna cancelada)" | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Metformin Hydrochloride Er (metformin hydrochloride) prescribing information, Leading Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3dca884d-ec44-496f-9eeb-31fd8fa3f574) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de METFORMINA TARBIS 850 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | Sección con fuente añadida | [METFORMINA TARBIS 850 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/76579/FT_76579.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

