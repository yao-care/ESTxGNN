---
layout: default
title: Remimazolam
parent: Solo predicción del modelo (L5)
nav_order: 692
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
description: "Remimazolam: nueva indicación predicha, Insomnio (nivel de evidencia L5). Indicación original: No disponible en los datos compilados (el texto de indicación de la a…"
monitor_inn: "REMIMAZOLAM"
predicted_indications: ["insomnia (disease)", "alcohol withdrawal delirium"]
drugbank_id: DB12404
---

# Remimazolam
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **2** 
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

## Remimazolam: De Indicación Original No Especificada a Insomnio
{: .text-alpha }

## Resumen en Una Frase

Remimazolam es una benzodiazepina de acción ultracorta administrada por vía intravenosa, aunque los datos compilados no recogen el texto de su indicación aprobada.
El modelo TxGNN predice que podría ser efectivo para **insomnio** (puntaje 0,9991), y como segunda predicción para el **delirium por abstinencia alcohólica** (0,9930).
Actualmente **no hay ensayos clínicos ni publicaciones** en los datos compilados que respalden estas predicciones, por lo que se trata de una predicción puramente computacional.

<!-- review:begin es-lic-20261105-remimazolam-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Remimazolam es una benzodiazepina de acción ultracorta administrada por vía intravenosa, autorizada y comercializada en España (Byfavo), aunque los datos compilados no recogen el texto de su indicación aprobada. / El modelo TxGNN predice que podría ser efectivo para **insomnio** (puntaje 0,9991), y como segunda predicción para el **delirium por abstinencia alcohólica** (0,9930)." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-remimazolam-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los datos compilados (el texto de indicación de la autorización está vacío) |
| Nueva Indicación Predicha | Insomnio |
| Puntaje de Predicción TxGNN | 0,9991 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Autorizado pero no comercializado (registros: 1) |
| Número de Autorizaciones | 1 (comercializadas: 0) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Remimazolam (traducción no oficial): «BYFAVO es una benzodiazepina. BYFAVO se une a los sitios de benzodiazepinas del cerebro (receptores de ácido gamma-aminobutírico tipo A [GABA A ]), mientras que su metabolito ácido carboxílico (CNS7054) tiene una afinidad 300 veces menor por el receptor.» Texto original en inglés: "BYFAVO is a benzodiazepine. BYFAVO binds to brain benzodiazepine sites (gamma amino butyric acid type A [GABA A ] receptors), while its carboxylic acid metabolite (CNS7054) has a 300 times lower affinity for the receptor." ([DailyMed: Byfavo (remimazolam besylate) prescribing information, Acacia Pharma, Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4e1838f2-b999-41a7-a761-d94f09aa531f), versión del 2025-02-20; consultado el 2026-11-19). Según la información conocida, remimazolam es una benzodiazepina de acción ultracorta que actúa como modulador alostérico positivo de los receptores GABA-A, con efecto sedante e hipnótico. Este mecanismo es compartido con hipnóticos establecidos (benzodiazepinas y fármacos "Z") usados en el insomnio, por lo que un beneficio es biológicamente plausible.

Sin embargo, esta relación se infiere de la clase farmacológica y no de datos aportados. Remimazolam se formula como agente intravenoso para sedación procedimental y anestesia general, y su inicio y finalización de efecto muy rápidos (metabolismo por esterasas tisulares) se adaptan al uso procedimental más que al mantenimiento del sueño que requiere el insomnio crónico. Tampoco hay una formulación oral en los datos. El puntaje tan alto de TxGNN probablemente refleja la similitud de clase con otros hipnóticos GABAérgicos.

Para la segunda predicción, el delirium por abstinencia alcohólica, la lógica es similar: la pérdida de inhibición GABAérgica tras el cese del alcohol se trata de primera línea con benzodiazepinas. Su vida media corta y su fácil titulación podrían ofrecer ventajas teóricas en UCI, pero podría requerir infusión continua y provocar síntomas de rebote. No hay datos sobre este uso.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

---

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1201505001 | BYFAVO 20 MG POLVO PARA SOLUCION INYECTABLE | POLVO PARA SOLUCIÓN INYECTABLE | Paion Pharma Gmbh | Autorizada, no comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

---

<!-- review:begin es-lsmpc-20261225-remimazolam-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de BYFAVO 20 MG POLVO PARA SOLUCION INYECTABLE (número de registro 1201505001), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Remimazolam está indicado en adultos para sedación de procedimiento.

Fuente: [BYFAVO 20 MG POLVO PARA SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1201505001/FT_1201505001.html), sección 4.1 Indicaciones terapéuticas; número de registro 1201505001; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-remimazolam-1 -->

## Consideraciones de Seguridad

**Interacciones farmacológicas** (54 interacciones registradas; se muestran las de mayor relevancia):

- **Gravedad mayor:** morfina, morfina liposomal, codeína e hidrocodona (opioides; riesgo de depresión respiratoria y sedación profunda aditiva).
- **Gravedad moderada:** bupropión, dronabinol, nabilona, metoclopramida, opio, sibutramina, etanol, diazóxido, fentolamina, prometazina, disulfiram, lidocaína, clorfeniramina, cetirizina, azelastina nasal y dextrometorfano.

Para advertencias y contraindicaciones, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Ambas indicaciones predichas se sustentan solo en el modelo (nivel L5), sin ensayos ni literatura. Además, el perfil farmacocinético y la vía intravenosa de remimazolam no encajan bien con el insomnio crónico.

**Para avanzar se necesita:**
- Obtener y revisar el prospecto de la AEMPS (advertencias, contraindicaciones e indicación aprobada), que es un bloqueo para el cribado de seguridad.
- Completar los datos del mecanismo de acción desde DrugBank.
- Realizar una búsqueda sistemática de ensayos clínicos y literatura para insomnio y delirium por abstinencia alcohólica.
- Evaluar la compatibilidad de vía de administración (no hay formulación oral) y de perfil farmacocinético con cada indicación.
- Valorar con mayor prioridad el uso en abstinencia alcohólica en UCI, donde la vía intravenosa es compatible, y analizar el riesgo de interacción con opioides y alcohol.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "autorizada y comercializada en España (Byfavo)" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Byfavo (remimazolam besylate) prescribing information, Acacia Pharma, Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4e1838f2-b999-41a7-a761-d94f09aa531f) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de BYFAVO 20 MG POLVO PARA SOLUCION INYECTABLE | Sección con fuente añadida | [BYFAVO 20 MG POLVO PARA SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/1201505001/FT_1201505001.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

