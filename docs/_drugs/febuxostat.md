---
layout: default
title: Febuxostat
parent: Evidencia moderada (L3-L4)
nav_order: 326
evidence_level: L4
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "FEBUXOSTAT"
predicted_indications: ["hypouricemia, renal", "hypoxanthine guanine phosphoribosyltransferase partial deficiency", "Lesch-Nyhan syndrome"]
description: "Febuxostat: nueva indicación predicha, Hipouricemia renal (hypouricemia, renal) (nivel de evidencia L4). En España, autorizaciones de la AEMPS: al menos 20"
---

# Febuxostat
{: .fs-9 }

Nivel de evidencia: **L4** | Indicaciones predichas: **3** 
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

## Febuxostat: Hipouricemia renal (hypouricemia, renal)
{: .text-alpha }

## Resumen en Una Frase

Febuxostat es un inhibidor selectivo no purínico de la xantina oxidasa, originalmente utilizado para el tratamiento de la hiperuricemia.
El modelo TxGNN predice que podría ser efectivo para **hipouricemia renal**,
con **1 ensayo clínico** (de relevancia baja) y **2 publicaciones** que actualmente respaldan esta dirección de forma muy indirecta.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Hipouricemia renal (hypouricemia, renal) |
| Puntaje de Predicción TxGNN | 0.9999 |
| Nivel de Evidencia | L4 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 7; autorizadas no comercializadas: 2; revocadas o suspendidas: 11) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Febuxostat (traducción no oficial): «ULORIC, un inhibidor de la xantina oxidasa, logra su efecto terapéutico al disminuir el ácido úrico sérico. No se espera que ULORIC inhiba otras enzimas implicadas en la síntesis y el metabolismo de las purinas y las pirimidinas a concentraciones terapéuticas.» Texto original en inglés: "ULORIC, a xanthine oxidase inhibitor, achieves its therapeutic effect by decreasing serum uric acid. ULORIC is not expected to inhibit other enzymes involved in purine and pyrimidine synthesis and metabolism at therapeutic concentrations." ([DailyMed: Uloric (febuxostat) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=54de10ef-fe5f-4930-b91d-6bbb04c664bd), versión del 2025-12-24; consultado el 2026-11-19). Según el conocimiento general, febuxostat es un inhibidor selectivo no purínico de la xantina oxidasa que reduce el ácido úrico sérico, y su eficacia en hiperuricemia y gota está bien establecida.

Sin embargo, **la predicción es mecanísticamente cuestionable**. La hipouricemia renal es una condición de urato sérico ya bajo, causada por una reabsorción renal defectuosa de urato (pérdida de función de URAT1/SLC22A12 o GLUT9/SLC2A9). Reducir aún más el urato no corrige el defecto de fondo. Es probable que la puntuación del modelo se deba a la proximidad en la red a genes del metabolismo del urato y no a una razón terapéutica.

