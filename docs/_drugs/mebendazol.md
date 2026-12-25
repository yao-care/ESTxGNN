---
layout: default
title: Mebendazol
parent: Solo predicción del modelo (L5)
nav_order: 659
evidence_level: L5
indication_count: 1
drugbank_id: DB00643
monitor_inn: "Mebendazole"
predicted_indications: ["acne (disease)"]
last_modified_at: 2026-12-25
description: "Mebendazol: nueva indicación predicha, Acné (acne (disease)) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 2 (comercializadas: 2)"
---

# Mebendazol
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

## Mebendazol: Acné (acne (disease))
{: .text-alpha }

## Resumen en Una Frase

Mebendazol es un antihelmíntico que se comercializa en España en suspensión oral y comprimidos.
El modelo TxGNN predice que podría ser efectivo para **Acné (acne (disease))**, pero actualmente **no hay ensayos clínicos** y solo hay **1 publicación** con relación tangencial, un reporte de caso que no estudia el tratamiento del acné.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Acné (acne (disease)) |
| Puntaje de Predicción TxGNN | 0.9920 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 2) |
| Número de Autorizaciones | 2 (comercializadas: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Los datos compilados para este informe no incluyen el mecanismo de acción de mebendazol. Se sabe que pertenece a la clase de los antihelmínticos y que se comercializa en España en formas orales. Sin información mecanística detallada, no es posible explicar con datos propios por qué el modelo asocia este fármaco con el acné.

El puntaje de 0,9920 indica una asociación alta dentro del modelo, pero no constituye evidencia clínica. Los campos de justificación mecanística y de similitud con la indicación original aún no han sido evaluados. Cualquier vínculo entre un antiparasitario y una enfermedad inflamatoria de la piel es, por ahora, una hipótesis que requiere revisión farmacológica.

Tampoco se ha evaluado la compatibilidad de las vías de administración. Mebendazol está disponible en España solo por vía oral, y no se dispone de datos sobre qué vía necesitaría el acné.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [7072899](https://pubmed.ncbi.nlm.nih.gov/7072899/) | 1982 | Reporte de caso | The American Journal of Tropical Medicine and Hygiene | Primer caso de esparganosis proliferativa humana en el hemisferio sur, con lesiones nodulares y papulares de aspecto similar al acné, abscesos subcutáneos, anemia, eosinofilia e hipoalbuminemia. No evalúa mebendazol como tratamiento del acné. |

Esta publicación describe una infección parasitaria con lesiones cutáneas de aspecto acneiforme. No estudia el acné como enfermedad ni la eficacia de mebendazol en esa condición. Por ello no cuenta como evidencia directa.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 53775 | LOMPER 20 mg/ml SUSPENSION ORAL | SUSPENSIÓN ORAL | Esteve Pharmaceuticals S.A. | Comercializada |
| 51200 | LOMPER 100 mg COMPRIMIDOS | COMPRIMIDO | Esteve Pharmaceuticals S.A. | Comercializada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Mebendazol figura como **comercializado** en España. Las autorizaciones registradas corresponden a medicamentos de un solo principio activo, en suspensión oral y en comprimidos, con titular Esteve Pharmaceuticals S.A. y estado vigente.

<!-- review:begin es-lsmpc-20261225-mebendazol-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de LOMPER 100 mg COMPRIMIDOS (número de registro 51200), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Lomper está indicado en el tratamiento de las siguientes parasitosis intestinales, tanto simples como mixtas (ver sección 5.1):
> - Enterobiasis (oxiuriasis)
> - Trichuriasis
> - Ascariasis
> - Anquilostomiasis
> - Necatoriasis

Fuente: [LOMPER 100 mg COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/51200/FT_51200.html), sección 4.1 Indicaciones terapéuticas; número de registro 51200; ficha técnica actualizada: 2026-08-20; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-mebendazol-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el puntaje del modelo (nivel L5). No hay ensayos clínicos ni estudios que evalúen mebendazol en acné, y la única publicación disponible es un reporte de caso de una infección parasitaria. Tampoco hay datos de mecanismo de acción ni de seguridad.

**Para avanzar se necesita:**
- Obtener el mecanismo de acción de mebendazol (por ejemplo, desde DrugBank) y analizar su plausibilidad en la fisiopatología del acné
- Descargar y analizar el prospecto de AEMPS para completar advertencias y contraindicaciones
- Realizar una búsqueda bibliográfica dirigida a estudios preclínicos o clínicos de mebendazol en acné o en enfermedades cutáneas inflamatorias
- Evaluar la compatibilidad de la vía de administración con las necesidades del acné
- Reconsiderar la decisión si aparecen estudios que investiguen directamente esta indicación

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de LOMPER 100 mg COMPRIMIDOS | Sección con fuente añadida | [LOMPER 100 mg COMPRIMIDOS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/51200/FT_51200.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

