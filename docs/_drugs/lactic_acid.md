---
layout: default
title: Lactic Acid
parent: Solo predicción del modelo (L5)
nav_order: 444
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
monitor_inn: "lactic acid"
predicted_indications: ["atypical coarctation of aorta", "aortic malformation", "non-syndromic esophageal malformation", "amenorrhea (disease)", "dry eye syndrome"]
description: "Lactic Acid: nueva indicación predicha, Coartación atípica de la aorta (atypical coarctation of aorta) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 3 (comercializadas: 2)"
---

# Lactic Acid
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **5** 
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

## Lactic Acid: Coartación atípica de la aorta (atypical coarctation of aorta)
{: .text-alpha }

## Resumen en Una Frase

El ácido láctico es un metabolito endógeno que consta en los datos de CIMA (AEMPS) en preparados tópicos (colodión y pomada), y las fichas disponibles no detallan su indicación aprobada.
El modelo TxGNN predice que podría ser efectivo para **coartación atípica de la aorta**, pero no hay **ningún ensayo clínico** ni **publicaciones** que respalden esta predicción concreta.
La predicción se basa únicamente en el modelo computacional.

<!-- review:begin es-lic-20261201s-lactic_acid-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "El ácido láctico es un metabolito endógeno que se comercializa en España en preparados tópicos (colodión y pomada), y las fichas disponibles no detallan su indicación aprobada." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-lactic_acid-1 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Coartación atípica de la aorta (atypical coarctation of aorta) |
| Puntaje de Predicción TxGNN | 0.9959 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 3; revocadas o suspendidas: 1) |
| Número de Autorizaciones | 3 (comercializadas: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Lactic Acid es (traducción no oficial): «Agente reductor del pH». Texto original en inglés: "pH lowering agent" ([ChEMBL CHEMBL1200559 (lactic acid): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200559), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, el ácido láctico es un metabolito endógeno que en España se utiliza en productos dermatológicos tópicos (colodión y pomada, por ejemplo para verrugas y callosidades). Mecanísticamente no se identifica un vínculo que lo haga aplicable a una malformación vascular estructural.

La puntuación del modelo TxGNN (aprendizaje profundo) (0.9959) puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica ni farmacológica. La coartación de aorta se trata de forma quirúrgica o mediante stent, no con un fármaco sistémico de molécula pequeña. Por ello, esta predicción debe considerarse especulativa.

Para contexto, el modelo también predijo otras indicaciones, todas con nivel L5 y recomendación Hold: malformación aórtica (0.9935), malformación esofágica no sindrómica (0.9923), amenorrea (0.9916) y síndrome de ojo seco (0.9913). De ellas, el ojo seco es la biológicamente más plausible, aunque sigue siendo solo una predicción: la literatura recuperada se refiere a probióticos (productores de ácido láctico) y no evalúa el ácido láctico como tratamiento.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para la coartación atípica de la aorta.

Como referencia, para la segunda indicación predicha (malformación aórtica) se recuperaron publicaciones, pero ninguna evalúa el ácido láctico como tratamiento. Tratan sobre metabolismo de la pared aórtica en aterosclerosis experimental (animal), cirugía cardíaca pediátrica, stents y dispositivos biodegradables de poli-L-láctico, y biomarcadores perioperatorios. Es probable que se trate de un artefacto de la búsqueda bibliográfica.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 55796 | ANTIVERRUGAS ISDIN COLODION | COLODIÓN | Isdin S.A. | Comercializada |
| 57626 | VERUFIL COLODIÓN | SOLUCIÓN CUTÁNEA | Laboratorio Stada S.L. | Comercializada |
| 08690 | CALLICIDA NAION POMADA | POMADA | Industrias Farmaceuticas Puerto Galiano S.A. | Revocada |

Se muestran las 3 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 17 interacciones potenciales.
  - **Moderadas (10)**: doxiciclina, ácido acetilsalicílico, tetraciclina, minociclina, efedrina, efedrina (nasal), pseudoefedrina, demeclociclina, oxitetraciclina y salicilato sódico.
  - **Menores (7)**: clorpropamida, tolazamida, glipizida, gliburida, acetohexamida, tolbutamida y metotrexato.

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción tiene un puntaje alto en el modelo, pero carece de ensayos clínicos, literatura pertinente y vínculo mecanístico plausible (nivel L5). Además, la coartación de aorta es una malformación estructural de manejo quirúrgico o intervencionista.

**Para avanzar se necesita:**
- Datos del mecanismo de acción del ácido láctico
- Textos de indicación aprobada y advertencias/contraindicaciones de los prospectos de AEMPS
- Evidencia preclínica o clínica directa que relacione el ácido láctico con la patología predicha
- Análisis de compatibilidad de vía de administración (los productos actuales son tópicos y la indicación predicha requeriría otra vía)
- Valorar priorizar otras indicaciones predichas, como el síndrome de ojo seco, tras una revisión de plausibilidad

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL1200559 (lactic acid): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200559) |
| 2026-12-01 | «se comercializa en colodión y pomada» → consta en CIMA | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

