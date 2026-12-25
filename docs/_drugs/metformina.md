---
layout: default
title: Metformina
parent: Solo predicción del modelo (L5)
nav_order: 682
evidence_level: L5
indication_count: 5
drugbank_id: DB00331
monitor_inn: "Metformin"
predicted_indications: ["classic stiff person syndrome", "focal stiff limb syndrome", "opsismodysplasia", "thiamine-responsive dysfunction syndrome", "drug-induced localized lipodystrophy"]
last_modified_at: 2026-12-25
description: "Metformina: nueva indicación predicha, Síndrome de la persona rígida clásico (classic stiff person syndrome) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: al menos 20"
---

# Metformina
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

## Metformina: Síndrome de la persona rígida clásico (classic stiff person syndrome)
{: .text-alpha }

## Resumen en Una Frase

Metformina es un fármaco de la clase de las biguanidas, con múltiples autorizaciones en España en forma de comprimidos recubiertos con película.
El modelo TxGNN predice que podría ser efectivo para el **síndrome de la persona rígida clásico (classic stiff person syndrome)**, pero **no hay ensayos clínicos ni publicaciones** en los datos compilados para este informe que respalden esta dirección.
La predicción se basa únicamente en el puntaje del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Síndrome de la persona rígida clásico (classic stiff person syndrome) |
| Puntaje de Predicción TxGNN | 0.9945 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 8; autorizadas no comercializadas: 6; revocadas o suspendidas: 6) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Metformina (traducción no oficial): «La metformina es un antihiperglucemiante que mejora la tolerancia a la glucosa en pacientes con diabetes mellitus de tipo 2 y reduce tanto la glucosa plasmática basal como la posprandial. La metformina disminuye la producción hepática de glucosa, disminuye la absorción intestinal de glucosa y mejora la sensibilidad a la insulina al aumentar la captación y la utilización periféricas de glucosa.» Texto original en inglés: "Metformin is an antihyperglycemic agent which improves glucose tolerance in patients with type 2 diabetes mellitus, lowering both basal and postprandial plasma glucose. Metformin decreases hepatic glucose production, decreases intestinal absorption of glucose, and improves insulin sensitivity by increasing peripheral glucose uptake and utilization." ([DailyMed: Metformin Hydrochloride Extended Release (metformin hydrochloride) prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=14f3091c-f243-4364-b433-727c7d4ef8d5), versión del 2026-07-07; consultado el 2026-12-21). Según la información conocida, la metformina activa la proteína quinasa activada por AMP (AMPK) y tiene efectos antiinflamatorios y de modulación metabólica.

El síndrome de la persona rígida es un trastorno autoinmune asociado a anticuerpos anti-GAD65 y a una señalización GABAérgica alterada. Existe un vínculo conocido entre la autoinmunidad frente a GAD65 y la diabetes tipo 1, lo que podría explicar la cercanía del fármaco con esta enfermedad en el modelo.

Estas conexiones son especulativas y no cuentan con evidencia directa. El puntaje alto podría reflejar proximidad en la red de relaciones a través de la autoinmunidad ligada a la diabetes, y no un mecanismo terapéutico real.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

Los datos de autorización compilados son una lista parcial (se registran al menos 20 autorizaciones). Del listado, 8 autorizaciones están vigentes, 6 canceladas y 6 sin comercialización. Principales autorizaciones:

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

<!-- review:begin es-lsmpc-20261225-metformina-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de METFORMINA TARBIS 850 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG (número de registro 76579), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento de la diabetes mellitus tipo 2, especialmente en pacientes con sobrepeso, cuando la dieta prescrita y el ejercicio por si solos no sean suficientes para un control glucémico adecuado.
> - En adultos, Metformina Tarbis puede utilizarse en monoterapia o en combinación con otros antidiabéticos orales, o con insulina.

Fuente: [METFORMINA TARBIS 850 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/76579/FT_76579.html), sección 4.1 Indicaciones terapéuticas; número de registro 76579; ficha técnica actualizada: 2026-06-11; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-metformina-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

Como aspecto a vigilar, la metformina puede reducir la absorción de vitamina B12; esto es relevante en cuadros con componente megaloblástico, aunque no guarda relación directa con la indicación principal predicha.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La única base de la predicción es un puntaje alto del modelo TxGNN (0,9945), sin ensayos clínicos ni literatura que estudien directamente esta enfermedad. El nivel de evidencia es L5.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (consulta a DrugBank)
- Advertencias y contraindicaciones del prospecto de AEMPS (descarga y análisis del PDF)
- Estudios preclínicos que validen un efecto de la metformina sobre la señalización GABAérgica o la autoinmunidad anti-GAD65
- Revisión sistemática de la literatura sobre metformina y síndrome de la persona rígida
- Evaluación de la compatibilidad de vía de administración y de la similitud con la indicación original

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Metformin Hydrochloride Extended Release (metformin hydrochloride) prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=14f3091c-f243-4364-b433-727c7d4ef8d5) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Metformin Hydrochloride Extended Release (metformin hydrochloride) prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=14f3091c-f243-4364-b433-727c7d4ef8d5) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de METFORMINA TARBIS 850 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | Sección con fuente añadida | [METFORMINA TARBIS 850 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/76579/FT_76579.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

