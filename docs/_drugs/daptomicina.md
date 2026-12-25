---
layout: default
title: Daptomicina
parent: Solo predicción del modelo (L5)
nav_order: 291
evidence_level: L5
indication_count: 9
drugbank_id: DB00080
monitor_inn: "Daptomycin"
predicted_indications: ["osteoarthritis", "rheumatoid arthritis", "gout", "pseudoachondroplasia", "acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia", "brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachyolmia-amelogenesis imperfecta syndrome"]
last_modified_at: 2026-12-25
description: "Daptomicina: nueva indicación predicha, Artrosis (osteoarthritis) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: al menos 20"
---

# Daptomicina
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

## Daptomicina: Artrosis (osteoarthritis)
{: .text-alpha }

## Resumen en Una Frase

Daptomicina es un antibiótico lipopéptido cíclico dirigido contra bacterias grampositivas. El modelo TxGNN predice que podría ser útil para **artrosis (osteoarthritis)**, pero la literatura compilada trata sobre infecciones osteoarticulares y no sobre la artrosis degenerativa. Por ello, la evidencia que respalda esta dirección es muy limitada: no hay ensayos clínicos y ninguna publicación estudia directamente la artrosis como enfermedad.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Artrosis (osteoarthritis) |
| Puntaje de Predicción TxGNN | 0.9986 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 14; autorizadas no comercializadas: 4; revocadas o suspendidas: 2) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Daptomicina (traducción no oficial): «La daptomicina es un fármaco antibacteriano. […] La daptomicina se une a las membranas celulares bacterianas y provoca una rápida despolarización del potencial de membrana. Esta pérdida del potencial de membrana provoca la inhibición de la síntesis de ADN, ARN y proteínas, lo que da lugar a la muerte celular bacteriana.» Texto original en inglés: "Daptomycin is an antibacterial drug. […] Daptomycin binds to bacterial cell membranes and causes a rapid depolarization of membrane potential. This loss of membrane potential causes inhibition of DNA, RNA, and protein synthesis, which results in bacterial cell death." ([DailyMed: Dapzura Rt (daptomycin) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cb1283e1-35b8-425c-b338-d9ac0c7161f8), versión del 2022-01-25; consultado el 2026-12-21). Según la información conocida, daptomicina es un antibiótico lipopéptido cíclico que actúa sobre la membrana de bacterias grampositivas.

No existe un vínculo mecanístico directo entre daptomicina y la patología de la artrosis. El puntaje elevado probablemente se debe a la proximidad en la red del modelo con términos de infecciones articulares. La literatura recuperada describe el uso antibacteriano de daptomicina en infecciones osteoarticulares (infección de prótesis articular, artritis séptica, infecciones óseas y articulares por grampositivos). Eso es su uso antimicrobiano establecido, no un tratamiento de la artrosis degenerativa.

