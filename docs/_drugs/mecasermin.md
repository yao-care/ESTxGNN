---
layout: default
title: Mecasermin
parent: Solo predicción del modelo (L5)
nav_order: 496
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
monitor_inn: "mecasermin"
predicted_indications: ["monosomy X", "Wolman disease with hypolipoproteinemia and acanthocytosis", "esophageal varices with bleeding", "esophageal varices without bleeding"]
description: "Mecasermin: nueva indicación predicha, Monosomía X (monosomy X) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 1 (comercializadas: 1)"
---

# Mecasermin
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **4** 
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

## Mecasermin: Monosomía X (monosomy X)
{: .text-alpha }

## Resumen en Una Frase

Mecasermina es un factor de crecimiento similar a la insulina tipo 1 (IGF-1) recombinante, utilizado originalmente para el síndrome de insensibilidad a la hormona del crecimiento y el síndrome de Laron.
El modelo TxGNN predice que podría ser efectivo para **monosomía X (síndrome de Turner)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata únicamente de una predicción computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Monosomía X (monosomy X) |
| Puntaje de Predicción TxGNN | 0.9959 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Mecasermin (traducción no oficial): «El factor de crecimiento insulinoide tipo 1 (IGF-1) es un mediador hormonal clave del crecimiento estatural. En circunstancias normales, la hormona del crecimiento (GH) se une a su receptor en el hígado y en otros tejidos, y estimula la síntesis/secreción de IGF-1.» Texto original en inglés: "Insulin-like growth factor-1 (IGF-1) is a key hormonal mediator on statural growth. Under normal circumstances, growth hormone (GH) binds to its receptor in the liver, and other tissues, and stimulates the synthesis/secretion of IGF-1." ([DailyMed: Increlex (mecasermin) prescribing information, Eton Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d5b2b0e1-c523-468d-9a0b-4ae4e4a8dbce), versión del 2026-05-18; consultado el 2026-11-19). Según la información conocida, mecasermina es IGF-1 recombinante, que actúa sobre el receptor de IGF-1 y reproduce el efecto de la hormona del crecimiento a nivel posterior (downstream). Su eficacia en la insensibilidad a la hormona del crecimiento se debe a que evita la señalización defectuosa de dicha hormona.

El síndrome de Turner (monosomía X) se caracteriza por talla baja, que habitualmente se trata con hormona del crecimiento. Por ello existe un vínculo plausible a través de los efectos promotores del crecimiento. Sin embargo, las pacientes con síndrome de Turner suelen tener intacta la vía GH–IGF-1, por lo que el beneficio de reponer IGF-1 es especulativo.

El puntaje alto de TxGNN (0.9959) es solo una predicción computacional; no hay ensayos ni literatura que la sustenten.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 07402001 | INCRELEX 10 mg/ml SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Esteve Pharmaceuticals S.A. | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-mecasermin-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de INCRELEX 10 mg/ml SOLUCION INYECTABLE (número de registro 07402001), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento de larga duración de trastornos del crecimiento en niños y adolescentes (de 2 a 18 años) con un déficit primario grave del factor de crecimiento insulínico tipo 1 (déficit primario de IGF) confirmado.
> El déficit primario de IGF grave viene definido por las siguientes características:
> - Puntuación de Desviación Estándar (SDS) para la talla ≤ -3,0
> - Niveles basales de IGF-1 por debajo del percentil 2,5 para la edad y el sexo correspondientes
> - Niveles suficientes de hormona del crecimiento (GH)
> - Exclusión de formas secundarias de déficit de IGF-1 como la malnutrición, el hipopituitarismo, el hipotiroidismo o el tratamiento crónico a dosis farmacológicas de esteroides antiinflamatorios.

Fuente: [INCRELEX 10 mg/ml SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/07402001/FT_07402001.html), sección 4.1 Indicaciones terapéuticas; número de registro 07402001; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-mecasermin-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 24 interacciones, todas de nivel **moderado**. Las principales corresponden a fármacos hipoglucemiantes, por posible riesgo de hipoglucemia:
  - Sulfonilureas: clorpropamida, acetohexamida, glimepirida, glipizida, glibenclamida (gliburida).
  - Meglitinidas: nateglinida.
  - Insulinas: insulina humana (regular, isófana, zinc y zinc prolongada, inhalada), aspart, degludec, detemir, glargina, glulisina y lispro (incluidas formas con protamina).

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para monosomía X se basa solo en el modelo (nivel L5), sin ensayos clínicos ni literatura, y el beneficio mecanístico es especulativo dado que la vía GH–IGF-1 suele estar intacta en el síndrome de Turner.

**Para avanzar se necesita:**
- Revisión de la literatura sobre IGF-1 en síndrome de Turner y de estudios preclínicos o de mecanismo.
- Datos del mecanismo de acción (MOA) de mecasermina.
- Advertencias y contraindicaciones del prospecto de la AEMPS, que son necesarias antes de cualquier evaluación de seguridad.
- Análisis de compatibilidad de vía de administración y similitud con la indicación original.
- Considerar que otras predicciones tienen mayor plausibilidad mecanística (p. ej., síndrome de insensibilidad a la GH con disregulación inmune 2, autosómico dominante), aunque probablemente ya queda dentro del alcance de la indicación existente y no sería un reposicionamiento genuino.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Increlex (mecasermin) prescribing information, Eton Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d5b2b0e1-c523-468d-9a0b-4ae4e4a8dbce) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de INCRELEX 10 mg/ml SOLUCION INYECTABLE | Sección con fuente añadida | [INCRELEX 10 mg/ml SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/07402001/FT_07402001.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