El único vínculo en la literatura es un reporte de un futbolista de 16 años con hipouricemia renal familiar y lesión renal aguda recurrente inducida por ejercicio, donde se planteó el uso de inhibidores de la xantina oxidorreductasa como prevención. Se trata de un uso indirecto y preventivo, no de un tratamiento de la hipouricemia en sí.

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT04398251](https://clinicaltrials.gov/study/NCT04398251) | Fase 4 | Desconocido | 100 | Estudio prospectivo controlado sobre el efecto del control del ácido úrico en la recurrencia de cálculos y la función renal en pacientes con litiasis e hiperuricemia. Relevancia baja: probablemente no estudia hipouricemia renal, por lo que no constituye evidencia directa. |

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [31650389](https://pubmed.ncbi.nlm.nih.gov/31650389/) | 2020 | Revisión | Clinical Rheumatology | Actualización sobre hipouricemia (urato sérico < 2 mg/dL) y su etiología, dirigida a reumatólogos. |
| [36754409](https://pubmed.ncbi.nlm.nih.gov/36754409/) | 2023 | Reporte de caso | Internal Medicine | Futbolista de 16 años con hipouricemia renal familiar (mutaciones en URAT1) y lesión renal aguda recurrente por ejercicio; se plantea el uso de inhibidores no purínicos de la xantina oxidorreductasa como profilaxis. |

*Nota: la base de datos clasifica el segundo artículo como revisión, pero por su contenido descrito corresponde a un reporte de caso.*

## Información de Mercado en España

El texto de indicación aprobada no está disponible en los datos compilados.

<!-- review:begin es-lic-20261105-febuxostat-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Se listan 5 de las 20 autorizaciones vigentes (todas monofármaco, ninguna cancelada). El texto de indicación aprobada no está disponible en los datos compilados." Eliminado: afirmaba que el medicamento no está autorizado o comercializado en España, o que sus autorizaciones están revocadas o suspendidas, lo que no coincide con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-febuxostat-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 08447014IP | ADENURIC 80 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Menarini International Operations Luxembourg S.A. | Comercializada |
| 08447003IP1 | ADENURIC 120 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Menarini International Operations Luxembourg S.A. | Comercializada |
| 83255 | FEBUXOSTAT TEVA-RATIOPHARM 120 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Teva B.V. | Comercializada |
| 84140 | GOTARIC 80 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Especialidades Farmaceuticas Centrum S.A. | Comercializada |
| 82898 | FEBUXOSTAT STADA 120 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorio Stada S.L. | Comercializada |
| 88926 | FEBUXOSTAT PHARMA COMBIX 80 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Combix S.L.U. | Comercializada |
| 83625 | FEBUXOSTAT CINFA 120 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Cinfa S.A. | Comercializada |
| 88925 | FEBUXOSTAT PHARMA COMBIX 120 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Combix S.L.U. | Autorizada, no comercializada |
| 1181347002 | FEBUXOSTAT KRKA 80 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Krka D.D. Novo Mesto | Autorizada, no comercializada |
| 83214 | FEBUXOSTAT KERN PHARMA 120 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Kern Pharma S.L. | Revocada |

Se muestran 10 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-febuxostat-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de GOTARIC 80 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG (número de registro 84140), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento de la hiperuricemia crónica en situaciones en las que ya se ha producido depósito de urato (incluyendo los antecedentes o la presencia de tofos y/o artritis gotosa).
> Este producto está indicado en adultos.

Fuente: [GOTARIC 80 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/84140/FT_84140.html), sección 4.1 Indicaciones terapéuticas; número de registro 84140; ficha técnica actualizada: 2026-06-12; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-febuxostat-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones relacionadas en el grafo de conocimiento** (no provienen del prospecto): ictus, trastorno cerebrovascular, infarto cerebral, infarto de miocardio, trombosis coronaria y hemoglobinopatía.
- **Interacciones farmacológicas** (22 registradas en total; se resumen las principales):
  - **Mayores**: mercaptopurina, azatioprina, leflunomida, teriflunomida.
  - **Moderadas**: teofilina, aminofilina, dyphylline, oxtrifilina, metotrexato, tioguanina, clofarabina, epirrubicina, trabectedina, brentuximab vedotina, asparaginasa, pegaspargasa, naltrexona, interferón beta-1a/1b y peginterferón beta-1a.
- No se dispone de advertencias ni contraindicaciones del prospecto; consultar el prospecto para esa información.
- Riesgo teórico adicional en las indicaciones alternativas: acumulación de xantina e hipoxantina con riesgo de nefropatía o litiasis por xantina.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción principal (hipouricemia renal) carece de racionalidad mecanística, ya que reducir más el urato es contraproducente, y la única evidencia es un ensayo de relevancia baja y literatura indirecta (nivel L4). El modelo no respalda un avance por ahora.

**Para avanzar se necesita:**
- Obtener las advertencias y contraindicaciones del prospecto de la AEMPS (brecha de seguridad que bloquea el cribado de seguridad).
- Completar los datos del mecanismo de acción desde DrugBank.
- Considerar como líneas alternativas con mejor racionalidad el déficit parcial de HPRT y el síndrome de Lesch-Nyhan (control sintomático de la hiperuricemia, nivel L4, solo reportes de casos), evaluando el riesgo de nefropatía por xantina.
- Confirmar si febuxostat se usó realmente en los casos publicados y cuáles fueron los resultados.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Se listan 5 de las 20 autorizaciones vigentes (todas monofármaco, ninguna cancelada)" | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Uloric (febuxostat) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=54de10ef-fe5f-4930-b91d-6bbb04c664bd) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de GOTARIC 80 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | Sección con fuente añadida | [GOTARIC 80 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/84140/FT_84140.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

