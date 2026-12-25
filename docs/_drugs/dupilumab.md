---
layout: default
title: Dupilumab
parent: Solo predicción del modelo (L5)
nav_order: 271
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "DUPILUMAB"
predicted_indications: ["bronchitis", "acne keloid", "exanthem (disease)", "neonatal dermatomyositis", "acrodermatitis chronica atrophicans", "amyopathic dermatomyositis", "secondary interstitial lung disease specific to childhood associated with a connective tissue disease", "hydroa vacciniforme, familial", "severe nonproliferative diabetic retinopathy"]
description: "Dupilumab: nueva indicación predicha, bronquitis (bronchitis) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 4 (comercializadas: 4)"
---

# Dupilumab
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

## Dupilumab: bronquitis (bronchitis)
{: .text-alpha }

## Resumen en Una Frase

Dupilumab es un anticuerpo monoclonal que bloquea el receptor alfa de la interleucina 4 (IL-4Rα), con autorizaciones vigentes en España.
El modelo TxGNN predice que podría ser efectivo para **bronquitis (bronchitis)**, pero ningún estudio evalúa dupilumab directamente en esta enfermedad: el nivel de evidencia es **L5** (solo predicción del modelo). Los estudios disponibles se refieren a enfermedades relacionadas (asma, EPOC con inflamación tipo 2, rinosinusitis crónica y bronquiolitis eosinofílica).

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | bronquitis (bronchitis) |
| Puntaje de Predicción TxGNN | 0.9992 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 4 de 4) |
| Número de Autorizaciones | 4 (comercializadas: 4) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Dupilumab bloquea la subunidad IL-4Rα y, con ello, la señalización de IL-4 e IL-13, que impulsa la inflamación tipo 2 de las vías respiratorias. Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Dupilumab (traducción no oficial): «Dupilumab es un anticuerpo monoclonal humano IgG4 que inhibe la señalización de la interleucina-4 (IL-4) y la interleucina-13 (IL-13) al unirse específicamente a la subunidad IL-4Rα, compartida por los complejos de receptores de IL-4 e IL-13. Dupilumab inhibe la señalización de IL-4 a través del receptor de tipo I y la señalización tanto de IL-4 como de IL-13 a través del receptor de tipo II.» Texto original en inglés: "Dupilumab is a human monoclonal IgG4 antibody that inhibits interleukin-4 (IL-4) and interleukin-13 (IL-13) signaling by specifically binding to the IL-4Rα subunit shared by the IL-4 and IL-13 receptor complexes. Dupilumab inhibits IL-4 signaling via the Type I receptor and both IL-4 and IL-13 signaling through the Type II receptor." ([DailyMed: Dupixent (dupilumab) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=595f437d-2729-40bb-9c62-c8ece1f82780), versión del 2026-04-22; consultado el 2026-11-19).

Esta lógica es pertinente en enfermedades respiratorias con fenotipo eosinofílico o tipo 2, como el asma, la EPOC tipo 2 y la bronquitis plástica eosinofílica pediátrica. Por ello, un subgrupo de pacientes con bronquitis de perfil tipo 2 podría beneficiarse.

