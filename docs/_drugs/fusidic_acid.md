---
layout: default
title: Fusidic Acid
parent: Solo predicción del modelo (L5)
nav_order: 366
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "fusidic acid"
predicted_indications: ["exposure keratitis", "non-human animal disease", "otitis externa", "postinfectious vasculitis", "post-bacterial disorder", "post-infectious syndrome", "infective urethral stricture", "Chagas cardiomyopathy", "infection-related hemolytic uremic syndrome", "parasitic eyelid infestation"]
description: "Fusidic Acid: nueva indicación predicha, Queratitis por exposición (exposure keratitis) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 14 (comercializadas: 9; autorizadas no comercializadas: 3)"
---

# Fusidic Acid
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

## Fusidic Acid: Queratitis por exposición (exposure keratitis)
{: .text-alpha }

## Resumen en Una Frase

El ácido fusídico es un antibiótico utilizado originalmente para infecciones bacterianas, principalmente cutáneas por bacterias Gram-positivas como *Staphylococcus aureus*, en forma de crema y gel oftálmico.
El modelo TxGNN predice que podría ser efectivo para **queratitis por exposición**, pero actualmente solo respalda esta dirección **1 publicación** (una serie de casos sin relación directa con el fármaco) y **ningún ensayo clínico**.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Queratitis por exposición (exposure keratitis) |
| Puntaje de Predicción TxGNN | 0.9995 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 9 de 14; autorizadas no comercializadas: 3; revocadas o suspendidas: 2) |
| Número de Autorizaciones | 14 (comercializadas: 9) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Fusidic Acid es (traducción no oficial): «Inhibidor del factor de elongación G». Texto original en inglés: "Elongation factor G inhibitor" ([ChEMBL CHEMBL374975 (fusidic acid): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL374975), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, el ácido fusídico inhibe la síntesis proteica bacteriana al bloquear el factor de elongación G (EF-G), con actividad marcada frente a bacterias Gram-positivas como *Staphylococcus aureus*. Su eficacia en infecciones cutáneas está bien establecida y existe una formulación oftálmica (Fucithalmic gel oftálmico) autorizada en España.

En la queratitis por exposición, la superficie corneal dañada y seca puede sufrir sobreinfección bacteriana, que en teoría podría ser objetivo de un antibiótico tópico. Esta es la única base mecanística para la predicción.

Sin embargo, el vínculo es indirecto. La única publicación recuperada es una serie de casos sobre infecciones oculares por *Tsukamurella*, que no evalúa la eficacia del ácido fusídico en la queratitis por exposición. El puntaje elevado del modelo no está respaldado por datos clínicos.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [31246677](https://pubmed.ncbi.nlm.nih.gov/31246677/) | 2019 | Serie de casos | Cornea | Describe las manifestaciones oftálmicas de infecciones por *Tsukamurella* (la mayor serie publicada), con énfasis en espectro clínico, factores de riesgo, tratamiento y evolución, incluido el primer caso de infección de implante ocular tras enucleación. No evalúa el ácido fusídico. |

---

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 84020 | ACIDO FUSIDICO REDOXFARMA 20 MG/G CREMA | CREMA | Redox Farma S.L.U. | Comercializada |
| 57812 | FUCITHALMIC 10 mg/g GEL OFTALMICO | GEL OFTÁLMICO | Amdipharm Limited | Comercializada |
| 58016 | FUCIDINE 20 mg/g CREMA | CREMA | Laboratorios Leo Pharma S.A. | Comercializada |
| 74064 | ACIDO FUSIDICO ISDIN 20 mg/g CREMA | CREMA | Isdin S.A. | Comercializada |
| 88820 | FUCIBET LIPID 20 MG/G + 1 MG/G CREMA | CREMA | Leo Pharma A/S | Comercializada |
| 20000217IP | FUCIBET 20 MG/G + 1 MG/G CREMA | CREMA | Leo Pharma A/S | Comercializada |
| 60797 | FUCIBET 20 mg/g + 1 mg/g CREMA | CREMA | Laboratorios Leo Pharma S.A. | Comercializada |
| 62403 | FUCIDINE H, 20 mg/g + 10 mg/g CREMA | CREMA | Leo Pharma A/S | Comercializada |
| 83985 | FUSICUTANBETA 20 MG/G + 1 MG/G CREMA | CREMA | Mibe Pharma España S.L.U. | Comercializada |
| 90887 | CORTIFUSIN 20 MG/G + 1 MG/G CREMA | CREMA | Laboratoires Bailleul S.A. | Autorizada, no comercializada |

Se muestran 10 de 14 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

---

<!-- review:begin es-lsmpc-20261225-fusidic_acid-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de FUCIDINE 20 mg/g CREMA (número de registro 58016), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Fucidine crema está indicado en el tratamiento a corto plazo de las siguientes infecciones cutáneas superficiales en adultos y niños (ver sección 5.1.):
> • impétigo y dermatosis impetiginizada:
> - en el tratamiento local de formas localizadas con un pequeño número de lesiones,
> - en el tratamiento local combinado con un tratamiento antibiótico sistémico adecuado para formas más extensas.
> • desinfección de zonas microbianas cutáneo-mucosas, en portadores de estafilococos y en pacientes con infecciones recurrentes por estafilococos, concretamente forunculosis.

Fuente: [FUCIDINE 20 mg/g CREMA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/58016/FT_58016.html), sección 4.1 Indicaciones terapéuticas; número de registro 58016; ficha técnica actualizada: 2026-11-06; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-fusidic_acid-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento** (relaciones fármaco-enfermedad, no texto del prospecto): insuficiencia hepática, enfermedad renal, enfermedad hepática, enfermedad de la vesícula biliar, queratitis por herpes simple, glaucoma (incluido el de ángulo abierto), hipertensión ocular, diabetes mellitus, cetoacidosis diabética, fibrilación auricular, miastenia gravis, colitis (incluida la asociada a *Clostridium difficile*), conjuntivitis, infecciones oculares, bloqueo auriculoventricular y síndrome de Wolff-Parkinson-White, entre otras. Varias de ellas podrían corresponder a los componentes corticoides de las asociaciones y no al ácido fusídico en sí, por lo que deben verificarse con el prospecto.
- **Interacciones farmacológicas**: no se encontraron registros de interacciones en los datos compilados.

<!-- review:begin es-lic-20261105-fusidic_acid-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Se muestran 5 de las 13 autorizaciones vigentes (todas de medicamentos de un solo principio activo en el registro; varias son asociaciones con corticoide según su denominación)." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-fusidic_acid-1 -->

Consultar el prospecto para la información oficial de advertencias y contraindicaciones.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción tiene un puntaje alto, pero carece de ensayos clínicos y de literatura que evalúe el ácido fusídico en queratitis por exposición. El único estudio recuperado es una serie de casos indirecta, por lo que el respaldo equivale a un nivel L4 con vínculo mecanístico débil.

**Para avanzar se necesita:**
- Datos del mecanismo de acción confirmados desde fuentes oficiales.
- Advertencias y contraindicaciones del prospecto de la AEMPS, necesarias para el cribado de seguridad (especialmente por las contraindicaciones oculares como queratitis herpética y glaucoma).
- Estudios que evalúen la eficacia y seguridad del ácido fusídico oftálmico en queratitis por exposición o sobreinfección corneal.
- Datos de resistencia local de *S. aureus* al ácido fusídico.
- Evaluación de compatibilidad de vías de administración (gel oftálmico existente frente a la necesidad de la nueva indicación).
- Otras predicciones de mayor plausibilidad biológica, como la otitis externa (nivel L4, mecanismo antibacteriano plausible aunque sin datos de eficacia), podrían priorizarse para investigación.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "Se muestran 5 de las 13 autorizaciones vigentes (todas de medicamentos de un solo principio activo en el registro; varias son asociaciones c" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL374975 (fusidic acid): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL374975) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de FUCIDINE 20 mg/g CREMA | Sección con fuente añadida | [FUCIDINE 20 mg/g CREMA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/58016/FT_58016.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

