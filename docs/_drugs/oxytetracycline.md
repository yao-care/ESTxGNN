---
layout: default
title: Oxytetracycline
parent: Solo predicción del modelo (L5)
nav_order: 599
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "oxytetracycline"
predicted_indications: ["chronic rhinosinusitis", "chronic ethmoidal sinusitis", "paranasal sinus neoplasm (disease)", "punctate epithelial keratoconjunctivitis", "postinfectious vasculitis", "post-bacterial disorder", "post-infectious syndrome", "infective urethral stricture", "Chagas cardiomyopathy", "otitis externa"]
description: "Oxytetracycline: nueva indicación predicha, Chronic rhinosinusitis (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 5 (comercializadas: 4; autorizadas no comercializadas: 1)"
---

# Oxytetracycline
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

## Oxytetracycline: Chronic rhinosinusitis
{: .text-alpha }

## Resumen en Una Frase

Oxitetraciclina es un antibiótico de la familia de las tetraciclinas, asociado originalmente al tratamiento de infecciones bacterianas (infección urinaria, bronquitis, neumonía y conjuntivitis, entre otras). En España está autorizada solo en pomadas de uso tópico, oftálmico y ótico.
El modelo TxGNN predice que podría ser efectivo para **rinosinusitis crónica**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta indicación concreta. Se trata de una predicción puramente computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Chronic rhinosinusitis |
| Puntaje de Predicción TxGNN | 0.9961 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 4 de 5; autorizadas no comercializadas: 1) |
| Número de Autorizaciones | 5 (comercializadas: 4) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Oxytetracycline es (traducción no oficial): «Inhibidor del ribosoma 70S bacteriano». Texto original en inglés: "Bacterial 70S ribosome inhibitor" ([ChEMBL CHEMBL1517 (oxytetracycline): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1517), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, la oxitetraciclina es una tetraciclina de amplio espectro. Su eficacia en infecciones bacterianas del aparato respiratorio, urinario y ocular figura entre sus indicaciones originales. Mecanísticamente podría ser aplicable a la rinosinusitis crónica.

La relación entre ambas indicaciones es plausible, aunque débil. Varias indicaciones originales son infecciones de vías respiratorias (bronquitis, faringitis, neumonía), y la rinosinusitis crónica puede tener un componente bacteriano e inflamatorio. Además, las tetraciclinas tienen propiedades antiinflamatorias y de inhibición de metaloproteinasas (MMP) que podrían ser relevantes en la inflamación sinusal.

Este razonamiento es una hipótesis. Tampoco está definida la compatibilidad de vía de administración: las presentaciones disponibles en España son pomadas, no formulaciones nasales ni sistémicas.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para rinosinusitis crónica.

**Nota sobre otra indicación predicha:** entre las predicciones secundarias, la **otitis externa** (puntaje TxGNN 0.9927) es la única con literatura. Incluye varios estudios comparativos con combinaciones tópicas de oxitetraciclina, hidrocortisona y polimixina B. Por ejemplo, un ECA de 1985 con 55 pacientes (PMID [2415098](https://pubmed.ncbi.nlm.nih.gov/2415098/)) no halló diferencias frente a framicetina/gramicidina. Un estudio de 2005 (PMID [15949095](https://pubmed.ncbi.nlm.nih.gov/15949095/)) sugiere que un esteroide solo también es eficaz. Esa indicación quedaría en nivel L3, pero la evidencia es antigua, de diseño mixto y con combinaciones, por lo que no puede atribuirse el beneficio solo al antibiótico.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 41198 | TERRAMICINA POMADA OFTALMICA ESTERIL | POMADA OFTÁLMICA | Farmasierra Laboratorios S.L. | Comercializada |
| 19650 | TERRAMICINA POMADA TOPICA | POMADA | Farmasierra Laboratorios S.L. | Comercializada |
| 27631 | TERRACORTRIL POMADA TOPICA | POMADA | Farmasierra Laboratorios S.L. | Comercializada |
| 34053 | TERRACORTRIL POMADA ESTERIL OTICO-OFTALMICA | POMADA ÓTICA Y OFTÁLMICA | Farmasierra Laboratorios S.L. | Comercializada |
| 91618 | DEXABIOX 1MG/G + 5MG/G POMADA OFTALMICA | POMADA OFTÁLMICA | Horus Pharma | Autorizada, no comercializada |

Se muestran las 5 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Las autorizaciones son de Farmasierra Laboratorios S.L., salvo DEXABIOX (Horus Pharma); solo TERRAMICINA pomada oftálmica es de un solo principio activo, y las demás son combinaciones con polimixina B, hidrocortisona o dexametasona.

<!-- review:begin es-lic-20261124-oxytetracycline-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Las cuatro autorizaciones son de Farmasierra Laboratorios S.L., están vigentes y corresponden a productos de un solo principio activo, según los datos compilados." Corregido: según CIMA (AEMPS), TERRAMICINA POMADA TOPICA (oxitetraciclina + polimixina B), TERRACORTRIL POMADA TOPICA (hidrocortisona + oxitetraciclina) y TERRACORTRIL POMADA ESTERIL OTICO-OFTALMICA (hidrocortisona + oxitetraciclina + polimixina B) son combinaciones. Actualizado el 2026-11-25: se incorporan a los datos las autorizaciones de CIMA (AEMPS) posteriores a marzo de 2026 (incluidas importaciones paralelas) con el mismo criterio de recogida, y la frase anterior ya no coincidía con ellas. Actualizado el 2026-12-01: se retiran las cifras o el estado de las autorizaciones escritos en el texto; el estado actual figura en el Resumen rápido y en la tabla. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261124-oxytetracycline-1 -->

<!-- review:begin es-lsmpc-20261225-oxytetracycline-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TERRAMICINA 10 MG/G POMADA OFTÁLMICA (número de registro 41198), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Este medicamento está indicado en adultos y niños mayores de 12 años para el tratamiento de infecciones causadas por organismos susceptibles a oxitetraciclina, cuando estén localizadas en el ojo, como;
> - Blefaritis.

Fuente: [TERRAMICINA 10 MG/G POMADA OFTÁLMICA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/41198/FT_41198.html), sección 4.1 Indicaciones terapéuticas; número de registro 41198; ficha técnica actualizada: 2026-12-23; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-oxytetracycline-1 -->

## Consideraciones de Seguridad

- **Enfermedades asociadas a contraindicación (según el grafo de conocimiento, no el texto del prospecto):** enfermedad renal, insuficiencia renal, uremia, glomerulonefritis, enfermedad hepática, enfermedad de la vesícula biliar, colitis por *Clostridium difficile*, enterocolitis necrosante perinatal, deficiencia de G6PD, insuficiencia respiratoria, deficiencia de potasio, fibrilación auricular, bloqueo auriculoventricular, síndrome de Adams-Stokes, síndrome de Wolff-Parkinson-White, piouréter, enfermedad por depósito de glucógeno, cistinuria y galactosemia. Estas asociaciones deben verificarse con el prospecto oficial.
- **Interacciones farmacológicas:** se identificaron 144 interacciones. Entre las principales:
  - **Mayor:** vitamina A.
  - **Moderadas:** cationes polivalentes (calcio, magnesio, zinc y potasio, en distintas sales), insulinas (aspart, degludec, detemir, glargina, glulisina y humana) y amoxicilina.
  - **Menor:** manitol.
  
  Dado que las presentaciones comercializadas son tópicas, la relevancia de estas interacciones sistémicas es limitada. Sí serían importantes si se planteara una vía oral.

Para las advertencias del prospecto, consultar el prospecto de cada producto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para rinosinusitis crónica se basa solo en el modelo (nivel L5), sin ensayos ni literatura, y el mecanismo de acción original no está documentado. El fármaco está comercializado en España únicamente en pomadas, que no son adecuadas para la patología sinusal.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (consultar DrugBank).
- Advertencias y contraindicaciones oficiales de los prospectos de la AEMPS.
- Una revisión de la literatura sobre tetraciclinas (doxiciclina, por ejemplo) en rinosinusitis crónica, para valorar el efecto de clase.
- Definir una vía y formulación viable (nasal, irrigación u oral) y su perfil de seguridad.
- Valorar la otitis externa como candidata más cercana a la evidencia disponible, por su uso tópico ya establecido.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL1517 (oxytetracycline): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1517) |
| 2026-12-01 | «productos de un solo principio activo» → solo 1 es monofármaco; las demás son combinaciones | Corregido (revisado el 2026-12-01; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TERRAMICINA 10 MG/G POMADA OFTÁLMICA | Sección con fuente añadida | [TERRAMICINA 10 MG/G POMADA OFTÁLMICA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/41198/FT_41198.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

