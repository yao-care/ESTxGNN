---
layout: default
title: Tivozanib
parent: Solo predicción del modelo (L5)
nav_order: 799
evidence_level: L5
indication_count: 10
last_modified_at: 2027-01-01
description: "Tivozanib: nueva indicación predicha, Carcinoma endocervical (nivel de evidencia L5). Indicación original: Carcinoma de células renales (carcinoma renal de células claras…"
monitor_inn: "TIVOZANIB"
predicted_indications: ["endocervical carcinoma", "uterine ligament adenocarcinoma", "adenoid cystic carcinoma of the cervix uteri", "uterine ligament serous adenocarcinoma", "signet ring cell variant cervical mucinous adenocarcinoma", "cervical adenosquamous carcinoma, glassy cell variant", "uterine ligament endometrioid adenocarcinoma", "uterine ligament mucinous adenocarcinoma", "intestinal variant cervical mucinous adenocarcinoma", "cervical mucinous adenocarcinoma, minimal deviation variant"]
---

# Tivozanib
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **10** 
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

## Tivozanib: De Carcinoma de Células Renales a Carcinoma Endocervical
{: .text-alpha }

## Resumen en Una Frase

Tivozanib es un inhibidor selectivo de la tirosina quinasa de los receptores VEGF (VEGFR-1/2/3), utilizado originalmente para el tratamiento del carcinoma de células renales avanzado.
El modelo TxGNN predice que podría ser efectivo para **Carcinoma Endocervical**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta predicción; se trata únicamente de una predicción computacional.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Carcinoma de células renales (carcinoma renal de células claras, adenocarcinoma de células renales) |
| Nueva Indicación Predicha | Carcinoma endocervical |
| Puntaje de Predicción TxGNN | 0.9981 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 4; autorizadas no comercializadas: 2) |
| Número de Autorizaciones | 4 (comercializadas: 2) |
| Decisión Recomendada | Hold |

---

## Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Tivozanib (traducción no oficial): «El tivozanib es un inhibidor de la tirosina cinasa. Los ensayos celulares de cinasas in vitro demostraron que el tivozanib inhibe la fosforilación del receptor del factor de crecimiento endotelial vascular (VEGFR)-1, VEGFR-2 y VEGFR-3, e inhibe otras cinasas, entre ellas c-kit y PDGFR β, a concentraciones clínicamente relevantes.» Texto original en inglés: "Tivozanib is a tyrosine kinase inhibitor. In vitro cellular kinase assays demonstrated that tivozanib inhibits phosphorylation of vascular endothelial growth factor receptor (VEGFR)-1, VEGFR-2 and VEGFR-3 and inhibits other kinases including c-kit and PDGFR β at clinically relevant concentrations." ([DailyMed: Fotivda (tivozanib) prescribing information, AVEO Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de77155c-ecf2-4f15-9758-21d271449d83), versión del 2026-11-11; consultado el 2026-11-19). Según la información farmacológica compilada, tivozanib inhibe con potencia similar los tres receptores de VEGF con actividad tirosina quinasa: VEGFR-1 (FLT1), VEGFR-2 (KDR) y VEGFR-3 (FLT4). Su eficacia en el carcinoma renal avanzado está establecida: fue aprobado por la EMA en 2017 y por la FDA en marzo de 2021.

El carcinoma renal y los carcinomas cervicales comparten una dependencia relevante de la angiogénesis mediada por VEGF. En cáncer cervical avanzado, otro fármaco antiangiogénico (bevacizumab) ha mostrado beneficio, lo que vuelve plausible, en teoría, la inhibición de la vía VEGFR.

Sin embargo, el puntaje alto de TxGNN (0.9981) proviene del modelo TxGNN (aprendizaje profundo), es solo una predicción y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica. No se recuperaron ensayos clínicos ni literatura que respalden el uso de tivozanib en esta indicación, y la similitud con la indicación original aún no ha sido evaluada.

