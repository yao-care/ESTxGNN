---
layout: default
title: Finasteride
parent: Solo predicción del modelo (L5)
nav_order: 337
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
monitor_inn: "Finasteride"
predicted_indications: ["Ambras type hypertrichosis universalis congenita", "hypertrichosis (disease)", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "familial isolated trichomegaly"]
description: "Finasteride: nueva indicación predicha, Ambras type hypertrichosis universalis congenita (nivel de evidencia L5). En España, autorizaciones de la AEMPS: al menos 20"
---

# Finasteride
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **6** 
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

## Finasteride: Ambras type hypertrichosis universalis congenita
{: .text-alpha }

## Resumen en Una Frase

Finasterida es un inhibidor de la 5-alfa-reductasa tipo II, utilizado originalmente para el tratamiento de la hiperplasia prostática benigna.
El modelo TxGNN predice que podría ser efectivo para **hipertricosis**, aunque la evidencia es muy limitada: **0 ensayos clínicos** y **4 publicaciones** indirectas (revisiones narrativas y un artículo metodológico) respaldan esta dirección.

*Nota: la predicción con mayor puntaje del modelo es "hipertricosis universalis congénita tipo Ambras" (0,9999), pero carece de cualquier evidencia. Se presenta la segunda predicción, la hipertricosis, por ser la que cuenta con alguna literatura relacionada, y se comenta la primera en el apartado de mecanismo.*

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Ambras type hypertrichosis universalis congenita |
| Puntaje de Predicción TxGNN | 0.9999 |
| Nivel de Evidencia | L5 (hipertricosis); L5 (Ambras) |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 9; autorizadas no comercializadas: 1; revocadas o suspendidas: 10) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Finasteride (traducción no oficial): «El desarrollo y el agrandamiento de la glándula prostática dependen del potente andrógeno 5α-dihidrotestosterona (DHT). La 5α-reductasa de tipo II metaboliza la testosterona a DHT en la glándula prostática, el hígado y la piel. […] La finasterida es un inhibidor competitivo y específico de la 5α-reductasa de tipo II, con la que forma lentamente un complejo enzimático estable.» Texto original en inglés: "The development and enlargement of the prostate gland is dependent on the potent androgen, 5α-dihydrotestosterone (DHT). Type II 5α-reductase metabolizes testosterone to DHT in the prostate gland, liver and skin. […] Finasteride is a competitive and specific inhibitor of Type II 5α-reductase with which it slowly forms a stable enzyme complex." ([DailyMed: Proscar (finasteride) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6f988153-fc74-4ca4-b29a-111f750c4a4b), versión del 2026-03-18; consultado el 2026-11-19). Según la información conocida, finasterida inhibe la 5-alfa-reductasa tipo II (gen SRD5A2), enzima que convierte la testosterona en dihidrotestosterona (DHT). Su eficacia en la hiperplasia prostática benigna está comprobada y se emplea también en la alopecia androgenética masculina.

La relación con la nueva indicación es solo parcial. La supresión de DHT tiene fundamento en trastornos del cabello dependientes de andrógenos, como el hirsutismo y la alopecia androgenética. Sin embargo, la hipertricosis es típicamente independiente de andrógenos (congénita, inducida por fármacos o paraneoplásica), por lo que el ajuste mecanístico es limitado.

