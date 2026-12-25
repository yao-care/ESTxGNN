---
layout: default
title: Pemetrexed
parent: Solo predicción del modelo (L5)
nav_order: 619
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "PEMETREXED"
predicted_indications: ["pleural adenomatoid tumor", "pericardium cancer", "iminoglycinuria"]
description: "Pemetrexed: nueva indicación predicha, Pleural adenomatoid tumor (nivel de evidencia L5). En España, autorizaciones de la AEMPS: al menos 20"
---

# Pemetrexed
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **3** 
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

## Pemetrexed: Pleural adenomatoid tumor
{: .text-alpha }

## Resumen en Una Frase

Pemetrexed es un antifolato multidiana, originalmente utilizado en el cáncer de pulmón no microcítico y en el mesotelioma pleural maligno.
El modelo TxGNN predice que podría ser eficaz en el **mesotelioma peritoneal maligno**, con **7 ensayos clínicos** y **20 publicaciones** que respaldan esta dirección, aunque casi todos son de Fase 2 y de muestra pequeña.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Pleural adenomatoid tumor |
| Puntaje de Predicción TxGNN | 0.9999 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 2; autorizadas no comercializadas: 2; revocadas o suspendidas: 16) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Proceed with Guardrails |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Pemetrexed (traducción no oficial): «El pemetrexed es un inhibidor metabólico análogo del folato que altera los procesos metabólicos dependientes del folato esenciales para la replicación celular. Los estudios in vitro muestran que el pemetrexed inhibe la timidilato sintasa (TS), la dihidrofolato reductasa (DHFR) y la glicinamida ribonucleótido formiltransferasa (GARFT), que son enzimas dependientes del folato que intervienen en la biosíntesis de novo de los nucleótidos de timidina y de purina.» Texto original en inglés: "Pemetrexed is a folate analog metabolic inhibitor that disrupts folate-dependent metabolic processes essential for cell replication. In vitro studies show that pemetrexed inhibits thymidylate synthase (TS), dihydrofolate reductase (DHFR), and glycinamide ribonucleotide formyltransferase (GARFT), which are folate-dependent enzymes involved in the de novo biosynthesis of thymidine and purine nucleotides." ([DailyMed: Pemfexy (pemetrexed) prescribing information, Acacia Pharma, Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=caef07ce-066b-4c48-98dc-974b05ebbbe0), versión del 2026-06-18; consultado el 2026-11-19). Según el análisis compilado para este informe, pemetrexed inhibe la timidilato sintasa (TS), la dihidrofolato reductasa (DHFR) y la glicinamida ribonucleótido formiltransferasa (GARFT). Con ello bloquea la síntesis de nucleótidos dependiente de folato y frena la división de las células tumorales.

El mesotelioma pleural y el peritoneal comparten histología y biología. Por eso es plausible que la sensibilidad a los antifolatos demostrada en la enfermedad pleural se extienda a la peritoneal. De hecho, la combinación de pemetrexed y cisplatino, estándar en el mesotelioma pleural, ya se utiliza con frecuencia en el peritoneal, aunque su eficacia en esta localización sigue sin estar bien definida.

Conviene ser prudente: la evidencia procede de ensayos de Fase 2 y de cohortes mixtas pleurales/peritoneales, no de un ensayo de Fase 3 específico para el peritoneo. Se trata, por tanto, de una extrapolación. Además, varios ensayos están suspendidos o aún en reclutamiento.

