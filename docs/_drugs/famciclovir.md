---
layout: default
title: Famciclovir
parent: Solo predicción del modelo (L5)
nav_order: 324
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "FAMCICLOVIR"
predicted_indications: ["post-infectious neuralgia", "sequela of COVID-19", "hepatitis C induced liver cirrhosis", "malignant pleural mesothelioma", "AIDS-related disorder", "malignant epithelioid mesothelioma", "chickenpox", "sarcomatoid mesothelioma", "malignant visceral pleura tumor"]
description: "Famciclovir: nueva indicación predicha, Neuralgia postinfecciosa (post-infectious neuralgia) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 13 (comercializadas: 9)"
---

# Famciclovir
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

## Famciclovir: Neuralgia postinfecciosa (post-infectious neuralgia)
{: .text-alpha }

## Resumen en Una Frase

Famciclovir es un antiviral oral (profármaco del penciclovir), originalmente utilizado para el tratamiento del herpes zóster.
El modelo TxGNN predice que podría ser efectivo para **neuralgia postinfecciosa (postherpética)**, pero actualmente solo hay **1 ensayo clínico** relacionado, que no evalúa famciclovir, y **ninguna publicación** que respalde directamente esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Neuralgia postinfecciosa (post-infectious neuralgia) |
| Puntaje de Predicción TxGNN | 0.9975 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 9 de 13; revocadas o suspendidas: 4) |
| Número de Autorizaciones | 13 (comercializadas: 9) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Famciclovir (traducción no oficial): «El famciclovir es un profármaco de administración oral del agente antiviral contra los alfaherpesvirus penciclovir.» Texto original en inglés: "Famciclovir is an orally administered prodrug of the anti-alpha herpes viral agent penciclovir." ([DailyMed: famciclovir prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2c44b8d2-3b70-4e8b-af03-2e917178f761), versión del 2026-11-13; consultado el 2026-11-19). Según la información conocida, famciclovir es un profármaco del penciclovir, que en su forma trifosfato inhibe la ADN polimerasa del virus varicela-zóster (VZV). Esta es la base de su eficacia en el herpes zóster.

La neuralgia postherpética es la complicación más frecuente del herpes zóster y persiste más de 90 días tras resolverse el episodio agudo. Mecanísticamente, el tratamiento antiviral temprano podría reducir la gravedad del episodio agudo y, posiblemente, el riesgo de neuralgia posterior.

Sin embargo, el único ensayo vinculado (NCT03120962) evalúa oxicodona para prevenir la neuralgia postherpética, no famciclovir, por lo que no aporta evidencia directa sobre este fármaco. La predicción se apoya sobre todo en la relación biológica entre ambas enfermedades.

