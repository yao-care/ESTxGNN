---
layout: default
title: Quinapril
parent: Solo predicción del modelo (L5)
nav_order: 675
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
monitor_inn: "QUINAPRIL"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "Braddock syndrome"]
description: "Quinapril: nueva indicación predicha, Malignant hypertensive renal disease (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 12 (comercializadas: 4)"
---

# Quinapril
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

## Quinapril: Malignant hypertensive renal disease
{: .text-alpha }

## Resumen en Una Frase

Quinapril es un inhibidor de la enzima convertidora de angiotensina (IECA), utilizado originalmente para el tratamiento de la hipertensión arterial.
El modelo TxGNN predice que podría ser efectivo para **hipertensión renovascular maligna**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden directamente esta predicción; se trata de una predicción puramente computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Malignant hypertensive renal disease |
| Puntaje de Predicción TxGNN | 0.9986 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 4 de 12; revocadas o suspendidas: 8) |
| Número de Autorizaciones | 12 (comercializadas: 4) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Quinapril es un IECA ya autorizado para la hipertensión. Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Quinapril (traducción no oficial): «El quinapril se desesterifica a su metabolito principal, el quinaprilato, que es un inhibidor de la actividad de la ECA en seres humanos y animales. La ECA es una peptidil dipeptidasa que cataliza la conversión de la angiotensina I en el vasoconstrictor angiotensina II.» Texto original en inglés: "Quinapril is deesterified to the principal metabolite, quinaprilat, which is an inhibitor of ACE activity in human subjects and animals. ACE is apeptidyl dipeptidase that catalyzes the conversion of angiotensin I to the vasoconstrictor, angiotensin II." ([DailyMed: quinapril prescribing information, Proficient Rx LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f33dbbb1-1a4a-42b0-a5c5-3ac905823206), versión del 2021-01-01; consultado el 2026-11-19). Según la información conocida, los IECA bloquean la conversión de angiotensina I en angiotensina II, reduciendo la vasoconstricción y el tono vascular.

La puntuación alta proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica.

Un punto de cautela importante: los IECA pueden provocar un deterioro agudo de la función renal en casos de estenosis bilateral de la arteria renal, de modo que la seguridad exige una valoración cuidadosa.

### Otras indicaciones predichas (para contexto)

| Indicación predicha | Puntaje TxGNN | Nivel | Recomendación |
|------|------|------|------|
| Enfermedad renal hipertensiva maligna | 0.9986 | L5 | Hold |
| Hipertensión pulmonar por enfermedad pulmonar y/o hipoxia | 0.9985 | L4 | Pregunta de investigación |
| Hipertensión pulmonar de mecanismo multifactorial poco claro | 0.9985 | L5 | Hold |
| Síndrome de Braddock | 0.9979 | L5 | Hold |

De ellas, solo la hipertensión pulmonar por hipoxia cuenta con literatura preclínica: un estudio en ratas (PMID 8873672, *Circulation*, 1996) indica que la inhibición de la ECA tisular con quinapril reduce la hipertensión pulmonar hipóxica y el remodelado vascular. Es evidencia indirecta y animal; no hay estudios en humanos.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para la indicación principal (hipertensión renovascular maligna).

<!-- review:begin es-lic-20261105-quinapril-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Se muestran 5 de las 12 autorizaciones vigentes (todas de monofármaco, ninguna cancelada)." Eliminado: afirmaba que el medicamento no está autorizado o comercializado en España, o que sus autorizaciones están revocadas o suspendidas, lo que no coincide con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-quinapril-1 -->

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 59203 | LIDALTRIN 20 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Lacer S.A. | Comercializada |
| 61672 | LIDALTRIN 40 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Lacer S.A. | Comercializada |
| 66559 | QUINAPRIL NORMON 40 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Normon S.A. | Comercializada |
| 66560 | QUINAPRIL NORMON 20 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Normon S.A. | Comercializada |
| 59202 | LIDALTRIN 5 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Lacer S.A. | Suspendida |
| 61733 | ECTREN 40 mg COMPRIMIDOS RECUBIERTOS CON PELÍCULA | COMPRIMIDO RECUBIERTO | Laboratorios Menarini S.A. | Revocada |
| 59191 | ECTREN 20 mg COMPRIMIDOS RECUBIERTOS CON PELÍCULA | COMPRIMIDO RECUBIERTO | Laboratorios Menarini S.A. | Revocada |
| 59082 | ACUPREL 20 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Pfizer S.L. | Revocada |
| 66731 | QUINAPRIL TAMARANG 5 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Tamarang S.A. | Revocada |
| 59081 | ACUPREL 5 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Pfizer S.L. | Revocada |

