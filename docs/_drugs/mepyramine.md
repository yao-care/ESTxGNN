---
layout: default
title: Mepyramine
parent: Solo predicción del modelo (L5)
nav_order: 505
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
monitor_inn: "mepyramine"
predicted_indications: ["nasal cavity disease"]
description: "Mepyramine: nueva indicación predicha, Nasal cavity disease (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 4 (comercializadas: 3)"
---

# Mepyramine
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **1** 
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

## Mepyramine: Nasal cavity disease
{: .text-alpha }

## Resumen en Una Frase

La mepiramina es un antihistamínico de primera generación, utilizado originalmente para cuadros alérgicos y de vías respiratorias altas como la rinitis alérgica, la urticaria y el angioedema.
El modelo TxGNN predice que podría ser efectiva para **enfermedad de la cavidad nasal**,
pero actualmente **no hay ensayos clínicos** y solo **4 publicaciones** indirectas (preclínicas y una veterinaria) respaldan esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Nasal cavity disease |
| Puntaje de Predicción TxGNN | 0.9974 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 3 de 4; revocadas o suspendidas: 1) |
| Número de Autorizaciones | 4 (comercializadas: 3) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Actualmente no se dispone de datos detallados sobre el mecanismo de acción en los datos compilados para este informe. Según la información conocida, la mepiramina es un antagonista clásico del receptor H1 de histamina de primera generación. Su eficacia en cuadros alérgicos mediados por histamina es conocida, y mecanísticamente es aplicable a la urticaria alérgica.

Todas se solapan con indicaciones ya existentes y cuentan con evidencia aún más limitada.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

<!-- review:begin es-lic-20261105-mepyramine-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Las cuatro autorizaciones están vigentes, son de monofármaco y pertenecen a Teofarma S.R.L." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-mepyramine-1 -->

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [21033572](https://pubmed.ncbi.nlm.nih.gov/21033572/) | 2010 | Estudio clínico veterinario (aleatorizado, con placebo) | Polish Journal of Veterinary Sciences | En 27 perros con angioedema, el maleato de mepiramina podría ser útil frente a placebo |
| [34758144](https://pubmed.ncbi.nlm.nih.gov/34758144/) | 2021 | Preclínico/mecanístico | FASEB Journal | La mepiramina bloquea directamente canales de sodio de nociceptores, con efecto analgésico tópico |
| [18222495](https://pubmed.ncbi.nlm.nih.gov/18222495/) | 2008 | Preclínico | Neuropharmacology | La mepiramina inhibe el canal KCNQ/M y despolariza neuronas de rata, lo que explicaría la toxicidad neuronal en sobredosis |
| [29371669](https://pubmed.ncbi.nlm.nih.gov/29371669/) | 2018 | Preclínico | Scientific Reports | Desarrollo de sondas fluorescentes para estudiar la cinética de unión al receptor H1 en células vivas |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 54498 | FLUIDASA 5 mg/ml SOLUCION ORAL | SOLUCIÓN ORAL | Teofarma S.R.L. | Comercializada |
| 54499 | FLUIDASA 20 mg/ml GOTAS ORALES EN SOLUCION | GOTAS ORALES EN SOLUCIÓN | Teofarma S.R.L. | Comercializada |
| 55465 | FLUIDASA 150 mg CAPSULAS DURAS | CÁPSULA DURA | Teofarma S.R.L. | Comercializada |
| 54500 | FLUIDASA 3 mg/ml SOLUCION INYECTABLE. | SOLUCIÓN INYECTABLE | Teofarma S.R.L. | Revocada |

Se muestran las 4 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-mepyramine-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de FLUIDASA 5 mg/ml SOLUCION ORAL (número de registro 54498), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento de la broncoconstricción en pacientes con bronquitis aguda y crónica.

Fuente: [FLUIDASA 5 mg/ml SOLUCION ORAL — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/54498/FT_54498.html), sección 4.1 Indicaciones terapéuticas; número de registro 54498; ficha técnica actualizada: 2022-07-13; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-mepyramine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones asociadas en el grafo de conocimiento** (no proceden del prospecto): hipertensión, insuficiencia hepática, epilepsia, EPOC, enfermedad renal, pancreatitis, hipotiroidismo, úlcera péptica, enfermedad inflamatoria intestinal, diabetes mellitus y cetoacidosis diabética, hiperplasia benigna de próstata, enfermedad coronaria e infarto de miocardio, abuso de sustancias, rabdomiólisis, hemoglobinopatías y colitis por *Clostridium difficile*, entre otras.
- **Interacciones farmacológicas**: se registraron 382 interacciones. Las de nivel **mayor** incluyen **cloruro de potasio** y **citrato de potasio**. Las de nivel **moderado** incluyen anticolinérgicos (atropina, escopolamina, hiosciamina, glicopirronio, diciclomina, propantelina, trospio), opioides (morfina, opio, loperamida), metoclopramida, dronabinol y eluxadolina, principalmente por efectos aditivos anticolinérgicos o depresores del sistema nervioso central.
- La literatura revisada recoge que la sobredosis de mepiramina puede causar somnolencia, convulsiones y coma.

Las advertencias y contraindicaciones del prospecto de la AEMPS no están disponibles; consultar el prospecto para la información de seguridad oficial.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción es mecanísticamente razonable, pero se solapa con indicaciones ya existentes y carece de ensayos clínicos en humanos. La evidencia disponible (L4) es indirecta: estudios preclínicos y un estudio veterinario. Además, falta la información de seguridad del prospecto.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de la AEMPS (advertencias, contraindicaciones e indicaciones autorizadas), que es un requisito previo para el cribado de seguridad.
- Confirmar si la urticaria alérgica ya está cubierta por las indicaciones autorizadas, ya que podría no tratarse de una indicación nueva.
- Completar los datos de mecanismo de acción desde DrugBank.
- Buscar ensayos clínicos o estudios observacionales en humanos con mepiramina en urticaria.
- Comparar con antihistamínicos de segunda generación, preferidos por las guías por su menor sedación.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "Las cuatro autorizaciones están vigentes, son de monofármaco y pertenecen a Teofarma S.R.L" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de FLUIDASA 5 mg/ml SOLUCION ORAL | Sección con fuente añadida | [FLUIDASA 5 mg/ml SOLUCION ORAL — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/54498/FT_54498.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

