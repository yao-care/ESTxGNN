---
layout: default
title: Degarelix
parent: Solo predicción del modelo (L5)
nav_order: 231
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Degarelix: nueva indicación predicha, Hipertricosis (nivel de evidencia L5). Indicación original: No disponible en los datos de la licencia AEMPS (texto de indicación…"
monitor_inn: "DEGARELIX"
predicted_indications: ["hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "syndrome with a Dandy-Walker malformation as major feature", "malformation syndrome with odontal and/or periodontal component", "isolated genetic hair shaft abnormality", "allergic urticaria", "cold urticaria", "familial male-limited precocious puberty", "centra precocious puberty 1", "familial isolated trichomegaly"]
---

# Degarelix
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

## Degarelix: De Cáncer de Próstata (indicación original no registrada en los datos) a Hipertricosis
{: .text-alpha }

## Resumen en Una Frase

Degarelix es un antagonista del receptor de GnRH comercializado en España como Firmagon, y los datos compilados para este informe no incluyen el texto de su indicación aprobada.
El modelo TxGNN predice que podría ser efectivo para **hipertricosis**, pero **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata únicamente de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los datos de la licencia AEMPS (texto de indicación vacío) |
| Nueva Indicación Predicha | Hipertricosis |
| Puntaje de Predicción TxGNN | 0,9999 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 2) |
| Número de Autorizaciones | 2 (comercializadas: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Degarelix (traducción no oficial): «El degarelix es un antagonista del receptor de GnRH. Se une de forma reversible a los receptores hipofisarios de GnRH, lo que reduce la liberación de gonadotropinas y, en consecuencia, de testosterona.» Texto original en inglés: "Degarelix is a GnRH receptor antagonist. It binds reversibly to the pituitary GnRH receptors, thereby reducing the release of gonadotropins and consequently testosterone." ([DailyMed: Firmagon (degarelix) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ab11dd8a-0fd9-4013-89ab-e114557c7e4b), versión del 2024-01-30; consultado el 2026-11-19). Según la información conocida, degarelix es un antagonista del receptor de GnRH: bloquea la señal hipotalámica-hipofisaria, reduce la secreción de LH y FSH y, con ello, los andrógenos gonadales. Este tipo de fármaco se utiliza en patologías dependientes de andrógenos.

La relación con la hipertricosis es **débil**. A diferencia del hirsutismo, la hipertricosis generalmente no depende de los andrógenos. La supresión androgénica solo podría influir en el crecimiento del vello en subtipos sensibles a los andrógenos. La puntuación de 0,9999 proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica; no hay ensayos ni literatura que la respalden.

Las demás predicciones del modelo tampoco muestran un vínculo farmacológico sólido. Las dos de mayor relevancia biológica, la pubertad precoz familiar limitada al varón y la pubertad precoz central, se consideran únicamente preguntas de investigación. En la primera el mecanismo va en contra del beneficio, porque la mutación activadora de LHCGR actúa por debajo del bloqueo de GnRH. En la segunda hay coherencia mecanística, pero no existen datos pediátricos y degarelix es una formulación depot desarrollada para adultos. En la urticaria alérgica, la asociación podría reflejar un efecto adverso y no un beneficio.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 08504002 | FIRMAGON 120 mg POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE | POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE | Ferring Pharmaceuticals A/S | Comercializada |
| 08504001 | FIRMAGON 80 mg POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE | POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE | Ferring Pharmaceuticals A/S | Comercializada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-degarelix-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de FIRMAGON 80 mg POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE (número de registro 08504001), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> FIRMAGON es un antagonista de la hormona liberadora de gonadotropinas (GnRH) indicado para
> - el tratamiento de pacientes varones adultos con cáncer de próstata avanzado hormono‑dependiente:
> - el tratamiento del cáncer de próstata hormonodependiente localizado y localmente avanzado de alto riesgo en combinación con radioterapia.
> - tratamiento neoadyuvante previo a la radioterapia en pacientes con cáncer de próstata localizado o localmente avanzado de alto riesgo.

Fuente: [FIRMAGON 80 mg POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/08504001/FT_08504001.html), sección 4.1 Indicaciones terapéuticas; número de registro 08504001; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-degarelix-1 -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Terapia hormonal (antagonista de GnRH); no es un citotóxico convencional |
| Riesgo de Mielosupresión | Consultar las advertencias y precauciones del prospecto |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Consultar el prospecto; según las contraindicaciones del grafo de conocimiento, considerar QT/electrolitos (potasio) y función hepática |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento** (no proceden del texto del prospecto): síndrome de QT largo (incluido el familiar), torsades de pointes, enfermedad hepática, enfermedad de la vesícula biliar y deficiencia de potasio.
- **Interacciones farmacológicas** (100 registradas; se muestran las principales):
  - **Mayores**: cisaprida, dolasetrón (riesgo de prolongación del QT).
  - **Moderadas**: claritromicina, levofloxacino, ondansetrón, granisetrón, palonosetrón, famotidina, loperamida y diversos laxantes/purgantes (bisacodilo, ácido picosulfúrico, polietilenglicol, aceite de ricino, lactulosa, lactitol, glicerina, citrato e hidróxido de magnesio, aceite mineral).
  - **Menores**: metronidazol.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en la puntuación del modelo (nivel L5), sin ensayos ni literatura, y el vínculo mecanístico con la hipertricosis es débil. Además, faltan los datos de seguridad del prospecto, lo que impide avanzar al cribado de seguridad.

**Para avanzar se necesita:**
- Descargar y analizar el prospecto de AEMPS (advertencias, contraindicaciones e indicación aprobada).
- Obtener el mecanismo de acción detallado desde DrugBank.
- Revisión de la literatura sobre antagonistas de GnRH en trastornos del crecimiento del vello, para comprobar si existe un subtipo sensible a andrógenos.
- Si se desea explorar alguna línea, priorizar como preguntas de investigación la pubertad precoz central y la pubertad precoz familiar limitada al varón, con evaluación de seguridad (QT, electrolitos) y de formulación pediátrica.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Firmagon (degarelix) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ab11dd8a-0fd9-4013-89ab-e114557c7e4b) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de FIRMAGON 80 mg POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE | Sección con fuente añadida | [FIRMAGON 80 mg POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/08504001/FT_08504001.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

