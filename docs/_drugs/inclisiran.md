---
layout: default
title: Inclisiran
parent: Solo predicción del modelo (L5)
nav_order: 412
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Inclisiran: nueva indicación predicha, Deficiencia de potasio (potassium deficiency disease) (nivel de evidencia L5). Indicación original: No disponible en los datos de las autorizaciones de la AEMPS"
monitor_inn: "inclisiran"
predicted_indications: ["potassium deficiency disease", "esophageal disease", "atypical coarctation of aorta", "migraine disorder", "non-syndromic esophageal malformation", "migraine with brainstem aura", "aortic malformation", "esophageal ulcer", "Raynaud disease"]
---

# Inclisiran
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **9** 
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

## Inclisirán: De Hipercolesterolemia a Deficiencia de Potasio (predicción del modelo)
{: .text-alpha }

## Resumen en Una Frase

Inclisirán es un ARN de interferencia pequeño (siRNA) dirigido contra PCSK9 que consta en los datos de CIMA (AEMPS) como LEQVIO. Los datos compilados para este report no incluyen el texto de la indicación autorizada, pero el fármaco se utiliza para reducir el colesterol LDL.
El modelo TxGNN predice que podría ser efectivo para **deficiencia de potasio**, con **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección. Se trata de una predicción puramente computacional.

<!-- review:begin es-lic-20261201s-inclisiran-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Inclisirán es un ARN de interferencia pequeño (siRNA) dirigido contra PCSK9 y comercializado en España como LEQVIO." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-inclisiran-1 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los datos de las autorizaciones de la AEMPS |
| Nueva Indicación Predicha | Deficiencia de potasio (potassium deficiency disease) |
| Puntaje de Predicción TxGNN | 0,9993 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 2; autorizadas no comercializadas: 1) |
| Número de Autorizaciones | 2 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Inclisiran (traducción no oficial): «El inclisirán es un ácido ribonucleico interferente pequeño (ARNip) bicatenario, conjugado en la cadena sentido con N-acetilgalactosamina (GalNAc) triantenaria para facilitar su captación por los hepatocitos. En los hepatocitos, el inclisirán utiliza el mecanismo de interferencia por ARN y dirige la degradación catalítica del ARNm de PCSK9.» Texto original en inglés: "Inclisiran is a double-stranded small interfering ribonucleic acid (siRNA), conjugated on the sense strand with triantennary N-Acetylgalactosamine (GalNAc) to facilitate uptake by hepatocytes. In hepatocytes, inclisiran utilizes the RNA interference mechanism and directs catalytic breakdown of mRNA for PCSK9." ([DailyMed: Leqvio (inclisiran) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6fc0afca-4513-4c35-b594-6544aee29a44), versión del 2026-08-19; consultado el 2026-11-19). Según la información conocida, inclisirán es un siRNA que silencia PCSK9 en el hígado, lo que aumenta la expresión de receptores de LDL hepáticos y reduce el colesterol LDL.

No se ha identificado un vínculo mecanístico plausible entre este mecanismo y la homeostasis del potasio. El puntaje elevado (0.9993) proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica. Por ello, esta predicción debe considerarse una hipótesis sin fundamento mecanístico actual, y no una indicación razonable para reposicionamiento.

Otras predicciones del modelo (todas con nivel L5 y recomendación Hold) incluyen enfermedad esofágica, coartación atípica de aorta, migraña y enfermedad de Raynaud. Ninguna cuenta con evidencia directa. En el caso de la malformación aórtica, aparecen dos ensayos de Fase 3 que, por su diseño, estudian hipercolesterolemia familiar pediátrica y no esa enfermedad.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para deficiencia de potasio.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1201494001 | LEQVIO 284 mg SOLUCION INYECTABLE EN JERINGA PRECARGADA | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Novartis Europharm Limited | Comercializada |
| 1201494001IP | LEQVIO 284 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Novartis Europharm Limited | Autorizada, no comercializada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Titular: Novartis Europharm Limited.

<!-- review:begin es-lsmpc-20261225-inclisiran-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de LEQVIO 284 mg SOLUCION INYECTABLE EN JERINGA PRECARGADA (número de registro 1201494001), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Leqvio está indicado en adultos con hipercolesterolemia primaria (heterocigótica familiar y no familiar) o dislipidemia mixta, como adyuvante de la dieta, y en pacientes pediátricos a partir de 12 años con hipercolesterolemia heterocigótica familiar (HFHe):
> - en combinación con una estatina o una estatina y otros tratamientos hipolipemiantes en pacientes que no consiguen alcanzar los objetivos de C-LDL con la dosis máxima tolerada de una estatina o,
> - sola o en combinación con otros tratamientos hipolipemiantes en pacientes que son intolerantes a las estatinas, o para aquellos para los que las estatinas están contraindicadas.

Fuente: [LEQVIO 284 mg SOLUCION INYECTABLE EN JERINGA PRECARGADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1201494001/FT_1201494001.html), sección 4.1 Indicaciones terapéuticas; número de registro 1201494001; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-inclisiran-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para deficiencia de potasio se basa solo en el modelo (L5), sin ensayos, sin literatura y sin vínculo mecanístico plausible con el silenciamiento de PCSK9. No hay base para avanzar.

**Para avanzar se necesita:**
- Datos del mecanismo de acción y una hipótesis biológica que conecte PCSK9 con la homeostasis del potasio
- Datos de seguridad del prospecto de la AEMPS (advertencias y contraindicaciones), actualmente sin disponer
- Texto de la indicación autorizada para establecer la relación con la indicación original
- Estudios preclínicos o series observacionales que respalden la hipótesis
- Verificar en el registro los dos ensayos de Fase 3 pediátricos asociados a malformación aórtica, que parecen coincidencias de ontología y no evidencia real

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Leqvio (inclisiran) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6fc0afca-4513-4c35-b594-6544aee29a44) |
| 2026-12-01 | «comercializado como LEQVIO» → consta en CIMA | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de LEQVIO 284 mg SOLUCION INYECTABLE EN JERINGA PRECARGADA | Sección con fuente añadida | [LEQVIO 284 mg SOLUCION INYECTABLE EN JERINGA PRECARGADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1201494001/FT_1201494001.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

