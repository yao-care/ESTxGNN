---
layout: default
title: Brolucizumab
parent: Solo predicción del modelo (L5)
nav_order: 116
evidence_level: L5
indication_count: 4
monitor_inn: "BROLUCIZUMAB"
predicted_indications: ["mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies", "esophageal varices with bleeding", "esophageal varices without bleeding", "exocrine pancreatic insufficiency"]
last_modified_at: 2026-12-25
description: "Brolucizumab: nueva indicación predicha, trastorno de la fosforilación oxidativa mitocondrial por anomalías del ADN nuclear (mitochondrial oxidative phosphoryla… (nivel de evidencia L5). Indicación o…"
---

# Brolucizumab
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

## Brolucizumab: antagonista del VEGF-A (fragmento de anticuerpo de cadena sencilla) → trastorno de la fosforilación oxidativa mitocondrial por anomalías del ADN nuclear (mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies)
{: .text-alpha }

## Resumen en Una Frase

Brolucizumab es un fragmento de anticuerpo humanizado de cadena sencilla que inhibe el VEGF-A y se administra por vía intravítrea.
El modelo TxGNN predice que podría ser efectivo para **trastorno de la fosforilación oxidativa mitocondrial por anomalías del ADN nuclear (mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | trastorno de la fosforilación oxidativa mitocondrial por anomalías del ADN nuclear (mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies) |
| Puntaje de Predicción TxGNN | 0,9967 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Brolucizumab (traducción no oficial): «El brolucizumab es un inhibidor humano del VEGF. El brolucizumab se une a las tres isoformas principales del VEGF-A (p. ej., VEGF 110, VEGF 121 y VEGF 165 ), con lo que impide la interacción con los receptores VEGFR-1 y VEGFR-2. Al inhibir el VEGF-A, el brolucizumab suprime la proliferación de células endoteliales, la neovascularización y la permeabilidad vascular.» Texto original en inglés: "Brolucizumab is a human VEGF inhibitor. Brolucizumab binds to the three major isoforms of VEGF-A (e.g., VEGF 110, VEGF 121, and VEGF 165 ), thereby preventing interaction with receptors VEGFR-1 and VEGFR-2. By inhibiting VEGF-A, brolucizumab suppresses endothelial cell proliferation, neovascularization, and vascular permeability." ([DailyMed: Beovu (brolucizumab) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5d1dc1fa-a2d3-46ed-9e9a-c1a036590d3d), versión del 2026-10-26; consultado el 2026-11-19). Según la información conocida, brolucizumab es un fragmento de anticuerpo anti-VEGF-A de uso intravítreo, con acción principalmente local en el ojo.

No se ha documentado un vínculo mecanístico entre la inhibición del VEGF-A y los trastornos de la fosforilación oxidativa causados por anomalías del ADN nuclear. Algunas enfermedades mitocondriales cursan con afectación retiniana, pero no hay evidencia de que el tratamiento anti-VEGF modifique la enfermedad de base.

Además, la administración intravítrea implica una exposición sistémica mínima, lo que limita su relevancia para una enfermedad mitocondrial sistémica. El puntaje de 0,9967 es una predicción basada en el modelo y no constituye evidencia clínica.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1191417 | BEOVU 120 MG/ML SOLUCION INYECTABLE EN JERINGA PRECARGADA | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Novartis Europharm Limited | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-brolucizumab-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de BEOVU 120 MG/ML SOLUCION INYECTABLE EN JERINGA PRECARGADA (número de registro 1191417), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Beovu está indicado en adultos para el tratamiento de:
> - la degeneración macular asociada a la edad (DMAE) neovascular (exudativa) (ver sección 5.1),
> - alteración visual debida al edema macular diabético (EMD) (ver sección 5.1).

Fuente: [BEOVU 120 MG/ML SOLUCION INYECTABLE EN JERINGA PRECARGADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1191417/FT_1191417.html), sección 4.1 Indicaciones terapéuticas; número de registro 1191417; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-brolucizumab-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existe ningún ensayo clínico ni publicación que estudie esta enfermedad, no hay un vínculo mecanístico documentado y la vía intravítrea limita la exposición sistémica. La predicción se apoya únicamente en el puntaje del modelo.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (MOA) del fármaco
- Estudios preclínicos que exploren si la inhibición del VEGF-A influye en la fisiopatología de este trastorno mitocondrial
- Revisión del prospecto de la AEMPS para completar la información de advertencias y contraindicaciones
- Evaluación de la compatibilidad de la vía de administración con la enfermedad objetivo

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Beovu (brolucizumab) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5d1dc1fa-a2d3-46ed-9e9a-c1a036590d3d) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de BEOVU 120 MG/ML SOLUCION INYECTABLE EN JERINGA PRECARGADA | Sección con fuente añadida | [BEOVU 120 MG/ML SOLUCION INYECTABLE EN JERINGA PRECARGADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1191417/FT_1191417.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

