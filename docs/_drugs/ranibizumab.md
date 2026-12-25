---
layout: default
title: Ranibizumab
parent: Solo predicción del modelo (L5)
nav_order: 682
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "RANIBIZUMAB"
predicted_indications: ["diabetes mellitus type 2 associated cataract", "craniostenosis cataract", "mature cataract", "tetanic cataract", "immature cataract", "nuclear senile cataract", "cortical cataract", "senile cataract", "hemorrhagic disease of newborn"]
description: "Ranibizumab: nueva indicación predicha, Diabetes mellitus type 2 associated cataract (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 16 (comercializadas: 9; autorizadas no comercializadas: 7)"
---

# Ranibizumab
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

## Ranibizumab: Diabetes mellitus type 2 associated cataract
{: .text-alpha }

## Resumen en Una Frase

Ranibizumab es un fragmento de anticuerpo anti-VEGF, utilizado originalmente para el tratamiento de la retinopatía diabética, el edema macular diabético y la degeneración macular.
El modelo TxGNN predice que podría ser efectivo para la **catarata asociada a diabetes mellitus tipo 2**,
con **19 publicaciones** identificadas en los datos compilados para esta indicación (ningún ensayo clínico registrado), entre ellas análisis de los ensayos RIDE/RISE y un ensayo aleatorizado del sistema de liberación por puerto en NPDR.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Diabetes mellitus type 2 associated cataract |
| Puntaje de Predicción TxGNN | 0.9999 |
| Nivel de Evidencia | L5 (con reservas, véase más abajo) |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 9 de 16; autorizadas no comercializadas: 7) |
| Número de Autorizaciones | 16 (comercializadas: 9) |
| Decisión Recomendada | Proceed with Guardrails |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Ranibizumab (traducción no oficial): «Los productos de ranibizumab se unen al sitio de unión al receptor de las formas activas del VEGF-A, incluida la forma escindida biológicamente activa de esta molécula, el VEGF110. Se ha demostrado que el VEGF-A provoca neovascularización y extravasación en modelos de angiogénesis ocular y de oclusión vascular, y se cree que contribuye a la fisiopatología de la DMAE neovascular, la NVC miópica, la RD, el EMD y el edema macular tras una OVR.» Texto original en inglés: "Ranibizumab products bind to the receptor binding site of active forms of VEGF-A, including the biologically active, cleaved form of this molecule, VEGF110. VEGF-A has been shown to cause neovascularization and leakage in models of ocular angiogenesis and vascular occlusion and is thought to contribute to pathophysiology of neovascular AMD, mCNV, DR, DME and macular edema following RVO." ([DailyMed: Nufymco (ranibizumab-leyk) prescribing information, Zydus Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=05ed75bc-ae21-480b-9be4-cbc51689dd8a), versión del 2026-11-05; consultado el 2026-11-19). Según la información conocida, ranibizumab es un fragmento de anticuerpo que inhibe el factor de crecimiento endotelial vascular A (VEGF-A). El VEGF impulsa la permeabilidad vascular y la neovascularización retiniana en la retinopatía diabética, y se han descrito niveles elevados de VEGF en vítreo y suero en esta enfermedad (PMID 36580154).

La indicación predicha es una forma de gravedad específica de una enfermedad que ya figura entre las indicaciones originales (retinopatía diabética y edema macular diabético). Por tanto, la predicción se sitúa en gran medida dentro del ámbito ya conocido del fármaco, y la novedad reside en el uso en un estadio concreto de la enfermedad (NPDR grave, antes de la progresión a retinopatía proliferativa).

**Advertencia sobre la evidencia:** no hay ensayos clínicos registrados para esta entrada. La asignación de nivel L1 se apoya en los títulos de la literatura (análisis post hoc de RIDE/RISE y el ensayo Pavilion con sistema de liberación por puerto en NPDR) y en conocimiento previo sobre los estudios RIDE/RISE y similares. Los datos a nivel de ensayo no se han aportado y deben verificarse con los textos completos antes de considerar el nivel L1 como confirmado.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para esta indicación.

## Evidencia de Literatura

