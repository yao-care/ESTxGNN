---
layout: default
title: Amifostina
parent: Solo predicción del modelo (L5)
nav_order: 60
evidence_level: L5
indication_count: 10
drugbank_id: DB01143
monitor_inn: "Amifostine"
predicted_indications: ["hypertensive disorder", "alopecia", "congenital hypotrichosis milia", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "malignant hypertensive renal disease", "malignant renovascular hypertension", "Braddock syndrome", "hypotrichosis simplex of the scalp", "diffuse alopecia areata"]
last_modified_at: 2026-12-25
description: "Amifostina: nueva indicación predicha, Trastorno hipertensivo (hypertensive disorder) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 1 (comercializadas: 0)"
---

# Amifostina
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

## Amifostina: Trastorno hipertensivo (hypertensive disorder)
{: .text-alpha }

## Resumen en Una Frase

Amifostina es un citoprotector utilizado en oncología para reducir la toxicidad de la quimioterapia y la radioterapia sobre los tejidos sanos.
El modelo TxGNN predice que podría ser efectivo para **trastorno hipertensivo (hypertensive disorder)**,
pero actualmente solo hay **0 ensayos clínicos** y literatura indirecta (preclínica y de mecanismo) que no estudia directamente esta enfermedad.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Trastorno hipertensivo (hypertensive disorder) |
| Puntaje de Predicción TxGNN | 1.0000 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | No comercializado (registros anulados: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 0) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Amifostina (traducción no oficial): «ETHYOL es un profármaco que es desfosforilado por la fosfatasa alcalina en los tejidos a un metabolito tiol libre farmacológicamente activo. Se cree que este metabolito es responsable de la reducción de la toxicidad renal acumulativa del cisplatino y de la reducción de los efectos tóxicos de la radiación sobre los tejidos orales normales.» Texto original en inglés: "ETHYOL is a prodrug that is dephosphorylated by alkaline phosphatase in tissues to a pharmacologically active free thiol metabolite. This metabolite is believed to be responsible for the reduction of the cumulative renal toxicity of cisplatin and for the reduction of the toxic effects of radiation on normal oral tissues." ([DailyMed: Ethyol (amifostine) prescribing information, Legacy Pharma USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a17563f2-d231-4385-bc94-0217be78b89d), versión del 2026-03-03; consultado el 2026-12-21). Según la literatura, amifostina es un profármaco que se desfosforila a un tiol activo (WR-1065), con actividad de captación de radicales libres y reparación del ADN, lo que explica su uso como protector frente a quimioterapia y radiación.

No existe un mecanismo antihipertensivo documentado para este fármaco. La única relación plausible es indirecta: dos trabajos recientes vinculan el daño endotelial pulmonar inducido por agentes alquilantes (mediante deterioro de FANCL) con hipertensión arterial pulmonar, y un artículo describe la enfermedad venooclusiva pulmonar inducida por mitomicina. Una acción citoprotectora podría, en teoría, mitigar ese daño endotelial, pero es una hipótesis sin respaldo clínico.

