---
layout: default
title: Benralizumab
parent: Solo predicción del modelo (L5)
nav_order: 95
evidence_level: L5
indication_count: 5
monitor_inn: "BENRALIZUMAB"
predicted_indications: ["thrombocytopenia due to immune destruction", "dermatitis", "acne keloid", "neonatal dermatomyositis", "amyopathic dermatomyositis"]
last_modified_at: 2026-12-25
description: "Benralizumab: nueva indicación predicha, trombocitopenia por destrucción inmune (thrombocytopenia due to immune destruction) (nivel de evidencia L5). Indicación original: No consta en los datos local…"
---

# Benralizumab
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

## Benralizumab: anticuerpo monoclonal anti-IL-5Rα → trombocitopenia por destrucción inmune (thrombocytopenia due to immune destruction)
{: .text-alpha }

## Resumen en Una Frase

Benralizumab es un anticuerpo monoclonal dirigido contra el receptor alfa de la interleucina 5 (IL-5Rα), que reduce los eosinófilos y basófilos.
El modelo TxGNN predice que podría ser efectivo para **trombocitopenia por destrucción inmune (thrombocytopenia due to immune destruction)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | trombocitopenia por destrucción inmune (thrombocytopenia due to immune destruction) |
| Puntaje de Predicción TxGNN | 0,9934 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 2) |
| Número de Autorizaciones | 2 (comercializadas: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Benralizumab se une al receptor IL-5Rα y depleciona eosinófilos y basófilos mediante citotoxicidad celular dependiente de anticuerpos. Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Benralizumab (traducción no oficial): «El benralizumab es un anticuerpo monoclonal (IgG1, kappa) humanizado y afucosilado que se une directamente a la subunidad alfa del receptor de la interleucina-5 humana (IL-5Rα) con una constante de disociación de 11 pM. El receptor de la IL-5 se expresa en la superficie de los eosinófilos y los basófilos.» Texto original en inglés: "Benralizumab is a humanized afucosylated, monoclonal antibody (IgG1, kappa) that directly binds to the alpha subunit of the human interleukin-5 receptor (IL-5Rα) with a dissociation constant of 11 pM. The IL-5 receptor is expressed on the surface of eosinophils and basophils." ([DailyMed: Fasenra (benralizumab) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=da6aca1a-19ed-44a4-abb7-696c7d58b784), versión del 2026-05-13; consultado el 2026-11-19).

Los datos compilados no establecen un vínculo entre este mecanismo y la trombocitopenia inmune. La trombocitopenia por destrucción inmune se debe principalmente a la destrucción de plaquetas mediada por autoanticuerpos, un proceso que no depende claramente de los eosinófilos. Cualquier justificación mecanística sería, por tanto, especulativa.

El puntaje alto (0,9934) es solo una predicción computacional y no sustituye a la evidencia clínica.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1171252002 | FASENRA 30 MG SOLUCION INYECTABLE EN PLUMA PRECARGADA | SOLUCIÓN INYECTABLE EN PLUMA PRECARGADA | Astrazeneca Ab | Comercializada |
| 1171252001 | FASENRA 30 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Astrazeneca Ab | Comercializada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-benralizumab-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de FASENRA 30 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA (número de registro 1171252001), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Asma
> Fasenra está indicado como tratamiento de mantenimiento adicional en pacientes adultos con asma grave eosinofílica no controlada a pesar de la administración de corticosteroides inhalados en dosis altas y agonistas β de acción prolongada (ver sección 5.1).

Fuente: [FASENRA 30 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1171252001/FT_1171252001.html), sección 4.1 Indicaciones terapéuticas; número de registro 1171252001; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-benralizumab-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el puntaje del modelo, sin ensayos clínicos ni literatura que estudien esta enfermedad, y no hay un vínculo mecanístico establecido entre la depleción de eosinófilos y la trombocitopenia inmune.

**Para avanzar se necesita:**
- Evidencia preclínica o clínica que relacione la vía IL-5/eosinófilos con la trombocitopenia inmune
- Datos detallados del mecanismo de acción
- Información de seguridad del prospecto (advertencias y contraindicaciones)
- Revisión de la plausibilidad biológica por parte de expertos antes de considerar cualquier estudio

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Fasenra (benralizumab) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=da6aca1a-19ed-44a4-abb7-696c7d58b784) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de FASENRA 30 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA | Sección con fuente añadida | [FASENRA 30 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1171252001/FT_1171252001.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

