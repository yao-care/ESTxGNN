---
layout: default
title: Nitroglicerina
parent: Evidencia moderada (L3-L4)
nav_order: 764
evidence_level: L3
indication_count: 4
drugbank_id: DB00727
monitor_inn: "Nitroglycerin"
predicted_indications: ["pulmonary hypertension", "kyphoscoliotic heart disease", "primary hereditary glaucoma", "congenital hypotrichosis milia"]
last_modified_at: 2026-12-25
description: "Nitroglicerina: nueva indicación predicha, Hipertensión pulmonar (pulmonary hypertension) (nivel de evidencia L3). En España, autorizaciones de la AEMPS: al menos 20"
---

# Nitroglicerina
{: .fs-9 }

Nivel de evidencia: **L3** | Indicaciones predichas: **4** 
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

## Nitroglicerina: Hipertensión pulmonar (pulmonary hypertension)
{: .text-alpha }

## Resumen en Una Frase

La nitroglicerina es un vasodilatador donante de óxido nítrico (NO) con múltiples autorizaciones en España, en formas transdérmicas, sublinguales, de perfusión y rectales.
El modelo TxGNN predice que podría ser efectiva para **hipertensión pulmonar (pulmonary hypertension)**, con **3 ensayos clínicos** registrados y **20 publicaciones** recuperadas, aunque la evidencia que estudia directamente esta enfermedad es limitada y de baja calidad.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Hipertensión pulmonar (pulmonary hypertension) |
| Puntaje de Predicción TxGNN | 0.9961 |
| Nivel de Evidencia | L3 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 16; revocadas o suspendidas: 4) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Proceed with Guardrails |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Nitroglicerina (traducción no oficial): «La nitroglicerina forma el radical libre óxido nítrico (NO), que activa la guanilato ciclasa, lo que da lugar a un aumento del 3',5'-monofosfato de guanosina (GMP cíclico) en el músculo liso y otros tejidos. Esto conduce finalmente a la desfosforilación de las cadenas ligeras de miosina, que regula el estado contráctil en el músculo liso y da lugar a vasodilatación.» Texto original en inglés: "Nitroglycerin forms free radical nitric oxide (NO), which activates guanylate cyclase, resulting in an increase of guanosine 3',5'-monophosphate (cyclic GMP) in smooth muscle and other tissues. This eventually leads to dephosphorylation of myosin light chains, which regulates the contractile state in smooth muscle and results in vasodilatation." ([DailyMed: Nitroglycerin Lingual (nitroglycerin) prescribing information, Allegis Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fadd07b7-189b-4678-ad0f-bf1e4d3d1300), versión del 2025-12-17; consultado el 2026-12-21). Aun así, la nitroglicerina es un donante de óxido nítrico bien caracterizado: el NO activa la guanilato ciclasa soluble, eleva el GMP cíclico (GMPc) y relaja el músculo liso vascular, lo que reduce la precarga, la poscarga y la resistencia vascular pulmonar.

Este efecto es biológicamente plausible en la hipertensión pulmonar, donde el problema central es el aumento de la resistencia vascular pulmonar y la sobrecarga del ventrículo derecho. La administración inhalada o nebulizada podría aportar cierta selectividad pulmonar y limitar la hipotensión sistémica, como sugieren los estudios disponibles en niños con cardiopatía congénita y en el contexto perioperatorio.

