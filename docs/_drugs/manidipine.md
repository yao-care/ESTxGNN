---
layout: default
title: Manidipine
parent: Solo predicción del modelo (L5)
nav_order: 493
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
description: "Manidipine: nueva indicación predicha, Trastorno de migraña (nivel de evidencia L5). Indicación original: No disponible en las autorizaciones de la AEMPS (el texto de indicaci…"
monitor_inn: "manidipine"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "nephrogenic syndrome of inappropriate antidiuresis", "pulmonary hypertension", "Prinzmetal angina", "kyphoscoliotic heart disease", "benign prostatic hyperplasia (disease)", "atrophoderma vermiculata"]
drugbank_id: DB09238
---

# Manidipine
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **8** 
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

## Manidipino: De Hipertensión Arterial a Trastorno de Migraña
{: .text-alpha }

## Resumen en Una Frase

Manidipino es un antagonista del calcio de tipo dihidropiridina, comercializado en España en comprimidos de 10 mg y 20 mg (el texto de indicación no figura en los datos compilados; el uso habitual es la hipertensión arterial).
El modelo TxGNN predice que podría ser efectivo para **trastorno de migraña**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en las autorizaciones de la AEMPS (el texto de indicación está vacío) |
| Nueva Indicación Predicha | Trastorno de migraña |
| Puntaje de Predicción TxGNN | 0,9980 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 18; revocadas o suspendidas: 2) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Actualmente no se dispone de datos detallados sobre el mecanismo de acción en los datos compilados. Según la información conocida, manidipino es un bloqueador de los canales de calcio de tipo dihidropiridina (con actividad sobre canales de tipo L y T), y su uso en hipertensión es conocido.

Otros bloqueadores de los canales de calcio, como la flunarizina, se utilizan en la profilaxis de la migraña, por lo que existe una justificación mecanística a nivel de clase farmacológica. Esto hace biológicamente plausible la predicción, aunque no sustituye la evidencia específica del manidipino.

Es importante subrayar que no se aportó ninguna evidencia clínica ni bibliográfica específica de manidipino para migraña. El puntaje elevado del modelo es solo una predicción.

**Otras indicaciones predichas (todas sin ensayos clínicos):**

| Posición | Indicación | Puntaje TxGNN | Nivel | Comentario |
|------|------|------|------|------|
| 2 | Migraña con aura del tronco encefálico | 0,9973 | L5 | Subtipo de migraña; mismo vínculo plausible, subtipo raro y difícil de estudiar |
| 3 | Síndrome nefrogénico de antidiuresis inapropiada | 0,9963 | L5 | Sin vía mecanística clara desde el bloqueo del calcio |
| 4 | Hipertensión pulmonar | 0,9952 | L5 | Vasodilatación plausible; la literatura recuperada no respalda eficacia |
| 5 | Angina de Prinzmetal | 0,9941 | L4 | Los bloqueadores del calcio son tratamiento de primera línea; evidencia indirecta de clase |
| 6 | Cardiopatía cifoescoliótica | 0,9941 | L5 | Beneficio indirecto y especulativo |
| 7 | Hiperplasia prostática benigna | 0,9936 | L5 | Vínculo débil; las clases establecidas actúan por otros mecanismos |
| 9 | Atrofodermia vermiculada | 0,9904 | L5 | Sin conexión mecanística identificable |

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Para la indicación principal (trastorno de migraña) actualmente no hay literatura relacionada disponible.

Para la cuarta indicación predicha (hipertensión pulmonar) se recuperaron tres publicaciones, que no aportan evidencia de eficacia:

<!-- review:begin es-lic-20261105-manidipine-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Se listan 5 de las 20 autorizaciones vigentes (todas de monofármaco, ninguna cancelada):" Eliminado: afirmaba que el medicamento no está autorizado o comercializado en España, o que sus autorizaciones están revocadas o suspendidas, lo que no coincide con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-manidipine-1 -->

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [9341290](https://pubmed.ncbi.nlm.nih.gov/9341290/) | 1997 | Reporte de caso | Nihon Kyobu Shikkan Gakkai Zasshi | Neumonía intersticial atribuida a manidipino en una mujer de 62 años con pulmón reumatoide; mejoró al suspender el fármaco y administrar metilprednisolona. Señal de seguridad |
| [11457745](https://pubmed.ncbi.nlm.nih.gov/11457745/) | 2001 | Estudio clínico (otro fármaco) | Circulation | Compara candesartán y antagonistas del calcio sobre la tos y la hiperreactividad bronquial en pacientes hipertensos con asma; no es relevante para manidipino |
| [8667194](https://pubmed.ncbi.nlm.nih.gov/8667194/) | 1996 | Estudio preclínico en animales | J Pharmacol Exp Ther | Efectos vasculares regionales de MPC-1304 comparado con nifedipino y manidipino en ratas; no es evidencia clínica |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 73352 | MANIDIPINO VIATRIS 20 MG COMPRIMIDOS EFG | COMPRIMIDO | Viatris Limited | Comercializada |
| 75033 | MANIDIPINO KERN PHARMA 20 mg COMPRIMIDOS EFG | COMPRIMIDO | Kern Pharma S.L. | Comercializada |
| 75034 | MANIDIPINO VIR 10 mg COMPRIMIDOS EFG | COMPRIMIDO | Industria Quimica Y Farmaceutica Vir S.A. | Comercializada |
| 77260 | MANIDIPINO COMBIX 20 MG COMPRIMIDOS EFG | COMPRIMIDO | Laboratorios Combix S.L.U. | Comercializada |
| 73511 | MANIDIPINO TEVA 20 mg COMPRIMIDOS EFG | COMPRIMIDO | Teva Pharma S.L.U. | Comercializada |
| 10268-12-02-2007 | ARTEDIL 20 mg COMPRIMIDOS | COMPRIMIDO | Chiesi Hellas S.A. | Comercializada |
| 73311 | MANIDIPINO STADA 20 mg COMPRIMIDOS EFG | COMPRIMIDO | Laboratorio Stada S.L. | Comercializada |
| 75035 | MANIDIPINO VIR 20 mg COMPRIMIDOS EFG | COMPRIMIDO | Industria Quimica Y Farmaceutica Vir S.A. | Comercializada |
| 73231 | MANIDIPINO CINFA 10 mg COMPRIMIDOS EFG | COMPRIMIDO | Laboratorios Cinfa S.A. | Comercializada |
| 73229 | MANIDIPINO NORMON 10 mg COMPRIMIDOS EFG | COMPRIMIDO | Laboratorios Normon S.A. | Comercializada |

Se muestran 10 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-manidipine-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de MANIDIPINO TEVA-RATIOPHARM 20 mg COMPRIMIDOS EFG (número de registro 72352), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Hipertensión arterial esencial leve a moderada.

Fuente: [MANIDIPINO TEVA-RATIOPHARM 20 mg COMPRIMIDOS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/72352/FT_72352.html), sección 4.1 Indicaciones terapéuticas; número de registro 72352; ficha técnica actualizada: 2026-09-30; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-manidipine-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

Como señal a vigilar, se identificó un reporte de caso de neumonía intersticial asociada a manidipino (1997). No se encontraron interacciones farmacológicas en la consulta realizada.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Todas las indicaciones predichas se apoyan solo en la predicción del modelo (nivel L5; la angina de Prinzmetal L4 por evidencia de clase), sin ensayos clínicos ni literatura específica de manidipino. Además, faltan datos de seguridad del prospecto.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de la AEMPS (advertencias y contraindicaciones), ya que su ausencia impide el cribado de seguridad
- Completar los datos del mecanismo de acción y las indicaciones aprobadas
- Realizar una búsqueda bibliográfica dirigida de manidipino y otros antagonistas del calcio en migraña
- Priorizar la angina de Prinzmetal como pregunta de investigación por su sustento de clase
- Evaluar la señal de neumonía intersticial antes de cualquier uso en indicaciones pulmonares

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Se listan 5 de las 20 autorizaciones vigentes (todas de monofármaco, ninguna cancelada):" | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de MANIDIPINO TEVA-RATIOPHARM 20 mg COMPRIMIDOS EFG | Sección con fuente añadida | [MANIDIPINO TEVA-RATIOPHARM 20 mg COMPRIMIDOS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/72352/FT_72352.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

