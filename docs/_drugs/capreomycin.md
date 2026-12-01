---
layout: default
title: Capreomycin
parent: Solo predicción del modelo (L5)
nav_order: 141
evidence_level: L5
indication_count: 9
monitor_inn: "capreomycin"
predicted_indications: ["gout", "rheumatoid arthritis", "osteoarthritis", "sclerosing cholangitis", "brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "meningococcal infection", "pseudoachondroplasia", "acromesomelic dysplasia, Hunter-Thompson type"]
last_modified_at: 2026-11-24
description: "Capreomycin: nueva indicación predicha, Gota (gout) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 1 (comercializadas: 0)"
---

# Capreomycin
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

## Capreomicina: antibiótico inyectable peptídico → Gota (gout)
{: .text-alpha }

## Resumen en Una Frase

Capreomicina es un antibiótico inyectable de tipo peptídico cíclico, utilizado como fármaco antimicobacteriano de segunda línea.
El modelo TxGNN predice que podría ser efectivo para **Gota (gout)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; se trata únicamente de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Gota (gout) |
| Puntaje de Predicción TxGNN | 0,9991 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | No comercializado (registros anulados: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 0) |
| Decisión Recomendada | Hold |

## Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Capreomycin es (traducción no oficial): «Inhibidor del ribosoma 70S». Texto original en inglés: "70S ribosome inhibitor" ([ChEMBL CHEMBL2218913 (capreomycin sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2218913), CC BY-SA 3.0; consultado el 2026-12-01). Según la información conocida, la capreomicina es un antibiótico peptídico cíclico de tipo aminoglucósido que inhibe la síntesis de proteínas bacterianas, y su actividad se centra en micobacterias.

No se ha establecido un vínculo mecanístico con la gota. Nada en su perfil farmacológico apunta de forma plausible al metabolismo del urato ni a la inflamación gotosa. El puntaje de 0,9991 refleja solo una predicción computacional, sin respaldo clínico ni preclínico.

Además, su conocida nefrotoxicidad y ototoxicidad serían un inconveniente importante en pacientes con gota, en quienes la insuficiencia renal es frecuente. Por ello, la predicción debe considerarse especulativa.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 45261 | CAPASTAT 1 G POLVO PARA SOLUCION INYECTABLE. | POLVO PARA SOLUCIÓN INYECTABLE | Vianex S.A. | Revocada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

## Citotoxicidad

No aplica: la capreomicina no se clasifica como fármaco antineoplásico.

## Consideraciones de Seguridad

- **Contraindicaciones / enfermedades de riesgo señaladas en los datos compilados** (no proceden del texto del prospecto): enfermedad renal, enfermedad hepática, enfermedad de la vesícula biliar, déficit de potasio, pérdida de audición, piouréter y sordera mixta ligada al X con surgencia perilinfática.
- **Interacciones farmacológicas**: se registran 58 interacciones. Las de nivel **mayor** incluyen **kanamicina** y **neomicina** (riesgo aditivo de toxicidad renal y auditiva). Las de nivel moderado incluyen anfotericina B (y sus formulaciones lipídicas), corticoides (hidrocortisona, dexametasona, betametasona, triamcinolona, beclometasona), inhibidores de la bomba de protones (omeprazol, esomeprazol, lansoprazol, rabeprazol, dexlansoprazol), mesalazina, balsalazida, olsalazina y exenatida.
- Los datos de advertencias del prospecto no están disponibles; consultar el prospecto para información de seguridad adicional.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para gota carece de ensayos clínicos, literatura y mecanismo plausible. Además, el perfil de toxicidad renal y auditiva es desfavorable para esta población.

**Para avanzar se necesita:**
- Datos del mecanismo de acción que justifiquen una relación con el metabolismo del urato o la inflamación gotosa
- Estudios preclínicos que respalden la hipótesis
- Revisión de las advertencias y contraindicaciones del prospecto oficial
- Evaluación de la relación beneficio-riesgo frente a los tratamientos establecidos para la gota

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL2218913 (capreomycin sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2218913) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

