---
layout: default
title: Amiodarone
parent: Solo predicción del modelo (L5)
nav_order: 51
evidence_level: L5
indication_count: 9
monitor_inn: "Amiodarone"
predicted_indications: ["catecholaminergic polymorphic ventricular tachycardia", "incessant infant ventricular tachycardia", "obsolete bundle branch block", "rheumatoid arthritis", "brachydactyly-syndactyly syndrome", "heparin cofactor 2 deficiency", "trichotillomania", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "gout"]
last_modified_at: 2026-12-25
description: "Amiodarone: nueva indicación predicha, Taquicardia ventricular polimórfica catecolaminérgica (catecholaminergic polymorphic ventricular tachycardia) (nivel de evidencia L5)."
---

# Amiodarone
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

## Amiodarone: Taquicardia ventricular polimórfica catecolaminérgica (catecholaminergic polymorphic ventricular tachycardia)
{: .text-alpha }

## Resumen en Una Frase

Amiodarona es un antiarrítmico con múltiples efectos sobre canales iónicos, comercializado en España en comprimidos y solución inyectable.
El modelo TxGNN predice que podría ser útil para la **taquicardia ventricular polimórfica catecolaminérgica (catecholaminergic polymorphic ventricular tachycardia)**, pero actualmente solo hay **0 ensayos clínicos** y **9 publicaciones** relacionadas (revisiones, cohortes descriptivas y casos clínicos), sin estudios que evalúen la eficacia del fármaco en esta enfermedad.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Taquicardia ventricular polimórfica catecolaminérgica (catecholaminergic polymorphic ventricular tachycardia) |
| Puntaje de Predicción TxGNN | 0.9978 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 3 de 4; revocadas o suspendidas: 1) |
| Número de Autorizaciones | 4 (comercializadas: 3) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Amiodarone (traducción no oficial): «La amiodarona se considera un fármaco antiarrítmico de clase III, pero posee características electrofisiológicas de las cuatro clases de Vaughan Williams. Al igual que los fármacos de clase I, la amiodarona bloquea los canales de sodio a frecuencias de estimulación rápidas y, al igual que los fármacos de clase II, la amiodarona ejerce una acción antisimpática no competitiva.» Texto original en inglés: "Amiodarone is considered a class III antiarrhythmic drug, but it possesses electrophysiologic characteristics of all four Vaughan Williams classes. Like class I drugs, amiodarone blocks sodium channels at rapid pacing frequencies, and like class II drugs, amiodarone exerts a noncompetitive antisympathetic action." ([DailyMed: Pacerone (amiodarone hydrochloride) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dcadce9c-d0a0-4235-8ff8-dd93c09e03b3), versión del 2025-11-05; consultado el 2026-11-19). Según la información farmacológica conocida, amiodarona actúa sobre varios canales iónicos (entre ellos el canal de sodio Nav1.5 y canales de potasio) y tiene efectos antiadrenérgicos, lo que explica su uso como antiarrítmico.

La taquicardia ventricular polimórfica catecolaminérgica es una canalopatía hereditaria rara, causada por fuga de calcio (mutaciones en RYR2 o CASQ2) y desencadenada por el estrés adrenérgico. Mecanísticamente, el efecto antiadrenérgico y de bloqueo de canales de amiodarona podría atenuar las arritmias desencadenadas por catecolaminas.