Además, la literatura sobre amifostina e hipoxia (inducción de HIF-1α, cambios en la oxigenación tisular) podría apuntar en sentido contrario al deseado en la circulación pulmonar. El puntaje elevado del modelo es una predicción computacional y no constituye evidencia clínica.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Ningún estudio citado investiga directamente la amifostina en el trastorno hipertensivo; por ello el nivel de evidencia es L5. La literatura disponible es indirecta:

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [11335791](https://pubmed.ncbi.nlm.nih.gov/11335791/) | 2001 | Cohorte | Anti-cancer Drugs | Tolerabilidad de amifostina en pacientes ancianos con quimioterapia (268 administraciones); la hipotensión transitoria fue el efecto adverso más frecuente |
| [15560691](https://pubmed.ncbi.nlm.nih.gov/15560691/) | 2004 | Ensayo clínico fase 2 | J Med Assoc Thai | Cisplatino-vinblastina con amifostina en cáncer de pulmón no microcítico avanzado; evalúa reducción de toxicidad sin perder eficacia |
| [26130118](https://pubmed.ncbi.nlm.nih.gov/26130118/) | 2015 | Preclínico / casos | Circulation | Enfermedad venooclusiva pulmonar inducida por mitomicina, evidencia en humanos y modelos animales |
| [40479584](https://pubmed.ncbi.nlm.nih.gov/40479584/) | 2025 | Preclínico / mecanismo | Am J Respir Crit Care Med | El déficit de FANCL predispone al daño endotelial y a hipertensión pulmonar tras agentes alquilantes |
| [42850567](https://pubmed.ncbi.nlm.nih.gov/42850567/) | 2026 | Preclínico / mecanismo | Advanced Science | El deterioro de FANCL por alquilantes daña el endotelio pulmonar y predispone a HAP/EVOP en modelos de rata |
| [10755322](https://pubmed.ncbi.nlm.nih.gov/10755322/) | 2000 | Preclínico | Cancer Chemother Pharmacol | Comparación de amifostina y dexrazoxano frente a la toxicidad de doxorrubicina en ratas espontáneamente hipertensas |
| [19915842](https://pubmed.ncbi.nlm.nih.gov/19915842/) | 2010 | Revisión | Eur J Nucl Med Mol Imaging | Protección renal durante la terapia con radionúclidos peptídicos |
| [27855533](https://pubmed.ncbi.nlm.nih.gov/27855533/) | 2016 | Preclínico / formulación | Drug Delivery | Microesferas de liberación sostenida de amifostina para radioprotección |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 60650 | ETHYOL 50 mg/ml POLVO PARA SOLUCION PARA PERFUSION | POLVO PARA SOLUCIÓN PARA PERFUSIÓN | Clinigen Healthcare B.V. | Revocada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-amifostina-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ETHYOL 50 mg/ml POLVO PARA SOLUCION PARA PERFUSION (número de registro 60650), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Quimioterapia
> Ethyol está indicado para reducir el riesgo de infección relacionado con la neutropenia (por ejemplo: la fiebre neutropénica) resultado de la poliquimioterapia con ciclofosfamida y cisplatino en pacientes con carcinoma ovárico avanzado (estadio III o IV de la FIGO).

Fuente: [ETHYOL 50 mg/ml POLVO PARA SOLUCION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/60650/FT_60650.html), sección 4.1 Indicaciones terapéuticas; número de registro 60650; ficha técnica actualizada: 2020-03-24; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-amifostina-1 -->

## Citotoxicidad

Amifostina no es un antineoplásico; es un agente citoprotector que se administra junto a quimioterapia o radioterapia. Esta sección no aplica.

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

Como dato de la literatura, en el estudio de tolerabilidad en pacientes ancianos la hipotensión transitoria fue el efecto adverso más frecuente, lo que es relevante al valorar su uso en pacientes con hipertensión o tratados con antihipertensivos.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo TxGNN; no hay ensayos clínicos y ningún estudio aborda directamente el trastorno hipertensivo. La literatura indirecta es mecanística y no permite inferir un efecto antihipertensivo; la hipotensión transitoria descrita con amifostina tampoco respalda su uso como antihipertensivo.

**Para avanzar se necesita:**
- Datos del mecanismo de acción y de su posible efecto sobre la presión arterial y el endotelio vascular
- Estudios preclínicos específicos en modelos de hipertensión
- Revisión del prospecto (advertencias y contraindicaciones) para completar el análisis de seguridad
- Clarificar el estado regulatorio actual, dado que la única autorización registrada está cancelada

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Ethyol (amifostine) prescribing information, Legacy Pharma USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a17563f2-d231-4385-bc94-0217be78b89d) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ETHYOL 50 mg/ml POLVO PARA SOLUCION PARA PERFUSION | Sección con fuente añadida | [ETHYOL 50 mg/ml POLVO PARA SOLUCION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/60650/FT_60650.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

