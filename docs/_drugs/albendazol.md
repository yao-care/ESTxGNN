---
layout: default
title: Albendazol
parent: Solo predicción del modelo (L5)
nav_order: 35
evidence_level: L5
indication_count: 1
drugbank_id: DB00518
monitor_inn: "Albendazole"
predicted_indications: ["coenurosis"]
last_modified_at: 2026-12-25
description: "Albendazol: nueva indicación predicha, Cenurosis (coenurosis) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 1 (comercializadas: 1)"
---

# Albendazol
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **1** 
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

## Albendazol: Cenurosis (coenurosis)
{: .text-alpha }

## Resumen en Una Frase

Albendazol es un antihelmíntico de la familia de los bencimidazoles, comercializado actualmente en España.
El modelo TxGNN predice que podría ser útil para **Cenurosis (coenurosis)**, con un puntaje de 0.9983.
Los datos compilados incluyen **9 ensayos clínicos** y **20 publicaciones**, pero todos tratan de neurocisticercosis u otras formas de cisticercosis. Ninguno estudia directamente la cenurosis.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Cenurosis (coenurosis) |
| Puntaje de Predicción TxGNN | 0.9983 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Albendazol (traducción no oficial): «ALBENZA (albendazol) es un fármaco antihelmíntico sintético de la clase de los bencimidazoles. […] ALBENZA se une al sitio sensible a la colchicina de la β-tubulina e inhibe su polimerización en microtúbulos. La disminución de los microtúbulos en las células intestinales de los parásitos reduce su función de absorción, en especial la captación de glucosa por las formas adultas y larvarias de los parásitos, y también agota las reservas de glucógeno.» Texto original en inglés: "ALBENZA (albendazole) is a synthetic, antihelminthic drug of the class benzimidazole. […] ALBENZA binds to the colchicine-sensitive site of β-tubulin inhibiting their polymerization into microtubules. The decrease in microtubules in the intestinal cells of the parasites decreases their absorptive function, especially the uptake of glucose by the adult and larval forms of the parasites, and also depletes glycogen storage." ([DailyMed: Albenza (albendazole) prescribing information, Amneal Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1977a867-0ee1-44c0-8da3-fe59c48699f5), versión del 2019-09-23; consultado el 2026-12-21). Por conocimiento farmacológico general, y no por los datos compilados, albendazol se une a la beta-tubulina de los helmintos. Esto altera la formación de microtúbulos y la captación de glucosa del parásito. Su metabolito activo, el sulfóxido de albendazol, alcanza el sistema nervioso central.

La cenurosis la causan larvas de tenias del género *Taenia*, principalmente *T. multiceps*. Estas están emparentadas con *T. solium*, el agente de la cisticercosis. Albendazol es un tratamiento de referencia en la neurocisticercosis, y de ahí viene la plausibilidad biológica de la predicción.

La extrapolación tiene límites claros. El cenuro suele ser un quiste más grande, con múltiples protoscólices, y el efecto de masa a menudo exige cirugía. Por eso, la eficacia en neurocisticercosis no demuestra eficacia en cenurosis. Hoy la predicción es una hipótesis de investigación y no un hecho establecido.

---

## Evidencia de Ensayos Clínicos

