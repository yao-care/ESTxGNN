---
layout: default
title: Moroctocog Alfa
parent: Solo predicción del modelo (L5)
nav_order: 542
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
monitor_inn: "MOROCTOCOG ALFA"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "acquired coagulation factor deficiency", "Scott syndrome", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "flood factor deficiency"]
description: "Moroctocog Alfa: nueva indicación predicha, Trastorno de liberación primaria de las plaquetas (primary release disorder of platelets) (nivel de evidencia L5). Indicación original: No consta en los da…"
---

# Moroctocog Alfa
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **8** 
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

## Moroctocog Alfa: Trastorno de liberación primaria de las plaquetas (primary release disorder of platelets)
{: .text-alpha }

## Resumen en Una Frase

Moroctocog alfa es un factor VIII de coagulación recombinante con deleción del dominio B, utilizado originalmente para el tratamiento de la hemofilia.
El modelo TxGNN predice que podría ser efectivo para el **trastorno de liberación primaria de las plaquetas**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata solo de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Trastorno de liberación primaria de las plaquetas (primary release disorder of platelets) |
| Puntaje de Predicción TxGNN | 0.9997 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 5 de 9; autorizadas no comercializadas: 4) |
| Número de Autorizaciones | 9 (comercializadas: 5) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Moroctocog alfa es un factor VIII (FVIII) recombinante con deleción del dominio B que repone el FVIII deficiente en la vía intrínseca de la coagulación. Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Moroctocog Alfa es (traducción no oficial): «Proteína exógena del factor VIII de la coagulación». Texto original en inglés: "Coagulation factor VIII exogenous protein" ([ChEMBL CHEMBL2109137 (moroctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2109137), CC BY-SA 3.0; consultado el 2026-11-19).

Los trastornos de liberación primaria de las plaquetas se deben a un defecto en la secreción de los gránulos plaquetarios, no a una deficiencia de FVIII. Por ello, el vínculo mecanístico directo es débil. El puntaje tan alto (0,9997) proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no una base biológica demostrada.

**Otras predicciones del modelo (todas con nivel L5 y decisión Hold):**

| Enfermedad predicha | Puntaje TxGNN | Plausibilidad mecanística |
|------|------|------|
| Enfermedad de von Willebrand pseudo (tipo plaquetario) | 0,9997 | Vínculo indirecto: el FVIII se estabiliza con el VWF y puede verse afectado secundariamente. El tratamiento habitual es transfusión de plaquetas o desmopresina. |
| Trombastenia de Glanzmann | 0,9996 | Débil: el defecto está en la integrina αIIbβ3 y el FVIII es normal. |
| Deficiencia adquirida de factores de coagulación | 0,9988 | La más plausible: la hemofilia A adquirida es una deficiencia de FVIII. Sin embargo, los autoanticuerpos inhibidores neutralizan el FVIII y se emplean agentes de bypass e inmunosupresión. La categoría es amplia y heterogénea. |
| Síndrome de Scott | 0,9986 | Débil: el defecto está en la exposición de fosfatidilserina (TMEM16F/ANO6). |
| Diátesis hemorrágica por defecto del receptor de colágeno | 0,9973 | Sin vínculo directo: defecto plaquetario independiente del FVIII. |
| Trastorno hemorrágico por trombocitopenia constitucional | 0,9972 | Sin vínculo: afecta al número o producción de plaquetas. |
| "Flood factor deficiency" | 0,9911 | Término poco claro, posible artefacto de la ontología; debe verificarse. |

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 99103007 | REFACTO AF 1000 UI POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE EN JERINGA PRECARGADA | POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Pfizer Europe Ma Eeig | Comercializada |
| 99103008 | REFACTO AF 2000 UI POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE EN JERINGA PRECARGADA | POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Pfizer Europe Ma Eeig | Comercializada |
| 99103009 | REFACTO AF 250 UI POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE EN JERINGA PRECARGADA | POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Pfizer Europe Ma Eeig | Comercializada |
| 99103006 | REFACTO AF 500 UI POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE EN JERINGA PRECARGADA | POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Pfizer Europe Ma Eeig | Comercializada |
| 99103005 | REFACTO AF 3000 UI POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE EN JERINGA PRECARGADA | POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Pfizer Europe Ma Eeig | Comercializada |
| 99103003 | REFACTO AF 1000 UI, POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE | POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE | Pfizer Europe Ma Eeig | Autorizada, no comercializada |
| 99103002 | REFACTO AF 500 UI, POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE | POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE | Pfizer Europe Ma Eeig | Autorizada, no comercializada |
| 99103004 | REFACTO AF 2000 UI, POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE | POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE | Pfizer Europe Ma Eeig | Autorizada, no comercializada |
| 99103001 | REFACTO AF 250 UI, POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE | POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE | Pfizer Europe Ma Eeig | Autorizada, no comercializada |

Se muestran las 9 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Todas las autorizaciones son de Pfizer Europe MA EEIG.

<!-- review:begin es-lic-20261124b-moroctocog_alfa-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Se muestran 5 de las 9 autorizaciones vigentes, todas de Pfizer Europe MA EEIG." Corregido: se elimina la descripción de las filas de la tabla anterior y el número de autorizaciones; se conserva el resto del contenido. La tabla de Información de Mercado en España se genera desde el 2026-11-24 por programa a partir de los datos de CIMA (AEMPS); las cifras actuales están en el Resumen rápido y bajo la tabla. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261124b-moroctocog_alfa-1 -->

<!-- review:begin es-lsmpc-20261225-moroctocog_alfa-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de REFACTO AF 3000 UI POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE EN JERINGA PRECARGADA (número de registro 99103005), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento y profilaxis de episodios hemorrágicos en pacientes con hemofilia A (déficit congénito de factor VIII).
> ReFacto AF es adecuado para su uso en adultos y niños de todas las edades, incluso recién nacidos.

Fuente: [REFACTO AF 3000 UI POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE EN JERINGA PRECARGADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/99103005/FT_99103005.html), sección 4.1 Indicaciones terapéuticas; número de registro 99103005; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-moroctocog_alfa-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Todas las indicaciones predichas se apoyan únicamente en el puntaje del modelo (nivel L5), sin ensayos ni literatura, y para la mayoría el mecanismo no es coherente con una terapia de reposición de FVIII.

**Para avanzar se necesita:**
- Obtener el prospecto de AEMPS (advertencias y contraindicaciones), pues es un vacío de información que impide la evaluación de seguridad.
- Completar los datos del mecanismo de acción desde DrugBank.
- Priorizar la revisión de la deficiencia adquirida de factores de coagulación (hemofilia A adquirida), la candidata más plausible, mediante búsqueda sistemática de literatura y ensayos.
- Verificar la definición del término "flood factor deficiency" en la ontología de origen.
- Completar el análisis de similitud con la indicación original y de compatibilidad de vía de administración.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL2109137 (moroctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2109137) |
| 2026-11-24 | Eliminado: descripción de la tabla anterior y número de autorizaciones; se conserva el resto | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de REFACTO AF 3000 UI POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE EN JERINGA PRECARGADA | Sección con fuente añadida | [REFACTO AF 3000 UI POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE EN JERINGA PRECARGADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/99103005/FT_99103005.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

