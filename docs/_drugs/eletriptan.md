---
layout: default
title: Eletriptan
parent: Solo predicción del modelo (L5)
nav_order: 282
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "eletriptan"
predicted_indications: ["atrophoderma vermiculata", "ulerythema ophryogenesis", "sciatic neuropathy"]
description: "Eletriptan: nueva indicación predicha, Atrophoderma vermiculata (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 10 (comercializadas: 8)"
---

# Eletriptan
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **3** 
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

## Eletriptan: Atrophoderma vermiculata
{: .text-alpha }

## Resumen en Una Frase

Eletriptán es un agonista selectivo de los receptores 5-HT1B/1D, originalmente utilizado para el tratamiento agudo de la migraña (con o sin aura).

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Atrophoderma vermiculata |
| Puntaje de Predicción TxGNN | 0.9994 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 8 de 10; revocadas o suspendidas: 2) |
| Número de Autorizaciones | 10 (comercializadas: 8) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Eletriptán es un agonista selectivo de los receptores 5-HT1B/1D, aprobado para el tratamiento agudo de la migraña. La literatura describe además una mayor afinidad por el receptor 5-HT1D que sumatriptán (aproximadamente 6 veces) y por el 5-HT1B (aproximadamente 3 veces). Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Eletriptan (traducción no oficial): «El eletriptán se une con alta afinidad a los receptores 5-HT 1B, 5-HT 1D y 5-HT 1F, y tiene una afinidad moderada por los receptores 5-HT 1A, 5-HT 1E, 5-HT 2B y 5-HT 7. Es probable que las migrañas se deban a una vasodilatación craneal local y/o a la liberación de neuropéptidos sensoriales (péptido intestinal vasoactivo, sustancia P y péptido relacionado con el gen de la calcitonina) a través de las terminaciones nerviosas del sistema trigeminal.» Texto original en inglés: "Eletriptan binds with high affinity to 5-HT 1B, 5-HT 1D and 5-HT 1F receptors, has modest affinity for 5-HT 1A, 5-HT 1E, 5-HT 2B and 5-HT 7 receptors. Migraines are likely due to local cranial vasodilatation and/or to the release of sensory neuropeptides (vasoactive intestinal peptide, substance P and calcitonin gene-related peptide) through nerve endings in the trigeminal system." ([DailyMed: Relpax (eletriptan hydrobromide) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2a501dbd-3ea8-47e4-9fcb-07035b8c8c9e), versión del 2024-01-15; consultado el 2026-11-19).

La migraña con aura del tronco encefálico es un subtipo de migraña con aura, por lo que comparte la fisiopatología trigémino-vascular. Esto hace biológicamente plausible la eficacia del fármaco, y el puntaje alto del modelo probablemente refleja la cercanía con la indicación general de migraña más que evidencia específica del subtipo.

Existen señales de cautela importantes. Los triptanes se consideran tradicionalmente precaución o contraindicación en el aura de tronco encefálico (antes migraña basilar) por la preocupación teórica de vasoconstricción en la circulación posterior. Además, un ensayo aleatorizado no encontró beneficio al administrar eletriptán durante la fase de aura (PMID 15469451), y se ha descrito un caso de infarto de miocardio tras su toma (PMID 25155004).

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

