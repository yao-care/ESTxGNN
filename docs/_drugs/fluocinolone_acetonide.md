---
layout: default
title: Fluocinolone Acetonide
parent: Solo predicción del modelo (L5)
nav_order: 341
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "fluocinolone acetonide"
predicted_indications: ["lichen planus pemphigoides"]
description: "Fluocinolone Acetonide: nueva indicación predicha, Lichen planus pemphigoides (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 1 (comercializadas: 1)"
---

# Fluocinolone Acetonide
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

## Fluocinolone Acetonide: Lichen planus pemphigoides
{: .text-alpha }

## Resumen en Una Frase

La fluocinolona acetónido es un corticosteroide sintético utilizado originalmente en dermatosis inflamatorias y pruriginosas, como la dermatitis atópica, la dermatitis seborreica y el lupus eritematoso discoide.
El modelo TxGNN predice que podría ser efectivo para el **liquen plano atrófico anular**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata solo de una predicción computacional.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Lichen planus pemphigoides |
| Puntaje de Predicción TxGNN | 0.9934 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

Otras indicaciones predichas con el mismo nivel de evidencia (L5) y recomendación (Hold):

| Indicación Predicha | Puntaje TxGNN |
|------|------|
| Liquen plano penfigoide | 0,9934 |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Fluocinolone Acetonide (traducción no oficial): «Los corticosteroides desempeñan un papel en la señalización celular, la función inmunitaria, la inflamación y la regulación de proteínas; sin embargo, se desconoce el mecanismo de acción preciso en la psoriasis del cuero cabelludo.» Texto original en inglés: "Corticosteroids play a role in cellular signaling, immune function, inflammation, and protein regulation; however, the precise mechanism of action in psoriasis of the scalp is unknown." ([DailyMed: Derma-Smoothe/Fs (fluocinolone acetonide) prescribing information, Royal Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=113e167a-a9fe-440e-9446-d6d87963ef46), versión del 2026-10-27; consultado el 2026-11-19). Según la información farmacológica disponible, la fluocinolona acetónido actúa sobre el receptor de glucocorticoides (NR3C1), y es el componente activo de cremas para afecciones cutáneas inflamatorias y pruriginosas. También existen implantes intravítreos con este principio activo, aprobados por la FDA para el edema macular diabético y la uveítis posterior no infecciosa.

Sus indicaciones originales (dermatitis atópica, lupus eritematoso discoide, granuloma anular, linfoma cutáneo de células T) son dermatosis inflamatorias o mediadas por el sistema inmunitario, con un componente de inflamación linfocitaria. El liquen plano y sus variantes comparten este tipo de infiltrado inflamatorio mediado por linfocitos T, por lo que una acción antiinflamatoria e inmunosupresora de los glucocorticoides resulta plausible.

Esta relación es una **inferencia** y no está respaldada por los datos aportados. Además, hay matices por variante: el liquen plano pigmentoso suele ser crónico y resistente al tratamiento, y el liquen plano penfigoide a menudo requiere tratamiento sistémico, lo que limita la relevancia de un fármaco tópico. La compatibilidad de la vía de administración está pendiente de evaluar (la única presentación autorizada es en gotas óticas).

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
| 64658 | ACEOTO PLUS 3 mg/ml + 0,25 mg/ml GOTAS ÓTICAS EN SOLUCIÓN | GOTAS ÓTICAS EN SOLUCIÓN | Zambon S.A.U. | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

---

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento** (no proceden del texto del prospecto): quemadura solar, queratitis por herpes simple, infección por herpes simple, herpes zóster geniculado, insuficiencia suprarrenal, enfermedad de Addison, glaucoma, atrofia cutánea, telangiectasia (incluida la telangiectasia hemorrágica hereditaria), enfermedad capilar, enfermedad vascular periférica, claudicación intermitente, enfermedad arterial periférica, infección fúngica ocular, tuberculosis ocular, úlcera corneal micótica, eccema atópico y dermatitis.
- **Interacciones farmacológicas**: se identificaron 10 registros, pero sin nivel de gravedad clasificado (nivel desconocido). Los fármacos señalados son dexametasona, cetirizina, citalopram, ácido valproico, paracetamol, digoxina, levotiroxina, ácido alendrónico y clonazepam; el décimo registro corresponde al receptor de glucocorticoides, su diana farmacológica.

Para las advertencias y contraindicaciones oficiales, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo computacional (nivel L5), sin ensayos clínicos ni literatura que la respalden, y no se ha podido revisar la información de seguridad del prospecto.

**Para avanzar se necesita:**
- Obtener y revisar el prospecto de la AEMPS (advertencias y contraindicaciones oficiales)
- Completar los datos del mecanismo de acción desde DrugBank
- Realizar una búsqueda sistemática de literatura y ensayos sobre corticosteroides tópicos en liquen plano
- Evaluar la compatibilidad de la vía de administración, dado que la presentación autorizada en España es ótica
- Priorizar las variantes con mayor plausibilidad clínica (p. ej., liquen plano hipertrófico) frente a las que suelen requerir tratamiento sistémico

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Derma-Smoothe/Fs (fluocinolone acetonide) prescribing information, Royal Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=113e167a-a9fe-440e-9446-d6d87963ef46) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

