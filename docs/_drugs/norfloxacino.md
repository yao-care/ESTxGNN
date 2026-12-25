---
layout: default
title: Norfloxacino
parent: Solo predicción del modelo (L5)
nav_order: 769
evidence_level: L5
indication_count: 10
drugbank_id: DB01059
monitor_inn: "Norfloxacin"
predicted_indications: ["polyclonal hyperviscosity syndrome", "hyperamylasemia", "congenital analbuminemia", "blood group incompatibility", "punctate epithelial keratoconjunctivitis", "premalignant hematological system disease", "diffuse scleroderma", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "septicemic plague"]
last_modified_at: 2026-12-25
description: "Norfloxacino: nueva indicación predicha, Síndrome de hiperviscosidad policlonal (polyclonal hyperviscosity syndrome) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 9 (comercializadas: 4)"
---

# Norfloxacino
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

## Norfloxacino: Síndrome de hiperviscosidad policlonal (polyclonal hyperviscosity syndrome)
{: .text-alpha }

## Resumen en Una Frase

Norfloxacino es un antibacteriano del grupo de las fluoroquinolonas.
El modelo TxGNN predice que podría ser efectivo para el **síndrome de hiperviscosidad policlonal (polyclonal hyperviscosity syndrome)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección, por lo que la predicción se basa únicamente en el modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Síndrome de hiperviscosidad policlonal (polyclonal hyperviscosity syndrome) |
| Puntaje de Predicción TxGNN | 0.9970 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 4 de 9; revocadas o suspendidas: 5) |
| Número de Autorizaciones | 9 (comercializadas: 4) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Norfloxacino es (traducción no oficial): «Inhibidor de la topoisomerasa IV; inhibidor de la ADN girasa bacteriana». Texto original en inglés: "Topoisomerase IV inhibitor; Bacterial DNA gyrase inhibitor" ([ChEMBL CHEMBL9 (norfloxacin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL9), CC BY-SA 3.0; consultado el 2026-12-21). Por conocimiento general, el norfloxacino es una fluoroquinolona que inhibe la ADN girasa y la topoisomerasa IV bacterianas, y su acción es antibacteriana.

No se identifica un vínculo mecanístico plausible con el síndrome de hiperviscosidad policlonal. Este cuadro se relaciona con un aumento de la viscosidad sérica asociado a un exceso de inmunoglobulinas, y el norfloxacino no tiene un efecto conocido sobre la viscosidad sanguínea ni sobre la producción de inmunoglobulinas. El puntaje elevado del modelo no se acompaña de evidencia clínica ni bibliográfica que lo respalde.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 62622 | NORFLOXACINO SANDOZ 400 mg COMPRIMIDOS EFG | COMPRIMIDO RECUBIERTO | Sandoz Farmaceutica S.A. | Comercializada |
| 68627 | NORFLOXACINO CINFA 400 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Cinfa S.A. | Comercializada |
| 63159 | NORFLOXACINO NORMON 400 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO | Laboratorios Normon S.A. | Comercializada |
| 63202 | NORFLOXACINO STADA 400 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorio Stada S.L. | Comercializada |
| 59248 | CHIBROXIN 3 mg/ml COLIRIO EN SOLUCION | COLIRIO EN SOLUCIÓN | Laboratorios Thea S.A. | Suspendida |
| 68626 | NORFLOXACINO PENSA 400 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Towa Pharmaceutical S.A. | Suspendida |
| 56901 | NORFLOXACINO QUALIGEN 400 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Neuraxpharm Spain S.L. | Revocada |
| 62309 | NORFLOXACINO LESVI 400 MG COMPRIMIDOS EFG | COMPRIMIDO RECUBIERTO | Laboratorios Lesvi Sl | Revocada |
| 64083 | NORFLOXACINO DARI PHARMA 400 MG COMPRIMIDOS RECUBIERTOS CON PELÍCULA EFG | COMPRIMIDO RECUBIERTO | Dari Pharma S.L. | Revocada |

Se muestran las 9 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-norfloxacino-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de NORFLOXACINO SANDOZ 400 mg COMPRIMIDOS EFG (número de registro 62622), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Norfloxacino está indicado para el tratamiento de las siguientes infecciones causadas por bacterias aerobias sensibles al norfloxacino (ver secciones 4.2 y 5.1):
> - cistitis aguda no complicada, en esta indicación norfloxacino solo se debe utilizar cuando no se considere apropiado el uso de otros antibacterianos recomendados de forma habitual para el tratamiento de estas infecciones,
> - prostatitis bacteriana,
> - orquiepididimitis, casos causados por Neisseria gonorrhoeae sensible,
> - uretritis incluidos casos causados por Neisseria gonorrhoeae sensible,
> - infecciones del tracto urinario complicadas (excepto pielonefritis complicada),
> - cistitis aguda complicada.

Fuente: [NORFLOXACINO SANDOZ 400 mg COMPRIMIDOS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/62622/FT_62622.html), sección 4.1 Indicaciones terapéuticas; número de registro 62622; ficha técnica actualizada: 2025-06-06; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-norfloxacino-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el puntaje del modelo, sin ensayos clínicos, sin literatura y sin un vínculo mecanístico plausible entre una fluoroquinolona antibacteriana y la hiperviscosidad sérica policlonal.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (por ejemplo, desde DrugBank) que permitan evaluar un posible vínculo biológico
- Información de seguridad del prospecto de la AEMPS (advertencias y contraindicaciones)
- Estudios preclínicos o clínicos que evalúen directamente esta indicación, si se justifica continuar

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL9 (norfloxacin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL9) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL9 (norfloxacin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL9) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de NORFLOXACINO SANDOZ 400 mg COMPRIMIDOS EFG | Sección con fuente añadida | [NORFLOXACINO SANDOZ 400 mg COMPRIMIDOS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/62622/FT_62622.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

