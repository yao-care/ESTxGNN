---
layout: default
title: Moxonidine
parent: Solo predicción del modelo (L5)
nav_order: 545
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Moxonidine: nueva indicación predicha, Hipotricosis simple del cuero cabelludo (nivel de evidencia L5). Indicación original: Hipertensión (esencial)"
monitor_inn: "Moxonidine"
predicted_indications: ["hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "diffuse alopecia areata", "alopecia", "malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "Braddock syndrome", "primary hereditary glaucoma"]
---

# Moxonidine
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **9** 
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

## Moxonidina: De Hipertensión a Hipotricosis Simple del Cuero Cabelludo
{: .text-alpha }

## Resumen en Una Frase

Moxonidina es un antihipertensivo de acción central, utilizado originalmente para el tratamiento de la hipertensión.
El modelo TxGNN predice que podría ser efectivo para **hipotricosis simple del cuero cabelludo**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata únicamente de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Hipertensión (esencial) |
| Nueva Indicación Predicha | Hipotricosis simple del cuero cabelludo |
| Puntaje de Predicción TxGNN | 0,9995 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 3 de 3) |
| Número de Autorizaciones | 3 (comercializadas: 3) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Moxonidine es (traducción no oficial): «Agonista de la nischarina». Texto original en inglés: "Nischarin agonist" ([ChEMBL CHEMBL19236 (moxonidine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL19236), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, moxonidina es un agonista de los receptores de imidazolina I1 y de los adrenoceptores alfa-2 de acción central, que reduce el tono simpático y, con ello, la presión arterial. Los datos farmacológicos confirman su unión a los adrenoceptores α2A, α2B y α2C.

La hipotricosis simple es un trastorno genético del folículo piloso (por ejemplo, variantes en CDSN, APCDD1 o RPL21). No se conoce ninguna vía que conecte el flujo simpático o los receptores de imidazolina con estos genes. **Por tanto, no se ha establecido un vínculo mecanístico plausible.**

El puntaje elevado proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica. La predicción debe interpretarse con cautela.

### Otras predicciones del modelo (todas de nivel L5, sin ensayos clínicos)

| Posición | Indicación predicha | Puntaje TxGNN | Comentario |
|------|------|------|------|
| 2 | Hipotricosis congénita con milia | 0,9994 | Sin vínculo mecanístico plausible |
| 3 | Alopecia areata difusa | 0,9991 | Trastorno autoinmune (JAK/STAT, IFN-γ); sin acción inmunomoduladora conocida de moxonidina |
| 4 | Alopecia | 0,9990 | La única publicación asociada no evalúa el fármaco |
| 5 | Enfermedad renal hipertensiva maligna | 0,9967 | Cercana a la indicación aprobada, pero sin datos; una urgencia hipertensiva no es un buen escenario para un fármaco oral de acción central |
| 6 | Hipertensión renovascular maligna | 0,9967 | Adyacente a la indicación actual; sin evidencia |
| 7 | Hipertensión pulmonar por enfermedad pulmonar o hipoxia | 0,9966 | Mecanismo no relacionado con el objetivo del fármaco |
| 8 | Hipertensión pulmonar de mecanismo multifactorial poco claro | 0,9966 | Probable asociación por la etiqueta "hipertensión" |
| 9 | Síndrome de Braddock | 0,9962 | Enfermedad ultrarrara; no evaluable |
| 10 | Glaucoma hereditario primario | 0,9954 | Candidato no cardiovascular biológicamente más plausible (clase de agonistas α2 como brimonidina), pero sin datos oculares |

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para hipotricosis simple del cuero cabelludo.

Cabe señalar que para la predicción de "alopecia" (posición 4) se recuperó una publicación ([PMID 40007390](https://pubmed.ncbi.nlm.nih.gov/40007390/), 2024, *Georgian Medical News*, reporte de caso) sobre el síndrome de Graham-Little-Piccardi-Lasseur, una variante del liquen plano pilar. No evalúa moxonidina y no aporta evidencia clínica del fármaco; probablemente se recuperó por coincidencia de palabras clave.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 61158 | MOXON 0,4 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO | Viatris Healthcare Limited | Comercializada |
| 61157 | MOXON 0,3 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO | Viatris Healthcare Limited | Comercializada |
| 61156 | MOXON 0,2 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO | Viatris Healthcare Limited | Comercializada |

Se muestran las 3 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Las autorizaciones de la tabla son de monofármaco y su titular es Viatris Healthcare Limited.

<!-- review:begin es-lic-20261201s-moxonidine-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Las tres autorizaciones están vigentes, son de monofármaco y su titular es Viatris Healthcare Limited." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-moxonidine-1 -->

<!-- review:begin es-lsmpc-20261225-moxonidine-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de MOXON 0,4 mg COMPRIMIDOS RECUBIERTOS CON PELICULA (número de registro 61158), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Moxon está indicado en el tratamiento de la hipertensión arterial.

Fuente: [MOXON 0,4 mg COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/61158/FT_61158.html), sección 4.1 Indicaciones terapéuticas; número de registro 61158; ficha técnica actualizada: 2024-07-11; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-moxonidine-1 -->

## Consideraciones de Seguridad

- **Interacciones farmacológicas / farmacología:** la consulta se completó y devolvió 3 registros, todos de farmacología (no interacciones con otros medicamentos): moxonidina actúa sobre los adrenoceptores α2A, α2B y α2C humanos. No se identificaron interacciones con otros fármacos.

Para el resto de la información de seguridad (advertencias y contraindicaciones), consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el modelo (nivel L5): no hay ensayos clínicos ni literatura sobre moxonidina en hipotricosis, y no existe un vínculo mecanístico plausible con un trastorno genético del folículo piloso.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (MOA) del fármaco y análisis de su posible relación con la biología del folículo piloso.
- Advertencias y contraindicaciones del prospecto de la AEMPS, que son necesarias para cualquier evaluación de seguridad.
- Evidencia preclínica (modelos de folículo piloso) que justifique cualquier estudio posterior.
- Evaluación de compatibilidad de vía de administración (los productos disponibles son solo orales; una indicación capilar probablemente requeriría otra vía).
- Priorizar, en caso de querer explorar alguna de las otras predicciones, las de mayor plausibilidad biológica, como el glaucoma hereditario primario, aunque también carecen de datos clínicos.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL19236 (moxonidine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL19236) |
| 2026-12-01 | «las tres vigentes» → sin estado | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de MOXON 0,4 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | Sección con fuente añadida | [MOXON 0,4 mg COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/61158/FT_61158.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

