---
layout: default
title: Zolmitriptan
parent: Solo predicción del modelo (L5)
nav_order: 867
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
monitor_inn: "zolmitriptan"
predicted_indications: ["atrophoderma vermiculata", "ulerythema ophryogenesis"]
description: "Zolmitriptan: nueva indicación predicha, Atrophoderma vermiculata (nivel de evidencia L5). En España, autorizaciones de la AEMPS: al menos 20"
---

# Zolmitriptan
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

## Zolmitriptan: Atrophoderma vermiculata
{: .text-alpha }

## Resumen en Una Frase

Zolmitriptán es un agonista de los receptores de serotonina 5-HT1B/1D (triptán), utilizado originalmente para el tratamiento agudo de la migraña.
El modelo TxGNN predice que podría ser efectivo para **migraña con aura de tronco encefálico**,
pero actualmente **no hay ensayos clínicos** registrados y la literatura disponible (**20 publicaciones**) es general sobre migraña, sin datos específicos de este subtipo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Atrophoderma vermiculata |
| Puntaje de Predicción TxGNN | 0.9990 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 12; autorizadas no comercializadas: 1; revocadas o suspendidas: 7) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Zolmitriptán es un agonista de los receptores 5-HT1B/1D con acción central y periférica. Según la literatura compilada, combina actividad agonista parcial sobre estos receptores con buena farmacocinética oral y capacidad de inhibir la activación trigeminovascular tanto a nivel central como periférico. Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Zolmitriptan (traducción no oficial): «El zolmitriptán se une con alta afinidad a los receptores 5-HT 1D y 5-HT 1B humanos recombinantes, y con afinidad moderada a los receptores 5-HT 1A. El metabolito N-desmetilado también tiene alta afinidad por los receptores 5-HT 1B/1D y afinidad moderada por los receptores 5-HT 1A.» Texto original en inglés: "Zolmitriptan binds with high affinity to human recombinant 5-HT 1D and 5-HT 1B receptors, and moderate affinity for 5-HT 1A receptors. The N-desmethyl metabolite also has high affinity for 5-HT 1B/1D and moderate affinity for 5-HT 1A receptors." ([DailyMed: Zolmiptriptan (zolmitriptan) prescribing information, Glenmark Pharmaceuticals Inc., USA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a734b368-6008-441c-ab44-5634e46be9a4), versión del 2026-01-29; consultado el 2026-11-19).

La migraña con aura de tronco encefálico es un subtipo de migraña con aura. Comparte con la migraña clásica la fisiopatología básica (activación trigeminovascular, liberación de CGRP y depresión cortical propagada), lo que ofrece un vínculo mecanístico plausible con la indicación original.

Sin embargo, conviene interpretar el puntaje con cautela. Históricamente los triptanes se han manejado con precaución en la migraña con aura de tronco encefálico y en la migraña hemipléjica por la preocupación teórica de vasoconstricción. El grafo de conocimiento incluye la migraña hemipléjica familiar o esporádica entre las contraindicaciones del fármaco. La literatura aportada no ofrece datos de eficacia ni de seguridad específicos de este subtipo, y el puntaje elevado probablemente refleja la cercanía con la indicación ya aprobada más que una señal independiente.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Se muestran las publicaciones más relevantes (priorizando revisiones y estudios clínicos). Ninguna aborda específicamente la migraña con aura de tronco encefálico.

