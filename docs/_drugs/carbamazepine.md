---
layout: default
title: Carbamazepine
parent: Evidencia moderada (L3-L4)
nav_order: 143
evidence_level: L4
indication_count: 3
last_modified_at: 2026-12-25
description: "Carbamazepine: nueva indicación predicha, Neoplasia del nervio trigémino (nivel de evidencia L4). Indicación original: Epilepsia (según los datos compilados"
monitor_inn: "Carbamazepine"
predicted_indications: ["trigeminal nerve neoplasm", "beta-ketothiolase deficiency", "Rett syndrome, congenital variant"]
---

# Carbamazepine
{: .fs-9 }

Nivel de evidencia: **L4** | Indicaciones predichas: **3** 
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

## Carbamazepina: De Epilepsia a Neoplasia del Nervio Trigémino
{: .text-alpha }

## Resumen en Una Frase

La carbamazepina es un antiepiléptico originalmente utilizado para tratar la epilepsia, el trastorno bipolar y la neuralgia del trigémino.
El modelo TxGNN predice que podría ser efectivo para **neoplasia del nervio trigémino**, pero no existen ensayos clínicos y la literatura disponible (**20 publicaciones**) consiste sobre todo en casos clínicos de neuralgia secundaria a tumores, sin evidencia de efecto antitumoral.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Epilepsia (según los datos compilados; el texto de indicación aprobado en las autorizaciones españolas está vacío) |
| Nueva Indicación Predicha | Neoplasia del nervio trigémino |
| Puntaje de Predicción TxGNN | 1.0000 |
| Nivel de Evidencia | L4 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 4 de 7; revocadas o suspendidas: 3) |
| Número de Autorizaciones | 7 (comercializadas: 4) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Carbamazepine (traducción no oficial): «Tegretol ha demostrado propiedades anticonvulsivas en ratas y ratones con convulsiones inducidas eléctrica y químicamente. Parece actuar reduciendo las respuestas polisinápticas y bloqueando la potenciación postetánica. […] El metabolito principal de Tegretol, la carbamazepina-10,11-epóxido, tiene actividad anticonvulsiva, según se ha demostrado en varios modelos animales in vivo de convulsiones.» Texto original en inglés: "Tegretol has demonstrated anticonvulsant properties in rats and mice with electrically and chemically induced seizures. It appears to act by reducing polysynaptic responses and blocking the post-tetanic potentiation. […] The principal metabolite of Tegretol, carbamazepine-10,11-epoxide, has anticonvulsant activity as demonstrated in several in vivo animal models of seizures." ([DailyMed: Tegretol (carbamazepine) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8d409411-aa9f-4f3a-a52c-fbcb0c3ec053), versión del 2026-08-20; consultado el 2026-11-19). Según la información conocida, la carbamazepina actúa bloqueando los canales de sodio dependientes de voltaje, lo que explica su eficacia comprobada en epilepsia y neuralgia del trigémino.

La relación con la nueva indicación es indirecta. La literatura recuperada trata de neuralgia del trigémino secundaria a tumores (schwannoma, meningioma, quiste dermoide, lipoma, angioma, linfoma), donde la carbamazepina solo controlaría el dolor neurálgico. No hay evidencia de un efecto antineoplásico.

