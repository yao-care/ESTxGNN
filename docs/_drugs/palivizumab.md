---
layout: default
title: Palivizumab
parent: Solo predicción del modelo (L5)
nav_order: 605
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "PALIVIZUMAB"
predicted_indications: ["benign neoplasm of tongue", "epiglottis neoplasm", "cervical neuroblastoma", "benign neoplasm of hypopharynx", "benign neoplasm of floor of mouth", "tumor of testis and paratestis", "cystic neoplasm", "schwannoma of jugular foramen", "mesenchymoma", "thyroglossal duct cyst"]
description: "Palivizumab: nueva indicación predicha, Benign neoplasm of tongue (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 4 (comercializadas: 0; autorizadas no comercializadas: 2)"
---

# Palivizumab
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

## Palivizumab: Benign neoplasm of tongue
{: .text-alpha }

## Resumen en Una Frase

Palivizumab es un anticuerpo monoclonal humanizado dirigido contra la proteína F del virus respiratorio sincitial (VRS), utilizado originalmente en la enfermedad infecciosa causada por este virus.
El modelo TxGNN predice que podría ser efectivo para **neoplasia benigna de la lengua**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata únicamente de una predicción computacional.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Benign neoplasm of tongue |
| Puntaje de Predicción TxGNN | 0.9994 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Autorizado pero no comercializado (registros: 4) |
| Número de Autorizaciones | 4 (comercializadas: 0) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Palivizumab es (traducción no oficial): «Inhibidor de la glucoproteína de fusión F0». Texto original en inglés: "Fusion glycoprotein F0 inhibitor" ([ChEMBL CHEMBL1201586 (palivizumab): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201586), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, palivizumab es un anticuerpo monoclonal humanizado que se une a la proteína F de fusión del VRS y neutraliza el virus, por lo que su eficacia se limita a la prevención de la infección por este patógeno.

**Esta predicción no tiene un respaldo mecanístico plausible.** Palivizumab es específico de un antígeno viral y no tiene una diana conocida ni una vía relevante en la biología de los tumores benignos de la lengua. El puntaje elevado (0,9994, posición 1567 del modelo) es solo una salida computacional, sin ensayos clínicos ni literatura que lo sustenten. La similitud entre la indicación original y la nueva indicación está pendiente de evaluar.

Otras predicciones del mismo modelo (neoplasia de epiglotis, neuroblastoma cervical, neoplasia benigna de hipofaringe, entre otras) presentan puntajes casi idénticos y la misma ausencia de evidencia. Esto sugiere que el puntaje alto no es discriminativo para este fármaco y debe interpretarse con mucha cautela.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

<!-- review:begin es-lic-20261105-palivizumab-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Las cuatro autorizaciones están vigentes, son de fármaco único y pertenecen a AstraZeneca AB." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-palivizumab-1 -->

---

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 199117003 | SYNAGIS 50 mg/0,5 ml SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Astrazeneca Ab | Autorizada, no comercializada |
| 199117004 | SYNAGIS 100 mg/1 ml SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Astrazeneca Ab | Autorizada, no comercializada |
| 99117002 | SYNAGIS 100 mg POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE | POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE | Astrazeneca Ab | Revocada |
| 99117001 | SYNAGIS 50 mg POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE | POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE | Astrazeneca Ab | Revocada |

Se muestran las 4 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

---

<!-- review:begin es-lsmpc-20261225-palivizumab-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de SYNAGIS 50 mg/0,5 ml SOLUCION INYECTABLE (número de registro 199117003), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Synagis está indicado para la prevención de las enfermedades graves del tracto respiratorio inferior que requieren hospitalización, producidas por el virus respiratorio sincitial (VRS) en niños con alto riesgo de enfermedad por VRS:
> - Niños nacidos a las 35 semanas o menos de gestación y menores de 6 meses de edad al inicio de la estación de riesgo de infección por VRS.
> - Niños menores de 2 años de edad que hayan requerido tratamiento para la displasia broncopulmonar durante los últimos 6 meses.
> - Niños menores de 2 años de edad y con cardiopatía congénita hemodinámicamente significativa.

Fuente: [SYNAGIS 50 mg/0,5 ml SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/199117003/FT_199117003.html), sección 4.1 Indicaciones terapéuticas; número de registro 199117003; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-palivizumab-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en un puntaje del modelo (nivel L5), sin ensayos clínicos, sin literatura y sin vínculo mecanístico plausible entre el bloqueo de la proteína F del VRS y la biología de un tumor benigno de la lengua.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (MOA) y análisis de si existe alguna diana relevante en tejido lingual o tumoral
- Estudios preclínicos que justifiquen la hipótesis antes de considerar cualquier ensayo
- Revisión del prospecto de la AEMPS (advertencias y contraindicaciones), actualmente ausente, para completar el cribado de seguridad
- Evaluación de la compatibilidad de la vía de administración (actualmente pendiente) y de la similitud con la indicación original
- Búsqueda de literatura y registros de ensayos que confirmen o descarten cualquier señal real

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "Las cuatro autorizaciones están vigentes, son de fármaco único y pertenecen a AstraZeneca AB" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL1201586 (palivizumab): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201586) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de SYNAGIS 50 mg/0,5 ml SOLUCION INYECTABLE | Sección con fuente añadida | [SYNAGIS 50 mg/0,5 ml SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/199117003/FT_199117003.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

