---
layout: default
title: Icatibant
parent: Solo predicción del modelo (L5)
nav_order: 401
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
monitor_inn: "icatibant"
predicted_indications: ["serpinopathy with toxic serpin polymerization", "pseudo-von Willebrand disease", "primary release disorder of platelets", "immune-mediated necrotizing myopathy", "antisynthetase syndrome", "Glanzmann thrombasthenia"]
description: "Icatibant: nueva indicación predicha, Serpinopathy with toxic serpin polymerization (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 13 (comercializadas: 4; autorizadas no comercializadas: 5)"
---

# Icatibant
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **6** 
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

## Icatibant: Serpinopathy with toxic serpin polymerization
{: .text-alpha }

## Resumen en Una Frase

Icatibant es un antagonista del receptor B2 de bradicinina, utilizado originalmente para el tratamiento del angioedema hereditario (incluido el asociado a deficiencia de C1 inhibidor).
El modelo TxGNN predice que podría ser efectivo para la **deficiencia de inhibidor de C1**, una indicación que coincide con su uso ya aprobado, por lo que funciona más como validación del modelo que como reposicionamiento real.
Esta dirección está respaldada por **11 ensayos clínicos** y **20 publicaciones** en los datos compilados para este informe.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Serpinopathy with toxic serpin polymerization |
| Puntaje de Predicción TxGNN | 0.9999 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 4 de 13; autorizadas no comercializadas: 5; revocadas o suspendidas: 4) |
| Número de Autorizaciones | 13 (comercializadas: 4) |
| Decisión Recomendada | Proceed with Guardrails |

> Nota: los datos de las autorizaciones españolas no incluyen el texto de indicación aprobada.

## Por qué es Razonable esta Predicción

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Icatibant (traducción no oficial): «El icatibant es un antagonista competitivo selectivo del receptor B2 de bradicinina, con una afinidad similar a la de la bradicinina. El angioedema hereditario se debe a la ausencia o disfunción del inhibidor de la C1-esterasa, un regulador clave de la cascada proteolítica del factor XII/calicreína que conduce a la producción de bradicinina.» Texto original en inglés: "Icatibant is a competitive antagonist selective for the bradykinin B2 receptor, with an affinity similar to bradykinin. Hereditary angioedema is caused by an absence or dysfunction of C1-esterase-inhibitor, a key regulator of the Factor XII/kallikrein proteolytic cascade that leads to bradykinin production." ([DailyMed: Firazyr (icatibant acetate) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ed6657ca-ab68-477a-9968-e12dc928b540), versión del 2025-07-07; consultado el 2026-11-19). Según la información compilada, icatibant es un péptido sintético antagonista selectivo del receptor B2 de bradicinina (BDKRB2), con afinidad también registrada por el receptor B1 (BDKRB1).

En la deficiencia de inhibidor de C1 se produce una activación descontrolada del sistema calicreína-cinina y un exceso de bradicinina, que provoca los ataques de angioedema a través de la señalización del receptor B2. Icatibant bloquea directamente esta vía. La literatura también describe un mecanismo análogo en la deficiencia adquirida de C1 inhibidor, con un estudio observacional en ocho pacientes que respalda su uso.

