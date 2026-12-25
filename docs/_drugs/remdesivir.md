---
layout: default
title: Remdesivir
parent: Solo predicción del modelo (L5)
nav_order: 691
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
description: "Remdesivir: nueva indicación predicha, Neoplasia endocrina múltiple (nivel de evidencia L5). Indicación original: No disponible en los datos compilados (los textos de indicación de la…"
monitor_inn: "REMDESIVIR"
predicted_indications: ["multiple endocrine neoplasia", "HIV infectious disease", "feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "homozygous familial hypercholesterolemia"]
---

# Remdesivir
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **6** 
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

## Remdesivir: De Indicación Original No Especificada a Neoplasia Endocrina Múltiple
{: .text-alpha }

## Resumen en Una Frase

Remdesivir es un análogo de nucleótido (profármaco) que consta en los datos de CIMA (AEMPS) como Veklury, en formulación para perfusión intravenosa; los datos compilados no incluyen el texto de su indicación aprobada.
El modelo TxGNN predice que podría ser efectivo para **neoplasia endocrina múltiple** (puntaje de 0.9950), pero **no hay ensayos clínicos ni publicaciones** que respalden esta dirección.
Se trata de una predicción puramente computacional, sin vínculo mecanístico identificable, y probablemente sea un artefacto del modelo.

<!-- review:begin es-lic-20261201s-remdesivir-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Remdesivir es un análogo de nucleótido (profármaco) comercializado en España como Veklury, en formulación para perfusión intravenosa; los datos compilados no incluyen el texto de su indicación aprobada." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-remdesivir-1 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los datos compilados (los textos de indicación de las autorizaciones están vacíos) |
| Nueva Indicación Predicha | Neoplasia endocrina múltiple |
| Puntaje de Predicción TxGNN | 0.9950 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 2; revocadas o suspendidas: 1) |
| Número de Autorizaciones | 2 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Remdesivir (traducción no oficial): «El remdesivir es un fármaco antiviral con actividad contra el coronavirus 2 del síndrome respiratorio agudo grave (SARS-CoV-2). […] El remdesivir es un inhibidor de la ARN polimerasa dependiente de ARN (RdRp) del SARS-CoV-2, que es esencial para la replicación viral. El remdesivir es un profármaco nucleotídico de adenosina que se distribuye en las células, donde se metaboliza a un intermediario nucleósido monofosfato por acción de la carboxilesterasa 1 o la catepsina A, o ambas, según el tipo celular.» Texto original en inglés: "Remdesivir is an antiviral drug with activity against severe acute respiratory syndrome coronavirus 2 (SARS-CoV-2). […] Remdesivir is an inhibitor of the SARS-CoV-2 RNA-dependent RNA polymerase (RdRp), which is essential for viral replication. Remdesivir is an adenosine nucleotide prodrug that distributes into cells where it is metabolized to a nucleoside monophosphate intermediate by carboxyesterase 1 and/or cathepsin A, depending upon the cell type." ([DailyMed: Veklury (remdesivir) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c0978fa8-53ff-4ca2-82a7-567fd3e958ca), versión del 2026-07-29; consultado el 2026-11-19). Según la información conocida, remdesivir es un profármaco análogo de nucleótido que inhibe la ARN polimerasa dependiente de ARN (RdRp) viral, y su uso establecido es antiviral.

La neoplasia endocrina múltiple es un síndrome tumoral hereditario (por ejemplo, mutaciones en MEN1 o RET) sin etiología viral ni diana viral. No se identifica ningún vínculo mecanístico entre la inhibición de la polimerasa viral y esta enfermedad.

El puntaje elevado (0.9950) proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica; no hay ensayos ni literatura de apoyo. Debe interpretarse con mucha cautela, ya que probablemente sea un artefacto del modelo.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1201459002 | VEKLURY 100 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Gilead Sciences Ireland Unlimited Company | Comercializada |
| 1201459001 | VEKLURY 100 MG CONCENTRADO PARA SOLUCION PARA PERFUSION | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Gilead Sciences Ireland Unlimited Company | Revocada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Ambas autorizaciones corresponden a Gilead Sciences Ireland Unlimited Company y son de componente único; 1201459001 (VEKLURY 100 MG concentrado para solución para perfusión) está revocada.

<!-- review:begin es-lic-20261124-remdesivir-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Ambas autorizaciones corresponden a Gilead Sciences Ireland Unlimited Company, son de componente único y están vigentes." Corregido: según CIMA (AEMPS), la autorización 1201459001 (VEKLURY 100 MG concentrado para solución para perfusión) figura como revocada. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261124-remdesivir-1 -->

<!-- review:begin es-lsmpc-20261225-remdesivir-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de VEKLURY 100 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION (número de registro 1201459002), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Veklury está indicado para el tratamiento de la enfermedad por coronavirus 2019 (COVID-19) en:
> - pacientes adultos y pediátricos (de al menos 4 semanas de edad y que pesen al menos 3 kg) con neumonía que requieren oxígeno suplementario (oxígeno de alto o bajo flujo u otra ventilación no invasiva al inicio del tratamiento)
> - pacientes adultos y pediátricos (que pesen al menos 40 kg) que no requieren oxígeno suplementario y que presentan un riesgo más alto de evolucionar a COVID-19 grave (ver sección 5.1).

Fuente: [VEKLURY 100 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1201459002/FT_1201459002.html), sección 4.1 Indicaciones terapéuticas; número de registro 1201459002; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-remdesivir-1 -->

## Consideraciones de Seguridad

**Interacciones Farmacológicas**: la consulta de interacciones se completó y devolvió 100 interacciones registradas. Las primeras 20 mostradas son todas de nivel moderado, entre ellas: acarbosa, doxiciclina, pioglitazona, anfotericina B (y su complejo lipídico), bupropión, mesalazina, balsalazida, ácido quenodesoxicólico, claritromicina, minociclina, oxandrolona, oximetolona, tetraciclina, vancomicina, kanamicina, naltrexona, levofloxacino, neomicina y olsalazina.

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para neoplasia endocrina múltiple es de nivel L5: no hay ensayos, ni literatura, ni vínculo mecanístico plausible, por lo que el puntaje alto de TxGNN no basta para avanzar.

**Para avanzar se necesita:**
- Datos de advertencias y contraindicaciones del prospecto de AEMPS (descargar y analizar el PDF), indispensables antes de cualquier evaluación de seguridad
- Texto de la indicación aprobada de las autorizaciones españolas
- Datos del mecanismo de acción desde DrugBank
- Estudios preclínicos que justifiquen una hipótesis biológica para esta enfermedad
- Valorar si otras predicciones del modelo (por ejemplo, VIH) tienen mejor sustento, aunque la evidencia actual tampoco demuestra eficacia de remdesivir en esa indicación (nivel L4)

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Veklury (remdesivir) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c0978fa8-53ff-4ca2-82a7-567fd3e958ca) |
| 2026-11-24 | «ambas vigentes» → 1201459001 revocada | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-01 | «comercializado como Veklury» → consta en CIMA | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de VEKLURY 100 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION | Sección con fuente añadida | [VEKLURY 100 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1201459002/FT_1201459002.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

