---
layout: default
title: Warfarin
parent: Solo predicción del modelo (L5)
nav_order: 861
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
monitor_inn: "warfarin"
predicted_indications: ["heparin cofactor 2 deficiency", "factor 5 excess with spontaneous thrombosis", "antithrombin deficiency type 2", "thrombophilia", "rheumatoid arthritis", "breast fibrocystic disease", "benign mammary dysplasia"]
description: "Warfarin: nueva indicación predicha, Deficiencia de cofactor 2 de la heparina (heparin cofactor 2 deficiency) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 4 (comercializadas: 4)"
---

# Warfarin
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **7** 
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

## Warfarin: Deficiencia de cofactor 2 de la heparina (heparin cofactor 2 deficiency)
{: .text-alpha }

## Resumen en Una Frase

Warfarina es un anticoagulante oral antagonista de la vitamina K, originalmente utilizado para el tratamiento de la embolia pulmonar, la enfermedad trombótica y la embolia intracraneal.
El modelo TxGNN predice que podría ser efectivo para **deficiencia de cofactor 2 de la heparina**, aunque hasta ahora solo existen **0 ensayos clínicos** y **3 publicaciones** (todas informes de casos) que respaldan esta dirección.
Entre las indicaciones predichas, la mejor respaldada es la **trombofilia** (1 ensayo de Fase 3 y numerosas revisiones), que se comenta en las secciones siguientes.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Deficiencia de cofactor 2 de la heparina (heparin cofactor 2 deficiency) |
| Puntaje de Predicción TxGNN | 0.9987 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 4 de 4) |
| Número de Autorizaciones | 4 (comercializadas: 4) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Warfarin (traducción no oficial): «La warfarina actúa inhibiendo la síntesis de los factores de la coagulación dependientes de la vitamina K, que incluyen los factores II, VII, IX y X, y las proteínas anticoagulantes C y S. La vitamina K es un cofactor esencial para la síntesis posribosómica de los factores de la coagulación dependientes de la vitamina K. La vitamina K promueve la biosíntesis de residuos de ácido γ-carboxiglutámico en las proteínas, que son esenciales para la actividad biológica.» Texto original en inglés: "Warfarin acts by inhibiting the synthesis of vitamin K-dependent clotting factors, which include Factors II, VII, IX, and X, and the anticoagulant proteins C and S. Vitamin K is an essential cofactor for the post ribosomal synthesis of the vitamin K-dependent clotting factors. Vitamin K promotes the biosynthesis of γ-carboxyglutamic acid residues in the proteins that are essential for biological activity." ([DailyMed: Jantoven (warfarin sodium) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=19a69a72-ac5d-45d5-a94d-a5aaecbe4730), versión del 2026-10-28; consultado el 2026-11-19). Según la información conocida, la warfarina inhibe la síntesis de los factores de coagulación dependientes de la vitamina K (II, VII, IX y X), y su eficacia en la prevención y el tratamiento de la enfermedad tromboembólica está bien establecida.

La deficiencia de cofactor 2 de la heparina es una trombofilia hereditaria en la que se reduce la inhibición de la trombina. Reducir la síntesis de factores procoagulantes es biológicamente plausible como profilaxis secundaria a largo plazo. Se trata de una extensión de los usos trombóticos ya aprobados y no de un mecanismo nuevo, y el puntaje elevado del modelo probablemente refleja esa proximidad.

La evidencia directa, sin embargo, se limita a informes de casos antiguos y aislados, por lo que no permite establecer eficacia ni seguridad en esta población concreta.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para la deficiencia de cofactor 2 de la heparina.

