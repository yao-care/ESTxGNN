---
layout: default
title: Irinotecan
parent: Solo predicción del modelo (L5)
nav_order: 431
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
monitor_inn: "irinotecan"
predicted_indications: ["female breast carcinoma"]
description: "Irinotecan: nueva indicación predicha, Carcinoma de mama femenino (female breast carcinoma) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 11 (comercializadas: 10)"
---

# Irinotecan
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

## Irinotecan: Carcinoma de mama femenino (female breast carcinoma)
{: .text-alpha }

## Resumen en Una Frase

Irinotecán es un inhibidor de la topoisomerasa I, utilizado originalmente para el tratamiento del cáncer colorrectal metastásico y el adenocarcinoma de páncreas.
El modelo TxGNN predice que podría ser efectivo para **carcinoma de mama femenino**, con **9 ensayos clínicos** (la mayoría de fase 1 y con relevancia indirecta) y **20 publicaciones** que respaldan esta dirección de forma limitada, principalmente de manera indirecta.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Carcinoma de mama femenino (female breast carcinoma) |
| Puntaje de Predicción TxGNN | 0.9908 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 10 de 11; revocadas o suspendidas: 1) |
| Número de Autorizaciones | 11 (comercializadas: 10) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Irinotecan (traducción no oficial): «El irinotecán es un derivado de la camptotecina. Las camptotecinas interactúan específicamente con la enzima topoisomerasa I, que alivia la tensión torsional del ADN al inducir roturas monocatenarias reversibles. El irinotecán y su metabolito activo SN-38 se unen al complejo topoisomerasa I-ADN e impiden la religación de estas roturas monocatenarias.» Texto original en inglés: "Irinotecan is a derivative of camptothecin. Camptothecins interact specifically with the enzyme topoisomerase I, which relieves torsional strain in DNA by inducing reversible single-strand breaks. Irinotecan and its active metabolite SN-38 bind to the topoisomerase I-DNA complex and prevent religation of these single-strand breaks." ([DailyMed: Camptosar (irinotecan hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e518dfc6-7e93-4fee-a66c-51e1ab71c056), versión del 2026-05-12; consultado el 2026-11-19). Según la farmacología conocida, irinotecán es un profármaco cuyo metabolito activo, SN-38, inhibe la topoisomerasa I y provoca daño en el ADN de las células que se dividen rápidamente. Este mecanismo no es específico del cáncer colorrectal o pancreático, por lo que una actividad en carcinoma de mama es plausible.

El apoyo indirecto más relevante proviene de sacituzumab govitecán, un conjugado anticuerpo-fármaco dirigido a Trop-2 que transporta SN-38 y que ha mostrado eficacia en cáncer de mama metastásico (incluido el estudio TROPiCS-02 en enfermedad HR+/HER2-). Esto respalda la actividad de la carga SN-38 en mama, pero **no valida directamente** el uso de irinotecán sistémico. Además, la revisión de 2003 sobre irinotecán y mitomicina señala que irinotecán tiene actividad solo marginal en cáncer de mama.

El puntaje de 0.9908 es una predicción computacional y no sustituye a la evidencia clínica.

---

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00083148](https://clinicaltrials.gov/study/NCT00083148) | Fase 1 | Completado | 12 | Irinotecán seguido de capecitabina en carcinoma de mama avanzado; datos preliminares de seguridad y viabilidad (relevancia directa, muestra pequeña) |
| [NCT00004095](https://clinicaltrials.gov/study/NCT00004095) | Fase 1 | Completado | 38 | Irinotecán + gemcitabina en tumores sólidos; población mixta, sin señal específica de mama garantizada |
| [NCT00031681](https://clinicaltrials.gov/study/NCT00031681) | Fase 1 | Completado | 41 | UCN-01 + irinotecán en tumores sólidos resistentes y cáncer de mama triple negativo recurrente |
| [NCT03678883](https://clinicaltrials.gov/study/NCT03678883) | Fase 2 | Activo, sin reclutamiento | 350 | 9-ING-41 (inhibidor de GSK-3β) solo o con quimioterapia, incluido irinotecán en algunos brazos; el fármaco principal no es irinotecán |
| [NCT05453825](https://clinicaltrials.gov/study/NCT05453825) | Fase 2 | Desconocido | 180 | Estudio basket de navicixizumab solo o con paclitaxel o irinotecán (incluye cohorte TNBC); irinotecán como posible socio de combinación |
| [NCT02419495](https://clinicaltrials.gov/study/NCT02419495) | Fase 1 | Terminado | 221 | Selinexor con varios regímenes de quimioterapia; interpretabilidad limitada por terminación anticipada |
| [NCT06840886](https://clinicaltrials.gov/study/NCT06840886) | Fase 1 | Reclutando | 426 | PHST001 en tumores sólidos avanzados; irinotecán, como mucho, en combinación |
| [NCT06769425](https://clinicaltrials.gov/study/NCT06769425) | Fase 1 | Reclutando | 157 | HS-10502 (inhibidor selectivo de PARP1) en combinación; papel incidental de irinotecán |
| [NCT05238831](https://clinicaltrials.gov/study/NCT05238831) | Fase 1 temprana | Retirado | 0 | Estudio piloto SMMART-ACT de medicina de precisión; sin participantes, sin evidencia utilizable |

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [41371050](https://pubmed.ncbi.nlm.nih.gov/41371050/) | 2026 | Fase 2 | Eur J Cancer | PHENOMENAL: irinotecán liposomal en cáncer de mama HER2-negativo con metástasis cerebrales; cruza la barrera hematoencefálica |
| [32223649](https://pubmed.ncbi.nlm.nih.gov/32223649/) | 2020 | Protocolo fase 3 | Future Oncol | TROPiCS-02: sacituzumab govitecán (portador de SN-38) en cáncer de mama metastásico HR+/HER2- |
| [9726101](https://pubmed.ncbi.nlm.nih.gov/9726101/) | 1998 | Revisión | Oncology (Williston Park) | Amplio espectro de actividad antitumoral de irinotecán, incluido cáncer de mama |
| [12800602](https://pubmed.ncbi.nlm.nih.gov/12800602/) | 2003 | Revisión | Oncology (Williston Park) | Fundamento de mitomicina + irinotecán en cáncer de mama avanzado; actividad marginal individual y sinergia preclínica |
| [25944802](https://pubmed.ncbi.nlm.nih.gov/25944802/) | 2015 | Fase 1 | Clin Cancer Res | Primer estudio en humanos de sacituzumab govitecán en tumores sólidos metastásicos |
| [28558150](https://pubmed.ncbi.nlm.nih.gov/28558150/) | 2017 | Fase 1/2 | Cancer | Seguridad y farmacocinética de sacituzumab govitecán en cánceres epiteliales |
| [28588322](https://pubmed.ncbi.nlm.nih.gov/28588322/) | 2017 | Fase 1b | Br J Cancer | PembroPlus: pembrolizumab más quimioterapia en cáncer avanzado |
| [41931218](https://pubmed.ncbi.nlm.nih.gov/41931218/) | 2026 | Revisión farmacológica | Drugs | Uso secuencial de trastuzumab deruxtecán y sacituzumab govitecán en cáncer de mama |
| [26101915](https://pubmed.ncbi.nlm.nih.gov/26101915/) | 2015 | Preclínico | Oncotarget | Trop-2 como diana para el conjugado con SN-38 (IMMU-132) |
| [19059062](https://pubmed.ncbi.nlm.nih.gov/19059062/) | 2008 | Revisión | Clin Lab Med | Farmacogenómica de tamoxifeno e irinotecán (UGT1A1) |

---

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 85081 | IRINOTECAN SUN 1,5 MG/ML SOLUCION PARA PERFUSION | SOLUCIÓN PARA PERFUSIÓN | Sun Pharmaceutical Industries (Europe) B.V. | Comercializada |
| 65899 | IRINOTECAN HOSPIRA 20 mg/ml CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Pfizer S.L. | Comercializada |
| 69474 | IRINOTECAN AUROVITAS 20 mg/ml CONCENTRADO PARA SOLUCION PARA PERFUSION | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Eugia Pharma (Malta) Limited | Comercializada |
| 83108 | IRINOTECAN HIKMA 20 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Hikma Farmaceutica (Portugal) S.A. | Comercializada |
| 70886 | IRINOTECAN KABI 20 mg/ml CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Fresenius Kabi España, S.A.U. | Comercializada |
| 81771 | IRINOTECAN QILU 20 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Qilu Pharma Spain S.L. | Comercializada |
| 81357 | IRINOTECAN ACCORD 20 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Accord Healthcare S.L.U. | Comercializada |
| 88697 | IRINOTECAN TARBIS 20 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Tarbis Farma S.L. | Comercializada |
| 88929 | IRINOTECAN GLENMARK 20 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Glenmark Arzneimittel Gmbh | Comercializada |
| 1161130001 | ONIVYDE PEGYLATED LIPOSOMAL 4,3 MG/ML CONCENTRADO PARA DISPERSION PARA PERFUSION | CONCENTRADO PARA DISPERSIÓN PARA PERFUSIÓN | Les Laboratoires Servier | Comercializada |

Se muestran 10 de 11 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

---

<!-- review:begin es-lsmpc-20261225-irinotecan-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de IRINOTECAN AUROVITAS 20 mg/ml CONCENTRADO PARA SOLUCION PARA PERFUSION (número de registro 69474), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Irinotecán está indicado para el tratamiento de pacientes con cáncer colorrectal avanzado:
> - en combinación con 5-fluorouracilo y ácido folínico en pacientes sin una quimioterapia anterior para la enfermedad avanzada.
> - en monoterapia para pacientes en los que ha fracasado un régimen de tratamiento establecido que contiene 5-fluorouracilo.

Fuente: [IRINOTECAN AUROVITAS 20 mg/ml CONCENTRADO PARA SOLUCION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/69474/FT_69474.html), sección 4.1 Indicaciones terapéuticas; número de registro 69474; ficha técnica actualizada: 2026-05-14; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-irinotecan-1 -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Citotóxico convencional (inhibidor de topoisomerasa I, clase camptotecinas) |
| Riesgo de Mielosupresión | Alto (neutropenia, trombocitopenia y anemia figuran entre las condiciones de contraindicación del grafo de conocimiento) |
| Clasificación de Emetogenicidad | Moderada |
| Items de Monitoreo | Hemograma con diferencial, función hepática y bilirrubina, función renal, electrolitos, vigilancia de diarrea; considerar genotipado de UGT1A1 |
| Protección en Manejo | Debe seguir las regulaciones de manejo de fármacos citotóxicos. Consultar las advertencias y precauciones del prospecto |

---

## Consideraciones de Seguridad

- **Contraindicaciones o condiciones de riesgo (según el grafo de conocimiento, no texto de prospecto):** enfermedad renal, enfermedad hepática, enfermedad de la vesícula biliar, pancreatitis, trombocitopenia, neutropenia, agranulocitosis, anemia, íleo, obstrucción intestinal, hiperbilirrubinemia (incluido síndrome de Gilbert), enfermedad pulmonar intersticial y enfermedad diarreica.
- **Interacciones farmacológicas:** se identificaron 435 interacciones. Entre las principales:
  - **Mayor:** claritromicina.
  - **Moderada:** aprepitant, dexametasona, cimetidina, miconazol, eluxadolina, metreleptina, manitol y múltiples laxantes (bisacodilo, ácido picosulfúrico, sulfato/citrato/hidróxido de magnesio, aceite de ricino, glicerina, lactitol, lactulosa, aceite mineral, fenolftaleína).
  - **Menor:** levofloxacino.

<!-- review:begin es-lic-20261105-irinotecan-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Se muestran 5 de las 11 autorizaciones vigentes (todas de principio activo único, ninguna cancelada)." Eliminado: afirmaba que el medicamento no está autorizado o comercializado en España, o que sus autorizaciones están revocadas o suspendidas, lo que no coincide con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-irinotecan-1 -->

No se dispone de advertencias ni contraindicaciones extraídas del prospecto; consultar el prospecto de la AEMPS.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción es mecanísticamente plausible, pero la evidencia directa es escasa: solo un ensayo de fase 1 con irinotecán específico en mama (n=12) y un estudio de fase 2 reciente con irinotecán liposomal. El resto del soporte proviene de sacituzumab govitecán, que no valida directamente irinotecán sistémico. Además, faltan los textos de indicación y los datos de seguridad del prospecto.

**Para avanzar se necesita:**
- Obtener y analizar los prospectos de la AEMPS (advertencias y contraindicaciones), un vacío bloqueante para el cribado de seguridad.
- Completar los datos del mecanismo de acción desde DrugBank.
- Evaluar los resultados del estudio PHENOMENAL (irinotecán liposomal en cáncer de mama con metástasis cerebrales) y buscar ensayos de fase 2/3 específicos de mama.
- Aclarar si la vía de interés es irinotecán convencional o liposomal (Onivyde), y confirmar la compatibilidad de vía de administración.
- Definir un plan de monitoreo hematológico, gastrointestinal y de genotipado UGT1A1 para poblaciones de riesgo.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "Se muestran 5 de las 11 autorizaciones vigentes (todas de principio activo único, ninguna cancelada)" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Camptosar (irinotecan hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e518dfc6-7e93-4fee-a66c-51e1ab71c056) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de IRINOTECAN AUROVITAS 20 mg/ml CONCENTRADO PARA SOLUCION PARA PERFUSION | Sección con fuente añadida | [IRINOTECAN AUROVITAS 20 mg/ml CONCENTRADO PARA SOLUCION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/69474/FT_69474.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

