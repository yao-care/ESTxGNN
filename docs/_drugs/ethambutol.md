---
layout: default
title: Ethambutol
parent: Solo predicción del modelo (L5)
nav_order: 313
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
monitor_inn: "ethambutol"
predicted_indications: ["epiglottitis", "laryngitis", "meningococcal infection", "peritonitis", "infectious otitis media"]
description: "Ethambutol: nueva indicación predicha, Epiglotitis (epiglottitis) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 2 (comercializadas: 2)"
---

# Ethambutol
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **5** 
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

## Ethambutol: Epiglotitis (epiglottitis)
{: .text-alpha }

## Resumen en Una Frase

Etambutol es un antimicobacteriano utilizado originalmente para el tratamiento de la tuberculosis pulmonar.
El modelo TxGNN predice que podría ser efectivo para **epiglotitis**, pero sin ensayos clínicos y con solo **1 publicación** (una serie de casos de tuberculosis laríngea de 1989) que se relaciona de forma indirecta con esta predicción.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Epiglotitis (epiglottitis) |
| Puntaje de Predicción TxGNN | 0.9990 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 2) |
| Número de Autorizaciones | 2 (comercializadas: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Ethambutol es (traducción no oficial): «Inhibidor de la arabinosiltransferasa A». Texto original en inglés: "Arabinosyltransferase A inhibitor" ([ChEMBL CHEMBL3140361 (ethambutol hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3140361), CC BY-SA 3.0; consultado el 2026-12-01). Según la farmacología general, el etambutol es un agente antimicobacteriano que inhibe las arabinosil transferasas (embB) y altera la síntesis del arabinogalactano de la pared celular de las micobacterias. Su eficacia en tuberculosis pulmonar está bien establecida.

La epiglotitis suele deberse a *Haemophilus influenzae* tipo b, estreptococos o *Staphylococcus aureus*, frente a los cuales el etambutol no tiene actividad conocida. El único vínculo es indirecto: la tuberculosis puede afectar a la laringe y estructuras adyacentes (la epiglotis es uno de los sitios afectados en la tuberculosis laríngea), y en ese caso el etambutol forma parte del régimen antituberculoso estándar.

Por tanto, la puntuación alta del modelo probablemente refleja la cercanía con la tuberculosis y no una nueva indicación real. Se trataría de la misma indicación antimicobacteriana aplicada a otra localización anatómica, no de un reposicionamiento genuino para la epiglotitis en general.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [2806495](https://pubmed.ncbi.nlm.nih.gov/2806495/) | 1989 | Serie de casos | The European Respiratory Journal | 41 casos de tuberculosis laríngea (1975-1985). Todos tenían tuberculosis pulmonar actual o previa. La epiglotis fue el segundo sitio más afectado tras las cuerdas vocales. Los pacientes recibieron habitualmente isoniazida, rifampicina y etambutol. |

La evidencia no aísla la contribución del etambutol y no corresponde a epiglotitis de causa no tuberculosa.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 44430 | Myambutol 400 mg comprimidos recubiertos | COMPRIMIDO RECUBIERTO | Teofarma S.R.L. | Comercializada |
| 65904 | RIMSTAR COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Sandoz Gmbh | Comercializada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-ethambutol-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de Myambutol 400 mg comprimidos recubiertos (número de registro 44430), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Myambutol está indicado en adultos y niños a partir de 3 meses de edad para el tratamiento de las siguientes infecciones:
> - Tuberculosis pulmonar o extrapulmonar primaria y retratamiento
> - Tuberculosis latente.

Fuente: [Myambutol 400 mg comprimidos recubiertos — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/44430/FT_44430.html), sección 4.1 Indicaciones terapéuticas; número de registro 44430; ficha técnica actualizada: 2024-07-15; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-ethambutol-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones (según el grafo de conocimiento, no el prospecto)**: enfermedad renal, piouréter, gota, retinopatía diabética, catarata diabética y neuritis óptica.
- **Interacciones Farmacológicas**: se identificaron 112 interacciones. Entre las de nivel moderado figuran metronidazol, ácido picosulfúrico, naltrexona, rosuvastatina, simvastatina, tinidazol e hidróxido de aluminio. Otras con nivel no clasificado incluyen clotrimazol, pantoprazol, morfina, omeprazol, lansoprazol, vancomicina, prednisona, nistatina, hidrocortisona, cloruro de potasio, sulfasalazina, prednisolona y ranitidina.

Las advertencias y contraindicaciones del prospecto de la AEMPS no estaban disponibles; consultar el prospecto para la información de seguridad completa.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción carece de ensayos clínicos y de un mecanismo plausible para las causas habituales de epiglotitis; la única evidencia es una serie de casos de tuberculosis laríngea, que corresponde a la indicación antituberculosa ya existente. El puntaje alto del modelo parece un artefacto de proximidad en la red con la tuberculosis.

**Para avanzar se necesita:**
- Obtener y revisar el prospecto de la AEMPS (advertencias, contraindicaciones e indicaciones aprobadas).
- Completar los datos del mecanismo de acción desde DrugBank.
- Aclarar si el interés se limita a la epiglotitis tuberculosa (extensión de la indicación actual) o a otras causas, para las que no hay respaldo.
- Valorar con cautela el perfil de seguridad, en particular la neuritis óptica, la enfermedad renal y las interacciones.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL3140361 (ethambutol hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3140361) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de Myambutol 400 mg comprimidos recubiertos | Sección con fuente añadida | [Myambutol 400 mg comprimidos recubiertos — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/44430/FT_44430.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

