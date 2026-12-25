---
layout: default
title: Cefazolin
parent: Solo predicción del modelo (L5)
nav_order: 154
evidence_level: L5
indication_count: 8
monitor_inn: "Cefazolin"
predicted_indications: ["infectious otitis media", "bronchitis", "middle ear disease", "chronic otitis media", "suppurative otitis media", "otosalpingitis", "non-suppurative otitis media", "allergic otitis media"]
last_modified_at: 2026-12-25
description: "Cefazolin: nueva indicación predicha, Otitis media infecciosa (infectious otitis media) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 14 (comercializadas: 12; autorizadas no comercializadas: 1)"
---

# Cefazolin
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

## Cefazolina: cefalosporina de primera generación (inhibidor de la síntesis de la pared bacteriana) → otitis media infecciosa (infectious otitis media)
{: .text-alpha }

## Resumen en Una Frase

Cefazolina es un antibiótico cefalosporínico de primera generación, de uso parenteral y con actividad frente a bacterias grampositivas.
El modelo TxGNN predice que podría ser efectivo para **otitis media infecciosa (infectious otitis media)**,
pero actualmente **no hay ensayos clínicos** registrados y la evidencia publicada es solo indirecta (2 publicaciones, ninguna con datos directos de eficacia de cefazolina en esta enfermedad).

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Otitis media infecciosa (infectious otitis media) |
| Puntaje de Predicción TxGNN | 0,9944 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 12 de 14; autorizadas no comercializadas: 1; revocadas o suspendidas: 1) |
| Número de Autorizaciones | 14 (comercializadas: 12) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Cefazolin (traducción no oficial): «Cefazolina es un fármaco antibacteriano. […] Cefazolina es un agente bactericida que actúa mediante la inhibición de la síntesis de la pared celular bacteriana.» Texto original en inglés: "Cefazolin is an antibacterial drug. […] Cefazolin is a bactericidal agent that acts by inhibition of bacterial cell wall synthesis." ([DailyMed: Cefazolin (cefazolin sodium) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d91a8d13-99a0-4d87-88dc-71cbd37922b4), versión del 2026-08-31; consultado el 2026-11-19). Por su clase, cefazolina es una cefalosporina de primera generación que inhibe la síntesis de la pared celular bacteriana y tiene actividad frente a estreptococos y *Staphylococcus aureus* sensible a meticilina.

Estos microorganismos son patógenos plausibles en la otitis media, lo que da un vínculo biológico coherente con la predicción. Sin embargo, la cobertura de patógenos clave de la otitis media (*H. influenzae*, *M. catarrhalis*) es limitada, y la cefazolina parenteral no es una opción habitual de primera línea.

