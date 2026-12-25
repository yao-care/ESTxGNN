---
layout: default
title: Heparina
parent: Solo predicción del modelo (L5)
nav_order: 518
evidence_level: L5
indication_count: 2
drugbank_id: DB01109
monitor_inn: "Heparin"
predicted_indications: ["thrombophilia due to protein C deficiency, autosomal recessive", "primary release disorder of platelets"]
last_modified_at: 2026-12-25
description: "Heparina: nueva indicación predicha, Trombofilia por deficiencia de proteína C, autosómica recesiva (thrombophilia due to protein C deficiency, autosomal recessive) (nivel de evidencia L5)."
---

# Heparina
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **2** 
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

## Heparina: Trombofilia por deficiencia de proteína C, autosómica recesiva (thrombophilia due to protein C deficiency, autosomal recessive)
{: .text-alpha }

## Resumen en Una Frase

La heparina es un anticoagulante que se comercializa en España en solución inyectable y en formulaciones tópicas.
El modelo TxGNN predice que podría ser útil para la **trombofilia por deficiencia de proteína C, autosómica recesiva (thrombophilia due to protein C deficiency, autosomal recessive)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que estudien directamente esta indicación en los datos compilados para este informe.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Trombofilia por deficiencia de proteína C, autosómica recesiva (thrombophilia due to protein C deficiency, autosomal recessive) |
| Puntaje de Predicción TxGNN | 0.9929 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 5 de 6; revocadas o suspendidas: 1) |
| Número de Autorizaciones | 6 (comercializadas: 5) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Heparina (traducción no oficial): «La heparina interactúa con la proteína plasmática de origen natural antitrombina III e induce un cambio conformacional que potencia notablemente la actividad inhibidora de serina proteasas de la antitrombina III, con lo que inhibe los factores de coagulación activados que participan en la secuencia final, en particular Xa y IIa. Pequeñas cantidades de heparina inhiben el factor Xa, y cantidades mayores inhiben la trombina (factor IIa).» Texto original en inglés: "Heparin interacts with the naturally occurring plasma protein, antithrombin III, to induce a conformational change, which markedly enhances the serine protease activity of antithrombin III, thereby inhibiting the activated coagulation factors involved in the closing sequence, particularly Xa and IIa. Small amounts of heparin inhibit Factor Xa, and larger amounts inhibit thrombin (Factor IIa)." ([DailyMed: Heparin Sodium And Dextrose (heparin sodium) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eede8a0c-5ae6-4166-84b3-12081405f08e), versión del 2026-11-24; consultado el 2026-12-21). Según el conocimiento farmacológico general, la heparina potencia la inhibición de la trombina y del factor Xa mediada por la antitrombina.

En la deficiencia de proteína C se reduce la inactivación de los factores Va y VIIIa, lo que genera un estado de hipercoagulabilidad. Mecanísticamente, un anticoagulante como la heparina podría contrarrestar parcialmente este estado. En la práctica clínica, los anticoagulantes se emplean como puente o profilaxis en esta situación, por ejemplo al iniciar warfarina, para evitar la necrosis cutánea inducida por warfarina.

Conviene subrayar que este vínculo se basa en la farmacología general y en la predicción del modelo. No se aportaron ensayos ni literatura que lo respalden, por lo que no puede considerarse evidencia clínica.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 58691 | HEPARINA SODICA ROVI 1000 UI/ml SOLUCIÓN INYECTABLE | SOLUCIÓN INYECTABLE | Laboratorios Farmaceuticos Rovi S.A. | Comercializada |
| 56465 | HEPARINA SODICA SALA 1.000 UI/ml | SOLUCIÓN INYECTABLE | Laboratorio Reig Jofre, S.A. | Comercializada |
| 58678 | MENAVEN 1000 UI/G GEL | GEL | Laboratorios Menarini S.A. | Comercializada |
| 58693 | HEPARINA SODICA ROVI 5000 UI/ml SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Laboratorios Farmaceuticos Rovi S.A. | Comercializada |
| 56029 | HEPARINA SODICA SALA 5000 UI/ml | SOLUCIÓN INYECTABLE | Laboratorio Reig Jofre, S.A. | Comercializada |
| 58679 | MENAVEN 1000 UI/G CREMA | POMADA | Laboratorios Menarini S.A. | Revocada |

Se muestran las 6 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-heparina-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de HEPARINA SODICA SALA 5000 UI/ml (número de registro 56029), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> - Tratamiento y prevención de la enfermedad tromboembólica venosa: trombosis venosa profunda y tromboembolismo pulmonar.
> - Tratamiento de la enfermedad coronaria: angina inestable e infarto agudo de miocardio.

Fuente: [HEPARINA SODICA SALA 5000 UI/ml — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/56029/FT_56029.html), sección 4.1 Indicaciones terapéuticas; número de registro 56029; ficha técnica actualizada: 2026-08-07; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-heparina-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el puntaje del modelo y en un razonamiento farmacológico general, sin ensayos clínicos ni publicaciones que estudien esta enfermedad (nivel de evidencia L5).

**Para avanzar se necesita:**
- Revisión de la literatura sobre el uso de heparina en la deficiencia de proteína C congénita (por ejemplo, profilaxis y puente con anticoagulación oral)
- Datos del mecanismo de acción y de las advertencias y contraindicaciones del prospecto de la AEMPS
- Evaluación de la compatibilidad de la vía de administración (inyectable frente a tópica) con el uso propuesto
- Plan de monitoreo de seguridad, incluido el riesgo de trombocitopenia inducida por heparina

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Heparin Sodium And Dextrose (heparin sodium) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eede8a0c-5ae6-4166-84b3-12081405f08e) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Heparin Sodium And Dextrose (heparin sodium) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eede8a0c-5ae6-4166-84b3-12081405f08e) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de HEPARINA SODICA SALA 5000 UI/ml | Sección con fuente añadida | [HEPARINA SODICA SALA 5000 UI/ml — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/56029/FT_56029.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

