---
layout: default
title: Etoposide
parent: Solo predicción del modelo (L5)
nav_order: 318
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "etoposide"
predicted_indications: ["well-differentiated fetal adenocarcinoma of the lung", "primary pulmonary lymphoma", "pulmonary blastoma", "Ewing sarcoma", "botryoid-type embryonal rhabdomyosarcoma of the vagina", "rhabdomyosarcoma (disease)", "embryonal extrahepatic bile duct rhabdomyosarcoma", "parameningeal embryonal rhabdomyosarcoma", "extrahepatic bile duct rhabdomyosarcoma", "prostate embryonal rhabdomyosarcoma"]
description: "Etoposide: nueva indicación predicha, Well-differentiated fetal adenocarcinoma of the lung (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 7 (comercializadas: 6)"
---

# Etoposide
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

## Etoposide: Well-differentiated fetal adenocarcinoma of the lung
{: .text-alpha }

## Resumen en Una Frase

Etopósido es un inhibidor de la topoisomerasa II utilizado originalmente en el tratamiento del carcinoma pulmonar de células pequeñas y de tumores de células germinales testiculares (seminoma, tumor del saco vitelino, teratoma).
El modelo TxGNN predice que podría ser efectivo para el **Sarcoma de Ewing**,
con **32 ensayos clínicos** y **20 publicaciones** que actualmente respaldan esta dirección (incluidos varios ensayos de Fase 3 completados). Cabe señalar que en esta indicación el etopósido ya forma parte del tratamiento estándar en combinación con ifosfamida.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Well-differentiated fetal adenocarcinoma of the lung |
| Puntaje de Predicción TxGNN | 0.9994 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 6 de 7; revocadas o suspendidas: 1) |
| Número de Autorizaciones | 7 (comercializadas: 6) |
| Decisión Recomendada | Proceed with Guardrails |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Etoposide (traducción no oficial): «El etopósido provoca la inducción de roturas de las cadenas de ADN mediante una interacción con la ADN-topoisomerasa II o la formación de radicales libres, lo que conduce a la detención del ciclo celular, principalmente en la fase G2 del ciclo celular, y a la muerte celular.» Texto original en inglés: "Etoposide causes the induction of DNA strand breaks by an interaction with DNA-topoisomerase II or the formation of free radicals, leading to cell cycle arrest, primarily at the G2 stage of the cell cycle, and cell death." ([DailyMed: Avopef (etoposide) prescribing information, AVYXA Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=acc1e443-ef7b-486f-a638-710a20e81059), versión del 2026-10-07; consultado el 2026-11-19). Según la información conocida, el etopósido es un veneno de la topoisomerasa II: provoca roturas bicatenarias del ADN en células de división rápida. Su eficacia en el carcinoma pulmonar de células pequeñas y en los tumores germinales está comprobada, y mecanísticamente es aplicable a otros tumores de crecimiento rápido.

El sarcoma de Ewing es un tumor agresivo de hueso y partes blandas, propio de niños, adolescentes y adultos jóvenes, muy sensible a agentes genotóxicos como el etopósido. La literatura compilada señala que las células del sarcoma de Ewing sufren estrés transcripcional (bucles R) que bloquea la reparación mediante BRCA1, lo que ayuda a explicar esa sensibilidad (PMID 29513652).

Es importante interpretar esta predicción con cautela: el etopósido, combinado con ifosfamida, ya es parte de los esquemas estándar (VDC/IE, VIDE). No se trata, por tanto, de un reposicionamiento novedoso, sino de un uso confirmado fuera de las indicaciones autorizadas. El efecto debe atribuirse a la combinación y no al etopósido en solitario.

## Evidencia de Ensayos Clínicos

