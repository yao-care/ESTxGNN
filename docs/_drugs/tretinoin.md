---
layout: default
title: Tretinoin
parent: Solo predicción del modelo (L5)
nav_order: 822
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "Tretinoin"
predicted_indications: ["rheumatoid nodulosis", "rheumatoid factor-positive polyarticular juvenile idiopathic arthritis", "juvenile idiopathic arthritis", "juvenile chronic polyarthritis", "juvenile arthritis due to defect in LACC1", "osteoarthritis", "pseudoachondroplasia", "acromesomelic dysplasia, Hunter-Thompson type", "Quinquaud's folliculitis decalvans"]
description: "Tretinoin: nueva indicación predicha, Nodulosis reumatoide (rheumatoid nodulosis) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 5 (comercializadas: 5)"
---

# Tretinoin
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **9** 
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

## Tretinoin: Nodulosis reumatoide (rheumatoid nodulosis)
{: .text-alpha }

## Resumen en Una Frase

La tretinoína (ácido retinoico todo-trans) es un retinoide utilizado originalmente para el tratamiento del acné, la leucemia promielocítica aguda, la queratosis adquirida y la queratodermia palmoplantar.
El modelo TxGNN predice que podría ser efectiva para la **nodulosis reumatoide**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden directamente esta dirección: se trata de una predicción puramente computacional.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Nodulosis reumatoide (rheumatoid nodulosis) |
| Puntaje de Predicción TxGNN | 0.9984 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 5 de 5) |
| Número de Autorizaciones | 5 (comercializadas: 5) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Tretinoin (traducción no oficial): «La tretinoína induce la citodiferenciación y la disminución de la proliferación de las células de LPA en cultivo e in vivo. En los pacientes con LPA, el tratamiento con tretinoína produce una maduración inicial de los promielocitos primitivos derivados del clon leucémico, seguida de una repoblación de la médula ósea y de la sangre periférica por células hematopoyéticas normales y policlonales en los pacientes que alcanzan la remisión completa (RC).» Texto original en inglés: "Tretinoin induces cytodifferentiation and decreased proliferation of APL cells in culture and in vivo. In APL patients, tretinoin treatment produces an initial maturation of the primitive promyelocytes derived from the leukemic clone, followed by a repopulation of the bone marrow and peripheral blood by normal, polyclonal hematopoietic cells in patients achieving complete remission (CR)." ([DailyMed: tretinoin prescribing information, Par Health USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9c4ae9d9-c2a0-4995-a27a-e3f0f0284db9), versión del 2026-08-20; consultado el 2026-11-19). Según la información conocida, la tretinoína es un retinoide que actúa como ligando de los receptores del ácido retinoico (RAR-α, RAR-β y RAR-γ), y además interactúa con otros receptores nucleares como PPAR-β/δ, RORB, NR2C2 (receptor testicular 4) y NR2E1 (TLX). Se utiliza como agente diferenciador en la leucemia promielocítica aguda y para normalizar la queratinización en trastornos cutáneos como el acné.

La relación entre las indicaciones originales (dermatológicas y hematológicas) y la nodulosis reumatoide es indirecta. Un vínculo plausible, pero no verificado, sería la modulación retinoide de la señalización inmunitaria e inflamatoria (por ejemplo, efectos sobre la diferenciación de los linfocitos T y la producción de citocinas). Esta hipótesis es especulativa para los nódulos reumatoides en particular.

Conviene destacar que las demás predicciones de mayor puntaje (artritis idiopática juvenil y sus variantes, osteoartritis, displasias esqueléticas) tampoco cuentan con evidencia clínica. Todas provienen del modelo TxGNN (aprendizaje profundo) y pueden reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica. Entre las predicciones del listado, la foliculitis decalvante de Quinquaud (rango 10) parece mecanísticamente más verosímil por la acción dermatológica de la tretinoína, aunque tampoco está verificada.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para la nodulosis reumatoide.

