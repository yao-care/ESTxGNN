---
layout: default
title: Tipranavir
parent: Solo predicción del modelo (L5)
nav_order: 798
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
monitor_inn: "TIPRANAVIR"
predicted_indications: ["simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "obsolete familial combined hyperlipidemia", "fibroma of prostate", "Brenner tumor", "benign reproductive system neoplasm", "benign prostate phyllodes tumor"]
description: "Tipranavir: nueva indicación predicha, Simian immunodeficiency virus infection (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 2 (comercializadas: 0; autorizadas no comercializadas: 1)"
---

# Tipranavir
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **8** 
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

## Tipranavir: Simian immunodeficiency virus infection
{: .text-alpha }

## Resumen en Una Frase

Tipranavir es un inhibidor de la proteasa del VIH-1 no peptídico, utilizado originalmente para el tratamiento de la infección por VIH y el SIDA.
El modelo TxGNN predice que podría ser efectivo para la **infección por el virus de la inmunodeficiencia de los simios (SIV)**, pero **no hay ensayos clínicos ni publicaciones** que respalden esta predicción; se trata de una predicción puramente computacional sobre un modelo animal, sin relevancia clínica humana directa.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Simian immunodeficiency virus infection |
| Puntaje de Predicción TxGNN | 0.9999 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Autorizado pero no comercializado (registros: 2) |
| Número de Autorizaciones | 2 (comercializadas: 0) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Tipranavir es (traducción no oficial): «Inhibidor de la proteasa del virus de la inmunodeficiencia humana de tipo 1». Texto original en inglés: "Human immunodeficiency virus type 1 protease inhibitor" ([ChEMBL CHEMBL222559 (tipranavir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL222559), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, tipranavir es un inhibidor no peptídico de la proteasa del VIH-1, enzima necesaria para la maduración de las partículas virales. Su eficacia en la infección por VIH resistente a otros tratamientos es conocida.

El SIV es un lentivirus muy cercano al VIH y posee una proteasa homóloga, por lo que existe un fundamento mecanístico plausible. Sin embargo, es un virus de modelos animales y no una indicación clínica humana. El puntaje elevado probablemente refleja la proximidad en la red de conocimiento con la indicación de VIH ya aprobada, más que una oportunidad real de reposicionamiento.

Otras predicciones del modelo (p. ej., síndrome de inmunodeficiencia adquirida felina, el complejo relacionado con el SIDA o el VIH congénito) son variantes de la misma indicación o condiciones veterinarias. Las predicciones en neoplasias benignas y trastornos del neurodesarrollo no tienen vínculo mecanístico identificable y parecen artefactos del modelo TxGNN (aprendizaje profundo).

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

<!-- review:begin es-lic-20261105-tipranavir-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Ambas autorizaciones están vigentes y corresponden a Boehringer Ingelheim International GmbH." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-tipranavir-1 -->

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 05315001 | APTIVUS 250 MG CAPSULAS BLANDAS | CÁPSULA BLANDA | Boehringer Ingelheim International Gmbh | Autorizada, no comercializada |
| 05315002 | APTIVUS 100 MG/ML SOLUCION ORAL | SOLUCIÓN ORAL | Boehringer Ingelheim International Gmbh | Revocada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-tipranavir-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de APTIVUS 250 MG CAPSULAS BLANDAS (número de registro 05315001), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Aptivus, coadministrado con dosis bajas de ritonavir, está indicado para el tratamiento antirretroviral combinado de la infección por VIH-1 en adultos y adolescentes de 12 años en adelante con una superficie corporal (SC) ≥1,3 m2 o un peso ≥36 kg y con virus resistente a múltiples inhibidores de la proteasa ampliamente pretratados. Aptivus sólo debe utilizarse como parte de una pauta activa de combinación de antirretrovirales en pacientes sin otras opciones terapéuticas.

Fuente: [APTIVUS 250 MG CAPSULAS BLANDAS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/05315001/FT_05315001.html), sección 4.1 Indicaciones terapéuticas; número de registro 05315001; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-tipranavir-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones y enfermedades de riesgo (según el grafo de conocimiento, no del prospecto)**: enfermedad y fallo hepático, enfermedad de la vesícula biliar, hiperglucemia, diabetes mellitus, cetoacidosis diabética, infección crónica por virus de la hepatitis B y C, trastornos de la coagulación, hemofilia, hipertrigliceridemia, hiperbilirrubinemia (incluido el síndrome de Gilbert), lesiones/traumatismos, neoplasias cerebrales y hemorragia intracraneal.
- **Interacciones farmacológicas**: se identificaron 100 interacciones; las principales mostradas son:
  - **Mayores**: ácido acetilsalicílico y eluxadolina.
  - **Moderadas**: antidiabéticos (acarbosa, albiglutida, alogliptina, metformina, pioglitazona, canagliflozina, clorpropamida, dapagliflozina, dulaglutida, empagliflozina, linagliptina), loperamida, dexametasona, ácido cólico, claritromicina, óxido de magnesio, eliglustat y metronidazol tópico.
- **Nota contextual**: las predicciones del modelo señalan que tipranavir conlleva advertencias de hepatotoxicidad y hemorragia intracraneal, y que los inhibidores de la proteasa elevan triglicéridos y colesterol. Esto debe confirmarse con el prospecto, ya que las advertencias oficiales no estaban disponibles en los datos compilados.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el modelo (nivel L5), sin ensayos ni literatura, y el SIV es un virus de modelos animales sin aplicación clínica humana. Además, el perfil de seguridad de tipranavir es exigente (hepatotoxicidad, hemorragia intracraneal, múltiples interacciones), por lo que no hay base para avanzar.

**Para avanzar se necesita:**
- Descargar y analizar el prospecto de la AEMPS para obtener advertencias y contraindicaciones oficiales (brecha bloqueante).
- Obtener datos del mecanismo de acción desde DrugBank.
- Definir si existe un interés real en una indicación humana distinta de las ya cubiertas por la indicación de VIH; de lo contrario, descartar las predicciones veterinarias y de modelos animales.
- Reunir estudios preclínicos (actividad frente a la proteasa de SIV) antes de reconsiderar la evaluación.
- Reevaluar las demás predicciones (neoplasias benignas, trastorno del neurodesarrollo) solo si aparece evidencia mecanística independiente.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "Ambas autorizaciones están vigentes y corresponden a Boehringer Ingelheim International GmbH" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL222559 (tipranavir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL222559) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de APTIVUS 250 MG CAPSULAS BLANDAS | Sección con fuente añadida | [APTIVUS 250 MG CAPSULAS BLANDAS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/05315001/FT_05315001.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

