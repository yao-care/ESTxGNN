---
layout: default
title: Tinidazol
parent: Solo predicción del modelo (L5)
nav_order: 1053
evidence_level: L5
indication_count: 10
drugbank_id: DB00911
monitor_inn: "Tinidazole"
predicted_indications: ["postmenopausal atrophic vaginitis", "ulceration of vulva", "vulvar neoplasm", "breast fibrocystic disease", "AIDS", "apocrine adenosis of breast", "blunt duct adenosis of breast", "congenital human immunodeficiency virus", "AIDS related complex", "benign mammary dysplasia"]
last_modified_at: 2026-12-22
description: "Tinidazol: nueva indicación predicha, Vaginitis atrófica posmenopáusica (postmenopausal atrophic vaginitis) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 1 (comercializadas: 1)"
---

# Tinidazol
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

## Tinidazol: Vaginitis atrófica posmenopáusica (postmenopausal atrophic vaginitis)
{: .text-alpha }

## Resumen en Una Frase

Tinidazol es un antimicrobiano del grupo de los 5-nitroimidazoles, activo frente a bacterias anaerobias y protozoos.
El modelo TxGNN predice que podría ser útil para la **vaginitis atrófica posmenopáusica (postmenopausal atrophic vaginitis)**.
Por ahora hay **0 ensayos clínicos** y **0 publicaciones** que estudien directamente esta enfermedad, por lo que la predicción carece de respaldo clínico.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Vaginitis atrófica posmenopáusica (postmenopausal atrophic vaginitis) |
| Puntaje de Predicción TxGNN | 0.9993 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Tinidazol (traducción no oficial): «El tinidazol es un agente antiprotozoario y antibacteriano. […] El tinidazol es un agente antiprotozoario y antibacteriano. El grupo nitro del tinidazol es reducido por extractos celulares de Trichomonas. El radical nitro libre generado como resultado de esta reducción puede ser responsable de la actividad antiprotozoaria.» Texto original en inglés: "Tinidazole is an antiprotozoal, antibacterial agent.. […] Tinidazole is an antiprotozoal, antibacterial agent. The nitro- group of tinidazole is reduced by cell extracts of Trichomonas. The free nitro- radical generated as a result of this reduction may be responsible for the antiprotozoal activity." ([DailyMed: Tindamax (tinidazole) prescribing information, Mission Pharmacal Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a0d01539-8413-4703-94cc-d221918630a1), versión del 2026-12-02; consultado el 2026-12-21). Según la información conocida, tinidazol pertenece a la clase de los 5-nitroimidazoles, antimicrobianos con actividad frente a anaerobios y protozoos.

La vaginitis atrófica posmenopáusica se debe sobre todo a la deficiencia de estrógenos, no a una infección. Por eso **no se identifica un mecanismo directo plausible** por el que un antimicrobiano como tinidazol mejore esta enfermedad.

El único vínculo posible es indirecto: tratar una infección vaginal concomitante, como la vaginosis bacteriana o la tricomoniasis. Eso es una indicación distinta y no equivale a tratar la atrofia vaginal. La puntuación alta del modelo es, por tanto, una señal computacional sin base biológica clara.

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
| 52568 | TRICOLAM COMPRIMIDOS | COMPRIMIDO RECUBIERTO | Farmasierra Laboratorios S.L. | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

Esta es la única autorización registrada (producto de un solo principio activo, titular Farmasierra Laboratorios S.L.).

---

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el modelo (nivel L5). No hay ensayos ni publicaciones sobre esta enfermedad, y la causa principal, la deficiencia estrogénica, no tiene relación mecanística evidente con un antimicrobiano.

**Para avanzar se necesita:**
- Estudios clínicos o preclínicos que evalúen tinidazol directamente en vaginitis atrófica posmenopáusica.
- Datos del mecanismo de acción y una justificación biológica sólida.
- Información de seguridad del prospecto (advertencias y contraindicaciones), hoy no disponible.
- Evaluar la compatibilidad de la vía de administración y la forma farmacéutica con la nueva indicación.
- Aclarar si el interés real es tratar infecciones vaginales concomitantes, que serían una pregunta de investigación distinta.

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Tindamax (tinidazole) prescribing information, Mission Pharmacal Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a0d01539-8413-4703-94cc-d221918630a1) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Tindamax (tinidazole) prescribing information, Mission Pharmacal Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a0d01539-8413-4703-94cc-d221918630a1) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

