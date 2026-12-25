---
layout: default
title: Clotrimazol
parent: Solo predicción del modelo (L5)
nav_order: 263
evidence_level: L5
indication_count: 2
drugbank_id: DB00257
monitor_inn: "Clotrimazole"
predicted_indications: ["acne (disease)", "postmenopausal atrophic vaginitis"]
last_modified_at: 2026-12-25
description: "Clotrimazol: nueva indicación predicha, Acné (acne (disease)) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: al menos 20"
---

# Clotrimazol
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **2** 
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

## Clotrimazol: Acné (acne (disease))
{: .text-alpha }

## Resumen en Una Frase

Clotrimazol es un antifúngico de tipo imidazol, comercializado en España en formas cutáneas, vaginales y óticas. El modelo TxGNN predice que podría ser efectivo para **Acné (acne (disease))**, pero la evidencia es muy limitada: **1 ensayo clínico** de baja relevancia (una combinación de tres fármacos, suspendido) y **ninguna publicación** que lo respalde.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Acné (acne (disease)) |
| Puntaje de Predicción TxGNN | 0.9986 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 18; autorizadas no comercializadas: 2) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Clotrimazol (traducción no oficial): «El clotrimazol es un agente antifúngico de amplio espectro que inhibe el crecimiento de levaduras patógenas al alterar la permeabilidad de las membranas celulares. La acción del clotrimazol es fungistática a concentraciones del fármaco de hasta 20 mcg/mL y puede ser fungicida in vitro contra Candida albicans y otras especies del género Candida a concentraciones más altas.» Texto original en inglés: "Clotrimazole is a broad-spectrum antifungal agent that inhibits the growth of pathogenic yeasts by altering the permeability of cell membranes. The action of clotrimazole is fungistatic at concentrations of drug up to 20 mcg/mL and may be fungicidal in vitro against Candida albicans and other species of the genus Candida at higher concentrations." ([DailyMed: clotrimazole prescribing information, Padagis US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3f57ef51-8202-4d0b-95a8-d2df468b8d9a), versión del 2022-05-31; consultado el 2026-12-22). Según el conocimiento farmacológico general, clotrimazol es un antifúngico imidazólico que inhibe la síntesis de ergosterol a través de la enzima lanosterol 14-alfa-desmetilasa.

El vínculo mecanístico con el acné es **débil y no demostrado**. El acné depende sobre todo de la hiperqueratinización folicular, la producción de sebo, la colonización por *Cutibacterium acnes* y la inflamación. Ninguno de estos procesos es una diana establecida de clotrimazol. Cualquier actividad antibacteriana limitada tendría que verificarse frente a *C. acnes*.

Existe una posible confusión clínica. La foliculitis por *Malassezia* puede parecerse al acné y responder a antifúngicos, pero es una enfermedad distinta. Por ello, la puntuación alta del modelo debe interpretarse como una hipótesis que requiere validación, no como una prueba de eficacia.

