---
layout: default
title: Ciprofloxacino
parent: Solo predicción del modelo (L5)
nav_order: 237
evidence_level: L5
indication_count: 9
drugbank_id: DB00537
monitor_inn: "Ciprofloxacin"
predicted_indications: ["diffuse scleroderma", "hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease", "punctate epithelial keratoconjunctivitis", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy"]
last_modified_at: 2026-12-25
description: "Ciprofloxacino: nueva indicación predicha, Esclerodermia difusa (diffuse scleroderma) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: al menos 20"
---

# Ciprofloxacino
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

## Ciprofloxacino: Esclerodermia difusa (diffuse scleroderma)
{: .text-alpha }

## Resumen en Una Frase

Ciprofloxacino es un antibiótico de la clase de las fluoroquinolonas, con numerosas autorizaciones en España.
El modelo TxGNN predice que podría ser efectivo para **esclerodermia difusa (diffuse scleroderma)**,
pero por ahora solo se dispone de **2 publicaciones** indirectas o preliminares y **ningún ensayo clínico** registrado que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Esclerodermia difusa (diffuse scleroderma) |
| Puntaje de Predicción TxGNN | 0.9987 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 13; revocadas o suspendidas: 7) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Ciprofloxacino (traducción no oficial): «El ciprofloxacino pertenece a la clase de agentes antibacterianos de las fluoroquinolonas. […] La acción bactericida del ciprofloxacino se debe a la inhibición de las enzimas topoisomerasa II (ADN girasa) y topoisomerasa IV (ambas topoisomerasas de tipo II), que son necesarias para la replicación, la transcripción, la reparación y la recombinación del ADN bacteriano.» Texto original en inglés: "Ciprofloxacin is a member of the fluoroquinolone class of antibacterial agents. […] The bactericidal action of ciprofloxacin results from inhibition of the enzymes topoisomerase II (DNA gyrase) and topoisomerase IV (both Type II topoisomerases), which are required for bacterial DNA replication, transcription, repair, and recombination." ([DailyMed: Ciprofloxacin In Dextrose (ciprofloxacin) prescribing information, ProPharma Distribution](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=42c758be-4d44-018a-e063-6294a90ae041), versión del 2025-11-04; consultado el 2026-12-21). Se sabe que es un antibiótico fluoroquinolónico de uso sistémico y local (oral, intravenoso, ótico y oftálmico), y su eficacia antibacteriana está bien establecida.

La literatura aporta dos vías de plausibilidad. Por un lado, un estudio publicado en 2010 (PMID 20507401) evaluó ciprofloxacino oral como posible agente antifibrótico en la piel de pacientes con esclerodermia; la clasificación disponible lo describe como un estudio preclínico o clínico pequeño, y el resumen disponible está truncado. Por otro lado, como antibiótico puede tratar el sobrecrecimiento bacteriano del intestino delgado (SIBO), una complicación digestiva frecuente de la esclerosis sistémica (PMID 7728404).

