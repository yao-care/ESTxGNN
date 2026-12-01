---
layout: default
title: Framycetin
parent: Solo predicción del modelo (L5)
nav_order: 362
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
description: "Framycetin: nueva indicación predicha, Colangitis esclerosante (nivel de evidencia L5). Indicación original: No disponible en los datos compilados (las autorizaciones no incluyen…"
monitor_inn: "framycetin"
predicted_indications: ["sclerosing cholangitis", "urinary tract infection (disease)", "congenital prothrombin deficiency", "Ureaplasma urethritis", "gonococcal urethritis", "uterine inflammatory disease", "xanthogranulomatous pyelonephritis"]
---

# Framycetin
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

## Framicetina: De Indicación Original No Especificada a Colangitis Esclerosante
{: .text-alpha }

## Resumen en Una Frase

Framicetina (framycetin, neomicina B) es un antibiótico aminoglucósido de absorción sistémica muy baja, que consta en los datos de CIMA (AEMPS) en formulaciones tópicas y óticas; los datos de AEMPS compilados no incluyen el texto de su indicación aprobada.
El modelo TxGNN predice que podría ser efectivo para **colangitis esclerosante**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección.
La predicción se basa únicamente en el modelo (nivel de evidencia L5).

<!-- review:begin es-lic-20261201s-framycetin-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Framicetina (framycetin, neomicina B) es un antibiótico aminoglucósido de absorción sistémica muy baja, comercializado en España en formulaciones tópicas y óticas;" Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-framycetin-1 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los datos compilados (las autorizaciones no incluyen texto de indicación) |
| Nueva Indicación Predicha | Colangitis esclerosante |
| Puntaje de Predicción TxGNN | 0,9966 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 3; revocadas o suspendidas: 1) |
| Número de Autorizaciones | 3 (comercializadas: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Los datos de mecanismo de acción (MOA) no están disponibles en la información compilada. Según la información conocida, la framicetina es un aminoglucósido (neomicina B) con actividad antibacteriana de amplio espectro, especialmente frente a bacterias Gram negativas. Su absorción sistémica es muy escasa, por lo que se utiliza sobre todo por vía tópica (piel, ojo, oído, nariz).

En la colangitis esclerosante primaria se ha explorado la hipótesis del eje intestino-hígado, con antibióticos dirigidos al intestino (por ejemplo, vancomicina oral). Por analogía, un aminoglucósido de acción local en el intestino podría tener cierto interés teórico. Sin embargo, no existe evidencia directa con framicetina y la relación mecanística no puede verificarse.

Cabe señalar que el puntaje elevado de TxGNN (0,9966) es solo una predicción del modelo y no sustituye a la evidencia clínica. Además, las formulaciones que constan en los datos de CIMA (AEMPS) (crema, pomada y gotas óticas) no son compatibles de forma evidente con una indicación hepatobiliar; la compatibilidad de vías de administración está pendiente de evaluación.

<!-- review:begin es-lic-20261201s-framycetin-2 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Además, las formulaciones comercializadas en España (crema, pomada y gotas óticas) no son compatibles de forma evidente con una indicación hepatobiliar;" Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-framycetin-2 -->

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 49840 | ABICREM 0,25 MG/G +5 MG/G CREMA | CREMA | Galenicum Derma S.L.U. | Comercializada |
| 42725 | ALDODERMA 1 MG/G+ 3,5 MG/G POMADA | POMADA | Laboratorio Aldo Union S.L. | Comercializada |
| 55286 | OTOMIDRIN 8 MG/ML + 0,25 MG/ML + 20 MG/ML GOTAS ÓTICAS EN SUSPENSIÓN | GOTAS ÓTICAS EN SUSPENSIÓN | Laboratorio De Aplicaciones Farmacodinamicas S.A. | Revocada |

Se muestran las 3 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad. No se encontraron interacciones farmacológicas registradas en los datos compilados. Como aspecto general de la clase, el uso sistémico de aminoglucósidos se asocia a nefrotoxicidad y ototoxicidad, lo que limita su aplicabilidad sistémica.

## Otras Predicciones del Modelo (Contexto)

| Rango | Indicación Predicha | Puntaje TxGNN | Valoración |
|------|------|------|------|
| 2 | Infección del tracto urinario | 0,9942 | Biológicamente plausible por la clase, pero sin evidencia aportada; existen aminoglucósidos mejor respaldados (gentamicina, amikacina) |
| 3 | Deficiencia congénita de protrombina | 0,9941 | Sin vínculo mecanístico plausible; probable falso positivo |
| 4 | Uretritis por Ureaplasma | 0,9928 | Débilmente plausible; habitualmente se tratan con tetraciclinas o macrólidos |
| 5 | Uretritis gonocócica | 0,9928 | Justificación a nivel de clase; las guías actuales prefieren otros agentes por resistencias |
| 6 | Enfermedad inflamatoria uterina | 0,9918 | Justificación a nivel de clase; limitada por la baja disponibilidad sistémica |
| 7 | Pielonefritis xantogranulomatosa | 0,9918 | Manejo principalmente quirúrgico; preocupación por nefrotoxicidad |

Todas ellas son de nivel L5 y sin ensayos clínicos ni literatura aportada.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para colangitis esclerosante se apoya solo en el modelo (L5), sin ensayos ni publicaciones, sin datos de mecanismo de acción y con formulaciones comercializadas de uso tópico/ótico poco compatibles con la indicación propuesta.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de AEMPS (advertencias y contraindicaciones), indispensable para cualquier evaluación de seguridad.
- Completar los datos de mecanismo de acción (por ejemplo, mediante DrugBank).
- Confirmar la indicación original aprobada de cada autorización.
- Realizar una revisión sistemática de la literatura sobre aminoglucósidos orales en colangitis esclerosante.
- Evaluar la compatibilidad de la vía de administración y la viabilidad de una formulación oral/intestinal.
- Valorar si alguna de las otras indicaciones predichas (por ejemplo, infecciones por Gram negativos) ofrece una vía más realista.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | «comercializado en tópicas y óticas» → consta en CIMA | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-01 | «formulaciones comercializadas» → que constan en CIMA | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

