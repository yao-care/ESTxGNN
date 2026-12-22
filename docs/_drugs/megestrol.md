---
layout: default
title: Megestrol
parent: Solo predicción del modelo (L5)
nav_order: 667
evidence_level: L5
indication_count: 7
drugbank_id: DB00351
monitor_inn: "Megestrol acetate"
predicted_indications: ["hereditary breast ovarian cancer syndrome", "borderline epithelial tumor of ovary", "uterine carcinosarcoma", "placenta cancer", "ovarian clear cell adenocarcinoma", "ovarian cancer", "malignant dysgerminomatous germ cell tumor of ovary"]
last_modified_at: 2026-12-22
description: "Megestrol: nueva indicación predicha, Síndrome de cáncer de mama y ovario hereditario (hereditary breast ovarian cancer syndrome) (nivel de evidencia L5)."
---

# Megestrol
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **7** 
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

## Megestrol: Síndrome de cáncer de mama y ovario hereditario (hereditary breast ovarian cancer syndrome)
{: .text-alpha }

## Resumen en Una Frase

Megestrol es un progestágeno, es decir, un fármaco que actúa sobre las vías hormonales de la progesterona, y está comercializado en España.
El modelo TxGNN predice que podría ser efectivo para el **síndrome de cáncer de mama y ovario hereditario (hereditary breast ovarian cancer syndrome)**.
Por ahora no hay **ningún ensayo clínico ni publicación** que respalde esta predicción concreta, de modo que se apoya solo en el modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Síndrome de cáncer de mama y ovario hereditario (hereditary breast ovarian cancer syndrome) |
| Puntaje de Predicción TxGNN | 0.9989 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 3 de 6; autorizadas no comercializadas: 1; revocadas o suspendidas: 2) |
| Número de Autorizaciones | 6 (comercializadas: 3) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Megestrol (traducción no oficial): «Varios investigadores han informado sobre la propiedad estimulante del apetito del acetato de megestrol y su posible uso en la caquexia. Actualmente se desconoce el mecanismo preciso por el cual el acetato de megestrol produce efectos en la anorexia y la caquexia.» Texto original en inglés: "Several investigators have reported on the appetite enhancing property of megestrol acetate and its possible use in cachexia. The precise mechanism by which megestrol acetate produces effects in anorexia and cachexia is unknown at the present time." ([DailyMed: megestrol acetate prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2dc921d5-e423-4379-a345-151e87d13651), versión del 2026-04-14; consultado el 2026-12-21). Según lo conocido, megestrol es un progestágeno. Por tanto, teóricamente podría tener un papel modulador hormonal en tumores asociados a mutaciones BRCA, que son los típicos de este síndrome.

Esta idea es solo una hipótesis. Los datos compilados no incluyen estudios que la respalden, y el puntaje alto del modelo no equivale a evidencia clínica. Tampoco se ha podido analizar la similitud con la indicación original, que queda pendiente de evaluar.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 58775 | BOREA 160 mg COMPRIMIDOS | COMPRIMIDO | Viatris Healthcare Limited | Comercializada |
| 60783 | MAYGACE ALTAS DOSIS 40 mg/ml SUSPENSION ORAL | SUSPENSIÓN ORAL | Bausch Health Ireland Limited | Comercializada |
| 62011 | BOREA 160 mg GRANULADO PARA SUSPENSION ORAL EN SOBRES | GRANULADO | Viatris Healthcare Limited | Comercializada |
| 4376IP | MAYGACE ALTAS DOSIS 40 MG/ML SUSPENSION ORAL | SUSPENSIÓN ORAL | Bausch Health Ireland Limited | Autorizada, no comercializada |
| 62012 | MEGEFREN SOBRES | GRANULADO | Teva B.V. | Suspendida |
| 58773 | MEGEFREN 160 mg COMPRIMIDOS | COMPRIMIDO | Teva B.V. | Revocada |

Se muestran las 6 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo (nivel L5): no hay ensayos ni publicaciones que estudien directamente esta enfermedad. Además, faltan los datos de mecanismo de acción y de seguridad de la ficha técnica, por lo que no es posible avanzar.

**Para avanzar se necesita:**
- Obtener el mecanismo de acción de megestrol (por ejemplo, desde DrugBank) y analizar su vínculo con tumores asociados a BRCA.
- Descargar y analizar el prospecto de la AEMPS para completar advertencias y contraindicaciones.
- Hacer una búsqueda dirigida de estudios preclínicos o clínicos de progestágenos en portadoras de mutaciones BRCA.
- Confirmar la compatibilidad de las vías de administración disponibles con las que requeriría la nueva indicación.

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: megestrol acetate prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2dc921d5-e423-4379-a345-151e87d13651) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: megestrol acetate prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2dc921d5-e423-4379-a345-151e87d13651) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