<!-- review:begin es-lic-20261105-eletriptan-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Se muestran 5 de las 10 autorizaciones vigentes (todas de principio activo único)." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-eletriptan-1 -->

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [15469451](https://pubmed.ncbi.nlm.nih.gov/15469451/) | 2004 | ECA | Eur J Neurol | Eletriptán 80 mg administrado durante la fase de aura no mostró efecto beneficioso |
| [11844898](https://pubmed.ncbi.nlm.nih.gov/11844898/) | 2002 | ECA | Eur Neurol | Eletriptán 40 y 80 mg frente a ergotamina más cafeína y placebo en migraña general |
| [12807526](https://pubmed.ncbi.nlm.nih.gov/12807526/) | 2003 | Estudio clínico (doble ciego, controlado con placebo) | Cephalalgia | Eficacia y tolerabilidad de eletriptán en pacientes (n=446) con mala respuesta o intolerancia previa a sumatriptán oral |
| [15958097](https://pubmed.ncbi.nlm.nih.gov/15958097/) | 2005 | Análisis de ataques múltiples | Eur J Neurol | Comparación de cinco triptanes (incluido eletriptán 40 mg) frente a placebo en migraña con y sin aura |
| [25600718](https://pubmed.ncbi.nlm.nih.gov/25600718/) | 2015 | Revisión | Headache | Evaluación de la American Headache Society de la evidencia de tratamientos agudos de la migraña |
| [11687056](https://pubmed.ncbi.nlm.nih.gov/11687056/) | 2001 | Revisión | Cochrane Database Syst Rev | Evaluación de eficacia y daños de eletriptán en migraña aguda |
| [12498013](https://pubmed.ncbi.nlm.nih.gov/12498013/) | 2002 | Revisión | Curr Opin Investig Drugs | Perfil farmacológico de eletriptán como agonista 5-HT1B/1D |
| [21028917](https://pubmed.ncbi.nlm.nih.gov/21028917/) | 2010 | Revisión | Paediatr Drugs | Uso de triptanes en migraña pediátrica |
| [25155004](https://pubmed.ncbi.nlm.nih.gov/25155004/) | 2014 | Reporte de caso (seguridad) | Rev Port Cardiol | Infarto de miocardio sin elevación del ST pocas horas después de tomar eletriptán |
| [11050304](https://pubmed.ncbi.nlm.nih.gov/11050304/) | 2000 | Preclínico | Eur J Pharmacol | Efectos contráctiles de eletriptán y sumatriptán en vasos humanos aislados (arterias meníngea media y coronaria) |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 64123 | RELERT 40 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Viatris Healthcare Limited | Comercializada |
| 83611 | ELETRIPTAN AUROVITAS 40 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Aurovitas Spain, S.A.U. | Comercializada |
| 64125 | RELPAX 40 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Viatris Healthcare Limited | Comercializada |
| 82734 | ELETRIPTAN BLUEFISH 20 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Bluefish Pharmaceuticals Ab (Publ) | Comercializada |
| 64124 | RELPAX 20 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Viatris Healthcare Limited | Comercializada |
| 82735 | ELETRIPTAN BLUEFISH 40 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Bluefish Pharmaceuticals Ab (Publ) | Comercializada |
| 64122 | RELERT 20 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Viatris Healthcare Limited | Comercializada |
| 83610 | ELETRIPTAN AUROVITAS 20 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Aurovitas Spain, S.A.U. | Comercializada |
| 83924 | ELETRIPTAN AUROBINDO 40 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Aurobindo S.L.U. | Revocada |
| 83923 | ELETRIPTAN AUROBINDO 20 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Aurobindo S.L.U. | Revocada |

Se muestran las 10 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-eletriptan-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de RELPAX 40 mg COMPRIMIDOS RECUBIERTOS CON PELICULA (número de registro 64125), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Relpax está indicado para el tratamiento agudo de la fase de cefalea de los ataques de migraña, con o sin aura, para adultos.

Fuente: [RELPAX 40 mg COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/64125/FT_64125.html), sección 4.1 Indicaciones terapéuticas; número de registro 64125; ficha técnica actualizada: 2024-05-29; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-eletriptan-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones señaladas en el grafo de conocimiento** (no proceden del texto del prospecto): hipertensión, enfermedad coronaria, infarto de miocardio, isquemia miocárdica, angina de Prinzmetal, ictus y trastornos cerebrovasculares, accidente isquémico transitorio, isquemia cerebral, insuficiencia vertebrobasilar, enfermedad vascular periférica, enfermedad de Raynaud, enfermedad isquémica intestinal, insuficiencia y enfermedad hepática, síndrome serotoninérgico, migraña hemipléjica familiar o esporádica, entre otras.
- **Interacciones farmacológicas**: se identificaron 94 interacciones; entre las principales de nivel mayor figuran claritromicina, ondansetrón, granisetrón, dolasetrón, palonosetrón, lorcaserina, fenfluramina, dexfenfluramina y sibutramina. Entre las de nivel moderado: aprepitant, cimetidina, morfina, clotrimazol y miconazol.
- **Relevancia para esta predicción**: la lista de contraindicaciones vasculares y cerebrovasculares, junto con la precaución clásica de los triptanes en el aura de tronco encefálico, representa la principal barrera de seguridad.

Para las advertencias y contraindicaciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No hay ensayos clínicos para este subtipo, la literatura es de migraña general y hay señales de seguridad relevantes (precaución en el aura de tronco encefálico, falta de efecto durante el aura y riesgo cardiovascular). El puntaje alto del modelo no basta por sí solo.

**Para avanzar se necesita:**
- Revisar el prospecto de la AEMPS (advertencias y contraindicaciones oficiales), pues su ausencia impide el cribado de seguridad.
- Datos estructurados del mecanismo de acción.
- Evidencia específica en migraña con aura del tronco encefálico, y valoración neurológica y cardiovascular del riesgo de vasoconstricción en la circulación posterior.
- Mientras tanto, las demás predicciones (atrofodermia vermiculada, uleritema ofriógenes y neuropatía ciática) tienen nivel L5, sin ensayos ni literatura, y no justifican avanzar.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "Se muestran 5 de las 10 autorizaciones vigentes (todas de principio activo único)" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Relpax (eletriptan hydrobromide) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2a501dbd-3ea8-47e4-9fcb-07035b8c8c9e) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de RELPAX 40 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | Sección con fuente añadida | [RELPAX 40 mg COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/64125/FT_64125.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

