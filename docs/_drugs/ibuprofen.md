---
layout: default
title: Ibuprofen
parent: Solo predicción del modelo (L5)
nav_order: 400
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
monitor_inn: "Ibuprofen"
predicted_indications: ["acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "myosclerosis", "brachyolmia", "brachydactyly-syndactyly syndrome", "pseudoachondroplasia", "colobomatous microphthalmia-rhizomelic dysplasia syndrome"]
description: "Ibuprofen: nueva indicación predicha, Displasia acromesomélica, tipo Hunter-Thompson (acromesomelic dysplasia, Hunter-Thompson type) (nivel de evidencia L5). Indicación original: No consta en los dat…"
---

# Ibuprofen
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

## Ibuprofen: Displasia acromesomélica, tipo Hunter-Thompson (acromesomelic dysplasia, Hunter-Thompson type)
{: .text-alpha }

## Resumen en Una Frase

Ibuprofeno es un antiinflamatorio no esteroideo (AINE) utilizado ampliamente por su acción analgésica y antipirética, con indicaciones originales como artritis reumatoide, artrosis, cefalea y artropatías.
El modelo TxGNN predice que podría ser efectivo para **displasia acromesomélica tipo Hunter-Thompson**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Displasia acromesomélica, tipo Hunter-Thompson (acromesomelic dysplasia, Hunter-Thompson type) |
| Puntaje de Predicción TxGNN | 0.9974 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 16; autorizadas no comercializadas: 1; revocadas o suspendidas: 3) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Ibuprofen (traducción no oficial): «El ibuprofeno tiene propiedades analgésicas, antiinflamatorias y antipiréticas. El mecanismo de acción de CALDOLOR, al igual que el de otros AINE, no se conoce por completo, pero implica la inhibición de la ciclooxigenasa (COX-1 y COX-2).» Texto original en inglés: "Ibuprofen has analgesic, anti-inflammatory, and antipyretic properties. The mechanism of action of CALDOLOR, like that of other NSAIDs, is not completely understood but involves inhibition of cyclooxygenase (COX-1 and COX-2)." ([DailyMed: Caldolor (ibuprofen) prescribing information, Cumberland Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1eaa7790-f1a1-4f51-b10a-cbbaf033f684), versión del 2026-01-29; consultado el 2026-11-19). Según la información conocida, ibuprofeno es un inhibidor no selectivo de la ciclooxigenasa (COX-1 y COX-2), y su eficacia en artritis reumatoide, artrosis y otras artropatías está bien establecida.

La displasia acromesomélica tipo Hunter-Thompson es una displasia esquelética rara causada por variantes de pérdida de función en CDMP1/GDF5 (vía de señalización BMP). No se aprecia un vínculo mecanístico plausible entre la inhibición de COX y la señalización de GDF5, ni una forma de corregir la displasia esquelética con ibuprofeno.

El puntaje alto del modelo (0.9974) probablemente es un artefacto del modelo TxGNN (aprendizaje profundo), derivado de anotaciones fenotípicas musculoesqueléticas compartidas con las indicaciones originales (artritis y artropatía). En el mejor de los casos, ibuprofeno podría ofrecer analgesia sintomática para el dolor articular, lo cual no constituye modificación de la enfermedad.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

Los textos de indicación aprobada no están disponibles en los datos compilados.

<!-- review:begin es-lic-20261105-ibuprofen-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Se muestran 5 de las 20 autorizaciones vigentes (todas de monofármaco; ninguna cancelada). Los textos de indicación aprobada no están disponibles en los datos compilados." Eliminado: afirmaba que el medicamento no está autorizado o comercializado en España, o que sus autorizaciones están revocadas o suspendidas, lo que no coincide con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-ibuprofen-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 90114 | IBUPROFENO COMBIX 400 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Combix S.L.U. | Comercializada |
| 68200 | IBUFARMALID 400 mg SUSPENSION ORAL | SUSPENSIÓN ORAL | Farmalider S.A. | Comercializada |
| 80719 | ESPIDIFEN 600 MG GRANULADO PARA SOLUCION ORAL SABOR COLA-LIMON | GRANULADO PARA SOLUCIÓN ORAL | Zambon S.A.U. | Comercializada |
| 64030 | IBUPROFENO MABO 50 MG/G GEL | GEL | Mabo Farma S.A. | Comercializada |
| 69343 | IBUPROFENO (ARGININA) STADA 600 mg GRANULADO PARA SOLUCION ORAL EFG | GRANULADO PARA SOLUCIÓN ORAL | Laboratorio Stada S.L. | Comercializada |
| 90651 | DALSYDOL RAPID 400 MG CAPSULAS BLANDAS | CÁPSULA BLANDA | Viatris Healthcare Limited | Comercializada |
| 82804 | IBUPROFENO FARMALID 600 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Farmalider S.A. | Comercializada |
| 82405 | IBUPROFENO WINADOL 200 MG SUSPENSION ORAL | SUSPENSIÓN ORAL | Farmalider S.A. | Comercializada |
| 61610 | NEOBRUFEN 600 mg GRANULADO EFERVESCENTE | GRANULADO EFERVESCENTE | Viatris Healthcare Limited | Comercializada |
| 67918 | IBUPROFENO KERN PHARMA 600 mg GRANULADO EFERVESCENTE EFG | GRANULADO EFERVESCENTE | Kern Pharma S.L. | Comercializada |

