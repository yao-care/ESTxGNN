---
layout: default
title: Ioversol
parent: Solo predicción del modelo (L5)
nav_order: 428
evidence_level: L5
indication_count: 9
monitor_inn: "IOVERSOL"
predicted_indications: ["osteoarthritis", "rheumatoid arthritis", "brachyolmia", "hemoglobinopathy", "brachyolmia-amelogenesis imperfecta syndrome", "acromesomelic dysplasia, Hunter-Thompson type", "myosclerosis", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "alopecia"]
last_modified_at: 2026-12-25
description: "Ioversol: nueva indicación predicha, Osteoartritis (nivel de evidencia L5). Indicación original: No disponible en los datos compilados (los textos de indicación de la…"
---

# Ioversol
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

## Ioversol: De Indicación Original No Registrada a Osteoartritis
{: .text-alpha }

## Resumen en Una Frase

Ioversol es un medio de contraste yodado no iónico comercializado en España (marca Optiray), pero los datos compilados para este informe no incluyen el texto de su indicación aprobada.
El modelo TxGNN predice que podría ser efectivo para **osteoartritis**, pero no hay ensayos clínicos del propio ioversol y solo **1 publicación** relacionada, que estudia una embolización con aceite etiodizado (no ioversol).
La predicción debe considerarse puramente computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los datos compilados (los textos de indicación de las autorizaciones están vacíos) |
| Nueva Indicación Predicha | Osteoartritis |
| Puntaje de Predicción TxGNN | 0,9963 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 6 de 8; revocadas o suspendidas: 2) |
| Número de Autorizaciones | 8 (comercializadas: 6) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Ioversol (traducción no oficial): «La inyección intravascular de ioversol opacifica los vasos situados en el trayecto del flujo del medio de contraste, lo que permite la visualización radiográfica de las estructuras internas hasta que se produce una hemodilución significativa. El ioversol puede visualizarse en el parénquima renal entre 30 y 60 segundos después de una inyección intravenosa rápida.» Texto original en inglés: "Intravascular injection of ioversol opacifies those vessels in the path of the flow of the contrast medium, permitting radiographic visualization of the internal structures until significant hemodilution occurs. Ioversol may be visualized in the renal parenchyma within 30 to 60 seconds following rapid intravenous injection." ([DailyMed: Optiray 320 (ioversol) prescribing information, Liebel-Flarsheim Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6cb6ca5f-b249-49b0-a9eb-8aa583da7c74), versión del 2025-12-29; consultado el 2026-11-19). Según la información conocida, ioversol es un medio de contraste yodado no iónico de uso diagnóstico por imagen, sin actividad farmacológica antiinflamatoria o condroprotectora conocida.

La única publicación vinculada (LipioJoint-1, PMID 38102013) estudia la embolización de arterias geniculares con una emulsión de aceite etiodizado (Lipiodol), no con ioversol. Cualquier conexión es indirecta, como mucho a través del papel de los contrastes yodados en procedimientos de imagen o embolización.

