---
layout: default
title: Apomorphine
parent: Solo predicción del modelo (L5)
nav_order: 61
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Apomorphine: nueva indicación predicha, Polimicrogiria perisilviana con hipoplasia cerebelosa y artrogriposis (nivel de evidencia L5). Indicación original: Enfermedad de Parkinson (y síndromes parki…"
monitor_inn: "Apomorphine"
predicted_indications: ["polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "congenital disorder of glycosylation with defective fucosylation", "retinal dystrophy with or without extraocular anomalies", "Charcot-Marie-Tooth disease, demyelinating, type 1G", "schizophrenia", "myopia X-linked", "atypical glycine encephalopathy", "myopia 26, X-linked, female-limited", "syndromic myopia", "hydranencephaly (disease)"]
---

# Apomorphine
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

## Apomorfina: De Enfermedad de Parkinson a Polimicrogiria perisilviana con hipoplasia cerebelosa y artrogriposis
{: .text-alpha }

## Resumen en Una Frase

Apomorfina es un agonista dopaminérgico no ergolínico, utilizado originalmente para tratar la enfermedad de Parkinson (en particular los episodios "off" en fases avanzadas).
El modelo TxGNN predice que podría ser efectivo para **esquizofrenia** (la predicción con mayor respaldo bibliográfico entre las 10 candidatas), pero **no hay ensayos clínicos** y solo hay **20 publicaciones** de carácter mayoritariamente mecanístico, antiguas o preclínicas, cuya dirección es contraria a un uso terapéutico.

> Nota: la predicción nº 1 del modelo es "polimicrogiria perisilviana con hipoplasia cerebelosa y artrogriposis" (puntaje 0,9975), pero carece por completo de evidencia. Este informe se centra en esquizofrenia por ser la única candidata con literatura disponible; el resto se resume en una tabla al final.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Enfermedad de Parkinson (y síndromes parkinsonianos relacionados) |
| Nueva Indicación Predicha | Esquizofrenia (la predicción nº 1 del modelo es polimicrogiria perisilviana con hipoplasia cerebelosa y artrogriposis) |
| Puntaje de Predicción TxGNN | 0,9969 (esquizofrenia); 0,9975 (polimicrogiria, nº 1) |
| Nivel de Evidencia | L5 (esquizofrenia); L5 (polimicrogiria) |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 12 de 16; autorizadas no comercializadas: 1; revocadas o suspendidas: 3) |
| Número de Autorizaciones | 16 (comercializadas: 12) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Apomorphine (traducción no oficial): «ONAPGO es un agonista dopaminérgico no ergolínico con alta afinidad de unión in vitro por el receptor dopaminérgico D4 y afinidad moderada por los receptores dopaminérgicos D2, D3 y D5, y por los receptores adrenérgicos α1D, α2B y α2C. Se desconoce el mecanismo de acción preciso de ONAPGO como tratamiento de la enfermedad de Parkinson, aunque se cree que se debe a la estimulación de los receptores dopaminérgicos postsinápticos de tipo D2 en el núcleo caudado-putamen del cerebro.» Texto original en inglés: "ONAPGO is a non-ergoline dopamine agonist with high in vitro binding affinity for the dopamine D4 receptor, and moderate affinity for the dopamine D2, D3, and D5, and adrenergic α1D, α2B, α2C receptors. The precise mechanism of action of ONAPGO as a treatment for Parkinson's disease is unknown, although it is believed to be due to stimulation of post-synaptic dopamine D2-type receptors within the caudate-putamen in the brain." ([DailyMed: Onapgo (apomorphine hydrochloride) prescribing information, MDD US Operations, LLC, a subsidiary of Supernus Pharmaceuticals, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f3552b6e-5ae7-4993-aa1a-e399c4a7080a), versión del 2026-10-05; consultado el 2026-11-19). Según la información farmacológica conocida, apomorfina es un agonista dopaminérgico con afinidad por los receptores D1, D2, D3, D4 y D5, y también interactúa con receptores serotoninérgicos (5-HT1A, 5-HT2A, 5-HT2B, 5-HT2C), adrenérgicos α2 (A, B y C) y el canal TRPA1. Su eficacia en Parkinson está comprobada.

La relación con la esquizofrenia es la hipótesis dopaminérgica: ambas enfermedades implican alteraciones del sistema dopaminérgico. Sin embargo, la lógica terapéutica es opuesta. En esquizofrenia el tratamiento estándar se basa en antagonistas o agonistas parciales del receptor D2, mientras que un agonista pleno como la apomorfina cabría esperar que empeorase los síntomas positivos. La literatura revisada apunta a que apomorfina se ha usado como sonda de sensibilidad dopaminérgica y respuesta neuroendocrina, no como tratamiento.

Por tanto, la plausibilidad mecanística es débil y el puntaje alto del modelo parece reflejar proximidad en la red de conocimiento (ambas condiciones comparten dianas dopaminérgicas) más que un beneficio terapéutico real.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Se muestran las publicaciones más relevantes de las 20 identificadas para esquizofrenia (sin ECA entre ellas):

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [6372737](https://pubmed.ncbi.nlm.nih.gov/6372737/) | 1984 | Estudio clínico | Arch Gen Psychiatry | Apomorfina a dosis baja (0,75 mg s.c.) vs. placebo en 25 varones esquizofrénicos: sin mejoría ni empeoramiento significativos de síntomas psicóticos ni discinesia tardía |
| [6718635](https://pubmed.ncbi.nlm.nih.gov/6718635/) | 1984 | Estudio clínico (pequeña escala) | Psychopharmacol Bull | Estudio de apomorfina en esquizofrenia (sin resumen disponible) |
| [6682989](https://pubmed.ncbi.nlm.nih.gov/6682989/) | 1983 | Estudio doble ciego | Prog Neuropsychopharmacol Biol Psychiatry | 12 pacientes crónicos: sin diferencia terapéutica global frente a placebo; mejoría en subescalas de ansiedad y depresión |
| [11394190](https://pubmed.ncbi.nlm.nih.gov/11394190/) | 2001 | Revisión/Comentario | J Psychiatry Neurosci | Hay poca o ninguna evidencia de que apomorfina induzca psicosis o exacerbe síntomas psicóticos a dosis que estimulan receptores postsinápticos |
| [1099172](https://pubmed.ncbi.nlm.nih.gov/1099172/) | 1975 | Observación clínica doble ciego | J Neurol Neurosurg Psychiatry | 40 varones, 14 días de apomorfina 1 mg: no aparecieron síntomas esquizofrénicos ni depresión; sin diferencias frente a placebo |
| [540209](https://pubmed.ncbi.nlm.nih.gov/540209/) | 1979 | Estudio neuroendocrino | Br J Psychiatry | Respuestas de GH y prolactina a apomorfina como herramienta de investigación en esquizofrenia |
| [12727131](https://pubmed.ncbi.nlm.nih.gov/12727131/) | 2003 | Estudio clínico | Psychoneuroendocrinology | Respuestas de PRL, ACTH y cortisol a apomorfina en 20 pacientes sin tratamiento |
| [30805732](https://pubmed.ncbi.nlm.nih.gov/30805732/) | 2019 | Revisión | J Neural Transm | Revisión de agonistas dopaminérgicos clásicos, incluida la apomorfina parenteral en Parkinson |
| [33571431](https://pubmed.ncbi.nlm.nih.gov/33571431/) | 2021 | Estudio estructural/mecanístico | Cell | Estructuras crio-EM de complejos de señalización de receptores D1 y D2 |
| [23761388](https://pubmed.ncbi.nlm.nih.gov/23761388/) | 2013 | Preclínico (animal) | J Psychopharmacol | Efecto de MK-801 y agonistas dopaminérgicos en respuesta apetitiva en ratas |

## Información de Mercado en España

Los textos de indicación aprobada no figuran en los datos compilados. Se listan las 5 principales:

<!-- review:begin es-lic-20261105-apomorphine-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Hay 16 autorizaciones vigentes (todas de principio activo único). Los textos de indicación aprobada no figuran en los datos compilados." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-apomorphine-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 88979 | KYNMOBI 25 MG PELÍCULA SUBLINGUAL | PELICULA SUBLINGUAL | Bial Portela & Ca S.A. | Comercializada |
| 88976 | KYNMOBI 10 MG PELÍCULA SUBLINGUAL | PELICULA SUBLINGUAL | Bial Portela & Ca S.A. | Comercializada |
| 88978 | KYNMOBI 20 MG PELÍCULA SUBLINGUAL | PELICULA SUBLINGUAL | Bial Portela & Ca S.A. | Comercializada |
| 85464 | APO-GO POD 5 MG/ML SOLUCION PARA PERFUSION EN CARTUCHO | SOLUCION PARA PERFUSION EN CARTUCHO | Stada Arzneimittel Ag | Comercializada |
| 79174 | DACEPTON 5 MG/ML SOLUCION PARA PERFUSION EFG | SOLUCIÓN INYECTABLE Y PARA PERFUSIÓN | Ever Neuro Pharma Gmbh | Comercializada |

Se muestran 5 de 16 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-apomorphine-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de APODEV 5 MG/ML SOLUCIÓN PARA PERFUSIÓN EFG (número de registro 88396), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento de las fluctuaciones motoras (fenómenos "on-off") en pacientes con enfermedad de Parkinson que no están suficientemente controlados con la medicación antiparkinsoniana oral.

Fuente: [APODEV 5 MG/ML SOLUCIÓN PARA PERFUSIÓN EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/88396/FT_88396.html), sección 4.1 Indicaciones terapéuticas; número de registro 88396; ficha técnica actualizada: 2026-11-30; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-apomorphine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones señaladas en el grafo de conocimiento** (no proceden del texto del prospecto): atrofia multisistémica, síndrome de taquicardia postural ortostática, hipotensión ortostática, discinesia inducida por fármacos, síndrome de QT largo (incluido el familiar), torsades de pointes, enfermedad hepática, enfermedad de la vesícula biliar, trastorno psicótico, trastorno esquizofreniforme, trastorno esquizoafectivo, trastorno mental, deficiencia de potasio, abuso/dependencia de sustancias, enfermedad coronaria, insuficiencia renal, priapismo y trastorno cerebrovascular.
- **Interacciones farmacológicas**: se identificaron 13 interacciones farmacodinámicas con dianas (receptores 5-HT1A/2A/2B/2C, adrenérgicos α2A/2B/2C, dopaminérgicos D1–D5 y TRPA1). No se dispone de interacciones con otros fármacos clasificadas por nivel de gravedad.

Un aspecto crítico: el grafo señala como contraindicados el trastorno psicótico, el esquizofreniforme y el esquizoafectivo, lo que entra en conflicto directo con la indicación predicha. Para el resto de advertencias, consultar el prospecto.

## Otras Predicciones del Modelo (todas sin ensayos ni literatura)

| Rango | Enfermedad predicha | Puntaje TxGNN | Nivel | Valoración |
|------|------|------|------|------|
| 1 | Polimicrogiria perisilviana con hipoplasia cerebelosa y artrogriposis | 0,9975 | L5 | Sin vínculo mecanístico; probable artefacto de red |
| 2 | Trastorno congénito de la glicosilación con fucosilación defectuosa | 0,9973 | L5 | Sin justificación mecanística |
| 3 | Distrofia retiniana con o sin anomalías extraoculares | 0,9971 | L5 | Plausibilidad laxa (dopamina retiniana), sin respaldo |
| 4 | Enfermedad de Charcot-Marie-Tooth desmielinizante tipo 1G | 0,9971 | L5 | Sin vínculo mecanístico |
| 6 | Miopía ligada al X | 0,9969 | L5 | Racional débil; etiología genética |
| 7 | Encefalopatía atípica por glicina | 0,9968 | L5 | Sin vínculo mecanístico |
| 8 | Miopía 26 ligada al X, limitada a mujeres | 0,9964 | L5 | Especulativo |
| 9 | Miopía sindrómica | 0,9960 | L5 | Plausibilidad laxa, solo predicción |
| 10 | Hidranencefalia | 0,9954 | L5 | Sin vínculo plausible |

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existen ensayos clínicos y la literatura sobre esquizofrenia (nivel L4) es antigua, de pequeña escala o mecanística, sin mostrar beneficio terapéutico; además, el mecanismo agonista dopaminérgico choca con el tratamiento estándar y el grafo de conocimiento registra los trastornos psicóticos como contraindicación. El resto de predicciones son solo computacionales (L5).

**Para avanzar se necesita:**
- Datos del mecanismo de acción de apomorfina (consultar DrugBank).
- Advertencias y contraindicaciones del prospecto de la AEMPS, hoy no disponibles, lo que impide el cribado de seguridad.
- Textos de indicación aprobada de las autorizaciones españolas.
- Evidencia clínica directa que justifique reconsiderar la hipótesis; de lo contrario, descartar esquizofrenia y priorizar otras líneas.
- Evaluación de compatibilidad de vía de administración (actualmente pendiente).

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "Hay 16 autorizaciones vigentes (todas de principio activo único)" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Onapgo (apomorphine hydrochloride) prescribing information, MDD US Operations, LLC, a subsidiary of Supernus Pharmaceuticals, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f3552b6e-5ae7-4993-aa1a-e399c4a7080a) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de APODEV 5 MG/ML SOLUCIÓN PARA PERFUSIÓN EFG | Sección con fuente añadida | [APODEV 5 MG/ML SOLUCIÓN PARA PERFUSIÓN EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/88396/FT_88396.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

