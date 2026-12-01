---
layout: default
title: Bacitracin
parent: Solo predicción del modelo (L5)
nav_order: 86
evidence_level: L5
indication_count: 10
monitor_inn: "bacitracin"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "exposure keratitis", "non-human animal disease", "otitis externa", "postinfectious vasculitis", "post-bacterial disorder", "infective urethral stricture", "post-infectious syndrome", "infection-related hemolytic uremic syndrome", "Chagas cardiomyopathy"]
last_modified_at: 2026-11-24
description: "Bacitracin: nueva indicación predicha, queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 3 (comercializadas: 2)"
---

# Bacitracin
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

## Bacitracina: antibiótico polipeptídico tópico → queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis)
{: .text-alpha }

## Resumen en Una Frase

Bacitracina es un antibiótico polipeptídico que inhibe la síntesis de la pared celular bacteriana; en los datos de CIMA (AEMPS) consta en pomadas y en comprimidos para chupar.
El modelo TxGNN predice que podría ser efectivo para **queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis)**,
pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden directamente esta predicción.

<!-- review:begin es-lic-20261201s-bacitracin-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Bacitracina es un antibiótico polipeptídico que inhibe la síntesis de la pared celular bacteriana y se comercializa en España en pomadas y comprimidos para chupar." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-bacitracin-1 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis) |
| Puntaje de Predicción TxGNN | 0.9999 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 3; revocadas o suspendidas: 1) |
| Número de Autorizaciones | 3 (comercializadas: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Bacitracin es (traducción no oficial): «Inhibidor del pirofosfato de C55-isoprenilo». Texto original en inglés: "C55-isoprenyl pyrophosphate inhibitor" ([ChEMBL CHEMBL1200558 (bacitracin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200558), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, la bacitracina es un antibiótico antibacteriano de uso tópico, activo sobre todo frente a bacterias Gram-positivas.

La queratoconjuntivitis epitelial punteada es una afección de la superficie ocular cercana a las enfermedades oculares inflamatorias o infecciosas en las que se usa la bacitracina. Esa cercanía clínica explica en parte la puntuación alta del modelo.

Sin embargo, esta afección suele tener origen viral o no infeccioso, en cuyo caso un antibacteriano tendría un efecto limitado. No hay ensayos ni publicaciones que estudien esta enfermedad, así que el respaldo se basa solo en la predicción del modelo.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 45656 | POMADA ANTIBIOTICA LIADE | POMADA | Laboratorio Farmaceutico S.I.T. - Specialita' Igienico Tera… | Comercializada |
| 25490 | DERMO-HUBBER 10 MG/G + 3,5 MG/G + 600 UI/G POMADA | POMADA | Teofarma S.R.L. | Comercializada |
| 39071 | PHONAL COMPRIMIDOS PARA CHUPAR | COMPRIMIDO PARA CHUPAR | Laboratorio Reig Jofre, S.A. | Revocada |

Se muestran las 3 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 84 interacciones en total. Entre las de nivel mayor figuran kanamicina, neomicina, estreptomicina, deferasirox, diatrizoato, iodipamida, iodixanol e iohexol. Entre las de nivel moderado figuran mesalazina, balsalazida, exenatida, olsalazina, sulfasalazina, vancomicina y ácido picosulfúrico.

Para el resto de la información de seguridad (advertencias y contraindicaciones), consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción no cuenta con ensayos clínicos ni literatura que estudien esta enfermedad (nivel de evidencia L5). Además, el origen frecuentemente viral o no infeccioso de la afección limita el papel de un antibacteriano.

**Para avanzar se necesita:**
- Datos del mecanismo de acción de la bacitracina
- Estudios o series de casos en queratoconjuntivitis epitelial punteada que muestren algún beneficio
- Texto de advertencias y contraindicaciones del prospecto de la AEMPS para el cribado de seguridad
- Confirmación de la compatibilidad de la vía de administración oftálmica con los productos autorizados

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL1200558 (bacitracin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200558) |
| 2026-12-01 | «se comercializa en pomadas y comprimidos» → consta en CIMA | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