<!-- review:begin es-lic-20261105-pemetrexed-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Hay 20 autorizaciones vigentes, todas de principio activo único; aquí se muestran 5." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-pemetrexed-1 -->

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00061477](https://clinicaltrials.gov/study/NCT00061477) | Fase 2 | Completado | 48 | Pemetrexed + gemcitabina en primera línea para mesotelioma pleural o peritoneal; evalúa seguridad, supervivencia y respuesta tumoral. Es la evidencia completada más directa para el peritoneo |
| [NCT05001880](https://clinicaltrials.gov/study/NCT05001880) | Fase 2 | Reclutando | 66 | Aleatorizado: carboplatino + pemetrexed + bevacizumab con o sin atezolizumab en mesotelioma peritoneal |
| [NCT03875144](https://clinicaltrials.gov/study/NCT03875144) | Fase 2 | Suspendido | 66 | MESOTIP: PIPAC + quimioterapia sistémica (cisplatino + pemetrexed) frente a quimioterapia sistémica sola en primera línea |
| [NCT06543069](https://clinicaltrials.gov/study/NCT06543069) | Fase 2 | Reclutando | 28 | Un solo brazo: sintilimab + bevacizumab + pemetrexed + cisplatino en mesotelioma peritoneal irresecable |
| [NCT00402766](https://clinicaltrials.gov/study/NCT00402766) | Fase 1 | Completado | 19 | Cisplatino, pemetrexed e imatinib en mesotelioma maligno metastásico o irresecable; dosis máxima tolerada y viabilidad |
| [NCT02535312](https://clinicaltrials.gov/study/NCT02535312) | Fase 1/2 | Activo, no reclutando | 30 | TRC102 con cisplatino y pemetrexed en tumores sólidos avanzados o mesotelioma; ensayo tipo cesta con pocos pacientes peritoneales |
| [NCT06057935](https://clinicaltrials.gov/study/NCT06057935) | Fase 2 | Reclutando | 64 | ICARuS II: quimioterapia intraperitoneal frente a intravenosa tras cirugía citorreductora y HIPEC; el papel del pemetrexed no está claro |

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [31287877](https://pubmed.ncbi.nlm.nih.gov/31287877/) | 2019 | Estudio clínico | Jpn J Clin Oncol | Eficacia y seguridad de pemetrexed + cisplatino en primera línea en mesotelioma peritoneal avanzado |
| [28594258](https://pubmed.ncbi.nlm.nih.gov/28594258/) | 2017 | Estudio retrospectivo | Expert Rev Anticancer Ther | Evaluación retrospectiva de pemetrexed + cisplatino en primera línea |
| [21528659](https://pubmed.ncbi.nlm.nih.gov/21528659/) | 2011 | Serie de un centro | Tumori | Pemetrexed-cisplatino en pacientes sin quimioterapia previa: eficacia y seguridad |
| [41133016](https://pubmed.ncbi.nlm.nih.gov/41133016/) | 2025 | Estudio comparativo | Clin Med Insights Oncol | Comparación de pemetrexed-platino y gemcitabina-platino en primera línea |
| [38806763](https://pubmed.ncbi.nlm.nih.gov/38806763/) | 2024 | Cohorte retrospectiva multicéntrica | Ann Surg Oncol | Estrategias de tratamiento y resultados en mesotelioma peritoneal |
| [39413826](https://pubmed.ncbi.nlm.nih.gov/39413826/) | 2024 | Revisión | JNCCN | Opciones sistémicas; las recomendaciones se extrapolan de ensayos en mesotelioma pleural |
| [36765620](https://pubmed.ncbi.nlm.nih.gov/36765620/) | 2023 | Revisión | Cancers | Ruta diagnóstica y terapéutica; la cirugía citorreductora con HIPEC logra la mejor supervivencia |
| [35407498](https://pubmed.ncbi.nlm.nih.gov/35407498/) | 2022 | Revisión | J Clin Med | Tratamiento: cirugía citorreductora e HIPEC como opción inicial preferida en pacientes seleccionados |
| [30450291](https://pubmed.ncbi.nlm.nih.gov/30450291/) | 2018 | Revisión | Transl Lung Cancer Res | Revisión de una neoplasia muy rara y de mal pronóstico |
| [33257382](https://pubmed.ncbi.nlm.nih.gov/33257382/) | 2020 | Reporte de caso | BMJ Case Rep | Nivolumab en mesotelioma peritoneal tras quimioterapia sistémica inicial |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1151071004 | PEMETREXED ACCORD 25 mg/ml CONCENTRADO PARA SOLUCION PARA PERFUSION | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Accord Healthcare S.L.U. | Comercializada |
| 85747 | PEMETREXED EBEWE 25 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Sandoz Farmaceutica S.A. | Comercializada |
| 1151063004 | ARMISARTE 25 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Actavis Group Ptc Ehf. | Autorizada, no comercializada |
| 1151063001 | Armisarte 25 mg/ml concentrado para solucion para perfusion | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Actavis Group Ptc Ehf. | Autorizada, no comercializada |
| 80985 | PEMETREXED TILLOMED 500 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Laboratorios Tillomed Spain S.L. | Suspendida |
| 80984 | PEMETREXED TILLOMED 100 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Laboratorios Tillomed Spain S.L. | Suspendida |
| 86508 | PEMETREXED SUN 6 MG/ML SOLUCION PARA PERFUSION | SOLUCIÓN PARA PERFUSIÓN | Sun Pharmaceutical Industries (Europe) B.V. | Revocada |
| 80631 | PEMETREXED TAMARANG 100 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Tamarang S.A. | Revocada |
| 87989 | PEMETREXED AUROVITAS 500 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Aurovitas Spain, S.A.U. | Revocada |
| 90206 | PEMETREXED GLENMARK 500 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Glenmark Arzneimittel Gmbh | Revocada |

Se muestran 10 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-pemetrexed-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de PEMETREXED EBEWE 25 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION (número de registro 85747), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Mesotelioma pleural maligno
> Pemetrexed en combinación con cisplatino, está indicado para el tratamiento de pacientes con mesotelioma pleural maligno no resecable que no han recibido quimioterapia previamente.

Fuente: [PEMETREXED EBEWE 25 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/85747/FT_85747.html), sección 4.1 Indicaciones terapéuticas; número de registro 85747; ficha técnica actualizada: 2025-03-07; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-pemetrexed-1 -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Citotóxico convencional (antimetabolito, antifolato) |
| Riesgo de Mielosupresión | Alto: el grafo de conocimiento asocia el fármaco con neutropenia, trombocitopenia, agranulocitosis y anemia como contraindicaciones o riesgos |
| Clasificación de Emetogenicidad | Baja a moderada (clasificación general de la clase; consultar el prospecto) |
| Items de Monitoreo | Hemograma completo con diferencial, función renal (aclaramiento de creatinina), función hepática |
| Protección en Manejo | Debe seguir las normas de manejo de fármacos citotóxicos |

## Consideraciones de Seguridad

- **Enfermedades de riesgo según el grafo de conocimiento** (no proceden del texto del prospecto): enfermedad renal, insuficiencia renal, trombocitopenia, neutropenia, agranulocitosis, anemia y anemia macrocítica, y piouréter.
- **Interacciones farmacológicas**: se identificaron 100 interacciones, de las cuales se muestran las primeras 20, todas de nivel moderado. Incluyen famotidina, ranitidina, cimetidina, metformina, ácido acetilsalicílico, amoxicilina, vancomicina, levofloxacino, mesalazina, balsalazida, olsalazina, sapropterina, polimixina B y varios aminoglucósidos (kanamicina, neomicina). También figuran las formulaciones de anfotericina B (convencional, complejo lipídico, sulfato de colesterilo y liposomal). Muchas de ellas afectan a la función renal o a la eliminación del fármaco.

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Existe un ensayo de Fase 2 completado con pemetrexed en mesotelioma pleural o peritoneal, varios estudios retrospectivos de pemetrexed-cisplatino en el peritoneo y un respaldo sólido en el mesotelioma pleural (Fase 3). Sin embargo, no hay un ensayo de Fase 3 específico para el peritoneo y la muestra de los estudios es pequeña.

**Para avanzar se necesita:**
- Resultados de los ensayos aleatorizados de Fase 2 en curso (NCT05001880, NCT03875144, NCT06543069)
- Datos del mecanismo de acción y de advertencias y contraindicaciones del prospecto de la AEMPS, hoy no disponibles
- Plan de monitoreo hematológico y renal, y revisión de la medicación concomitante (antiinflamatorios, antiulcerosos, nefrotóxicos)
- Comparación con las alternativas actuales de primera línea (nivolumab + ipilimumab, quimioinmunoterapia)

**Otras predicciones del modelo:**
- Mesotelioma pleural, epitelioide, sarcomatoide y bifásico (L1 a L2): ya cubiertos por la indicación aprobada o por ella extrapolables; sirven como control positivo del modelo.
- Cáncer de pericardio y mesotelioma papilar bien diferenciado (L4, Hold): solo reportes de caso, sin ensayos.
- Tumor adenomatoide pleural, mesotelioma linfohistiocitoide e iminoglicinuria (L5, Hold): sin respaldo clínico.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Hay 20 autorizaciones vigentes, todas de principio activo único; aquí se muestran 5" | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Pemfexy (pemetrexed) prescribing information, Acacia Pharma, Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=caef07ce-066b-4c48-98dc-974b05ebbbe0) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de PEMETREXED EBEWE 25 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION | Sección con fuente añadida | [PEMETREXED EBEWE 25 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/85747/FT_85747.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