Se muestran los 10 ensayos más relevantes (de 32 registrados para esta indicación).

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00002466](https://clinicaltrials.gov/study/NCT00002466) | Fase 2 | Completado | No informada | Quimioterapia combinada con ciclofosfamida, doxorrubicina, vincristina, etopósido e ifosfamida, seguida de resección y radioterapia en tumores neuroectodérmicos primitivos periféricos o sarcoma de Ewing |
| [NCT00002516](https://clinicaltrials.gov/study/NCT00002516) | Fase 3 | Desconocido | No informada | EICESS 92: comparación aleatorizada de regímenes de quimioterapia con etopósido, más cirugía y radioterapia, en sarcoma de Ewing |
| [NCT00006734](https://clinicaltrials.gov/study/NCT00006734) | Fase 3 | Completado | 587 | Intensificación de la quimioterapia por compresión de intervalos en sarcoma de Ewing y tumores relacionados |
| [NCT00020566](https://clinicaltrials.gov/study/NCT00020566) | Fase 3 | Desconocido | 1200 | EURO-E.W.I.N.G.99: quimioterapia con o sin radioterapia y/o cirugía, con apoyo de trasplante de progenitores |
| [NCT01231906](https://clinicaltrials.gov/study/NCT01231906) | Fase 3 | Completado | 642 | Adición de vincristina-topotecán-ciclofosfamida al tratamiento estándar de 5 fármacos (incluye etopósido) en sarcoma de Ewing no metastásico |
| [NCT02063022](https://clinicaltrials.gov/study/NCT02063022) | Fase 3 | Completado | 278 | Intensificación de dosis frente a tratamiento estándar en sarcoma de Ewing no metastásico |
| [NCT02306161](https://clinicaltrials.gov/study/NCT02306161) | Fase 3 | Activo, sin reclutar | 312 | Ganitumab añadido a quimioterapia multiagente (incluye etopósido) en sarcoma de Ewing metastásico de diagnóstico reciente |
| [NCT02727387](https://clinicaltrials.gov/study/NCT02727387) | Fase 2 | Completado | 155 | Quimioterapia a altas dosis, radioterapia y consolidación en sarcoma de Ewing metastásico; el etopósido forma parte de la combinación |
| [NCT01864109](https://clinicaltrials.gov/study/NCT01864109) | Fase 2 | Activo, sin reclutar | 83 | Irinotecán y temozolomida añadidos a quimioterapia basada en alquilantes a altas dosis; el etopósido es componente de base |
| [NCT00014313](https://clinicaltrials.gov/study/NCT00014313) | Fase 2 | Terminado | 3 | Cisplatino semanal con etopósido oral en sarcoma de Ewing/PNET con metástasis óseas o de médula ósea; muy pocos pacientes |

## Evidencia de Literatura

Se muestran las 10 publicaciones más relevantes (de 20 recuperadas), priorizando ensayos aleatorizados.

<!-- review:begin es-lic-20261105-etoposide-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Hay 7 autorizaciones vigentes en total, todas de monofármaco; se listan las 5 principales (las otras dos son Etopósido Sandoz y Etopósido Hikma, ambas en concentrado para perfusión)." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-etoposide-1 -->

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [12594313](https://pubmed.ncbi.nlm.nih.gov/12594313/) | 2003 | ECA Fase 3 | N Engl J Med | Estudio INT-0154: la adición de ifosfamida y etopósido a la quimioterapia estándar mejora la supervivencia en sarcoma de Ewing y tumor neuroectodérmico primitivo de hueso de diagnóstico reciente |
| [36522207](https://pubmed.ncbi.nlm.nih.gov/36522207/) | 2022 | ECA Fase 3 | Lancet | EE2012: comparación de dos regímenes de quimioterapia en sarcoma de Ewing de diagnóstico reciente |
| [36669140](https://pubmed.ncbi.nlm.nih.gov/36669140/) | 2023 | ECA Fase 3 | J Clin Oncol | Ganitumab con quimioterapia de intervalos comprimidos en sarcoma de Ewing metastásico (Children's Oncology Group) |
| [23091096](https://pubmed.ncbi.nlm.nih.gov/23091096/) | 2012 | ECA | J Clin Oncol | La quimioterapia de intervalos comprimidos (alternando VDC e IE) en sarcoma de Ewing localizado |
| [31952545](https://pubmed.ncbi.nlm.nih.gov/31952545/) | 2020 | Protocolo de ECA | Trials | Protocolo internacional Euro Ewing 2012 para sarcoma de Ewing de diagnóstico reciente |
| [37403815](https://pubmed.ncbi.nlm.nih.gov/37403815/) | 2023 | Guía de consenso | Cancer | Recomendaciones de consenso del National Ewing Sarcoma Tumor Board para el manejo del sarcoma de Ewing |
| [37651654](https://pubmed.ncbi.nlm.nih.gov/37651654/) | 2023 | Seguimiento a largo plazo | J Clin Oncol | Resultados a largo plazo del estudio AEWS0031 con quimioterapia de intervalos comprimidos |
| [26304893](https://pubmed.ncbi.nlm.nih.gov/26304893/) | 2015 | Revisión | J Clin Oncol | Manejo actual del sarcoma de Ewing y enfoques futuros mediante colaboración |
| [20152770](https://pubmed.ncbi.nlm.nih.gov/20152770/) | 2010 | Revisión | Lancet Oncol | La supervivencia en enfermedad localizada pasó de cerca del 10% a cerca del 75% con quimioterapia; los pacientes con metástasis siguen con mal pronóstico |
| [39713774](https://pubmed.ncbi.nlm.nih.gov/39713774/) | 2024 | Estudio retrospectivo | Sarcoma | Etopósido oral en 33 pacientes adolescentes y adultos con sarcoma de Ewing recidivante o refractario |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 64713 | ETOPOSIDO TEVA 20 mg/ml CONCENTRADO PARA SOLUCION PARA PERFUSION | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Teva Pharma S.L.U. | Comercializada |
| 56108 | VEPESID 100 mg CAPSULAS BLANDAS | CÁPSULA BLANDA | Cheplapharm Arzneimittel Gmbh | Comercializada |
| 56488 | VEPESID 50 mg CAPSULAS BLANDAS | CÁPSULA BLANDA | Cheplapharm Arzneimittel Gmbh | Comercializada |
| 79326 | ETOPOSIDO ACCORD 20 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Accord Healthcare S.L.U. | Comercializada |
| 63625 | ETOPÓSIDO SANDOZ 20 MG/ML CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN EFG | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Sandoz Farmaceutica S.A. | Comercializada |
| 86400 | ETOPOSIDO HIKMA 20 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Hikma Farmaceutica (Portugal) S.A. | Comercializada |
| 62169 | ETOPOSIDO TEVAGEN 20mg/ml CONCENTRADO PARA SOLUCION PARA PERFUSION | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Teva Pharma S.L.U. | Revocada |

Se muestran las 7 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-etoposide-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ETOPOSIDO TEVA 20 mg/ml CONCENTRADO PARA SOLUCION PARA PERFUSION (número de registro 64713), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Cáncer testicular
> Etopósido está indicado en combinación con otros agentes quimioterápicos aprobados para el tratamiento de primera línea, del cáncer testicular recurrente o refractario en adultos.
> Cáncer de pulmón de células pequeñas

Fuente: [ETOPOSIDO TEVA 20 mg/ml CONCENTRADO PARA SOLUCION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/64713/FT_64713.html), sección 4.1 Indicaciones terapéuticas; número de registro 64713; ficha técnica actualizada: 2026-10-07; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-etoposide-1 -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Citotóxico convencional (inhibidor de la topoisomerasa II, clase epipodofilotoxina) |
| Riesgo de Mielosupresión | Alto (las contraindicaciones del grafo de conocimiento incluyen neutropenia, trombocitopenia, leucopenia, agranulocitosis y anemia) |
| Clasificación de Emetogenicidad | Baja a moderada (Consultar las advertencias y precauciones del prospecto) |
| Items de Monitoreo | Hemograma con diferencial, función hepática y renal, equilibrio ácido-base; vigilancia de toxicidad pulmonar |
| Protección en Manejo | Debe seguir las regulaciones de manejo de fármacos citotóxicos |

## Consideraciones de Seguridad

- **Condiciones asociadas a contraindicación o precaución (según el grafo de conocimiento, no texto del prospecto)**: trombocitopenia, neutropenia, agranulocitosis, anemia (incluida la macrocítica), leucopenia, enfermedad pulmonar intersticial, fibrosis pulmonar (incluida la posinflamatoria), insuficiencia renal, acidosis (incluida la metabólica) y lesión hepática inducida por fármacos.
- **Interacciones Farmacológicas**: se identificaron 495 interacciones en total. Entre las de nivel moderado figuran aprepitant, rolapitant, metronidazol, tinidazol, eliglustat, rosuvastatina y simvastatina; levofloxacino es de nivel menor. Otras (por ejemplo cimetidina, pantoprazol, anfotericina B, morfina) tienen nivel no clasificado.
- Las advertencias y contraindicaciones del prospecto de la AEMPS no están disponibles; consultar el prospecto para esta información.
- Riesgos relevantes a vigilar en esta indicación: mielosupresión y riesgo de leucemia secundaria.

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Varios ensayos de Fase 3 (EICESS 92, EURO-E.W.I.N.G.99, estudios del Children's Oncology Group) y el ECA publicado en N Engl J Med respaldan el uso de etopósido con ifosfamida en el sarcoma de Ewing, con guías de consenso que lo confirman. El uso es consolidado, pero la eficacia se atribuye a la combinación y no al etopósido solo, por lo que se requieren salvaguardas.

**Para avanzar se necesita:**
- Obtener el prospecto de la AEMPS (advertencias, contraindicaciones e indicaciones autorizadas), actualmente sin datos.
- Completar los datos del mecanismo de acción desde DrugBank.
- Confirmar que la indicación de sarcoma de Ewing figure o no en la ficha técnica española, para definir si el uso es fuera de indicación.
- Plan de monitoreo de mielosupresión y de riesgo de leucemia secundaria, y revisión de interacciones.
- Uso dentro de protocolos multiagente, sin atribuir el beneficio al etopósido en monoterapia.

**Nota sobre otras predicciones:** el rabdomiosarcoma (nivel L1, Proceed with Guardrails) también cuenta con respaldo de ensayos de Fase 3 con regímenes que contienen etopósido, aunque su contribución específica es incierta. Las demás indicaciones predichas (adenocarcinoma fetal bien diferenciado de pulmón, linfoma pulmonar primario, blastoma pulmonar y variantes raras de rabdomiosarcoma) tienen evidencia indirecta o solo predicción del modelo (L4–L5) y quedan en Hold o como pregunta de investigación.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "Hay 7 autorizaciones vigentes en total, todas de monofármaco; se listan las 5 principales (las otras dos son Etopósido Sandoz y Etopósido Hi" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Avopef (etoposide) prescribing information, AVYXA Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=acc1e443-ef7b-486f-a638-710a20e81059) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ETOPOSIDO TEVA 20 mg/ml CONCENTRADO PARA SOLUCION PARA PERFUSION | Sección con fuente añadida | [ETOPOSIDO TEVA 20 mg/ml CONCENTRADO PARA SOLUCION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/64713/FT_64713.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