---

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT01244256](https://clinicaltrials.gov/study/NCT01244256) | Fase 2/3 | Suspendido | 80 | Compara la eficacia de una crema que combina beclometasona, gentamicina y clotrimazol en pacientes con dermatosis contaminada y lesiones simétricas bilaterales. No hay resultados publicados. |

**Valoración:** la relevancia de este ensayo es baja. Evalúa una combinación, por lo que no permite aislar el efecto de clotrimazol. El título no muestra con claridad que el acné sea la condición estudiada. Además, los corticoides tópicos como la beclometasona pueden provocar o empeorar el acné. El ensayo no aporta evidencia de eficacia para esta indicación.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

---

## Información de Mercado en España

Se listan 5 de las autorizaciones registradas.

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 11003-29-03-1999 | GINE-CANESTEN 20 MG/G CREMA VAGINAL | CREMA VAGINAL | Bayer Hellas Α.Β.Ε.Ε. | Comercializada |
| 90227 | CLOTIC 10 MG/ML GOTAS OTICAS EN SOLUCION EN ENVASE UNIDOSIS | GOTAS ÓTICAS EN SOLUCIÓN EN ENVASE UNIDOSIS | Laboratorios Salvat S.A. | Comercializada |
| 56755 | GINE-CANESTEN 500 mg COMPRIMIDO VAGINAL | COMPRIMIDO VAGINAL | Bayer Hispania S.L. | Comercializada |
| 52626 | CANESTEN 10 mg/g CREMA | CREMA | Bayer Hispania S.L. | Comercializada |
| 56825 | GINE-CANESTEN 20 mg/g CREMA VAGINAL | CREMA VAGINAL | Bayer Hispania S.L. | Comercializada |
| 52624 | GINE-CANESTEN 100 mg COMPRIMIDOS VAGINALES | COMPRIMIDO VAGINAL | Bayer Hispania S.L. | Comercializada |
| 62221 | CLOTRIMAZOL CANESMED 10 mg/g CREMA EFG | CREMA | Bayer Hispania S.L. | Comercializada |
| 78414 | GINE-CANESTEN 500 MG CAPSULA VAGINAL BLANDA | CÁPSULA VAGINAL BLANDA | Bayer Hispania S.L. | Comercializada |
| 253139829031999 | GINE-CANESTEN 500 MG COMPRIMIDO VAGINAL | COMPRIMIDO VAGINAL | Bayer Hellas Α.Β.Ε.Ε. | Comercializada |
| 253139829031999IP | GINE-CANESTEN 500 MG COMPRIMIDO VAGINAL | COMPRIMIDO VAGINAL | Bayer Hellas Α.Β.Ε.Ε. | Comercializada |
| 52625 | CANESTEN 10 mg/ml SOLUCION PARA PULVERIZACION CUTANEA | SOLUCIÓN PARA PULVERIZACIÓN CUTÁNEA | Bayer Hispania S.L. | Comercializada |
| 62219 | CLOTRIMAZOL GINE-CANESMED 500 MG COMPRIMIDO VAGINAL EFG | COMPRIMIDO VAGINAL | Bayer Hispania S.L. | Comercializada |
| 62220 | CLOTRIMAZOL GINE-CANESMED 20 MG/G CREMA VAGINAL EFG | CREMA VAGINAL | Bayer Hispania S.L. | Comercializada |
| 56826 | CANESTEN 10 mg/g POLVO CUTANEO | POLVO CUTÁNEO | Bayer Hispania S.L. | Comercializada |
| 11003-29-03-1999IP1 | GINE-CANESTEN 20 MG/G CREMA VAGINAL | CREMA VAGINAL | Bayer Hellas Α.Β.Ε.Ε. | Comercializada |
| 69680 | CANESPIE CLOTRIMAZOL 10 mg/g CREMA | CREMA | Bayer Hispania S.L. | Comercializada |
| 1100329031999IP2 | GINE-CANESTEN 20 MG/G CREMA VAGINAL | CREMA VAGINAL | Bayer Hellas S.A. | Comercializada |
| 82837 | CLOTRIMAZOL NUTRA ESSENTIAL 10 MG/G ESPUMA CUTANEA | ESPUMA CUTÁNEA | Farmalider S.A. | Comercializada |
| 91091 | CLOTRIMAZOL LAPHYSAN 10 MG/G CREMA | CREMA | Laphysan S.A.U. | Autorizada, no comercializada |
| 91090 | CLOTRIMAZOL LAPHYSAN 20 MG/G CREMA VAGINAL | CREMA VAGINAL | Laphysan S.A.U. | Autorizada, no comercializada |

Se muestran las 20 autorizaciones con este principio activo recogidas en los datos de CIMA (AEMPS) para este informe; primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

---

<!-- review:begin es-lsmpc-20261225-clotrimazol-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de GINE-CANESTEN 500 MG CAPSULA VAGINAL BLANDA (número de registro 78414), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento de la candidiasis vulvovaginal no complicada (ver sección 4.4) Deben tenerse en cuenta las recomendaciones oficiales sobre el uso adecuado de agentes antifúngicos.

Fuente: [GINE-CANESTEN 500 MG CAPSULA VAGINAL BLANDA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/78414/FT_78414.html), sección 4.1 Indicaciones terapéuticas; número de registro 78414; ficha técnica actualizada: 2026-03-25; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-clotrimazol-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción del modelo es la única base actual. El único ensayo registrado es una combinación suspendida, sin resultados y sin relación clara con el acné. No hay publicaciones, y el vínculo mecanístico es débil.

**Para avanzar se necesita:**
- Datos del mecanismo de acción y de la actividad de clotrimazol frente a *Cutibacterium acnes* y la inflamación folicular (estudios preclínicos).
- Revisión de la ficha técnica de la AEMPS para completar advertencias y contraindicaciones, hoy sin datos.
- Estudios clínicos de clotrimazol como único principio activo, con el acné como objetivo directo.
- Confirmar la compatibilidad de las vías de administración y las formulaciones disponibles con la indicación propuesta.
- Descartar que el efecto observado corresponda a foliculitis por *Malassezia* y no a acné.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de GINE-CANESTEN 500 MG CAPSULA VAGINAL BLANDA | Sección con fuente añadida | [GINE-CANESTEN 500 MG CAPSULA VAGINAL BLANDA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/78414/FT_78414.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

