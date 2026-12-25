---
layout: default
title: Diclofenac
parent: Solo predicción del modelo (L5)
nav_order: 247
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "Diclofenac"
predicted_indications: ["hypotrichosis simplex of the scalp", "acromesomelic dysplasia, Hunter-Thompson type", "pseudoachondroplasia", "brachyolmia", "brachyolmia-amelogenesis imperfecta syndrome", "congenital hypotrichosis milia", "myosclerosis", "diffuse alopecia areata", "juvenile idiopathic arthritis", "WHIM syndrome"]
description: "Diclofenac: nueva indicación predicha, Hipotricosis simple del cuero cabelludo (hypotrichosis simplex of the scalp) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: al menos 20"
---

# Diclofenac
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

## Diclofenac: Hipotricosis simple del cuero cabelludo (hypotrichosis simplex of the scalp)
{: .text-alpha }

## Resumen en Una Frase

Diclofenaco es un antiinflamatorio no esteroideo (AINE) utilizado originalmente para tratar enfermedades articulares como la artritis reumatoide y la artrosis, así como lesiones cutáneas como la queratosis actínica.
El modelo TxGNN predice que podría ser efectivo para **hipotricosis simple del cuero cabelludo**,
pero **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: es una predicción puramente computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Hipotricosis simple del cuero cabelludo (hypotrichosis simplex of the scalp) |
| Puntaje de Predicción TxGNN | 0.9969 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 14; revocadas o suspendidas: 6) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Diclofenac (traducción no oficial): «El diclofenaco tiene propiedades analgésicas, antiinflamatorias y antipiréticas. El mecanismo de acción del diclofenaco, al igual que el de otros AINE, no se comprende por completo, pero implica la inhibición de la ciclooxigenasa (COX-1 y COX-2).» Texto original en inglés: "Diclofenac has analgesic, anti-inflammatory, and antipyretic properties. The mechanism of action of diclofenac, like that of other NSAIDs, is not completely understood but involves inhibition of cyclooxygenase (COX-1 and COX-2)." ([DailyMed: Diclofenac Sodium Delayed Release (diclofenac sodium) prescribing information, Preferred Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bc99e6af-7050-4653-a681-5b252305a970), versión del 2026-09-24; consultado el 2026-11-19). Según lo conocido, el diclofenaco es un AINE que inhibe las ciclooxigenasas COX-1 y COX-2 y reduce la síntesis de prostaglandinas. Su eficacia en la inflamación y el dolor articular está bien establecida. Los datos farmacológicos compilados también lo asocian con otras dianas, como PPARγ, TRPM3, ASIC3 y el transportador de aminoácidos PAT1.

La relación entre la indicación original y la nueva es débil. La hipotricosis simple del cuero cabelludo es un trastorno folicular de origen genético y monogénico (por ejemplo, variantes en CDSN, APCDD1 o RPL21). Las vías de las prostaglandinas influyen en el ciclo del cabello, pero inhibir la COX no corregiría un defecto genético de este tipo.

Por tanto, el puntaje alto del modelo parece reflejar una relación en la red de conocimiento y no un fundamento terapéutico plausible. Se debe interpretar con mucha cautela.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

Los textos de indicación aprobada no están disponibles en los datos compilados.

