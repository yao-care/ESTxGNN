---
layout: default
title: Gefitinib
parent: Solo predicción del modelo (L5)
nav_order: 371
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "GEFITINIB"
predicted_indications: ["fibromatosis, gingival", "fibroma of lung", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "hamartoma of lung", "lung benign neoplasm", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome", "pulmonary sulcus neoplasm", "lung germ cell tumor", "junctional epidermolysis bullosa"]
description: "Gefitinib: nueva indicación predicha, Fibromatosis gingival (fibromatosis, gingival) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 11 (comercializadas: 2; autorizadas no comercializadas: 3)"
---

# Gefitinib
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **9** 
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

## Gefitinib: Fibromatosis gingival (fibromatosis, gingival)
{: .text-alpha }

## Resumen en Una Frase

Gefitinib es un inhibidor de la tirosina quinasa del receptor del factor de crecimiento epidérmico (EGFR), utilizado originalmente para el tratamiento del cáncer de pulmón no microcítico.
El modelo TxGNN predice que podría ser efectivo para **fibromatosis gingival**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata de una predicción puramente computacional.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Fibromatosis gingival (fibromatosis, gingival) |
| Puntaje de Predicción TxGNN | 0.9989 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 11; autorizadas no comercializadas: 3; revocadas o suspendidas: 6) |
| Número de Autorizaciones | 11 (comercializadas: 2) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Gefitinib (traducción no oficial): «El receptor del factor de crecimiento epidérmico (EGFR) se expresa en la superficie celular tanto de células normales como de células cancerosas y desempeña un papel en los procesos de crecimiento y proliferación celular. Se ha identificado que algunas mutaciones activadoras del EGFR (deleción del exón 19 o mutación puntual L858R del exón 21) en células de NSCLC contribuyen a promover el crecimiento de las células tumorales, bloquear la apoptosis, aumentar la producción de factores angiogénicos y facilitar los procesos de metástasis. […] El gefitinib inhibe de forma reversible la actividad cinasa del EGFR de tipo salvaje y de ciertas mutaciones activadoras del EGFR, lo que impide la autofosforilación de los residuos de tirosina asociados al receptor, inhibiendo así la señalización posterior y bloqueando la proliferación dependiente del EGFR.» Texto original en inglés: "The epidermal growth factor receptor (EGFR) is expressed on the cell surface of both normal and cancer cells and plays a role in the processes of cell growth and proliferation. Some EGFR activating mutations (exon 19 deletion or exon 21 point mutation L858R) within NSCLC cells have been identified as contributing to the promotion of tumor cell growth, blocking of apoptosis, increasing the production of angiogenic factors and facilitating the processes of metastasis. […] Gefitinib reversibly inhibits the kinase activity of wild-type and certain activating mutations of EGFR, preventing autophosphorylation of tyrosine residues associated with the receptor, thereby inhibiting further downstream signaling and blocking EGFR-dependent proliferation." ([DailyMed: Iressa (gefitinib) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=827d60e8-7e07-41b7-c28b-49ef1c4a5a41), versión del 2023-02-28; consultado el 2026-11-19). Según la información conocida, gefitinib inhibe la tirosina quinasa del EGFR, y su eficacia en el cáncer de pulmón no microcítico con mutaciones de EGFR está comprobada.

Mecanísticamente, la señalización de EGFR participa en la proliferación y el crecimiento celular, por lo que podría influir en procesos fibroproliferativos como la fibromatosis gingival. Sin embargo, esta relación es especulativa: no existe ningún estudio, ensayo ni publicación en los datos compilados que la respalde. El puntaje de 0.9989 (posición 2513 del ranking del modelo) es el único sustento de esta predicción.

Además, la indicación original (un cáncer maligno) y la nueva (un crecimiento gingival fibroso, generalmente benigno) son muy distintas. Esto eleva el listón de la relación beneficio-riesgo, ya que se trataría de usar un fármaco oncológico en una condición no maligna.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

---

## Información de Mercado en España

Los textos de indicación aprobada no figuran en los datos compilados.