Sin embargo, "bronquitis" es una etiqueta genérica y heterogénea (infecciosa, crónica, eosinofílica). La evidencia es indirecta y, en el mejor de los casos, aplicable solo a fenotipos tipo 2 concretos. Ningún estudio citado prueba dupilumab en bronquitis como tal.

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT04362501](https://clinicaltrials.gov/study/NCT04362501) | Fase 2 | Completado | 33 | Dupilumab frente a placebo en rinosinusitis crónica sin pólipos nasales. No es un ensayo de bronquitis; relevancia indirecta (biología tipo 2 de la vía aérea) |

## Evidencia de Literatura

Ninguna publicación estudia dupilumab directamente en bronquitis. Se listan las más cercanas:

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [34597534](https://pubmed.ncbi.nlm.nih.gov/34597534/) | 2022 | ECA (extensión abierta) | Lancet Respir Med | Seguridad y eficacia a largo plazo de dupilumab en asma moderada-grave (TRAVERSE) |
| [30273510](https://pubmed.ncbi.nlm.nih.gov/30273510/) | 2019 | Metaanálisis de ECA | J Asthma | Seguridad y eficacia de dupilumab en asma no controlada |
| [42617837](https://pubmed.ncbi.nlm.nih.gov/42617837/) | 2026 | Comparación indirecta ajustada | Chest | Mepolizumab y dupilumab sin diferencia significativa en exacerbaciones de EPOC con fenotipo eosinofílico |
| [42839285](https://pubmed.ncbi.nlm.nih.gov/42839285/) | 2026 | Cohorte real | Respir Res | Efectividad de dupilumab en EPOC en práctica clínica multicéntrica alemana |
| [42511891](https://pubmed.ncbi.nlm.nih.gov/42511891/) | 2026 | Serie de casos | Biomedicines | 12 pacientes con EPOC tipo 2 tratados con dupilumab por uso compasivo |
| [39904363](https://pubmed.ncbi.nlm.nih.gov/39904363/) | 2025 | Revisión | Tuberc Respir Dis | Terapias farmacológicas para prevenir exacerbaciones de EPOC |
| [38488768](https://pubmed.ncbi.nlm.nih.gov/38488768/) | 2024 | Revisión | Pediatr Pulmonol | Nuevas terapias en bronquitis plástica eosinofílica pediátrica |
| [41672525](https://pubmed.ncbi.nlm.nih.gov/41672525/) | 2026 | Reporte de casos | Intern Med | Dos casos de bronquiolitis eosinofílica tratados con biológicos, incluido dupilumab |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1171229018 | DUPIXENT 300 MG SOLUCION INYECTABLE EN PLUMA PRECARGADA | SOLUCIÓN INYECTABLE | Sanofi Winthrop Industrie | Comercializada |
| 1171229014 | DUPIXENT 200 MG SOLUCION INYECTABLE EN PLUMA PRECARGADA | SOLUCIÓN INYECTABLE | Sanofi Winthrop Industrie | Comercializada |
| 1171229006 | DUPIXENT 300 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA | SOLUCIÓN INYECTABLE | Sanofi Winthrop Industrie | Comercializada |
| 1171229010 | DUPIXENT 200 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA | SOLUCIÓN INYECTABLE | Sanofi Winthrop Industrie | Comercializada |

Se muestran las 4 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-dupilumab-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de DUPIXENT 300 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA (número de registro 1171229006), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Dermatitis atópica
> Adultos y adolescentes
> Dupixent está indicado para el tratamiento de la dermatitis atópica de moderada a grave en pacientes adultos y adolescentes a partir de 12 años que son candidatos a tratamiento sistémico.

Fuente: [DUPIXENT 300 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1171229006/FT_1171229006.html), sección 4.1 Indicaciones terapéuticas; número de registro 1171229006; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-dupilumab-1 -->

## Consideraciones de Seguridad

**Interacciones Farmacológicas** (53 registradas; principales):
- **Mayor**: adalimumab, baricitinib, certolizumab pegol, cladribina.
- **Moderada**: warfarina, roflumilast, alefacept, alemtuzumab, anakinra, azatioprina, canakinumab, ciclosporina, denosumab, dimetilfumarato, diroximel fumarato y la vacuna viva contra el cólera.
- **Menor**: sales de zinc (acetato, gluconato, sulfato, cloruro).

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La puntuación del modelo es alta, pero ningún estudio evalúa dupilumab en bronquitis; la evidencia disponible corresponde a otras enfermedades (asma, EPOC, rinosinusitis, bronquiolitis eosinofílica), por lo que el nivel es L5.

**Para avanzar se necesita:**
- Definir el fenotipo de bronquitis (p. ej., eosinofílica o tipo 2) en el que tendría sentido la hipótesis.
- Estudios o ensayos que evalúen dupilumab directamente en ese fenotipo.
- Datos detallados del mecanismo de acción y de las advertencias y contraindicaciones del prospecto.
- Plan de seguimiento de seguridad, incluidas las interacciones con inmunosupresores y otros biológicos.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Dupixent (dupilumab) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=595f437d-2729-40bb-9c62-c8ece1f82780) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de DUPIXENT 300 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA | Sección con fuente añadida | [DUPIXENT 300 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1171229006/FT_1171229006.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