Se muestran 10 de 12 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-quinapril-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de QUINAPRIL NORMON 20 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG (número de registro 66560), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Hipertensión: Quinapril está indicado para el tratamiento de la hipertensión arterial esencial. Quinapril es efectivo tanto en monoterapia como asociado a diuréticos o beta-bloqueantes en pacientes con hipertensión (ver secciones 4.3, 4.4, 4.5 y 5.1).

Fuente: [QUINAPRIL NORMON 20 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/66560/FT_66560.html), sección 4.1 Indicaciones terapéuticas; número de registro 66560; ficha técnica actualizada: 2023-03-14; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-quinapril-1 -->

## Consideraciones de Seguridad

Según el grafo de conocimiento, quinapril presenta relaciones de contraindicación con las siguientes condiciones (no proceden del texto del prospecto):

- **Renales y metabólicas**: enfermedad renal, anuria, déficit de potasio, diabetes mellitus, cetoacidosis diabética, hiperuricemia, gota.
- **Hepáticas y digestivas**: enfermedad hepática, encefalopatía/coma hepático, enfermedad de la vesícula biliar, pancreatitis.
- **Angioedema**: angioedema adquirido, hereditario (incluido el déficit de C1-inhibidor), no histamínico e inducido por bloqueadores del sistema renina-angiotensina-aldosterona.
- **Hematológicas**: neutropenia, agranulocitosis.
- **Otras**: trastorno hipotensivo, hiperparatiroidismo, osteítis fibrosa, lupus eritematoso sistémico (incluido el pediátrico), enfermedad del tejido conectivo, enfermedades óseas y del cartílago, ictericia neonatal, piouréter.

**Interacciones farmacológicas** (se detectaron 100 en total; se muestran las más relevantes de las 20 recuperadas):
- **Mayor**: citrato de potasio (riesgo de hiperpotasemia).
- **Moderadas**: metformina, ácido acetilsalicílico, corticoides (hidrocortisona, dexametasona, betametasona, triamcinolona, budesonida), canagliflozina, dapagliflozina, clorpropamida, bupropión, morfina, atropina, doxiciclina, tetraciclina, bisacodilo, ácido picosulfúrico, polietilenglicol con electrolitos y pancrelipasa.

Para las advertencias y contraindicaciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para hipertensión renovascular maligna tiene una puntuación alta (0.9986), pero es de nivel L5: no hay ensayos ni literatura, y es esencialmente una extensión de la indicación de hipertensión ya autorizada. Además, el riesgo renal de los IECA en estenosis bilateral de la arteria renal exige cautela.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de la AEMPS (advertencias y contraindicaciones oficiales), pues esta carencia bloquea el cribado de seguridad.
- Completar los datos del mecanismo de acción de quinapril.
- Realizar una búsqueda sistemática de literatura y ensayos clínicos sobre IECA en hipertensión renovascular.
- Definir un plan de monitoreo de función renal y potasio para cualquier evaluación futura.
- Como línea de investigación secundaria, valorar la hipertensión pulmonar por hipoxia (nivel L4), que cuenta con respaldo preclínico.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "Se muestran 5 de las 12 autorizaciones vigentes (todas de monofármaco, ninguna cancelada)" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: quinapril prescribing information, Proficient Rx LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f33dbbb1-1a4a-42b0-a5c5-3ac905823206) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de QUINAPRIL NORMON 20 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | Sección con fuente añadida | [QUINAPRIL NORMON 20 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/66560/FT_66560.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

