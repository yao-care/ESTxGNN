---
layout: default
title: Folic Acid
parent: Solo predicción del modelo (L5)
nav_order: 354
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
description: "Folic Acid: nueva indicación predicha, Enfermedad metabólica de la biotina (nivel de evidencia L5). Indicación original: Deficiencia de vitaminas / anemia por deficiencia de ácido fólico (se…"
monitor_inn: "Folic acid"
predicted_indications: ["biotin metabolic disease"]
---

# Folic Acid
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **1** 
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

## Ácido fólico: De Deficiencia de Vitaminas a Enfermedad Metabólica de la Biotina
{: .text-alpha }

## Resumen en Una Frase

El ácido fólico es una vitamina del grupo B utilizada originalmente para tratar deficiencias vitamínicas y anemias carenciales (como la anemia por deficiencia de ácido fólico).
El modelo TxGNN predice que podría ser efectivo para la **enfermedad metabólica de la biotina**,
pero no hay **ningún ensayo clínico** y solo existen **19 publicaciones** de carácter general (mayoritariamente revisiones), por lo que la evidencia es únicamente predictiva.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Deficiencia de vitaminas / anemia por deficiencia de ácido fólico (según la base de conocimiento del modelo; los textos de indicación de las autorizaciones españolas no están disponibles) |
| Nueva Indicación Predicha | Enfermedad metabólica de la biotina |
| Puntaje de Predicción TxGNN | 0.9949 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 5 de 8; autorizadas no comercializadas: 1; revocadas o suspendidas: 2) |
| Número de Autorizaciones | 8 (comercializadas: 5) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Folic Acid (traducción no oficial): «El ácido fólico actúa sobre la médula ósea megaloblástica para producir una médula normoblástica. En el ser humano, se requiere una fuente exógena de folato para la síntesis de nucleoproteínas y el mantenimiento de la eritropoyesis normal. El ácido fólico es el precursor del ácido tetrahidrofólico, que participa como cofactor en las reacciones de transformilación en la biosíntesis de las purinas y los timidilatos de los ácidos nucleicos.» Texto original en inglés: "Folic acid acts on megaloblastic bone marrow to produce a normoblastic marrow. In man, an exogenous source of folate is required for nucleoprotein synthesis and the maintenance of normal erythropoiesis. Folic acid is the precursor of tetrahydrofolic acid, which is involved as a cofactor for transformylation reactions in the biosynthesis of purines and thymidylates of nucleic acids." ([DailyMed: Quiofic (folic acid) prescribing information, Solubiomix, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b868b314-591d-458b-be82-2bcd0b73cce1), versión del 2026-10-05; consultado el 2026-11-19). Según la información conocida, el ácido fólico es una vitamina hidrosoluble del grupo B que actúa como cofactor en el metabolismo de un carbono (síntesis de nucleótidos y metionina), y su eficacia en las anemias carenciales y deficiencias vitamínicas está bien establecida.

La biotina es también una vitamina hidrosoluble del grupo B, cofactor de las carboxilasas. Ambas vitaminas comparten cercanía en la red de conocimiento (rutas de metabolismo de un carbono y carboxilación), lo que explica el puntaje alto del modelo. Además, la literatura menciona interacciones metabólicas entre vitaminas del grupo B (por ejemplo, la relación entre B12, folato y biotina).

Sin embargo, esta predicción debe interpretarse con cautela: el ácido fólico no sustituye la función de la biotina. Las deficiencias de carboxilasas dependientes de biotina, de biotinidasa o de holocarboxilasa sintetasa se tratan con biotina, no con folato. Lo más probable es que la predicción refleje similitud de clase (vitaminas del grupo B) y no un mecanismo terapéutico específico. La ausencia de datos de mecanismo de acción limita aún más la validación.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Las publicaciones disponibles son principalmente revisiones generales sobre vitaminas; ninguna evalúa directamente el ácido fólico como tratamiento de enfermedades metabólicas de la biotina.

