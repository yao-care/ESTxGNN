---
layout: default
title: Alfentanil
parent: Solo predicción del modelo (L5)
nav_order: 33
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
description: "Alfentanil: nueva indicación predicha, Síndrome nefrogénico de antidiuresis inapropiada (nivel de evidencia L5). Indicación original: No especificada en la autorización (uso conocido: anestesia y ana…"
monitor_inn: "alfentanil"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis"]
---

# Alfentanil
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

## Alfentanilo: De Indicación No Especificada a Síndrome Nefrogénico de Antidiuresis Inapropiada
{: .text-alpha }

## Resumen en Una Frase

Alfentanilo es un opioide agonista del receptor mu de acción corta, utilizado en anestesia y analgesia; la ficha de autorización española disponible no detalla el texto de la indicación.
El modelo TxGNN predice que podría ser efectivo para el **síndrome nefrogénico de antidiuresis inapropiada (NSIAD)**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No especificada en la autorización (uso conocido: anestesia y analgesia) |
| Nueva Indicación Predicha | Síndrome nefrogénico de antidiuresis inapropiada |
| Puntaje de Predicción TxGNN | 0,9951 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | No comercializado (registros anulados: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 0) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Alfentanil es (traducción no oficial): «Agonista del receptor opioide mu». Texto original en inglés: "Mu opioid receptor agonist" ([ChEMBL CHEMBL1200531 (alfentanil hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200531), CC BY-SA 3.0; consultado el 2026-12-01). Según la información conocida, alfentanilo es un agonista del receptor opioide mu de acción corta, empleado en anestesia y analgesia.

El NSIAD está causado por mutaciones de ganancia de función en el receptor V2 de la vasopresina (AVPR2, por ejemplo R137C/R137L). Estas mutaciones generan actividad constitutiva del receptor y retención de agua a pesar de niveles indetectables de vasopresina.

**No se identifica un vínculo mecanístico creíble.** Los opioides se asocian en general con mayor liberación de vasopresina y efectos tipo SIADH, lo que empeoraría la antidiuresis en lugar de mejorarla. Además, no actuarían sobre un receptor V2 constitutivamente activo, que funciona independientemente de la vasopresina. El puntaje alto de TxGNN (0,9951) es solo una predicción del modelo y probablemente refleja asociaciones a nivel de red, no un mecanismo biológicamente plausible.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 57471 | LIMIFEN 0,5 mg/ml SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Piramal Critical Care B.V. | Suspendida |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-alfentanil-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de LIMIFEN 0,5 mg/ml SOLUCION INYECTABLE (número de registro 57471), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> LIMIFEN es un analgésico opioide y está indicado para su utilización en adultos como:
> - un componente de inducción de la anestesia, o
> - un analgésico opioide en anestesia general así como un adyuvante en anestesia regional.

Fuente: [LIMIFEN 0,5 mg/ml SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/57471/FT_57471.html), sección 4.1 Indicaciones terapéuticas; número de registro 57471; ficha técnica actualizada: 2022-09-06; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-alfentanil-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según grafo de conocimiento (no del prospecto)**: enfermedad renal, piouréter, enfermedad hepática, enfermedad de la vesícula biliar, trastornos hipotensivos, pseudotumor cerebral e hipertensión intracraneal.
- **Interacciones Farmacológicas**: se registraron 167 interacciones. Entre las de nivel **mayor** figuran: aprepitant, bupropión, claritromicina, clotrimazol, dexfenfluramina, dolasetrón, fenfluramina, granisetrón y lorcaserina. Entre las de nivel **moderado**: atropina, cimetidina, clidinio, dexametasona, diciclomina, dronabinol, eluxadolina, fenilbutirato de glicerol, glicopirronio, hiosciamina y mazindol.

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo (L5), sin estudios reales, y no existe un vínculo mecanístico creíble: los opioides tienden a favorecer la liberación de vasopresina y no actúan sobre un receptor V2 constitutivamente activo. Además, el perfil de seguridad oficial no está disponible.

**Para avanzar se necesita:**
- Datos del mecanismo de acción del fármaco
- Advertencias y contraindicaciones del prospecto de AEMPS
- Evidencia preclínica o clínica que justifique un vínculo mecanístico con el receptor V2/AVPR2
- Evaluación de la compatibilidad de la vía de administración con la nueva indicación
- Revisión de las contraindicaciones del grafo de conocimiento (especialmente renales) dado el contexto nefrológico de la indicación predicha

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL1200531 (alfentanil hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200531) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de LIMIFEN 0,5 mg/ml SOLUCION INYECTABLE | Sección con fuente añadida | [LIMIFEN 0,5 mg/ml SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/57471/FT_57471.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

