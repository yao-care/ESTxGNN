---
layout: default
title: Procyclidine
parent: Solo predicción del modelo (L5)
nav_order: 666
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "procyclidine"
predicted_indications: ["Rasmussen subacute encephalitis", "myelitis", "PLA2G6-associated neurodegeneration", "attention deficit-hyperactivity disorder", "faciodigitogenital syndrome", "transaldolase deficiency", "progressive supranuclear palsy-corticobasal syndrome", "paralysis agitans, juvenile, of Hunt", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "fructose-1,6-bisphosphatase deficiency"]
description: "Procyclidine: nueva indicación predicha, Encefalitis subaguda de Rasmussen (Rasmussen subacute encephalitis) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 1 (comercializadas: 1)"
---

# Procyclidine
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

## Procyclidine: Encefalitis subaguda de Rasmussen (Rasmussen subacute encephalitis)
{: .text-alpha }

## Resumen en Una Frase

Procyclidina (procyclidina) es un anticolinérgico (antagonista muscarínico) que consta en los datos de CIMA (AEMPS) como Kemadren 5 mg comprimidos, utilizado originalmente en la enfermedad de Parkinson y trastornos extrapiramidales afines.
El modelo TxGNN predice que podría ser efectivo para **encefalitis subaguda de Rasmussen**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección.

<!-- review:begin es-lic-20261201s-procyclidine-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Procyclidina (procyclidina) es un anticolinérgico (antagonista muscarínico) comercializado en España como Kemadren 5 mg comprimidos, utilizado originalmente en la enfermedad de Parkinson y trastornos extrapiramidales afines." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-procyclidine-1 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Encefalitis subaguda de Rasmussen (Rasmussen subacute encephalitis) |
| Puntaje de Predicción TxGNN | 0.9974 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Procyclidine es (traducción no oficial): «Antagonista del receptor muscarínico de acetilcolina M1». Texto original en inglés: "Muscarinic acetylcholine receptor M1 antagonist" ([ChEMBL CHEMBL1761 (procyclidine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1761), CC BY-SA 3.0; consultado el 2026-12-01). Según la información conocida, procyclidina es un antagonista de los receptores muscarínicos (anticolinérgico), cuya eficacia sintomática en parkinsonismo y distonías (incluidos distonía focal de la mano y blefaroespasmo) está reconocida.

La encefalitis de Rasmussen es una encefalitis crónica inmunomediada, dirigida por linfocitos T, con crisis focales. No se ha establecido un vínculo claro entre el bloqueo muscarínico y su fisiopatología. El puntaje elevado proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica.

Es una predicción puramente computacional, sin respaldo clínico ni bibliográfico, por lo que debe interpretarse con mucha cautela.

### Otras predicciones del modelo (todas L5, Hold)

| Rango | Enfermedad | Puntaje TxGNN | Comentario |
|---|---|---|---|
| 2 | Mielitis | 0,9965 | Sin justificación mecanística; solo señal computacional |
| 3 | Neurodegeneración asociada a PLA2G6 | 0,9963 | Posible relevancia sintomática (distonía-parkinsonismo); no modifica la enfermedad |
| 4 | Trastorno por déficit de atención e hiperactividad | 0,9963 | Sin vínculo; los anticolinérgicos pueden empeorar la atención (riesgo) |
| 5 | Síndrome faciodigitogenital | 0,9945 | Sin vínculo mecanístico plausible |
| 6 | Déficit de transaldolasa | 0,9942 | Sin justificación mecanística |
| 7 | Síndrome de parálisis supranuclear progresiva-corticobasal | 0,9942 | Solapamiento clínico; mala tolerabilidad de anticolinérgicos en esta población |
| 8 | Parálisis agitante juvenil de Hunt | 0,9937 | Probablemente ya cubierta por la indicación original; baja novedad |
| 9 | Polimicrogiria perisilviana con hipoplasia cerebelosa y artrogriposis | 0,9934 | Sin base mecanística |
| 10 | Déficit de fructosa-1,6-bisfosfatasa | 0,9934 | Sin justificación mecanística |

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 38206 | KEMADREN 5 mg COMPRIMIDOS | COMPRIMIDO | Aspen Pharma Trading Limited | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-procyclidine-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de KEMADREN 5 mg COMPRIMIDOS (número de registro 38206), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Kemadren está indicado para el tratamiento y el alivio sintomático de todas las formas de enfermedad de Parkinson, esto es, idiopática (parálisis agitante), posencefalítica y enfermedad arteriosclerosa.
> Kemadren está indicado también para el control de los síntomas extrapiramidales inducidos por los neurolépticos, incluidos pseudoparkinsonismo, reacciones distónicas agudas y acatisia.

Fuente: [KEMADREN 5 mg COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/38206/FT_38206.html), sección 4.1 Indicaciones terapéuticas; número de registro 38206; ficha técnica actualizada: 2023-02-02; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-procyclidine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones (según el grafo de conocimiento, no según el prospecto)**: hipertensión, úlcera gástrica, enfermedad renal, enfermedad hepática, enfermedad de la vesícula biliar, hiperplasia prostática benigna, enfermedad coronaria, glaucoma de ángulo cerrado, miastenia gravis y enfermedades de la unión neuromuscular, colitis ulcerosa y enfermedad inflamatoria intestinal, acalasia y megaesófago, estenosis pilórica, hipertiroidismo (enfermedad de Graves, tirotoxicosis), hernia de hiato, íleo paralítico y obstrucción intestinal, obstrucción del cuello vesical, megacolon tóxico, entre otras.
- **Interacciones farmacológicas**: se identificaron 70 interacciones. Las de mayor gravedad (**Mayor**) son con **cloruro de potasio** y **citrato de potasio**. Las de gravedad moderada incluyen otros anticolinérgicos/antimuscarínicos (hiosciamina, atropina, glicopirronio, diciclomina, trospio, metescopolamina, clidinio, mepenzolato), opioides (morfina, opio, loperamida, eluxadolina), cannabinoides (dronabinol, nabilona), metoclopramida y pramlintida. Predomina el riesgo de efecto anticolinérgico aditivo.
- Las advertencias y contraindicaciones del prospecto de AEMPS no estaban disponibles. Consultar el prospecto para la información de seguridad completa.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para encefalitis de Rasmussen se basa solo en el puntaje del modelo (nivel L5), sin ensayos, literatura ni vínculo mecanístico plausible. Además, el perfil anticolinérgico y las numerosas contraindicaciones aconsejan no avanzar sin respaldo adicional.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de AEMPS (advertencias, contraindicaciones e indicación aprobada), requisito bloqueante para el cribado de seguridad.
- Completar los datos del mecanismo de acción desde DrugBank.
- Realizar una revisión sistemática de literatura y de registros de ensayos sobre procyclidina/anticolinérgicos en encefalitis de Rasmussen.
- Evaluar si, entre las predicciones, la neurodegeneración asociada a PLA2G6 (uso sintomático en distonía-parkinsonismo) merece priorización como alternativa más plausible biológicamente.
- Evaluar la viabilidad de vía de administración y la compatibilidad de la población diana.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | «comercializado como Kemadren» → consta en CIMA | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL1761 (procyclidine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1761) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de KEMADREN 5 mg COMPRIMIDOS | Sección con fuente añadida | [KEMADREN 5 mg COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/38206/FT_38206.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

