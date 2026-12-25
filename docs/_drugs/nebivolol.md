---
layout: default
title: Nebivolol
parent: Solo predicción del modelo (L5)
nav_order: 555
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
monitor_inn: "NEBIVOLOL"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome"]
description: "Nebivolol: nueva indicación predicha, Malignant hypertensive renal disease (nivel de evidencia L5). En España, autorizaciones de la AEMPS: al menos 20"
---

# Nebivolol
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

## Nebivolol: Malignant hypertensive renal disease
{: .text-alpha }

## Resumen en Una Frase

Nebivolol es un betabloqueante cardioselectivo (beta-1) con efecto vasodilatador mediado por óxido nítrico, utilizado originalmente para el tratamiento de la hipertensión arterial.
El modelo TxGNN predice que podría ser efectivo para **hipertensión renovascular maligna**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta indicación específica; se trata únicamente de una predicción computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Malignant hypertensive renal disease |
| Puntaje de Predicción TxGNN | 0.9942 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 17; revocadas o suspendidas: 3) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Nebivolol (traducción no oficial): «El mecanismo de acción de la respuesta antihipertensiva de BYSTOLIC no se ha establecido de forma definitiva. Entre los posibles factores que pueden estar implicados se incluyen: disminución de la frecuencia cardíaca, disminución de la contractilidad miocárdica, disminución del flujo simpático tónico hacia la periferia desde los centros vasomotores cerebrales, supresión de la actividad de la renina y vasodilatación y disminución de la resistencia vascular periférica.» Texto original en inglés: "The mechanism of action of the antihypertensive response of BYSTOLIC has not been definitively established. Possible factors that may be involved include: decreased heart rate, decreased myocardial contractility, diminution of tonic sympathetic outflow to the periphery from cerebral vasomotor centers, suppression of renin activity and vasodilation and decreased peripheral vascular resistance." ([DailyMed: Bystolic (nebivolol hydrochloride) prescribing information, Allergan, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8b8ad213-1dc8-454e-a524-075685c0e1a8), versión del 2024-08-01; consultado el 2026-11-19). Según la información conocida, nebivolol es un betabloqueante altamente selectivo para el receptor beta-1, con un componente adicional de vasodilatación dependiente de óxido nítrico endotelial (asociado a la activación de beta-3). Su eficacia en hipertensión está establecida y el fármaco está ampliamente comercializado en España.

La hipertensión renovascular está impulsada por la activación del sistema renina-angiotensina. El bloqueo beta-1 reduce la liberación de renina, lo que ofrece un vínculo mecanístico plausible con la nueva indicación. Además, existen señales preclínicas de protección renal con nebivolol en modelos animales.

Conviene ser prudentes: se trata de una forma grave y maligna, en la que el tratamiento definitivo (revascularización, bloqueo del sistema renina-angiotensina) tiene prioridad, por lo que nebivolol sería, como mucho, un tratamiento complementario. La segunda predicción (enfermedad renal hipertensiva maligna) se solapa en gran medida con la indicación ya existente y no representa una oportunidad de reposicionamiento claramente distinta.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para la indicación principal.

A modo de contexto, para otra predicción del mismo fármaco (hipertensión pulmonar por enfermedad pulmonar o hipoxia, puntaje 0,9939) se recuperaron publicaciones, pero casi todas son preclínicas o ajenas al tema, y ninguna demuestra eficacia en hipertensión pulmonar. Las más relevantes de forma indirecta:

<!-- review:begin es-lic-20261105-nebivolol-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Se registran 20 autorizaciones vigentes (todas de principio activo único, ninguna cancelada)." Eliminado: afirmaba que el medicamento no está autorizado o comercializado en España, o que sus autorizaciones están revocadas o suspendidas, lo que no coincide con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-nebivolol-1 -->

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [19789971](https://pubmed.ncbi.nlm.nih.gov/19789971/) | 2009 | Revisión | Cardiovasc Drugs Ther | Efectos respiratorios de los betabloqueantes en insuficiencia cardíaca; se cuestiona la idea de que estén contraindicados con función pulmonar alterada |
| [23506636](https://pubmed.ncbi.nlm.nih.gov/23506636/) | 2013 | Estudio clínico comparativo | Int J Cardiol | Comparación multiparamétrica de carvedilol, nebivolol y bisoprolol en insuficiencia cardíaca moderada (evidencia indirecta) |
| [21045724](https://pubmed.ncbi.nlm.nih.gov/21045724/) | 2011 | Estudio clínico | J Hypertens | Efecto de betabloqueantes selectivos y no selectivos sobre la presión arterial ambulatoria en hipoxia hipobárica de altitud |
| [21883997](https://pubmed.ncbi.nlm.nih.gov/21883997/) | 2012 | ECA | Cardiovasc Ther | Nebivolol frente a carvedilol sobre el rendimiento físico en altitud en sujetos sanos |
| [32128711](https://pubmed.ncbi.nlm.nih.gov/32128711/) | 2020 | Preclínico (animal) | Pharmacol Rep | Efecto protector renal de nebivolol en lesión renal aguda en ratas, vía SGLT2 y ERK-HIF1α |
| [36947849](https://pubmed.ncbi.nlm.nih.gov/36947849/) | 2023 | Preclínico (animal) | Can J Physiol Pharmacol | Nebivolol protege frente a la nefrotoxicidad por metotrexato en ratas (vía AKT1/Hif-1α/eNOS) |
| [34693844](https://pubmed.ncbi.nlm.nih.gov/34693844/) | 2022 | Preclínico (animal) | Drug Chem Toxicol | Nebivolol atenúa el daño hepático por metotrexato |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 73926 | NEBIVOLOL CINFA 5 mg COMPRIMIDOS EFG | COMPRIMIDO | Laboratorios Cinfa S.A. | Comercializada |
| 71271 | NEBIVOLOL PENSA 5 mg COMPRIMIDOS EFG | COMPRIMIDO | Towa Pharmaceutical S.A. | Comercializada |
| 2346204042012IP | LOBIVON 5 MG COMPRIMIDOS | COMPRIMIDO | Menarini International Operations Luxembourg S.A. | Comercializada |
| 83604 | INSUCOR 10 MG COMPRIMIDOS | COMPRIMIDO | Glenmark Arzneimittel Gmbh | Comercializada |
| 70928 | NEBIVOLOL NORMON 5 mg COMPRIMIDOS EFG | COMPRIMIDO | Laboratorios Normon S.A. | Comercializada |
| 77650 | NEBIVOLOL STADA 5 MG COMPRIMIDOS EFG | COMPRIMIDO | Laboratorio Stada S.L. | Comercializada |
| 61428 | LOBIVON 5 mg COMPRIMIDOS | COMPRIMIDO | Menarini International Operations Luxembourg S.A. | Comercializada |
| 84652 | NEBIVOLOL KRKA 5 MG COMPRIMIDOS EFG | COMPRIMIDO | Krka D.D. Novo Mesto | Comercializada |
| 4040 | LOBIVON 5 MG COMPRIMIDOS | COMPRIMIDO | Berlin-Chemie Ag | Comercializada |
| 69929 | NEBIVOLOL SANDOZ 5 mg COMPRIMIDOS EFG | COMPRIMIDO | Sandoz Farmaceutica S.A. | Comercializada |

Se muestran 10 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-nebivolol-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de INSUCOR 10 MG COMPRIMIDOS (número de registro 83604), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Hipertensión
> Tratamiento de la hipertensión esencial.
> Insuficiencia cardiaca crónica (ICC)
> Tratamiento de la insuficiencia cardiaca crónica estable de leve a moderada, asociado a tratamiento estándar en pacientes ancianos de ≥70.

Fuente: [INSUCOR 10 MG COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/83604/FT_83604.html), sección 4.1 Indicaciones terapéuticas; número de registro 83604; ficha técnica actualizada: 2026-08-10; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-nebivolol-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones señaladas en el grafo de conocimiento** (no proceden del texto del prospecto): insuficiencia hepática, enfermedad hepática, enfermedad de la vesícula biliar, diabetes mellitus, cetoacidosis diabética, enfermedad vascular periférica, claudicación intermitente, enfermedad arterial periférica, hipoglucemia, bloqueo auriculoventricular, enfermedad bronquial, síndrome del seno enfermo (incluida la forma familiar).
- **Interacciones farmacológicas**: se identificaron 100 interacciones. Entre las listadas, la mayoría son de gravedad moderada: epinefrina, hidrocortisona, hiosciamina, bupropión, triamcinolona, morfina, atropina, dexametasona, lorcaserina, betametasona, budesonida, glicopirronio, canagliflozina, clorpropamida, dapagliflozina y diciclomina, entre otras. Son de gravedad leve el ácido acetilsalicílico y el óxido de magnesio.
- Consideración específica: en hipertensión pulmonar, los betabloqueantes se usan con cautela por el riesgo para la función ventricular derecha y la seguridad respiratoria.

Consultar el prospecto para las advertencias oficiales.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción (nivel L5) se basa solo en el modelo, sin ensayos clínicos ni literatura para hipertensión renovascular maligna. Al ser una forma grave en la que priman la revascularización y el bloqueo del sistema renina-angiotensina, nebivolol tendría un papel como mucho complementario.

**Para avanzar se necesita:**
- Revisión sistemática de la literatura sobre betabloqueantes en hipertensión renovascular
- Datos detallados del mecanismo de acción (MOA)
- Obtención y análisis del prospecto de la AEMPS (advertencias y contraindicaciones oficiales), ya que actualmente impide avanzar en el cribado de seguridad
- Evaluación del riesgo en poblaciones con las contraindicaciones señaladas (enfermedad vascular periférica, bloqueo AV, enfermedad bronquial, diabetes)
- Estudios preclínicos o piloto específicos en hipertensión renovascular

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Se registran 20 autorizaciones vigentes (todas de principio activo único, ninguna cancelada)" | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Bystolic (nebivolol hydrochloride) prescribing information, Allergan, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8b8ad213-1dc8-454e-a524-075685c0e1a8) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de INSUCOR 10 MG COMPRIMIDOS | Sección con fuente añadida | [INSUCOR 10 MG COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/83604/FT_83604.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

