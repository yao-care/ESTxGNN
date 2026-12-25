---
layout: default
title: Volanesorsen
parent: Solo predicción del modelo (L5)
nav_order: 857
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Volanesorsen: nueva indicación predicha, Anemia megaloblástica (nivel de evidencia L5). Indicación original: No disponible en los datos de la licencia AEMPS (el texto de indicaci…"
monitor_inn: "VOLANESORSEN"
predicted_indications: ["megaloblastic anemia (disease)", "sclerosing cholangitis", "sickle cell disease and related diseases", "sickle cell-hemoglobin d disease syndrome", "sickle cell-beta-thalassemia disease syndrome", "sickle cell-hemoglobin c disease syndrome", "hereditary persistence of fetal hemoglobin-sickle cell disease syndrome", "sickle cell-hemoglobin E disease syndrome", "meningococcal infection", "paroxysmal nocturnal hemoglobinuria"]
drugbank_id: DB15067
---

# Volanesorsen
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

## Volanesorsen: De Hipertrigliceridemia (indicación no registrada en los datos) a Anemia Megaloblástica
{: .text-alpha }

## Resumen en Una Frase

Volanesorsen es un oligonucleótido antisentido dirigido al ARNm de APOC3, que reduce los triglicéridos. Los datos compilados para este informe no incluyen el texto de su indicación aprobada en España.
El modelo TxGNN predice que podría ser efectivo para **anemia megaloblástica**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección: la predicción es únicamente computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los datos de la licencia AEMPS (el texto de indicación está vacío) |
| Nueva Indicación Predicha | Anemia megaloblástica |
| Puntaje de Predicción TxGNN | 1,0000 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Volanesorsen es (traducción no oficial): «Inhibidor antisentido de la región 3'UTR del ARNm de la apolipoproteína C-III». Texto original en inglés: "Apolipoprotein C-III mRNA 3'UTR antisense inhibitor" ([ChEMBL CHEMBL3544989 (volanesorsen sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3544989), CC BY-SA 3.0; consultado el 2026-12-01). Según la información conocida, volanesorsen es un oligonucleótido antisentido que se une al ARNm de APOC3 y reduce la producción de apolipoproteína C-III, lo que disminuye los triglicéridos plasmáticos.

La anemia megaloblástica surge por deficiencia de vitamina B12 o folato, que altera la síntesis de ADN en las células hematopoyéticas. No se identifica un vínculo mecanístico entre la inhibición de APOC3 y esta enfermedad. El puntaje TxGNN muy alto (0,99997) refleja una predicción del modelo TxGNN (aprendizaje profundo), no evidencia independiente.

Por ello, la plausibilidad biológica es baja con los datos disponibles, y cualquier conexión (por ejemplo, vías lipídicas o inflamatorias) sería hipotética.

**Otras predicciones del modelo (todas L5, sin ensayos ni literatura):** colangitis esclerosante (99,993%), enfermedad de células falciformes y sus subtipos (≈99,992%), infección meningocócica (99,988%) y hemoglobinuria paroxística nocturna (99,988%). Los subtipos de células falciformes probablemente reflejan un agrupamiento en la ontología y no evidencia independiente.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1191360 | WAYLIVRA 285 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Akcea Therapeutics Ireland Limited | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-volanesorsen-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de WAYLIVRA 285 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA (número de registro 1191360), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Waylivra está indicado como complemento a la dieta en pacientes adultos con síndrome de
> quilomicronemia familiar (SQF) confirmado genéticamente y con riesgo alto de pancreatitis, en
> quienes la respuesta a la dieta y al tratamiento de reducción de triglicéridos no ha sido suficiente.

Fuente: [WAYLIVRA 285 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1191360/FT_1191360.html), sección 4.1 Indicaciones terapéuticas; número de registro 1191360; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-volanesorsen-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones (según grafo de conocimiento, no según prospecto):** el grafo de conocimiento asocia el fármaco con contraindicación en **trombocitopenia**. Esto debe verificarse con el prospecto oficial.

Para el resto de la información de seguridad (advertencias, interacciones), consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo (nivel L5), sin ensayos clínicos ni literatura, y sin vínculo mecanístico plausible entre la inhibición de APOC3 y la anemia megaloblástica. Además, el grafo de conocimiento señala trombocitopenia como contraindicación, lo que añade preocupación en enfermedades hematológicas.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de AEMPS (advertencias y contraindicaciones), requisito bloqueante para cualquier evaluación de seguridad.
- Completar los datos del mecanismo de acción desde DrugBank.
- Confirmar la indicación aprobada en España.
- Realizar una búsqueda sistemática de literatura y ensayos que justifique un vínculo biológico.
- Evaluar el riesgo de trombocitopenia en la población objetivo.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL3544989 (volanesorsen sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3544989) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de WAYLIVRA 285 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA | Sección con fuente añadida | [WAYLIVRA 285 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1191360/FT_1191360.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

