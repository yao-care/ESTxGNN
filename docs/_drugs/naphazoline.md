---
layout: default
title: Naphazoline
parent: Solo predicción del modelo (L5)
nav_order: 551
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Naphazoline: nueva indicación predicha, Hipotricosis simple del cuero cabelludo (nivel de evidencia L5). Indicación original: No disponible en los datos compilados (los textos de indicación de la…"
monitor_inn: "naphazoline"
predicted_indications: ["hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "diffuse alopecia areata", "alopecia", "primary hereditary glaucoma", "hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "open-angle glaucoma", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature"]
---

# Naphazoline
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

## Naphazolina: De Indicación Original no Especificada a Hipotricosis Simple del Cuero Cabelludo
{: .text-alpha }

## Resumen en Una Frase

Naphazolina es un vasoconstrictor agonista alfa-adrenérgico que se comercializa en España en forma de spray nasal, colirios y solución cutánea; en las fichas de autorización disponibles no consta un texto de indicación aprobada. El modelo TxGNN predice que podría ser efectivo para **hipotricosis simple del cuero cabelludo**, pero **no hay ensayos clínicos ni publicaciones** que respalden esta predicción, por lo que se trata únicamente de una predicción computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los datos compilados (los textos de indicación de las autorizaciones están vacíos). La información farmacológica la describe como vasoconstrictor que reduce el enrojecimiento ocular |
| Nueva Indicación Predicha | Hipotricosis simple del cuero cabelludo |
| Puntaje de Predicción TxGNN | 0,9983 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 5 de 7; revocadas o suspendidas: 2) |
| Número de Autorizaciones | 7 (comercializadas: 5) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Naphazoline es (traducción no oficial): «Agonista de los receptores adrenérgicos alfa». Texto original en inglés: "Adrenergic receptor alpha agonist" ([ChEMBL CHEMBL1706 (naphazoline hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1706), CC BY-SA 3.0; consultado el 2026-12-01). Según la información farmacológica compilada, la naphazolina se une a los receptores adrenérgicos α1A, α2A y α2C (humanos), y es un vasoconstrictor que estrecha los vasos sanguíneos inflamados; se usa como descongestionante nasal y para aliviar el enrojecimiento ocular.

**La predicción no resulta mecanísticamente razonable.** La hipotricosis simple es un trastorno hereditario de origen genético (p. ej., CDSN, APCDD1), y no existe un vínculo farmacológico plausible con la agonista alfa-adrenérgica. Si acaso, la vasoconstricción de los vasos del cuero cabelludo podría ser contraproducente para la perfusión folicular. El puntaje alto proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica ni una señal farmacológica real.

Otras predicciones del modelo siguen el mismo patrón: congénita hipotricosis con milia, alopecia areata difusa, alopecia, hipertricosis y síndromes malformativos. Todas tienen nivel L5 y ninguna cuenta con ensayos clínicos. Es llamativo que se prediga tanto hipotricosis/alopecia como hipertricosis (fenotipo opuesto), lo que sugiere una señal inespecífica. La única predicción con una justificación de clase débil es la de glaucoma (los agonistas alfa, como la brimonidina, modulan la dinámica del humor acuoso), aunque la naphazolina carece de datos y presenta riesgos de seguridad en esa población.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

<!-- review:begin es-lic-20261105-naphazoline-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Se muestran 5 de las 7 autorizaciones vigentes (las otras dos son CENTILUX 0,25 mg/ml colirio y Epistaxol solución cutánea)." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-naphazoline-1 -->

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 81752 | OPTIALERG 5 MG/ML + 0,25 MG/ML COLIRIO EN SOLUCION | COLIRIO EN SOLUCIÓN | Laboratorios Cinfa S.A. | Comercializada |
| 19763 | ALERGOFTAL 0,25 mg/ml+ 5 mg/ml COLIRIO EN SOLUCION | COLIRIO EN SOLUCIÓN | Reva Health Europe S.L. | Comercializada |
| 56489 | OJOSBEL GOTAS OCULARES, 0,30 mg/0,08 ml Colirio en solución | COLIRIO EN SOLUCIÓN | Dermofarm S.A.U. | Comercializada |
| 22414 | COLIROFTA ANESTESICO 5 MG/ML + 0,5 MG/ML COLIRIO EN SOLUCION | COLIRIO EN SOLUCIÓN | Alcon Healthcare S.A. | Comercializada |
| 46527 | CENTILUX 0,25 mg/ml COLIRIO EN SOLUCION | COLIRIO EN SOLUCIÓN | Reva Health Europe S.L. | Comercializada |
| 42972 | Epistaxol solución cutánea | SOLUCIÓN CUTÁNEA | Medical S.A. | Suspendida |
| 21032 | VASOCONSTRICTOR PENSA | SOLUCION PARA PULVERIZACION NASAL | Dose Innova S.L. | Revocada |

Se muestran las 7 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento** (relaciones fármaco-enfermedad del grafo, no texto del prospecto): hipertensión, hiperglucemia, diabetes mellitus, cetoacidosis diabética, glaucoma de ángulo cerrado, enfermedad cardiovascular, cardiopatía, hipertiroidismo, enfermedad de Graves, tirotoxicosis, infecciones oculares y conjuntivitis.
- **Interacciones y dianas farmacológicas**: interacción con los receptores adrenérgicos α1A (ADRA1A), α2A (ADRA2A) y α2C (ADRA2C) en humanos, y con TAAR4P en ratón.
- **Relevancia para el glaucoma**: los simpaticomiméticos descongestionantes conllevan una advertencia de riesgo de cierre angular en pacientes predispuestos, por lo que los problemas de seguridad superan el beneficio especulativo en esa indicación.

No se dispone de advertencias ni contraindicaciones extraídas del prospecto; consultar el prospecto para confirmar la información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción es solo computacional (L5), sin ensayos clínicos ni literatura de apoyo, y no existe un mecanismo plausible que vincule un vasoconstrictor alfa-adrenérgico con la hipotricosis hereditaria. Además, el perfil de seguridad cardiovascular y ocular no favorece su uso en nuevas indicaciones.

**Para avanzar se necesita:**
- Datos del mecanismo de acción y una hipótesis biológica que conecte la agonista alfa-adrenérgica con la fisiología del folículo piloso
- Estudios preclínicos (modelos de folículo o animales) que respalden algún efecto sobre el crecimiento del cabello
- Obtención y análisis del prospecto de la AEMPS (advertencias, contraindicaciones e indicaciones aprobadas)
- Evaluación de compatibilidad de la vía de administración (las formas actuales son nasal, ocular y cutánea)
- Búsqueda de literatura específica, ya que actualmente no hay estudios relevantes

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "Se muestran 5 de las 7 autorizaciones vigentes (las otras dos son CENTILUX 0,25 mg/ml colirio y Epistaxol solución cutánea)" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL1706 (naphazoline hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1706) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

