---
layout: default
title: Benazepril
parent: Solo predicción del modelo (L5)
nav_order: 92
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
monitor_inn: "BENAZEPRIL"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "Braddock syndrome"]
description: "Benazepril: nueva indicación predicha, Enfermedad renal hipertensiva maligna (malignant hypertensive renal disease) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 5 (comercializadas: 0)"
---

# Benazepril
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **4** 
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

## Benazepril: Enfermedad renal hipertensiva maligna (malignant hypertensive renal disease)
{: .text-alpha }

## Resumen en Una Frase

Benazepril es un inhibidor de la enzima convertidora de angiotensina (IECA), originalmente utilizado para el tratamiento de la hipertensión arterial.
El modelo TxGNN predice que podría ser efectivo para **enfermedad renal hipertensiva maligna**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden directamente esta predicción.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Enfermedad renal hipertensiva maligna (malignant hypertensive renal disease) |
| Puntaje de Predicción TxGNN | 0.9965 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | No comercializado (registros anulados: 5 de 5) |
| Número de Autorizaciones | 5 (comercializadas: 0) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Benazepril (traducción no oficial): «El benazepril y el benazeprilato inhiben la enzima convertidora de angiotensina (ECA) en seres humanos y en animales. El benazeprilato tiene una actividad inhibidora de la ECA mucho mayor que la del benazepril. La ECA es una peptidil dipeptidasa que cataliza la conversión de la angiotensina I en la sustancia vasoconstrictora angiotensina II.» Texto original en inglés: "Benazepril and benazeprilat inhibit angiotensin-converting enzyme (ACE) in human subjects and animals. Benazeprilat has much greater ACE inhibitory activity than does benazepril. ACE is a peptidyl dipeptidase that catalyzes the conversion of angiotensin I to the vasoconstrictor substance, angiotensin II." ([DailyMed: Lotensin (benazepril hydrochloride) prescribing information, Validus Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2abb091b-a53e-46b0-9b84-e5ee8f2bdd8e), versión del 2025-09-30; consultado el 2026-11-19). Según la información conocida, benazepril pertenece a la clase de los IECA: bloquea la conversión de angiotensina I en angiotensina II, reduciendo la vasoconstricción y la activación del sistema renina-angiotensina-aldosterona (SRAA).

La enfermedad renal hipertensiva maligna implica hipertensión grave con activación del SRAA y daño renal, por lo que el bloqueo del SRAA es biológicamente plausible. Sin embargo, el puntaje elevado de TxGNN (0,9965) es una predicción computacional que probablemente se deba a la estrecha relación con la indicación ya aprobada de hipertensión. Es más una extensión de la indicación existente que un reposicionamiento genuino.

Otras predicciones del modelo tienen un respaldo igual o más débil:
- **Hipertensión renovascular maligna** (0.9965): plausible mecanísticamente, pero en estenosis bilateral de la arteria renal o riñón único los IECA pueden causar lesión renal aguda. Sin ensayos ni literatura.
- **Hipertensión pulmonar por enfermedad pulmonar o hipoxia** (0.9960): vínculo solo teórico. Las tres publicaciones recuperadas tratan fórmulas de medicina tradicional china en modelos de fibrosis renal y miocárdica; no involucran benazepril ni hipertensión pulmonar, por lo que no son evidencia relevante. Los IECA no son un tratamiento establecido y la vasodilatación sistémica podría empeorar la relación ventilación-perfusión.
- **Hipertensión pulmonar de mecanismo multifactorial incierto** (0.9960) y **síndrome de Braddock** (0.9944): sin fundamento mecanístico ni evidencia con los datos disponibles.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para la indicación principal. Las tres publicaciones recuperadas para la hipertensión pulmonar (PMID 38803876, 31007700 y 31317035) son estudios preclínicos con fórmulas herbales y no guardan relación con benazepril, por lo que no se consideran evidencia.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 59552 | CIBACEN 20 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO | Meda Pharma S.L. | Revocada |
| 59551 | CIBACEN 5 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO | Meda Pharma S.L. | Revocada |
| 59553 | CIBACEN 10 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO | Meda Pharma S.L. | Revocada |
| 65860 | CIBADREX 10 mg / 12,5 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO | Meda Pharma S.L. | Revocada |
| 65859 | CIBADREX 20 mg / 25 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO | Meda Pharma S.L. | Revocada |