El soporte es débil: las dos publicaciones asociadas son un informe de 2025 sobre terapia empírica ceftazidima-cefazolina en el síndrome de Gradenigo pediátrico (una complicación de la otitis media, no la otitis media en sí) y una revisión de 1986 sobre síndrome de Stevens-Johnson que no es pertinente. Ninguna estudia directamente la enfermedad predicha, por lo que el nivel de evidencia se limita a L5.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [39567876](https://pubmed.ncbi.nlm.nih.gov/39567876/) | 2025 | Reporte de caso/serie | Ann Otol Rhinol Laryngol | Terapia empírica con ceftazidima-cefazolina en síndrome de Gradenigo pediátrico, complicación de otitis media aguda |
| [3742953](https://pubmed.ncbi.nlm.nih.gov/3742953/) | 1986 | Revisión | Clinical Pharmacy | Manejo del síndrome de Stevens-Johnson; la otitis media se menciona solo como antecedente del caso. No pertinente a esta indicación |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 67021 | CEFAZOLINA SALA 2 G POLVO PARA SOLUCION INYECTABLE EFG | POLVO PARA SOLUCIÓN INYECTABLE | Laboratorio Reig Jofre, S.A. | Comercializada |
| 64848 | CEFAZOLINA NORMON 1 G POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE INTRAMUSCULAR EFG. | POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE | Laboratorios Normon S.A. | Comercializada |
| 64850 | CEFAZOLINA NORMON 2 G POLVO PARA SOLUCIÓN INYECTABLE INTRAVENOSA EFG. | POLVO PARA SUSPENSIÓN INYECTABLE | Laboratorios Normon S.A. | Comercializada |
| 86542 | CEFAZOLINA LDP LABORATORIOS TORLAN 2G POLVO PARA SOLUCION INYECTABLE Y PARA PERFUSION EFG | POLVO PARA SOLUCIÓN INYECTABLE Y PARA PERFUSIÓN | Ldp Laboratorios Torlan S.A. | Comercializada |
| 83506 | CEFAZOLINA QILU 2 G POLVO PARA SOLUCION INYECTABLE Y PARA PERFUSION EFG | POLVO PARA SOLUCIÓN INYECTABLE Y PARA PERFUSIÓN | Qilu Pharma Spain S.L. | Comercializada |
| 83665 | ZEPILEN 1G POLVO PARA SOLUCION INYECTABLE Y PARA PERFUSION EFG | POLVO PARA SOLUCIÓN INYECTABLE Y PARA PERFUSIÓN | Medochemie Limited | Comercializada |
| 64849 | CEFAZOLINA NORMON 1 G POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE INTRAVENOSA EFG. | POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE | Laboratorios Normon S.A. | Comercializada |
| 67022 | CEFAZOLINA SALA 1 G POLVO PARA SOLUCION INYECTABLE EFG | POLVO PARA SOLUCIÓN INYECTABLE | Laboratorio Reig Jofre, S.A. | Comercializada |
| 53915 | INTRAZOLINA 500 mg POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE Y PARA PERFUSION | POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE Y PARA PERFUSIÓN | Ldp Laboratorios Torlan S.A. | Comercializada |
| 53914 | INTRAZOLINA 1000 mg POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE Y PARA PERFUSION | POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE Y PARA PERFUSIÓN | Ldp Laboratorios Torlan S.A. | Comercializada |

Se muestran 10 de 14 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Cefazolina está comercializada en España con autorizaciones vigentes de medicamentos de un solo principio activo (todas en polvo para solución inyectable, con o sin disolvente, y para perfusión). El texto de indicación aprobada no figura en los datos locales.

<!-- review:begin es-lsmpc-20261225-cefazolin-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de CEFAZOLINA QILU 2 G POLVO PARA SOLUCION INYECTABLE Y PARA PERFUSION EFG (número de registro 83506), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Cefazolina está indicado como antibacteriano en el tratamiento de las siguientes infecciones en adultos y niños de más de un mes de edad (ver secciones 4.2 y 4.4), provocadas por microorganismos sensibles a la cefazolina (ver sección 5.1).
> - Infecciones de la piel y tejidos blandos

Fuente: [CEFAZOLINA QILU 2 G POLVO PARA SOLUCION INYECTABLE Y PARA PERFUSION EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/83506/FT_83506.html), sección 4.1 Indicaciones terapéuticas; número de registro 83506; ficha técnica actualizada: 2026-07-07; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-cefazolin-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas** (nivel moderado): kanamicina, neomicina, estreptomicina y ácido picosulfúrico. Se registran además otras interacciones de nivel no clasificado, por ejemplo con anfotericina B, ácido acetilsalicílico, amoxicilina, metformina y morfina.

Para el resto de la información de seguridad (advertencias y contraindicaciones), consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción tiene un puntaje alto (0,9944), pero no hay ensayos clínicos ni estudios que evalúen directamente cefazolina en la otitis media infecciosa. La plausibilidad mecanística es parcial, con cobertura limitada de patógenos habituales y una vía parenteral poco adecuada para esta enfermedad.

**Para avanzar se necesita:**
- Estudios clínicos o revisiones sistemáticas que evalúen cefazolina directamente en otitis media infecciosa
- Datos de sensibilidad de los patógenos actuales de otitis media frente a cefazolina
- Comparación con los tratamientos de primera línea vigentes (p. ej., amoxicilina)
- Datos del mecanismo de acción y de la información de seguridad del prospecto

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Cefazolin (cefazolin sodium) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d91a8d13-99a0-4d87-88dc-71cbd37922b4) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de CEFAZOLINA QILU 2 G POLVO PARA SOLUCION INYECTABLE Y PARA PERFUSION EFG | Sección con fuente añadida | [CEFAZOLINA QILU 2 G POLVO PARA SOLUCION INYECTABLE Y PARA PERFUSION EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/83506/FT_83506.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