Como referencia, para la cuarta indicación predicha (trombofilia) existe un ensayo relevante:

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00895505](https://clinicaltrials.gov/study/NCT00895505) | Fase 3 | Desconocido | 300 | Estrategia guiada por dímero D para decidir la duración de la profilaxis secundaria del tromboembolismo venoso tras una trombosis venosa profunda no provocada; apoyo indirecto |

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [2214444](https://pubmed.ncbi.nlm.nih.gov/2214444/) | 1990 | Reporte de caso | Kyobu geka | Trombosis del ventrículo derecho en una paciente de 14 años con deficiencia familiar de cofactor II de la heparina; se extirpó quirúrgicamente un trombo |
| [2033902](https://pubmed.ncbi.nlm.nih.gov/2033902/) | 1991 | Reporte de caso | Nihon Kyobu Shikkan Gakkai zasshi | Mujer de 48 años con deficiencia congénita y embolias pulmonares recurrentes; recibió warfarina durante 7 años y luego heparina a dosis baja |
| [11570053](https://pubmed.ncbi.nlm.nih.gov/11570053/) | 2001 | Reporte de caso (familiar) | Journal of UOEH | Familia con trombosis múltiple, una niña tratada con warfarina que presentó una nueva trombosis a los 7 años |

Estas publicaciones describen casos clínicos y no permiten concluir eficacia. Para otras indicaciones predichas, la literatura más relevante incluye una revisión de la ISTH sobre anticoagulantes orales directos en trombofilia grave (PMID 39233011, 2024).

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 63063 | ALDOCUMAR 3 mg COMPRIMIDOS | COMPRIMIDO | Laboratorio Aldo Union S.L. | Comercializada |
| 63064 | ALDOCUMAR 5 mg COMPRIMIDOS | COMPRIMIDO | Laboratorio Aldo Union S.L. | Comercializada |
| 32864 | ALDOCUMAR 10 mg COMPRIMIDOS | COMPRIMIDO | Laboratorio Aldo Union S.L. | Comercializada |
| 63062 | ALDOCUMAR 1 mg COMPRIMIDOS | COMPRIMIDO | Laboratorio Aldo Union S.L. | Comercializada |

Se muestran las 4 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Las autorizaciones de la tabla son de Laboratorio Aldo Unión S.L. y de monofármaco.

<!-- review:begin es-lic-20261201s-warfarin-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Las cuatro autorizaciones son de Laboratorio Aldo Unión S.L., monofármaco y vigentes." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-warfarin-1 -->

<!-- review:begin es-lsmpc-20261225-warfarin-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ALDOCUMAR 5 mg COMPRIMIDOS (número de registro 63064), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> ALDOCUMAR está indicado en la profilaxis y/o tratamiento de trombosis venosas, y en el embolismo pulmonar. Profilaxis y/o tratamiento de las complicaciones tromboembólicas asociadas con fibrilación auricular y/o sustitución de válvulas cardíacas.

Fuente: [ALDOCUMAR 5 mg COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/63064/FT_63064.html), sección 4.1 Indicaciones terapéuticas; número de registro 63064; ficha técnica actualizada: 2023-01-26; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-warfarin-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento** (no proceden del texto del prospecto): hipertensión, insuficiencia hepática y enfermedad hepática, colestasis, enfermedad de la vesícula biliar, insuficiencia cardíaca congestiva, hipotiroidismo, síndrome nefrótico, insuficiencia renal, trastornos de la coagulación sanguínea, anemia (incluida la macrocítica), hiperlipidemia, trastornos psicóticos y mentales, abuso de sustancias, enfermedades del tejido conectivo, óseas y del cartílago, y enfermedad diarreica crónica.
- **Interacciones farmacológicas**: se registraron 865 interacciones. Entre las principales:
  - **Mayores**: ácido acetilsalicílico y metronidazol.
  - **Moderadas**: ranitidina, rabeprazol, doxiciclina, hidrocortisona, metformina, amoxicilina, bupropión, aprepitant, mesalazina, triamcinolona, dexametasona, betametasona, budesonida y ácido quenodesoxicólico, entre otras.
  - **Menores**: acarbosa, albiglutida y ácido ascórbico.
- **Señales adicionales de la literatura**: necrosis cutánea inducida por warfarina (frecuente en deficiencias de proteína C/S), teratogenicidad en el embarazo y mayor riesgo hemorrágico con danazol.

Para advertencias y contraindicaciones del texto oficial, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción es mecanísticamente plausible, pero la evidencia directa se reduce a tres informes de casos antiguos, sin ensayos clínicos (nivel L4). Además, la advertencias y contraindicaciones del prospecto no están disponibles, lo que impide una evaluación de seguridad completa.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de la AEMPS (advertencias, contraindicaciones e indicaciones aprobadas).
- Completar los datos del mecanismo de acción desde DrugBank.
- Revisar sistemáticamente la literatura sobre warfarina en deficiencias de antitrombina y cofactor II de la heparina, incluyendo estudios observacionales.
- Evaluar poblaciones específicas: embarazo, síndrome antifosfolípido y comparación con anticoagulantes orales directos.
- Considerar otras predicciones: la **trombofilia** (L1 según la clasificación automática, aunque el único ensayo de Fase 3 tiene estado desconocido y apoya el escenario solo indirectamente) merece evaluación propia. Las predicciones para artritis reumatoide, enfermedad fibroquística de la mama y displasia mamaria benigna carecen de vínculo terapéutico, pues la evidencia recuperada corresponde a interacciones farmacológicas, y no deben considerarse respaldadas.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Jantoven (warfarin sodium) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=19a69a72-ac5d-45d5-a94d-a5aaecbe4730) |
| 2026-12-01 | «las cuatro vigentes» → sin estado | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ALDOCUMAR 5 mg COMPRIMIDOS | Sección con fuente añadida | [ALDOCUMAR 5 mg COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/63064/FT_63064.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

