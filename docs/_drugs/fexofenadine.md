---
layout: default
title: Fexofenadine
parent: Solo predicción del modelo (L5)
nav_order: 333
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "Fexofenadine"
predicted_indications: ["rosacea conjunctivitis"]
description: "Fexofenadine: nueva indicación predicha, Conjuntivitis rosácea (rosacea conjunctivitis) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 5 (comercializadas: 4; autorizadas no comercializadas: 1)"
---

# Fexofenadine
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

## Fexofenadine: Conjuntivitis rosácea (rosacea conjunctivitis)
{: .text-alpha }

## Resumen en Una Frase

Fexofenadina es un antihistamínico antagonista selectivo del receptor H1 periférico, utilizado originalmente para tratar la rinitis alérgica, la urticaria idiopática y varias formas de conjuntivitis alérgica.
El modelo TxGNN predice que podría ser efectivo para **conjuntivitis rosácea**,
pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección: se trata solo de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Conjuntivitis rosácea (rosacea conjunctivitis) |
| Puntaje de Predicción TxGNN | 0.9985 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 4 de 5; autorizadas no comercializadas: 1) |
| Número de Autorizaciones | 5 (comercializadas: 4) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Fexofenadine es (traducción no oficial): «Antagonista del receptor H1 de histamina». Texto original en inglés: "Histamine H1 receptor antagonist" ([ChEMBL CHEMBL1200618 (fexofenadine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200618), CC BY-SA 3.0; consultado el 2026-12-01). Según la farmacología bien establecida, la fexofenadina es un antagonista selectivo del receptor H1 de histamina (gen HRH1) con acción periférica. Bloquea los efectos mediados por histamina, como picor, enrojecimiento e inflamación.

La fexofenadina se asocia a la rinitis alérgica, la rinitis vasomotora, la urticaria idiopática y varias conjuntivitis (atópica, papilar y primaveral). Por ello, el bloqueo H1 podría aliviar el picor, el enrojecimiento y la inflamación de la superficie ocular en la conjuntivitis asociada a rosácea (rosácea ocular).

Sin embargo, la rosácea ocular depende sobre todo de la disfunción de las glándulas de Meibomio, la inestabilidad de la película lagrimal, la colonización por *Demodex*, la activación inmunitaria innata y microbiana y la desregulación neurovascular. La histamina probablemente contribuye poco. El puntaje de 0,9985 proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica; no es un respaldo clínico independiente.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 61911 | FEXOFENADINA OPELLA 180 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Opella Healthcare Spain S.L. | Comercializada |
| 61910 | TELFAST 120 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Opella Healthcare Spain S.L. | Comercializada |
| 79718 | FEXOFENADINA CIPLA 180 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Cipla Europe N.V. | Comercializada |
| 79726 | FEXOFENADINA CIPLA 120 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Cipla Europe N.V. | Comercializada |
| 89656 | RINIWEL 120 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Aurovitas Spain, S.A.U. | Autorizada, no comercializada |

Se muestran las 5 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

## Consideraciones de Seguridad

- **Enfermedades señaladas como contraindicación en el grafo de conocimiento** (no proceden del texto del prospecto, por lo que deben verificarse): hipertensión, enfermedad renal, diabetes mellitus y cetoacidosis diabética, hiperplasia benigna de próstata, enfermedad coronaria y aterosclerosis, glaucoma de ángulo cerrado, e hipertiroidismo (enfermedad de Graves, tirotoxicosis).
- **Interacciones farmacológicas**: la consulta se completó, pero solo devolvió información farmacológica del objetivo (receptor H1). No se identificaron interacciones con otros fármacos.

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo (nivel L5), sin ensayos clínicos ni literatura, y el mecanismo histaminérgico probablemente tiene un papel menor en la rosácea ocular. Además, faltan los datos de seguridad del prospecto, una brecha que bloquea el avance al cribado de seguridad.

**Para avanzar se necesita:**
- Descargar y analizar el prospecto de la AEMPS (advertencias, contraindicaciones e indicaciones aprobadas).
- Completar los datos del mecanismo de acción desde DrugBank.
- Revisar la literatura preclínica y clínica sobre antihistamínicos en rosácea ocular.
- Evaluar la compatibilidad de vías de administración, ya que las formas actuales son comprimidos orales y la patología es ocular.
- Valorar un estudio piloto o un análisis de datos reales si la revisión de la literatura apoya un componente histaminérgico.

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL1200618 (fexofenadine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200618) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

