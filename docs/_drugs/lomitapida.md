---
layout: default
title: Lomitapida
parent: Solo predicción del modelo (L5)
nav_order: 636
evidence_level: L5
indication_count: 9
drugbank_id: DB08827
monitor_inn: "Lomitapide"
predicted_indications: ["marcothrombocytopenia with mitral valve insufficiency", "hereditary thrombocytopenia with normal platelets", "dense granule disease", "transient neonatal thrombocytopenia", "thrombocytopenia", "primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "platelet storage pool deficiency"]
last_modified_at: 2026-12-25
description: "Lomitapida: nueva indicación predicha, Macrotrombocitopenia con insuficiencia de la válvula mitral (marcothrombocytopenia with mitral valve insufficiency) (nivel de evidencia L5)."
---

# Lomitapida
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **9** 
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

## Lomitapida: Macrotrombocitopenia con insuficiencia de la válvula mitral (marcothrombocytopenia with mitral valve insufficiency)
{: .text-alpha }

## Resumen en Una Frase

Lomitapida es un fármaco que inhibe la proteína microsomal de transferencia de triglicéridos (MTP) y reduce el colesterol LDL y las VLDL.
El modelo TxGNN predice que podría ser efectivo para **macrotrombocitopenia con insuficiencia de la válvula mitral (marcothrombocytopenia with mitral valve insufficiency)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Macrotrombocitopenia con insuficiencia de la válvula mitral (marcothrombocytopenia with mitral valve insufficiency) |
| Puntaje de Predicción TxGNN | 0.9992 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 3 de 4; autorizadas no comercializadas: 1) |
| Número de Autorizaciones | 4 (comercializadas: 3) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Lomitapida inhibe la proteína microsomal de transferencia de triglicéridos (MTP). Con ello bloquea el ensamblaje de las lipoproteínas que contienen apoB en el hígado y el intestino, y reduce el LDL-C y las VLDL. Los datos compilados para este informe no incluyen una descripción detallada del mecanismo de acción, por lo que esta descripción se basa en el conocimiento farmacológico general.

No se identifica un vínculo mecanístico creíble entre este mecanismo y la megacariopoyesis, la producción de plaquetas o la patología de la válvula mitral. Por tanto, la predicción debe considerarse solo una hipótesis computacional, sin respaldo biológico ni clínico actual.

La similitud con la indicación original no ha sido evaluada (pendiente), y tampoco se ha evaluado la compatibilidad de vías de administración.

## Otras Predicciones del Modelo

Todas las demás predicciones comparten nivel de evidencia L5, sin ensayos ni literatura, y recomendación Hold:

| Enfermedad predicha | Puntaje TxGNN | Comentario |
|------|------|------|
| Trombocitopenia hereditaria con plaquetas normales (hereditary thrombocytopenia with normal platelets) | 0,9992 | Sin mecanismo plausible que vincule la inhibición de MTP con defectos plaquetarios hereditarios |
| Enfermedad de los gránulos densos (dense granule disease) | 0,9992 | La inhibición de MTP no actúa sobre la biogénesis de orgánulos |
| Trombocitopenia neonatal transitoria (transient neonatal thrombocytopenia) | 0,9992 | Cuadro autolimitado; un hipolipemiante crónico no es racional ni apropiado en neonatos |
| Trombocitopenia (thrombocytopenia) | 0,9988 | Término genérico, predicción poco específica |
| Trastorno primario de liberación plaquetaria (primary release disorder of platelets) | 0,9985 | Sin efecto conocido sobre la activación o secreción plaquetaria |
| Pseudoenfermedad de von Willebrand (pseudo-von Willebrand disease) | 0,9985 | Sin interacción conocida con GPIb-IX-V ni con el factor de von Willebrand |
| Trombastenia de Glanzmann (Glanzmann thrombasthenia) | 0,9976 | No restaura la expresión ni la función de la integrina αIIbβ3 |
| Deficiencia del pool de almacenamiento plaquetario (platelet storage pool deficiency) | 0,9954 | Sin relación con la formación o el almacenamiento de gránulos |

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 113851003 | LOJUXTA 20 MG CAPSULAS DURAS | CÁPSULA DURA | Chiesi Farmaceutici S.P.A. | Comercializada |
| 113851002 | LOJUXTA 10 MG CAPSULAS DURAS | CÁPSULA DURA | Chiesi Farmaceutici S.P.A. | Comercializada |
| 113851001 | LOJUXTA 5 MG CAPSULAS DURAS | CÁPSULA DURA | Chiesi Farmaceutici S.P.A. | Comercializada |
| 113851007 | LOJUXTA 2 MG CAPSULAS DURAS | CÁPSULA DURA | Chiesi Farmaceutici S.P.A. | Autorizada, no comercializada |

Se muestran las 4 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-lomitapida-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de LOJUXTA 5 MG CAPSULAS DURAS (número de registro 113851001), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Lojuxta está indicado como complemento a una dieta baja en grasas y a otros medicamentos hipolipemiantes con o sin aféresis de lipoproteínas de baja densidad (LDL) para el tratamiento de pacientes adultos y pediátricos de 5 años de edad o más con hipercolesterolemia familiar homocigótica (HoFH).
> Se obtendrá la confirmación genética de HoFH, siempre que sea posible. Se deben excluir otras formas de hiperlipoproteinemia primaria y las causas secundarias de la hipercolesterolemia (p. ej., síndrome nefrótico, hipotiroidismo).

Fuente: [LOJUXTA 5 MG CAPSULAS DURAS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/113851001/FT_113851001.html), sección 4.1 Indicaciones terapéuticas; número de registro 113851001; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-lomitapida-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad. No se encontraron interacciones farmacológicas en los datos compilados.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo computacional, sin ensayos clínicos, sin literatura y sin un vínculo mecanístico creíble. Se mantiene en espera.

**Para avanzar se necesita:**
- Obtener el prospecto de AEMPS (advertencias y contraindicaciones) para completar el cribado de seguridad
- Completar los datos del mecanismo de acción
- Un fundamento biológico que conecte la inhibición de MTP con la patología plaquetaria o valvular
- Evidencia preclínica o clínica que estudie directamente esta enfermedad

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de LOJUXTA 5 MG CAPSULAS DURAS | Sección con fuente añadida | [LOJUXTA 5 MG CAPSULAS DURAS — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/113851001/FT_113851001.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