Por ello, el puntaje alto del modelo probablemente refleja la cercanía en la red de conocimiento con la neuralgia del trigémino (indicación original) y no una señal real de reposicionamiento para tratar el tumor. En varios casos descritos, además, la carbamazepina no controló adecuadamente el dolor o se retrasó el diagnóstico tumoral.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Se muestran las publicaciones más relevantes (de 20 recuperadas):

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [36824641](https://pubmed.ncbi.nlm.nih.gov/36824641/) | 2022 | Revisión | Acta Clin Croat | Opciones de tratamiento de la neuralgia del trigémino, que puede deberse a compresión vascular o a un proceso tumoral |
| [17997704](https://pubmed.ncbi.nlm.nih.gov/17997704/) | 2007 | Revisión | Expert Rev Neurother | Múltiples tratamientos médicos y quirúrgicos para la neuralgia del trigémino |
| [30741017](https://pubmed.ncbi.nlm.nih.gov/30741017/) | 2023 | Caso clínico | Br J Neurosurg | Linfoma primario del nervio trigémino; la carbamazepina no mejoró los síntomas |
| [25142539](https://pubmed.ncbi.nlm.nih.gov/25142539/) | 2014 | Caso clínico | Rinsho Shinkeigaku | Linfoma con diseminación perineural; mejoría inicial con carbamazepina y posterior ineficacia |
| [15235745](https://pubmed.ncbi.nlm.nih.gov/15235745/) | 2004 | Caso clínico | Arq Neuropsiquiatr | Melanoma primario de la cavidad de Meckel; dolor no aliviado con carbamazepina |
| [33989821](https://pubmed.ncbi.nlm.nih.gov/33989821/) | 2021 | Caso clínico | World Neurosurg | Meningioma petroclival con neuralgia del trigémino, resecado por abordaje de Kawase |
| [32454201](https://pubmed.ncbi.nlm.nih.gov/32454201/) | 2020 | Caso clínico/Quirúrgico | World Neurosurg | Resección endoscópica de schwannoma de la fosa pterigopalatina |
| [25433061](https://pubmed.ncbi.nlm.nih.gov/25433061/) | 2014 | Caso clínico/Revisión | No Shinkei Geka | Neuralgia por lipoma del ángulo pontocerebeloso; efectos adversos con carbamazepina |
| [3181365](https://pubmed.ncbi.nlm.nih.gov/3181365/) | 1988 | Preclínico | Exp Neurol | La carbamazepina inhibe la actividad espontánea en neuromas experimentales de rata |
| [12590697](https://pubmed.ncbi.nlm.nih.gov/12590697/) | 2003 | Caso clínico | Neurosurgery | Granuloma sarcoideo del nervio trigémino que simula un schwannoma |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 39955 | TEGRETOL 200 mg COMPRIMIDOS | COMPRIMIDO | Novartis Farmaceutica S.A. | Comercializada |
| 56232 | TEGRETOL 400 mg COMPRIMIDOS | COMPRIMIDO | Novartis Farmaceutica S.A. | Comercializada |
| 62620 | CARBAMAZEPINA NORMON 200 mg COMPRIMIDOS EFG | COMPRIMIDO | Laboratorios Normon S.A. | Comercializada |
| 62621 | CARBAMAZEPINA NORMON 400 mg COMPRIMIDOS EFG | COMPRIMIDO | Laboratorios Normon S.A. | Comercializada |
| 86377 | CARBAMAZEPINA VEGAL 200 MG COMPRIMIDOS EFG | COMPRIMIDO | Vegal Farmaceutica S.L. | Suspendida |
| 86378 | CARBAMAZEPINA VEGAL 400 MG COMPRIMIDOS EFG | COMPRIMIDO | Vegal Farmaceutica S.L. | Suspendida |
| 86376 | CARBAMAZEPINA VEGAL 100 MG COMPRIMIDOS EFG | COMPRIMIDO | Vegal Farmaceutica S.L. | Suspendida |

Se muestran las 7 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-carbamazepine-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TEGRETOL 400 mg COMPRIMIDOS (número de registro 56232), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> - Epilepsia
> Crisis epilépticas parciales con sintomatología compleja o simple (con o sin pérdida de conciencia) con o sin generalización secundaria.
> Crisis epilépticas tónico-clónicas generalizadas. Epilepsias con crisis epilépticas mixtas.

Fuente: [TEGRETOL 400 mg COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/56232/FT_56232.html), sección 4.1 Indicaciones terapéuticas; número de registro 56232; ficha técnica actualizada: 2026-09-17; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-carbamazepine-1 -->

## Consideraciones de Seguridad

Los datos de advertencias y contraindicaciones del prospecto no están disponibles; consultar el prospecto para esa información. Como referencia, el grafo de conocimiento asocia la carbamazepina con contraindicación en las siguientes condiciones (no proviene del texto del prospecto):

- **Hematológicas:** neutropenia, agranulocitosis, pancitopenia, trombocitopenia, anemia (incluida la macrocítica) y neutropenia congénita grave.
- **Cardiovasculares:** bloqueo auriculoventricular, enfermedad de la conducción cardíaca, paro cardíaco súbito, enfermedad coronaria e hipertensión.
- **Hepáticas y renales:** enfermedad hepática, enfermedad de la vesícula biliar, enfermedad renal y función renal alterada.
- **Otras:** glaucoma, hipertensión ocular, síndrome de secreción inapropiada de ADH y epilepsia de ausencia.

**Interacciones farmacológicas:** la consulta se completó sin interacciones medicamentosas clínicas. Solo se registró una asociación farmacológica con la diana FZD8 (receptor Frizzled 8), sin nivel de gravedad clínica asignado.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No hay ensayos clínicos y la literatura son casos clínicos que describen la carbamazepina como tratamiento sintomático del dolor, sin efecto antitumoral. El puntaje alto de TxGNN probablemente refleja su vínculo con la neuralgia del trigémino, no un reposicionamiento oncológico real.

**Para avanzar se necesita:**
- Datos de mecanismo de acción (MOA) que sustenten un posible efecto antitumoral.
- Estudios preclínicos que evalúen actividad antineoplásica en tumores del nervio trigémino.
- Obtener y analizar el prospecto de la AEMPS (advertencias y contraindicaciones) para el cribado de seguridad.
- Si el interés es clínico, reorientar la hipótesis hacia el control sintomático del dolor en neuralgia secundaria a tumores.

**Nota sobre otras predicciones:** las demás indicaciones predichas (convulsiones audiogénicas, epilepsia por sobresalto, convulsiones al leer, etc.) son epilepsias reflejas ya cubiertas conceptualmente por la indicación de epilepsia. Su evidencia es L4 (preclínica o indirecta) o L5 (solo predicción del modelo, p. ej., convulsiones inducidas por orgasmo, déficit de beta-cetotiolasa y síndrome de Rett variante congénita), por lo que no representan un reposicionamiento distinto.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Tegretol (carbamazepine) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8d409411-aa9f-4f3a-a52c-fbcb0c3ec053) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TEGRETOL 400 mg COMPRIMIDOS | Sección con fuente añadida | [TEGRETOL 400 mg COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/56232/FT_56232.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

