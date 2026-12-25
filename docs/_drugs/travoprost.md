---
layout: default
title: Travoprost
parent: Solo predicción del modelo (L5)
nav_order: 818
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "TRAVOPROST"
predicted_indications: ["visceral calciphylaxis", "arterial thoracic outlet syndrome", "venous thoracic outlet syndrome", "neurogenic thoracic outlet syndrome", "vascular disease", "angiodysplasia of stomach", "blue toe syndrome", "idiopathic spontaneous coronary artery dissection", "lymphangiectasis", "hemangioendothelioma"]
description: "Travoprost: nueva indicación predicha, Visceral calciphylaxis (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 18 (comercializadas: 9; autorizadas no comercializadas: 2)"
---

# Travoprost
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

## Travoprost: Visceral calciphylaxis
{: .text-alpha }

## Resumen en Una Frase

Travoprost es un análogo de la prostaglandina F2-alfa que se utiliza en colirio para el tratamiento del glaucoma de ángulo abierto y la hipertensión ocular.
El modelo TxGNN predice que podría ser efectivo para **enfermedad vascular**, pero ningún ensayo ni publicación lo prueba: los **10 ensayos clínicos** y las **20 publicaciones** recuperados tratan sobre glaucoma y sus efectos secundarios oculares.
La evidencia que respalda esta nueva indicación es, por tanto, únicamente la predicción del modelo.

> **Nota sobre la selección de la indicación:** la primera predicción del listado es *calcifilaxis visceral* (puntaje 1,0000), pero no tiene ensayos ni literatura asociados. Este informe se centra en *enfermedad vascular* (puesto 5), la única predicción con ensayos y literatura recuperados, aunque en realidad no respaldan la nueva indicación. Al final se resumen las demás predicciones.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Visceral calciphylaxis |
| Puntaje de Predicción TxGNN | 1.0000 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 9 de 18; autorizadas no comercializadas: 2; revocadas o suspendidas: 7) |
| Número de Autorizaciones | 18 (comercializadas: 9) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Travoprost (traducción no oficial): «El ácido libre de travoprost, un análogo de prostaglandina, es un agonista selectivo del receptor prostanoide FP que, según se cree, reduce la PIO al aumentar el flujo de salida uveoescleral. En este momento se desconoce el mecanismo de acción exacto.» Texto original en inglés: "Travoprost free acid, a prostaglandin analog is a selective FP prostanoid receptor agonist, which is believed to reduce IOP by increasing uveoscleral outflow. The exact mechanism of action is unknown at this time." ([DailyMed: Travoprost Ophthalmic Soluton (travoprost) prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=498a376e-a74e-48d8-a022-ad15a1ecadb5), versión del 2026-09-28; consultado el 2026-11-19). Según la información conocida, travoprost es un análogo de la prostaglandina F2-alfa que actúa sobre los receptores FP y reduce la presión intraocular al aumentar el drenaje uveoescleral. Su eficacia en glaucoma e hipertensión ocular está bien establecida.

La relación con la enfermedad vascular es débil. La coincidencia parece deberse a términos vasculares presentes en los estudios (hiperemia conjuntival, diámetro vascular retiniano, flujo sanguíneo coroideo), no a un uso terapéutico en enfermedad vascular. El único estudio relacionado farmacodinámicamente es NCT00308945, una medición fisiológica en 20 pacientes con glaucoma que no demuestra beneficio terapéutico.

Un obstáculo adicional es la vía de administración. Todas las presentaciones autorizadas son colirios, con exposición sistémica mínima, lo que dificulta extrapolar el efecto a enfermedades vasculares sistémicas. La compatibilidad de vías de administración no está evaluada.

## Evidencia de Ensayos Clínicos

