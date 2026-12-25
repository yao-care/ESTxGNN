---
layout: default
title: Carbenoxolone
parent: Solo predicción del modelo (L5)
nav_order: 144
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
monitor_inn: "carbenoxolone"
predicted_indications: ["non-syndromic esophageal malformation", "vitamin deficiency disorder", "biotin metabolic disease", "filariasis", "bile duct disease", "bile duct neoplasm", "tinea nigra"]
description: "Carbenoxolone: nueva indicación predicha, Malformación esofágica no sindrómica (non-syndromic esophageal malformation) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 1 (comercializadas: 0)"
---

# Carbenoxolone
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

## Carbenoxolone: Malformación esofágica no sindrómica (non-syndromic esophageal malformation)
{: .text-alpha }

## Resumen en Una Frase

Carbenoxolona es un fármaco mucoprotector antiulceroso, utilizado originalmente para la enfermedad ulcerosa péptica, la úlcera esofágica y las enfermedades del esófago.
El modelo TxGNN predice que podría ser efectivo para **malformación esofágica no sindrómica**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata únicamente de una predicción computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Malformación esofágica no sindrómica (non-syndromic esophageal malformation) |
| Puntaje de Predicción TxGNN | 1.0000 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | No comercializado (registros anulados: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 0) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Carbenoxolone es (traducción no oficial): «Inhibidor de la 11-beta-hidroxiesteroide deshidrogenasa». Texto original en inglés: "11-beta-hydroxysteroid dehydrogenase inhibitor" ([ChEMBL CHEMBL499915 (carbenoxolone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL499915), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, la carbenoxolona es un derivado del ácido glicirretínico con acción mucoprotectora antiulcerosa, y se le describe también como inhibidor de uniones comunicantes (gap junctions) y de la 11-beta-hidroxiesteroide deshidrogenasa.

El puntaje muy alto proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, como las indicaciones esofágicas ya aprobadas (úlcera esofágica y enfermedad esofágica), no evidencia biológica. Sin embargo, una malformación esofágica no sindrómica es un defecto estructural congénito, y ninguna de las acciones conocidas de la carbenoxolona permite plausiblemente corregirlo.

Por tanto, no es posible construir un fundamento mecanístico sólido. La predicción debe considerarse una hipótesis generada por el modelo, sin respaldo biológico o clínico demostrado.

<!-- review:begin es-lic-20261105-carbenoxolone-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Titular: Laboratorios Ern S.A. Autorización vigente, de tipo monofármaco." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-carbenoxolone-1 -->

## Informe de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 44352 | SANODIN 20 mg/g POMADA BUCAL | POMADA BUCAL | Laboratorios Ern S.A. | Revocada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-carbenoxolone-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de SANODIN 20 mg/g POMADA BUCAL (número de registro 44352), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Alivio sintomático de pequeñas aftas o úlceras bucales (menores de 1 cm), también conocidas como “llagas” que aparecen habitualmente en la parte interna de los labios y mejillas, en la base de las encías o debajo de la lengua.

Fuente: [SANODIN 20 mg/g POMADA BUCAL — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/44352/FT_44352.html), sección 4.1 Indicaciones terapéuticas; número de registro 44352; ficha técnica actualizada: 2017-09-25; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-carbenoxolone-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: no se encontraron interacciones registradas en la consulta realizada.
- No hay contraindicaciones derivadas del grafo de conocimiento.

Consultar el prospecto para información de seguridad adicional (advertencias y contraindicaciones). Como aspecto teórico, la carbenoxolona se asocia a efectos de tipo mineralocorticoide (retención de sodio, hipopotasemia, hipertensión) que deberían valorarse en cualquier nuevo uso.

## Otras Predicciones Evaluadas

Todas con nivel de evidencia L5, sin ensayos ni literatura, y recomendación Hold:

| Posición | Indicación Predicha | Puntaje TxGNN | Comentario |
|------|------|------|------|
| 2 | Trastorno por deficiencia de vitaminas | 0,9997 | Sin vínculo mecanístico evidente |
| 3 | Enfermedad metabólica de la biotina | 0,9997 | Sin intersección con vías conocidas del fármaco |
| 4 | Filariasis | 0,9994 | Sin actividad antifilárica documentada |
| 5 | Enfermedad de las vías biliares | 0,9954 | Vínculo indirecto por cercanía gastrointestinal; preocupaciones de seguridad |
| 6 | Neoplasia de las vías biliares | 0,9948 | Fundamento preclínico muy especulativo |
| 7 | Tiña negra | 0,9922 | Sin mecanismo antifúngico establecido |

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en un puntaje alto del modelo, sin ensayos clínicos, literatura ni mecanismo plausible, y la formulación que figura en CIMA para España (pomada bucal) no tiene una relación evidente con una malformación congénita.

<!-- review:begin es-lic-20261124c-carbenoxolone-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "la formulación disponible en España (pomada bucal)" Corregido: según CIMA (AEMPS), la única autorización con carbenoxolona (SANODIN 20 mg/g pomada bucal, 44352) está revocada; no hay ninguna formulación disponible. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Actualizado el 2026-12-01: se retiran las cifras o el estado de las autorizaciones escritos en el texto; el estado actual figura en el Resumen rápido y en la tabla. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261124c-carbenoxolone-1 -->

**Para avanzar se necesita:**
- Obtener el mecanismo de acción desde DrugBank.
- Descargar y analizar el prospecto de AEMPS (advertencias, contraindicaciones e indicación autorizada).
- Realizar una revisión sistemática de la literatura y de registros de ensayos.
- Evaluar la compatibilidad de la vía de administración con la nueva indicación.
- Valorar si alguna de las otras predicciones (por ejemplo, enfermedades de las vías biliares) tiene un fundamento más defendible.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "Titular: Laboratorios Ern S.A. Autorización vigente, de tipo monofármaco" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL499915 (carbenoxolone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL499915) |
| 2026-12-01 | «la formulación disponible en España» → la única autorización (pomada bucal) está revocada | Corregido (revisado el 2026-12-01; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de SANODIN 20 mg/g POMADA BUCAL | Sección con fuente añadida | [SANODIN 20 mg/g POMADA BUCAL — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/44352/FT_44352.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

