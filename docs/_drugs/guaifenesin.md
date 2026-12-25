---
layout: default
title: Guaifenesin
parent: Solo predicción del modelo (L5)
nav_order: 387
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
monitor_inn: "Guaifenesin"
predicted_indications: ["nasal cavity disease", "faucial diphtheria", "cervical disc degenerative disorder", "papillary conjunctivitis"]
description: "Guaifenesin: nueva indicación predicha, Enfermedad de la cavidad nasal (nasal cavity disease) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 3 (comercializadas: 3)"
---

# Guaifenesin
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **4** 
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

## Guaifenesin: Enfermedad de la cavidad nasal (nasal cavity disease)
{: .text-alpha }

## Resumen en Una Frase

Guaifenesina es un expectorante que se utiliza para fluidificar y facilitar la eliminación de la mucosidad de las vías respiratorias, con indicaciones originales como rinitis, faringitis y resfriado común.
El modelo TxGNN predice que podría ser efectivo para **enfermedad de la cavidad nasal**, pero actualmente solo cuenta con **0 ensayos clínicos** y **1 publicación** (una revisión de 2002 con evidencia indirecta).

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Enfermedad de la cavidad nasal (nasal cavity disease) |
| Puntaje de Predicción TxGNN | 0.9998 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 3 de 3) |
| Número de Autorizaciones | 3 (comercializadas: 3) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Guaifenesin es (traducción no oficial): «Desconocido». Texto original en inglés: "Unknown" ([ChEMBL CHEMBL980 (guaifenesin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL980), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, guaifenesina es un expectorante que fluidifica y moviliza la mucosidad de las vías respiratorias, y su uso en rinitis y resfriado común está establecido.

La enfermedad de la cavidad nasal comparte con las indicaciones originales (rinitis, nasofaringitis, resfriado común) el mismo territorio anatómico de las vías respiratorias superiores. Por ello, es plausible que el efecto sobre la reología de la mucosidad también sea relevante en esta nueva indicación.

Sin embargo, la única publicación disponible trata sobre alergias respiratorias ocultas en usuarios de la voz y menciona de pasada los descongestionantes con guaifenesina, por lo que constituye evidencia indirecta. Además, la predicción puede reflejar en gran parte el solapamiento con indicaciones ya existentes. El vínculo mecanístico sigue sin confirmarse.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [12487405](https://pubmed.ncbi.nlm.nih.gov/12487405/) | 2002 | Revisión | Logopedics, Phoniatrics, Vocology | Estrategias de tratamiento de alergias respiratorias en usuarios de la voz; se evitan los antihistamínicos y pueden ser útiles los descongestionantes con guaifenesina |

---

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 60356 | FORMULAEXPEC 13,33 mg/ml JARABE SABOR MIEL | JARABE | Laboratorios Vicks S.L. | Comercializada |
| 75546 | INISTON MUCOSIDAD 20mg/ml SOLUCION ORAL SABOR MENTA | JARABE | Jntl Consumer Health (Spain) S.L. | Comercializada |
| 44990 | FRISPEC 6,5 mg/ml JARABE | SOLUCIÓN ORAL | Farline Comercializadora De Productos Farmaceuticos S.A. | Comercializada |

Se muestran las 3 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

---

<!-- review:begin es-lsmpc-20261225-guaifenesin-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de FORMULAEXPEC 13,33 mg/ml JARABE SABOR MIEL (número de registro 60356), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> FormulaExpec es un expectorante que está indicado para ayudar a disminuir las flemas
> y las secreciones bronquiales, asociadas con las formas productivas de tos para adultos
> y niños a partir de 6 años.

Fuente: [FORMULAEXPEC 13,33 mg/ml JARABE SABOR MIEL — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/60356/FT_60356.html), sección 4.1 Indicaciones terapéuticas; número de registro 60356; ficha técnica actualizada: 2026-07-14; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-guaifenesin-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento** (relaciones fármaco-enfermedad del grafo, no texto de prospecto): hipertensión, insuficiencia hepática y hepatopatía, cirrosis, epilepsia, insomnio, EPOC, úlcera gástrica y péptica, trastornos de ansiedad, porfiria, enfermedad renal, pancreatitis, enfermedad de la vesícula biliar, trombocitopenia, insuficiencia suprarrenal (enfermedad de Addison), hipotiroidismo, enfermedad inflamatoria intestinal y trastornos psicóticos. Estas relaciones deben verificarse con el prospecto, ya que no proceden de la ficha técnica.

Para el resto de información de seguridad (advertencias, interacciones), consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción tiene un puntaje TxGNN alto, pero solo se apoya en una revisión indirecta de 2002 y no existen ensayos clínicos. Además, falta información de seguridad y mecanismo de acción, por lo que no es posible avanzar de forma segura.

**Para avanzar se necesita:**
- Obtener las advertencias y contraindicaciones del prospecto de la AEMPS (hoy es un bloqueo para el cribado de seguridad)
- Completar los datos del mecanismo de acción (por ejemplo, desde DrugBank)
- Obtener los textos de indicación aprobada de las autorizaciones españolas
- Buscar estudios clínicos o literatura específica sobre guaifenesina en enfermedades de la cavidad nasal
- Contrastar la predicción con las indicaciones ya existentes (rinitis, nasofaringitis) para confirmar que aporta una indicación realmente nueva
- Otras predicciones del modelo (laringofaringitis aguda, difteria faucial, enfermedad degenerativa del disco cervical, conjuntivitis papilar) carecen de evidencia y de vínculo mecanístico plausible; se recomienda mantenerlas en espera

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL980 (guaifenesin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL980) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de FORMULAEXPEC 13,33 mg/ml JARABE SABOR MIEL | Sección con fuente añadida | [FORMULAEXPEC 13,33 mg/ml JARABE SABOR MIEL — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/60356/FT_60356.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

