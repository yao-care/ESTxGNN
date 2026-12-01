---
layout: default
title: Acetic Acid
parent: Solo predicción del modelo (L5)
nav_order: 18
evidence_level: L5
indication_count: 9
monitor_inn: "acetic acid"
predicted_indications: ["post-bacterial disorder", "postinfectious vasculitis", "post-infectious syndrome", "Chagas cardiomyopathy", "infective urethral stricture", "infection-related hemolytic uremic syndrome", "drug-induced osteoporosis", "pityriasis simplex", "tinea corporis"]
last_modified_at: 2026-11-24
description: "Acetic Acid: nueva indicación predicha, Trastorno postbacteriano (post-bacterial disorder) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 2 (comercializadas: 1)"
---

# Acetic Acid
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

## Ácido acético: antiséptico y acidificante tópico → trastorno postbacteriano (post-bacterial disorder)
{: .text-alpha }

## Resumen en Una Frase

El ácido acético es un antiséptico y acidificante de uso tópico; en los datos de CIMA (AEMPS) figura en forma de colodión.
El modelo TxGNN predice que podría ser efectivo para **trastorno postbacteriano (post-bacterial disorder)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; se trata únicamente de una predicción del modelo.

<!-- review:begin es-lic-20261201s-acetic_acid-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "El ácido acético es un antiséptico y acidificante de uso tópico, comercializado en España en forma de colodión." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-acetic_acid-1 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Trastorno postbacteriano (post-bacterial disorder) |
| Puntaje de Predicción TxGNN | 0,9998 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 2; revocadas o suspendidas: 1) |
| Número de Autorizaciones | 2 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Acetic Acid (traducción no oficial): «El ácido acético es antibacteriano y antifúngico; el propilenglicol es hidrófilo y proporciona una baja tensión superficial; el cloruro de bencetonio es un agente tensioactivo que favorece el contacto de la solución con los tejidos.» Texto original en inglés: "Acetic acid is antibacterial and antifungal; propylene glycol is hydrophilic and provides a low surface tension; benzethonium chloride is a surface active agent that promotes contact of the solution with tissues." ([DailyMed: acetic acid prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c1c28375-9b03-4590-9d39-ab28403da93d), versión del 2026-03-18; consultado el 2026-11-19). Según la información conocida, el ácido acético es un antiséptico tópico y agente acidificante con actividad antibacteriana.

Para el trastorno postbacteriano, un cuadro de secuelas inflamatorias o inmunomediadas tras una infección, no se ha establecido un vínculo mecanístico. La actividad antibacteriana local no explica por sí sola un beneficio sobre secuelas posteriores a la infección.

El puntaje alto del modelo (0,9998) refleja una predicción basada en el análisis computacional de relaciones entre fármacos y enfermedades, no una prueba de eficacia. Debe tratarse como una hipótesis sin respaldo clínico.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 12467 | COR PIK CALLICIDA COLODION | COLODIÓN | Laboratorio Quimifar S.A. | Comercializada |
| 56618 | QUOCIN 120 mg/ 60 mg/ ml COLODION | COLODIÓN | Isdin S.A. | Revocada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

## Consideraciones de Seguridad

- **Contraindicaciones**: Los datos compilados para este informe no incluyen texto de prospecto. Consultar el prospecto para la información de seguridad completa.
- **Interacciones Farmacológicas**: No se encontraron interacciones registradas en la consulta realizada.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción carece de ensayos clínicos y de publicaciones que estudien directamente el trastorno postbacteriano, y no existe un vínculo mecanístico plausible. El nivel de evidencia es L5.

**Para avanzar se necesita:**
- Datos del mecanismo de acción del fármaco
- Definir con precisión el trastorno postbacteriano y su relación con la acción antibacteriana local
- Estudios preclínicos o clínicos que evalúen directamente esta indicación
- Revisión del prospecto de los productos autorizados (advertencias y contraindicaciones)
- Verificar la viabilidad de la vía de administración tópica para esta indicación

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: acetic acid prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c1c28375-9b03-4590-9d39-ab28403da93d) |
| 2026-12-01 | «comercializado en España en colodión» → figura en CIMA en colodión | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

