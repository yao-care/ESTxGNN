---
layout: default
title: Clarithromycin
parent: Solo predicción del modelo (L5)
nav_order: 187
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
description: "Clarithromycin: nueva indicación predicha, hiperamilasemia (nivel de evidencia L5). Indicación original: Infecciones bacterianas (otitis media infecciosa…"
monitor_inn: "Clarithromycin"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "punctate epithelial keratoconjunctivitis", "blood group incompatibility"]
---

# Clarithromycin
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

## Claritromicina: De Otitis Media Infecciosa a hiperamilasemia
{: .text-alpha }

## Resumen en Una Frase

Claritromicina es un antibiótico macrólido, utilizado originalmente para tratar infecciones bacterianas como la otitis media infecciosa, las infecciones estreptocócicas y estafilocócicas, la neumonía y la sinusitis maxilar.
El modelo TxGNN predice que podría ser efectivo para **hiperamilasemia**,
pero solo hay **0 ensayos clínicos** y **1 publicación** (un reporte de caso), por lo que la evidencia es muy limitada.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Infecciones bacterianas (otitis media infecciosa, infecciones estreptocócicas y estafilocócicas, neumonía, sinusitis maxilar) |
| Nueva Indicación Predicha | Hiperamilasemia |
| Puntaje de Predicción TxGNN | 0.9935 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 7; autorizadas no comercializadas: 4; revocadas o suspendidas: 9) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

Nota: los textos de indicación aprobada de las autorizaciones de la AEMPS están vacíos en los datos compilados. Por ello, la indicación original procede de las indicaciones registradas en el grafo de conocimiento utilizado por el modelo.

---

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Clarithromycin (traducción no oficial): «La claritromicina es un fármaco antimicrobiano macrólido. […] La claritromicina ejerce su acción antibacteriana al unirse a la subunidad ribosómica 50S de las bacterias sensibles, lo que da lugar a la inhibición de la síntesis de proteínas.» Texto original en inglés: "Clarithromycin is a macrolide antimicrobial drug. […] Clarithromycin exerts its antibacterial action by binding to the 50S ribosomal subunit of susceptible bacteria resulting in inhibition of protein synthesis." ([DailyMed: clarithromycin prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ba216276-b0bd-420a-9e0d-090bdfcc2460), versión del 2026-11-12; consultado el 2026-11-19). Según la información conocida, claritromicina es un antibiótico de la clase de los macrólidos, su eficacia en infecciones respiratorias y otras infecciones bacterianas está establecida, pero los datos compilados no permiten sustentar un mecanismo que la vincule con la hiperamilasemia.

La única publicación disponible (PMID 15228140, 2004) es un reporte de caso de infección pulmonar por *Mycobacterium abscessus* acompañada de macroamilasemia primaria. En ese contexto, la claritromicina probablemente se empleó por su acción antimicrobiana, no como tratamiento de la hiperamilasemia. La coincidencia entre ambas condiciones en un mismo paciente no demuestra un efecto terapéutico.

