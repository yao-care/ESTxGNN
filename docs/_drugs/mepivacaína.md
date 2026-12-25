---
layout: default
title: Mepivacaína
parent: Solo predicción del modelo (L5)
nav_order: 672
evidence_level: L5
indication_count: 2
drugbank_id: DB00961
monitor_inn: "Mepivacaine"
predicted_indications: ["gastroduodenitis", "peptic ulcer disease"]
last_modified_at: 2026-12-25
description: "Mepivacaína: nueva indicación predicha, Gastroduodenitis (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 12 (comercializadas: 9; autorizadas no comercializadas: 1)"
---

# Mepivacaína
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

## Mepivacaína: Gastroduodenitis
{: .text-alpha }

## Resumen en Una Frase

Mepivacaína es un anestésico local de tipo amida que se comercializa en España en forma de solución inyectable.
El modelo TxGNN predice que podría ser efectivo para **gastroduodenitis (gastroduodenitis)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección, por lo que se trata solo de una predicción computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Gastroduodenitis |
| Puntaje de Predicción TxGNN | 0.9949 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 9 de 12; autorizadas no comercializadas: 1; revocadas o suspendidas: 2) |
| Número de Autorizaciones | 12 (comercializadas: 9) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Mepivacaína (traducción no oficial): «La mepivacaína bloquea la generación y la conducción de los impulsos nerviosos, presumiblemente al aumentar el umbral de excitación eléctrica en el nervio, al ralentizar la propagación del impulso nervioso y al reducir la velocidad de ascenso del potencial de acción. En general, la progresión de la anestesia está relacionada con el diámetro, la mielinización y la velocidad de conducción de las fibras nerviosas afectadas.» Texto original en inglés: "Mepivacaine blocks the generation and the conduction of nerve impulses, presumably by increasing the threshold for electrical excitation in the nerve, by slowing the propagation of the nerve impulse and by reducing the rate of rise of the action potential. In general, the progression of anesthesia is related to the diameter, myelination, and conduction velocity of affected nerve fibers." ([DailyMed: Polocaine-Mpf (mepivacaine hydrochloride) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a27d0815-ae6b-4a21-a8f5-564c01e83814), versión del 2026-12-04; consultado el 2026-12-21). Según la información conocida, la mepivacaína es un anestésico local de tipo amida que bloquea los canales de sodio dependientes de voltaje.

Teóricamente, ese bloqueo podría modular la señalización de las fibras aferentes viscerales o el dolor de la mucosa. Sin embargo, ningún dato respalda que esto sea útil en la gastroduodenitis, y un efecto sobre el dolor no equivale a tratar la inflamación de la mucosa.

El puntaje alto del modelo (0,9949) es únicamente una predicción computacional, sin corroboración clínica ni bibliográfica. No se ha podido establecer un vínculo mecanístico sólido.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 62606 | MEPIVACAINA B. BRAUN 20 MG/ML SOLUCIÓN INYECTABLE | SOLUCIÓN INYECTABLE | B Braun Medical S.A. | Comercializada |
| 39732 | SCANDINIBSA 30 mg/ml SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Laboratorios Inibsa S.A. | Comercializada |
| 69095 | SCANDONEST 30 mg/ml SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Septodont | Comercializada |
| 37725 | MEPIVACAINA PHYSAN 20 mg/ml SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Laphysan S.A.U. | Comercializada |
| 85607 | MEPIVACAINA NORMOGEN 30 MG/ML SOLUCION INYECTABLE EFG | SOLUCIÓN INYECTABLE | Laboratorios Normon S.A. | Comercializada |
| 69203 | MEPIVACAINA NORMON 20 MG/ML SOLUCION INYECTABLE EFG | SOLUCIÓN INYECTABLE | Laboratorios Normon S.A. | Comercializada |
| 62604 | MEPIVACAINA B. BRAUN 10 MG/ML SOLUCIÓN INYECTABLE | SOLUCIÓN INYECTABLE | B Braun Medical S.A. | Comercializada |
| 37726 | MEPIVACAINA PHYSAN 10 mg/ml SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Laphysan S.A.U. | Comercializada |
| 69201 | MEPIVACAINA NORMON 10 MG/ML SOLUCION INYECTABLE EFG | SOLUCIÓN INYECTABLE | Laboratorios Normon S.A. | Comercializada |
| 68352 | MEPIVACAINA DERMOGEN 30 mg/ml SOLUCION INYECTABLE EFG | SOLUCIÓN INYECTABLE | Farmalider S.A. | Autorizada, no comercializada |

Se muestran 10 de 12 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-mepivacaína-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de MEPIVACAINA B. BRAUN 10 MG/ML SOLUCIÓN INYECTABLE (número de registro 62604), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Anestésico local y regional indicado para adultos, adolescentes, niños apartir de un año de edad.
> - Anestesia local en infiltración
> - Anestesia de la conducción nerviosa:
> - - Bloqueo de nerviosos periféricos, bloqueos de plexos nerviosos, bloqueos paravertebrales.
> - Anestesia epidural torácica o lumbar, anestesia caudal.

Fuente: [MEPIVACAINA B. BRAUN 10 MG/ML SOLUCIÓN INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/62604/FT_62604.html), sección 4.1 Indicaciones terapéuticas; número de registro 62604; ficha técnica actualizada: 2026-04-27; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-mepivacaína-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existe ningún ensayo clínico ni publicación que estudie la mepivacaína en gastroduodenitis, y no hay un mecanismo plausible respaldado por datos. El puntaje del modelo por sí solo no basta para avanzar.

**Para avanzar se necesita:**
- Datos del mecanismo de acción de la mepivacaína y un análisis de su posible vínculo con la gastroduodenitis
- Revisión del prospecto de la AEMPS para obtener advertencias y contraindicaciones
- Estudios preclínicos o de literatura que evalúen directamente la mepivacaína en esta enfermedad
- Evaluación de la compatibilidad de vía de administración, dado que solo existen formas inyectables

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Polocaine-Mpf (mepivacaine hydrochloride) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a27d0815-ae6b-4a21-a8f5-564c01e83814) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de MEPIVACAINA B. BRAUN 10 MG/ML SOLUCIÓN INYECTABLE | Sección con fuente añadida | [MEPIVACAINA B. BRAUN 10 MG/ML SOLUCIÓN INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/62604/FT_62604.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