Se muestran 10 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-ibuprofen-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de IBUPROFENO TARBIS 600 mg COMPRIMIDOS RECUBIERTOS CON PELÍCULA EFG (número de registro 66298), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> En adultos y adolescentes a partir de 14 años:
> - Tratamiento sintomático de la fiebre.
> - Tratamiento del dolor de intensidad leve a moderado incluida la migraña.
> - Tratamiento sintomático de: artritis (incluyendo la artritis reumatoide juvenil), artrosis, espondilitis anquilosante y de la inflamación no reumática.
> - Alivio de la sintomatología en la dismenorrea primaria

Fuente: [IBUPROFENO TARBIS 600 mg COMPRIMIDOS RECUBIERTOS CON PELÍCULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/66298/FT_66298.html), sección 4.1 Indicaciones terapéuticas; número de registro 66298; ficha técnica actualizada: 2026-12-15; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-ibuprofen-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento** (no proceden del texto del prospecto): hipertensión, insuficiencia hepática, hepatopatía, enfermedad renal, úlcera péptica, enfermedad inflamatoria intestinal, trombocitopenia, trastornos de la coagulación, ictus y trastornos cerebrovasculares, infarto de miocardio, epilepsia, EPOC, diabetes mellitus y cetoacidosis diabética, lupus eritematoso sistémico, hipotiroidismo, enfermedad de la vesícula biliar, hipertrofia prostática benigna, hipotensión, déficit de potasio y abuso/dependencia de sustancias.
- **Interacciones y dianas farmacológicas**: los datos compilados describen dianas farmacológicas (COX-1, COX-2, PPAR-γ, ASIC1, SMCT1 y el transportador de aminoácidos acoplado a protones 1), no interacciones con otros medicamentos con nivel de gravedad definido.
- **Exposición prenatal**: para síndromes malformativos congénitos como el síndrome braquidactilia-sindactilia, la exposición prenatal a AINE es en sí misma una preocupación de seguridad.

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo (L5), sin ensayos clínicos ni literatura, y no existe un vínculo mecanístico plausible entre la inhibición de COX y la señalización GDF5/BMP. Lo más probable es que el puntaje elevado sea un artefacto del modelo TxGNN (aprendizaje profundo).

**Para avanzar se necesita:**
- Datos del mecanismo de acción confirmados desde DrugBank
- Advertencias y contraindicaciones oficiales de los prospectos de la AEMPS
- Estudios preclínicos o de mecanismo que sustenten un efecto sobre la señalización GDF5/BMP
- Si se considera, evaluar el uso solo como analgesia sintomática (cuidado de soporte), no como reposicionamiento modificador de la enfermedad

**Otras predicciones del modelo (todas L5, Hold):** síndrome de braquiolmia-amelogénesis imperfecta, miosclerosis, braquiolmia, síndrome de braquidactilia-sindactilia, pseudoacondroplasia y síndrome de microftalmia colobomatosa-displasia rizomélica. Ninguna cuenta con ensayos ni literatura, y en todas el vínculo mecanístico es indirecto o inexistente.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Se muestran 5 de las 20 autorizaciones vigentes (todas de monofármaco; ninguna cancelada)" | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Caldolor (ibuprofen) prescribing information, Cumberland Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1eaa7790-f1a1-4f51-b10a-cbbaf033f684) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de IBUPROFENO TARBIS 600 mg COMPRIMIDOS RECUBIERTOS CON PELÍCULA EFG | Sección con fuente añadida | [IBUPROFENO TARBIS 600 mg COMPRIMIDOS RECUBIERTOS CON PELÍCULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/66298/FT_66298.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

