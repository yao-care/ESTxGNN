---
layout: default
title: Cabotegravir
parent: Solo predicción del modelo (L5)
nav_order: 131
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
description: "Cabotegravir: nueva indicación predicha, Artritis reumatoide (nivel de evidencia L5). Indicación original: No disponible en los datos de la licencia (el fármaco es un inhibidor…"
monitor_inn: "CABOTEGRAVIR"
predicted_indications: ["rheumatoid arthritis", "sclerosing cholangitis", "bronchitis", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "severe nonproliferative diabetic retinopathy"]
---

# Cabotegravir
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

## Cabotegravir: De Indicación Original No Especificada a Artritis Reumatoide
{: .text-alpha }

## Resumen en Una Frase

Cabotegravir es un fármaco antirretroviral comercializado en España (Apretude y Vocabria), cuyo texto de indicación aprobada no figura en los datos compilados para este informe.
El modelo TxGNN predice que podría ser efectivo para **artritis reumatoide**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta predicción: se trata de una predicción exclusivamente computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los datos de la licencia (el fármaco es un inhibidor de la integrasa del VIH-1) |
| Nueva Indicación Predicha | Artritis reumatoide |
| Puntaje de Predicción TxGNN | 0.9945 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 4 de 4) |
| Número de Autorizaciones | 4 (comercializadas: 4) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Cabotegravir (traducción no oficial): «El cabotegravir es un fármaco antirretroviral contra el VIH-1. […] El cabotegravir inhibe la integrasa del VIH al unirse al sitio activo de la integrasa y bloquear el paso de transferencia de cadena de la integración del ácido desoxirribonucleico (ADN) retroviral, que es esencial para el ciclo de replicación del VIH. El valor medio de la concentración inhibitoria del 50% (IC 50 ) del cabotegravir en un ensayo de transferencia de cadena con integrasa recombinante purificada del VIH-1 fue de 3,0 nM.» Texto original en inglés: "Cabotegravir is an HIV-1 antiretroviral drug. […] Cabotegravir inhibits HIV integrase by binding to the integrase active site and blocking the strand transfer step of retroviral deoxyribonucleic acid (DNA) integration that is essential for the HIV replication cycle. The mean 50% inhibitory concentration (IC 50 ) value of cabotegravir in a strand transfer assay using purified recombinant HIV-1 integrase was 3.0 nM." ([DailyMed: Vocabria (cabotegravir sodium) prescribing information, ViiV Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=66d450fb-cca4-476c-b0c7-c0730e3e4cf3), versión del 2025-04-11; consultado el 2026-11-19). Según la información conocida, cabotegravir es un inhibidor de la transferencia de cadena de la integrasa (INSTI) del VIH-1. Su diana es la integrasa viral, que no tiene homólogo humano implicado en la inflamación articular autoinmune.

Por tanto, **no existe un vínculo mecanístico establecido** entre cabotegravir y la artritis reumatoide. El puntaje alto (0.9945) proviene del modelo TxGNN (deep learning) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica; no está respaldado por ningún ensayo ni publicación. La similitud con la indicación original está pendiente de evaluar, así como la compatibilidad de vías de administración.

Otras predicciones del modelo (colangitis esclerosante, bronquitis, síndrome de displasia rizomélica con microftalmia colobomatosa y retinopatía diabética no proliferativa grave) tampoco cuentan con evidencia clínica ni mecanismo plausible, y se mantienen en nivel L5 con recomendación Hold.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1231760002 | APRETUDE 600 MG SUSPENSION INYECTABLE DE LIBERACION PROLONGADA | SUSPENSION INYECTABLE DE LIBERACION PROLONGADA | Viiv Healthcare B.V. | Comercializada |
| 1201481001 | VOCABRIA 30 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Viiv Healthcare B.V. | Comercializada |
| 1231760001 | APRETUDE 30 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Viiv Healthcare B.V. | Comercializada |
| 1201481003 | VOCABRIA 600 mg SUSPENSION INYECTABLE DE LIBERACION PROLONGADA | SUSPENSION INYECTABLE DE LIBERACION PROLONGADA | Viiv Healthcare B.V. | Comercializada |

Se muestran las 4 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Las autorizaciones de la tabla son de monofármaco y pertenecen a Viiv Healthcare B.V.

<!-- review:begin es-lic-20261201s-cabotegravir-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Todas las autorizaciones están vigentes, son de monofármaco y pertenecen a Viiv Healthcare B.V." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-cabotegravir-1 -->

<!-- review:begin es-lsmpc-20261225-cabotegravir-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de VOCABRIA 30 MG COMPRIMIDOS RECUBIERTOS CON PELICULA (número de registro 1201481001), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Vocabria comprimidos está indicado, en combinación con rilpivirina comprimidos, para el tratamiento a corto plazo de la infección por el virus de la inmunodeficiencia humana tipo 1 (VIH-1) en adultos y adolescentes (de al menos 12 años de edad y con un peso de al menos 35 kg), que están virológicamente suprimidos (ARN del VIH-1 &lt;50 copias/ml) en un tratamiento antirretroviral estable, sin evidencia actual o previa de resistencia a, y sin fracaso virológico previo con, inhibidores de la transcriptasa inversa no nucleósidos (ITINN) e inhibidores de la integrasa (INI) (ver secciones 4.2, 4.4 y 5.1) para:
> - Inducción oral para evaluar la tolerabilidad de Vocabria y rilpivirina antes de la administración de cabotegravir inyectable más rilpivirina inyectable.
> - Terapia oral para adultos y adolescentes que no podrán recibir la dosis planificada de cabotegravir inyectable más rilpivirina inyectable.

Fuente: [VOCABRIA 30 MG COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1201481001/FT_1201481001.html), sección 4.1 Indicaciones terapéuticas; número de registro 1201481001; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-cabotegravir-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas** (7 interacciones de nivel moderado, según DDInter): carbonato de calcio, hidróxido de aluminio, carbonato de magnesio, hidróxido de magnesio, óxido de magnesio, bicarbonato de sodio y citrato de sodio. Todas corresponden a antiácidos o agentes con cationes polivalentes; conviene revisar en el prospecto la pauta de separación de tomas.

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción es puramente computacional (L5), sin ensayos clínicos ni literatura, y sin vínculo mecanístico plausible entre un inhibidor de la integrasa del VIH y la artritis reumatoide.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de AEMPS (advertencias, contraindicaciones e indicaciones aprobadas), lo que actualmente impide el cribado de seguridad
- Completar los datos del mecanismo de acción desde DrugBank
- Realizar una búsqueda sistemática de literatura y ensayos preclínicos que justifiquen un posible mecanismo en artritis reumatoide
- Evaluar la compatibilidad de vías de administración y la similitud con la indicación original

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Vocabria (cabotegravir sodium) prescribing information, ViiV Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=66d450fb-cca4-476c-b0c7-c0730e3e4cf3) |
| 2026-12-01 | «todas vigentes» → sin estado | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de VOCABRIA 30 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | Sección con fuente añadida | [VOCABRIA 30 MG COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1201481001/FT_1201481001.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