---

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 65396 | VESANOID 10 mg CAPSULAS BLANDAS | CÁPSULA BLANDA | Cheplapharm Arzneimittel Gmbh | Comercializada |
| 52751 | NEOCARE 4 mg/g CREMA | CREMA | Industrial Farmaceutica Cantabria S.A. | Comercializada |
| 60140 | RETIRIDES 0,25 MG/G CREMA | CREMA | Galenicum Derma S.L.U. | Comercializada |
| 60142 | RETIRIDES 1 MG/G CREMA | CREMA | Galenicum Derma S.L.U. | Comercializada |
| 60141 | RETIRIDES 0,5 MG/G CREMA | CREMA | Galenicum Derma S.L.U. | Comercializada |

Se muestran las 5 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

---

<!-- review:begin es-lsmpc-20261225-tretinoin-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de NEOCARE 4 mg/g CREMA (número de registro 52751), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento tópico de las lesiones no inflamatorias (comedones) e inflamatorias (pústulas y pápulas) en el acné vulgar de leve a moderado.

Fuente: [NEOCARE 4 mg/g CREMA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/52751/FT_52751.html), sección 4.1 Indicaciones terapéuticas; número de registro 52751; ficha técnica actualizada: 2026-03-18; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-tretinoin-1 -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Agente diferenciador (retinoide) usado en leucemia promielocítica aguda; no es un citotóxico convencional clásico |
| Riesgo de Mielosupresión | Consultar las advertencias y precauciones del prospecto |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Consultar las advertencias y precauciones del prospecto |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

---

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento** (relaciones fármaco-enfermedad del grafo, no texto de prospecto): quemadura solar, trastornos de ansiedad y neuróticos, trastorno distímico, enfermedad renal, pioureter, pancreatitis, enfermedad hepática, enfermedad de la vesícula biliar, insuficiencia cardíaca congestiva, insuficiencia suprarrenal y enfermedad de Addison, enfermedad de Crohn y enfermedad inflamatoria intestinal, eccema/dermatitis atópica, osteoporosis (incluida la posmenopáusica), trastornos psicóticos y mentales (esquizofreniforme, esquizoafectivo), micosis fungoide y linfomas cutáneos de células T relacionados, diabetes mellitus y cetoacidosis diabética.
- **Interacciones farmacológicas**: se identificaron 7 interacciones de tipo farmacológico con receptores diana (RAR-α, RAR-β, RAR-γ, PPAR-β/δ, RORB, NR2C2 y NR2E1). Son relaciones de unión a receptores, sin nivel de gravedad clínica asignado.
- **Consideraciones específicas de las predicciones**: el uso pediátrico de tretinoína sistémica (relevante para las predicciones de artritis juvenil) plantearía preocupaciones de seguridad (teratogenicidad, toxicidad ósea y mucocutánea). En displasias esqueléticas, los retinoides pueden alterar el desarrollo esquelético.

Las advertencias principales del prospecto de la AEMPS no están disponibles; consultar el prospecto para la información de seguridad completa.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
El puntaje de TxGNN es alto (0.9984), pero no existe ningún ensayo clínico ni publicación que respalde el uso de tretinoína en la nodulosis reumatoide (nivel L5). Además, el mecanismo de acción original y los datos de seguridad del prospecto no están disponibles, y el perfil de contraindicaciones del grafo es amplio.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de la AEMPS (advertencias y contraindicaciones), un requisito previo para cualquier evaluación de seguridad.
- Completar los datos del mecanismo de acción desde DrugBank.
- Realizar una revisión sistemática de la literatura sobre retinoides en nodulosis reumatoide y artritis inflamatoria.
- Establecer estudios preclínicos que respalden el vínculo mecanístico (por ejemplo, equilibrio Th17/Treg).
- Evaluar si otras predicciones, como la foliculitis decalvante, ofrecen una hipótesis más sólida y mejor alineada con la vía tópica ya comercializada.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: tretinoin prescribing information, Par Health USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9c4ae9d9-c2a0-4995-a27a-e3f0f0284db9) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de NEOCARE 4 mg/g CREMA | Sección con fuente añadida | [NEOCARE 4 mg/g CREMA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/52751/FT_52751.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

