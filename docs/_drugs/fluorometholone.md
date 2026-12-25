---
layout: default
title: Fluorometholone
parent: Solo predicción del modelo (L5)
nav_order: 344
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "fluorometholone"
predicted_indications: ["postinfectious vasculitis", "post-bacterial disorder", "otitis externa", "infective urethral stricture", "post-infectious syndrome", "punctate epithelial keratoconjunctivitis", "infection-related hemolytic uremic syndrome", "Chagas cardiomyopathy", "glaucomatocyclitic crisis"]
description: "Fluorometholone: nueva indicación predicha, Postinfectious vasculitis (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 3 (comercializadas: 2)"
---

# Fluorometholone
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

## Fluorometholone: Postinfectious vasculitis
{: .text-alpha }

## Resumen en Una Frase

La fluorometolona es un corticosteroide tópico oftálmico, utilizado originalmente para tratar procesos inflamatorios oculares como la uveítis, la conjuntivitis alérgica y la úlcera corneal.
El modelo TxGNN predice que podría ser efectiva para **vasculitis postinfecciosa**, pero **sin ensayos clínicos ni publicaciones** que respalden esta predicción; se basa únicamente en el puntaje del modelo.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Postinfectious vasculitis |
| Puntaje de Predicción TxGNN | 0.9991 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 3; revocadas o suspendidas: 1) |
| Número de Autorizaciones | 3 (comercializadas: 2) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Fluorometholone (traducción no oficial): «Los corticosteroides inhiben la respuesta inflamatoria a diversos agentes desencadenantes y probablemente retrasan o enlentecen la cicatrización. Inhiben el edema, el depósito de fibrina, la dilatación capilar, la migración de leucocitos, la proliferación capilar, la proliferación de fibroblastos, el depósito de colágeno y la formación de cicatrices asociados con la inflamación. […] En estudios clínicos de pacientes con respuesta documentada a los esteroides, la fluorometolona demostró un tiempo promedio significativamente más largo para producir un aumento de la presión intraocular que el fosfato de dexametasona; sin embargo, en un pequeño porcentaje de individuos, se produjo un aumento significativo de la presión intraocular en el plazo de una semana.» Texto original en inglés: "Corticosteroids inhibit the inflammatory response to a variety of inciting agents and probably delay or slow healing. They inhibit the edema, fibrin deposition, capillary dilation, leukocyte migration, capillary proliferation, fibroblast proliferation, deposition of collagen, and scar formation associated with inflammation. […] In clinical studies of documented steroid-responders, fluorometholone demonstrated a significantly longer average time to produce a rise in intraocular pressure than dexamethasone phosphate; however, in a small percentage of individuals, a significant rise in intraocular pressure occurred within one week." ([DailyMed: Fluorometholone Ophthalmic Suspension (fluorometholone) prescribing information, Amneal Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e7988a3b-e432-4d42-a8d2-63ca017e6a01), versión del 2026-08-12; consultado el 2026-11-19). Según la información conocida, la fluorometolona es un corticosteroide sintético que actúa sobre el receptor de glucocorticoides (NR3C1), con efecto antiinflamatorio e inmunosupresor. Su eficacia en inflamación de la superficie ocular y del segmento anterior es la base de su uso actual.

Mecanísticamente, la vasculitis postinfecciosa es un proceso inmunomediado, por lo que una acción antiinflamatoria podría ser teóricamente aplicable. Sin embargo, la formulación es tópica oftálmica con exposición sistémica mínima, lo que hace poco verosímil que alcance una enfermedad vascular sistémica. La predicción se apoya solo en el puntaje del modelo, sin estudios que la sustenten.

**Otras predicciones del modelo (todas con puntajes similares, ~99,8–0,9990):**
- **Queratoconjuntivitis epitelial punteada** (nivel L4, "Pregunta de investigación"): el candidato biológicamente más coherente, ya que afecta a los mismos tejidos donde el fármaco ya se usa. Las dos publicaciones halladas aportan solo contexto indirecto.
- **Iridociclitis inducida por cristalino** y **crisis glaucomatociclítica** (ambas L4, "Pregunta de investigación"): son subtipos de uveítis anterior, cercanos a las indicaciones actuales. No hay estudios específicos.
- Otitis externa, síndrome postinfeccioso, trastorno postbacteriano, estenosis uretral infecciosa, síndrome hemolítico urémico asociado a infección y miocardiopatía de Chagas: sin evidencia (L5, Hold). En los dos últimos casos no existe una justificación mecanística creíble.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para la vasculitis postinfecciosa.

