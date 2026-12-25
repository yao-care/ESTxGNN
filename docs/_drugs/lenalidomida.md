---
layout: default
title: Lenalidomida
parent: Evidencia alta (L1-L2)
nav_order: 610
evidence_level: L2
indication_count: 4
drugbank_id: DB00480
monitor_inn: "Lenalidomide"
predicted_indications: ["myeloid leukemia", "refractory cytopenia of childhood", "aregenerative anemia", "severe congenital hypochromic anemia with ringed sideroblasts"]
last_modified_at: 2026-12-25
description: "Lenalidomida: nueva indicación predicha, leucemia mieloide (myeloid leukemia) (nivel de evidencia L2). En España, autorizaciones de la AEMPS: al menos 20"
---

# Lenalidomida
{: .fs-9 }

Nivel de evidencia: **L2** | Indicaciones predichas: **4** 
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

## Lenalidomida: leucemia mieloide (myeloid leukemia)
{: .text-alpha }

## Resumen en Una Frase

Lenalidomida es un inmunomodulador que actúa sobre la ligasa E3 cereblón y que cuenta con múltiples autorizaciones en España.
El modelo TxGNN predice que podría ser efectivo para **leucemia mieloide (myeloid leukemia)**,
con **40 ensayos clínicos** registrados y **20 publicaciones** recuperadas; sin embargo, la mayoría de las publicaciones son revisiones sobre síndromes mielodisplásicos y no estudian directamente la leucemia mieloide.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | leucemia mieloide (myeloid leukemia) |
| Puntaje de Predicción TxGNN | 0.9949 |
| Nivel de Evidencia | L2 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 11; autorizadas no comercializadas: 3; revocadas o suspendidas: 6) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Proceed with Guardrails |

## ¿Por qué es Razonable esta Predicción?

Los datos compilados para este informe no incluyen un mecanismo de acción detallado como campo propio, pero la lenalidomida actúa modulando la ligasa E3 cereblón (CRBN). Esto provoca la degradación de IKZF1/IKZF3 y, en la enfermedad mieloide con del(5q), de CK1-alfa, lo que le da un efecto antileucémico e inmunomodulador directo plausible.

Además, la lenalidomida está bien establecida en el síndrome mielodisplásico (SMD) con del(5q), una neoplasia mieloide estrechamente relacionada con la leucemia mieloide. Un ensayo de Fase 3 aleatorizado y doble ciego (Fenaux et al., 2011) mostró su eficacia frente a placebo en SMD de riesgo bajo/intermedio-1 con del(5q), lo que respalda la plausibilidad biológica en el espectro mieloide.

Conviene ser prudente: el puntaje de 0,9949 es solo una predicción del modelo. Existen varios ensayos de Fase 2 completados en leucemia mieloide aguda (LMA), pero ningún ensayo de Fase 3 de lenalidomida en LMA ha sido completado según los datos compilados.

## Evidencia de Ensayos Clínicos