Para la predicción de mayor puntaje (síndrome de Ambras), la conexión es aún más débil: se asocia a reordenamientos genómicos que afectan la regulación de TRPS1 y no es principalmente androgénica. El puntaje elevado proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica ni un mecanismo plausible demostrado. Además, la finasterida está contraindicada en el embarazo por el riesgo de anomalías genitales en fetos masculinos, lo que limita cualquier uso en cuadros congénitos o pediátricos.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [12223963](https://pubmed.ncbi.nlm.nih.gov/12223963/) | 2002 | Revisión | Annales de dermatologie et de vénéréologie | Distingue hipertricosis (zonas no dependientes de andrógenos) de hirsutismo; en adultos suele ser iatrogénica, metabólica, nutricional o paraneoplásica |
| [10330884](https://pubmed.ncbi.nlm.nih.gov/10330884/) | 1999 | Revisión | Therapeutische Umschau | Revisa opciones terapéuticas para alopecia androgenética e hirsutismo; no aporta datos de finasterida en hipertricosis |
| [12942187](https://pubmed.ncbi.nlm.nih.gov/12942187/) | 2003 | Revisión | Der Hautarzt | Menciona finasterida para la alopecia masculina y láser para hipertricosis e hirsutismo |
| [12444520](https://pubmed.ncbi.nlm.nih.gov/12444520/) | 2002 | Artículo metodológico | Der Hautarzt | Describe TrichoScan, herramienta de análisis digital del cabello; no es un estudio de eficacia |

Ninguna publicación es un estudio controlado de finasterida en hipertricosis; la evidencia es indirecta.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 71064 | FINASTERIDA NORMON 1 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Normon S.A. | Comercializada |
| 76704 | FINASTERIDA CINFA 1 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Cinfa S.A. | Comercializada |
| 68042 | FINASTERIDA BENEL 5 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Farmalider S.A. | Comercializada |
| 86827 | ALOCARE 2,275 MG/ML SOLUCION PARA PULVERIZACION CUTANEA | SOLUCIÓN PARA PULVERIZACIÓN CUTÁNEA | Industrial Farmaceutica Cantabria S.A. | Comercializada |
| 72113 | FINASTERIDA VIATRIS 1 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Viatris Limited | Comercializada |
| 78259 | FINASTERIDA AUROVITAS 1 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Aurovitas Spain, S.A.U. | Comercializada |
| 69257 | LITACE 5 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Ababor Pharmaceuticals S.L. | Comercializada |
| 76811 | FINASTERIDA BIORGA 1 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratoires Bailleul S.A. | Comercializada |
| 88249 | FINASTERIDA COMBIX 1 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Combix S.L.U. | Comercializada |
| 68467 | FINASTERIDA TARBIS 5 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Tarbis Farma S.L. | Autorizada, no comercializada |

Se muestran 10 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

Se observan presentaciones de 1 mg y de 5 mg, además de una formulación tópica (Alocare, solución cutánea).

<!-- review:begin es-lic-20261105-finasteride-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Existen 20 autorizaciones vigentes, todas de medicamentos de un solo principio activo. Se observan presentaciones de 1 mg y de 5 mg, además de una formulación tópica (Alocare, solución cutánea)." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-finasteride-1 -->

<!-- review:begin es-lsmpc-20261225-finasteride-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de FINASTERIDA NORMON 1 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG (número de registro 71064), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Finasterida 1 mg está indicado para el tratamiento de la primera etapa de pérdida de cabello (alopecia androgénica) en hombres. Finasterida 1 mg estabiliza el proceso de la alopecia androgénica en hombres de edades comprendidas entre 18 y 41 años. No se ha determinado su eficacia ni en la recesión bitemporal ni en la pérdida de cabello.

Fuente: [FINASTERIDA NORMON 1 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/71064/FT_71064.html), sección 4.1 Indicaciones terapéuticas; número de registro 71064; ficha técnica actualizada: 2026-03-17; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-finasteride-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones (según el grafo de conocimiento, no el prospecto)**: enfermedad hepática y enfermedad de la vesícula biliar.
- **Interacciones Farmacológicas**: la consulta no identificó interacciones con otros fármacos; solo consta la diana farmacológica, la esteroide 5-alfa-reductasa tipo 2 (SRD5A2).
- **Embarazo**: la finasterida conlleva riesgo de anomalías genitales externas en fetos masculinos.

Consultar el prospecto para el resto de la información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Las predicciones tienen puntajes muy altos, pero provienen solo del modelo TxGNN (aprendizaje profundo) y pueden reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica. Para hipertricosis la evidencia es indirecta (revisiones narrativas antiguas, nivel L4) y para las demás indicaciones no existe ninguna (L5). Además, el mecanismo androgénico no es plausible en cuadros mayoritariamente independientes de andrógenos.

**Para avanzar se necesita:**
- Datos del mecanismo de acción y análisis mecanístico formal frente a la hipertricosis
- Advertencias y contraindicaciones del prospecto de la AEMPS
- Revisión de la literatura específica sobre finasterida en hipertricosis y trastornos del tallo piloso (casos, series o estudios controlados)
- Evaluación de la compatibilidad de vías de administración (oral vs. tópica)
- Evaluación de seguridad en poblaciones específicas (embarazo, mujeres en edad fértil, población pediátrica)

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Existen 20 autorizaciones vigentes, todas de medicamentos de un solo principio activo" | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Proscar (finasteride) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6f988153-fc74-4ca4-b29a-111f750c4a4b) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de FINASTERIDA NORMON 1 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | Sección con fuente añadida | [FINASTERIDA NORMON 1 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/71064/FT_71064.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

