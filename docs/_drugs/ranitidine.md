---
layout: default
title: Ranitidine
parent: Solo predicción del modelo (L5)
nav_order: 683
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
monitor_inn: "Ranitidine"
predicted_indications: ["peptic ulcer perforation", "duodenal obstruction", "gastroduodenitis", "Smouldering systemic mastocytosis", "abnormality of glucagon secretion", "lymphoadenopathic mastocytosis with eosinophilia"]
description: "Ranitidine: nueva indicación predicha, Perforación de úlcera péptica (peptic ulcer perforation) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: al menos 20"
---

# Ranitidine
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **6** 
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

## Ranitidine: Perforación de úlcera péptica (peptic ulcer perforation)
{: .text-alpha }

## Resumen en Una Frase

Ranitidina es un antagonista del receptor H2 de histamina que reduce la secreción de ácido gástrico.
El modelo TxGNN predice que podría ser útil en **perforación de úlcera péptica (peptic ulcer perforation)**.
No hay **ningún ensayo clínico** registrado para esta indicación. Hay **20 publicaciones**, todas indirectas, por lo que el nivel de evidencia es **L5**.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Perforación de úlcera péptica (peptic ulcer perforation) |
| Puntaje de Predicción TxGNN | 0.9988 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Las 20 autorizaciones registradas figuran como canceladas; la lista puede ser parcial |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Ranitidine (traducción no oficial): «Los comprimidos de ranitidina son un inhibidor competitivo y reversible de la acción de la histamina en los receptores H 2 de la histamina, incluidos los receptores de las células gástricas. Los comprimidos de ranitidina no reducen el Ca ++ sérico en estados hipercalcémicos.» Texto original en inglés: "Ranitidine Tablets are a competitive, reversible inhibitor of the action of histamine at the histamine H 2 -receptors, including receptors on the gastric cells. Ranitidine Tablets do not lower serum Ca ++ in hypercalcemic states." ([DailyMed: ranitidine prescribing information, Atland Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fcf27c99-8bd4-41fb-bff8-38fed9de76d9), versión del 2026-09-24; consultado el 2026-11-19). Se sabe que la ranitidina bloquea el receptor H2 (gen HRH2) y, con ello, reduce la secreción de ácido gástrico.

La supresión ácida es un complemento habitual en el manejo de la enfermedad ulcerosa péptica, y esa relación explica la asociación que detecta el modelo. Sin embargo, la perforación es una urgencia quirúrgica. Un antagonista H2 no repara la lesión ni sustituye al cierre quirúrgico o al tratamiento de soporte.