Se muestran los 10 ensayos más relevantes, de un total de 40 registrados.

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00546897](https://clinicaltrials.gov/study/NCT00546897) | Fase 2 | Completado | 48 | Lenalidomida en monoterapia en pacientes ≥60 años con LMA no tratada sin anomalías del cromosoma 5q; brazo único |
| [NCT01358734](https://clinicaltrials.gov/study/NCT01358734) | Fase 2 | Completado | 88 | Aleatorizado, abierto: régimen de lenalidomida, azacitidina secuencial + lenalidomida o azacitidina sola en LMA de nuevo diagnóstico en ≥65 años |
| [NCT00957385](https://clinicaltrials.gov/study/NCT00957385) | Fase 2 | Completado | 24 | Aleatorizado: mantenimiento con lenalidomida en LMA en remisión; muestra pequeña |
| [NCT01681537](https://clinicaltrials.gov/study/NCT01681537) | Fase 1 | Completado | 36 | Lenalidomida más mitoxantrona, etopósido y citarabina (MEC) en reinducción de LMA; datos de seguridad y viabilidad |
| [NCT01301820](https://clinicaltrials.gov/study/NCT01301820) | Fase 2 | Completado | 120 | Mantenimiento alternando lenalidomida y azacitidina en primera remisión completa en LMA de mal pronóstico en ≥60 años |
| [NCT03118466](https://clinicaltrials.gov/study/NCT03118466) | Fase 2 | Completado | 41 | MEC más lenalidomida en LMA recaída o refractaria |
| [NCT02538965](https://clinicaltrials.gov/study/NCT02538965) | Fase 2 | Completado | 17 | Lenalidomida en LMA pediátrica recaída o refractaria; brazo único |
| [NCT04490707](https://clinicaltrials.gov/study/NCT04490707) | Fase 3 | Desconocido | 60 | Azacitidina más lenalidomida como mantenimiento guiado por EMR en LMA de ancianos o no aptos; estado desconocido |
| [NCT00352365](https://clinicaltrials.gov/study/NCT00352365) | Fase 2 | Completado | 41 | Lenalidomida en LMA con del(5q) en ≥60 años que rechazan quimioterapia de inducción |
| [NCT02038153](https://clinicaltrials.gov/study/NCT02038153) | Fase 1/2 | Terminado | 3 | Mantenimiento tras trasplante autólogo en ancianos con LMA; solo 3 inscritos, sin información útil de eficacia |

## Evidencia de Literatura

Las publicaciones recuperadas son en su mayoría revisiones sobre síndromes mielodisplásicos y no aportan datos de eficacia específicos de leucemia mieloide.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [21753188](https://pubmed.ncbi.nlm.nih.gov/21753188/) | 2011 | ECA (Fase 3) | Blood | Lenalidomida frente a placebo en 205 pacientes con SMD de riesgo bajo/intermedio-1 con del(5q) dependientes de transfusión; más pacientes con independencia transfusional con lenalidomida |
| [37288607](https://pubmed.ncbi.nlm.nih.gov/37288607/) | 2023 | Revisión | Am J Hematol | Actualización de diagnóstico, estratificación de riesgo y manejo del SMD |
| [42400116](https://pubmed.ncbi.nlm.nih.gov/42400116/) | 2026 | Revisión | Am J Hematol | Actualización 2026 sobre SMD, con riesgo de transformación a LMA |
| [37874917](https://pubmed.ncbi.nlm.nih.gov/37874917/) | 2023 | Revisión | Blood | Toma de decisiones clínicas y tratamiento del SMD |
| [41348013](https://pubmed.ncbi.nlm.nih.gov/41348013/) | 2025 | Revisión | Hematology ASH Educ Program | Novedades en SMD de riesgo bajo/intermedio |
| [24656536](https://pubmed.ncbi.nlm.nih.gov/24656536/) | 2014 | Revisión | Lancet | Síndromes mielodisplásicos, con progresión a leucemia mieloide aguda en un tercio de los pacientes |
| [34771553](https://pubmed.ncbi.nlm.nih.gov/34771553/) | 2021 | Revisión | Cancers | Papel de TP53 en síndromes mielodisplásicos |
| [21918440](https://pubmed.ncbi.nlm.nih.gov/21918440/) | 2011 | Revisión | Curr Opin Oncol | Neoplasias mieloides relacionadas con el tratamiento |
| [34864823](https://pubmed.ncbi.nlm.nih.gov/34864823/) | 2021 | Revisión | Blood Cancer J | Terapias de diferenciación en neoplasias mieloides más allá de la citotoxicidad |
| [29795386](https://pubmed.ncbi.nlm.nih.gov/29795386/) | 2018 | Revisión | Blood Cancer J | Algoritmo de tratamiento actual del SMD |

## Información de Mercado en España

Lenalidomida está comercializada en España como medicamentos genéricos de principio activo único (cápsulas duras). La lista de autorizaciones puede ser parcial, ya que existen al menos 20 registros.

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1181316004 | LENALIDOMIDA ACCORD 5 MG CAPSULAS DURAS EFG | CÁPSULA DURA | Accord Healthcare S.L.U. | Comercializada |
| 87788 | LENALIDOMIDA TECNIGEN 10 MG CAPSULAS DURAS EFG | CÁPSULA DURA | Tecnimede España Industria Farmaceutica S.A. | Comercializada |
| 86240 | LENALIDOMIDA SUN 20 MG CAPSULAS DURAS EFG | CÁPSULA DURA | Sun Pharmaceutical Industries (Europe) B.V. | Comercializada |
| 86075 | LENALIDOMIDA GRINDEKS 5 MG CAPSULAS DURAS EFG | CÁPSULA DURA | Grindeks As | Comercializada |
| 83624 | LENALIDOMIDA SANDOZ 25 MG CAPSULAS DURAS EFG | CÁPSULA DURA | Sandoz Farmaceutica S.A. | Comercializada |
| 1181316010 | LENALIDOMIDA ACCORD 20 MG CAPSULAS DURAS EFG | CÁPSULA DURA | Accord Healthcare S.L.U. | Comercializada |
| 84072 | LENALIDOMIDA TEVA 20 MG CAPSULAS DURAS EFG | CÁPSULA DURA | Teva B.V. | Comercializada |
| 1201490018 | LENALIDOMIDA MYLAN 25 mg CAPSULAS DURAS EFG | CÁPSULA DURA | Mylan Ireland Limited | Comercializada |
| 1201519003 | LENALIDOMIDA KRKA 5 MG CÁPSULAS DURAS EFG | CÁPSULA DURA | Krka D.D. Novo Mesto | Comercializada |
| 86329 | LENALIDOMIDA AUROVITAS 25 MG CAPSULAS DURAS EFG | CÁPSULA DURA | Eugia Pharma (Malta) Limited | Comercializada |

Se muestran 10 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-lenalidomida-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de LENALIDOMIDA SANDOZ 25 MG CAPSULAS DURAS EFG (número de registro 83624), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Mieloma múltiple
> Lenalidomida en monoterapia está indicado en el tratamiento de mantenimiento de pacientes adultos con mieloma múltiple de nuevo diagnóstico que se han sometido a un trasplante autólogo de células madre.

Fuente: [LENALIDOMIDA SANDOZ 25 MG CAPSULAS DURAS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/83624/FT_83624.html), sección 4.1 Indicaciones terapéuticas; número de registro 83624; ficha técnica actualizada: 2026-12-10; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-lenalidomida-1 -->

## Citotoxicidad

Lenalidomida se utiliza como fármaco antineoplásico. Los datos compilados no incluyen información de toxicidad específica.

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Inmunomodulador / terapia dirigida (modulador de cereblón); no es un citotóxico convencional |
| Riesgo de Mielosupresión | Alto: en la literatura recuperada se describen citopenias asociadas a lenalidomida en SMD con del(5q) |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Hemograma completo con diferencial (neutrófilos y plaquetas), función hepática y renal |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Existen numerosos ensayos de Fase 2 completados con lenalidomida directamente en leucemia mieloide aguda, junto con un mecanismo plausible y la eficacia demostrada en SMD con del(5q). Sin embargo, no hay evidencia de Fase 3 completada en LMA, la mayoría de los ensayos son de brazo único o de pequeño tamaño y la literatura recuperada es mayormente indirecta.

**Para avanzar se necesita:**
- Datos de eficacia comparativos (ensayos aleatorizados de mayor tamaño) específicos de leucemia mieloide
- Revisión de las advertencias y contraindicaciones del prospecto de la AEMPS, actualmente no disponibles en los datos compilados
- Datos detallados del mecanismo de acción desde fuentes complementarias
- Plan de monitoreo hematológico estricto (mielosupresión) y definición de la población diana (edad, citogenética, del(5q))

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de LENALIDOMIDA SANDOZ 25 MG CAPSULAS DURAS EFG | Sección con fuente añadida | [LENALIDOMIDA SANDOZ 25 MG CAPSULAS DURAS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/83624/FT_83624.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

