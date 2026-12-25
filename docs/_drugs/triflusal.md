---
layout: default
title: Triflusal
parent: Solo predicción del modelo (L5)
nav_order: 827
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
description: "Triflusal: nueva indicación predicha, Exceso de factor V con trombosis espontánea (nivel de evidencia L5). Indicación original: No disponible en los datos compilados (los textos de indicación de la…"
monitor_inn: "TRIFLUSAL"
predicted_indications: ["factor 5 excess with spontaneous thrombosis", "heparin cofactor 2 deficiency", "antithrombin deficiency type 2", "thrombophilia", "rheumatoid arthritis"]
drugbank_id: DB08814
---

# Triflusal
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

## Triflusal: De Indicación Original No Especificada a Exceso de Factor V con Trombosis Espontánea
{: .text-alpha }

## Resumen en Una Frase

Triflusal es un antiagregante plaquetario comercializado en España; los datos compilados no recogen el texto de su indicación aprobada.
El modelo TxGNN predice que podría ser efectivo para **exceso de factor V con trombosis espontánea**, pero no hay **ningún ensayo clínico** ni **publicación** que respalde esta predicción concreta.
Se trata de una predicción puramente computacional (nivel de evidencia L5).

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los datos compilados (los textos de indicación de las autorizaciones están vacíos) |
| Nueva Indicación Predicha | Exceso de factor V con trombosis espontánea |
| Puntaje de Predicción TxGNN | 0.9960 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 4 de 10; autorizadas no comercializadas: 1; revocadas o suspendidas: 5) |
| Número de Autorizaciones | 10 (comercializadas: 4) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Actualmente no se dispone de datos detallados sobre el mecanismo de acción en la fuente de datos principal. Según la información farmacológica conocida, triflusal es un antiagregante plaquetario que inhibe de forma irreversible la COX-1 plaquetaria (reduciendo el tromboxano A2). Su metabolito activo, HTB, inhibe la fosfodiesterasa y preserva la producción endotelial de prostaciclina y óxido nítrico. Estos mecanismos podrían reducir la trombosis dependiente de las plaquetas.

Sin embargo, el exceso de factor V es un trastorno de la cascada de coagulación, y no existe evidencia mecanística ni clínica directa que vincule el triflusal con esta enfermedad. La relación con la indicación original no ha sido evaluada. El puntaje elevado de TxGNN (0.996) es solo una predicción computacional, y cualquier beneficio sería, en el mejor de los casos, una protección antiplaquetaria complementaria.

### Otras indicaciones predichas (para contexto)

| Rango | Enfermedad | Puntaje TxGNN | Nivel de Evidencia | Recomendación |
|---|---|---|---|---|
| 2 | Deficiencia de cofactor II de la heparina | 0.9959 | L5 | Hold |
| 3 | Deficiencia de antitrombina tipo 2 | 0.9959 | L5 | Hold |
| 4 | Trombofilia | 0.9945 | L5 | Pregunta de investigación |
| 5 | Artritis reumatoide | 0.9929 | L5 | Hold |

