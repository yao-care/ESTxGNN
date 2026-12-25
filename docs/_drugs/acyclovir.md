---
layout: default
title: Acyclovir
parent: Solo predicción del modelo (L5)
nav_order: 22
evidence_level: L5
indication_count: 10
monitor_inn: "Acyclovir"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "common wart", "post-infectious neuralgia", "hepatitis C induced liver cirrhosis", "eosinophilic pustular folliculitis", "sequela of COVID-19", "vulvovaginal candidiasis", "papular urticaria", "disease of orbital region", "epidemic keratoconjunctivitis"]
last_modified_at: 2026-12-25
description: "Acyclovir: nueva indicación predicha, queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: al menos 20"
---

# Acyclovir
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

## Aciclovir: antiviral análogo de nucleósido (inhibidor de la ADN polimerasa viral) → queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis)
{: .text-alpha }

## Resumen en Una Frase

Aciclovir es un antiviral que actúa sobre la ADN polimerasa de los herpesvirus y se comercializa en España en varias formas farmacéuticas.
El modelo TxGNN predice que podría ser efectivo para **queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis)**,
pero **no hay ensayos clínicos** y las **2 publicaciones** recuperadas no estudian el aciclovir en esta enfermedad, por lo que la predicción carece de respaldo clínico directo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis) |
| Puntaje de Predicción TxGNN | 0,9967 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 14; autorizadas no comercializadas: 1; revocadas o suspendidas: 5) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Acyclovir (traducción no oficial): «El aciclovir es un análogo sintético de nucleósido de purina con actividad inhibitoria in vitro e in vivo contra los virus del herpes simple tipo 1 (VHS-1) y tipo 2 (VHS-2) y el virus de la varicela-zóster (VVZ). La actividad inhibitoria del aciclovir es altamente selectiva debido a su afinidad por la enzima timidina cinasa (TK) codificada por el VHS y el VVZ.» Texto original en inglés: "Acyclovir is a synthetic purine nucleoside analogue with in vitro and in vivo inhibitory activity against herpes simplex virus types 1 (HSV-1), 2 (HSV-2), and varicella-zoster virus (VZV). The inhibitory activity of acyclovir is highly selective due to its affinity for the enzyme thymidine kinase (TK) encoded by HSV and VZV." ([DailyMed: acyclovir prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=499c6a98-0614-4ded-8526-909942bae8a4), versión del 2026-06-26; consultado el 2026-11-19). Según el conocimiento general, el aciclovir inhibe la ADN polimerasa de los herpesvirus tras ser fosforilado por la timidina cinasa viral, lo que lo hace selectivo para células infectadas.

Algunas queratitis epiteliales punteadas pueden tener una etiología herpética, de modo que existe un vínculo mecanístico plausible: si el agente causal fuera un herpesvirus, el aciclovir podría ser activo.

Sin embargo, las dos publicaciones recuperadas tratan de queratoconjuntivitis por microsporidios y de lipidosis corneal en pacientes con sida; ninguna evalúa el aciclovir. El puntaje alto del modelo no está respaldado por evidencia clínica. Dado que ningún estudio citado aborda directamente esta enfermedad con aciclovir, el nivel de evidencia es L5.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [21934222](https://pubmed.ncbi.nlm.nih.gov/21934222/) | 2011 | Serie de casos | Indian J Pathol Microbiol | Características de la queratoconjuntivitis microsporidial en una cohorte del este de la India; no implica aciclovir |
| [7825685](https://pubmed.ncbi.nlm.nih.gov/7825685/) | 1995 | Serie de casos | Am J Ophthalmol | Lipidosis corneal inducida por fármacos en dos pacientes con sida; no implica aciclovir |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 62736 | ACICLOVIR KERN PHARMA 200 mg COMPRIMIDOS DISPERSABLES EFG | COMPRIMIDO DISPERSABLE | Kern Pharma S.L. | Comercializada |
| 88775 | ACICLOVIR NORIDEM 250 MG POLVO PARA SOLUCION PARA PERFUSION EFG | POLVO PARA SOLUCIÓN PARA PERFUSIÓN | Noridem Enterprises Limited | Comercializada |
| 61721 | ACICLOVIR STADA 200 MG COMPRIMIDOS EFG | COMPRIMIDO | Laboratorio Stada S.L. | Comercializada |
| 62737 | ACICLOVIR KERN PHARMA 800 mg COMPRIMIDOS DISPERSABLES EFG | COMPRIMIDO RECUBIERTO | Kern Pharma S.L. | Comercializada |
| 56779 | ZOVIRAX 200 mg COMPRIMIDOS DISPERSABLES | COMPRIMIDO DISPERSABLE | Glaxosmithkline S.A. | Comercializada |

Se muestran 5 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

La lista puede ser parcial: se muestran solo 5 de las autorizaciones registradas.

<!-- review:begin es-lsmpc-20261225-acyclovir-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ACICLOVIR NORIDEM 250 MG POLVO PARA SOLUCION PARA PERFUSION EFG (número de registro 88775), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Aciclovir Noridem está indicado en pacientes inmunodeprimidos para:
> - Infecciones con el virus de la varicela zóster (VVZ)
> - Tratamiento y profilaxis de las infecciones por el virus del herpes simple (VHS)

Fuente: [ACICLOVIR NORIDEM 250 MG POLVO PARA SOLUCION PARA PERFUSION EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/88775/FT_88775.html), sección 4.1 Indicaciones terapéuticas; número de registro 88775; ficha técnica actualizada: 2026-09-14; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-acyclovir-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas** (nivel moderado): balsalazida, mesalazina, olsalazina, sulfasalazina y trospio. Se registran además interacciones de nivel no clasificado con adrenalina, anfotericina B, manitol, calcitriol, pantoprazol, glimepirida, doxiciclina, clotrimazol, morfina, metformina, omeprazol, sucralfato, palonosetrón, rosiglitazona y lansoprazol (se consultaron 100 interacciones en total).

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción tiene un puntaje alto, pero no existe ningún ensayo clínico ni publicación que estudie el aciclovir en la queratoconjuntivitis epitelial punteada; la evidencia se limita a la predicción del modelo (L5).

**Para avanzar se necesita:**
- Confirmar si la etiología herpética es relevante en esta entidad y buscar estudios que evalúen directamente el aciclovir
- Datos del mecanismo de acción y de las advertencias y contraindicaciones del prospecto
- Evaluar la compatibilidad de vías de administración (p. ej., pomada oftálmica) para uso ocular
- Si se confirma interés, diseñar un estudio clínico exploratorio en pacientes con queratitis epitelial punteada de sospecha herpética

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: acyclovir prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=499c6a98-0614-4ded-8526-909942bae8a4) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ACICLOVIR NORIDEM 250 MG POLVO PARA SOLUCION PARA PERFUSION EFG | Sección con fuente añadida | [ACICLOVIR NORIDEM 250 MG POLVO PARA SOLUCION PARA PERFUSION EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/88775/FT_88775.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

