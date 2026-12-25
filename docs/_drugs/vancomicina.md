---
layout: default
title: Vancomicina
parent: Solo predicción del modelo (L5)
nav_order: 1110
evidence_level: L5
indication_count: 10
drugbank_id: DB00512
monitor_inn: "Vancomycin"
predicted_indications: ["diffuse scleroderma", "paratyphoid fever", "salmonellosis", "congenital analbuminemia", "polyclonal hyperviscosity syndrome", "hyperamylasemia", "typhoid fever", "blood group incompatibility", "streptococcal pneumonia", "premalignant hematological system disease"]
last_modified_at: 2026-12-25
description: "Vancomicina: nueva indicación predicha, Esclerodermia difusa (diffuse scleroderma) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 12 (comercializadas: 7; autorizadas no comercializadas: 3)"
---

# Vancomicina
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

## Vancomicina: Esclerodermia difusa (diffuse scleroderma)
{: .text-alpha }

## Resumen en Una Frase

Vancomicina es un antibiótico glucopeptídico que se presenta en Espana en polvo para perfusión y en cápsulas duras.
El modelo TxGNN predice que podría ser efectivo para **esclerodermia difusa (diffuse scleroderma)**,
pero actualmente no hay ensayos clínicos y la única publicación asociada (un caso de erupción exfoliativa con sepsis) no estudia directamente esta enfermedad.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Esclerodermia difusa (diffuse scleroderma) |
| Puntaje de Predicción TxGNN | 0.9992 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 7 de 12; autorizadas no comercializadas: 3; revocadas o suspendidas: 2) |
| Número de Autorizaciones | 12 (comercializadas: 7) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Vancomicina (traducción no oficial): «La vancomicina es un fármaco antibacteriano. […] La acción bactericida de la vancomicina se debe principalmente a la inhibición de la biosíntesis de la pared celular. Además, la vancomicina altera la permeabilidad de la membrana celular bacteriana y la síntesis de ARN.» Texto original en inglés: "Vancomycin is an antibacterial drug. […] The bactericidal action of vancomycin results primarily from inhibition of cell-wall biosynthesis. In addition, vancomycin alters bacterial-cell-membrane permeability and RNA synthesis." ([DailyMed: Tyzavan (vancomycin) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=72e9c5e2-07cc-4a8b-ba64-b2e7619ea560), versión del 2026-08-19; consultado el 2026-12-21). Por conocimiento general, la vancomicina es un antibiótico glucopeptídico activo frente a bacterias grampositivas, y su uso se centra en infecciones.

La esclerodermia difusa es una enfermedad autoinmune crónica del tejido conectivo, caracterizada por fibrosis cutánea y visceral. No hay en los datos compilados un vínculo mecanístico documentado entre un antibiótico antibacteriano y esta enfermedad. El puntaje del modelo es una señal computacional que no equivale a evidencia biológica ni clínica.

Por ello, esta predicción debe considerarse una hipótesis sin respaldo y requeriría trabajo de mecanismo previo antes de cualquier estudio clínico.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [31541072](https://pubmed.ncbi.nlm.nih.gov/31541072/) | 2019 | Reporte de caso | The American Journal of Case Reports | Varón de 56 años con erupción exfoliativa difusa, sepsis y eosinofilia, con planteamiento de eritrodermia. No estudia la esclerodermia difusa ni evalúa la vancomicina como tratamiento para ella. |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 85651 | VANCOMICINA NORMON 1000 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Laboratorios Normon S.A. | Comercializada |
| 67283 | VANCOMICINA SALA 1.000 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | POLVO PARA SOLUCIÓN INYECTABLE | Laboratorio Reig Jofre, S.A. | Comercializada |
| 67282 | VANCOMICINA SALA 500 MG POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN EFG | POLVO PARA SOLUCIÓN INYECTABLE | Laboratorio Reig Jofre, S.A. | Comercializada |
| 90305 | VANGOZYR 125 MG CAPSULAS DURAS | CÁPSULA DURA | Mabo Farma S.A. | Comercializada |
| 85652 | VANCOMICINA NORMON 500 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Laboratorios Normon S.A. | Comercializada |
| 78672 | VANCOMICINA MIP 500 MG POLVO PARA SOLUCION PARA PERFUSION EFG | POLVO PARA SOLUCIÓN PARA PERFUSIÓN | Mip Pharma Gmbh | Comercializada |
| 78671 | VANCOMICINA MIP 1000 MG POLVO PARA SOLUCION PARA PERFUSION EFG | POLVO PARA SOLUCIÓN PARA PERFUSIÓN | Mip Pharma Gmbh | Comercializada |
| 90304 | VANGOZYR 250 MG CAPSULAS DURAS | CÁPSULA DURA | Mabo Farma S.A. | Autorizada, no comercializada |
| 91205 | VANCOMICINA NORIDEM 1000 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Noridem Enterprises Limited | Autorizada, no comercializada |
| 91206 | VANCOMICINA NORIDEM 500 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Noridem Enterprises Limited | Autorizada, no comercializada |

Se muestran 10 de 12 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-vancomicina-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de VANCOMICINA SALA 1.000 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG (número de registro 67283), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Administración intravenosa
> La vancomicina está indicada en todos los grupos de edad para el tratamiento de las siguientes infecciones (ver secciones 4.2, 4.4 y 5.1.):
> - Infecciones complicadas de la piel y los tejidos blandos (IPPBc)
> - Infecciones en los huesos y las articulaciones
> - Neumonía adquirida en la comunidad (NAC)
> - Neumonía intrahospitalaria, incluyendo la neumonía asociada a la ventilación mecánica (NAV)
> - Endocarditis infecciosa
> - Bacteriemia que se produce en asociación, o se sospecha que se asocia con, cualquiera de las infecciones anteriores.

Fuente: [VANCOMICINA SALA 1.000 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/67283/FT_67283.html), sección 4.1 Indicaciones terapéuticas; número de registro 67283; ficha técnica actualizada: 2026-11-30; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-vancomicina-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para esclerodermia difusa carece de ensayos clínicos y de literatura que estudie directamente la enfermedad, por lo que el nivel de evidencia es L5. Tampoco hay datos de seguridad ni de mecanismo de acción en los datos compilados.

**Para avanzar se necesita:**
- Obtener advertencias y contraindicaciones del prospecto de la AEMPS (carencia bloqueante)
- Datos del mecanismo de acción y análisis de un posible vínculo con la fisiopatología de la esclerodermia difusa
- Estudios preclínicos que justifiquen la hipótesis antes de plantear ensayos clínicos
- Valoración de la viabilidad de las vías de administración disponibles (perfusión intravenosa y vía oral) para esta enfermedad

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Tyzavan (vancomycin) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=72e9c5e2-07cc-4a8b-ba64-b2e7619ea560) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Tyzavan (vancomycin) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=72e9c5e2-07cc-4a8b-ba64-b2e7619ea560) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de VANCOMICINA SALA 1.000 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | Sección con fuente añadida | [VANCOMICINA SALA 1.000 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/67283/FT_67283.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

