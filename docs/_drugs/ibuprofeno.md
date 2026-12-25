---
layout: default
title: Ibuprofeno
parent: Solo predicción del modelo (L5)
nav_order: 528
evidence_level: L5
indication_count: 7
drugbank_id: DB01050
monitor_inn: "Ibuprofen"
predicted_indications: ["acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "myosclerosis", "brachyolmia", "brachydactyly-syndactyly syndrome", "pseudoachondroplasia", "colobomatous microphthalmia-rhizomelic dysplasia syndrome"]
last_modified_at: 2026-12-25
description: "Ibuprofeno: nueva indicación predicha, Displasia acromesomélica tipo Hunter-Thompson (acromesomelic dysplasia, Hunter-Thompson type) (nivel de evidencia L5)."
---

# Ibuprofeno
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **7** 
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

## Ibuprofeno: Displasia acromesomélica tipo Hunter-Thompson (acromesomelic dysplasia, Hunter-Thompson type)
{: .text-alpha }

## Resumen en Una Frase

Ibuprofeno es un antiinflamatorio no esteroideo (AINE) que inhibe de forma no selectiva las enzimas COX-1 y COX-2.
El modelo TxGNN predice que podría ser efectivo para la **displasia acromesomélica tipo Hunter-Thompson (acromesomelic dysplasia, Hunter-Thompson type)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Displasia acromesomélica tipo Hunter-Thompson (acromesomelic dysplasia, Hunter-Thompson type) |
| Puntaje de Predicción TxGNN | 0.9974 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 16; autorizadas no comercializadas: 1; revocadas o suspendidas: 3) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Los datos compilados para este informe no incluyen el mecanismo de acción detallado del fármaco. Según lo conocido, el ibuprofeno es un inhibidor no selectivo de la ciclooxigenasa (COX-1 y COX-2) y reduce la síntesis de prostaglandinas.

La displasia acromesomélica tipo Hunter-Thompson es una displasia esquelética causada por pérdida de función del gen *CDMP1/GDF5*, que altera la señalización de las BMP durante la condrogénesis. El ibuprofeno no actúa sobre esta vía.

Por tanto, **no se identifica un vínculo mecanístico que respalde la predicción**. La puntuación alta del modelo (0,9974) es solo una predicción computacional, sin corroboración clínica ni preclínica en los datos disponibles.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

Se registran al menos 20 autorizaciones (la lista puede ser parcial). A continuación se muestran las principales:

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 90114 | IBUPROFENO COMBIX 400 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Combix S.L.U. | Comercializada |
| 68200 | IBUFARMALID 400 mg SUSPENSION ORAL | SUSPENSIÓN ORAL | Farmalider S.A. | Comercializada |
| 80719 | ESPIDIFEN 600 MG GRANULADO PARA SOLUCION ORAL SABOR COLA-LIMON | GRANULADO PARA SOLUCIÓN ORAL | Zambon S.A.U. | Comercializada |
| 64030 | IBUPROFENO MABO 50 MG/G GEL | GEL | Mabo Farma S.A. | Comercializada |
| 69343 | IBUPROFENO (ARGININA) STADA 600 mg GRANULADO PARA SOLUCION ORAL EFG | GRANULADO PARA SOLUCIÓN ORAL | Laboratorio Stada S.L. | Comercializada |

Se muestran 5 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-ibuprofeno-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de IBUPROFENO TARBIS 600 mg COMPRIMIDOS RECUBIERTOS CON PELÍCULA EFG (número de registro 66298), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> En adultos y adolescentes a partir de 14 años:
> - Tratamiento sintomático de la fiebre.
> - Tratamiento del dolor de intensidad leve a moderado incluida la migraña.
> - Tratamiento sintomático de: artritis (incluyendo la artritis reumatoide juvenil), artrosis, espondilitis anquilosante y de la inflamación no reumática.
> - Alivio de la sintomatología en la dismenorrea primaria

Fuente: [IBUPROFENO TARBIS 600 mg COMPRIMIDOS RECUBIERTOS CON PELÍCULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/66298/FT_66298.html), sección 4.1 Indicaciones terapéuticas; número de registro 66298; ficha técnica actualizada: 2026-12-15; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-ibuprofeno-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en la puntuación del modelo, sin ensayos, literatura ni un mecanismo plausible: el ibuprofeno no actúa sobre la vía de señalización BMP/GDF5 implicada en esta enfermedad.

**Para avanzar se necesita:**
- Datos de mecanismo de acción del fármaco y análisis de su relación con la vía GDF5/BMP
- Estudios preclínicos que evalúen algún efecto sobre la condrogénesis o la enfermedad
- Revisión del prospecto de la AEMPS (advertencias y contraindicaciones) antes de cualquier evaluación de seguridad
- Evidencia clínica o de literatura que estudie directamente esta enfermedad

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de IBUPROFENO TARBIS 600 mg COMPRIMIDOS RECUBIERTOS CON PELÍCULA EFG | Sección con fuente añadida | [IBUPROFENO TARBIS 600 mg COMPRIMIDOS RECUBIERTOS CON PELÍCULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/66298/FT_66298.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

