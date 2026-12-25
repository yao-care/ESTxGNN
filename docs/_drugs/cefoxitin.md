---
layout: default
title: Cefoxitin
parent: Solo predicción del modelo (L5)
nav_order: 156
evidence_level: L5
indication_count: 8
monitor_inn: "cefoxitin"
predicted_indications: ["infectious otitis media", "chronic otitis media", "suppurative otitis media", "middle ear disease", "Ureaplasma urethritis", "toxocariasis", "otosalpingitis", "non-suppurative otitis media"]
last_modified_at: 2026-12-25
description: "Cefoxitin: nueva indicación predicha, otitis media infecciosa (infectious otitis media) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 4 (comercializadas: 3)"
---

# Cefoxitin
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **8** 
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

## Cefoxitina: cefamicina de segunda generación (inhibidor de la síntesis de la pared celular bacteriana) → otitis media infecciosa (infectious otitis media)
{: .text-alpha }

## Resumen en Una Frase

Cefoxitina es un antibiótico cefamicina de uso intravenoso, comercializado en España.
El modelo TxGNN predice que podría ser efectivo para **otitis media infecciosa (infectious otitis media)**,
pero actualmente no hay ensayos clínicos y solo hay **1 publicación** general (una revisión sobre MRSA) vinculada a esta predicción, sin datos clínicos específicos de cefoxitina.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | otitis media infecciosa (infectious otitis media) |
| Puntaje de Predicción TxGNN | 0,9930 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 3 de 4; revocadas o suspendidas: 1) |
| Número de Autorizaciones | 4 (comercializadas: 3) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Cefoxitina es una cefamicina de segunda generación que inhibe la síntesis de la pared celular bacteriana y es estable frente a muchas beta-lactamasas. Los datos compilados para este informe no incluyen una descripción detallada del mecanismo de acción, por lo que esta explicación se basa en el conocimiento general de la clase.

Mecanísticamente, su actividad sobre patógenos como *Staphylococcus aureus* y bacterias anaerobias hace plausible un efecto en la otitis media de origen bacteriano. Sin embargo, el único artículo recuperado es una revisión general sobre MRSA (perspectiva "One Health") que menciona la otitis media solo como una de las enfermedades que causa este patógeno; no estudia cefoxitina como tratamiento.

Además, cefoxitina se utiliza principalmente como marcador fenotípico para detectar MRSA, no como terapia en otitis media. Por ello, la razonabilidad de la predicción es solo teórica.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [33061472](https://pubmed.ncbi.nlm.nih.gov/33061472/) | 2020 | Revisión | Infection and Drug Resistance | Revisión general sobre epidemiología, factores de virulencia y resistencia de MRSA; cita la otitis media como una de las infecciones que produce, sin datos clínicos de cefoxitina |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 84251 | CEFOXITINA LDP LABORATORIOS TORLAN 1 G POLVO PARA SOLUCION INYECTABLE Y PARA PERFUSION EFG | POLVO PARA SOLUCIÓN INYECTABLE | Ldp Laboratorios Torlan S.A. | Comercializada |
| 84252 | CEFOXITINA LDP LABORATORIOS TORLAN 2 G POLVO PARA SOLUCION INYECTABLE Y PARA PERFUSION EFG | POLVO PARA SOLUCIÓN INYECTABLE | Ldp Laboratorios Torlan S.A. | Comercializada |
| 63814 | CEFOXITINA NORMON 1 g polvo y disolvente para solución inyectable y para perfusión EFG | POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE | Laboratorios Normon S.A. | Comercializada |
| 68149 | CEFOXITINA IPS 1g POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE IV EFG | POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE | I P S Farma S.L. | Revocada |

Se muestran las 4 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-cefoxitin-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de CEFOXITINA NORMON 1 g polvo y disolvente para solución inyectable y para perfusión EFG (número de registro 63814), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Cefoxitina NORMON está indicada en el tratamiento de las siguientes infecciones graves causadas por microorganismos sensibles (Ver sección 5.1):
> - Infecciones del tracto respiratorio inferior, incluyendo neumonía y abscesos pulmonares.
> - Infecciones del tracto génito-urinario, incluyendo cistitis agudas no complicadas, uretritis o cervicitis gonocócica no complicada. Sin embargo, la cefoxitina no puede considerarse el tratamiento de elección en estas infecciones.
> - Infecciones intra-abdominales, incluyendo peritonitis y abscesos intra-abdominales.
> - Infecciones ginecológicas, incluyendo endometritis, celulitis pélvica y enfermedad inflamatoria pélvica.

Fuente: [CEFOXITINA NORMON 1 g polvo y disolvente para solución inyectable y para perfusión EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/63814/FT_63814.html), sección 4.1 Indicaciones terapéuticas; número de registro 63814; ficha técnica actualizada: 2022-07-28; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-cefoxitin-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 35 interacciones en total. Las de nivel moderado incluyen kanamicina, neomicina, estreptomicina, ácido picosulfúrico y dicumarol. Heparina figura como interacción menor. Otras (p. ej., vancomicina, metronidazol, omeprazol, morfina) tienen nivel no clasificado.

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existen ensayos clínicos ni estudios que evalúen directamente cefoxitina en otitis media; la única publicación es una revisión general sobre MRSA. Por ello, el nivel de evidencia es L5 y la predicción se apoya únicamente en el modelo y en un razonamiento mecanístico general.

**Para avanzar se necesita:**
- Estudios clínicos o de eficacia que evalúen cefoxitina específicamente en otitis media
- Datos de sensibilidad de los patógenos habituales de la otitis media a cefoxitina
- Datos detallados del mecanismo de acción
- Advertencias y contraindicaciones del prospecto de las autorizaciones españolas
- Evaluación de la compatibilidad de la vía de administración (actualmente solo formas inyectables)

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de CEFOXITINA NORMON 1 g polvo y disolvente para solución inyectable y para perfusión EFG | Sección con fuente añadida | [CEFOXITINA NORMON 1 g polvo y disolvente para solución inyectable y para perfusión EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/63814/FT_63814.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