El puntaje alto de TxGNN (0,9963) es una predicción computacional del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades articulares relacionadas, no evidencia biológica; no refleja un mecanismo terapéutico plausible para ioversol. Como ningún estudio citado aborda directamente ioversol en osteoartritis, el nivel de evidencia es L5.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [38102013](https://pubmed.ncbi.nlm.nih.gov/38102013/) | 2024 | Ensayo clínico (procedimiento intervencionista; no evalúa ioversol) | Diagnostic and Interventional Imaging | Evalúa la seguridad y eficacia de la embolización transitoria de arterias geniculares con una emulsión de aceite etiodizado en osteoartritis de rodilla. No estudia ioversol. |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 62068 | OPTIRAY 300 mg/ml SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Guerbet | Comercializada |
| 62069 | OPTIRAY 350 mg/ml SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Guerbet | Comercializada |
| 62067 | OPTIRAY ULTRAJECT 350 mg/ml SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Guerbet | Comercializada |
| 60714 | OPTIRAY ULTRAJECT 320 mg/ml SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Guerbet | Comercializada |
| 62070 | OPTIRAY ULTRAJECT 300 mg/ml SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Guerbet | Comercializada |
| 58469 | OPTIRAY 320 mg/ml SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Guerbet | Comercializada |
| 60713 | OPTIRAY ULTRAJECT 240 mg/ml SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Guerbet | Revocada |
| 58468 | OPTIRAY 240 mg/ml SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Guerbet | Revocada |

Se muestran las 8 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Entre las autorizaciones figuran 58469 (OPTIRAY 320 mg/ml), 60713 y 58468; el estado de cada una figura en la tabla. Todas son del titular Guerbet.

<!-- review:begin es-lic-20261124b-ioversol-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Se muestran 5 de las 8 autorizaciones; las otras 3 son: 58469 (OPTIRAY 320 mg/ml, vigente) y dos canceladas (60713 y 58468)." Corregido: la frase hablaba de autorizaciones que no figuraban en la tabla anterior (por ejemplo, «la sexta», «las restantes» u «otras»). La tabla de Información de Mercado en España se genera desde el 2026-11-24 por programa a partir de los datos de CIMA (AEMPS) y las incluye; las cifras actuales están en el Resumen rápido. Actualizado el 2026-12-01: se retiran las cifras o el estado de las autorizaciones escritos en el texto; el estado actual figura en el Resumen rápido y en la tabla. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261124b-ioversol-1 -->

<!-- review:begin es-lsmpc-20261225-ioversol-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de OPTIRAY 350 mg/ml SOLUCION INYECTABLE (número de registro 62069), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Este medicamento es únicamente para uso diagnóstico.
> Optiray 350 mg/ml solución inyectable está indicado en adultos para:
> - Arteriografía periférica, visceral y renal, aortografía y ventriculografía izquierda, arteriografía coronaria. Utilizando las técnicas convencionales o la técnica por sustracción digital intraarterial e intravenosa.
> - Flebografía y urografía intravenosa.
> - Tomografía computarizada (TAC) craneal y tomografía computarizada (TAC) de cuerpo completo.

Fuente: [OPTIRAY 350 mg/ml SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/62069/FT_62069.html), sección 4.1 Indicaciones terapéuticas; número de registro 62069; ficha técnica actualizada: 2026-11-24; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-ioversol-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 100 interacciones en total. Entre las principales, de nivel **Mayor**: metformina, anfotericina B (incluidas las formulaciones lipídica, de sulfato de colesterilo y liposomal), mesalazina, balsalazida, olsalazina, sulfasalazina, vancomicina, kanamicina, neomicina, estreptomicina y polimixina B. De nivel **Moderado**: manitol. Con nivel sin clasificar: atropina, famotidina, ácido acetilsalicílico, morfina y omeprazol.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el puntaje del modelo (nivel L5): no hay ensayos clínicos, la única publicación no estudia ioversol y no existe un mecanismo plausible que conecte un contraste yodado inerte con la osteoartritis.

**Para avanzar se necesita:**
- Obtener el prospecto de la AEMPS (indicaciones, advertencias y contraindicaciones)
- Datos del mecanismo de acción desde DrugBank
- Estudios preclínicos o clínicos que evalúen directamente ioversol en osteoartritis
- Confirmar que la señal del modelo no sea un artefacto del modelo TxGNN (aprendizaje profundo)

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Optiray 320 (ioversol) prescribing information, Liebel-Flarsheim Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6cb6ca5f-b249-49b0-a9eb-8aa583da7c74) |
| 2026-12-01 | Eliminado: descripción de la tabla anterior; «las otras 3 son» → «Entre las autorizaciones figuran» | Corregido (revisado el 2026-12-01; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de OPTIRAY 350 mg/ml SOLUCION INYECTABLE | Sección con fuente añadida | [OPTIRAY 350 mg/ml SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/62069/FT_62069.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