<!-- review:begin es-lic-20261105-famciclovir-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Se muestran 5 de las 13 autorizaciones vigentes (todas de medicamentos con un único principio activo; ninguna cancelada)." Eliminado: afirmaba que el medicamento no está autorizado o comercializado en España, o que sus autorizaciones están revocadas o suspendidas, lo que no coincide con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-famciclovir-1 -->

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT03120962](https://clinicaltrials.gov/study/NCT03120962) | No aplica | Desconocido | 140 | Uso temprano de oxicodona en la fase aguda del herpes zóster para prevenir la neuralgia postherpética. Famciclovir no es la intervención evaluada; solo relevancia contextual |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 61597 | FAMVIR 125 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Phoenix Labs Unlimited Company | Comercializada |
| 71964 | FAMCICLOVIR NORMON 250 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Normon S.A. | Comercializada |
| 65027 | FAMVIR 500 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Phoenix Labs Unlimited Company | Comercializada |
| 72011 | FAMCICLOVIR PENSA 250 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Towa Pharmaceutical S.A. | Comercializada |
| 72009 | FAMCICLOVIR PENSA 500 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Towa Pharmaceutical S.A. | Comercializada |
| 69341 | FAMCICLOVIR TEVA 250 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Teva Pharma S.L.U. | Comercializada |
| 60609 | FAMVIR 250 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Phoenix Labs Unlimited Company | Comercializada |
| 72012 | FAMCICLOVIR PENSA 125 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Towa Pharmaceutical S.A. | Comercializada |
| 71960 | FAMCICLOVIR NORMON 125 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Normon S.A. | Comercializada |
| 76997 | FAMCICLOVIR TECNIGEN 500 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Tecnimede España Industria Farmaceutica S.A. | Revocada |

Se muestran 10 de 13 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-famciclovir-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de FAMCICLOVIR TEVA 250 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG (número de registro 69341), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Infecciones por el virus de la varicela-zoster (VVZ) – herpes zoster
> Famciclovir está indicado para
> - el tratamiento de herpes zoster y zoster oftálmico en adultos inmunocompetentes (ver sección4.4.)

Fuente: [FAMCICLOVIR TEVA 250 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/69341/FT_69341.html), sección 4.1 Indicaciones terapéuticas; número de registro 69341; ficha técnica actualizada: 2026-09-28; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-famciclovir-1 -->

## Consideraciones de Seguridad

- **Enfermedades asociadas a contraindicación en el grafo de conocimiento**: enfermedad renal y piouréter (no proviene del texto del prospecto, debe confirmarse con la ficha técnica).
- **Interacciones Farmacológicas**: se identificaron 84 posibles interacciones, todas con nivel de gravedad desconocido. Entre las principales figuran calcitriol, doxiciclina, clotrimazol, pantoprazol, glimepirida, morfina, metformina, omeprazol, palonosetrón, rosiglitazona, lansoprazol y vancomicina.

Consultar el prospecto para el resto de la información de seguridad (advertencias y contraindicaciones).

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción tiene un puntaje alto en TxGNN, pero la evidencia es de nivel L4: el único ensayo relacionado no evalúa famciclovir y no hay literatura de apoyo. Además, no se dispone del texto de seguridad del prospecto.

**Para avanzar se necesita:**
- Obtener y revisar las advertencias y contraindicaciones de la ficha técnica de la AEMPS
- Completar los datos del mecanismo de acción
- Buscar y evaluar estudios que analicen específicamente famciclovir (o antivirales análogos) en la prevención o el tratamiento de la neuralgia postherpética
- Valorar la seguridad en poblaciones con insuficiencia renal, dada la señal del modelo TxGNN (aprendizaje profundo), que puede reflejar similitudes aprendidas entre enfermedades relacionadas, no evidencia biológica

---

### Nota Complementaria: Otras Indicaciones Predichas

Entre las demás predicciones, solo **varicela** alcanza el nivel L1 (decisión: Proceed with Guardrails), con puntaje TxGNN de 0.9911. Se respalda en dos ensayos de Fase 3 completados:

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00098046](https://clinicaltrials.gov/study/NCT00098046) | Fase 3 | Completado | 76 | Farmacocinética y seguridad de una formulación pediátrica oral de famciclovir en niños de 1 a 12 años con infección por VZV |
| [NCT01327144](https://clinicaltrials.gov/study/NCT01327144) | Fase 3 | Completado | 177 | Famciclovir 500 mg frente a aciclovir en herpes zóster: eficacia y seguridad |

Estos estudios son de zóster o de farmacocinética/seguridad, no ensayos de eficacia en varicela primaria, y el tratamiento estándar (aciclovir/valaciclovir) debe tenerse en cuenta. El resto de las predicciones (COVID-19 persistente, cirrosis por hepatitis C, mesoteliomas y tumor pleural visceral) carecen de fundamento mecanístico o evidencia, y se mantienen en Hold. La predicción de trastorno relacionado con el SIDA queda como pregunta de investigación, con apoyo indirecto limitado.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "Se muestran 5 de las 13 autorizaciones vigentes (todas de medicamentos con un único principio activo; ninguna cancelada)" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: famciclovir prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2c44b8d2-3b70-4e8b-af03-2e917178f761) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de FAMCICLOVIR TEVA 250 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | Sección con fuente añadida | [FAMCICLOVIR TEVA 250 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/69341/FT_69341.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

