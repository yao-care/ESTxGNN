---
layout: default
title: Antazoline
parent: Solo predicción del modelo (L5)
nav_order: 59
evidence_level: L5
indication_count: 3
monitor_inn: "antazoline"
predicted_indications: ["recalcitrant atopic dermatitis", "IgE responsiveness, atopic", "nasal cavity disease"]
last_modified_at: 2026-11-24
description: "Antazoline: nueva indicación predicha, dermatitis atópica recalcitrante (recalcitrant atopic dermatitis) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 2 (comercializadas: 2)"
---

# Antazoline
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

## Antazolina: antihistamínico antagonista H1 → dermatitis atópica recalcitrante (recalcitrant atopic dermatitis)
{: .text-alpha }

## Resumen en Una Frase

Antazolina es un antihistamínico, comercializado en España en colirio en solución.
El modelo TxGNN predice que podría ser efectivo para **dermatitis atópica recalcitrante (recalcitrant atopic dermatitis)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | dermatitis atópica recalcitrante (recalcitrant atopic dermatitis) |
| Puntaje de Predicción TxGNN | 0,9971 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 2) |
| Número de Autorizaciones | 2 (comercializadas: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Antazoline es (traducción no oficial): «Antagonista del receptor H1 de histamina». Texto original en inglés: "Histamine H1 receptor antagonist" ([ChEMBL CHEMBL1200550 (antazoline phosphate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200550), CC BY-SA 3.0; consultado el 2026-12-01). Por su clase, antazolina es un antagonista de los receptores H1 de histamina, que bloquea los efectos de la histamina en procesos alérgicos.

El vínculo con la dermatitis atópica recalcitrante es débil. La histamina tiene un papel limitado en esta enfermedad, y los antihistamínicos H1 alivian sobre todo el picor por su efecto sedante, sin modificar el curso de la enfermedad. La forma recalcitrante depende en gran medida de la inflamación de tipo 2 (IL-4/IL-13), que un antagonista H1 no aborda.

Por tanto, a pesar del puntaje alto del modelo (0,9971), la plausibilidad mecanística es limitada. Como máximo, cabría esperar un alivio sintomático del picor, no un efecto modificador de la enfermedad.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 81752 | OPTIALERG 5 MG/ML + 0,25 MG/ML COLIRIO EN SOLUCION | COLIRIO EN SOLUCIÓN | Laboratorios Cinfa S.A. | Comercializada |
| 19763 | ALERGOFTAL 0,25 mg/ml+ 5 mg/ml COLIRIO EN SOLUCION | COLIRIO EN SOLUCIÓN | Reva Health Europe S.L. | Comercializada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lic-20261201s-antazoline-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Las dos autorizaciones están vigentes." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-antazoline-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el puntaje del modelo (nivel L5), sin ensayos ni publicaciones, y el vínculo mecanístico con una enfermedad dominada por inflamación de tipo 2 es débil.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (MOA) del fármaco
- Estudios preclínicos o clínicos que evalúen directamente la dermatitis atópica recalcitrante
- Información de seguridad del prospecto (advertencias y contraindicaciones)
- Evaluación de compatibilidad de la vía de administración, ya que las presentaciones actuales son oftálmicas (colirio)

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | «las dos vigentes» → eliminado | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL1200550 (antazoline phosphate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200550) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

