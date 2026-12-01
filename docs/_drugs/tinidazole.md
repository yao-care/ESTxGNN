---
layout: default
title: Tinidazole
parent: Solo predicción del modelo (L5)
nav_order: 795
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "Tinidazole"
predicted_indications: ["postmenopausal atrophic vaginitis", "ulceration of vulva", "vulvar neoplasm", "breast fibrocystic disease", "AIDS", "apocrine adenosis of breast", "blunt duct adenosis of breast", "congenital human immunodeficiency virus", "AIDS related complex", "benign mammary dysplasia"]
description: "Tinidazole: nueva indicación predicha, Vaginitis atrófica posmenopáusica (postmenopausal atrophic vaginitis) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 1 (comercializadas: 1)"
---

# Tinidazole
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

## Tinidazole: Vaginitis atrófica posmenopáusica (postmenopausal atrophic vaginitis)
{: .text-alpha }

## Resumen en Una Frase

Tinidazol es un antimicrobiano de la familia de los 5-nitroimidazoles, utilizado originalmente para tratar infecciones por protozoos y bacterias anaerobias (giardiasis, amebiasis, tricomoniasis, vaginosis bacteriana).
El modelo TxGNN predice que podría ser efectivo para **vaginitis atrófica posmenopáusica**,
pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección concreta; la predicción se basa solo en el modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Vaginitis atrófica posmenopáusica (postmenopausal atrophic vaginitis) |
| Puntaje de Predicción TxGNN | 0.9993 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Tinidazole (traducción no oficial): «El tinidazol es un agente antiprotozoario y antibacteriano.. […] El tinidazol es un agente antiprotozoario y antibacteriano. El grupo nitro del tinidazol es reducido por extractos celulares de Trichomonas. El radical nitro libre generado como resultado de esta reducción puede ser responsable de la actividad antiprotozoaria.» Texto original en inglés: "Tinidazole is an antiprotozoal, antibacterial agent.. […] Tinidazole is an antiprotozoal, antibacterial agent. The nitro- group of tinidazole is reduced by cell extracts of Trichomonas. The free nitro radical generated as a result of this reduction may be responsible for the antiprotozoal activity." ([DailyMed: Tindazole (tinidazole) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=45fa3ebd-52da-4987-82a1-4a64f99785a7), versión del 2026-08-18; consultado el 2026-11-19). Según la información conocida, tinidazol pertenece a la clase de los 5-nitroimidazoles, su eficacia en infecciones vaginales por *Trichomonas* y vaginosis bacteriana está establecida, y mecanísticamente su utilidad se limitaría a escenarios con componente infeccioso.

La vaginitis atrófica posmenopáusica se debe principalmente a la deficiencia de estrógenos y no a una infección. Por ello, el mecanismo antimicrobiano difícilmente abordaría la patología central; en el mejor de los casos, el beneficio se limitaría a infecciones secundarias.

El alto puntaje de TxGNN probablemente refleja la cercanía en la red del conocimiento con las indicaciones vaginales ya existentes (vaginitis, vulvovaginitis), más que un vínculo biológico demostrado. Esta predicción debe interpretarse con cautela.

### Otras predicciones del modelo (contexto)

| Rank | Indicación predicha | Puntaje TxGNN | Nivel de evidencia |
|------|------|------|------|
| 2 | Ulceración de la vulva | 0.9987 | L5 |
| 3 | Neoplasia vulvar | 0.9986 | L5 |
| 4 | Enfermedad fibroquística de la mama | 0.9975 | L5 |
| 5 | SIDA | 0.9969 | L4 |

Ninguna cuenta con evidencia clínica directa. En el caso del SIDA, la literatura solo respalda un beneficio indirecto (tratar coinfecciones como amebiasis, tricomoniasis o giardiasis), no una actividad antirretroviral.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para vaginitis atrófica posmenopáusica.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para vaginitis atrófica posmenopáusica.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 52568 | TRICOLAM COMPRIMIDOS | COMPRIMIDO RECUBIERTO | Farmasierra Laboratorios S.L. | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

## Consideraciones de Seguridad

- **Contraindicaciones / condiciones de riesgo (grafo de conocimiento, no texto del prospecto)**: epilepsia, neutropenia, agranulocitosis, enfermedad del sistema nervioso periférico y neuropatía periférica.
- **Interacciones Farmacológicas**: se identificaron 100 interacciones; las 20 mostradas son todas de nivel moderado, entre ellas paclitaxel, adalimumab, trastuzumab emtansina, etinilestradiol, etanol, estradiol, amiodarona, amobarbital, apalutamida, atorvastatina, auranofina, bexaroteno, bortezomib, brentuximab vedotina, brigatinib, butalbital, cabazitaxel, capecitabina, levodopa y abametapir (tópico). Destaca la interacción con etanol y con estrógenos, relevante para la población posmenopáusica.

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción carece de ensayos clínicos y literatura, y su racionalidad biológica es débil: la vaginitis atrófica es de origen hormonal, no infeccioso. El puntaje alto proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (MOA) y análisis del vínculo mecanístico
- Advertencias y contraindicaciones del prospecto de la AEMPS (texto de indicación incluido), pendientes de obtener
- Evidencia clínica o preclínica de que un componente infeccioso anaerobio/protozoario contribuya a la vaginitis atrófica
- Evaluación de compatibilidad de vía de administración
- Revisión de seguridad dados los riesgos señalados (neutropenia, neuropatía, epilepsia) y las interacciones

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Tindazole (tinidazole) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=45fa3ebd-52da-4987-82a1-4a64f99785a7) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