Los riesgos mecanísticos incluyen desajuste ventilación-perfusión, hipotensión sistémica y tolerancia al fármaco. La vía nebulizada no corresponde a ninguna de las formas autorizadas en España (parche, sublingual, perfusión, pomada rectal), por lo que su uso requeriría desarrollo específico.

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT04594629](https://clinicaltrials.gov/study/NCT04594629) | Fase 1 | Desconocido | 120 | Nitroglicerina nebulizada frente a prostaciclina (PGI2) nebulizada en hipertensión pulmonar tras cirugía de reemplazo valvular; sin resultados de eficacia disponibles |
| [NCT07214129](https://clinicaltrials.gov/study/NCT07214129) | N/A | Completado | 20 | Nitroglicerina nebulizada como agente vasorreactivo en hipertensión arterial pulmonar; muestra pequeña, sin resultados publicados |
| [NCT07603037](https://clinicaltrials.gov/study/NCT07603037) | N/A | Aún no reclutando | 12 | Efecto de nicardipino y nitroglicerina sobre la relación ventilación-perfusión en insuficiencia respiratoria aguda; solo relevancia indirecta |

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [34082850](https://pubmed.ncbi.nlm.nih.gov/34082850/) | 2021 | Cohorte/revisión | Cardiology in the Young | Nitroglicerina inhalada en hipertensión arterial pulmonar aguda en niños con cardiopatía congénita, como alternativa al óxido nítrico inhalado |
| [42572609](https://pubmed.ncbi.nlm.nih.gov/42572609/) | 2026 | Revisión | JHLT Open | Vasodilatadores pulmonares inhalados en hipertensión pulmonar perioperatoria; la nitroglicerina sistémica carece de selectividad pulmonar |
| [10214095](https://pubmed.ncbi.nlm.nih.gov/10214095/) | 1999 | Serie de casos | West Virginia Medical Journal | Nitroglicerina nebulizada en 4 niños con hipertensión pulmonar por cardiopatía congénita |
| [10881581](https://pubmed.ncbi.nlm.nih.gov/10881581/) | 2000 | Preclínico (perros) | Pediatrics International | Eficacia y seguridad de nitroglicerina nebulizada en hipertensión pulmonar experimental |
| [16429888](https://pubmed.ncbi.nlm.nih.gov/16429888/) | 2005 | Revisión | Texas Heart Institute Journal | Manejo de la hipertensión sistémica y pulmonar y del vasoespasmo en cirugía cardíaca con agentes parenterales |
| [8689279](https://pubmed.ncbi.nlm.nih.gov/8689279/) | 1996 | Revisión | New Horizons | Bloqueo del calcio en hipertensión pulmonar y vasoconstricción hipóxica |
| [39799613](https://pubmed.ncbi.nlm.nih.gov/39799613/) | 2025 | Revisión | Am J Emerg Med | Edema agudo de pulmón simpático en insuficiencia cardíaca; relevancia indirecta |
| [29478124](https://pubmed.ncbi.nlm.nih.gov/29478124/) | 2018 | Revisión | Current Hypertension Reports | Reducción de la poscarga en insuficiencia cardíaca aguda hipertensiva; relevancia indirecta |

No se identificaron ensayos controlados aleatorizados de fase 3 en las publicaciones recuperadas. Varios artículos tratan condiciones relacionadas (edema pulmonar, insuficiencia cardíaca, crisis hipertensivas) y no la hipertensión pulmonar de forma directa.

## Información de Mercado en España

Se han identificado al menos 20 autorizaciones, por lo que la lista puede ser parcial. Principales autorizaciones:

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 63682 | DERMATRANS 10 mg/24 H PARCHE TRANSDERMICO | PARCHE TRANSDÉRMICO | Casen Recordati S.L. | Comercializada |
| 63678 | EPINITRIL 15 mg/24 H PARCHES TRANSDERMICOS | PARCHE TRANSDÉRMICO | Viatris Healthcare Limited | Comercializada |
| 55768 | SOLINITRINA 0,8 mg comprimidos recubiertos sublinguales | COMPRIMIDO SUBLINGUAL | Kern Pharma S.L. | Comercializada |
| 60314 | CORDIPLAST 10 mg/24 h PARCHES TRANSDERMICOS | PARCHE TRANSDÉRMICO | Merus Labs Luxco Ii S.À.R.L. | Comercializada |
| 57127 | SOLINITRINA FUERTE 5 MG/ML CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Kern Pharma S.L. | Comercializada |
| 63676 | EPINITRIL 5mg / 24H PARCHES TRANSDERMICOS | PARCHE TRANSDÉRMICO | Viatris Healthcare Limited | Comercializada |
| 71209 | NITROFIX 5 mg PARCHES TRANSDERMICOS EFG | PARCHE TRANSDÉRMICO | Arafarma Group S.A. | Comercializada |
| 63677 | EPINITRIL 10 mg/24 H PARCHES TRANSDERMICOS | PARCHE TRANSDÉRMICO | Viatris Healthcare Limited | Comercializada |
| 63683 | DERMATRANS 15 mg/24 H PARCHE TRANSDERMICO | PARCHE TRANSDÉRMICO | Casen Recordati S.L. | Comercializada |
| 58567 | NITROPLAST 10 PARCHES TRANSDERMICOS | PARCHE TRANSDÉRMICO | Lacer S.A. | Comercializada |

Se muestran 10 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-nitroglicerina-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de NITROPLAST 10 PARCHES TRANSDERMICOS (número de registro 58567), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento preventivo de la angina de pecho, ya sea en monoterapia o en combinación con otros tratamientos antianginosos.

Fuente: [NITROPLAST 10 PARCHES TRANSDERMICOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/58567/FT_58567.html), sección 4.1 Indicaciones terapéuticas; número de registro 58567; ficha técnica actualizada: 2026-10-30; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-nitroglicerina-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad. Desde el punto de vista mecanístico, deben vigilarse la hipotensión sistémica, el desajuste ventilación-perfusión y la tolerancia al fármaco, especialmente si se considera la vía inhalada.

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Existe plausibilidad mecanística y un ensayo completado y otro de fase 1 que evalúan nitroglicerina nebulizada en hipertensión pulmonar, pero son pequeños, de fase temprana y sin resultados publicados. La evidencia es insuficiente para una recomendación firme y debe tratarse como una hipótesis de investigación.

**Para avanzar se necesita:**
- Resultados publicados de los ensayos NCT07214129 y NCT04594629
- Ensayos controlados de fase 2/3 con nitroglicerina inhalada en hipertensión pulmonar
- Datos de seguridad de la ficha técnica (advertencias y contraindicaciones) y de interacciones farmacológicas
- Datos detallados del mecanismo de acción
- Definición de una formulación y una vía de administración inhalada, ya que ninguna de las formas autorizadas en España es adecuada para este uso
- Plan de monitorización hemodinámica (presión arterial, oxigenación) durante la administración

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Nitroglycerin Lingual (nitroglycerin) prescribing information, Allegis Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fadd07b7-189b-4678-ad0f-bf1e4d3d1300) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de NITROPLAST 10 PARCHES TRANSDERMICOS | Sección con fuente añadida | [NITROPLAST 10 PARCHES TRANSDERMICOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/58567/FT_58567.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

