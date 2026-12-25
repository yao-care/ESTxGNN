---
layout: default
title: Filgrastim
parent: Solo predicción del modelo (L5)
nav_order: 336
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "FILGRASTIM"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "Scott syndrome", "hemorrhagic disorder due to a constitutional thrombocytopenia", "bleeding diathesis due to a collagen receptor defect", "C1 inhibitor deficiency", "serpinopathy with toxic serpin polymerization", "fetal and neonatal alloimmune thrombocytopenia", "platelet-type bleeding disorder"]
description: "Filgrastim: nueva indicación predicha, Trastorno de liberación primaria de las plaquetas (primary release disorder of platelets) (nivel de evidencia L5). Indicación original: No consta en los datos l…"
---

# Filgrastim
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

## Filgrastim: Trastorno de liberación primaria de las plaquetas (primary release disorder of platelets)
{: .text-alpha }

## Resumen en Una Frase

Filgrastim es un factor estimulante de colonias de granulocitos (G-CSF), utilizado originalmente en neutropenias crónicas y congénitas (neutropenia constitucional, neutropenia congénita grave, hematopoyesis cíclica y neutropenia crónica familiar).
El modelo TxGNN predice que podría ser efectivo para el **trastorno de liberación primaria de las plaquetas**, pero **no hay ensayos clínicos ni publicaciones** que respalden esta predicción directamente; se trata únicamente de una predicción computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Trastorno de liberación primaria de las plaquetas (primary release disorder of platelets) |
| Puntaje de Predicción TxGNN | 1.0000 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 12; autorizadas no comercializadas: 8) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Filgrastim (traducción no oficial): «Los factores estimulantes de colonias son glucoproteínas que actúan sobre las células hematopoyéticas uniéndose a receptores específicos de la superficie celular y estimulando la proliferación, el compromiso de diferenciación y cierta activación funcional de las células terminales. El G-CSF endógeno es un factor estimulante de colonias específico de linaje que producen los monocitos, los fibroblastos y las células endoteliales.» Texto original en inglés: "Colony-stimulating factors are glycoproteins which act on hematopoietic cells by binding to specific cell surface receptors and stimulating proliferation‚ differentiation commitment‚ and some end-cell functional activation. Endogenous G-CSF is a lineage-specific colony-stimulating factor that is produced by monocytes‚ fibroblasts, and endothelial cells." ([DailyMed: Releuko (filgrastim) prescribing information, Amneal Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=74e1ec6e-1630-4654-895c-2bd355f939e7), versión del 2026-11-10; consultado el 2026-11-19). Según la información conocida, filgrastim es un G-CSF recombinante que actúa sobre el receptor de G-CSF en el linaje granulocítico, estimulando la proliferación y maduración de neutrófilos. Su eficacia en las neutropenias congénitas y crónicas está bien establecida.

La relación entre la indicación original y la nueva es débil. Los trastornos de liberación plaquetaria afectan a la función de las plaquetas (secreción de gránulos), no al número de neutrófilos, y no se ha identificado un vínculo mecanístico establecido con la señalización de G-CSF. El puntaje alto proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica o clínica.

Las otras indicaciones predichas con mayor puntaje (pseudo-enfermedad de von Willebrand, trombastenia de Glanzmann, síndrome de Scott, entre otras) presentan el mismo patrón: sin ensayos, sin literatura y sin mecanismo plausible. Por ello, esta predicción debe considerarse generadora de hipótesis y no una recomendación terapéutica.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para el trastorno de liberación primaria de las plaquetas.

Como referencia, la predicción de rango 10 ("trastorno hemorrágico de tipo plaquetario") tiene 7 ensayos asociados, todos de relevancia indirecta (trasplante de progenitores hematopoyéticos en neoplasias hematológicas, donde G-CSF es un componente de apoyo). No evalúan filgrastim en trastornos plaquetarios y no se consideran evidencia para la predicción principal.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

Todas las autorizaciones recogidas para este informe son de monofármaco. Las principales:

<!-- review:begin es-lic-20261124b-filgrastim-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Se registran 20 autorizaciones vigentes (todas monofármaco)." Corregido: la cifra solo correspondía a parte de las autorizaciones recogidas para este informe; según el listado completo de CIMA (AEMPS), datos del 2026-11-23, hay más autorizaciones con este principio activo. Las cifras recogidas están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261124b-filgrastim-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 08495003 | ZARZIO 30 MU/0,5 ml SOL. INY. O PARA PERFUSION EN JERINGA PRECARGADA | SOLUCIÓN INYECTABLE Y PARA PERFUSIÓN EN JERINGA PRECARGADA | Sandoz Gmbh | Comercializada |
| 110631007 | NIVESTIM 48 MU/0,5 ml SOLUCION INYECTABLE O PARA PERFUSION | SOLUCIÓN INYECTABLE Y PARA PERFUSIÓN | Pfizer Europe Ma Eeig | Comercializada |
| 110631001 | NIVESTIM 12 MU/0,2 ml SOLUCION INYECTABLE O PARA PERFUSION | SOLUCIÓN INYECTABLE Y PARA PERFUSIÓN | Pfizer Europe Ma Eeig | Comercializada |
| 08495005 | ZARZIO 48 MU/0,5 ml SOL. INY. O PARA PERFUSION EN JERINGA PRECARGADA | SOLUCIÓN INYECTABLE Y PARA PERFUSIÓN EN JERINGA PRECARGADA | Sandoz Gmbh | Comercializada |
| 64314 | NEUPOGEN 30 MU (0,6 mg/ml) SOLUCION INYECTABLE EN JERINGA PRECARGADA | SOLUCIÓN INYECTABLE EN JERINGA PRECARGADA | Amgen Europe B.V. | Comercializada |
| 114946014 | Accofil 48 MU/0,5 ml solucion inyectable y para perfusion en jeringa precargada | SOLUCIÓN INYECTABLE Y PARA PERFUSIÓN EN JERINGA PRECARGADA | Accord Healthcare S.L.U. | Comercializada |
| 110631008 | NIVESTIM 48 MU/0,5 ml SOLUCION INYECTABLE O PARA PERFUSION | SOLUCIÓN INYECTABLE Y PARA PERFUSIÓN EN JERINGA PRECARGADA | Pfizer Europe Ma Eeig | Comercializada |
| 110631005 | NIVESTIM 30 MU/0,5 ml SOLUCION INYECTABLE Y PARA PERFUSION | SOLUCIÓN INYECTABLE Y PARA PERFUSIÓN EN JERINGA PRECARGADA | Pfizer Europe Ma Eeig | Comercializada |
| 114946005 | Accofil 30 MU/0,5 ml solucion inyectable y para perfusion en jeringa precargada | SOLUCIÓN INYECTABLE Y PARA PERFUSIÓN EN JERINGA PRECARGADA | Accord Healthcare S.L.U. | Comercializada |
| 08495007 | ZARZIO 48 MU/0,5 ml SOL. INY. O PARA PERFUSION EN JERINGA PRECARGADA | SOLUCIÓN INYECTABLE Y PARA PERFUSIÓN EN JERINGA PRECARGADA | Sandoz Gmbh | Comercializada |

