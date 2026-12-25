---
layout: default
title: Talc
parent: Solo predicción del modelo (L5)
nav_order: 761
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Talc: nueva indicación predicha, Enfermedad trombótica (nivel de evidencia L5). Indicación original: No disponible en los datos compilados (la autorización no incluye tex…"
monitor_inn: "talc"
predicted_indications: ["thrombotic disease", "exostosis", "rheumatoid arthritis", "bronchitis", "heparin cofactor 2 deficiency", "factor 5 excess with spontaneous thrombosis", "antithrombin deficiency type 2", "vein disease", "fibromyalgia", "myositis fibrosa"]
drugbank_id: DB09511
---

# Talc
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

## Talco: De Uso Dermatológico en Polvo Cutáneo a Enfermedad Trombótica (predicción del modelo)
{: .text-alpha }

## Resumen en Una Frase

El talco está autorizado en España como polvo cutáneo (ICTIOMEN POLVO), aunque la ficha de autorización no incluye un texto de indicación.
El modelo TxGNN predice que podría ser efectivo para **enfermedad trombótica**, pero **no hay ensayos clínicos** y las 11 publicaciones recuperadas describen al talco como **causa** de eventos trombóticos y embólicos, no como tratamiento.
La predicción carece de respaldo clínico y presenta una señal de seguridad.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los datos compilados (la autorización no incluye texto de indicación) |
| Nueva Indicación Predicha | Enfermedad trombótica |
| Puntaje de Predicción TxGNN | 0,9985 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 2; revocadas o suspendidas: 1) |
| Número de Autorizaciones | 2 (comercializadas: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Talc (traducción no oficial): «Se considera que el talco instilado en la cavidad pleural provoca una reacción inflamatoria. Esta reacción favorece la adherencia de la pleura visceral y la parietal para impedir la reacumulación de aire o líquido pleural.» Texto original en inglés: "Talc instilled into the pleural cavity is thought to result in an inflammatory reaction. This reaction promotes adherence of the visceral and parietal pleura to prevent reaccumulation of pleural air or fluid." ([DailyMed: Steritalc 2G (talc) prescribing information, Novatech SA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c94e51d9-beef-4b06-e053-2a95a90a754a), versión del 2025-06-25; consultado el 2026-11-19). El talco (silicato de magnesio) consta en los datos de CIMA (AEMPS) en preparados de uso tópico (pomada y polvo cutáneo), y no se dispone de una indicación aprobada documentada en los datos compilados.

<!-- review:begin es-lic-20261201s-talc-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "El talco (silicato de magnesio) se comercializa en España como polvo cutáneo de uso tópico, y no se dispone de una indicación aprobada documentada en los datos compilados." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-talc-1 -->

La literatura recuperada no respalda un efecto terapéutico en trombosis. Describe que el talco inyectado por vía intravenosa (por ejemplo, en consumidores de drogas que inyectan comprimidos triturados) provoca microembolia pulmonar, hipertensión pulmonar angiotrombótica, granulomatosis y microembolización retiniana y cerebral. El alto puntaje proviene del modelo TxGNN (deep learning) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica ni una relación terapéutica.

Por ello, **el reposicionamiento del talco para trombosis es biológicamente poco plausible** y supone una señal de seguridad.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Todas las publicaciones son de tipo revisión, reporte de caso o serie de casos; ninguna es un ECA ni muestra beneficio terapéutico.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [7756380](https://pubmed.ncbi.nlm.nih.gov/7756380/) | 1995 | Revisión | Current Opinion in Oncology | Complicaciones intratorácicas de la neoplasia; la trombosis con síndrome de vena cava superior aumenta con los catéteres venosos |
| [4854601](https://pubmed.ncbi.nlm.nih.gov/4854601/) | 1974 | Serie de casos | J Can Assoc Radiol | Granulomatosis por talco e hipertensión pulmonar angiotrombótica en adictos a drogas |
| [1784766](https://pubmed.ncbi.nlm.nih.gov/1784766/) | 1991 | Sin clasificar | Rev Clin Esp | Dos casos de granulomatosis pulmonar angiotrombótica por talco en adictos a drogas intravenosas |
| [6893924](https://pubmed.ncbi.nlm.nih.gov/6893924/) | 1981 | Reporte de caso | Arch Pathol Lab Med | Embolia pulmonar y granulomatosis por celulosa microcristalina inyectada; la trombosis es la lesión vascular principal |
| [7387487](https://pubmed.ncbi.nlm.nih.gov/7387487/) | 1980 | Reporte de caso | Arch Neurol | Síndrome medular medial con granulomatosis sistémica por talco e infartos isquémicos |
| [4692998](https://pubmed.ncbi.nlm.nih.gov/4692998/) | 1973 | Reporte de caso | Am J Med Sci | Microembolización retiniana y cerebral de talco en un consumidor de drogas |
| [23700302](https://pubmed.ncbi.nlm.nih.gov/23700302/) | 2013 | Reporte de caso | Dtsch Med Wochenschr | Insuficiencia cardíaca derecha aguda tras inyección intravenosa de heroína y flunitrazepam triturado |
| [8537192](https://pubmed.ncbi.nlm.nih.gov/8537192/) | 1995 | Serie de casos | Int Ophthalmol | Zona avascular foveal en oclusión de rama venosa retiniana; la retinopatía por talco se cita como enfermedad vaso-oclusiva |
| [35648447](https://pubmed.ncbi.nlm.nih.gov/35648447/) | 2022 | Reporte de caso | Tex Heart Inst J | Síndrome de Trousseau en una paciente con neoplasia de colon oculta; sin relación terapéutica con el talco |
| [8010794](https://pubmed.ncbi.nlm.nih.gov/8010794/) | 1994 | Serie de casos | Ann Thorac Surg | Cirugía toracoscópica en quilotórax; sin relación con tratamiento de trombosis |
| [41646593](https://pubmed.ncbi.nlm.nih.gov/41646593/) | 2026 | Reporte de caso | Cureus | Neumotórax recurrente tras neumonectomía manejado con ECMO; sin relación con trombosis |

---

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 32958 | AMNIOLINA POMADA | POMADA | Laboratorio Reig Jofre, S.A. | Comercializada |
| 48911 | ICTIOMEN POLVO | POLVO CUTÁNEO | Casen Recordati S.L. | Revocada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lic-20261201s-talc-2 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Titular: Casen Recordati S.L. (autorización vigente, monofármaco)." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-talc-2 -->

---

<!-- review:begin es-lsmpc-20261225-talc-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de AMNIOLINA POMADA (número de registro 32958), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Prevención y tratamiento de la dermatitis del área del pañal y prevención de las escoceduras e irritaciones en otras zonas de roce con la ropa u otras zonas de la piel.
> Amniolina pomada está indicada en niños y adultos incontinentes.

Fuente: [AMNIOLINA POMADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/32958/FT_32958.html), sección 4.1 Indicaciones terapéuticas; número de registro 32958; ficha técnica actualizada: 2016-10-24; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-talc-1 -->

## Consideraciones de Seguridad

- **Interacciones farmacológicas**: no se encontraron interacciones en la consulta realizada.
- **Señal de seguridad de la literatura**: la administración intravenosa o inhalada de talco se asocia con embolia, granulomatosis, hipertensión pulmonar angiotrombótica, microembolización retiniana/cerebral y enfermedad respiratoria (endobronquitis, estenosis de la vía aérea, neumoconiosis). Esto es incompatible con un uso en trombosis.

No se dispone de datos de advertencias ni contraindicaciones del prospecto; consultar el prospecto de la AEMPS.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo; la literatura apunta a que el talco causa eventos trombóticos y embólicos, no a que los trate. No existen ensayos clínicos ni un mecanismo plausible, y hay una señal de seguridad clara.

**Para avanzar se necesita:**
- Obtener y revisar el prospecto de la AEMPS (advertencias, contraindicaciones e indicación aprobada).
- Obtener datos del mecanismo de acción (por ejemplo, desde DrugBank).
- Confirmar si el puntaje del modelo TxGNN (deep learning), que puede reflejar similitudes aprendidas entre enfermedades relacionadas y no evidencia biológica, corresponde a un efecto adverso y no terapéutico.
- Valorar otras indicaciones predichas solo si aparece evidencia directa; las demás (exóstosis, artritis reumatoide, bronquitis, déficit de cofactor II de heparina, entre otras) tienen evidencia L4-L5 y tampoco muestran respaldo terapéutico.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Steritalc 2G (talc) prescribing information, Novatech SA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c94e51d9-beef-4b06-e053-2a95a90a754a) |
| 2026-12-01 | «se comercializa como polvo cutáneo» → consta en CIMA en pomada y polvo cutáneo | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-01 | «Casen Recordati, autorización vigente» → eliminado; titulares en la tabla | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de AMNIOLINA POMADA | Sección con fuente añadida | [AMNIOLINA POMADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/32958/FT_32958.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