Sin embargo, amiodarona no actúa sobre el manejo defectuoso del calcio que origina la enfermedad. Los tratamientos respaldados por las guías son los betabloqueantes, la flecainida y la denervación simpática, y amiodarona se considera en general poco eficaz en esta enfermedad. La puntuación alta del modelo debe interpretarse con cautela.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Las publicaciones recuperadas describen la enfermedad, pero ninguna evalúa amiodarona como tratamiento de la misma.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [26513538](https://pubmed.ncbi.nlm.nih.gov/26513538/) | 2015 | Revisión | Expert Opin Pharmacother | Avances en el tratamiento farmacológico de las arritmias ventriculares; los antiarrítmicos siguen siendo importantes |
| [35892906](https://pubmed.ncbi.nlm.nih.gov/35892906/) | 2022 | Revisión sistemática | Life (Basel) | Características clínicas, genéticas y evolución arrítmica de pacientes chinos con esta enfermedad |
| [39076628](https://pubmed.ncbi.nlm.nih.gov/39076628/) | 2022 | Cohorte | Rev Cardiovasc Med | Características clínicas, base genética y costes sanitarios en una cohorte retrospectiva |
| [22553997](https://pubmed.ncbi.nlm.nih.gov/22553997/) | 2012 | Caso clínico | Pacing Clin Electrophysiol | Flecainida suprime las tormentas arrítmicas inducidas por el desfibrilador en un paciente con mutación de calsecuestrina-2 |
| [39735866](https://pubmed.ncbi.nlm.nih.gov/39735866/) | 2024 | Caso clínico | Front Cardiovasc Med | Resolución con denervación simpática cardiaca derecha en un adolescente |
| [29668588](https://pubmed.ncbi.nlm.nih.gov/29668588/) | 2018 | Caso clínico | Medicine | Diagnóstico retrasado seis años en un niño con mutación de RYR2 |
| [30116135](https://pubmed.ncbi.nlm.nih.gov/30116135/) | 2018 | Caso clínico | Turk Pediatri Arsivi | Parada cardiaca súbita como forma de presentación en un niño de dos años |
| [37852665](https://pubmed.ncbi.nlm.nih.gov/37852665/) | 2023 | Caso clínico | BMJ Case Rep | Supervivencia de un niño con parada cardiorrespiratoria extrahospitalaria y taquiarritmias recurrentes |
| [22218697](https://pubmed.ncbi.nlm.nih.gov/22218697/) | 2012 | Caso clínico | Anesth Analg | Neonato con síndrome de QT largo y arritmias refractarias tratado, entre otros, con amiodarona (otra enfermedad) |

## Información de Mercado en España

Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla siguiente.

<!-- review:begin es-lic-20261201s-amiodarone-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Se registran 4 autorizaciones, de las cuales 3 están vigentes y 1 está cancelada." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-amiodarone-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 81291 | AMIODARONA AUROVITAS 200 MG COMPRIMIDOS EFG | COMPRIMIDO | Aurovitas Spain, S.A.U. | Comercializada |
| 54723 | TRANGOREX 150 mg / 3 ml SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Sanofi Aventis S.A. | Comercializada |
| 48048 | TRANGOREX 200 mg COMPRIMIDOS | COMPRIMIDO | Sanofi Aventis S.A. | Comercializada |
| 85739 | AMIODARONA ACCORD 30 MG/ML CONCENTRADO PARA SOLUCION INYECTABLE Y PARA PERFUSION | SOLUCIÓN INYECTABLE Y PARA PERFUSIÓN EN JERINGA PRECARGADA | Accord Healthcare S.L.U. | Revocada |

Se muestran las 4 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-amiodarone-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TRANGOREX 150 mg / 3 ml SOLUCION INYECTABLE (número de registro 54723), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento de las arritmias graves citadas a continuación, cuando no respondan a otros antiarrítmicos o cuando los fármacos alternativos no se toleren:
> - Taquiarritmias asociadas con el síndrome de Wolff-Parkinson-White.
> - Prevención de la recidiva de la fibrilación y "flutter" auricular.
> - Todos los tipos de taquiarritmias de naturaleza paroxística incluyendo: taquicardias supraventricular, nodal y ventricular, fibrilación ventricular.

Fuente: [TRANGOREX 150 mg / 3 ml SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/54723/FT_54723.html), sección 4.1 Indicaciones terapéuticas; número de registro 54723; ficha técnica actualizada: 2024-11-06; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-amiodarone-1 -->

## Consideraciones de Seguridad

- **Interacciones farmacológicas / farmacología**: en los datos compilados figuran interacciones farmacológicas con el receptor muscarínico M5, el canal de potasio Kv1.7 y el canal de sodio Nav1.5.

Para advertencias y contraindicaciones del prospecto, consultar el prospecto del producto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No hay ensayos clínicos ni estudios que evalúen amiodarona en esta enfermedad; la literatura es solo descriptiva y el fundamento mecanístico es débil, ya que el fármaco no actúa sobre el defecto de calcio que origina la enfermedad. Existen alternativas con respaldo de guías (betabloqueantes, flecainida, denervación simpática).

**Para avanzar se necesita:**
- Estudios preclínicos o clínicos que evalúen directamente amiodarona en esta enfermedad
- Datos detallados del mecanismo de acción
- Advertencias y contraindicaciones del prospecto de la AEMPS
- Comparación frente a los tratamientos de referencia

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Pacerone (amiodarone hydrochloride) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dcadce9c-d0a0-4235-8ff8-dd93c09e03b3) |
| 2026-12-01 | «4; 3 vigentes, 1 cancelada» → remite al Resumen y la tabla | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TRANGOREX 150 mg / 3 ml SOLUCION INYECTABLE | Sección con fuente añadida | [TRANGOREX 150 mg / 3 ml SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/54723/FT_54723.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

