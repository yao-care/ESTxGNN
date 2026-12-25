---
layout: default
title: Aztreonam
parent: Solo predicción del modelo (L5)
nav_order: 85
evidence_level: L5
indication_count: 10
monitor_inn: "AZTREONAM"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "gonococcal urethritis", "Ureaplasma urethritis", "blood group incompatibility", "premalignant hematological system disease", "epiglottitis", "monoclonal gammopathy", "xanthogranulomatous pyelonephritis"]
last_modified_at: 2026-12-25
description: "Aztreonam: nueva indicación predicha, hiperamilasemia (hyperamylasemia) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 2 (comercializadas: 2)"
---

# Aztreonam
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

## Aztreonam: monobactámico antibacteriano (inhibidor de la síntesis de pared celular) → hiperamilasemia (hyperamylasemia)
{: .text-alpha }

## Resumen en Una Frase

Aztreonam es un antibiótico monobactámico activo frente a bacterias gramnegativas que consta en los datos de CIMA (AEMPS) en formas inyectable e inhalada.
El modelo TxGNN predice que podría ser efectivo para **hiperamilasemia (hyperamylasemia)**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; se trata únicamente de una predicción del modelo.

<!-- review:begin es-lic-20261201s-aztreonam-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Aztreonam es un antibiótico monobactámico activo frente a bacterias gramnegativas, comercializado en España en formas inyectable e inhalada." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-aztreonam-1 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | hiperamilasemia (hyperamylasemia) |
| Puntaje de Predicción TxGNN | 0,9973 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 2) |
| Número de Autorizaciones | 2 (comercializadas: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Aztreonam (traducción no oficial): «Aztreonam es un agente bactericida que actúa mediante la inhibición de la síntesis de la pared celular bacteriana. Aztreonam tiene actividad en presencia de algunas betalactamasas, tanto penicilinasas como cefalosporinasas, de bacterias gramnegativas y grampositivas.» Texto original en inglés: "Aztreonam is a bactericidal agent that acts by inhibition of bacterial cell wall synthesis. Aztreonam has activity in the presence of some beta-lactamases, both penicillinases and cephalosporinases, of Gram-negative and Gram-positive bacteria." ([DailyMed: aztreonam prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d4500795-3b07-4a7d-b432-73cafbb3dbc6), versión del 2024-06-03; consultado el 2026-11-19). Según la información conocida, aztreonam es un monobactámico que inhibe la síntesis de la pared celular bacteriana al unirse a la proteína fijadora de penicilina 3 (PBP3) en bacterias gramnegativas.

La hiperamilasemia es un hallazgo de laboratorio (elevación de amilasa en sangre) que suele tener causas no infecciosas, pancreáticas o salivales. No se identifica un vínculo mecanístico plausible entre la acción antibacteriana de aztreonam y esta condición.

Por tanto, el puntaje elevado (0,9973) refleja una predicción basada en el modelo, sin datos clínicos que la sustenten. Debe interpretarse con mucha cautela.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 09543002 | CAYSTON 75 mg POLVO Y DISOLVENTE PARA SOLUCION PARA INHALACION POR NEBULIZADOR | POLVO PARA SOLUCIÓN PARA INHALACIÓN POR NEBULIZADOR | Gilead Sciences Ireland Unlimited Company | Comercializada |
| 57781 | AZACTAM 1g POLVO PARA SOLUCION INYECTABLE | POLVO PARA SOLUCIÓN INYECTABLE | Galenicum Derma S.L.U. | Comercializada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-aztreonam-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de AZACTAM 1g POLVO PARA SOLUCION INYECTABLE (número de registro 57781), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Azactam está indicado en el tratamiento de las siguientes infecciones causadas por microorganismos sensibles (ver sección 5.1):
> - Infecciones del tracto urinario (complicadas y no complicadas) incluyendo pielonefritis, cistitis inicial y recurrente) y bacteriuria asintomática.
> - Infecciones del tracto respiratorio inferior, incluyendo neumonía y bronquitis. En el tratamiento de exacerbaciones pulmonares agudas en pacientes con fibrosis quística, generalmente se nota una mejora clínica.
> - Infecciones de la piel y de los tejidos blandos incluyendo aquellas asociadas con heridas post-operatorias, úlceras y quemaduras.
> - Infecciones de los huesos y las articulaciones.
> - Infecciones intraabdominales, incluyendo peritonitis.
> - Infecciones ginecológicas, incluyendo enfermedad inflamatoria pélvica, endometritis y celulitis pélvica.
> - Gonorrea (infecciones urogenitales o anorrectales no complicadas por cepas de N. gonorrhoeae que produzcan o no betalactamasas).

Fuente: [AZACTAM 1g POLVO PARA SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/57781/FT_57781.html), sección 4.1 Indicaciones terapéuticas; número de registro 57781; ficha técnica actualizada: 2025-07-31; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-aztreonam-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se han identificado 27 interacciones en total. Las de nivel moderado incluyen ácido picosulfúrico, dicumarol y warfarina (posible efecto sobre la anticoagulación; se recomienda vigilancia). Otras interacciones registradas, sin nivel de gravedad clasificado, incluyen vancomicina, amikacina, anfotericina B, tacrolimus, heparina, metronidazol y fluconazol, entre otros.

Para el resto de la información de seguridad (advertencias y contraindicaciones), consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción carece de ensayos clínicos, literatura y vínculo mecanístico plausible; el puntaje alto del modelo no es suficiente por sí solo para avanzar.

**Para avanzar se necesita:**
- Una hipótesis biológica que explique cómo un antibacteriano podría influir en la hiperamilasemia
- Datos de mecanismo de acción detallados
- Revisión del prospecto (advertencias y contraindicaciones) de las autorizaciones españolas
- Estudios preclínicos o clínicos que evalúen directamente esta indicación antes de cualquier consideración de desarrollo

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: aztreonam prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d4500795-3b07-4a7d-b432-73cafbb3dbc6) |
| 2026-12-01 | «comercializado en inyectable e inhalado» → consta en CIMA | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de AZACTAM 1g POLVO PARA SOLUCION INYECTABLE | Sección con fuente añadida | [AZACTAM 1g POLVO PARA SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/57781/FT_57781.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

