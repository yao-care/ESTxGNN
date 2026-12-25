---
layout: default
title: Fluvastatina
parent: Solo predicción del modelo (L5)
nav_order: 470
evidence_level: L5
indication_count: 6
drugbank_id: DB01095
monitor_inn: "Fluvastatin"
predicted_indications: ["HIV infectious disease", "cholesterol-ester transfer protein deficiency", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "fibroma of prostate"]
last_modified_at: 2026-12-25
description: "Fluvastatina: nueva indicación predicha, Enfermedad infecciosa por VIH (HIV infectious disease) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: al menos 20"
---

# Fluvastatina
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

## Fluvastatina: Enfermedad infecciosa por VIH (HIV infectious disease)
{: .text-alpha }

## Resumen en Una Frase

Fluvastatina es una estatina, un inhibidor de la HMG-CoA reductasa que se utiliza para reducir el colesterol.
El modelo TxGNN predice que podría ser efectivo para **Enfermedad infecciosa por VIH (HIV infectious disease)**,
pero la evidencia disponible es indirecta: **no hay ensayos clínicos registrados** y las **13 publicaciones** halladas se centran sobre todo en la dislipidemia asociada al VIH, no en un efecto antiviral.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Enfermedad infecciosa por VIH (HIV infectious disease) |
| Puntaje de Predicción TxGNN | 0.9988 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 15; revocadas o suspendidas: 5) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Fluvastatina (traducción no oficial): «La fluvastatina es un inhibidor competitivo de la HMG-CoA reductasa, la enzima limitante de la velocidad que convierte la 3-hidroxi-3-metilglutaril-coenzima A (HMG-CoA) en mevalonato, un precursor del colesterol.» Texto original en inglés: "Fluvastatin is a competitive inhibitor of HMG-CoA reductase, the rate limiting enzyme that converts 3-hydroxy-3-methylglutaryl-coenzyme A (HMG-CoA) to mevalonate, a precursor of cholesterol." ([DailyMed: Fluvastatin Sodium Er (fluvastatin sodium) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5ab4296c-87c2-4c64-b218-d620eef51310), versión del 2024-01-31; consultado el 2026-12-21). Según la información conocida, fluvastatina pertenece a la clase de las estatinas, que inhiben la HMG-CoA reductasa y tienen efectos pleiotrópicos antiinflamatorios e inmunomoduladores. Estos efectos podrían, en teoría, reducir la activación inmune crónica característica de la infección por VIH.

Además, fluvastatina se metaboliza principalmente por CYP2C9, por lo que presenta menor riesgo de interacción con los inhibidores de la proteasa dependientes de CYP3A4 que otras estatinas. Esto la hace una opción práctica en pacientes con VIH, pero se trata de una ventaja de manejo de la dislipidemia, no de un efecto antiviral demostrado.

