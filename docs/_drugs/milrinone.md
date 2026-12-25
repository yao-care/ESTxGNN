---
layout: default
title: Milrinone
parent: Solo predicción del modelo (L5)
nav_order: 530
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Milrinone: nueva indicación predicha, Alopecia (nivel de evidencia L5). Indicación original: Insuficiencia cardiaca congestiva (según datos farmacológicos"
monitor_inn: "milrinone"
predicted_indications: ["alopecia", "hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "diffuse alopecia areata", "headache disorder", "migraine disorder", "migraine with brainstem aura", "trigeminal autonomic cephalalgia", "acute pulmonary heart disease"]
---

# Milrinone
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

## Milrinona: De Insuficiencia Cardiaca Congestiva a Alopecia
{: .text-alpha }

## Resumen en Una Frase

Milrinona es un inhibidor de la fosfodiesterasa 3 (PDE3) que se utiliza por vía inyectable para la insuficiencia cardiaca congestiva descompensada.
El modelo TxGNN predice que podría ser efectiva para **alopecia**,
pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección, por lo que se trata de una predicción puramente computacional.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Insuficiencia cardiaca congestiva (según datos farmacológicos; el texto de indicación de la autorización de AEMPS no está disponible) |
| Nueva Indicación Predicha | Alopecia |
| Puntaje de Predicción TxGNN | 0.9991 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 2; autorizadas no comercializadas: 1) |
| Número de Autorizaciones | 2 (comercializadas: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Milrinona inhibe la fosfodiesterasa 3 (PDE3), lo que eleva el AMP cíclico (AMPc). En el corazón esto produce un efecto inotrópico positivo, y en los vasos sanguíneos produce vasodilatación periférica. Por eso se la clasifica como "inodilatador". Los datos farmacológicos también la asocian con PDE2A, PDE3A, PDE3B y PDE5A.

Un vínculo con el cabello es concebible, pero especulativo. La señalización por AMPc y el flujo sanguíneo perifolicular podrían influir en la biología del folículo piloso, de forma parecida a lo que se discute con el minoxidil, otro vasodilatador. Sin embargo, no existe ningún estudio clínico ni publicación que respalde este uso de milrinona.

El puntaje alto (0.9991) proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas con la pérdida de cabello, no evidencia biológica. Las demás predicciones del mismo grupo (hipotricosis simple del cuero cabelludo, hipotricosis congénita con milia y alopecia areata difusa) tampoco cuentan con evidencia. En la alopecia areata, además, las vías más relevantes son JAK y PDE4, no PDE3.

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
| 58849 | COROTROPE 1 mg/ml SOLUCIÓN INYECTABLE | SOLUCIÓN INYECTABLE | Sanofi Aventis S.A. | Comercializada |
| 91153 | MILRINONA LORIEN 1 MG/ML SOLUCION INYECTABLE Y PARA PERFUSION EFG | SOLUCIÓN INYECTABLE Y PARA PERFUSIÓN | Laboratorios Lorien S.L. | Autorizada, no comercializada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

---

<!-- review:begin es-lsmpc-20261225-milrinone-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de COROTROPE 1 mg/ml SOLUCIÓN INYECTABLE (número de registro 58849), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Corotrope está indicado para el tratamiento a corto plazo de la insuficiencia cardiaca congestiva aguda.
> En población pediátrica Corotrope está indicado para el tratamiento a corto plazo (hasta 35 horas) de la insuficiencia cardiaca congestiva grave que no responde al tratamiento de mantenimiento convencional (glicósidos, diuréticos, vasodilatadores y/o inhibidores de la enzima convertidora de angiotensina (IECA)), y para el tratamiento a corto plazo (hasta 35 horas) de pacientes pediátricos con insuficiencia cardiaca aguda, incluyendo estados de bajo gasto después de cirugía cardiaca.

Fuente: [COROTROPE 1 mg/ml SOLUCIÓN INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/58849/FT_58849.html), sección 4.1 Indicaciones terapéuticas; número de registro 58849; ficha técnica actualizada: 2023-01-10; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-milrinone-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones señaladas por el grafo de conocimiento** (relaciones fármaco-enfermedad del grafo de conocimiento, no texto del prospecto): enfermedad renal, piouréter, trastornos hipotensivos, infarto de miocardio, trombosis coronaria, hemoglobinopatía, paro cardiaco súbito, enfermedad del sistema de conducción cardiaco, estenosis de la válvula pulmonar y miocardiopatía hipertrófica (incluida la familiar).
- **Interacciones farmacológicas** (9 registros en total, 5 de nivel moderado): amifostina, diatrizoato, anagrelida, ozanimod y procarbazina. Los otros 4 registros corresponden a dianas farmacológicas (PDE2A, PDE3A, PDE3B y PDE5A) y no a interacciones con otros fármacos.

Para el resto de la información de seguridad, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para alopecia se basa únicamente en el modelo (L5), sin ensayos clínicos ni literatura, y el mecanismo propuesto es especulativo. Además, el perfil de seguridad de milrinona (hipotensión, arritmias, necesidad de monitorización hospitalaria) es poco compatible con un uso en una condición no mortal como la alopecia.

**Para avanzar se necesita:**
- Estudios preclínicos que evalúen el efecto de la inhibición de PDE3 sobre el folículo piloso (modelos celulares o animales).
- Una evaluación de la viabilidad de una vía de administración tópica, ya que la vía inyectable no resulta adecuada para esta indicación.
- Datos de seguridad del prospecto de AEMPS (advertencias y contraindicaciones oficiales).
- Una comparación con alternativas ya establecidas (minoxidil, inhibidores de JAK).

**Nota:** Entre las demás predicciones para milrinona, **insuficiencia cardiaca congestiva** y **enfermedad cardiaca pulmonar aguda** tienen evidencia de nivel L2 (decisión "Proceed with Guardrails"). Ambas se sitúan dentro del ámbito cardiovascular donde el fármaco ya se usa. La predicción para **trastorno de cefalea** (L4) se apoya solo en informes de casos de síndrome de vasoconstricción cerebral reversible (SVCR), no en cefaleas primarias.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de COROTROPE 1 mg/ml SOLUCIÓN INYECTABLE | Sección con fuente añadida | [COROTROPE 1 mg/ml SOLUCIÓN INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/58849/FT_58849.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