<!-- review:begin es-lic-20261105-gefitinib-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Se muestran 5 de las 11 autorizaciones vigentes (todas de medicamentos con un único principio activo; no hay autorizaciones canceladas). Los textos de indicación aprobada no figuran en los datos compilados." Eliminado: afirmaba que el medicamento no está autorizado o comercializado en España, o que sus autorizaciones están revocadas o suspendidas, lo que no coincide con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-gefitinib-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 83716 | GEFITINIB SANDOZ 250 MG COMPRIMIDOS RECUBIERTOS CON PELCULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Sandoz Farmaceutica S.A. | Comercializada |
| 83851 | GEFITINIB TEVA 250 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Teva B.V. | Comercializada |
| 83986 | GEFITINIB GENTHON 250 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Genthon B.V. | Autorizada, no comercializada |
| 09526001 | IRESSA 250 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Astrazeneca Ab | Autorizada, no comercializada |
| 90537 | GEFITINIB EUGIA 250 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Eugia Pharma (Malta) Limited | Autorizada, no comercializada |
| 83606 | GEFITINIB ARISTO 250 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Aristo Pharma Iberia S.L. | Revocada |
| 84021 | GEFITINIB QILU 250 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Qilu Pharma Spain S.L. | Revocada |
| 84785 | GEFITINIB CIPLA 250 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Cipla Europe | Revocada |
| 1181321002 | GEFITINIB MYLAN 250 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Mylan Pharmaceuticals Limited | Revocada |
| 83984 | GEFITINIB ACCORD 250 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Accord Healthcare S.L.U. | Revocada |

Se muestran 10 de 11 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

---

<!-- review:begin es-lsmpc-20261225-gefitinib-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de GEFITINIB TEVA 250 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG (número de registro 83851), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Gefitinib está indicado en monoterapia para el tratamiento de pacientes adultos con cáncer de pulmón no microcítico (CPNM) localmente avanzado o metastásico con mutaciones activadoras de EGFR‑TK (ver sección 4.4).

Fuente: [GEFITINIB TEVA 250 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/83851/FT_83851.html), sección 4.1 Indicaciones terapéuticas; número de registro 83851; ficha técnica actualizada: 2024-03-20; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-gefitinib-1 -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Terapia dirigida (inhibidor de tirosina quinasa de EGFR), no citotóxico convencional |
| Riesgo de Mielosupresión | Consultar las advertencias y precauciones del prospecto |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Función hepática, función respiratoria (síntomas de enfermedad pulmonar intersticial) y vigilancia de toxicidad cutánea |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

---

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento** (no proviene del texto del prospecto): enfermedad hepática, enfermedad de la vesícula biliar, enfermedad pulmonar intersticial, fibrosis pulmonar y fibrosis pulmonar postinflamatoria.
- **Interacciones farmacológicas**: se identificaron 100 interacciones en total; las principales, de nivel moderado, son:
  - Antiácidos y antisecretores gástricos: famotidina, ranitidina, cimetidina, nizatidina y los inhibidores de la bomba de protones (omeprazol, esomeprazol, lansoprazol, dexlansoprazol, pantoprazol, rabeprazol).
  - Otros: aprepitant, claritromicina, dexametasona, naltrexona, miconazol, clotrimazol y troglitazona.
  - Con nivel desconocido: calcitriol y glimepirida.
- **Consideración específica**: la literatura recuperada para otras predicciones del mismo fármaco señala toxicidad cutánea, neumonitis/enfermedad pulmonar intersticial y prolongación del QT, aspectos a valorar en cualquier uso nuevo.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el puntaje del modelo (nivel L5), sin ensayos clínicos, literatura ni vínculo mecanístico demostrado, y la relación beneficio-riesgo de un inhibidor de EGFR oncológico en una condición generalmente benigna es desfavorable sin datos adicionales.

**Para avanzar se necesita:**
- Revisión bibliográfica dirigida sobre EGFR y fibromatosis gingival (modelos preclínicos).
- Datos detallados del mecanismo de acción y análisis del vínculo mecanístico con la nueva indicación.
- Información de seguridad del prospecto de la AEMPS (advertencias y contraindicaciones), actualmente no disponible.
- Evaluación de la compatibilidad de la vía de administración y de la viabilidad de una formulación o dosis adecuada para una condición no maligna.
- Comparación con alternativas terapéuticas ya establecidas para la fibromatosis gingival.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "Se muestran 5 de las 11 autorizaciones vigentes (todas de medicamentos con un único principio activo; no hay autorizaciones canceladas)" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Iressa (gefitinib) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=827d60e8-7e07-41b7-c28b-49ef1c4a5a41) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de GEFITINIB TEVA 250 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | Sección con fuente añadida | [GEFITINIB TEVA 250 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/83851/FT_83851.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