Se listan las 10 publicaciones más relevantes (prioridad: ECA y análisis de ECA > revisiones y metaanálisis > observacionales).

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [40048178](https://pubmed.ncbi.nlm.nih.gov/40048178/) | 2025 | ECA | JAMA Ophthalmology | Ensayo Pavilion: sistema de liberación por puerto con ranibizumab frente a monitorización en NPDR sin edema macular |
| [32606578](https://pubmed.ncbi.nlm.nih.gov/32606578/) | 2020 | Análisis post hoc de ECA | Clinical Ophthalmology | Predictores de regresión temprana de la retinopatía diabética con ranibizumab en RIDE y RISE |
| [36774994](https://pubmed.ncbi.nlm.nih.gov/36774994/) | 2023 | Metaanálisis (post hoc de ECA de fase III) | Ophthalmology Retina | Relación entre la gravedad basal de la retinopatía y el tiempo hasta la resolución del edema macular con ranibizumab |
| [33966556](https://pubmed.ncbi.nlm.nih.gov/33966556/) | 2021 | Revisión | Expert Opin Biol Ther | Revisión de la eficacia de ranibizumab en retinopatía diabética |
| [42219053](https://pubmed.ncbi.nlm.nih.gov/42219053/) | 2026 | Revisión sistemática y metaanálisis | Eur J Pharmacol | Liberación sostenida de ranibizumab por puerto en retinopatía y edema macular diabéticos |
| [39673354](https://pubmed.ncbi.nlm.nih.gov/39673354/) | 2025 | Revisión sistemática y metaanálisis | Health Technol Assess | Fármacos anti-VEGF frente a fotocoagulación láser en retinopatía diabética |
| [40347224](https://pubmed.ncbi.nlm.nih.gov/40347224/) | 2025 | Revisión sistemática y análisis económico | Health Technol Assess | Evaluación económica de anti-VEGF frente a láser en retinopatía diabética |
| [28448655](https://pubmed.ncbi.nlm.nih.gov/28448655/) | 2017 | Análisis secundario de ECA | JAMA Ophthalmology | Cambio de la retinopatía a 2 años con aflibercept, bevacizumab y ranibizumab |
| [30234859](https://pubmed.ncbi.nlm.nih.gov/30234859/) | 2018 | Análisis de ECA (informe a 5 años) | Retina | Cambios en la gravedad de la retinopatía al tratar el edema macular con ranibizumab (DRCR.net Protocolo I) |
| [40969370](https://pubmed.ncbi.nlm.nih.gov/40969370/) | 2025 | Cohorte retrospectiva | Front Endocrinol | Nomograma de predictores de respuesta a anti-VEGF más láser en NPDR grave |

## Información de Mercado en España

Todas las autorizaciones son de principio activo único. El texto de la indicación aprobada no está disponible en los datos compilados.

<!-- review:begin es-lic-20261124b-ranibizumab-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Se listan 5 de las 11 autorizaciones vigentes (todas de principio activo único)." Corregido: se elimina la descripción de las filas de la tabla anterior y el número de autorizaciones; se conserva el resto del contenido. La tabla de Información de Mercado en España se genera desde el 2026-11-24 por programa a partir de los datos de CIMA (AEMPS); las cifras actuales están en el Resumen rápido y bajo la tabla. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261124b-ranibizumab-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1221691001 | XIMLUCI 10 MG/ML SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Stada Arzneimittel Ag | Comercializada |
| 1221673001 | RANIVISIO 10 MG/ML SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Midas Pharma Gmbh | Comercializada |
| 106374003IP | LUCENTIS 10 MG/ML SOLUCION INYECTABLE EN JERINGA PRECARGADA | SOLUCIÓN INYECTABLE | Novartis Europharm Limited | Comercializada |
| 1252012001 | RANLUSPEC 10 MG/ML SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Lupin Europe Gmbh | Comercializada |
| 1211572003 | BYOOVIZ 10 MG/ML SOLUCION INYECTABLE EN JERINGA PRECARGADA | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Samsung Bioepis Nl B.V. | Comercializada |
| 1231779002 | RIMMYRAH 10 MG/ML SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Qilu Pharma Spain S.L. | Comercializada |
| 1252012002 | RANLUSPEC 10 MG/ML SOLUCION INYECTABLE EN JERINGA PRECARGADA | SOLUCIÓN INYECTABLE | Lupin Europe Gmbh | Comercializada |
| 106374004 | LUCENTIS 10 MG/ML SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Novartis Europharm Limited | Comercializada |
| 106374003 | LUCENTIS 10 MG/ML SOLUCION INYECTABLE EN JERINGA PRECARGADA | SOLUCIÓN INYECTABLE | Novartis Europharm Limited | Comercializada |
| 1211572001 | BYOOVIZ 10 MG/ML SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Samsung Bioepis Nl B.V. | Autorizada, no comercializada |

Se muestran 10 de 16 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-ranibizumab-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de LUCENTIS 10 MG/ML SOLUCION INYECTABLE EN JERINGA PRECARGADA (número de registro 106374003), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Lucentis está indicado en adultos para:
> - El tratamiento de la degeneración macular asociada a la edad (DMAE) neovascular (exudativa)
> - El tratamiento de la alteración visual debida al edema macular diabético (EMD)
> - El tratamiento de la retinopatía diabética proliferativa (RDP)
> - El tratamiento de la alteración visual debida al edema macular secundario a la oclusión de la vena retiniana (OVR) (oclusión de la rama venosa retiniana u oclusión de la vena central retiniana)
> - El tratamiento de la alteración visual debida a neovascularización coroidea (NVC)

Fuente: [LUCENTIS 10 MG/ML SOLUCION INYECTABLE EN JERINGA PRECARGADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/106374003/FT_106374003.html), sección 4.1 Indicaciones terapéuticas; número de registro 106374003; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-ranibizumab-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones señaladas en el grafo de conocimiento** (no proceden del texto del prospecto): enfermedad infecciosa ocular y conjuntivitis.
- No se identificaron interacciones farmacológicas en la consulta realizada.

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
La indicación predicha se solapa en gran medida con las indicaciones ya conocidas del fármaco (retinopatía diabética y edema macular diabético), y la literatura incluye un ECA específico en NPDR y análisis de RIDE/RISE. Sin embargo, no hay ensayos registrados en los datos compilados y el nivel L1 depende de la verificación de los textos completos.

**Para avanzar se necesita:**
- Verificar con los textos completos los datos de los ensayos RIDE/RISE y Pavilion que sustentan el nivel L1.
- Obtener el texto de indicaciones aprobadas y las advertencias y contraindicaciones del prospecto de la AEMPS.
- Disponer de datos de mecanismo de acción desde DrugBank.
- Definir criterios de gravedad del paciente y un plan de monitorización de seguridad ocular (p. ej., infecciones oculares, inflamación intraocular, presión intraocular).

## Otras Indicaciones Predichas (Resumen)

Las demás predicciones del modelo tienen evidencia débil o ausente y se recomienda **Hold**:

| Indicación Predicha | Nivel de Evidencia | Comentario |
|------|------|------|
| Catarata asociada a diabetes mellitus tipo 2 | L4 | La literatura trata el edema macular diabético, no la catarata; evidencia indirecta |
| Catarata madura | L4 | Estudio de cirugía combinada con inyección de ranibizumab; uso en contexto quirúrgico, no tratamiento de la catarata |
| Catarata cortical | L4 | Literatura sobre edema macular; un caso clínico de síndrome de bloqueo capsular tras ranibizumab sugiere una señal de seguridad |
| Catarata senil | L4 | Estudios de citocinas en humor acuoso en otras enfermedades; sin evidencia de beneficio |
| Enfermedad hemorrágica del recién nacido | L4 | Los dos ensayos vinculados (uno retirado con 0 inscritos, otro de fase 1/2 en CNV) no evalúan esta indicación; probable artefacto por similitud de nombre |
| Craneoestenosis con catarata, catarata tetánica, catarata inmadura, catarata nuclear senil | L5 | Solo predicción del modelo, sin racional mecanístico ni estudios |

Nota: el caso de epistaxis en telangiectasia hemorrágica hereditaria (NCT01406639, retirado) podría merecer una evaluación independiente como indicación propia.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Nufymco (ranibizumab-leyk) prescribing information, Zydus Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=05ed75bc-ae21-480b-9be4-cbc51689dd8a) |
| 2026-11-24 | Eliminado: descripción de la tabla anterior y número de autorizaciones; se conserva el resto | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de LUCENTIS 10 MG/ML SOLUCION INYECTABLE EN JERINGA PRECARGADA | Sección con fuente añadida | [LUCENTIS 10 MG/ML SOLUCION INYECTABLE EN JERINGA PRECARGADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/106374003/FT_106374003.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