El beneficio por SIBO sería sintomático y no modificaría la enfermedad. Además, el puntaje del modelo es muy alto, pero no está respaldado por datos clínicos sólidos: la evidencia es indirecta o preliminar.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [20507401](https://pubmed.ncbi.nlm.nih.gov/20507401/) | 2010 | Estudio clínico pequeño / preclínico | The Journal of Dermatology | Evalúa la utilidad de ciprofloxacino oral como antifibrótico en la piel de pacientes con esclerodermia; el resumen disponible menciona un ensayo controlado, doble ciego y aleatorizado, pero está truncado y no muestra resultados |
| [7728404](https://pubmed.ncbi.nlm.nih.gov/7728404/) | 1995 | Observacional / diagnóstico | British Journal of Rheumatology | 24 pacientes con esclerosis sistémica y síntomas de malabsorción estudiados por sobrecrecimiento bacteriano del intestino delgado, con evaluación de los resultados del tratamiento |

## Información de Mercado en España

Los datos de autorizaciones son una lista parcial (al menos 20 autorizaciones; la lista puede estar incompleta). El texto de indicación aprobada no figura en los registros locales.

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 62709 | CIPROFLOXACINO PENSA 500 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Towa Pharmaceutical S.A. | Comercializada |
| 61521 | SEPTOCIPRO ÓTICO 1 MG GOTAS ÓTICAS EN SOLUCIÓN EN ENVASE UNIDOSIS | GOTAS ÓTICAS EN SOLUCIÓN | Neuraxpharm Spain S.L.U. | Comercializada |
| 80160 | CIPROFLOXACINO AUROVITAS 500 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Aurovitas Spain, S.A.U. | Comercializada |
| 80159 | CIPROFLOXACINO AUROVITAS 250 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Aurovitas Spain, S.A.U. | Comercializada |
| 62646 | CIPROFLOXACINO NORMON 2 mg/ml SOLUCION PARA PERFUSION EFG | SOLUCIÓN PARA PERFUSIÓN | Laboratorios Normon S.A. | Comercializada |
| 62300 | CIPROFLOXACINO NORMON 500 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Normon S.A. | Comercializada |
| 62708 | CIPROFLOXACINO VIR 500 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Industria Quimica Y Farmaceutica Vir S.A. | Comercializada |
| 64027 | DORIMAN 250 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Industria Quimica Y Farmaceutica Vir S.A. | Comercializada |
| 80161 | CIPROFLOXACINO AUROVITAS 750 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Aurovitas Spain, S.A.U. | Comercializada |
| 64028 | DORIMAN 500 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Industria Quimica Y Farmaceutica Vir S.A. | Comercializada |

Se muestran 10 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-ciprofloxacino-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de CIPROFLOXACINO NORMON 2 mg/ml SOLUCION PARA PERFUSION EFG (número de registro 62646), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Ciprofloxacino solución para perfusión está indicado en el tratamiento de las siguientes infecciones (ver secciones 4.4 y 5.1).
> Antes de empezar el tratamiento, se debe prestar atención especial a la información disponible sobre la resistencia a ciprofloxacino.

Fuente: [CIPROFLOXACINO NORMON 2 mg/ml SOLUCION PARA PERFUSION EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/62646/FT_62646.html), sección 4.1 Indicaciones terapéuticas; número de registro 62646; ficha técnica actualizada: 2026-10-01; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-ciprofloxacino-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No hay ensayos clínicos registrados y las dos publicaciones disponibles son preliminares o indirectas (un estudio pequeño sobre efecto antifibrótico cuyo resultado no consta y un estudio sobre SIBO, que sería un beneficio solo sintomático). El puntaje alto del modelo no basta por sí solo para avanzar.

**Para avanzar se necesita:**
- Acceder al texto completo del estudio de 2010 (PMID 20507401) para verificar su diseño, resultados y calidad
- Ensayos controlados y aleatorizados específicos en esclerodermia difusa, con variables antifibróticas (por ejemplo, la puntuación cutánea)
- Datos del mecanismo de acción y de su relación con la fibrosis
- Revisión de las advertencias y contraindicaciones del prospecto de AEMPS, que no están disponibles en los datos compilados
- Evaluación de seguridad a largo plazo en esta población, considerando los efectos adversos conocidos de las fluoroquinolonas

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Ciprofloxacin In Dextrose (ciprofloxacin) prescribing information, ProPharma Distribution](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=42c758be-4d44-018a-e063-6294a90ae041) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Ciprofloxacin In Dextrose (ciprofloxacin) prescribing information, ProPharma Distribution](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=42c758be-4d44-018a-e063-6294a90ae041) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de CIPROFLOXACINO NORMON 2 mg/ml SOLUCION PARA PERFUSION EFG | Sección con fuente añadida | [CIPROFLOXACINO NORMON 2 mg/ml SOLUCION PARA PERFUSION EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/62646/FT_62646.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