La evidencia disponible es indirecta. Son revisiones sobre tratamiento de la úlcera péptica, estudios sobre la erradicación de *Helicobacter pylori* tras el cierre de una úlcera perforada y un ensayo aleatorizado de tratamiento no quirúrgico en el que la ranitidina no se identifica como variable clave. Ningún estudio evalúa la ranitidina como tratamiento de la perforación. Por ello la predicción se mantiene en el nivel L5.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [2927479](https://pubmed.ncbi.nlm.nih.gov/2927479/) | 1989 | ECA | N Engl J Med | Compara el tratamiento no quirúrgico con la cirugía de urgencia en 83 pacientes con sospecha de úlcera péptica perforada. No evalúa la ranitidina como intervención aislada. |
| [7861219](https://pubmed.ncbi.nlm.nih.gov/7861219/) | 1995 | ECA | J Neurosurg | Ranitidina frente a placebo en 101 pacientes neuroquirúrgicos de alto riesgo para prevenir complicaciones gastroduodenales (sangrado o perforación). Es prevención posoperatoria, no tratamiento de la perforación. |
| [11488789](https://pubmed.ncbi.nlm.nih.gov/11488789/) | 2001 | Estudio retrospectivo y prospectivo aleatorizado | Br J Surg | Efecto de erradicar *H. pylori* sobre la recurrencia de la úlcera tras el cierre simple de una úlcera duodenal perforada. |
| [8364140](https://pubmed.ncbi.nlm.nih.gov/8364140/) | 1993 | Revisión | Aliment Pharmacol Ther | Eficacia del tratamiento continuo con antagonistas H2 para reducir la recurrencia de la úlcera péptica. |
| [8103373](https://pubmed.ncbi.nlm.nih.gov/8103373/) | 1993 | Revisión | Aliment Pharmacol Ther | Experiencia de una década con tratamiento continuo con antagonistas H2, que busca prevenir recurrencias y reducir el riesgo de complicaciones como hemorragia y perforación. |
| [1679675](https://pubmed.ncbi.nlm.nih.gov/1679675/) | 1991 | Revisión | Aliment Pharmacol Ther | Recomendaciones terapéuticas para la lesión gastroduodenal inducida por AINE, con perforación entre sus complicaciones. |
| [8346951](https://pubmed.ncbi.nlm.nih.gov/8346951/) | 1993 | Estudio clínico | Arch Dis Child | Efecto de la ranitidina intravenosa sobre el pH gástrico en prematuros que reciben dexametasona, en quienes la perforación gástrica es una complicación posible. |
| [8781800](https://pubmed.ncbi.nlm.nih.gov/8781800/) | 1996 | Reporte de caso | Endoscopy | Penetración de una úlcera gástrica en el corazón, una complicación muy rara. |
| [8165479](https://pubmed.ncbi.nlm.nih.gov/8165479/) | 1994 | Reporte de caso | Surg Endosc | Úlcera marginal gigante tras gastroenterostomía y sus complicaciones. |

## Información de Mercado en España

Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla siguiente. La lista de los datos compilados puede ser parcial. Se muestran las 5 principales.

<!-- review:begin es-lic-20261201s-ranitidine-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Todas las autorizaciones registradas figuran como canceladas." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-ranitidine-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 63445 | RANITIDINA CINFALAB 75 mg COMPRIMIDOS RECUBIERTOS | COMPRIMIDO RECUBIERTO | Laboratorios Cinfa S.A. | Suspendida |
| 69843 | RANITIDINA TEVA 300 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Teva Pharma S.L.U. | Suspendida |
| 60298 | ALQUEN 150 mg COMPRIMIDOS EFERVESCENTES | COMPRIMIDO EFERVESCENTE | Smithkline Beecham Farma S.A. | Revocada |
| 70953 | RANITIDINA ARISTO 300 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Aristo Pharma Iberia S.L. | Revocada |
| 63811 | RANITIDINA DURBAN 300 mg COMPRIMIDOS EFG | COMPRIMIDO RECUBIERTO | Laboratorios Francisco Durban S.A. | Revocada |

Se muestran 5 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-ranitidine-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de RANITIDINA CINFALAB 75 mg COMPRIMIDOS RECUBIERTOS (número de registro 63445), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Alivio y tratamiento sintomático de la acidez y ardor de estómago en adultos y adolescentes mayores de 16 años.

Fuente: [RANITIDINA CINFALAB 75 mg COMPRIMIDOS RECUBIERTOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/63445/FT_63445.html), sección 4.1 Indicaciones terapéuticas; número de registro 63445; ficha técnica actualizada: 2026-03-10; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-ranitidine-1 -->

## Consideraciones de Seguridad

- **Contaminación por NDMA y retirada del mercado**: en abril de 2020 la FDA retiró la autorización de comercialización de todos los productos de ranitidina, al detectarse niveles excesivos de N-nitrosodimetilamina (NDMA), una sustancia hepatotóxica y carcinógena. Otras agencias reguladoras también retiraron sus autorizaciones. Este es el principal obstáculo para cualquier desarrollo clínico nuevo.

Para el resto de la información de seguridad (advertencias, contraindicaciones e interacciones), consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el puntaje del modelo (0.9988) y en literatura indirecta, sin ensayos clínicos, por lo que el nivel de evidencia es L5. La perforación de úlcera péptica es una urgencia quirúrgica en la que la supresión ácida solo sería un complemento. Además, la ranitidina fue retirada o cancelada por la contaminación con NDMA.

<!-- review:begin es-lic-20261201s-ranitidine-2 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Además, la ranitidina fue retirada o cancelada por la contaminación con NDMA y todas las autorizaciones registradas en España figuran como canceladas." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-ranitidine-2 -->

**Para avanzar se necesita:**
- Estudios que evalúen directamente la ranitidina (u otro antagonista H2) como tratamiento complementario en la perforación de úlcera péptica.
- Datos del mecanismo de acción y de advertencias y contraindicaciones del prospecto.
- Evaluar si un antagonista H2 con perfil de calidad sin NDMA, u otras alternativas de supresión ácida como los inhibidores de la bomba de protones, aportaría más valor.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: ranitidine prescribing information, Atland Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fcf27c99-8bd4-41fb-bff8-38fed9de76d9) |
| 2026-12-01 | «todas canceladas» → remite al Resumen y la tabla | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-01 | «todas canceladas en España» → eliminado | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de RANITIDINA CINFALAB 75 mg COMPRIMIDOS RECUBIERTOS | Sección con fuente añadida | [RANITIDINA CINFALAB 75 mg COMPRIMIDOS RECUBIERTOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/63445/FT_63445.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

