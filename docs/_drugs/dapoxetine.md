---
layout: default
title: Dapoxetine
parent: Solo predicción del modelo (L5)
nav_order: 221
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "Dapoxetine"
predicted_indications: ["migraine disorder", "dysthymic disorder", "migraine with brainstem aura"]
description: "Dapoxetine: nueva indicación predicha, Trastorno de migraña (migraine disorder) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 2 (comercializadas: 2)"
---

# Dapoxetine
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **3** 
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

## Dapoxetine: Trastorno de migraña (migraine disorder)
{: .text-alpha }

## Resumen en Una Frase

Dapoxetina es un inhibidor selectivo de la recaptación de serotonina (ISRS) de acción corta, utilizado originalmente para el tratamiento de la eyaculación precoz.
El modelo TxGNN predice que podría ser efectivo para **trastorno de migraña**, pero actualmente no hay ensayos clínicos registrados y solo se dispone de **2 publicaciones** de apoyo indirecto (una revisión sobre usos off-label de ISRS y un estudio de cohorte sobre dapoxetina en eyaculación precoz).

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Trastorno de migraña (migraine disorder) |
| Puntaje de Predicción TxGNN | 0.9934 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 2) |
| Número de Autorizaciones | 2 (comercializadas: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Actualmente no se dispone de datos detallados sobre el mecanismo de acción en los datos compilados. Según la información conocida, dapoxetina es un ISRS de acción corta que inhibe el transportador de serotonina (SERT, gen SLC6A4). Su eficacia en la eyaculación precoz está respaldada por su uso clínico, y mecanísticamente podría ser aplicable a la migraña por la vía serotoninérgica.

La señalización de la serotonina (5-HT) participa en la activación trigeminovascular y en la depresión cortical propagada, y los triptanes actúan sobre los receptores 5-HT1B/1D. Esto hace biológicamente plausible la hipótesis de modulación serotoninérgica en la migraña.

Sin embargo, como clase, los ISRS han mostrado una eficacia profiláctica limitada e inconsistente en migraña. El vínculo para dapoxetina se basa en inferencia a nivel de clase y en el alto puntaje de TxGNN, y el mecanismo no está verificado de forma independiente.

### Otras predicciones del modelo

| Posición | Indicación predicha | Puntaje TxGNN | Nivel de Evidencia | Recomendación |
|------|------|------|------|------|
| 2 | Trastorno distímico | 0.9914 | L5 | Hold |
| 3 | Migraña con aura de tronco encefálico | 0.9911 | L5 | Hold |

La distimia es coherente a nivel de clase (los ISRS tratan trastornos depresivos), pero dapoxetina tiene vida media corta y está pensada para uso a demanda, sin evidencia en condiciones depresivas crónicas. La migraña con aura de tronco encefálico es un subtipo raro, y la predicción probablemente se deriva de su relación con la categoría general de migraña.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [33998993](https://pubmed.ncbi.nlm.nih.gov/33998993/) | 2022 | Revisión | Current Neuropharmacology | Revisión del estado actual de los usos off-label de los ISRS en distintas indicaciones, entre ellas la migraña |
| [23504864](https://pubmed.ncbi.nlm.nih.gov/23504864/) | 2013 | Cohorte | Urologia | Cumplimiento del tratamiento con dapoxetina en pacientes con eyaculación precoz; no aborda migraña |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 70875 | PRILIGY 60 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Phoenix Labs Unlimited Company | Comercializada |
| 70874 | PRILIGY 30 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Phoenix Labs Unlimited Company | Comercializada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-dapoxetine-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de PRILIGY 60 mg COMPRIMIDOS RECUBIERTOS CON PELICULA (número de registro 70875), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Priligy está indicado en el tratamiento de la eyaculación precoz (EP) en varones adultos de 18 a 64 años de edad.
> Priligy debe prescribirse únicamente a pacientes que cumplan todos los criterios siguientes:
> - Un tiempo de latencia eyaculatoria intravaginal (TLEI) de menos de 2 minutos; y
> - Eyaculación con estimulación sexual mínima antes, durante o poco después de la penetración, y antes de lo que le gustaría al paciente, de forma persistente o recurrente; y
> - Angustia personal marcada o dificultad interpersonal a consecuencia de la EP; y
> - Escaso control de la eyaculación; y
> - Antecedentes de eyaculación precoz en la mayor parte de las relaciones sexuales en los 6 últimos meses.

Fuente: [PRILIGY 60 mg COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/70875/FT_70875.html), sección 4.1 Indicaciones terapéuticas; número de registro 70875; ficha técnica actualizada: 2025-12-10; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-dapoxetine-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: la consulta se completó y registró una interacción de tipo farmacológico con el transportador de serotonina (SERT, SLC6A4), que es la diana principal de dapoxetina como ISRS. No se trata de una interacción con otro fármaco y no tiene nivel de gravedad asignado.

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para migraña (L4) se apoya únicamente en el puntaje del modelo y en inferencia a nivel de clase, sin ensayos clínicos ni estudios específicos de dapoxetina en migraña. Además, la eficacia profiláctica de los ISRS en migraña es limitada e inconsistente.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (MOA) de dapoxetina
- Advertencias y contraindicaciones del prospecto de la AEMPS, necesarias para el cribado de seguridad
- Estudios preclínicos o de mecanismo que respalden el uso de dapoxetina en migraña
- Evaluación de si el perfil de dosis a demanda es compatible con una indicación profiláctica o aguda en migraña
- Texto de la indicación autorizada en España para las autorizaciones de PRILIGY

<!-- review:begin es-lic-20261201s-dapoxetine-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Texto de la indicación autorizada en España para las dos autorizaciones vigentes" Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-dapoxetine-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | «las dos vigentes» → las autorizaciones de PRILIGY | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de PRILIGY 60 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | Sección con fuente añadida | [PRILIGY 60 mg COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/70875/FT_70875.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

