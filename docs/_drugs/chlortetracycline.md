---
layout: default
title: Chlortetracycline
parent: Solo predicción del modelo (L5)
nav_order: 175
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
monitor_inn: "chlortetracycline"
predicted_indications: ["postinfectious vasculitis", "post-bacterial disorder", "post-infectious syndrome", "infective urethral stricture", "otitis externa", "Chagas cardiomyopathy", "infection-related hemolytic uremic syndrome", "parasitic eyelid infestation"]
description: "Chlortetracycline: nueva indicación predicha, Postinfectious vasculitis (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 3 (comercializadas: 2)"
---

# Chlortetracycline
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

## Chlortetracycline: Postinfectious vasculitis
{: .text-alpha }

## Resumen en Una Frase

La clortetraciclina es un antibiótico del grupo de las tetraciclinas, utilizado originalmente en el tratamiento del tracoma, la ornitosis y la oftalmía neonatal.
El modelo TxGNN predice que podría ser efectivo para **vasculitis postinfecciosa**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata de una predicción puramente computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Postinfectious vasculitis |
| Puntaje de Predicción TxGNN | 0.9982 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 3; revocadas o suspendidas: 1) |
| Número de Autorizaciones | 3 (comercializadas: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Chlortetracycline es (traducción no oficial): «Inhibidor del ribosoma 70S bacteriano». Texto original en inglés: "Bacterial 70S ribosome inhibitor" ([ChEMBL CHEMBL2146063 (chlortetracycline hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2146063), CC BY-SA 3.0; consultado el 2026-12-01). Según la información conocida, la clortetraciclina pertenece a la clase de las tetraciclinas, su actividad antibacteriana en infecciones oculares como el tracoma está establecida, y mecanísticamente podría ser aplicable a cuadros inflamatorios o infecciosos relacionados.

Las tetraciclinas tienen un posible efecto antiinflamatorio y de inhibición de metaloproteinasas de matriz, que teóricamente podría modular una vasculitis de origen inmunomediado. Además, el fármaco podría actuar sobre una infección bacteriana desencadenante.

Sin embargo, no existen ensayos ni literatura que apoyen este vínculo, y el mecanismo de acción original no está disponible. Una puntuación alta del modelo sin datos de apoyo no es suficiente para avanzar.

### Otras predicciones del modelo (todas de nivel L5, salvo la última)

| Enfermedad predicha | Puntaje TxGNN | Nivel | Comentario |
|------|------|------|------|
| Trastorno post-bacteriano | 0,9982 | L5 | Categoría amplia e inespecífica; las secuelas suelen ser inmunomediadas |
| Síndrome postinfeccioso | 0,9981 | L5 | Término genérico con patología heterogénea |
| Estenosis uretral infecciosa | 0,9981 | L5 | Condición fibrótica y estructural; los antibióticos no revertirían una estenosis establecida |
| Otitis externa | 0,9979 | L5 | Mecanismo antibacteriano plausible, pero ya existen terapias tópicas establecidas |
| Miocardiopatía de Chagas | 0,9978 | L5 | Beneficio antiinflamatorio o antiparasitario especulativo |
| Síndrome hemolítico urémico asociado a infección | 0,9978 | L5 | **Alerta de seguridad**: en el SHU por toxina Shiga el uso de antibióticos puede aumentar la liberación de toxina |
| Infestación parasitaria del párpado | 0,9904 | L4 | Evidencia solo indirecta (ver más abajo) |

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Para la indicación principal (vasculitis postinfecciosa), actualmente no hay literatura relacionada disponible.

Para la predicción de menor rango (infestación parasitaria del párpado) existe una única publicación, que no evalúa clortetraciclina:

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [21955627](https://pubmed.ncbi.nlm.nih.gov/21955627/) | 2012 | Estudio clínico | Cornea | Evalúa el ungüento de aceite de árbol de té al 5% para el picor ocular asociado a demodicosis ocular; no aporta datos del fármaco, solo apoya el contexto de la enfermedad |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 17890 | DERMOSA AUREOMICINA 30 MG/G POMADA | POMADA | Teofarma S.R.L. | Comercializada |
| 13909 | OFTALMOLOSA CUSI AUREOMICINA 5 mg/g POMADA OFTÁLMICA | POMADA OFTÁLMICA | Ntc S.R.L. | Comercializada |
| 17503 | DERMOSA AUREOMICINA 10 MG/G POMADA | POMADA | Teofarma S.R.L. | Revocada |

Se muestran las 3 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-chlortetracycline-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de DERMOSA AUREOMICINA 30 MG/G POMADA (número de registro 17890), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Este medicamento está indicado en adultos para:
> - Tratamiento de infecciones piógenas superficiales de la piel producidas por gérmenes sensibles a la clortetraciclina.
> - Foliculitis.
> - Abscesos.

Fuente: [DERMOSA AUREOMICINA 30 MG/G POMADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/17890/FT_17890.html), sección 4.1 Indicaciones terapéuticas; número de registro 17890; ficha técnica actualizada: 2025-09-25; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-chlortetracycline-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

Como señal de precaución derivada del análisis de las predicciones: en el síndrome hemolítico urémico asociado a infección por toxina Shiga, el uso de antibióticos suele ser motivo de preocupación, por lo que esa indicación requeriría una evaluación de seguridad específica. No se encontraron interacciones farmacológicas registradas.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo (nivel L5), sin ensayos clínicos ni literatura que la respalden, y sin datos del mecanismo de acción ni de seguridad del prospecto. Una puntuación alta sin datos de apoyo no basta para avanzar.

**Para avanzar se necesita:**
- Obtener las advertencias y contraindicaciones del prospecto de la AEMPS (bloqueante para el cribado de seguridad)
- Completar los datos del mecanismo de acción
- Realizar una búsqueda de literatura y ensayos específicos para vasculitis postinfecciosa
- Evaluar la compatibilidad de vía de administración: las presentaciones comercializadas son tópicas (pomada y pomada oftálmica), lo que puede limitar su utilidad en enfermedades sistémicas
- Aclarar la similitud entre la indicación original y la nueva

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL2146063 (chlortetracycline hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2146063) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de DERMOSA AUREOMICINA 30 MG/G POMADA | Sección con fuente añadida | [DERMOSA AUREOMICINA 30 MG/G POMADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/17890/FT_17890.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

