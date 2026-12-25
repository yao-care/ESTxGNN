---
layout: default
title: Rasburicase
parent: Solo predicción del modelo (L5)
nav_order: 685
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Rasburicase: nueva indicación predicha, Hipouricemia renal (nivel de evidencia L5). Indicación original: Hiperuricemia (enfermedad obsoleta…"
monitor_inn: "rasburicase"
predicted_indications: ["hypouricemia, renal", "hypoxanthine guanine phosphoribosyltransferase partial deficiency", "hepatic porphyria", "idiopathic copper-associated cirrhosis", "early-onset familial noncirrhotic portal hypertension", "primitive portal vein thrombosis", "hepatopulmonary syndrome", "hepatoportal sclerosis", "renal tubular acidosis", "disorder of phenylalanine metabolism"]
---

# Rasburicase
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

## Rasburicasa: De Hiperuricemia (obsoleta) a Hipouricemia Renal
{: .text-alpha }

## Resumen en Una Frase

Rasburicasa es una urato oxidasa recombinante, originalmente utilizada para el tratamiento de la hiperuricemia.
El modelo TxGNN predice que podría ser efectiva para **hipouricemia renal**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; además, el análisis mecanístico sugiere que esta predicción es, en realidad, una señal de contraindicación y no una oportunidad de reposicionamiento.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Hiperuricemia (enfermedad obsoleta, según la base de conocimiento TxGNN; el texto de indicación aprobado por la AEMPS no está disponible) |
| Nueva Indicación Predicha | Hipouricemia renal |
| Puntaje de Predicción TxGNN | 0.9999 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 2; autorizadas no comercializadas: 1) |
| Número de Autorizaciones | 2 (comercializadas: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Rasburicase (traducción no oficial): «En los seres humanos, el ácido úrico es el paso final de la vía catabólica de las purinas. La rasburicasa cataliza la oxidación enzimática del ácido úrico, poco soluble, a un metabolito inactivo y más soluble (alantoína).» Texto original en inglés: "In humans, uric acid is the final step in the catabolic pathway of purines. Rasburicase catalyzes enzymatic oxidation of poorly soluble uric acid into an inactive and more soluble metabolite (allantoin)." ([DailyMed: Elitek (rasburicase) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0ae10bc4-6b65-402f-9db5-2d7753054922), versión del 2026-07-30; consultado el 2026-11-19). Según la información conocida, la rasburicasa es una enzima urato oxidasa recombinante que convierte el ácido úrico en alantoína, más soluble, con lo que reduce el ácido úrico sérico. Su eficacia en la hiperuricemia es el fundamento de su uso original.

Sin embargo, en este caso **la predicción no resulta mecanísticamente razonable**. La hipouricemia renal es un estado de ácido úrico sérico ya bajo, causado por un defecto en la reabsorción renal de urato (por ejemplo, variantes de SLC22A12/URAT1 o SLC2A9). Reducir aún más el ácido úrico no trataría la enfermedad y podría empeorarla, además de añadir riesgo de lesión renal aguda inducida por el ejercicio.

El puntaje elevado de TxGNN (0.9999 para Hipouricemia renal) proviene del modelo TxGNN (deep learning) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas (vía compartida del ácido úrico), no evidencia biológica ni una justificación terapéutica plausible. Debe interpretarse como una **señal de contraindicación mecanística**, no como una oportunidad de reposicionamiento.

### Otras predicciones del modelo

Las demás indicaciones predichas también tienen nivel de evidencia L5, sin ensayos ni literatura, y recomendación Hold:

| Indicación predicha | Puntaje TxGNN | Valoración mecanística |
|------|------|------|
| Deficiencia parcial de hipoxantina-guanina fosforribosiltransferasa | 0.9997 | Único vínculo biológicamente coherente (reducción aguda del ácido úrico), pero la rasburicasa es una proteína inmunógena de uso corto (1-5 días), mientras que la enfermedad es crónica y se maneja con alopurinol o febuxostat; tampoco actúa sobre la hipoxantina y la xantina acumuladas |
| Porfiria hepática | 0.9997 | Sin vínculo mecanístico claro |
| Cirrosis idiopática asociada al cobre | 0.9997 | Sin vínculo plausible; el peróxido de hidrógeno generado podría añadir estrés oxidativo teórico |
| Hipertensión portal no cirrótica familiar de inicio temprano | 0.9997 | Sin vínculo mecanístico |
| Trombosis primitiva de la vena porta | 0.9997 | Sin vínculo; la rasburicasa no tiene acción antitrombótica |
| Síndrome hepatopulmonar | 0.9997 | Sin vínculo mecanístico |
| Esclerosis hepatoportal | 0.9997 | Sin vínculo mecanístico |
| Acidosis tubular renal | 0.9985 | Sin vínculo directo; riesgo adicional de hemólisis y metahemoglobinemia en deficiencia de G6PD |
| Trastorno del metabolismo de la fenilalanina | 0.9983 | Sin vínculo mecanístico |

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

---

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 00170001 | FASTURTEC 1,5 MG/ML POLVO Y DISOLVENTE PARA CONCENTRADO PARA SOLUCION PARA PERFUSION | POLVO Y DISOLVENTE PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Sanofi Winthrop Industrie | Comercializada |
| 00170002 | FASTURTEC 1,5 MG/ML POLVO Y DISOLVENTE PARA CONCENTRADO PARA SOLUCION PARA PERFUSION | POLVO Y DISOLVENTE PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Sanofi Winthrop Industrie | Autorizada, no comercializada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Las autorizaciones de la tabla corresponden a monofármaco (fabricante: Sanofi Winthrop Industrie).

<!-- review:begin es-lic-20261201s-rasburicase-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Ambas autorizaciones están vigentes y corresponden a monofármaco (fabricante: Sanofi Winthrop Industrie)." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-rasburicase-1 -->

---

<!-- review:begin es-lsmpc-20261225-rasburicase-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de FASTURTEC 1,5 MG/ML POLVO Y DISOLVENTE PARA CONCENTRADO PARA SOLUCION PARA PERFUSION (número de registro 00170001), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento y profilaxis de la hiperuricemia aguda para prevenir la insuficiencia renal aguda en adultos, niños y adolescentes (de entre 0 y 17 años) con neoplasia hematológica maligna, con elevada carga tumoral y riesgo de lisis o reducción tumoral rápidas al inicio de la quimioterapia.

Fuente: [FASTURTEC 1,5 MG/ML POLVO Y DISOLVENTE PARA CONCENTRADO PARA SOLUCION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/00170001/FT_00170001.html), sección 4.1 Indicaciones terapéuticas; número de registro 00170001; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-rasburicase-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas** (13 registradas): 
  - **Mayores**: prilocaína y ácido nitroso (riesgo asociado probablemente a metahemoglobinemia).
  - **Moderadas**: anestésicos locales tópicos/oftálmicos/nasales (tetracaína oftálmica y tópica, lidocaína tópica y oftálmica, benzocaína, cocaína tópica y nasal, proparacaína, oxibuprocaína, cinchocaína) e idelalisib.
- **Riesgo mecanístico relacionado con la nueva indicación**: en hipouricemia renal, la reducción adicional del ácido úrico podría empeorar el cuadro y aumentar el riesgo de lesión renal aguda por ejercicio. En otras predicciones se señala el riesgo de hemólisis y metahemoglobinemia en deficiencia de G6PD.

Para advertencias y contraindicaciones formales, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo (L5), sin ensayos ni literatura, y el análisis mecanístico indica que reducir más el ácido úrico en la hipouricemia renal carece de lógica terapéutica y podría ser perjudicial. Ninguna de las otras nueve indicaciones predichas presenta un respaldo que justifique avanzar.

**Para avanzar se necesita:**
- Descartar formalmente la hipouricemia renal como candidata y registrarla como señal de contraindicación mecanística.
- Obtener el prospecto de la AEMPS (advertencias, contraindicaciones e indicación aprobada), actualmente pendiente.
- Obtener datos del mecanismo de acción desde DrugBank.
- Si se desea explorar la deficiencia parcial de HPRT, revisar la literatura sobre uso agudo de rasburicasa y evaluar inmunogenicidad y alternativas establecidas (alopurinol, febuxostat).
- Verificar la compatibilidad de vía de administración (actualmente pendiente) y la similitud con la indicación original.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Elitek (rasburicase) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0ae10bc4-6b65-402f-9db5-2d7753054922) |
| 2026-12-01 | «ambas vigentes» → sin estado | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de FASTURTEC 1,5 MG/ML POLVO Y DISOLVENTE PARA CONCENTRADO PARA SOLUCION PARA PERFUSION | Sección con fuente añadida | [FASTURTEC 1,5 MG/ML POLVO Y DISOLVENTE PARA CONCENTRADO PARA SOLUCION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/00170001/FT_00170001.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

