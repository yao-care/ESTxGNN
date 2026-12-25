---
layout: default
title: Lansoprazol
parent: Solo predicción del modelo (L5)
nav_order: 600
evidence_level: L5
indication_count: 1
drugbank_id: DB00448
monitor_inn: "Lansoprazole"
predicted_indications: ["duodenal obstruction"]
last_modified_at: 2026-12-25
description: "Lansoprazol: nueva indicación predicha, Obstrucción duodenal (duodenal obstruction) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: al menos 20"
---

# Lansoprazol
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

## Lansoprazol: Obstrucción duodenal (duodenal obstruction)
{: .text-alpha }

## Resumen en Una Frase

Lansoprazol es un inhibidor de la bomba de protones que reduce la secreción de ácido gástrico.
El modelo TxGNN predice que podría ser útil para la **obstrucción duodenal (duodenal obstruction)**, pero **no hay ensayos clínicos ni publicaciones** en los datos compilados que respalden esta dirección, por lo que la predicción se apoya solo en el modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Obstrucción duodenal (duodenal obstruction) |
| Puntaje de Predicción TxGNN | 0.9968 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 13; autorizadas no comercializadas: 2; revocadas o suspendidas: 5) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Los datos compilados no incluyen el mecanismo de acción detallado. Según el conocimiento farmacológico general, lansoprazol inhibe la enzima H+/K+-ATPasa de las células parietales gástricas y suprime así la secreción de ácido. Esta explicación procede de conocimiento general y no de los datos del informe.

La relación mecanística con la obstrucción duodenal es **débil e indirecta**. Podría ayudar cuando la obstrucción se deba a una úlcera péptica activa con inflamación y edema, porque favorece la cicatrización de la úlcera. No cabe esperar efecto en causas mecánicas como la atresia congénita, el páncreas anular, las neoplasias, el síndrome de la arteria mesentérica superior o una estenosis fibrótica ya establecida.

El puntaje alto (0,9968) podría reflejar la cercanía del modelo con la úlcera duodenal más que un efecto terapéutico propio sobre la obstrucción. Esto no se ha verificado.

## Información de Mercado en España

El lansoprazol está comercializado en España. La lista de autorizaciones de los datos compilados es de al menos 20 y puede ser parcial. Entre las 20 listadas, 13 están vigentes, 5 canceladas y 2 sin comercializar. Todas son de producto de un solo principio activo.

Principales autorizaciones vigentes (hasta 5):

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 66127 | LANSOPRAZOL SANDOZ 15 mg CAPSULAS GASTRORRESISTENTES EFG | CÁPSULA DURA GASTRORRESISTENTE | Sandoz Farmaceutica S.A. | Comercializada |
| 67430 | LANSOPRAZOL VIR PHARMA 30 mg CAPSULAS GASTRORRESISTENTES EFG | CÁPSULA DURA GASTRORRESISTENTE | Industria Quimica Y Farmaceutica Vir S.A. | Comercializada |
| 77014 | LANSOPRAZOL STADA 30 MG CAPSULAS DURAS GASTRORRESISTENTES EFG | CÁPSULA DURA GASTRORRESISTENTE | Laboratorio Stada S.L. | Comercializada |
| 69189 | LANSOPRAZOL VIR 30 mg CAPSULAS DURAS GASTRORRESISTENTES EFG | CÁPSULA DURA GASTRORRESISTENTE | Industria Quimica Y Farmaceutica Vir S.A. | Comercializada |
| 71368 | LANSOPRAZOL FLAS QUALIGEN 15 mg COMPRIMIDOS BUCODISPERSABLES | COMPRIMIDO BUCODISPERSABLE | Neuraxpharm Spain S.L. | Comercializada |
| 66226 | LANSOPRAZOL DAVUR 15 mg CAPSULAS DURAS GASTRORRESISTENTES EFG | CÁPSULA DURA GASTRORRESISTENTE | Teva Pharma S.L.U. | Comercializada |
| 69321 | LANSOPRAZOL PENSA 30 mg CAPSULAS DURAS GASTRORRESISTENTES EFG | CÁPSULA DURA GASTRORRESISTENTE | Towa Pharmaceutical S.A. | Comercializada |
| 36286-00-00IP | OPIREN 30 MG CAPSULAS | CÁPSULA DURA GASTRORRESISTENTE | Takeda Gmbh | Comercializada |
| 62325 | MONOLITUM 15 mg CAPSULAS DURAS GASTRORRESISTENTES EFG | CÁPSULA DURA | Laboratorios Salvat S.A. | Comercializada |
| 61219 | PRO ULCO 30 mg CAPSULAS GASTRORRESISTENTES | CÁPSULA DURA | Viatris Healthcare Limited | Comercializada |

Se muestran 10 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-lansoprazol-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ESTOMIL 15 mg CAPSULAS DURAS GASTRORRESISTENTES EFG (número de registro 62316), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> - Tratamiento de la úlcera duodenal y gástrica.
> - Tratamiento de la esofagitis por reflujo.
> - Profilaxis de la esofagitis por reflujo.
> - Erradicación de Helicobacter pylori (H. pylori), en combinación con los antibióticos apropiados para el tratamiento de úlceras asociadas a H. pylori.

Fuente: [ESTOMIL 15 mg CAPSULAS DURAS GASTRORRESISTENTES EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/62316/FT_62316.html), sección 4.1 Indicaciones terapéuticas; número de registro 62316; ficha técnica actualizada: 2026-12-01; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-lansoprazol-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No hay ensayos clínicos ni literatura que estudien directamente la obstrucción duodenal, por lo que el nivel de evidencia es L5. El vínculo mecanístico es débil e indirecto y solo sería plausible en obstrucciones secundarias a enfermedad ulcerosa activa.

**Para avanzar se necesita:**
- Datos del mecanismo de acción del fármaco para analizar su vínculo con la nueva indicación.
- Una revisión de la literatura clínica que estudie lansoprazol, o los inhibidores de la bomba de protones, en obstrucción duodenal.
- Definir en qué causas de obstrucción (por ejemplo, la secundaria a úlcera péptica) tendría sentido plantear un estudio.
- Información de seguridad (advertencias, contraindicaciones e interacciones) extraída del prospecto de la AEMPS.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ESTOMIL 15 mg CAPSULAS DURAS GASTRORRESISTENTES EFG | Sección con fuente añadida | [ESTOMIL 15 mg CAPSULAS DURAS GASTRORRESISTENTES EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/62316/FT_62316.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

