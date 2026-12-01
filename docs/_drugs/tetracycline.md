---
layout: default
title: Tetracycline
parent: Solo predicción del modelo (L5)
nav_order: 786
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "tetracycline"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "chronic ethmoidal sinusitis", "chronic rhinosinusitis", "paranasal sinus neoplasm (disease)"]
description: "Tetracycline: nueva indicación predicha, Queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis) (nivel de evidencia L5). Indicación original: No consta en los datos locale"
---

# Tetracycline
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **4** 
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

## Tetracycline: Queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis)
{: .text-alpha }

## Resumen en Una Frase

Tetraciclina es un antibiótico de amplio espectro, originalmente utilizado para infecciones como las del tracto urinario, bronquitis, acné, neumonía y conjuntivitis.
El modelo TxGNN predice que podría ser efectivo para **queratoconjuntivitis epitelial punteada**,
con **0 ensayos clínicos** y **1 publicación** (un reporte de caso indirecto) que actualmente respaldan esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis) |
| Puntaje de Predicción TxGNN | 0.9958 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 2; revocadas o suspendidas: 1) |
| Número de Autorizaciones | 2 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Tetracycline es (traducción no oficial): «Inhibidor del ribosoma 70S bacteriano». Texto original en inglés: "Bacterial 70S ribosome inhibitor" ([ChEMBL CHEMBL1440 (tetracycline): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1440), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, la tetraciclina pertenece a la clase de las tetraciclinas, su eficacia en infecciones bacterianas, incluida la conjuntivitis, es conocida, y mecanísticamente podría ser aplicable a la queratoconjuntivitis epitelial punteada.

La relación con la indicación original es plausible: la tetraciclina ya se utiliza en conjuntivitis, y la queratitis epitelial punteada puede aparecer tras una conjuntivitis folicular por *Chlamydia trachomatis*. Por ello, su actividad antimicrobiana frente a Chlamydia constituye un vínculo razonable. Además, las tetraciclinas tienen propiedades antiinflamatorias e inhibidoras de metaloproteinasas de matriz (MMP) que podrían beneficiar la inflamación de la superficie ocular.

Sin embargo, la única literatura disponible es un reporte de 1992 sobre queratitis persistente después de una conjuntivitis por clamidia. Es evidencia indirecta y no demuestra beneficio terapéutico en esta condición.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [1424659](https://pubmed.ncbi.nlm.nih.gov/1424659/) | 1992 | Reporte de caso | Cornea | Dos casos de conjuntivitis folicular por *C. trachomatis* tratados con tetraciclina o doxiciclina oral; se resolvieron los folículos, pero después aparecieron lesiones epiteliales punteadas recurrentes y bilaterales en la córnea. No demuestra beneficio del tratamiento. |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 75095 | PYLERA 140 mg/125 mg/125 mg CAPSULAS | CÁPSULA DURA | Laboratoires Juvise Pharmaceuticals | Comercializada |
| 25697 | TETRACICLINA ITALFARMACO | COMPRIMIDO RECUBIERTO CON PELÍCULA | Italfarmaco S.A. | Revocada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento** (no proceden del prospecto): insuficiencia hepática, enfermedad hepática, enfermedad renal, insuficiencia renal, uremia, glomerulonefritis, epilepsia, neutropenia, agranulocitosis, deficiencia de G6PD, gota, neuropatía periférica, enfermedades de la coagulación, colitis por *Clostridium difficile*, enterocolitis necrosante perinatal, diabetes mellitus, cetoacidosis diabética, fibrilación auricular, bloqueo auriculoventricular, síndrome de Adams-Stokes, insuficiencia respiratoria, entre otras.
- **Interacciones Farmacológicas**: se identificaron 308 interacciones. Entre las de nivel **Mayor** figuran isotretinoína, acitretina y ácido aminolevulínico. Entre las de nivel **Moderado** figuran etinilestradiol, amoxicilina, ampicilina, aminofilina, atovacuona, balsalazida, subcitrato de bismuto y potasio, hidróxido de aluminio, citrato de sodio y asparaginasa. Hay además interacciones de nivel Menor, como acetazolamida, hidroclorotiazida y amilorida.

Para las advertencias y contraindicaciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya en un puntaje alto del modelo (0.9958), pero la única evidencia es un reporte de caso de 1992 que es indirecto y no demuestra eficacia. No hay ensayos clínicos.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de la AEMPS (advertencias, contraindicaciones e indicaciones aprobadas), que hoy es un vacío de datos bloqueante para el cribado de seguridad.
- Complementar los datos del mecanismo de acción (MOA).
- Revisar la literatura sobre el uso de tetraciclinas (orales o tópicas) en queratoconjuntivitis y queratitis epitelial punteada, con estudios clínicos específicos.
- Evaluar la compatibilidad de vía de administración (oral frente a oftálmica), aún pendiente.
- Definir un plan de seguridad que considere la elevada carga de interacciones y las contraindicaciones identificadas.

---

**Nota sobre otras indicaciones predichas:** el modelo también predijo rinosinusitis crónica (0.9915, L4; existen revisiones sistemáticas, pero sobre doxiciclina o la clase de antibióticos y no sobre tetraciclina), sinusitis etmoidal crónica (0.9915, L4) y neoplasia de senos paranasales (0.9910, L5, solo predicción del modelo). Ninguna cuenta con ensayos clínicos específicos de tetraciclina.

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL1440 (tetracycline): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1440) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