Ninguno de los ensayos siguientes incluye población con cenurosis. Todos son evidencia indirecta, procedente de neurocisticercosis o cisticercosis subaracnoidea.

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00290823](https://clinicaltrials.gov/study/NCT00290823) | Fase 3 | Completado | 110 | Dosis aumentadas de corticoides frente a dosis estándar para reducir las convulsiones en neurocisticercosis intraparenquimatosa. No aísla el efecto de albendazol. |
| [NCT00283699](https://clinicaltrials.gov/study/NCT00283699) | Fase 3 | Completado | 178 | Estudio piloto: albendazol frente a tratamiento sintomático en neurocisticercosis, con evolución clínica y desaparición de quistes como variables. |
| [NCT06376396](https://clinicaltrials.gov/study/NCT06376396) | Fase 4 | Aún sin reclutar | 300 | Praziquantel más albendazol frente a albendazol solo en neurocisticercosis parenquimatosa activa (Tanzania y Zambia). Sin resultados. |
| [NCT00004403](https://clinicaltrials.gov/study/NCT00004403) | No aplica | Completado | 120 | Estudio aleatorizado de albendazol frente a placebo en epilepsia por neurocisticercosis. Evalúa gravedad de la epilepsia y regresión de quistes. |
| [NCT06565507](https://clinicaltrials.gov/study/NCT06565507) | Fase 2/3 | Aún sin reclutar | 544 | Oxfendazol en pauta única o múltiple frente al tratamiento estándar en cisticercosis cerebral parenquimatosa leve. El fármaco en estudio no es albendazol. Sin resultados. |
| [NCT00441285](https://clinicaltrials.gov/study/NCT00441285) | Fase 2/3 | Completado | 156 | Seguridad y eficacia de praziquantel más albendazol para curar la neurocisticercosis. |
| [NCT00133458](https://clinicaltrials.gov/study/NCT00133458) | Fase 3 | Retirado | 0 | Comparaba uno frente a dos meses de albendazol en cisticercosis subaracnoidea. No inscribió pacientes, por lo que no aporta evidencia. |
| [NCT02947581](https://clinicaltrials.gov/study/NCT02947581) | Fase 3 | Terminado | 107 | Albendazol más praziquantel frente a albendazol solo en cisticercosis subaracnoidea. No consta el motivo de la finalización. |
| [NCT02243644](https://clinicaltrials.gov/study/NCT02243644) | Fase 3 | Completado | 97 | Dos duraciones de albendazol en neurocisticercosis con 5 lesiones o menos en la TC, evaluadas a los 6 meses. |

---

## Evidencia de Literatura

La literatura trata sobre neurocisticercosis o cisticercosis. Ningún artículo aborda la cenurosis, y no hay ECA entre los 10 más relevantes.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [34060667](https://pubmed.ncbi.nlm.nih.gov/34060667/) | 2021 | Revisión sistemática | Cochrane Database of Systematic Reviews | Evalúa los antihelmínticos (albendazol o praziquantel) en neurocisticercosis, con o sin corticoides, y sus posibles efectos adversos. Es indirecta para cenurosis. |
| [30366559](https://pubmed.ncbi.nlm.nih.gov/30366559/) | 2018 | Revisión | Neurologic Clinics | Presentaciones clínicas y manejo de la neurocisticercosis según localización y estadio de las lesiones. |
| [28929415](https://pubmed.ncbi.nlm.nih.gov/28929415/) | 2019 | Revisión | Indian Journal of Pediatrics | Neurocisticercosis pediátrica: manifestaciones variables según número, localización y viabilidad de los quistes. |
| [24365429](https://pubmed.ncbi.nlm.nih.gov/24365429/) | 2014 | Revisión | Handbook of Clinical Neurology | Panorama de la neurocisticercosis como infección helmíntica frecuente del sistema nervioso y causa de epilepsia adquirida. |
| [16170737](https://pubmed.ncbi.nlm.nih.gov/16170737/) | 2005 | Revisión | Seminars in Neurology | Neurocisticercosis como problema de salud pública, con presentación clínica pleomórfica. |
| [12467692](https://pubmed.ncbi.nlm.nih.gov/12467692/) | 2002 | Revisión | The Lancet Infectious Diseases | Actualización sobre taeniosis y cisticercosis por *Taenia solium*, con epidemiología y diagnóstico. |
| [22702323](https://pubmed.ncbi.nlm.nih.gov/22702323/) | 2012 | Revisión | Expert Review of Anti-infective Therapy | Granuloma cisticercoso solitario, forma frecuente de neurocisticercosis en India y el sudeste asiático. |
| [32032029](https://pubmed.ncbi.nlm.nih.gov/32032029/) | 2019 | Reporte de caso | Journal of Infection in Developing Countries | Varón de 51 años con neurocisticercosis sin diagnosticar durante más de dos décadas. |
| [28233725](https://pubmed.ncbi.nlm.nih.gov/28233725/) | 2017 | Reporte de caso o revisión | Journal of Infection and Public Health | Neurocisticercosis racemosa en un niño de 12 años con cefalea, vómitos y somnolencia. |
| [29884714](https://pubmed.ncbi.nlm.nih.gov/29884714/) | 2018 | Reporte de caso | BMJ Case Reports | Cisticercosis orbitaria en un paciente joven con dolor, diplopía y restricción de movimientos oculares. |

---

## Información de Mercado en España

Albendazol figura como **comercializado** en España, con una autorización de medicamento monocomponente vigente.

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 60407 | ESKAZOLE 400 MG COMPRIMIDOS | COMPRIMIDO | Glaxosmithkline S.A. | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

La indicación aprobada no está registrada en los datos locales.

---

<!-- review:begin es-lsmpc-20261225-albendazol-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ESKAZOLE 400 MG COMPRIMIDOS (número de registro 60407), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Albendazol está indicado en adultos y niños de 6 años o más para el tratamiento de las siguientes infecciones helmínticas sistémicas (ver sección 5.1):
> ? Equinococosis (enfermedad hidatídica)
> Albendazol está indicado en el tratamiento de quistes hepáticos, pulmonares y peritoneales.

Fuente: [ESKAZOLE 400 MG COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/60407/FT_60407.html), sección 4.1 Indicaciones terapéuticas; número de registro 60407; ficha técnica actualizada: 2026-12-02; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-albendazol-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad. Los datos compilados no incluyen advertencias, contraindicaciones ni interacciones farmacológicas registradas para este fármaco.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Ningún ensayo ni publicación estudia directamente la cenurosis, por lo que la evidencia se sitúa en L5. Todo el respaldo procede de la neurocisticercosis, que es una enfermedad distinta, y la plausibilidad biológica no basta para avanzar.

**Para avanzar se necesita:**
- Evidencia directa en cenurosis: series de casos, reportes clínicos o estudios en pacientes con cenurosis tratados con albendazol.
- Una revisión de la literatura específica sobre *Taenia multiceps* y cenurosis humana, incluido el papel de la cirugía frente al tratamiento médico.
- Datos detallados del mecanismo de acción, para consolidar el vínculo mecanístico.
- El prospecto de AEMPS (advertencias, contraindicaciones, interacciones) para completar la evaluación de seguridad.
- Confirmar la compatibilidad de vía y dosis con el escenario clínico, sobre todo en localización cerebral.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Albenza (albendazole) prescribing information, Amneal Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1977a867-0ee1-44c0-8da3-fe59c48699f5) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Albenza (albendazole) prescribing information, Amneal Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1977a867-0ee1-44c0-8da3-fe59c48699f5) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ESKAZOLE 400 MG COMPRIMIDOS | Sección con fuente añadida | [ESKAZOLE 400 MG COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/60407/FT_60407.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