La trombofilia es la predicción con más respaldo indirecto: una publicación de 1993 (PMID 8200721) describe el efecto del triflusal sobre la función plaquetaria en pacientes con riesgo trombogénico por hiperagregación plaquetaria. Es solo evidencia farmacodinámica indirecta.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para la indicación principal (exceso de factor V con trombosis espontánea).

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 65248 | ANPEVAL 300 mg CAPSULAS DURAS EFG | CÁPSULA DURA | Industria Quimica Y Farmaceutica Vir S.A. | Comercializada |
| 65246 | TRIFLUSAL ABAMED 300 MG CAPSULAS EFG | CÁPSULA DURA | Qualix Pharma S.L. | Comercializada |
| 68201 | TRIFLUSAL CINFA 300 mg CAPSULAS DURAS EFG | CÁPSULA DURA | Laboratorios Cinfa S.A. | Comercializada |
| 55295 | DISGREN 300 MG CÁPSULAS DURAS | CÁPSULA DURA | Laboratorios Ern S.A. | Comercializada |
| 65247 | TRIFLUSAL FARMALIDER 300 mg CAPSULAS DURAS EFG | CÁPSULA DURA | Farmalider S.A. | Autorizada, no comercializada |
| 68135 | DISGREN 600 mg POLVO Y DISOLVENTE PARA SOLUCION ORAL | POLVO Y DISOLVENTE PARA SOLUCIÓN ORAL | Laboratorios Ern S.A. | Suspendida |
| 65268 | TRIFLUSAL RATIOPHARM 300 mg CAPSULAS EFG | CÁPSULA DURA | Teva Pharma S.L.U. | Revocada |
| 76110 | TRIFLUSAL PENSA 300 mg CAPSULAS DURAS EFG | CÁPSULA DURA | Towa Pharmaceutical S.A. | Revocada |
| 68092 | TRIFLUSAL TEVA 300 mg CAPSULAS EFG | CÁPSULA DURA | Teva Pharma S.L.U. | Revocada |
| 66104 | TRIFLUSAL ARISTO 300 mg CAPSULAS EFG | CÁPSULA DURA | Aristo Pharma Iberia S.L. | Revocada |

Se muestran las 10 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Entre las autorizaciones figuran también Triflusal Abamed, Triflusal Cinfa, Disgren 300 mg, Triflusal Farmalider y Triflusal Aristo; el estado de cada una figura en la tabla.

<!-- review:begin es-lic-20261105-triflusal-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Se muestran 5 de las 10 autorizaciones vigentes (todas de monofármaco). Las restantes corresponden a Triflusal Abamed, Triflusal Cinfa, Disgren 300 mg, Triflusal Farmalider y Triflusal Aristo." Corregido: la frase hablaba de autorizaciones que no figuraban en la tabla anterior; según CIMA (AEMPS), Triflusal Farmalider (65247) está autorizada pero no comercializada y Triflusal Aristo (66104) está revocada. La tabla de Información de Mercado en España se genera desde el 2026-11-24 por programa a partir de los datos de CIMA (AEMPS) e incluye las cinco. Actualizado el 2026-12-01: se retiran las cifras o el estado de las autorizaciones escritos en el texto; el estado actual figura en el Resumen rápido y en la tabla. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-triflusal-1 -->

<!-- review:begin es-lsmpc-20261225-triflusal-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TRIFLUSAL CINFA 300 mg CAPSULAS DURAS EFG (número de registro 68201), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Profilaxis secundaria, tras un primer episodio isquémico coronario o cerebrovascular, de:
> - Infarto de miocardio.
> - Angina estable o inestable.
> - Accidente cerebrovascular no hemorrágico transitorio o permanente.
> - Reducción de la oclusión del injerto después de realizar un bypass coronario.

Fuente: [TRIFLUSAL CINFA 300 mg CAPSULAS DURAS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/68201/FT_68201.html), sección 4.1 Indicaciones terapéuticas; número de registro 68201; ficha técnica actualizada: 2026-10-22; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-triflusal-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo TxGNN, sin ensayos clínicos ni literatura, y el mecanismo antiplaquetario del triflusal no corrige el defecto de la cascada de coagulación propio del exceso de factor V.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de AEMPS (indicaciones aprobadas, advertencias y contraindicaciones), ya que su ausencia impide el cribado de seguridad.
- Completar los datos del mecanismo de acción desde DrugBank.
- Realizar una revisión sistemática de la literatura sobre triflusal en trombofilias y trastornos de la coagulación hereditarios.
- Valorar priorizar la trombofilia (nivel L4) como pregunta de investigación generadora de hipótesis antes que las demás predicciones.
- Evaluar la compatibilidad de las vías de administración y la similitud con la indicación original, hoy pendientes.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | «Las restantes corresponden a» → «figuran también»; estado de Triflusal Farmalider y Triflusal Aristo | Corregido (revisado el 2026-12-01; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TRIFLUSAL CINFA 300 mg CAPSULAS DURAS EFG | Sección con fuente añadida | [TRIFLUSAL CINFA 300 mg CAPSULAS DURAS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/68201/FT_68201.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