<!-- review:begin es-lic-20261105-folic_acid-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Existen 7 autorizaciones vigentes en total (todas de monofármaco); aquí se muestran las 5 principales." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-folic_acid-1 -->

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [39828265](https://pubmed.ncbi.nlm.nih.gov/39828265/) | 2025 | Metaanálisis (revisión paraguas) | Asia Pac J Clin Nutr | Síntesis de metaanálisis sobre vitaminas hidrosolubles y control glucémico en diabetes tipo 2; resultados previos inconsistentes |
| [23622402](https://pubmed.ncbi.nlm.nih.gov/23622402/) | 2013 | Revisión | Handb Clin Neurol | Trastornos sensibles a vitaminas (cobalamina, folato, biotina, B1 y E); errores innatos del metabolismo vitamínico |
| [38203763](https://pubmed.ncbi.nlm.nih.gov/38203763/) | 2024 | Revisión | Int J Mol Sci | Deficiencia de B12 y sistema nervioso; menciona el papel de la B12 con biotina y folato en reacciones bioquímicas |
| [37123774](https://pubmed.ncbi.nlm.nih.gov/37123774/) | 2023 | Revisión | Cureus | Relación entre vitaminas y diabetes tipo 2; niveles bajos de tiamina, piridoxina y biotina |
| [25388747](https://pubmed.ncbi.nlm.nih.gov/25388747/) | 2015 | Revisión | Endocr Metab Immune Disord Drug Targets | Vitaminas (individuales o combinadas) y diabetes tipo 2 |
| [41692080](https://pubmed.ncbi.nlm.nih.gov/41692080/) | 2026 | Revisión | Clin Dermatol | Papel de las vitaminas del grupo B en el metabolismo celular y la síntesis de eritrocitos |
| [14989256](https://pubmed.ncbi.nlm.nih.gov/14989256/) | 2004 | Revisión | Arch Biochem Biophys | Suplementos de micronutrientes (B12, folato, B6, etc.) y daño al ADN |
| [7027768](https://pubmed.ncbi.nlm.nih.gov/7027768/) | 1981 | Revisión | Acta Vitaminol Enzymol | Vitaminas en enfermedades metabólicas: malabsorción, errores del metabolismo y síndromes dependientes de vitaminas |
| [38350491](https://pubmed.ncbi.nlm.nih.gov/38350491/) | 2025 | Cohorte | Nutr Rev | Estado de micronutrientes en niños con desnutrición grave |
| [16183151](https://pubmed.ncbi.nlm.nih.gov/16183151/) | 2006 | Estudio preclínico (ratas) | Int J Cardiol | El ácido fólico reduce la expresión de VCAM-1 en la aorta de ratas con hiperhomocisteinemia |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 64808 | ZOLICO 400 MICROGRAMOS COMPRIMIDOS | COMPRIMIDO | Versalya Pharma S.L. | Comercializada |
| 86528 | ACIDO FOLICO ARISTO 5 MG COMPRIMIDOS | COMPRIMIDO | Aristo Pharma Gmbh | Comercializada |
| 11265 | ACFOL 5 mg COMPRIMIDOS | COMPRIMIDO | Italfarmaco S.A. | Comercializada |
| 52788 | ACIDO FÓLICO ASPOL 10MG CÁPSULAS DURAS | CÁPSULA DURA | Interpharma S.A. | Comercializada |
| 84087 | ACIDO FOLICO QUALIGEN 5 MG COMPRIMIDOS | COMPRIMIDO | Neuraxpharm Spain S.L. | Comercializada |
| 91613 | ACIDO FOLICO AUROVITAS 5 MG COMPRIMIDOS | COMPRIMIDO | Aurovitas Spain, S.A.U. | Autorizada, no comercializada |
| 68965 | BIALFOLI 5 mg COMPRIMIDOS | COMPRIMIDO | Laboratorios Bial S.A. | Suspendida |
| 86401 | ACIDO FOLICO LORIEN 5 MG COMPRIMIDOS | COMPRIMIDO | Laboratorios Lorien S.L. | Revocada |

Se muestran las 8 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-folic_acid-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ACIDO FOLICO QUALIGEN 5 MG COMPRIMIDOS (número de registro 84087), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> - Prevención y tratamiento de la deficiencia de ácido fólico en mujeres embarazadas como prevención de defectos en el tubo neural (espina bífida, anencefalia, encefalocele) y otros defectos congénitos, especialmente en mujeres con antecedentes de hijo ó feto con estas deficiencias en el tubo neural, durante cuatro semanas antes de la concepción y los tres primeros meses de gestación.
> - Tratamiento del déficit de ácido fólico que cursa en procesos como anemias megaloblásticas, alcoholismo, síndromes de malabsorción

Fuente: [ACIDO FOLICO QUALIGEN 5 MG COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/84087/FT_84087.html), sección 4.1 Indicaciones terapéuticas; número de registro 84087; ficha técnica actualizada: 2026-02-17; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-folic_acid-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no proviene del prospecto)**: el modelo asocia el fármaco con contraindicaciones en enfermedades como anemia hemolítica, enfermedad renal, diabetes mellitus, cetoacidosis diabética, úlcera péptica, enfermedad inflamatoria intestinal, colitis ulcerosa, hemocromatosis hereditaria, enfermedad de Wilson, nefrolitiasis, hipercalcemia, hiperparatiroidismo, sarcoidosis, anemia falciforme, hiperoxaluria primaria y trastorno bipolar, entre otras. Estas asociaciones requieren verificación con la ficha técnica, ya que algunas parecen reflejar relaciones de clase y no contraindicaciones propias del ácido fólico.
- **Interacciones farmacológicas** (100 registradas; se muestran las principales):
  - Pancrelipasa: moderada
  - Sulfasalazina: leve
  - Otras con nivel no clasificado: calcitriol, pantoprazol, glimepirida, mesalazina, acarbosa, morfina, metformina, omeprazol, sucralfato, lansoprazol, vancomicina, lactulosa, prednisona, simvastatina, entre otras.

Consultar el prospecto para las advertencias y contraindicaciones oficiales.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo (nivel L5): no hay ensayos clínicos, la literatura es indirecta y el razonamiento mecanístico sugiere que se trata de similitud de clase entre vitaminas, ya que las enfermedades metabólicas de la biotina se tratan con biotina.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de AEMPS (advertencias, contraindicaciones e indicaciones aprobadas), requisito previo para el cribado de seguridad
- Datos del mecanismo de acción del ácido fólico (por ejemplo, desde DrugBank)
- Estudios preclínicos o mecanísticos que justifiquen un papel del folato en trastornos del metabolismo de la biotina
- Revisión de la literatura específica sobre deficiencia de biotinidasa/holocarboxilasa sintetasa y folato
- Considerar si otra indicación predicha tiene una base más sólida

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "Existen 7 autorizaciones vigentes en total (todas de monofármaco); aquí se muestran las 5 principales" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Quiofic (folic acid) prescribing information, Solubiomix, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b868b314-591d-458b-be82-2bcd0b73cce1) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ACIDO FOLICO QUALIGEN 5 MG COMPRIMIDOS | Sección con fuente añadida | [ACIDO FOLICO QUALIGEN 5 MG COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/84087/FT_84087.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

