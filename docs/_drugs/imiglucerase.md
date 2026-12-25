---
layout: default
title: Imiglucerase
parent: Solo predicción del modelo (L5)
nav_order: 408
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
monitor_inn: "imiglucerase"
predicted_indications: ["Hurler syndrome", "Scheie syndrome", "benign neoplasm of adrenal gland", "autosomal ichthyosis syndrome with fatal disease course", "cholesteryl ester storage disease"]
description: "Imiglucerase: nueva indicación predicha, Síndrome de Hurler (Hurler syndrome) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 1 (comercializadas: 1)"
---

# Imiglucerase
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **5** 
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

## Imiglucerase: Síndrome de Hurler (Hurler syndrome)
{: .text-alpha }

## Resumen en Una Frase

Imiglucerasa es una enzima recombinante (glucocerebrosidasa) utilizada originalmente como terapia de reemplazo enzimático para la enfermedad de Gaucher.
El modelo TxGNN predice que podría ser efectivo para **Síndrome de Hurler**, pero actualmente no hay **ningún ensayo clínico** y solo hay **1 publicación** (una revisión general sobre terapias de reemplazo enzimático en enfermedades de depósito lisosomal) que respalda esta dirección de forma indirecta.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Síndrome de Hurler (Hurler syndrome) |
| Puntaje de Predicción TxGNN | 0.9952 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Los datos compilados para este informe no incluyen el mecanismo de acción detallado del fármaco. Según la información conocida, imiglucerasa es una glucocerebrosidasa (beta-glucosidasa) recombinante que hidroliza la glucosilceramida, sustrato que se acumula en la enfermedad de Gaucher.

El síndrome de Hurler (MPS I) está causado por la deficiencia de alfa-L-iduronidasa, lo que produce acumulación de glucosaminoglucanos (dermatán y heparán sulfato). Ambas enfermedades comparten el paradigma de depósito lisosomal y de tratamiento con reemplazo enzimático, pero la enzima y el sustrato son distintos.

Por ello, **la predicción no tiene un fundamento mecanístico directo**. El puntaje elevado probablemente refleja la proximidad en la red dentro de la clase de enfermedades de depósito lisosomal, y no un vínculo real a nivel de sustrato. Además, ya existe un tratamiento específico aprobado (laronidasa). Se ha descrito acumulación secundaria de glucoesfingolípidos en las MPS, pero eso no justifica el uso de imiglucerasa.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [21211680](https://pubmed.ncbi.nlm.nih.gov/21211680/) | 2010 | Revisión | La Revue de médecine interne | Revisión general de las terapias de reemplazo enzimático en enfermedades de depósito lisosomal (de la alglucerasa a la imiglucerasa en Gaucher, y agalsidasa en Fabry). No aporta datos específicos de imiglucerasa en síndrome de Hurler |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 97053003 | CEREZYME 400 UNIDADES POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Sanofi B.V. | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-imiglucerase-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de CEREZYME 400 UNIDADES POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION (número de registro 97053003), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Cerezyme (imiglucerasa) está indicado para el uso como terapia de sustitución enzimática a largo plazo en pacientes con un diagnóstico confirmado de enfermedad de Gaucher no neuropática (Tipo 1) o neuropática crónica (Tipo 3) que presentan manifestaciones no neurológicas clínicamente importantes de la enfermedad.
> Las manifestaciones no neurológicas de la enfermedad de Gaucher incluyen una o más de las siguientes afecciones:
> - anemia tras exclusión de otras causas, tales como déficit de hierro;
> - trombocitopenia;
> - enfermedad ósea tras exclusión de otras causas, tales como déficit de Vitamina D;
> - hepatomegalia o esplenomegalia.

Fuente: [CEREZYME 400 UNIDADES POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/97053003/FT_97053003.html), sección 4.1 Indicaciones terapéuticas; número de registro 97053003; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-imiglucerase-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificó 1 interacción de nivel moderado con **miglustat** (fuente: DDInter).

Para el resto de la información de seguridad (advertencias y contraindicaciones), consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existen ensayos clínicos y la única publicación es una revisión general sin datos específicos de imiglucerasa en síndrome de Hurler. El mecanismo no respalda la predicción (enzima y sustrato distintos) y ya existe una terapia enzimática específica aprobada (laronidasa).

**Para avanzar se necesita:**
- Datos del mecanismo de acción detallado y evidencia de un vínculo a nivel de sustrato con la MPS I
- Estudios preclínicos que demuestren algún efecto de imiglucerasa en modelos de MPS I
- Obtención y análisis del prospecto de la AEMPS (advertencias y contraindicaciones) para completar el cribado de seguridad
- Comparación con la terapia aprobada (laronidasa) que justifique un posible valor añadido

---

**Nota sobre otras predicciones:** las demás indicaciones predichas (síndrome de Scheie, neoplasia benigna de glándula suprarrenal, síndrome de ictiosis autosómica con curso fatal y enfermedad por depósito de ésteres de colesterol) tampoco cuentan con ensayos clínicos y tienen niveles de evidencia L4–L5, por lo que también se recomienda **Hold**.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de CEREZYME 400 UNIDADES POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION | Sección con fuente añadida | [CEREZYME 400 UNIDADES POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/97053003/FT_97053003.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