Se muestran las 5 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Titular: Meda Pharma S.L.

<!-- review:begin es-lic-20261105-benazepril-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Titular: Meda Pharma S.L. Las tres autorizaciones son de medicamento con un solo principio activo y están vigentes." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-benazepril-1 -->

<!-- review:begin es-lsmpc-20261225-benazepril-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de CIBACEN 10 mg COMPRIMIDOS RECUBIERTOS CON PELICULA (número de registro 59553), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> -Tratamiento de la hipertensión arterial como monoterapia o combinado con otros agentes antihipertensos (ver secciones 4.3, 4.4, 4.5 y 5.1).
> -Como tratamiento adyuvante en la insuficiencia cardiaca congestiva.

Fuente: [CIBACEN 10 mg COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/59553/FT_59553.html), sección 4.1 Indicaciones terapéuticas; número de registro 59553; ficha técnica actualizada: 2021-10-19; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-benazepril-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones señaladas en el grafo de conocimiento** (no proceden del texto del prospecto): angioedema (incluido el hereditario, el adquirido y el inducido por bloqueadores del SRAA), insuficiencia o enfermedad hepática, encefalopatía/coma hepático, enfermedad renal, anuria, pancreatitis, enfermedad de la vesícula biliar, lupus eritematoso sistémico, enfermedades del tejido conectivo, neutropenia y agranulocitosis, hipotensión, diabetes mellitus y cetoacidosis diabética, deficiencia de potasio, hiperparatiroidismo, osteítis fibrosa, enfermedades óseas y del cartílago, ictericia neonatal y piouréter.
- **Interacciones farmacológicas**: se identificaron 100 interacciones; las primeras 20 son de nivel moderado. Destacan los antidiabéticos (alogliptina, acetohexamida, clorpropamida, dapagliflozina, exenatida, glimepirida, glipizida, gliburida), numerosas insulinas (humana, aspart, degludec, detemir, glargina, glulisina, lispro, entre otras), hidrocortisona y glicerina.
- **Aspecto específico de la predicción**: en estenosis bilateral de la arteria renal o riñón único, los IECA pueden provocar lesión renal aguda, un riesgo relevante para las indicaciones renales y renovasculares propuestas.

No se dispone de advertencias principales ni de contraindicaciones del prospecto; consultar el prospecto de AEMPS para la información de seguridad completa.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Las predicciones son solo computacionales (nivel L5), sin ensayos ni literatura relevante, y las de mayor puntaje son en gran medida extensiones de la indicación ya aprobada de hipertensión. Además, falta la información de seguridad del prospecto, lo que impide avanzar al cribado de seguridad.

**Para avanzar se necesita:**
- Descargar y analizar el prospecto de AEMPS (advertencias y contraindicaciones), que es un dato bloqueante.
- Obtener el mecanismo de acción desde DrugBank.
- Realizar una búsqueda dirigida de ensayos y literatura sobre benazepril en hipertensión maligna y nefropatía hipertensiva.
- Evaluar el riesgo renal en estenosis de la arteria renal para la indicación renovascular.
- Descartar o reevaluar las predicciones de hipertensión pulmonar y síndrome de Braddock por ausencia de respaldo.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "Las tres autorizaciones son de medicamento con un solo principio activo y están vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Lotensin (benazepril hydrochloride) prescribing information, Validus Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2abb091b-a53e-46b0-9b84-e5ee8f2bdd8e) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de CIBACEN 10 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | Sección con fuente añadida | [CIBACEN 10 mg COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/59553/FT_59553.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

