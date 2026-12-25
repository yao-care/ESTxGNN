---
layout: default
title: Mizolastine
parent: Solo predicción del modelo (L5)
nav_order: 537
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "Mizolastine"
predicted_indications: ["acute intermittent porphyria", "psychogenic movement disorders", "lingual-facial-buccal dyskinesia", "chronic tic disorder", "extrapyramidal and movement disease", "benign shuddering attacks", "primary orthostatic tremor", "tremor-nystagmus-duodenal ulcer syndrome", "benign paroxysmal tonic upgaze of childhood with ataxia", "carbamoyl phosphate synthetase I deficiency disease"]
description: "Mizolastine: nueva indicación predicha, Porfiria aguda intermitente (acute intermittent porphyria) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 2 (comercializadas: 0)"
---

# Mizolastine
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

## Mizolastine: Porfiria aguda intermitente (acute intermittent porphyria)
{: .text-alpha }

## Resumen en Una Frase

Mizolastina es un antihistamínico H1 de segunda generación, utilizado originalmente para el tratamiento de la rinitis alérgica y la rinitis vasomotora.
El modelo TxGNN predice que podría ser efectivo para **porfiria aguda intermitente**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata únicamente de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Porfiria aguda intermitente (acute intermittent porphyria) |
| Puntaje de Predicción TxGNN | 0.9976 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | No comercializado (registros anulados: 2 de 2) |
| Número de Autorizaciones | 2 (comercializadas: 0) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Mizolastine es (traducción no oficial): «Antagonista del receptor H1 de histamina». Texto original en inglés: "Histamine H1 receptor antagonist" ([ChEMBL CHEMBL94454 (mizolastine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL94454), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, mizolastina es un antihistamínico H1 de segunda generación, y su diana farmacológica registrada es el receptor H1 de histamina (gen HRH1). Su eficacia en rinitis alérgica y vasomotora es la base de su uso clínico.

Con los datos compilados para este informe, **no se logra establecer un vínculo mecanístico** entre el antagonismo del receptor H1 y la porfiria aguda intermitente. Esta enfermedad es un trastorno de la biosíntesis del hemo (déficit de porfobilinógeno desaminasa) sin un mecanismo histaminérgico reconocido. Por ello, el puntaje elevado (0,9976) debe interpretarse como un resultado del modelo, probablemente reflejo de similitudes en la red de conocimiento, y no como una justificación farmacológica verificada.

Además, la seguridad de los antihistamínicos en porfiria (consideraciones sobre el metabolismo hepático/vía del hemo) requeriría una revisión específica antes de cualquier uso en esta población.

### Otras predicciones del modelo

El modelo generó otras nueve predicciones con puntajes similares (todas con nivel de evidencia L5, sin ensayos ni literatura y con recomendación Hold):

| Posición | Indicación predicha | Puntaje TxGNN |
|------|------|------|
| 2 | Trastornos del movimiento psicógenos | 0,9971 |
| 3 | Discinesia lingual-facial-bucal | 0,9971 |
| 4 | Trastorno de tics crónico | 0,9971 |
| 5 | Enfermedad extrapiramidal y del movimiento | 0,9970 |
| 6 | Ataques de estremecimiento benignos | 0,9970 |
| 7 | Temblor ortostático primario | 0,9969 |
| 8 | Síndrome de temblor-nistagmo-úlcera duodenal | 0,9969 |
| 9 | Mirada tónica paroxística benigna de la infancia con ataxia | 0,9968 |
| 10 | Deficiencia de carbamoil fosfato sintetasa I | 0,9947 |

Ninguna de ellas cuenta con un vínculo mecanístico respaldado por los datos. En los trastornos del movimiento se ha planteado de forma especulativa una modulación histaminérgica central, pero mizolastina es un agente periférico, no sedante y con penetración limitada en el sistema nervioso central. En los tics, el interés preclínico se centra en el receptor H3, una diana distinta del H1.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 61658 | MIZOLEN 10 mg COMPRIMIDOS DE LIBERACION MODIFICADA | COMPRIMIDO DE LIBERACIÓN MODIFICADA | Opella Healthcare Spain S.L. | Revocada |
| 61976 | ZOLISTAN 10 mg COMPRIMIDOS DE LIBERACION MODIFICADA | COMPRIMIDO DE LIBERACIÓN MODIFICADA | Sanofi Aventis S.A. | Revocada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-mizolastine-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de MIZOLEN 10 mg COMPRIMIDOS DE LIBERACION MODIFICADA (número de registro 61658), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> La Mizolastina es un antihistamínico H1 de acción prolongada, indicada en el tratamiento
> sintomático de rinoconjuntivitis alérgica estacional (fiebre del heno), rinoconjuntivitis alérgica perenne y urticaria.

Fuente: [MIZOLEN 10 mg COMPRIMIDOS DE LIBERACION MODIFICADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/61658/FT_61658.html), sección 4.1 Indicaciones terapéuticas; número de registro 61658; ficha técnica actualizada: 2022-10-10; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-mizolastine-1 -->

## Consideraciones de Seguridad

- **Interacciones farmacológicas**: la consulta se completó y registró una entrada de tipo farmacológico, no una interacción con otro fármaco: mizolastina se une al receptor H1 de histamina humano (HRH1), lo que confirma su diana principal. No se identificaron interacciones con otros medicamentos con nivel de gravedad asignado.

Para el resto de la información de seguridad (advertencias y contraindicaciones), consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción de porfiria aguda intermitente se apoya solo en el puntaje del modelo (nivel L5), sin ensayos clínicos, literatura ni un mecanismo plausible: la enfermedad es un trastorno metabólico del hemo sin relación conocida con el antagonismo H1. Además, existe una preocupación de seguridad específica en porfiria que no está evaluada.

**Para avanzar se necesita:**
- Datos detallados del mecanismo de acción (MOA) de mizolastina, por ejemplo mediante consulta a DrugBank.
- Descarga y análisis del prospecto de la AEMPS para obtener advertencias y contraindicaciones, necesarios para el cribado de seguridad (carencia bloqueante).
- Revisión de la seguridad de mizolastina en porfiria (metabolismo hepático y vía del hemo).
- Revisión bibliográfica dirigida para identificar cualquier indicio biológico que conecte la señalización histaminérgica con la porfiria aguda intermitente.
- Evidencia preclínica que respalde un vínculo mecanístico antes de plantear estudios clínicos.
- Compatibilidad de vías de administración y similitud con la indicación original, actualmente pendientes de evaluación.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL94454 (mizolastine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL94454) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de MIZOLEN 10 mg COMPRIMIDOS DE LIBERACION MODIFICADA | Sección con fuente añadida | [MIZOLEN 10 mg COMPRIMIDOS DE LIBERACION MODIFICADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/61658/FT_61658.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