Otras predicciones del modelo (todas con nivel L5 y sin evidencia) incluyen adenocarcinomas del ligamento uterino y variantes raras de adenocarcinoma cervical, con puntajes entre 0.9976 y 0.9980.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

---

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1171215001 | FOTIVDA 890 MICROGRAMOS CAPSULAS DURAS | CÁPSULA DURA | Recordati Netherlands B.V. | Comercializada |
| 1171215002 | FOTIVDA 1340 MICROGRAMOS CAPSULAS DURAS | CÁPSULA DURA | Recordati Netherlands B.V. | Comercializada |
| 91874 | TIVOZANIB DR. REDDYS 890 MICROGRAMOS CAPSULAS DURAS EFG | CÁPSULA DURA | Reddy Pharma Iberia S.A. | Autorizada, no comercializada |
| 91875 | TIVOZANIB DR. REDDYS 1340 MICROGRAMOS CAPSULAS DURAS EFG | CÁPSULA DURA | Reddy Pharma Iberia S.A. | Autorizada, no comercializada |

Se muestran las 4 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Las autorizaciones de la tabla pertenecen a Recordati Netherlands B.V.

<!-- review:begin es-lic-20261201s-tivozanib-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Ambas autorizaciones están vigentes y pertenecen a Recordati Netherlands B.V." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-tivozanib-1 -->

---

<!-- review:begin es-lsmpc-20261225-tivozanib-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de FOTIVDA 890 MICROGRAMOS CAPSULAS DURAS (número de registro 1171215001), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Fotivda está indicado para el tratamiento de primera línea de pacientes adultos con carcinoma de células renales (CCR) avanzado y para pacientes adultos que nunca hayan recibido inhibidores del VEGFR ni de la vía mTOR, tras la progresión de la enfermedad después de un tratamiento previo con terapia con citocinas para CCR avanzado.

Fuente: [FOTIVDA 890 MICROGRAMOS CAPSULAS DURAS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1171215001/FT_1171215001.html), sección 4.1 Indicaciones terapéuticas; número de registro 1171215001; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-tivozanib-1 -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Terapia dirigida (inhibidor de tirosina quinasa de VEGFR) |
| Riesgo de Mielosupresión | Consultar las advertencias y precauciones del prospecto |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Consultar las advertencias y precauciones del prospecto |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

---

## Consideraciones de Seguridad

**Interacciones Farmacológicas** (7 registros en total; los 4 con nivel de gravedad asignado son):
- **Mayor**: Fenobarbital y hierba de San Juan (hipérico). Requieren especial atención y, en general, deben evitarse o manejarse con precaución.
- **Moderada**: Riociguat y acetato de medroxiprogesterona.

Los otros 3 registros corresponden a las dianas farmacológicas de tivozanib (VEGFR-1, VEGFR-2 y VEGFR-3), no a interacciones con otros fármacos.

Para advertencias y contraindicaciones, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo (nivel L5), sin ensayos clínicos ni literatura que la respalden. Aunque la inhibición de VEGFR es mecanísticamente plausible en cáncer cervical, no hay datos específicos de tivozanib en esta enfermedad.

**Para avanzar se necesita:**
- Búsqueda más amplia de literatura y registros de ensayos (incluyendo estudios preclínicos en modelos de cáncer cervical)
- Datos detallados del mecanismo de acción y análisis de similitud con la indicación original
- Revisión del prospecto de la AEMPS para advertencias y contraindicaciones (actualmente un vacío de datos bloqueante para el cribado de seguridad)
- Evaluación de la viabilidad de ensayos dada la rareza de las histologías predichas
- Evaluación de la compatibilidad de vía de administración (actualmente pendiente)

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Fotivda (tivozanib) prescribing information, AVEO Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de77155c-ecf2-4f15-9758-21d271449d83) |
| 2026-12-01 | «ambas vigentes» → solo titular | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de FOTIVDA 890 MICROGRAMOS CAPSULAS DURAS | Sección con fuente añadida | [FOTIVDA 890 MICROGRAMOS CAPSULAS DURAS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1171215001/FT_1171215001.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

