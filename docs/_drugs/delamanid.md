---
layout: default
title: Delamanid
parent: Solo predicción del modelo (L5)
nav_order: 232
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
monitor_inn: "DELAMANID"
predicted_indications: ["allergic urticaria"]
description: "Delamanid: nueva indicación predicha, Allergic urticaria (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 1 (comercializadas: 1)"
---

# Delamanid
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **1** 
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

## Delamanid: Allergic urticaria
{: .text-alpha }

## Resumen en Una Frase

Delamanid es un fármaco antituberculoso utilizado originalmente para el tratamiento de la tuberculosis multirresistente (TB-MDR).
El modelo TxGNN predice que podría ser efectivo para **tuberculosis bovina**, aunque actualmente solo hay **1 publicación** indirecta (un estudio de genotipado y resistencia) y **ningún ensayo clínico** que respalde esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Allergic urticaria |
| Puntaje de Predicción TxGNN | 0.9956 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

> Nota: entre las demás predicciones, "tuberculosis inactiva" (latente) tiene mayor respaldo clínico (1 ensayo de Fase 2/3, nivel L2), aunque dicho ensayo estudia tuberculosis pulmonar activa y no infección latente. Se comenta en la conclusión.

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Delamanid es (traducción no oficial): «Inhibidor de Mycobacterium tuberculosis H37Rv». Texto original en inglés: "Mycobacterium tuberculosis H37Rv inhibitor" ([ChEMBL CHEMBL218650 (delamanid): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL218650), CC BY-SA 3.0; consultado el 2026-11-19). Según el conocimiento general, delamanid es un profármaco nitroimidazólico activado por la enzima Ddn (Rv3547) de *Mycobacterium tuberculosis*, que inhibe la síntesis de ácidos micólicos de la pared celular. Su eficacia en la tuberculosis multirresistente está establecida.

*Mycobacterium bovis*, causante de la tuberculosis bovina y de la tuberculosis zoonótica humana, pertenece al complejo *M. tuberculosis*. Por ello, una actividad similar es biológicamente plausible. Sin embargo, la única publicación disponible es un estudio de secuenciación genómica sobre diversidad genética y resistencia de aislados de *M. bovis*; no evalúa el tratamiento con delamanid. La evidencia es, por tanto, solo indirecta.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para tuberculosis bovina.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [39487429](https://pubmed.ncbi.nlm.nih.gov/39487429/) | 2024 | Cohorte | BMC Genomics | Secuenciación del genoma completo de aislados de *M. bovis* de tuberculosis zoonótica: diversidad genética, virulencia y resistencia a fármacos. No estudia delamanid. |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 113875004 | DELTYBA 50 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Otsuka Novel Products Gmbh | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-delamanid-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de DELTYBA 50 MG COMPRIMIDOS RECUBIERTOS CON PELICULA (número de registro 113875004), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Deltyba está indicado como parte de un régimen de combinación adecuado para la tuberculosis pulmonar multirresistente a medicamentos (TB-MR) en pacientes adultos, adolescentes, niños y bebés con un peso corporal de al menos 10 kg cuando no es posible establecer un régimen de tratamiento eficaz por razones de resistencia o tolerabilidad (ver las secciones 4.2, 4.4 y 5.1).
> Se deben tener en cuenta las recomendaciones oficiales sobre el uso adecuado de agentes antibacterianos.

Fuente: [DELTYBA 50 MG COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/113875004/FT_113875004.html), sección 4.1 Indicaciones terapéuticas; número de registro 113875004; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-delamanid-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para tuberculosis bovina se apoya solo en una puntuación alta del modelo y en un único estudio genómico indirecto, sin datos de tratamiento con delamanid. Además, el estudio indica que *M. bovis* es intrínsecamente resistente a pirazinamida, lo que hace más relevante contar con datos propios de sensibilidad a delamanid.

**Para avanzar se necesita:**
- Datos de sensibilidad *in vitro* de aislados de *M. bovis* a delamanid (CMI).
- Estudios preclínicos o series de casos de uso de delamanid en tuberculosis zoonótica.
- Confirmación del mecanismo de acción y de las advertencias y contraindicaciones a partir del prospecto de la AEMPS.
- Valorar priorizar otras predicciones del mismo grupo con mayor respaldo, como "tuberculosis inactiva" (ensayo CRUSH-TB, NCT05766267, Fase 2/3, 288 participantes, activo sin reclutamiento), una vez aclarada la ambigüedad entre tuberculosis latente y activa.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL218650 (delamanid): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL218650) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de DELTYBA 50 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | Sección con fuente añadida | [DELTYBA 50 MG COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/113875004/FT_113875004.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

