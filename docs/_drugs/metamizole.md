---
layout: default
title: Metamizole
parent: Evidencia moderada (L3-L4)
nav_order: 509
evidence_level: L4
indication_count: 9
last_modified_at: 2026-12-25
description: "Metamizole: nueva indicación predicha, Artritis reumatoide (nivel de evidencia L4). Indicación original: No disponible en los datos compilados (los textos de indicación de la…"
monitor_inn: "metamizole"
predicted_indications: ["rheumatoid arthritis", "migraine disorder", "exostosis", "migraine with brainstem aura", "gout", "antithrombin deficiency type 2", "brachydactyly-syndactyly syndrome", "tendinitis", "factor 5 excess with spontaneous thrombosis"]
drugbank_id: DB04817
---

# Metamizole
{: .fs-9 }

Nivel de evidencia: **L4** | Indicaciones predichas: **9** 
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

## Metamizol: De Indicación No Especificada en la Ficha a Artritis Reumatoide
{: .text-alpha }

## Resumen en Una Frase

Metamizol es un analgésico y antipirético no opioide, con una débil actividad antiinflamatoria; en los datos de CIMA (AEMPS) figura en múltiples formas farmacéuticas (cápsulas, solución inyectable, supositorios, gotas, granulado y comprimidos). El modelo TxGNN predice que podría ser efectivo para **artritis reumatoide**, aunque no hay **ningún ensayo clínico** registrado y las **9 publicaciones** disponibles tratan sobre todo de seguridad y patrones de prescripción, no de eficacia. Entre las predicciones, la de **migraña** es la que cuenta con mayor respaldo clínico (L3).

<!-- review:begin es-lic-20261201p-metamizole-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Metamizol es un analgésico y antipirético no opioide, con una débil actividad antiinflamatoria, comercializado en España en múltiples formas farmacéuticas (cápsulas, solución inyectable, supositorios, gotas, granulado y comprimidos)." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201p-metamizole-1 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los datos compilados (los textos de indicación de las autorizaciones están vacíos) |
| Nueva Indicación Predicha | Artritis reumatoide |
| Puntaje de Predicción TxGNN | 0,9978 |
| Nivel de Evidencia | L4 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 13; autorizadas no comercializadas: 2; revocadas o suspendidas: 5) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