<!-- review:begin es-lic-20261105-zolmitriptan-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Hay 20 autorizaciones vigentes en total (todas de monofármaco), sin ninguna cancelada." Eliminado: afirmaba que el medicamento no está autorizado o comercializado en España, o que sus autorizaciones están revocadas o suspendidas, lo que no coincide con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-zolmitriptan-1 -->

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [25600718](https://pubmed.ncbi.nlm.nih.gov/25600718/) | 2015 | Revisión | Headache | Evaluación actualizada de la Sociedad Americana de Cefalea sobre la evidencia de las terapias farmacológicas para la migraña aguda |
| [12083998](https://pubmed.ncbi.nlm.nih.gov/12083998/) | 2002 | Revisión | Expert Opin Pharmacother | Zolmitriptán (2,5 y 5 mg) mejora el dolor y los síntomas asociados; inicio de acción en 45 min en ensayos controlados con placebo |
| [10473025](https://pubmed.ncbi.nlm.nih.gov/10473025/) | 1999 | Revisión | Drugs | Eficacia y tolerabilidad de zolmitriptán en ataques de migraña moderados a graves, significativamente superior a placebo |
| [25916333](https://pubmed.ncbi.nlm.nih.gov/25916333/) | 2015 | Metaanálisis | J Headache Pain | Comparación de frovatriptán con rizatriptán, zolmitriptán y almotriptán en migraña con aura; los datos aleatorizados son insuficientes |
| [22644173](https://pubmed.ncbi.nlm.nih.gov/22644173/) | 2012 | Análisis de subgrupo de ECA | Neurol Sci | Frovatriptán frente a zolmitriptán en migraña con aura (18 sujetos de un estudio cruzado de 107) |
| [12864759](https://pubmed.ncbi.nlm.nih.gov/12864759/) | 2003 | Estudio clínico | Headache | Doppler transcraneal en crisis de migraña antes y después de zolmitriptán o sumatriptán |
| [9399012](https://pubmed.ncbi.nlm.nih.gov/9399012/) | 1997 | Preclínico | Cephalalgia | Farmacología preclínica de zolmitriptán: agonista 5-HT1B/1D de acción central y periférica |
| [17177580](https://pubmed.ncbi.nlm.nih.gov/17177580/) | 2007 | Vigilancia postcomercialización | Clin Drug Investig | Efectividad y satisfacción con zolmitriptán 5 mg en spray nasal en la práctica real |
| [25538676](https://pubmed.ncbi.nlm.nih.gov/25538676/) | 2014 | Revisión | Front Neurol | Opciones de tratamiento actuales en migraña vestibular |
| [22298171](https://pubmed.ncbi.nlm.nih.gov/22298171/) | 2012 | Reporte de caso | Cardiol J | Infarto agudo de miocardio inducido por zolmitriptán en una mujer de 45 años (señal de seguridad cardiovascular) |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 74381 | ZOLMITRIPTAN FLAS TEVA-RATIO 5 mg COMPRIMIDOS BUCODISPERSABLES EFG | COMPRIMIDO BUCODISPERSABLE | Teva Pharma S.L.U. | Comercializada |
| 74379 | ZOLMITRIPTAN FLAS TEVA-RATIO 2,5 mg COMPRIMIDOS BUCODISPERSABLES EFG | COMPRIMIDO BUCODISPERSABLE | Teva Pharma S.L.U. | Comercializada |
| 74364 | ZOLMITRIPTAN FLAS STADA 5 mg COMPRIMIDOS BUCODISPERSABLES EFG | COMPRIMIDO BUCODISPERSABLE | Laboratorio Stada S.L. | Comercializada |
| 75298 | ZOLMITRIPTAN NORMON 2,5 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Normon S.A. | Comercializada |
| 61826 | ZOMIG 2,5 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Grünenthal Pharma S.A. | Comercializada |
| 74376 | ZOLMITRIPTAN FLAS QUALIGEN 2,5 mg COMPRIMIDOS BUCODISPERSABLES EFG | COMPRIMIDO BUCODISPERSABLE | Neuraxpharm Spain S.L. | Comercializada |
| 65795 | ZOMIG FLAS 5 mg COMPRIMIDOS BUCODISPERSABLES | COMPRIMIDO BUCODISPERSABLE | Grünenthal Pharma S.A. | Comercializada |
| 76337 | ZOLMITRIPTAN VISO FARMACEUTICA 2,5 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Glenmark Arzneimittel Gmbh | Comercializada |
| 65163 | ZOMIG 5 mg SOLUCION PARA PULVERIZACION NASAL | SOLUCION PARA PULVERIZACION NASAL | Grünenthal Pharma S.A. | Comercializada |
| 3533665IP | ZOMIG FLAS 2,5 mg COMPRIMIDOS BUCODISPERSABLES | COMPRIMIDO BUCODISPERSABLE | Laboratoires Grunenthal | Comercializada |

Se muestran 10 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-zolmitriptan-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ZOLMITRIPTAN FLAS TEVA-RATIO 5 mg COMPRIMIDOS BUCODISPERSABLES EFG (número de registro 74381), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Zolmitriptán está indicado en adultos a partir de 18 años para el tratamiento agudo de la cefalea migrañosa con o sin aura.

Fuente: [ZOLMITRIPTAN FLAS TEVA-RATIO 5 mg COMPRIMIDOS BUCODISPERSABLES EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/74381/FT_74381.html), sección 4.1 Indicaciones terapéuticas; número de registro 74381; ficha técnica actualizada: 2026-11-21; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-zolmitriptan-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones (según el grafo de conocimiento, no el prospecto):** hipertensión, enfermedad coronaria, infarto de miocardio, angina de Prinzmetal, síndrome de Wolff-Parkinson-White, ictus y accidente isquémico transitorio, isquemia cerebral, insuficiencia vertebrobasilar, enfermedad vascular periférica, enfermedad de Raynaud, enfermedad intestinal isquémica, **migraña hemipléjica familiar o esporádica**, enfermedad renal, hepática y de la vesícula biliar, y hemoglobinopatías.
- **Interacciones farmacológicas:** se identificaron 82 interacciones. Entre las de nivel **mayor** figuran lorcaserina, dolasetrón, palonosetrón, ondansetrón, granisetrón, dexfenfluramina, fenfluramina y sibutramina (riesgo asociado a efectos serotoninérgicos y a otros mecanismos). Entre las de nivel moderado: morfina, cimetidina y ácido obeticólico.
- **Señal de caso:** hay un reporte de infarto de miocardio asociado a zolmitriptán, coherente con las precauciones cardiovasculares de la clase.

Para advertencias y contraindicaciones oficiales, consultar el prospecto de la AEMPS.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el modelo y en literatura general sobre migraña (nivel L4), sin ensayos clínicos ni datos específicos del subtipo. Además, la posible vasoconstricción genera una preocupación de seguridad que impide recomendar avanzar sin más análisis.

**Para avanzar se necesita:**
- Datos de eficacia y seguridad específicos en migraña con aura de tronco encefálico (series de casos, estudios observacionales o ensayos).
- Revisión del prospecto oficial de la AEMPS para advertencias y contraindicaciones, especialmente sobre migraña con aura de tronco encefálico y migraña hemipléjica.
- Datos detallados del mecanismo de acción desde DrugBank.
- Evaluación del riesgo cardiovascular y cerebrovascular en la población candidata.
- Texto de indicaciones aprobadas de las autorizaciones españolas, que no figura en los datos compilados.

*Nota: las otras dos predicciones (atrofodermia vermiculada y uleritema ofriogenes) no tienen ensayos, literatura ni vínculo mecanístico identificable, por lo que quedan en espera (Hold) como probables artefactos de la red del modelo.*

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Hay 20 autorizaciones vigentes en total (todas de monofármaco), sin ninguna cancelada" | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Zolmiptriptan (zolmitriptan) prescribing information, Glenmark Pharmaceuticals Inc., USA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a734b368-6008-441c-ab44-5634e46be9a4) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ZOLMITRIPTAN FLAS TEVA-RATIO 5 mg COMPRIMIDOS BUCODISPERSABLES EFG | Sección con fuente añadida | [ZOLMITRIPTAN FLAS TEVA-RATIO 5 mg COMPRIMIDOS BUCODISPERSABLES EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/74381/FT_74381.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

