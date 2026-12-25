---
layout: default
title: Cilazapril
parent: Solo predicción del modelo (L5)
nav_order: 181
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "CILAZAPRIL"
predicted_indications: ["pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "malignant hypertensive renal disease"]
description: "Cilazapril: nueva indicación predicha, Pulmonary hypertension with unclear multifactorial mechanism (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 6 (comercializadas: 1)"
---

# Cilazapril
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **3** 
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

## Cilazapril: Pulmonary hypertension with unclear multifactorial mechanism
{: .text-alpha }

*Nota: el informe se centra en la indicación predicha con mayor respaldo de evidencia (rango 2 de 4), ya que la predicha en primer lugar carece por completo de ensayos y literatura. Las demás predicciones se mencionan en la conclusión.*

## Resumen en Una Frase

Cilazapril es un inhibidor de la enzima convertidora de angiotensina (ECA), utilizado originalmente para el tratamiento de la hipertensión arterial.
El modelo TxGNN predice que podría ser efectivo para **hipertensión pulmonar secundaria a enfermedad pulmonar y/o hipoxia**,
pero la evidencia actual se limita a **4 publicaciones preclínicas** (estudios en animales y cultivos celulares) y **ningún ensayo clínico**.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Pulmonary hypertension with unclear multifactorial mechanism |
| Puntaje de Predicción TxGNN | 0.9920 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 6; revocadas o suspendidas: 5) |
| Número de Autorizaciones | 6 (comercializadas: 1) |
| Decisión Recomendada | Hold (tratar como pregunta de investigación) |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Cilazapril es (traducción no oficial): «Inhibidor de la enzima convertidora de angiotensina». Texto original en inglés: "Angiotensin-converting enzyme inhibitor" ([ChEMBL CHEMBL515606 (cilazapril): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL515606), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, cilazapril es un inhibidor de la ECA que reduce la formación de angiotensina II, y su eficacia en hipertensión arterial está establecida. Mecanísticamente, podría ser aplicable a la hipertensión pulmonar asociada a hipoxia.

La actividad de la ECA en la arteria pulmonar contribuye a la vasoconstricción hipóxica y al remodelado vascular. Al reducir la angiotensina II, cilazapril podría atenuar ambos procesos. Tanto la hipertensión arterial sistémica como la pulmonar comparten la participación de la vasoconstricción y del remodelado de la pared vascular, lo que da coherencia biológica a la predicción.

No obstante, la evidencia procede solo de modelos animales y celulares. Los inhibidores de la ECA no son una terapia establecida para este grupo de hipertensión pulmonar, y no se han identificado estudios en humanos.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [1708054](https://pubmed.ncbi.nlm.nih.gov/1708054/) | 1991 | Preclínico (animal) | J Cardiovasc Pharmacol | Cilazapril en ratas expuestas a hipoxia crónica durante 4 semanas: se evaluó su efecto sobre el engrosamiento de la capa media de las arterias pulmonares |
| [7712584](https://pubmed.ncbi.nlm.nih.gov/7712584/) | 1994 | Preclínico (animal) | Zhonghua Jie He He Hu Xi Za Zhi | En ratas, cilazapril protegió frente al aumento de la presión arterial pulmonar media y la caída de PaO2 en hipoxia crónica |
| [10072805](https://pubmed.ncbi.nlm.nih.gov/10072805/) | 1997 | Preclínico (animal) | Zhonghua Jie He He Hu Xi Za Zhi | Estudio del papel de la ECA arterial pulmonar local en el desarrollo de la hipertensión pulmonar hipóxica |
| [1378120](https://pubmed.ncbi.nlm.nih.gov/1378120/) | 1992 | In vitro (cultivo celular) | J Cardiovasc Pharmacol | Cilazapril y captopril aceleraron la recuperación de la hipoxia en agregados de miocitos cardíacos |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 60649 | INHIBACE PLUS 5 mg/12,5mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Cheplapharm Arzneimittel Gmbh | Comercializada |
| 59330 | INOCAR 1 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Mylan Ire Healthcare Limited | Revocada |
| 59329 | INOCAR 2,5 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Mylan Ire Healthcare Limited | Revocada |
| 59328 | INOCAR 5 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Mylan Ire Healthcare Limited | Revocada |
| 61296 | INOCAR PLUS 5 mg/12,5 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Mylan Ire Healthcare Limited | Revocada |
| 58-181-03C | INHIBACE PLUS 5 MG/12,5 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Cheplapharm Arzneimittel Gmbh | Revocada |

Se muestran las 6 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-cilazapril-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de INOCAR 1 mg COMPRIMIDOS RECUBIERTOS CON PELICULA (número de registro 59330), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Inocar está indicado en:
> - el tratamiento de la hipertensión arterial.
> - el tratamiento de la insuficiencia cardíaca crónica

Fuente: [INOCAR 1 mg COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/59330/FT_59330.html), sección 4.1 Indicaciones terapéuticas; número de registro 59330; ficha técnica actualizada: 2021-05-06; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-cilazapril-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: la consulta se completó y solo identificó la interacción farmacológica con su diana, la enzima convertidora de angiotensina (ECA), lo cual corresponde a su mecanismo de acción y no a una interacción con otro fármaco.
- **Riesgo específico de la nueva indicación**: la hipotensión sistémica en pacientes hipóxicos es una posible preocupación de seguridad.

Para el resto de la información de seguridad (advertencias y contraindicaciones), consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold (pregunta de investigación)**

**Justificación:**
El puntaje de TxGNN es alto (0,9920), pero la evidencia se limita a estudios preclínicos de los años 90, sin ensayos clínicos ni estudios en humanos, y los inhibidores de la ECA no son terapia establecida en este tipo de hipertensión pulmonar.

Las otras predicciones (hipertensión pulmonar de mecanismo multifactorial poco claro, enfermedad renal hipertensiva maligna e hipertensión renovascular maligna) se encuentran en nivel L5, sin ningún ensayo ni literatura, por lo que también quedan en **Hold**. En las dos últimas, además, preocupa el riesgo renal (lesión renal aguda, hiperpotasemia y estenosis de la arteria renal).

**Para avanzar se necesita:**
- Datos del mecanismo de acción confirmados (por ejemplo, desde DrugBank)
- Advertencias y contraindicaciones del prospecto de la AEMPS (actualmente sin datos y bloqueante para el cribado de seguridad)
- Estudios en humanos (observacionales o ensayos piloto de fase 2) en hipertensión pulmonar asociada a hipoxia
- Evaluación de la seguridad hemodinámica (hipotensión) en pacientes hipóxicos

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL515606 (cilazapril): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL515606) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de INOCAR 1 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | Sección con fuente añadida | [INOCAR 1 mg COMPRIMIDOS RECUBIERTOS CON PELICULA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/59330/FT_59330.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

