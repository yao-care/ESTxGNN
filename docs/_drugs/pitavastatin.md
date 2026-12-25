---
layout: default
title: Pitavastatin
parent: Solo predicción del modelo (L5)
nav_order: 645
evidence_level: L5
indication_count: 4
monitor_inn: "pitavastatin"
predicted_indications: ["cholesterol-ester transfer protein deficiency", "HIV infectious disease", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "feline acquired immunodeficiency syndrome"]
last_modified_at: 2026-12-25
description: "Pitavastatin: nueva indicación predicha, Deficiencia de la proteína de transferencia de ésteres de colesterol (cholesterol-ester transfer protein deficiency) (nivel de evidencia L5). Indicación origi…"
---

# Pitavastatin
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

## Pitavastatin: Deficiencia de la proteína de transferencia de ésteres de colesterol (cholesterol-ester transfer protein deficiency)
{: .text-alpha }

## Resumen en Una Frase

Pitavastatina es una estatina que, según la relación registrada en el grafo de conocimiento, se asocia con la hiperlipidemia familiar combinada.
El modelo TxGNN predice que podría ser efectiva para la **deficiencia de la proteína de transferencia de ésteres de colesterol (CETP)**,
pero **no hay ensayos clínicos ni publicaciones** que respalden actualmente esta dirección, por lo que es solo una predicción computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Deficiencia de la proteína de transferencia de ésteres de colesterol (cholesterol-ester transfer protein deficiency) |
| Puntaje de Predicción TxGNN | 0.9998 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 13; autorizadas no comercializadas: 4; revocadas o suspendidas: 3) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Pitavastatin (traducción no oficial): «La pitavastatina es un inhibidor de la 3-hidroxi-3-metilglutaril-coenzima A (HMG-CoA) reductasa, la enzima que cataliza la conversión de HMG-CoA en mevalonato, un paso limitante de la velocidad en la vía biosintética del colesterol. En consecuencia, se acelera la expresión de los receptores de LDL, seguida de la captación de LDL desde la sangre hacia el hígado, y a continuación disminuye el CT plasmático.» Texto original en inglés: "Pitavastatin is an inhibitor of 3-hydroxy-3-methylglutaryl-coenzyme A (HMG-CoA) reductase, the enzyme that catalyzes the conversion of HMG-CoA to mevalonate, a rate-limiting step in the biosynthetic pathway for cholesterol. As a result, the expression of LDL-receptors followed by the uptake of LDL from blood to liver is accelerated and then the plasma TC decreases." ([DailyMed: Livalo (pitavastatin calcium) prescribing information, Kowa Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=44dcbf97-99ec-427c-ba50-207e0069d6d2), versión del 2026-03-31; consultado el 2026-11-19). Según la información conocida, la pitavastatina pertenece a la clase de las estatinas (inhibidores de la HMG-CoA reductasa), que reducen el colesterol LDL.

La deficiencia de CETP es un trastorno del metabolismo de las lipoproteínas, típicamente con colesterol HDL elevado. El puntaje tan alto del modelo probablemente refleja que ambas condiciones comparten la vía del metabolismo lipídico en la red de conocimiento.

Sin embargo, la deficiencia de CETP normalmente no es una condición que requiera tratamiento para reducir el LDL, por lo que la justificación clínica es débil. No hay estudios que respalden la hipótesis, y debe considerarse una señal computacional sin confirmación.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

La lista de autorizaciones puede ser parcial. Los registros no incluyen texto de indicación aprobada. El estado actual de cada autorización figura en la tabla siguiente:

<!-- review:begin es-lic-20261201p-pitavastatin-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "A continuación se muestran 5 autorizaciones vigentes:" Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201p-pitavastatin-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 84894 | PITAVASTATINA ALTER 1 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Alter S.A. | Comercializada |
| 84955 | PITAVASTATINA KERN PHARMA 4 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Kern Pharma S.L. | Comercializada |
| 85211 | PITAVASTATINA NORMON 1 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Normon S.A. | Comercializada |
| 84951 | PITAVASTATINA PENSA 2 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Towa Pharmaceutical S.A. | Comercializada |
| 85142 | PITAVASTATINA TEVA-RATIOPHARM 2 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Teva Pharma S.L.U. | Comercializada |
| 84944 | PITAVASTATINA SANDOZ 4 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Sandoz Farmaceutica S.A. | Comercializada |
| 85143 | PITAVASTATINA TEVA-RATIOPHARM 4 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Teva Pharma S.L.U. | Comercializada |
| 84948 | PITAVASTATINA STADA 2 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorio Stada S.L. | Comercializada |
| 84952 | PITAVASTATINA PENSA 4 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Towa Pharmaceutical S.A. | Comercializada |
| 84949 | PITAVASTATINA STADA 4 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorio Stada S.L. | Comercializada |

Se muestran 10 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-pitavastatin-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de PITAVASTATINA PENSA 4 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG (número de registro 84952), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Este medicamento está indicado para reducir los niveles altos de colesterol total (CT) y de colesterol LDL (C-LDL), en adultos, adolescentes y niños a partir de 6 años con hipercolesterolemia primaria, incluidas hipercolesterolemia familiar heterocigótica y dislipidemia mixta (combinada), cuando la respuesta a la dieta y a otros tratamientos no farmacológicos sean inadecuados.

Fuente: [PITAVASTATINA PENSA 4 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/84952/FT_84952.html), sección 4.1 Indicaciones terapéuticas; número de registro 84952; ficha técnica actualizada: 2026-12-18; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-pitavastatin-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones y condiciones de riesgo (relaciones registradas en el grafo de conocimiento, no texto del prospecto)**: enfermedad hepática, enfermedad de la vesícula biliar, hipotiroidismo (incluidos mixedema e hipotiroidismo congénito), miopatía y enfermedades musculares, parálisis periódica familiar, rabdomiólisis, función renal alterada, trastornos hipotensivos, fascitis nodular y lesiones.
- **Interacciones farmacológicas**: se registraron 86 interacciones y se dispone del detalle de 20.
  - **Mayor**: eritromicina.
  - **Moderadas (entre otras)**: rosuvastatina, simvastatina, cobicistat, eltrombopag, cloroquina, hidroxicloroquina, metronidazol, naltrexona, eluxadolina, disulfiram y etanol.
  - **Menores**: warfarina y dicumarol.

Para las advertencias del prospecto, consultar el prospecto oficial.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción tiene un puntaje muy alto, pero no está respaldada por ningún ensayo ni publicación sobre esta enfermedad (nivel L5). Además, la deficiencia de CETP normalmente no requiere tratamiento hipolipemiante.

**Para avanzar se necesita:**
- Estudios preclínicos o clínicos que evalúen directamente la pitavastatina en la deficiencia de CETP.
- Una justificación clínica de la necesidad terapéutica (beneficio esperado en una condición con HDL elevado).
- Datos del mecanismo de acción y de las advertencias y contraindicaciones del prospecto.

**Nota:** entre las otras predicciones del modelo, la relacionada con el VIH sí tiene evidencia sólida (ensayo REPRIEVE, publicado en NEJM 2023). Esa evidencia se refiere a la prevención de enfermedad cardiovascular en personas con VIH, no al tratamiento de la infección, y no respalda la indicación evaluada en este informe.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Livalo (pitavastatin calcium) prescribing information, Kowa Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=44dcbf97-99ec-427c-ba50-207e0069d6d2) |
| 2026-12-01 | «se muestran 5 autorizaciones vigentes» → estado en la tabla | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de PITAVASTATINA PENSA 4 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | Sección con fuente añadida | [PITAVASTATINA PENSA 4 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/84952/FT_84952.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