Cualquier relevancia queda limitada a articulaciones infectadas o a la artroplastia, y no a la modificación de la enfermedad artrósica. Por esta razón, la predicción debe considerarse una hipótesis del modelo y no una indicación respaldada.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Ninguna de las publicaciones estudia daptomicina como tratamiento de la artrosis; todas se refieren a infecciones articulares o a casos en pacientes con artrosis. Se listan las más relevantes.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [17999973](https://pubmed.ncbi.nlm.nih.gov/17999973/) | 2008 | Cohorte (registro CORE) | J Antimicrob Chemother | Resultados de daptomicina frente a terapia estándar en infecciones osteoarticulares asociadas a bacteriemia por *S. aureus* |
| [22511636](https://pubmed.ncbi.nlm.nih.gov/22511636/) | 2012 | Cohorte (serie retrospectiva) | J Antimicrob Chemother | Eficacia y seguridad de daptomicina en infecciones periprotésicas de cadera y rodilla |
| [23519823](https://pubmed.ncbi.nlm.nih.gov/23519823/) | 2013 | Cohorte retrospectiva | Int Orthop | Seguridad y eficacia de daptomicina a dosis altas con rifampicina en infecciones osteoarticulares por grampositivos |
| [26235888](https://pubmed.ncbi.nlm.nih.gov/26235888/) | 2015 | Cohorte retrospectiva | Int J Antimicrob Agents | Daptomicina a dosis altas (>6 mg/kg) en infecciones óseas, articulares y asociadas a implantes por grampositivos |
| [21477701](https://pubmed.ncbi.nlm.nih.gov/21477701/) | 2010 | Cohorte (registro EU-CORE) | Med Clin (Barc) | Experiencia clínica con daptomicina en hospitales españoles |
| [23312602](https://pubmed.ncbi.nlm.nih.gov/23312602/) | 2013 | Encuesta/Revisión | Int J Antimicrob Agents | Práctica actual en el manejo de infecciones de prótesis articular en adultos |
| [25650692](https://pubmed.ncbi.nlm.nih.gov/25650692/) | 2015 | Estudio de vigilancia microbiológica | Surg Infect | Perfil microbiológico de estafilococos en infecciones osteoarticulares |
| [22854340](https://pubmed.ncbi.nlm.nih.gov/22854340/) | 2012 | Estudio in vitro | J Antibiot | Sensibilidad *in vitro* de *S. aureus* y *S. epidermidis* aislados de infecciones de prótesis articular |
| [32206362](https://pubmed.ncbi.nlm.nih.gov/32206362/) | 2020 | Reporte de caso | Case Rep Orthop | Artritis séptica crónica por *Corynebacterium striatum* en un paciente con artrosis derivado para artroplastia de rodilla |
| [41853106](https://pubmed.ncbi.nlm.nih.gov/41853106/) | 2026 | Reporte de caso | ASM Case Rep | Artritis séptica por *Corynebacterium propinquum* en una articulación nativa |

## Información de Mercado en España

Según los datos locales, el medicamento figura como comercializado. Se muestran las principales; los registros no incluyen texto de indicación aprobada.

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 83056 | DAPTOMICINA SALA 350 MG POLVO PARA SOLUCION INYECTABLE Y PARA PERFUSION EFG | POLVO PARA SOLUCIÓN INYECTABLE Y PARA PERFUSIÓN | Laboratorio Reig Jofre, S.A. | Comercializada |
| 85752 | DAPTOMICINA CIPLA 500 MG POLVO PARA SOLUCION INYECTABLE Y PARA PERFUSION EFG | POLVO PARA SOLUCIÓN INYECTABLE Y PARA PERFUSIÓN | Cipla Europe N.V. | Comercializada |
| 82670 | DAPTOMICINA XELLIA 500 MG POLVO PARA SOLUCION INYECTABLE Y PARA PERFUSION EFG | POLVO PARA SOLUCIÓN INYECTABLE Y PARA PERFUSIÓN | Xellia Pharmaceuticals Aps | Comercializada |
| 89475 | DAPTOMICINA HIKMA 500 MG POLVO PARA SOLUCIÓN INYECTABLE Y PARA PERFUSIÓN EFG | POLVO PARA SOLUCIÓN INYECTABLE Y PARA PERFUSIÓN | Hikma Farmaceutica (Portugal) S.A. | Comercializada |
| 82294 | DAPTOMICINA AVALON 350 MG POLVO PARA SOLUCION INYECTABLE Y PARA PERFUSION EFG | POLVO PARA SOLUCIÓN INYECTABLE Y PARA PERFUSIÓN | Avalon Laboratorios S.L. | Comercializada |

Se muestran 5 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-daptomicina-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de DAPTOMICINA DR. REDDYS 500 MG POLVO PARA SOLUCION INYECTABLE Y PARA PERFUSION EFG (número de registro 82484), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Daptomicina Dr. Reddys está indicado para el tratamiento de las siguientes infecciones (ver secciones 4.4 y 5.1).
> - Pacientes adultos y pediátricos (de 1 a 17 años de edad) con infecciones complicadas de piel y partes blandas (IPPBc).

Fuente: [DAPTOMICINA DR. REDDYS 500 MG POLVO PARA SOLUCION INYECTABLE Y PARA PERFUSION EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/82484/FT_82484.html), sección 4.1 Indicaciones terapéuticas; número de registro 82484; ficha técnica actualizada: 2026-12-09; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-daptomicina-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Ninguna publicación ni ensayo estudia directamente la artrosis degenerativa con daptomicina; la literatura se limita a su uso antibacteriano en infecciones articulares, por lo que el nivel de evidencia es L5. El puntaje alto del modelo refleja probablemente proximidad con términos de infección articular y no un efecto terapéutico.

**Para avanzar se necesita:**
- Datos del mecanismo de acción y una hipótesis biológica que vincule daptomicina con la patología de la artrosis
- Estudios preclínicos específicos en modelos de artrosis
- Información de seguridad completa del prospecto (advertencias y contraindicaciones)

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Dapzura Rt (daptomycin) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cb1283e1-35b8-425c-b338-d9ac0c7161f8) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Dapzura Rt (daptomycin) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cb1283e1-35b8-425c-b338-d9ac0c7161f8) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de DAPTOMICINA DR. REDDYS 500 MG POLVO PARA SOLUCION INYECTABLE Y PARA PERFUSION EFG | Sección con fuente añadida | [DAPTOMICINA DR. REDDYS 500 MG POLVO PARA SOLUCION INYECTABLE Y PARA PERFUSION EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/82484/FT_82484.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

