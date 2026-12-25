---
layout: default
title: Pentamidine
parent: Solo predicción del modelo (L5)
nav_order: 622
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
monitor_inn: "Pentamidine"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "neurotrophic keratopathy", "exposure keratitis", "non-human animal disease", "congenital analbuminemia"]
description: "Pentamidine: nueva indicación predicha, Queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 1 (comercializadas: 1)"
---

# Pentamidine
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

## Pentamidine: Queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis)
{: .text-alpha }

## Resumen en Una Frase

Pentamidina es un antimicrobiano utilizado originalmente para tratar la neumocistosis y la tripanosomiasis (incluida la tripanosomiasis africana humana).
El modelo TxGNN predice que podría ser efectiva para la **queratoconjuntivitis epitelial punteada**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; se trata únicamente de una predicción computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis) |
| Puntaje de Predicción TxGNN | 0.9973 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Pentamidine (traducción no oficial): «Se sabe que el isetionato de pentamidina, una diamidina aromática, tiene actividad contra Pneumocystis carinii. El modo de acción de la pentamidina no se conoce por completo.» Texto original en inglés: "Pentamidine isethionate, an aromatic diamidine, is known to have activity against Pneumocystis carinii. The mode of action of pentamidine is not fully understood." ([DailyMed: Pentam 300 (pentamidine isethionate) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cc2b635e-4840-4dc3-a177-5484371680e8), versión del 2022-09-13; consultado el 2026-12-01). Según la información conocida, pentamidina es un agente antiprotozoario y antifúngico, con eficacia establecida en infecciones como la neumocistosis y la tripanosomiasis.

La relación con la nueva indicación es débil. Los datos no respaldan ningún vínculo mecanístico entre la pentamidina y la queratoconjuntivitis epitelial punteada. El puntaje de 0,9973 es una predicción computacional sin ensayos ni literatura detrás. Cualquier justificación antimicrobiana o antiinflamatoria para una enfermedad de la superficie ocular sería especulativa.

Además, la toxicidad sistémica conocida de la pentamidina (nefrotoxicidad, alteraciones de la glucemia, prolongación del QT) y su elevada carga de interacciones farmacológicas pesarían en contra de su uso sin una justificación clara.

Otras predicciones del modelo, todas con evidencia L5 y recomendación Hold: queratopatía neurotrófica (0.9967), queratitis por exposición (0.9936), enfermedad animal no humana (0.9913, categoría no específica y no accionable en humanos, probablemente un artefacto de la ontología) y analbuminemia congénita (0.9909).

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 59621 | PENTACARINAT 300 MG POLVO PARA SOLUCION INYECTABLE | POLVO PARA SUSPENSIÓN INYECTABLE | The Simple Pharma Company Limited | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-pentamidine-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de PENTACARINAT 300 MG POLVO PARA SOLUCION INYECTABLE (número de registro 59621), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> - Pentacarinat 300 mg polvo para solución inyectable, está indicado en el tratamiento de:
> - Neumonía debida a Pneumocystis jiroveci (anteriormente conocido como Pneumocystis carinii).
> - Leishmaniasis cutánea.
> - Fase temprana de la enfermedad del sueño africana causada por Trypanosoma gambiense.

Fuente: [PENTACARINAT 300 MG POLVO PARA SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/59621/FT_59621.html), sección 4.1 Indicaciones terapéuticas; número de registro 59621; ficha técnica actualizada: 2025-01-13; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-pentamidine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento** (relaciones fármaco-enfermedad, no texto del prospecto): hipertensión, torsades de pointes, enfermedad renal, pancreatitis, enfermedad hepática, enfermedad de la vesícula biliar, trombocitopenia, hiperglucemia, hipoglucemia, diabetes mellitus, cetoacidosis diabética, asma, trastornos hipotensivos, hipercalcemia, nefrocalcinosis, trastornos del metabolismo del fósforo, anemia (incluida la macrocítica), paro cardíaco súbito, enfermedad de la conducción cardíaca y leucopenia.
- **Interacciones Farmacológicas**: se identificaron 100 interacciones. Las principales, de nivel moderado, incluyen:
  - Antidiabéticos: acarbosa, albiglutida, alogliptina, metformina, pioglitazona, canagliflozina, clorpropamida, dapagliflozina.
  - Antifúngicos nefrotóxicos: anfotericina B y anfotericina B (complejo lipídico).
  - Inhibidores de la bomba de protones y antagonistas H2: omeprazol, rabeprazol, famotidina.
  - Macrólidos: claritromicina.
  - Fármacos gastrointestinales: loperamida, mesalazina, balsalazida, bisacodilo, ácido picosulfúrico, polietilenglicol con electrolitos.

Para advertencias y contraindicaciones oficiales, consultar el prospecto de la AEMPS.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo (L5), sin ensayos clínicos ni literatura, sin mecanismo de acción disponible y con un perfil de seguridad sistémico preocupante para una enfermedad de la superficie ocular.

**Para avanzar se necesita:**
- Datos del mecanismo de acción de la pentamidina (p. ej., consulta a DrugBank).
- Advertencias y contraindicaciones del prospecto oficial de la AEMPS.
- Una hipótesis mecanística plausible para la superficie ocular, respaldada por estudios preclínicos.
- Evaluación de la compatibilidad de vía y formulación (el producto autorizado es inyectable; no hay datos de formulación oftálmica).
- Búsqueda sistemática de literatura y ensayos clínicos que no aparecen en los datos actuales.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Pentam 300 (pentamidine isethionate) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cc2b635e-4840-4dc3-a177-5484371680e8) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de PENTACARINAT 300 MG POLVO PARA SOLUCION INYECTABLE | Sección con fuente añadida | [PENTACARINAT 300 MG POLVO PARA SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/59621/FT_59621.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

