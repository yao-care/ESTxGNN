---
layout: default
title: Prilocaine
parent: Solo predicción del modelo (L5)
nav_order: 662
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "Prilocaine"
predicted_indications: ["papillary conjunctivitis", "manic bipolar affective disorder", "bronchitis", "migraine disorder", "neuralgia", "migraine with brainstem aura", "atopic eczema", "allergic asthma", "rhinitis", "rosacea conjunctivitis"]
description: "Prilocaine: nueva indicación predicha, Conjuntivitis papilar (papillary conjunctivitis) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 1 (comercializadas: 1)"
---

# Prilocaine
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

## Prilocaine: Conjuntivitis papilar (papillary conjunctivitis)
{: .text-alpha }

## Resumen en Una Frase

Prilocaína es un anestésico local de tipo amida, cuyas indicaciones originales son la eyaculación precoz y la dispareunia psicológica.
El modelo TxGNN predice que podría ser efectivo para **conjuntivitis papilar**, pero no hay **ningún ensayo clínico** ni **ninguna publicación** que respalde esta dirección, por lo que se trata de una predicción puramente computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Conjuntivitis papilar (papillary conjunctivitis) |
| Puntaje de Predicción TxGNN | 0.9978 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Prilocaine (traducción no oficial): «La prilocaína estabiliza la membrana neuronal al inhibir los flujos iónicos necesarios para el inicio y la conducción de los impulsos, con lo que produce la acción anestésica local.» Texto original en inglés: "Prilocaine stabilizes the neuronal membrane by inhibiting the ionic fluxes required for the initiation and conduction of impulses, thereby effecting local anesthetic action." ([DailyMed: Citanest Plain (prilocaine hydrochloride) prescribing information, Dentsply Pharmaceutical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=db23a56f-1e41-4843-9220-1b2e3059db41), versión del 2021-11-10; consultado el 2026-11-19). Según la información conocida, la prilocaína es un anestésico local que bloquea los canales de sodio dependientes de voltaje, y su eficacia como anestésico (solo o en la mezcla eutéctica con lidocaína, EMLA) está bien establecida.

La relación con la conjuntivitis papilar es débil y especulativa. Se trata de una enfermedad inflamatoria/alérgica de la conjuntiva, y no existe una justificación farmacológica clara que vincule el bloqueo de canales de sodio con su tratamiento. El puntaje alto del modelo TxGNN (aprendizaje profundo) puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, y no evidencia biológica.

Por ello, esta predicción debe considerarse solo una hipótesis de partida. Hay otras predicciones del modelo con más respaldo (ver nota más abajo).

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 70932 | TAKIPRIL HIPERBARICA 20 MG/ML SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | B Braun Medical S.A. | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-prilocaine-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TAKIPRIL HIPERBARICA 20 MG/ML SOLUCION INYECTABLE (número de registro 70932), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> - Takipril hiperbárica está indicado en adultos para anestesia por vía intratecal en cirugías de corta duración (ver sección 4.2).

Fuente: [TAKIPRIL HIPERBARICA 20 MG/ML SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/70932/FT_70932.html), sección 4.1 Indicaciones terapéuticas; número de registro 70932; ficha técnica actualizada: 2020-10-29; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-prilocaine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones sugeridas por el grafo de conocimiento** (no provienen del prospecto): hipertensión, epilepsia, enfermedad renal, enfermedad hepática, enfermedad de la vesícula biliar, diabetes mellitus y cetoacidosis diabética, enfermedad coronaria e infarto de miocardio, hemoglobinopatía, parada cardíaca súbita, enfermedad del sistema de conducción cardíaco y bloqueo auriculoventricular, insuficiencia respiratoria, glaucoma de ángulo cerrado, miastenia gravis y enfermedades de la unión neuromuscular, deficiencia de butirilcolinesterasa, enfermedad cardiovascular, hipertiroidismo, enfermedad de Graves y tirotoxicosis.
- **Interacciones farmacológicas** (22 registradas; se listan las principales): interacciones de nivel **mayor** con metoclopramida, sulfasalazina, nitrito de amilo, rasburicasa, ácido nitroso, cloroquina, primaquina, quinina, tafenoquina, lidocaína (sistémica y tópica), benzocaína tópica, óxido nítrico, dapsona (sistémica y tópica), cinocaína tópica, nitrato de plata tópico y sulfadiazina argéntica tópica. Con nivel **moderado**: morfina liposomal. Con nivel **menor**: hialuronidasa. Muchas de estas combinaciones se asocian al riesgo de metahemoglobinemia.
- **Señales de seguridad en la literatura**: hay casos de metahemoglobinemia y convulsiones tras aplicar EMLA en un niño con dermatitis atópica, mayor absorción sistémica en piel con barrera alterada, y casos de alergia de contacto a la prilocaína.

Las advertencias y contraindicaciones del prospecto de AEMPS no están disponibles en los datos compilados; consultar el prospecto para confirmarlas.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La indicación predicha (conjuntivitis papilar) solo tiene respaldo del modelo (L5), sin ensayos ni publicaciones y sin un mecanismo plausible. Además, el perfil de seguridad (riesgo de metahemoglobinemia y de toxicidad sistémica) exige cautela.

**Para avanzar se necesita:**
- Obtener el prospecto de AEMPS (advertencias, contraindicaciones e indicaciones aprobadas).
- Completar los datos del mecanismo de acción desde DrugBank.
- Realizar estudios preclínicos o una revisión de literatura que justifique un vínculo entre la prilocaína y la conjuntivitis papilar.
- Evaluar la compatibilidad de la vía de administración (oftálmica frente a la inyectable autorizada).

**Nota sobre otras predicciones:** entre las candidatas de mayor rango, la **neuralgia** (puntaje 0.9934, nivel L3) es la que cuenta con más respaldo: un ensayo de Fase 2 abierto (n=20) con crema de lidocaína/prilocaína y estudios antiguos en neuralgia posherpética. La evidencia es pequeña y confundida por el componente de lidocaína, por lo que podría explorarse como pregunta de investigación. El resto de las predicciones no tiene evidencia terapéutica.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Citanest Plain (prilocaine hydrochloride) prescribing information, Dentsply Pharmaceutical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=db23a56f-1e41-4843-9220-1b2e3059db41) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TAKIPRIL HIPERBARICA 20 MG/ML SOLUCION INYECTABLE | Sección con fuente añadida | [TAKIPRIL HIPERBARICA 20 MG/ML SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/70932/FT_70932.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