Como referencia indirecta, para la predicción de mayor coherencia biológica (queratoconjuntivitis epitelial punteada) se recuperaron:

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [34011737](https://pubmed.ncbi.nlm.nih.gov/34011737/) | 2021 | Revisión | Indian Journal of Ophthalmology | Caracteriza las secuelas de la queratoconjuntivitis microsporidial y su manejo; no evalúa la fluorometolona |
| [35128186](https://pubmed.ncbi.nlm.nih.gov/35128186/) | 2021 | Cohorte | Journal of Current Ophthalmology | Uso de OCT de segmento anterior para monitorizar la queratoconjuntivitis epidémica y el efecto del esteroide tópico; no es específico de la fluorometolona |

---

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 57606 | FML 1 mg/ml colirio en suspensión | COLIRIO EN SUSPENSIÓN | Abbvie Spain, S.L.U. | Comercializada |
| 56132 | ISOPTO FLUCON 1 MG/ML COLIRIO EN SUSPENSION | COLIRIO EN SUSPENSIÓN | Immedica Pharma Ab | Comercializada |
| 53774 | SOLUBALM 0,5 mg/g + 100 mg/g CREMA | CREMA | Arafarma Group S.A. | Revocada |

Se muestran las 3 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

---

<!-- review:begin es-lsmpc-20261225-fluorometholone-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ISOPTO FLUCON 1 MG/ML COLIRIO EN SUSPENSION (número de registro 56132), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Isopto Flucon está indicado en el tratamiento de procesos inflamatorios no infecciosos del segmento anterior del ojo, córnea y conjuntivas palpebral y bulbar que responden a corticosteroides.
> Por sus peculiares características se recomienda especialmente en procesos que requieren el uso de corticosteroides por un tiempo más prolongado de lo habitual.

Fuente: [ISOPTO FLUCON 1 MG/ML COLIRIO EN SUSPENSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/56132/FT_56132.html), sección 4.1 Indicaciones terapéuticas; número de registro 56132; ficha técnica actualizada: 2025-09-18; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-fluorometholone-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento** (no proceden del prospecto): queratitis por virus del herpes simple, glaucoma de ángulo abierto, hipertensión ocular, infecciones oculares (incluidas fúngicas, virales y tuberculosis ocular), conjuntivitis infecciosa, diabetes mellitus, cetoacidosis diabética, porfiria y trastornos del metabolismo de porfirinas, deficiencia de G6PD, enfermedad de depósito de glucógeno, cistinuria, galactosemia y pigmentación corneal.
- **Interacciones farmacológicas:** se identificaron 11 posibles interacciones (doxiciclina, salbutamol, ciclosporina, paracetamol, digoxina, brimonidina, cefalexina, ácido alendrónico, aciclovir, diazepam y fenofibrato), todas con nivel de gravedad desconocido. Además, la fluorometolona actúa sobre el receptor de glucocorticoides.
- Consultar el prospecto para las advertencias y contraindicaciones oficiales, ya que no se dispone de ellas.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para vasculitis postinfecciosa tiene un puntaje alto en el modelo, pero carece de ensayos clínicos y literatura (nivel L5), y la formulación oftálmica con mínima exposición sistémica limita su plausibilidad. Entre las predicciones, las de segmento anterior ocular (queratoconjuntivitis epitelial punteada, iridociclitis inducida por cristalino y crisis glaucomatociclítica) merecen priorizarse como preguntas de investigación.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de la AEMPS (advertencias, contraindicaciones e indicaciones autorizadas).
- Completar los datos del mecanismo de acción desde DrugBank.
- Realizar una revisión sistemática de la literatura específica sobre fluorometolona en las indicaciones predichas.
- Evaluar la compatibilidad de la vía de administración (tópica ocular frente a la necesaria para enfermedad sistémica).
- Considerar reorientar el análisis hacia las predicciones oculares de nivel L4.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Fluorometholone Ophthalmic Suspension (fluorometholone) prescribing information, Amneal Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e7988a3b-e432-4d42-a8d2-63ca017e6a01) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ISOPTO FLUCON 1 MG/ML COLIRIO EN SUSPENSION | Sección con fuente añadida | [ISOPTO FLUCON 1 MG/ML COLIRIO EN SUSPENSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/56132/FT_56132.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

