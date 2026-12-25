---
layout: default
title: Reteplase
parent: Solo predicción del modelo (L5)
nav_order: 695
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
monitor_inn: "reteplase"
predicted_indications: ["congenital coronary artery anomaly", "coronary stenosis", "heparin cofactor 2 deficiency", "partial deletion of the short arm of chromosome 16", "beta-thalassemia with other manifestations", "antithrombin deficiency type 2", "hemolytic anemia due to glucophosphate isomerase deficiency"]
description: "Reteplase: nueva indicación predicha, Congenital coronary artery anomaly (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 1 (comercializadas: 0)"
---

# Reteplase
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **7** 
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

## Reteplase: Congenital coronary artery anomaly
{: .text-alpha }

## Resumen en Una Frase

Reteplasa es un activador del plasminógeno tisular recombinante (fibrinolítico), utilizado originalmente para el tratamiento del infarto de miocardio.
El modelo TxGNN predice que podría ser efectivo para el **infarto de miocardio posterolateral**, aunque se trata de un subtipo anatómico de la indicación original y no de un reposicionamiento propiamente dicho.
Actualmente no hay ensayos clínicos registrados y solo **1 publicación** (un reporte de caso, de utilidad indirecta) respalda esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Congenital coronary artery anomaly |
| Puntaje de Predicción TxGNN | 0.9980 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | No comercializado (registros anulados: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 0) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Reteplase es (traducción no oficial): «Proteína exógena activadora del plasminógeno de tipo tisular». Texto original en inglés: "Tissue-type plasminogen activator exogenous protein" ([ChEMBL CHEMBL2107885 (reteplase): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107885), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, reteplasa es un activador del plasminógeno tisular recombinante, de acción fibrinolítica, con eficacia comprobada en el infarto de miocardio. Mecanísticamente, disuelve el coágulo de fibrina que ocluye la arteria coronaria y restablece el flujo sanguíneo.

El infarto posterolateral es un subtipo anatómico del infarto de miocardio, una categoría ya cubierta por la indicación original. Por ello el vínculo mecanístico es sólido, pero la predicción no aporta una indicación realmente nueva. El puntaje elevado probablemente refleja la proximidad en la ontología de enfermedades.

Conviene señalar que la única publicación recuperada es un reporte de caso de intervención coronaria percutánea (ICP) facilitada con reteplasa intracoronaria; no es un estudio específico de reteplasa para este subtipo.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [21351226](https://pubmed.ncbi.nlm.nih.gov/21351226/) | 2011 | Reporte de caso | Catheterization and Cardiovascular Interventions | Paciente de 37 años con infarto posterolateral agudo y afectación del tronco coronario izquierdo no protegido; ICP con stents liberadores de fármaco (técnica mini-crush) facilitada por reteplasa intracoronaria |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 96018001 | RAPILYSIN 10 U, POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE | POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE | Actavis Group Ptc Ehf. | Revocada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-reteplase-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de RAPILYSIN 10 U, POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE (número de registro 96018001), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Rapilysin está indicado como tratamiento trombolítico ante la sospecha de infarto de miocardio con elevación persistente del segmento ST o bloqueo reciente de rama izquierda, en las 12 primeras horas después de la aparición de los síntomas del infarto agudo de miocardio (IAM).

Fuente: [RAPILYSIN 10 U, POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/96018001/FT_96018001.html), sección 4.1 Indicaciones terapéuticas; número de registro 96018001; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-reteplase-1 -->

## Consideraciones de Seguridad

**Interacciones Farmacológicas**: se identificaron 137 interacciones en total; a continuación se listan algunas de las principales entre las consultadas:

- **Gravedad mayor**: deferasirox, ibritumomab tiuxetán, tositumomab (incluido I-131), abciximab, acalabrutinib, apixabán, avapritinib, betrixabán. En general se trata de fármacos que aumentan el riesgo de sangrado.
- **Gravedad moderada**: ácido acetilsalicílico, ketorolaco, ibuprofeno, celecoxib, diclofenaco tópico, ácido aminocaproico, ácidos grasos omega-3, dexfenfluramina, fenfluramina, sibutramina.

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
El infarto posterolateral es un subtipo de la indicación ya aprobada, por lo que no constituye un reposicionamiento genuino. Además, no hay ensayos clínicos y la única publicación es un reporte de caso indirecto (L4).

**Para avanzar se necesita:**
- Aclarar si el subtipo queda ya cubierto por la indicación autorizada de infarto de miocardio, en cuyo caso no se requiere evaluación de reposicionamiento.
- Obtener el prospecto de la AEMPS para analizar advertencias y contraindicaciones, hoy sin datos (bloqueante para el cribado de seguridad).
- Obtener datos del mecanismo de acción (por ejemplo, desde DrugBank).
- Completar el texto de la indicación aprobada en la autorización.
- Si se desea continuar, buscar datos específicos de reteplasa en este subtipo (ensayos o análisis por subgrupos de estudios como GUSTO-V).

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL2107885 (reteplase): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107885) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de RAPILYSIN 10 U, POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE | Sección con fuente añadida | [RAPILYSIN 10 U, POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/96018001/FT_96018001.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

