---
layout: default
title: Clofazimina
parent: Solo predicción del modelo (L5)
nav_order: 253
evidence_level: L5
indication_count: 3
drugbank_id: DB00845
monitor_inn: "Clofazimine"
predicted_indications: ["pneumocystosis", "malaria", "gastrin secretion abnormality"]
last_modified_at: 2026-12-22
description: "Clofazimina: nueva indicación predicha, neumocistosis (pneumocystosis) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 1 (comercializadas: 0)"
---

# Clofazimina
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

## Clofazimina: neumocistosis (pneumocystosis)
{: .text-alpha }

## Resumen en Una Frase

Clofazimina es un fármaco antimicobacteriano que figura en el registro local español con una autorización de comercialización.
El modelo TxGNN predice que podría ser efectivo para **neumocistosis (pneumocystosis)**, pero la evidencia disponible es muy limitada: **ningún ensayo clínico** y **4 publicaciones**, ninguna de las cuales demuestra eficacia contra *Pneumocystis*.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | neumocistosis (pneumocystosis) |
| Puntaje de Predicción TxGNN | 0.9990 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | No comercializado (registros anulados: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 0) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Clofazimina (traducción no oficial): «LAMPRENE es un fármaco antimicobacteriano. […] Clofazimina ejerce un efecto bactericida lento sobre Mycobacterium leprae (bacilo de Hansen). Clofazimina inhibe el crecimiento de las micobacterias y se une preferentemente al ADN micobacteriano. Clofazimina también ejerce propiedades antiinflamatorias en el tratamiento de las reacciones de eritema nudoso leproso.» Texto original en inglés: "LAMPRENE is an anti-mycobacterial drug. […] Clofazimine exerts a slow bactericidal effect on Mycobacterium leprae (Hansen’s bacillus). Clofazimine inhibits mycobacterial growth and binds preferentially to mycobacterial DNA. Clofazimine also exerts anti-inflammatory properties in treating erythema nodosum leprosum reactions." ([DailyMed: Lamprene (clofazimine) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2e07448f-f888-4747-80ab-570c1b621250), versión del 2026-08-17; consultado el 2026-12-21). Clofazimina es un antimicobacteriano liposoluble y, por lo que se conoce, su uso se centra en infecciones por micobacterias. No hay datos que permitan establecer un vínculo mecanístico sólido con *Pneumocystis*.

Un estudio biofísico de 1990 examinó la interacción de fármacos antimicobacterianos (entre ellos clofazimina) y antineumocísticos con membranas de fosfolípidos, lo que sugiere un posible mecanismo relacionado con membranas. Sin embargo, es un modelo in vitro y no demuestra actividad de clofazimina contra *Pneumocystis*. El resto de la literatura trata de la profilaxis de la infección por *Mycobacterium avium* en pacientes con sida, donde la neumonía por *Pneumocystis* aparece como comorbilidad y no como objetivo del tratamiento.

El puntaje alto del modelo (0,9990) es una predicción computacional y no está respaldado por evidencia clínica ni preclínica directa. Por ello, ningún estudio citado evalúa la neumocistosis como objetivo terapéutico de clofazimina, y el nivel de evidencia se limita a L5.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [8501340](https://pubmed.ncbi.nlm.nih.gov/8501340/) | 1993 | Estudio clínico aleatorizado, abierto | J Infect Dis | Clofazimina como profilaxis de la infección diseminada por *M. avium* en 110 pacientes con VIH; el criterio de valoración no fue *Pneumocystis* |
| [2160335](https://pubmed.ncbi.nlm.nih.gov/2160335/) | 1990 | Estudio in vitro / biofísico | Chem Phys Lipids | Efecto de fármacos antimicobacterianos liposolubles (incluida clofazimina) sobre el comportamiento térmico de liposomas |
| [2714863](https://pubmed.ncbi.nlm.nih.gov/2714863/) | 1989 | Reporte de caso | Infection | Paciente con sida con enfermedad pulmonar por *M. kansasii* complicada con neumonía por *Pneumocystis*; recuperación con un régimen que incluía clofazimina y, tras la neumonía, trimetoprima-sulfametoxazol |
| [11363899](https://pubmed.ncbi.nlm.nih.gov/11363899/) | 1996 | Revisión | PI Perspective | Actualización general sobre infecciones oportunistas |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 48886 | LAMPREN CAPSULAS | CÁPSULA BLANDA | Novartis Farmaceutica S.A. | Revocada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

## Citotoxicidad

Esta sección no aplica: no hay datos en el material compilado que clasifiquen a clofazimina como antineoplásico.

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existe ningún estudio que evalúe directamente la neumocistosis con clofazimina; el puntaje del modelo es una predicción computacional sin respaldo clínico ni preclínico directo. Además, la única autorización local está cancelada.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (por ejemplo, desde DrugBank)
- Prospecto de la AEMPS con advertencias y contraindicaciones
- Estudios preclínicos in vitro o in vivo de clofazimina frente a *Pneumocystis*
- Comparación con las opciones terapéuticas ya establecidas para la neumocistosis

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Lamprene (clofazimine) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2e07448f-f888-4747-80ab-570c1b621250) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Lamprene (clofazimine) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2e07448f-f888-4747-80ab-570c1b621250) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