Conviene subrayar que esta indicación coincide con el uso ya aprobado del fármaco (angioedema hereditario con deficiencia de C1 inhibidor). Por tanto, no es un reposicionamiento propiamente dicho, sino una confirmación de que el modelo recupera una asociación conocida. La extensión realmente nueva sería el angioedema adquirido por deficiencia de C1 inhibidor.

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00097695](https://clinicaltrials.gov/study/NCT00097695) | Fase 3 | Completado | 84 | Icatibant subcutáneo vs. placebo (doble ciego) en ataques agudos cutáneos y/o abdominales de angioedema hereditario |
| [NCT00500656](https://clinicaltrials.gov/study/NCT00500656) | Fase 3 | Completado | 85 | Icatibant vs. ácido tranexámico oral; variable principal: tiempo hasta el inicio del alivio |
| [NCT00912093](https://clinicaltrials.gov/study/NCT00912093) | Fase 3 | Completado | 98 | Eficacia y seguridad de icatibant vs. placebo en ataques agudos de angioedema hereditario |
| [NCT00997204](https://clinicaltrials.gov/study/NCT00997204) | Fase 3 | Completado | 151 | Estudio abierto de autoadministración: seguridad, tolerancia local y eficacia |
| [NCT01386658](https://clinicaltrials.gov/study/NCT01386658) | Fase 3 | Completado | 32 | Farmacocinética, tolerabilidad y seguridad de una dosis única en niños y adolescentes |
| [NCT03888755](https://clinicaltrials.gov/study/NCT03888755) | Fase 3 | Completado | 8 | Estudio abierto en pacientes japoneses con ataques agudos de angioedema hereditario tipo I o II |
| [NCT04654351](https://clinicaltrials.gov/study/NCT04654351) | Fase 3 | Completado | 2 | Seguridad, eficacia y farmacocinética en niños y adolescentes japoneses (muestra muy limitada) |
| [NCT01457430](https://clinicaltrials.gov/study/NCT01457430) | Fase 4 | Completado | 19 | Autoadministración de icatibant frente a administración en centro médico |
| [NCT04057131](https://clinicaltrials.gov/study/NCT04057131) | N/A | Completado | 179 | Encuesta poscomercialización en Japón sobre seguridad y eficacia |
| [NCT05509569](https://clinicaltrials.gov/study/NCT05509569) | N/A | Completado | 32 | Vigilancia poscomercialización en población pediátrica japonesa |
| [NCT07290855](https://clinicaltrials.gov/study/NCT07290855) | Fase 4 | Completado | 5 | Seguridad y eficacia en angioedema inducido por bradicinina en Taiwán |

*Se omite un ensayo de Fase 1 en voluntarios sanos japoneses (NCT02045264), por ser solo de apoyo farmacocinético.*

<!-- review:begin es-lic-20261105-icatibant-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "En total hay 13 autorizaciones vigentes, todas de monofármaco y ninguna cancelada." Eliminado: afirmaba que el medicamento no está autorizado o comercializado en España, o que sus autorizaciones están revocadas o suspendidas, lo que no coincide con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-icatibant-1 -->

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [22686628](https://pubmed.ncbi.nlm.nih.gov/22686628/) | 2012 | Observacional | Allergy | Icatibant en 8 pacientes con deficiencia adquirida de C1 inhibidor: 48 ataques moderados a graves tratados con 30 mg subcutáneos |
| [29757016](https://pubmed.ncbi.nlm.nih.gov/29757016/) | 2018 | Revisión de estudios clínicos | Expert Rev Clin Immunol | Seguridad y eficacia de icatibant en adolescentes y niños mayores de 2 años con angioedema hereditario |
| [23420425](https://pubmed.ncbi.nlm.nih.gov/23420425/) | 2013 | Revisión sistemática | Pneumonol Alergol Pol | Comparación de conestat alfa, C1 inhibidor humano e icatibant en ataques agudos en adultos |
| [20030426](https://pubmed.ncbi.nlm.nih.gov/20030426/) | 2010 | Revisión | Drugs | Icatibant como antagonista del receptor B2; en FAST-1 la diferencia en la variable principal no alcanzó significación, aunque fue eficaz en otras variables |
| [33602658](https://pubmed.ncbi.nlm.nih.gov/33602658/) | 2021 | Revisión | J Investig Allergol Clin Immunol | Tratamiento actual del angioedema hereditario y fármacos en desarrollo |
| [37716525](https://pubmed.ncbi.nlm.nih.gov/37716525/) | 2023 | Estudio retrospectivo | J Allergy Clin Immunol Pract | Diagnóstico, evolución y tratamiento del angioedema adquirido por deficiencia de C1 inhibidor; sin terapia autorizada |
| [32753245](https://pubmed.ncbi.nlm.nih.gov/32753245/) | 2020 | Recomendaciones | Rev Med Interne | Recomendaciones CREAK para el diagnóstico y tratamiento del angioedema adquirido |
| [28687105](https://pubmed.ncbi.nlm.nih.gov/28687105/) | 2017 | Revisión | Immunol Allergy Clin North Am | Deficiencia adquirida de C1 inhibidor y su asociación con autoinmunidad y trastornos linfoproliferativos |
| [24925394](https://pubmed.ncbi.nlm.nih.gov/24925394/) | 2014 | Revisión | Chem Immunol Allergy | Enfermedades mediadas por bradicinina, con angioedema como manifestación común |
| [22197274](https://pubmed.ncbi.nlm.nih.gov/22197274/) | 2012 | Guía de consenso | J Allergy Clin Immunol | Manejo ginecológico y obstétrico de mujeres con angioedema hereditario por deficiencia de C1 inhibidor |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 86352 | ICATIBANTO STADA 30 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA EFG | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Laboratorio Stada S.L. | Comercializada |
| 08461001 | FIRAZYR 30 mg SOLUCION INYECTABLE EN JERINGA PRECARGADA | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Takeda Pharmaceuticals International Ag Ireland Branch | Comercializada |
| 86564 | ICATIBANTO CIPLA 30 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA EFG | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Cipla Europe N.V. | Comercializada |
| 86480 | ICATIBANTO GLENMARK 30 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA EFG | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Glenmark Arzneimittel Gmbh | Comercializada |
| 87158 | ICATIBANTO AGUETTANT 30 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA EFG | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Laboratoire Aguettant | Autorizada, no comercializada |
| 90237 | ICATIBANTO HIKMA 30 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA EFG | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Hikma Farmaceutica (Portugal) S.A. | Autorizada, no comercializada |
| 86668 | ICATIBANTO EXELTIS 30 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA EFG | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Exeltis Healthcare S.L. | Autorizada, no comercializada |
| 1211567001 | ICATIBANT ACCORD 30 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA EFG | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Accord Healthcare S.L.U. | Autorizada, no comercializada |
| 87321 | TIVACOMA 30 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA EFG | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Day Zero Ehf. | Autorizada, no comercializada |
| 86600 | ICATIBANTO GP-PHARM 30 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA EFG | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Gp Pharm S.A. | Suspendida |

Se muestran 10 de 13 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-icatibant-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ICATIBANTO GLENMARK 30 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA EFG (número de registro 86480), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Icatibanto está indicado para el tratamiento sintomático de crisis agudas de angioedema hereditario (AEH) en adultos, adolescentes y niños mayores de 2 años, con deficiencia del inhibidor de la esterasa C1.

Fuente: [ICATIBANTO GLENMARK 30 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/86480/FT_86480.html), sección 4.1 Indicaciones terapéuticas; número de registro 86480; ficha técnica actualizada: 2026-08-07; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-icatibant-1 -->

## Consideraciones de Seguridad

- **Interacciones farmacológicas**: se identificaron 12 registros. Diez corresponden a interacciones de nivel **moderado** con inhibidores de la ECA: benazepril, captopril, enalapril, perindopril, trandolapril, moexipril, lisinopril, quinapril, ramipril y fosinopril. Los otros dos son registros farmacológicos de unión a los receptores de bradicinina B1 y B2 (no son interacciones clínicas).

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Existen varios ensayos de Fase 3 completados (incluidos controlados con placebo y con comparador activo) y un mecanismo bien establecido, lo que justifica el nivel L1. Sin embargo, la indicación predicha coincide con la ya aprobada, por lo que el valor de reposicionamiento reside solo en el angioedema adquirido, donde la evidencia se limita a estudios observacionales pequeños.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de la AEMPS (advertencias y contraindicaciones), actualmente no disponible
- Confirmar los datos formales del mecanismo de acción
- Evidencia prospectiva de mayor calidad en angioedema adquirido por deficiencia de C1 inhibidor
- Plan de manejo de la interacción con inhibidores de la ECA
- Verificar el texto de indicación aprobada en las autorizaciones españolas

**Nota sobre otras predicciones:** las demás indicaciones predichas (serpinopatía con polimerización tóxica de serpinas, pseudo-enfermedad de von Willebrand, trastorno primario de liberación plaquetaria, miopatía necrosante inmunomediada, síndrome antisintetasa y trombastenia de Glanzmann) no tienen ensayos ni literatura, carecen de vínculo mecanístico plausible y se clasifican como L5 con decisión **Hold**.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "En total hay 13 autorizaciones vigentes, todas de monofármaco y ninguna cancelada" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Firazyr (icatibant acetate) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ed6657ca-ab68-477a-9968-e12dc928b540) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ICATIBANTO GLENMARK 30 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA EFG | Sección con fuente añadida | [ICATIBANTO GLENMARK 30 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/86480/FT_86480.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

