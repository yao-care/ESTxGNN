---
layout: default
title: Treosulfan
parent: Solo predicción del modelo (L5)
nav_order: 820
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
description: "Treosulfan: nueva indicación predicha, Catarata diabética (nivel de evidencia L5). Indicación original: No disponible en los datos de autorización (el texto de indicación es…"
monitor_inn: "treosulfan"
predicted_indications: ["diabetic cataract"]
---

# Treosulfan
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

## Treosulfán: De Indicación Original No Registrada a Catarata Diabética
{: .text-alpha }

## Resumen en Una Frase

Treosulfán es un agente alquilante bifuncional que, según los datos compilados para este informe, no tiene un texto de indicación aprobada registrado en las autorizaciones españolas; en la práctica clínica se utiliza para el acondicionamiento previo al trasplante de progenitores hematopoyéticos y en cáncer de ovario.
El modelo TxGNN predice que podría ser efectivo para **catarata diabética**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los datos de autorización (el texto de indicación está vacío) |
| Nueva Indicación Predicha | Catarata diabética |
| Puntaje de Predicción TxGNN | 0,9901 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 2) |
| Número de Autorizaciones | 2 (comercializadas: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Treosulfan (traducción no oficial): «El treosulfán es un agente alquilante. Se cree que la alquilación del ADN es responsable de las actividades citotóxicas del treosulfán. El treosulfán mostró actividad de depleción de células madre hematopoyéticas, así como actividad inmunosupresora y antitumoral, en modelos murinos de leucemia.» Texto original en inglés: "Treosulfan is an alkylating agent. DNA alkylation is thought to be responsible for the cytotoxic activities of treosulfan. Treosulfan showed hematopoietic stem cell depleting activity as well as immunosuppressive and antitumor activity in mouse models of leukemia." ([DailyMed: Grafapex (treosulfan) prescribing information, Medexus Pharma, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d06b03c-17aa-0492-e063-6294a90abd8f), versión del 2025-01-31; consultado el 2026-11-19). Según la información conocida, treosulfán es un profármaco alquilante bifuncional que se convierte en especies epóxido que entrecruzan el ADN. Este efecto citotóxico es la base de su uso en acondicionamiento previo al trasplante hematopoyético y en cáncer de ovario.

La relación con la nueva indicación es muy débil. La catarata diabética se asocia con la activación de la vía de los polioles (aldosa reductasa), el estrés oxidativo y la opacificación del cristalino mediada por productos de glicación avanzada (AGE) y osteopontina. Ninguno de estos procesos tiene un vínculo mecanístico establecido con el entrecruzamiento del ADN.

La puntuación proviene del modelo TxGNN (aprendizaje profundo) y probablemente refleja similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica. Además, la toxicidad sistémica mielosupresora y genotóxica haría muy improbable un perfil beneficio-riesgo favorable en una enfermedad ocular no maligna y de progresión lenta.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1181351003 | TRECONDI 5 G POLVO PARA SOLUCION PARA PERFUSION | POLVO PARA SOLUCIÓN PARA PERFUSIÓN | Medac Gesellschaft Für Klinische Spezialpräparate Gmbh | Comercializada |
| 83122 | TREOSULFANO ZENTIVA 5 G POLVO PARA SOLUCION PARA PERFUSION EFG | POLVO PARA SOLUCIÓN INYECTABLE Y PARA PERFUSIÓN | Zentiva K.S. | Comercializada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-treosulfan-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TREOSULFANO ZENTIVA 5 G POLVO PARA SOLUCION PARA PERFUSION EFG (número de registro 83122), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Treosulfano está indicado para el tratamiento paliativo del cáncer de ovario epitelial avanzado después de, al menos, un tratamiento estándar de primera línea.

Fuente: [TREOSULFANO ZENTIVA 5 G POLVO PARA SOLUCION PARA PERFUSION EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/83122/FT_83122.html), sección 4.1 Indicaciones terapéuticas; número de registro 83122; ficha técnica actualizada: 2025-09-08; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-treosulfan-1 -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Citotóxico convencional (agente alquilante bifuncional) |
| Riesgo de Mielosupresión | Alto (mielosupresión profunda inherente al uso en acondicionamiento) |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Hemograma con diferencial, función hepática y renal |
| Protección en Manejo | Debe seguir las regulaciones de manejo de fármacos citotóxicos |

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La única base es un puntaje alto del modelo TxGNN, sin ensayos clínicos ni literatura, y sin un vínculo mecanístico plausible entre el entrecruzamiento del ADN y la patogenia de la catarata diabética. El perfil de toxicidad sistémica tampoco es compatible con una enfermedad ocular no maligna.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de la AEMPS (advertencias y contraindicaciones), requisito bloqueante para el cribado de seguridad
- Datos detallados del mecanismo de acción (MOA) desde DrugBank
- Evidencia preclínica que respalde un vínculo biológico con la vía de los polioles o el estrés oxidativo del cristalino
- Evaluación de compatibilidad de vía de administración (ocular frente a perfusión intravenosa)
- Confirmar las indicaciones aprobadas en las autorizaciones españolas

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Grafapex (treosulfan) prescribing information, Medexus Pharma, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d06b03c-17aa-0492-e063-6294a90abd8f) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TREOSULFANO ZENTIVA 5 G POLVO PARA SOLUCION PARA PERFUSION EFG | Sección con fuente añadida | [TREOSULFANO ZENTIVA 5 G POLVO PARA SOLUCION PARA PERFUSION EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/83122/FT_83122.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

