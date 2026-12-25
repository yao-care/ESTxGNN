---
layout: default
title: Methylprednisolone
parent: Solo predicción del modelo (L5)
nav_order: 516
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
monitor_inn: "Methylprednisolone"
predicted_indications: ["alopecia mucinosa", "telogen effluvium", "Quinquaud's folliculitis decalvans", "alopecia antibody deficiency", "hereditary hypotrichosis with recurrent skin vesicles", "alopecia-intellectual disability-hypergonadotropic hypogonadism syndrome", "atrichia with papular lesions", "alopecia universalis onychodystrophy vitiligo"]
description: "Methylprednisolone: nueva indicación predicha, Alopecia mucinosa (nivel de evidencia L5). En España, autorizaciones de la AEMPS: al menos 20"
---

# Methylprednisolone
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

## Methylprednisolone: Alopecia mucinosa
{: .text-alpha }

## Resumen en Una Frase

La metilprednisolona es un glucocorticoide sintético de uso sistémico y tópico, con autorizaciones vigentes en España.
El modelo TxGNN predice que podría ser efectiva para **alopecia mucinosa (alopecia mucinosa)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata solo de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Alopecia mucinosa |
| Puntaje de Predicción TxGNN | 0.9999 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 15; autorizadas no comercializadas: 3; revocadas o suspendidas: 2) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Los datos compilados para este informe no incluyen una descripción detallada del mecanismo de acción. Según la información farmacológica disponible, la metilprednisolona actúa sobre el receptor de glucocorticoides (NR3C1), lo que produce un efecto antiinflamatorio e inmunosupresor. También figura una interacción farmacológica con el canal TRPC5.

La alopecia mucinosa (mucinosis folicular) es un trastorno inflamatorio del folículo piloso que puede solaparse con el linfoma cutáneo de células T. Por ello, un razonamiento basado en el efecto antiinflamatorio de los corticoides es plausible desde el punto de vista teórico.

Sin embargo, la cautela es necesaria: no hay ensayos ni literatura que respalden el uso, y el puntaje alto probablemente refleja la similitud con otros términos de alopecia más que una base biológica demostrada.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

Se listan las 5 principales:

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 34022 | URBASON 20 mg POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE | POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE | Fidia Farmaceutici S.P.A. | Comercializada |
| 53202 | SOLU-MODERIN 500 MG POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE | LIOFILIZADO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE | Pfizer S.L. | Comercializada |
| 63188 | LEXXEMA 1 mg/g UNGÜENTO | POMADA | Italfarmaco S.A. | Comercializada |
| 82969 | ISZEMA 1 MG/G EMULSION CUTANEA | EMULSIÓN CUTÁNEA | Isdin S.A. | Comercializada |
| 59124 | URBASON 40 mg COMPRIMIDOS | COMPRIMIDO | Fidia Farmaceutici S.P.A. | Comercializada |

Se muestran 5 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-methylprednisolone-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ISZEMA 1 MG/G EMULSION CUTANEA (número de registro 82969), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Eccema agudo exógeno de leve a moderado (dermatitis de contacto alérgica, dermatitis de contacto irritativa, eccema numular, eccema dishidrótico, eccema vulgar) y eccema endógeno (dermatitis atópica, neurodermatitis), eccema seborreico con inflamación severa.

Fuente: [ISZEMA 1 MG/G EMULSION CUTANEA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/82969/FT_82969.html), sección 4.1 Indicaciones terapéuticas; número de registro 82969; ficha técnica actualizada: 2026-12-22; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-methylprednisolone-1 -->

## Consideraciones de Seguridad

- **Interacciones farmacológicas / dianas**: la metilprednisolona se une al receptor de glucocorticoides (NR3C1) y al canal TRPC5.

Para el resto de la información de seguridad (advertencias y contraindicaciones), consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción carece de ensayos clínicos y publicaciones sobre esta enfermedad (nivel L5), y el puntaje alto parece derivar de la similitud con otros términos de alopecia. El uso de corticoides sistémicos conlleva riesgos sin un beneficio demostrado en esta indicación.

**Para avanzar se necesita:**
- Revisión de la literatura sobre el uso de corticoides en mucinosis folicular
- Datos del mecanismo de acción y de las advertencias y contraindicaciones del prospecto
- Evaluación de la vía de administración más adecuada (tópica, intralesional o sistémica)
- Estudios clínicos o series de casos que evalúen directamente esta enfermedad

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ISZEMA 1 MG/G EMULSION CUTANEA | Sección con fuente añadida | [ISZEMA 1 MG/G EMULSION CUTANEA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/82969/FT_82969.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

