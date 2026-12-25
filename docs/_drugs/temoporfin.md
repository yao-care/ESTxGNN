---
layout: default
title: Temoporfin
parent: Solo predicción del modelo (L5)
nav_order: 771
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "temoporfin"
predicted_indications: ["nasopharyngeal teratoma", "odontogenic cyst", "pre-malignant neoplasm", "epiglottis neoplasm", "tumor of testis and paratestis", "cystic neoplasm", "benign neoplasm of floor of mouth", "benign neoplasm of tongue", "benign neoplasm of hypopharynx", "cervical neuroblastoma"]
description: "Temoporfin: nueva indicación predicha, Teratoma nasofaríngeo (nasopharyngeal teratoma) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 4 (comercializadas: 0; autorizadas no comercializadas: 4)"
---

# Temoporfin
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

## Temoporfin: Teratoma nasofaríngeo (nasopharyngeal teratoma)
{: .text-alpha }

## Resumen en Una Frase

Temoporfina es un fotosensibilizante utilizado en terapia fotodinámica (TFD), originalmente indicado para el carcinoma de células escamosas y las neoplasias de cabeza y cuello.
El modelo TxGNN predice que podría ser efectivo para **teratoma nasofaríngeo**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta indicación concreta: la predicción se basa únicamente en el modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Teratoma nasofaríngeo (nasopharyngeal teratoma) |
| Puntaje de Predicción TxGNN | 0.9978 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Autorizado pero no comercializado (registros: 4) |
| Número de Autorizaciones | 4 (comercializadas: 0) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Temoporfin es (traducción no oficial): «Fotosensibilizador». Texto original en inglés: "Photosensitizer" ([ChEMBL CHEMBL500576 (temoporfin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL500576), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, temoporfina es un fotosensibilizante para terapia fotodinámica: tras su administración y activación con luz de una longitud de onda específica, genera especies reactivas de oxígeno que provocan muerte de las células tumorales. Su eficacia en el cáncer de células escamosas de cabeza y cuello está establecida.

La nasofaringe está anatómicamente próxima a las localizaciones de cabeza y cuello donde se usa temoporfina. Sin embargo, el teratoma es un tumor de células germinales con una biología distinta a la del carcinoma escamoso, y ningún ensayo ni publicación respalda su uso en esta entidad.

Por ello, la puntuación alta del modelo (0.9978) no constituye evidencia clínica. Es una hipótesis que requeriría validación preclínica y clínica antes de considerarse seriamente.

### Otras predicciones del modelo (referencia)

| Posición | Enfermedad predicha | Puntaje | Nivel | Comentario |
|------|------|------|------|------|
| 2 | Quiste odontogénico | 0.9977 | L5 | Lesión benigna, normalmente de manejo quirúrgico |
| 3 | Neoplasia premaligna | 0.9977 | L5 | Biológicamente plausible, pero categoría muy amplia; conviene evaluar entidades específicas (p. ej., displasia oral) |
| 4 | Neoplasia de epiglotis | 0.9976 | L5 | Dentro del tracto aerodigestivo superior; plausible, sin evidencia específica |
| 5 | Tumor de testículo y paratestículo | 0.9976 | L5 | Sin vínculo anatómico; la administración de luz en profundidad es poco práctica |
| 6 | Neoplasia quística | 0.9976 | L4 | Una publicación indirecta sobre TFD adyuvante en tumores paranasales |
| 7 | Neoplasia benigna del suelo de la boca | 0.9976 | L5 | Localización plausible; riesgo-beneficio no establecido |
| 8 | Neoplasia benigna de la lengua | 0.9976 | L4 | Una publicación indirecta sobre TFD en carcinoma de base de lengua |
| 9 | Neoplasia benigna de hipofaringe | 0.9976 | L5 | Adyacente a la indicación aprobada, sin evidencia |
| 10 | Neuroblastoma cervical | 0.9976 | L5 | Biología distinta; riesgos pediátricos (fotosensibilidad prolongada) |

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Para la indicación principal (teratoma nasofaríngeo) no hay literatura relacionada disponible. Las siguientes publicaciones corresponden a otras predicciones de la lista y aportan solo evidencia indirecta sobre TFD en cabeza y cuello:

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [26179387](https://pubmed.ncbi.nlm.nih.gov/26179387/) | 2015 | Serie de casos/cohorte (probable) | World J Surg Oncol | Experiencia preliminar con TFD postoperatoria mediada por temoporfina como tratamiento adyuvante tras cirugía robótica de rescate en carcinoma escamoso recurrente de base de lengua |
| [26072296](https://pubmed.ncbi.nlm.nih.gov/26072296/) | 2015 | Serie clínica (probable) | Photodiagn Photodyn Ther | Viabilidad de la TFD como tratamiento adyuvante a la cirugía en tumores malignos recurrentes de los senos paranasales |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 01197002 | FOSCAN 4 mg/ml SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Biolitec Pharma Limited | Autorizada, no comercializada |
| 01197003 | FOSCAN 1 mg/ml SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Biolitec Pharma Limited | Autorizada, no comercializada |
| 01197005 | FOSCAN 1 mg/ml SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Biolitec Pharma Limited | Autorizada, no comercializada |
| 01197004 | FOSCAN 1 mg/ml SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Biolitec Pharma Limited | Autorizada, no comercializada |

Se muestran las 4 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lic-20261201s-temoporfin-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Las cuatro autorizaciones están vigentes." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-temoporfin-1 -->

Titular de las autorizaciones: Biolitec Pharma Limited.

<!-- review:begin es-lsmpc-20261225-temoporfin-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de FOSCAN 4 mg/ml SOLUCION INYECTABLE (número de registro 01197002), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Foscan está indicado para el tratamiento paliativo de pacientes con carcinoma avanzado de células escamosas en la cabeza y el cuello, que hayan fracasado a terapias anteriores y resulten inadecuados para radioterapia, cirugía o quimioterapia sistémica.

Fuente: [FOSCAN 4 mg/ml SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/01197002/FT_01197002.html), sección 4.1 Indicaciones terapéuticas; número de registro 01197002; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-temoporfin-1 -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Fotosensibilizante para terapia fotodinámica (la citotoxicidad depende de la activación con luz); no es un citotóxico convencional |
| Riesgo de Mielosupresión | Consultar las advertencias y precauciones del prospecto |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Consultar las advertencias y precauciones del prospecto; es conocida la fotosensibilidad cutánea y ocular prolongada con este tipo de fármacos |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

No se encontraron interacciones farmacológicas registradas en la consulta realizada. Para neuroblastoma cervical (población pediátrica) se señala una preocupación adicional por la fotosensibilidad prolongada.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción de teratoma nasofaríngeo se apoya solo en el modelo (nivel L5), sin ensayos ni literatura, y la biología de un tumor de células germinales difiere de la del carcinoma escamoso aprobado. Además, faltan los datos de seguridad del prospecto, lo que impide avanzar al cribado de seguridad.

**Para avanzar se necesita:**
- Descargar y analizar el prospecto de la AEMPS (advertencias y contraindicaciones), lo cual es un requisito bloqueante.
- Obtener los datos del mecanismo de acción desde DrugBank.
- Obtener el texto de indicación aprobada de las autorizaciones españolas.
- Realizar una revisión sistemática de la literatura sobre TFD con temoporfina en teratoma nasofaríngeo y tumores relacionados.
- Evaluar por separado candidatas más plausibles y específicas (p. ej., neoplasia de epiglotis o displasia/leucoplasia oral) frente a la categoría amplia de neoplasia premaligna.
- Valorar la compatibilidad de la vía de administración y de la entrega de luz para la localización propuesta.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL500576 (temoporfin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL500576) |
| 2026-12-01 | «las cuatro vigentes» → eliminado | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de FOSCAN 4 mg/ml SOLUCION INYECTABLE | Sección con fuente añadida | [FOSCAN 4 mg/ml SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/01197002/FT_01197002.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