> **Nota:** La indicación con puntaje más alto (artritis reumatoide) tiene evidencia débil. La migraña (puntaje 0,9972, nivel L3, recomendación "Pregunta de investigación") es la candidata con mayor respaldo clínico y se describe en la sección de alternativas dentro de la conclusión.

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Metamizole es (traducción no oficial): «Inhibidor de la ciclooxigenasa». Texto original en inglés: "Cyclooxygenase inhibitor" ([ChEMBL CHEMBL3989803 (dipyrone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3989803), CC BY-SA 3.0; consultado el 2026-12-01). Según la información conocida, metamizol es un analgésico/antipirético que inhibe la síntesis de prostaglandinas (inhibición de COX, central y periférica) y modula las vías nociceptivas, con una actividad antiinflamatoria débil.

En la artritis reumatoide, metamizol podría ofrecer, como mucho, alivio sintomático del dolor. La literatura recuperada trata principalmente de seguridad (agranulocitosis en uso concomitante con metotrexato, interacciones, alergias a fármacos) y de patrones de prescripción. No hay evidencia de actividad modificadora de la enfermedad. El alto puntaje de TxGNN probablemente refleja la similitud de clase con analgésicos/AINE y no está respaldado por datos de eficacia clínica.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

<!-- review:begin es-lic-20261105-metamizole-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Se muestran 5 de las 20 autorizaciones vigentes (todas de medicamentos con un solo principio activo)." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-metamizole-1 -->

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [42604876](https://pubmed.ncbi.nlm.nih.gov/42604876/) | 2026 | Análisis de farmacovigilancia | Naunyn-Schmiedeberg's Arch Pharmacol | Análisis de EudraVigilance sobre notificaciones de agranulocitosis con metotrexato en AR cuando se registra también el uso de metamizol |
| [40188149](https://pubmed.ncbi.nlm.nih.gov/40188149/) | 2025 | Análisis de farmacovigilancia | Arthritis Res Ther | Reacciones adversas renales y hepáticas del metotrexato en AR y posible papel de analgésicos concomitantes |
| [33825975](https://pubmed.ncbi.nlm.nih.gov/33825975/) | 2021 | Análisis de datos de reclamaciones | Z Rheumatol | Frecuencia de prescripción de analgésicos en enfermedades reumáticas en Alemania |
| [21412604](https://pubmed.ncbi.nlm.nih.gov/21412604/) | 2011 | Cohorte | Rev Bras Reumatol | Interacciones farmacológicas potenciales en pacientes con AR (polifarmacia) |
| [23238666](https://pubmed.ncbi.nlm.nih.gov/23238666/) | 2013 | Estudio farmacodinámico | Thromb Haemost | Interacción de AINE con la inhibición plaquetaria de la aspirina |
| [18679134](https://pubmed.ncbi.nlm.nih.gov/18679134/) | 2008 | Cohorte | J Clin Rheumatol | Alergias a fármacos posiblemente más frecuentes en lupus que en AR |
| [2041854](https://pubmed.ncbi.nlm.nih.gov/2041854/) | 1991 | Reporte de caso | Postgrad Med J | Insuficiencia exocrina tipo Sjögren tras necrólisis epidérmica tóxica inducida por metamizol |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 85970 | METAMIZOL COMBIX 575 MG CAPSULAS DURAS EFG | CÁPSULA DURA | Laboratorios Combix S.L.U. | Comercializada |
| 89205 | TURBET 1000 MG COMPRIMIDOS RECUBIERTOS CON PELÍCULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Aristo Pharma Gmbh | Comercializada |
| 88872 | METAMIZOL BASI 500 MG/ML SOLUCION INYECTABLE EFG | SOLUCIÓN INYECTABLE | Laboratorios Basi Industria Farmaceutica S.A. | Comercializada |
| 85080 | METAMIZOL VIR 575 MG CAPSULAS DURAS EFG | CÁPSULA DURA | Industria Quimica Y Farmaceutica Vir S.A. | Comercializada |
| 51345 | ALGI-MABO 0,4 G/ML SOLUCIÓN INYECTABLE Y PARA PERFUSIÓN | SOLUCIÓN INYECTABLE | Mabo Farma S.A. | Comercializada |
| 86828 | METAMIZOL VIATRIS 575 MG CAPSULAS DURAS EFG | CÁPSULA DURA | Viatris Pharmaceuticals S.L. | Comercializada |
| 63430 | METAMIZOL NORMON 0,4 G/ ML SOLUCION INYECTABLE Y PARA PERFUSION EFG | SOLUCIÓN INYECTABLE | Laboratorios Normon S.A. | Comercializada |
| 42304 | NOLOTIL 0,4 g/ml SOLUCION INYECTABLE Y PARA PERFUSION | SOLUCIÓN INYECTABLE | Boehringer Ingelheim Espana S.A. | Comercializada |
| 68152 | METAMIZOL ARISTO 575 mg CAPSULAS EFG | CÁPSULA DURA | Aristo Pharma Iberia S.L. | Comercializada |
| 68224 | METAMIZOL KERN PHARMA 575 mg CAPSULAS DURAS EFG | CÁPSULA DURA | Kern Pharma S.L. | Comercializada |

Se muestran 10 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-metamizole-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TURBET 1000 MG COMPRIMIDOS RECUBIERTOS CON PELÍCULA (número de registro 89205), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Metamizol está indicado en adolescentes a partir de 15 años y adultos con:
> - dolor agudo intenso post-operatorio o post-traumático;
> - cólicos;
> - dolor de origen tumoral;
> - otros dolores agudos o crónicos intensos en los que no estén indicadas otras medidas terapéuticas;
> - fiebre alta que no responde a otras medidas terapéuticas.

Fuente: [TURBET 1000 MG COMPRIMIDOS RECUBIERTOS CON PELÍCULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/89205/FT_89205.html), sección 4.1 Indicaciones terapéuticas; número de registro 89205; ficha técnica actualizada: 2026-04-22; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-metamizole-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

Como contexto adicional, la literatura recuperada señala un riesgo de agranulocitosis asociado a metamizol (especialmente relevante en uso concomitante con metotrexato en AR) y una señal preclínica de cefalea por abuso de medicación.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Para artritis reumatoide solo existe predicción del modelo y literatura de seguridad, sin datos de eficacia ni ensayos registrados. Además, el riesgo de agranulocitosis es especialmente preocupante en pacientes que reciben metotrexato.

**Alternativa a considerar:** La migraña (L3, "Pregunta de investigación") cuenta con un ensayo aleatorizado de comparador activo (PMID 18545786, lisina clonixinato vs. dipirona en crisis graves), revisiones y datos de práctica en urgencias, incluida una cohorte española. Las demás predicciones (exostosis, gota, déficit de antitrombina tipo 2, síndrome de braquidactilia-sindactilia, tendinitis y exceso de factor V) no tienen evidencia y deben mantenerse en espera.

**Para avanzar se necesita:**
- Texto de indicaciones y datos de seguridad del prospecto de AEMPS (advertencias y contraindicaciones)
- Datos del mecanismo de acción en DrugBank
- Para migraña: ensayos controlados específicos y una evaluación del riesgo-beneficio que incluya la agranulocitosis y la cefalea por abuso de medicación
- Para artritis reumatoide: estudios de eficacia (no solo de seguridad) antes de reconsiderar la decisión

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Se muestran 5 de las 20 autorizaciones vigentes (todas de medicamentos con un solo principio activo)" | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-01 | «comercializado en cápsulas, …, supositorios, granulado …» → figura en CIMA en esas formas; sin estado | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL3989803 (dipyrone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3989803) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TURBET 1000 MG COMPRIMIDOS RECUBIERTOS CON PELÍCULA | Sección con fuente añadida | [TURBET 1000 MG COMPRIMIDOS RECUBIERTOS CON PELÍCULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/89205/FT_89205.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