Se muestran 10 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

Entre las autorizaciones figuran las marcas Zarzio, Nivestim, Accofil, Ratiograstim, Tevagrastim y Neupogen (biosimilares y originador).

<!-- review:begin es-lic-20261124b-filgrastim-2 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Las 20 autorizaciones corresponden a las marcas Zarzio, Nivestim, Accofil, Ratiograstim y Neupogen (biosimilares y originador)." Corregido: la cifra solo correspondía a parte de las autorizaciones recogidas para este informe; según el listado completo de CIMA (AEMPS), datos del 2026-11-23, hay más autorizaciones de filgrastim, incluidas las de TEVAGRASTIM. Las cifras recogidas están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261124b-filgrastim-2 -->

<!-- review:begin es-lsmpc-20261225-filgrastim-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de NEUPOGEN 30 MU (0,6 mg/ml) SOLUCION INYECTABLE EN JERINGA PRECARGADA (número de registro 64314), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Neupogen está indicado para reducir la duración de la neutropenia y la incidencia de neutropenia febril en pacientes tratados con quimioterapia citotóxica convencional con enfermedades malignas (con la excepción de leucemia mieloide crónica y síndromes mielodisplásicos) y en la reducción de la duración de la neutropenia en los pacientes sometidos a tratamiento mieloablativo seguido de trasplante de médula ósea y que se considere presenten un mayor riesgo de experimentar neutropenia grave prolongada.
> La eficacia y seguridad de Neupogen es similar en adultos y en niños que están recibiendo quimioterapia citotóxica.

Fuente: [NEUPOGEN 30 MU (0,6 mg/ml) SOLUCION INYECTABLE EN JERINGA PRECARGADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/64314/FT_64314.html), sección 4.1 Indicaciones terapéuticas; número de registro 64314; ficha técnica actualizada: 2026-08-12; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-filgrastim-1 -->

## Citotoxicidad

No aplica: filgrastim es un factor de crecimiento hematopoyético, no un fármaco antineoplásico citotóxico.

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 100 interacciones en total; las primeras listadas son de nivel moderado. Ejemplos: ibritumomab tiuxetán, tositumomab (incluido I-131), iobenguano (I-131), fludesoxiglucosa (18F), levamisol, trimetrexato, mercaptopurina, abemaciclib, paclitaxel, acalabrutinib, aldesleukina, alemtuzumab, altretamina, trióxido de arsénico, asparaginasa, avapritinib, azacitidina, belantamab mafodotina y bendamustina. Se debe revisar el conjunto completo antes de cualquier uso.

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo (nivel L5), sin ensayos ni literatura, y no existe un vínculo mecanístico plausible entre la señalización de G-CSF y la función plaquetaria. No hay base para avanzar.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (consulta a DrugBank) y análisis de plausibilidad biológica con la función plaquetaria
- Revisión sistemática de literatura preclínica o clínica sobre G-CSF en trastornos plaquetarios
- Obtención y análisis del prospecto de la AEMPS (advertencias y contraindicaciones), necesario para cualquier evaluación de seguridad
- Texto de indicaciones aprobadas de las autorizaciones españolas
- Evaluación de compatibilidad de vía de administración y similitud con la indicación original (pendientes)
- Valorar otras predicciones del listado con mayor racionalidad biológica, por ejemplo en trombocitopenias constitucionales, si se dispone de evidencia directa

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Releuko (filgrastim) prescribing information, Amneal Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=74e1ec6e-1630-4654-895c-2bd355f939e7) |
| 2026-11-24 | «20 autorizaciones vigentes» eliminado | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-24 | «Las 20 autorizaciones corresponden a» → «Entre las autorizaciones figuran»; también Tevagrastim | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de NEUPOGEN 30 MU (0,6 mg/ml) SOLUCION INYECTABLE EN JERINGA PRECARGADA | Sección con fuente añadida | [NEUPOGEN 30 MU (0,6 mg/ml) SOLUCION INYECTABLE EN JERINGA PRECARGADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/64314/FT_64314.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