Conviene ser claros: la literatura disponible aborda sobre todo la dislipidemia asociada al VIH y su tratamiento antirretroviral, con señales menores en la coinfección VIH-VHC y en un modelo murino de nefropatía asociada al VIH. El beneficio de fluvastatina sobre el propio VIH no está establecido.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Aunque las publicaciones abordan a pacientes con VIH, ninguna estudia a fluvastatina como tratamiento de la infección por VIH en sí. Por ello, el nivel de evidencia se mantiene en L5.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [20118492](https://pubmed.ncbi.nlm.nih.gov/20118492/) | 2010 | ECA abierto | J Antimicrob Chemother | Fluvastatina como adyuvante de interferón pegilado y ribavirina en coinfección VIH/VHC genotipo 1 |
| [19215577](https://pubmed.ncbi.nlm.nih.gov/19215577/) | 2009 | Estudio piloto | J Viral Hepat | Efecto de fluvastatina sobre la replicación del VHC en pacientes coinfectados VIH-VHC |
| [16868453](https://pubmed.ncbi.nlm.nih.gov/16868453/) | 2006 | Estudio aleatorizado | AIDS | Ezetimiba (n=20) redujo el LDL-c un 20 %, similar a fluvastatina 80 mg (24 %) en dislipidemia asociada al VIH |
| [15293079](https://pubmed.ncbi.nlm.nih.gov/15293079/) | 2004 | Estudio clínico | Infection | Comparación de eficacia e interacción con indinavir de fluvastatina y pravastatina en pacientes con VIH |
| [12351967](https://pubmed.ncbi.nlm.nih.gov/12351967/) | 2002 | Estudio clínico | AIDS | Eficacia y seguridad de fluvastatina en pacientes con VIH hiperlipidémicos tratados con inhibidores de la proteasa |
| [19838098](https://pubmed.ncbi.nlm.nih.gov/19838098/) | 2010 | ECA | AIDS | Rosuvastatina frente a pravastatina en dislipidemia con VIH (no incluye fluvastatina; evidencia indirecta) |
| [33238713](https://pubmed.ncbi.nlm.nih.gov/33238713/) | 2021 | Cohorte | AIDS Res Hum Retroviruses | Efecto del uso de estatinas sobre biomarcadores de inflamación y activación inmune en personas con VIH con tratamiento antirretroviral eficaz |
| [19188342](https://pubmed.ncbi.nlm.nih.gov/19188342/) | 2009 | Preclínico | Nephrol Dial Transplant | Fluvastatina previno la lesión de podocitos en un modelo murino de nefropatía asociada al VIH |
| [23703578](https://pubmed.ncbi.nlm.nih.gov/23703578/) | 2013 | Revisión | Clin Pharmacokinet | Interacciones entre estatinas e inhibidores de la proteasa antivirales |
| [19372973](https://pubmed.ncbi.nlm.nih.gov/19372973/) | 2008 | Revisión | Curr Opin HIV AIDS | Efectividad del tratamiento hipolipemiante en pacientes con VIH |

## Información de Mercado en España

Los datos muestran al menos 20 autorizaciones (la lista puede ser parcial), de las cuales 15 están vigentes y 5 canceladas. Principales autorizaciones vigentes:

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 64648 | LESCOL PROLIB 80 mg COMPRIMIDOS DE LIBERACION PROLONGADA | COMPRIMIDO DE LIBERACIÓN PROLONGADA | Ethyx Pharmaceuticals | Comercializada |
| 71207 | FLUVASTATINA KERN PHARMA 80 MG COMPRIMIDOS DE LIBERACION PROLONGADA EFG | COMPRIMIDO DE LIBERACIÓN PROLONGADA | Kern Pharma S.L. | Comercializada |
| 69981 | FLUVASTATINA TEVA 20 mg CAPSULAS DURAS EFG | CÁPSULA DURA | Teva Pharma S.L.U. | Comercializada |
| 70780 | FLUVASTATINA VIATRIS 80 MG COMPRIMIDOS DE LIBERACION PROLONGADA EFG | COMPRIMIDO DE LIBERACIÓN PROLONGADA | Viatris Limited | Comercializada |
| 70161 | FLUVASTATINA TEVA-RATIOPHARM 80 mg COMPRIMIDOS DE LIBERACION PROLONGADA EFG | COMPRIMIDO DE LIBERACIÓN PROLONGADA | Teva Pharma S.L.U. | Comercializada |
| 71402 | FLUVASTATINA QUALIGEN 80 mg COMPRIMIDO DE LIBERACION PROLONGADA EFG | COMPRIMIDO DE LIBERACIÓN PROLONGADA | Neuraxpharm Spain S.L. | Comercializada |
| 71631 | FLUVASTATINA VIATRIS 40 MG CAPSULAS DURAS EFG | CÁPSULA DURA | Viatris Limited | Comercializada |
| 69885 | FLUVASTATINA SANDOZ 20 mg CAPSULAS DURAS EFG | CÁPSULA DURA | Sandoz Farmaceutica S.A. | Comercializada |
| 73647 | FLUVASTATINA NORMON 80 mg COMPRIMIDOS DE LIBERACION PROLONGADA EFG | COMPRIMIDO DE LIBERACIÓN PROLONGADA | Laboratorios Normon S.A. | Comercializada |
| 70253 | FLUVASTATINA STADA 80 mg COMPRIMIDOS DE LIBERACION PROLONGADA EFG | COMPRIMIDO DE LIBERACIÓN PROLONGADA | Laboratorio Stada S.L. | Comercializada |

Se muestran 10 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-fluvastatina-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de FLUVASTATINA TEVA 20 mg CAPSULAS DURAS EFG (número de registro 69981), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Dislipidemia
> Tratamiento de adultos con hipercolesterolemia primaria o dislipemia mixta, como tratamiento adjunto a la dieta, cuando la respuesta a la dieta y a otras medidas no farmacológicas (p.ej. ejercicio físico y reducción de peso) no ha sido suficiente.

Fuente: [FLUVASTATINA TEVA 20 mg CAPSULAS DURAS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/69981/FT_69981.html), sección 4.1 Indicaciones terapéuticas; número de registro 69981; ficha técnica actualizada: 2026-09-28; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-fluvastatina-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No hay ensayos clínicos y ningún estudio evalúa a fluvastatina como tratamiento de la infección por VIH; la literatura aborda la dislipidemia asociada al VIH y señales indirectas en coinfección con VHC. La puntuación alta del modelo es solo una predicción.

**Para avanzar se necesita:**
- Estudios que evalúen directamente el efecto de fluvastatina sobre la replicación viral o la activación inmune en VIH
- Datos del mecanismo de acción
- Advertencias y contraindicaciones del prospecto de la AEMPS para el análisis de seguridad
- Definir si el posible beneficio buscado es antiviral, inmunomodulador o solo de manejo lipídico

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Fluvastatin Sodium Er (fluvastatin sodium) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5ab4296c-87c2-4c64-b218-d620eef51310) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Fluvastatin Sodium Er (fluvastatin sodium) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5ab4296c-87c2-4c64-b218-d620eef51310) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de FLUVASTATINA TEVA 20 mg CAPSULAS DURAS EFG | Sección con fuente añadida | [FLUVASTATINA TEVA 20 mg CAPSULAS DURAS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/69981/FT_69981.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