<!-- review:begin es-lic-20261105-diclofenac-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Se muestran 5 de las 20 autorizaciones vigentes. Todas son de principio activo único y ninguna está cancelada. Los textos de indicación aprobada no están disponibles en los datos compilados." Eliminado: afirmaba que el medicamento no está autorizado o comercializado en España, o que sus autorizaciones están revocadas o suspendidas, lo que no coincide con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-diclofenac-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 74119 | DICLOFENACO KERN PHARMA 11,6 mg/g GEL | GEL | Kern Pharma S.L. | Comercializada |
| 62000 | DICLOFENACO PENSA 50 mg COMPRIMIDOS GASTRORRESISTENTES EFG | COMPRIMIDO | Towa Pharmaceutical S.A. | Comercializada |
| 62024 | VOLTAREN RETARD 75 mg COMPRIMIDOS DE LIBERACION MODIFICADA | COMPRIMIDO DE LIBERACIÓN MODIFICADA | Novartis Farmaceutica S.A. | Comercializada |
| 61866 | DICLOFENACO ALTER 50 mg COMPRIMIDOS GASTRORRESISTENTES EFG | COMPRIMIDO GASTRORRESISTENTE | Laboratorios Alter S.A. | Comercializada |
| 83900 | DICLOKERN FORTE 23,2 MG/G GEL | GEL | Kern Pharma S.L. | Comercializada |
| 86651 | OLFEN 11,6 MG/G GEL | GEL | Teva B.V. | Comercializada |
| 61812 | DICLOFENACO-LEPORI 1 MG/ML COLIRIO EN SOLUCIÓN | COLIRIO EN SOLUCIÓN | Angelini Pharma Espana S.L. | Comercializada |
| 78407 | VOLTADOL FORTE 23,2 MG/G GEL | GEL | Haleon Spain S.A. | Comercializada |
| 57203 | DOLOTREN 100 mg SUPOSITORIOS | SUPOSITORIO | Faes Farma S.A. | Comercializada |
| 85218 | CINFADOL SPRAY 39,2 MG/ML SOLUCIÓN PARA PULVERIZACIÓN CUTÁNEA | SOLUCIÓN PARA PULVERIZACIÓN CUTÁNEA | Laboratorios Cinfa S.A. | Comercializada |

Se muestran 10 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-diclofenac-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de VOLTADOL FORTE 23,2 MG/G GEL (número de registro 78407), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Alivio local del dolor y de la inflamación leves y ocasionales en adultos y adolescentes mayores de 14 años.

Fuente: [VOLTADOL FORTE 23,2 MG/G GEL — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/78407/FT_78407.html), sección 4.1 Indicaciones terapéuticas; número de registro 78407; ficha técnica actualizada: 2026-10-22; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-diclofenac-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones (según el grafo de conocimiento, no el prospecto):**
  - Cardiovasculares: hipertensión, insuficiencia cardíaca congestiva, infarto de miocardio, ictus y enfermedad cerebrovascular.
  - Hepáticas: insuficiencia hepática, hepatopatía y lesión hepática inducida por fármacos.
  - Digestivas: úlcera péptica activa y enfermedad inflamatoria intestinal.
  - Respiratorias: asma.
  - Otras: trastornos de la coagulación, anemia, hemoglobinopatías, diabetes y cetoacidosis diabética, enfermedad de la vesícula biliar, abuso o dependencia de sustancias y queratitis.
- **Dianas farmacológicas relevantes:** COX-1 y COX-2 (mecanismo principal), PPARγ, TRPM3, ASIC3 y PAT1. Estos datos describen la farmacología del fármaco y no son interacciones medicamentosas clínicas.

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para hipotricosis simple del cuero cabelludo tiene nivel de evidencia L5: no hay ensayos ni literatura, y no existe un vínculo mecanístico plausible entre la inhibición de la COX y un defecto genético folicular.

Entre las 10 principales predicciones, solo la **artritis idiopática juvenil** (puntaje 0.9925) cuenta con literatura de apoyo (nivel L3). Esa literatura consiste en estudios pediátricos pequeños y antiguos con diclofenaco, como un estudio abierto de 1983 y un cruzado de 1988, además de revisiones. En la práctica esto es una extensión del uso habitual de los AINE y no un reposicionamiento novedoso. Podría evaluarse como una línea de investigación independiente.

**Para avanzar se necesita:**
- Datos detallados del mecanismo de acción (MOA) y un análisis mecanístico que vincule la COX o las prostaglandinas con la biología del folículo piloso.
- Estudios preclínicos o revisión de literatura que respalden la hipótesis; actualmente no existen.
- Advertencias y contraindicaciones del prospecto de la AEMPS para completar la evaluación de seguridad.
- Si se prioriza una indicación alternativa (por ejemplo, artritis idiopática juvenil), una revisión sistemática de la evidencia pediátrica y un análisis de seguridad gastrointestinal, renal y hepática.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Se muestran 5 de las 20 autorizaciones vigentes. Todas son de principio activo único y ninguna está cancelada" | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Diclofenac Sodium Delayed Release (diclofenac sodium) prescribing information, Preferred Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bc99e6af-7050-4653-a681-5b252305a970) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de VOLTADOL FORTE 23,2 MG/G GEL | Sección con fuente añadida | [VOLTADOL FORTE 23,2 MG/G GEL — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/78407/FT_78407.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