Ningún ensayo evalúa travoprost en enfermedad vascular. Todos corresponden a glaucoma o hipertensión ocular.

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00308945](https://clinicaltrials.gov/study/NCT00308945) | Fase 4 | Completado | 20 | Travoprost vs latanoprost sobre diámetro vascular retiniano y flujo coroideo en glaucoma; es el más cercano al mecanismo vascular, sin beneficio terapéutico demostrado |
| [NCT00293800](https://clinicaltrials.gov/study/NCT00293800) | Fase 3 | Completado | 173 | Seguridad y eficacia de una terapia en glaucoma de ángulo abierto o hipertensión ocular |
| [NCT00293761](https://clinicaltrials.gov/study/NCT00293761) | Fase 3 | Completado | 109 | Seguridad y eficacia de una terapia en glaucoma de ángulo abierto o hipertensión ocular |
| [NCT00293787](https://clinicaltrials.gov/study/NCT00293787) | Fase 3 | Completado | 156 | Seguridad y eficacia de una terapia en glaucoma de ángulo abierto o hipertensión ocular |
| [NCT00672997](https://clinicaltrials.gov/study/NCT00672997) | Fase 3 | Completado | 301 | Combinación travoprost/timolol sin cloruro de benzalconio frente a la formulación con conservante |
| [NCT00760539](https://clinicaltrials.gov/study/NCT00760539) | Fase 3 | Completado | 87 | Mismo diseño que el anterior, realizado en Japón |
| [NCT02140060](https://clinicaltrials.gov/study/NCT02140060) | Fase 2 | Completado | 327 | Prueba de concepto de 6 semanas de travoprost/brinzolamida en combinación fija para reducir la presión intraocular |
| [NCT02136589](https://clinicaltrials.gov/study/NCT02136589) | Fase 4 | Completado | 40 | Efecto de un AINE sobre la hiperemia conjuntival inducida por travoprost y la reducción de la presión intraocular |
| [NCT01510145](https://clinicaltrials.gov/study/NCT01510145) | Fase 4 | Completado | 191 | Travoprost sin BAK en pacientes que cambian desde latanoprost por problemas de tolerabilidad |
| [NCT00047554](https://clinicaltrials.gov/study/NCT00047554) | N/A | Terminado | 336 | Estudio de seguridad de 5 años sobre cambios de pigmentación del iris con Travatan |

## Evidencia de Literatura

Ninguna publicación evalúa travoprost en enfermedad vascular. Se priorizan revisiones sistemáticas y metaanálisis.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [25867658](https://pubmed.ncbi.nlm.nih.gov/25867658/) | 2015 | Revisión sistemática y metaanálisis | Curr Med Res Opin | Eficacia y tolerabilidad de combinaciones fijas de prostaglandina y timolol |
| [22167538](https://pubmed.ncbi.nlm.nih.gov/22167538/) | 2012 | Metaanálisis | Eur J Ophthalmol | Reducción de la presión intraocular y tolerabilidad de las combinaciones fijas prostaglandina-timolol |
| [23231442](https://pubmed.ncbi.nlm.nih.gov/23231442/) | 2013 | Revisión sistemática y metaanálisis | J Ocul Pharmacol Ther | Combinaciones fijas y no fijas de análogos de prostaglandina con timolol en glaucoma de ángulo abierto |
| [19019922](https://pubmed.ncbi.nlm.nih.gov/19019922/) | 2009 | Metaanálisis de ECA | Br J Ophthalmol | Hiperemia conjuntival con latanoprost frente a travoprost y bimatoprost |
| [31335731](https://pubmed.ncbi.nlm.nih.gov/31335731/) | 2019 | Revisión | Medicine | Protocolo para evaluar la eficacia de travoprost en glaucoma |
| [12648301](https://pubmed.ncbi.nlm.nih.gov/12648301/) | 2003 | Revisión | J Ocul Pharmacol Ther | Hiperemia conjuntival con prostaglandinas tópicas; aparece hasta en el 50% de los pacientes tratados con travoprost |
| [21878000](https://pubmed.ncbi.nlm.nih.gov/21878000/) | 2011 | Revisión | Curr Med Res Opin | Equilibrio entre eficacia y tolerabilidad de los análogos de prostaglandina en glaucoma primario de ángulo abierto |
| [40718639](https://pubmed.ncbi.nlm.nih.gov/40718639/) | 2025 | Revisión | Int J Nanomedicine | Sistemas nanomédicos de liberación de fármacos oftálmicos |
| [24070367](https://pubmed.ncbi.nlm.nih.gov/24070367/) | 2013 | Estudio aleatorizado prospectivo | J Ocul Pharmacol Ther | Bimatoprost 0,01% frente a travoprost/timolol en pacientes previamente tratados con latanoprost y timolol |
| [19107053](https://pubmed.ncbi.nlm.nih.gov/19107053/) | 2008 | Reporte de caso | J Fr Ophtalmol | Efusión uveal inducida por travoprost tópico en un paciente con síndrome de Sturge-Weber-Krabbe (evento adverso) |

## Información de Mercado en España

Los datos compilados no incluyen el texto de la indicación aprobada.

<!-- review:begin es-lic-20261105-travoprost-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Se muestran 5 de las 18 autorizaciones vigentes, todas de monofármaco y en forma de colirio. Los datos compilados no incluyen el texto de la indicación aprobada." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-travoprost-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 79302 | TRAVOPROST ABAMED 40 MICROGRAMOS/ML COLIRIO EN SOLUCION | COLIRIO EN SOLUCIÓN | Qualix Pharma S.L. | Comercializada |
| 79222 | TRAVOPROST RAFARM 40 MICROGRAMOS/ML COLIRIO EN SOLUCION | COLIRIO EN SOLUCIÓN | Rafarm S.A. | Comercializada |
| 79133 | TRAVOPROST STADA 40 MICROGRAMOS/ML COLIRIO EN SOLUCION | COLIRIO EN SOLUCIÓN | Laboratorio Stada S.L. | Comercializada |
| 86208 | VISUTRAX 40 MICROGRAMOS/ML COLIRIO EN SOLUCION EN ENVASE UNIDOSIS | COLIRIO EN SOLUCIÓN | Visufarma S.P.A. | Comercializada |
| 01199001IP2 | TRAVATAN 40 MICROGRAMOS/ML COLIRIO EN SOLUCION | COLIRIO EN SOLUCIÓN | Novartis Europharm Limited | Comercializada |
| 82673 | SINETRAV 40 MICROGRAMOS/ML COLIRIO EN SOLUCION | COLIRIO EN SOLUCIÓN | Horus Pharma | Comercializada |
| 101199003 | TRAVATAN 40 MICROGRAMOS/ML COLIRIO EN SOLUCION | COLIRIO EN SOLUCIÓN | Novartis Europharm Limited | Comercializada |
| 85999 | TRAGLASIN 40 MICROGRAMOS/ML COLIRIO EN SOLUCION EN ENVASE UNIDOSIS | COLIRIO EN SOLUCIÓN EN ENVASE UNIDOSIS | Omnivision Gmbh | Comercializada |
| 01199001IP | TRAVATAN 40 MICROGRAMOS/ML COLIRIO EN SOLUCION | COLIRIO EN SOLUCIÓN | Novartis Europharm Limited | Comercializada |
| 01199001 | TRAVATAN 40 MICROGRAMOS/ML COLIRIO EN SOLUCION | COLIRIO EN SOLUCIÓN | Novartis Europharm Limited | Autorizada, no comercializada |

Se muestran 10 de 18 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-travoprost-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de VISUTRAX 40 MICROGRAMOS/ML COLIRIO EN SOLUCION EN ENVASE UNIDOSIS (número de registro 86208), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Reducción de la presión intraocular elevada en pacientes adultos con hipertensión ocular o glaucoma de ángulo abierto (ver sección 5.1).
> Reducción de la presión intraocular elevada en pacientes pediátricos desde 2 meses hasta &lt; 18 años de edad con hipertensión ocular o glaucoma pediátrico (ver sección 5.1).

Fuente: [VISUTRAX 40 MICROGRAMOS/ML COLIRIO EN SOLUCION EN ENVASE UNIDOSIS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/86208/FT_86208.html), sección 4.1 Indicaciones terapéuticas; número de registro 86208; ficha técnica actualizada: 2024-08-07; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-travoprost-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no según prospecto):** uveítis, enfermedad del iris, enfermedad del cuerpo ciliar, panuveítis, iritis, edema macular quístico y edema macular retiniano.
- **Interacciones farmacológicas:** se identificaron 49 posibles interacciones, todas con nivel de gravedad desconocido. Entre las principales figuran calcitriol, pantoprazol, sucralfato, morfina, metformina, omeprazol, prednisona, prednisolona, simvastatina y ácido acetilsalicílico.
- **Señal de seguridad adicional:** un reporte de caso describe efusión uveal con desprendimiento de retina exudativo inducido por travoprost tópico en un paciente con síndrome de Sturge-Weber-Krabbe, un síndrome de malformación vascular (PMID 19107053).
- **Efectos adversos oculares frecuentes en la literatura:** hiperemia conjuntival y cambios de pigmentación del iris.

Las advertencias y contraindicaciones del prospecto de la AEMPS no están disponibles; consultar el prospecto para completar la información de seguridad.

## Otras Predicciones del Modelo

Todas las predicciones restantes tienen nivel de evidencia L5 (solo predicción del modelo) y recomendación Hold, salvo la última, que es L4.

| Puesto | Indicación Predicha | Puntaje TxGNN | Evidencia |
|------|------|------|------|
| 1 | Calcifilaxis visceral | 1,0000 | Sin ensayos ni literatura |
| 2 | Síndrome del opérculo torácico arterial | 1,0000 | Sin ensayos ni literatura |
| 3 | Síndrome del opérculo torácico venoso | 1,0000 | Sin ensayos ni literatura |
| 4 | Síndrome del opérculo torácico neurogénico | 1,0000 | Sin ensayos ni literatura |
| 6 | Angiodisplasia de estómago | 1,0000 | Sin ensayos ni literatura |
| 7 | Síndrome del dedo azul | 1,0000 | Sin ensayos ni literatura |
| 8 | Disección coronaria espontánea idiopática | 1,0000 | Sin ensayos ni literatura |
| 9 | Linfangiectasia | 1,0000 | Sin ensayos ni literatura |
| 10 | Hemangioendotelioma | 1,0000 | L5: un reporte de caso que describe un evento adverso, no un beneficio |

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción de enfermedad vascular se basa únicamente en el modelo (L5): ningún ensayo ni publicación evalúa travoprost en esta indicación, y el puntaje tan alto no sustituye la evidencia clínica. Además, la formulación disponible es un colirio con exposición sistémica mínima, y existe una señal de seguridad en pacientes con malformaciones vasculares.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (DrugBank) y un análisis mecanístico del vínculo entre la activación de receptores FP y la patología vascular.
- Definir con precisión qué enfermedad vascular se pretende tratar, ya que el término es muy amplio.
- Obtener las advertencias y contraindicaciones del prospecto de la AEMPS, bloqueantes para el cribado de seguridad.
- Evaluar la compatibilidad de vías de administración, ya que solo hay colirios autorizados.
- Estudios preclínicos o exploratorios que sustenten la hipótesis antes de plantear ensayos clínicos.
- Clasificar la gravedad de las interacciones farmacológicas, hoy todas desconocidas.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "Se muestran 5 de las 18 autorizaciones vigentes, todas de monofármaco y en forma de colirio" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Travoprost Ophthalmic Soluton (travoprost) prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=498a376e-a74e-48d8-a022-ad15a1ecadb5) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de VISUTRAX 40 MICROGRAMOS/ML COLIRIO EN SOLUCION EN ENVASE UNIDOSIS | Sección con fuente añadida | [VISUTRAX 40 MICROGRAMOS/ML COLIRIO EN SOLUCION EN ENVASE UNIDOSIS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/86208/FT_86208.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

