---
layout: default
title: Olmesartan
parent: Solo predicción del modelo (L5)
nav_order: 586
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Olmesartan: nueva indicación predicha, Angina de Prinzmetal (nivel de evidencia L5). Indicación original: No disponible en los datos de autorización compilados"
monitor_inn: "olmesartan"
predicted_indications: ["Prinzmetal angina", "hypotrichosis simplex of the scalp", "migraine disorder", "alopecia", "pulmonary hypertension", "congenital hypotrichosis milia", "diffuse alopecia areata", "migraine with brainstem aura", "kyphoscoliotic heart disease", "open-angle glaucoma"]
---

# Olmesartan
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **10** 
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

## Olmesartán: De Hipertensión Arterial a Angina de Prinzmetal
{: .text-alpha }

## Resumen en Una Frase

Olmesartán es un antagonista del receptor de angiotensina II tipo 1 (ARA-II), comercializado en España como medicamento antihipertensivo. El modelo TxGNN predice que podría ser efectivo para la **angina de Prinzmetal**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta predicción concreta; se trata únicamente de una predicción computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los datos de autorización compilados (el texto de indicación está vacío en todas las licencias) |
| Nueva Indicación Predicha | Angina de Prinzmetal |
| Puntaje de Predicción TxGNN | 0,9984 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 10; revocadas o suspendidas: 10) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Olmesartan (traducción no oficial): «La angiotensina II se forma a partir de la angiotensina I en una reacción catalizada por la enzima convertidora de angiotensina (ECA, cininasa II). La angiotensina II es el principal agente presor del sistema renina-angiotensina, con efectos que incluyen vasoconstricción, estimulación de la síntesis y liberación de aldosterona, estimulación cardíaca y reabsorción renal de sodio. […] El olmesartán bloquea los efectos vasoconstrictores de la angiotensina II al bloquear selectivamente la unión de la angiotensina II al receptor AT 1 en el músculo liso vascular.» Texto original en inglés: "Angiotensin II is formed from angiotensin I in a reaction catalyzed by angiotensin converting enzyme (ACE, kininase II). Angiotensin II is the principal pressor agent of the renin-angiotensin system, with effects that include vasoconstriction, stimulation of synthesis and release of aldosterone, cardiac stimulation and renal reabsorption of sodium. […] Olmesartan blocks the vasoconstrictor effects of angiotensin II by selectively blocking the binding of angiotensin II to the AT 1 receptor in vascular smooth muscle." ([DailyMed: Benicar (olmesartan medoxomil) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dc3f1fd4-5578-4c5d-be7b-12e3f8f3e7df), versión del 2025-09-23; consultado el 2026-12-01). Según la información conocida, olmesartán pertenece a la clase de los antagonistas del receptor AT1 de la angiotensina II, y su uso en el control de la presión arterial está bien establecido.

Una hipótesis plausible, pero **no verificada**, es que el bloqueo del receptor AT1 podría reducir el tono vasoespástico y la disfunción endotelial, procesos implicados en la angina vasoespástica. Esta idea es especulativa y no está respaldada por ningún dato aportado: no hay ensayos ni literatura sobre olmesartán en angina de Prinzmetal.

La similitud con la indicación original queda pendiente de evaluación. El puntaje alto de TxGNN (0,9984) refleja una predicción del modelo TxGNN (aprendizaje profundo), no una confirmación clínica.

### Otras indicaciones predichas (contexto)

Los datos compilados incluyen otras predicciones; las que tienen algún respaldo son:

| Indicación | Puntaje TxGNN | Nivel | Evidencia disponible |
|------|------|------|------|
| Migraña | 0,9964 | L3 | Estudio pequeño en pacientes hipertensos/prehipertensos (2006), carta/comentario y revisión de clase IECA/ARA-II (2019); sin ensayos registrados |
| Hipertensión pulmonar | 0,9961 | L4 | Estudios preclínicos en roedores; sin datos en humanos |
| Glaucoma de ángulo abierto | 0,9940 | L4 | Solo una revisión indirecta (2009) |