Por tanto, el alto puntaje del modelo no está respaldado por una justificación biológica en los datos disponibles. Esta predicción debe considerarse una hipótesis sin sustento mecanístico, y es posible que sea un artefacto del modelo TxGNN (aprendizaje profundo).

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [15228140](https://pubmed.ncbi.nlm.nih.gov/15228140/) | 2004 | Reporte de caso | Nihon Kokyuki Gakkai Zasshi | Paciente de 76 años con infección pulmonar por *M. abscessus* y macroamilasemia primaria concomitante. No demuestra un efecto de la claritromicina sobre la hiperamilasemia. |

---

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 64591 | CLARITROMICINA KERN PHARMA 250 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Kern Pharma S.L. | Comercializada |
| 64825 | CLARITROMICINA NORMON 500 mg COMPRIMIDOS RECUBIERTOS EFG | COMPRIMIDO RECUBIERTO | Laboratorios Normon S.A. | Comercializada |
| 81714 | CLARITROMICINA KRKA 500 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Krka D.D. Novo Mesto | Comercializada |
| 64606 | CLARITROMICINA ALTER 500 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO | Laboratorios Alter S.A. | Comercializada |
| 79006 | CLARITROMICINA AUROVITAS 500 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Aurovitas Spain, S.A.U. | Comercializada |
| 64638 | CLARITROMICINA VIR 500 mg comprimidos recubiertos EFG | COMPRIMIDO RECUBIERTO | Industria Quimica Y Farmaceutica Vir S.A. | Comercializada |
| 67639 | CLARITROMICINA CINFA 500 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Cinfa S.A. | Comercializada |
| 90077 | CLARITROMICINA BROWN & BURK 250 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Brown & Burk Ir Limited | Autorizada, no comercializada |
| 64670 | CLARITROMICINA FARMALIDER 250 MG COMPRIMIDOS RECUBIERTOS CON PELÍCULA EFG | COMPRIMIDO RECUBIERTO | Farmalider S.A. | Autorizada, no comercializada |
| 64671 | CLARITROMICINA FARMALIDER 500 MG COMPRIMIDOS RECUBIERTOS CON PELÍCULA EFG | COMPRIMIDO RECUBIERTO | Farmalider S.A. | Autorizada, no comercializada |

Se muestran 10 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

---

<!-- review:begin es-lsmpc-20261225-clarithromycin-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de CLARITROMICINA KRKA 500 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG (número de registro 81714), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Claritromicina Krka está indicada en el tratamiento de las siguientes infecciones bacterianas en adultos y adolescentes de 12 años de edad y mayores, cuando estén causadas por microorganismos sensibles a la claritromicina (ver secciones 4.4 y 5.1):
> - Faringitis bacteriana.
> - Neumonía adquirida en la comunidad de leve a moderada.
> - Sinusitis bacteriana aguda (adecuadamente diagnosticada).
> - Reagudización de bronquitis crónica.
> - Infecciones de la piel y tejidos blandos de gravedad leve a moderada.
> - Erradicación de Helicobacter pylori en pacientes adultos, con ulceras asociadas a Helicobacter pylori, en combinación con un régimen terapéutico antibacteriano adecuado y un medicamento para la curación de úlceras (ver sección 4.2).

Fuente: [CLARITROMICINA KRKA 500 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/81714/FT_81714.html), sección 4.1 Indicaciones terapéuticas; número de registro 81714; ficha técnica actualizada: 2026-03-03; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-clarithromycin-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento** (no proceden del prospecto): síndrome de QT largo, torsades de pointes, taquicardia ventricular (incluida la polimórfica catecolaminérgica), insuficiencia hepática, enfermedad hepática, colestasis, porfiria, enfermedad renal, enfermedad de la vesícula biliar, osteoporosis, fractura ósea, colitis por *Clostridium difficile*, enterocolitis necrotizante perinatal, miastenia gravis y mononucleosis infecciosa.
- **Interacciones farmacológicas**: se identificaron 100 interacciones en total; entre las mostradas destacan las de nivel **mayor** con abemaciclib, fentanilo y acalabrutinib. Entre las de nivel moderado figuran paclitaxel, tramadol, nifedipino, ethinylestradiol, hidrocortisona, adenosina, afatinib, famotidina, formoterol, acarbosa, abiraterona, flunisolida, trastuzumab emtansina y abametapir (tópico). Las de nivel menor incluyen dolutegravir, zidovudina y loratadina.

<!-- review:begin es-lic-20261105-clarithromycin-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Se muestran 5 de las 20 autorizaciones vigentes (todas de medicamentos de un solo principio activo; ninguna cancelada)." Eliminado: afirmaba que el medicamento no está autorizado o comercializado en España, o que sus autorizaciones están revocadas o suspendidas, lo que no coincide con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-clarithromycin-1 -->

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa casi exclusivamente en el puntaje del modelo; la única publicación es un reporte de caso sin evidencia de efecto terapéutico, y no hay ensayos clínicos ni mecanismo plausible. Además, la claritromicina presenta riesgos relevantes (prolongación del QT e interacciones mayores).

**Para avanzar se necesita:**
- Datos del mecanismo de acción de la claritromicina y una hipótesis biológica que la relacione con la hiperamilasemia
- Revisión del prospecto de la AEMPS para advertencias y contraindicaciones oficiales
- Estudios clínicos o series de casos que evalúen directamente el efecto de claritromicina sobre la amilasa
- Evaluación de otras predicciones de mayor plausibilidad, como la queratoconjuntivitis epitelial punteada (nivel L4, vínculo antiinflamatorio indirecto de los macrólidos, a verificar en el estudio PMID 38472959)

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Se muestran 5 de las 20 autorizaciones vigentes (todas de medicamentos de un solo principio activo; ninguna cancelada)" | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: clarithromycin prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ba216276-b0bd-420a-9e0d-090bdfcc2460) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de CLARITROMICINA KRKA 500 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | Sección con fuente añadida | [CLARITROMICINA KRKA 500 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/81714/FT_81714.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