El resto de predicciones (hipotricosis, alopecia, migraña con aura de tronco encefálico, cardiopatía kifoescoliótica, entre otras) carecen de evidencia y son nivel L5.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para angina de Prinzmetal.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para angina de Prinzmetal.

## Información de Mercado en España

Los datos compilados no incluyen texto de indicación aprobada.

<!-- review:begin es-lic-20261105-olmesartan-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Se muestran 5 de las 20 autorizaciones vigentes (todas de medicamento con un único principio activo). Los datos compilados no incluyen texto de indicación aprobada." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-olmesartan-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 79926 | OLMESARTAN VIATRIS 10 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Viatris Limited | Comercializada |
| 79928 | OLMESARTAN VIATRIS 40 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Viatris Limited | Comercializada |
| 82529 | OLMESARTAN KERN PHARMA 10 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Kern Pharma S.L. | Comercializada |
| 79000 | OLMESARTAN COMBIX 40 MG COMPRIMIIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Combix S.L.U. | Comercializada |
| 80371 | OLMESARTAN NORMON 40 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Normon S.A. | Comercializada |
| 036026110 | IXIA 40 MG COMPRIMIDOS RECUBIERTOS | COMPRIMIDO RECUBIERTO | Menarini International Operations Luxembourg S.A. | Comercializada |
| 80799 | OLMESARTAN STADA 40 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorio Stada S.L. | Comercializada |
| 87975 | OLMESARTAN TEVA 10 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Teva Pharma S.L.U. | Comercializada |
| 78999 | OLMESARTAN COMBIX 20 MG COMPRIMIIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Combix S.L.U. | Comercializada |
| 79897 | OLMESARTAN CINFA 20 MG COMPRIMDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Cinfa S.A. | Comercializada |

Se muestran 10 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-olmesartan-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de OLMESARTAN TEVA 10 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG (número de registro 87975), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento de la hipertensión esencial en adultos.
> Tratamiento de la hipertensión en niños y adolescentes de 6 a menos de 18 años de edad.

Fuente: [OLMESARTAN TEVA 10 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/87975/FT_87975.html), sección 4.1 Indicaciones terapéuticas; número de registro 87975; ficha técnica actualizada: 2026-10-07; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-olmesartan-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 94 interacciones en total. Entre las listadas:
  - **Gravedad mayor**: cloruro de potasio y bicarbonato de potasio (riesgo de hiperpotasemia).
  - **Gravedad moderada**: hidrocortisona, eluxadolina, exenatida, diversas formulaciones de insulina (humana, aspart, degludec, detemir, glargina, glulisina, lispro) y polietilenglicol 3350 con electrolitos.

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para angina de Prinzmetal tiene un puntaje alto de TxGNN, pero no cuenta con ensayos clínicos ni literatura; es solo una predicción computacional (L5) con un mecanismo especulativo.

**Para avanzar se necesita:**
- Revisión sistemática de literatura sobre ARA-II y angina vasoespástica.
- Datos del mecanismo de acción del fármaco.
- Advertencias y contraindicaciones del prospecto de la AEMPS.
- Texto de indicación aprobada de las autorizaciones españolas.
- Si se desea avanzar con una indicación alternativa, la migraña (L3) es la que tiene más respaldo, aunque limitado a estudios pequeños, y con el posible factor de confusión de la reducción de la presión arterial.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Se muestran 5 de las 20 autorizaciones vigentes (todas de medicamento con un único principio activo)" | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Benicar (olmesartan medoxomil) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dc3f1fd4-5578-4c5d-be7b-12e3f8f3e7df) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de OLMESARTAN TEVA 10 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | Sección con fuente añadida | [OLMESARTAN TEVA 10 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/87975/FT_87975.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

