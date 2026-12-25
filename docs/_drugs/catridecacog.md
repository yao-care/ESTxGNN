---
layout: default
title: Catridecacog
parent: Solo predicción del modelo (L5)
nav_order: 152
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
description: "Catridecacog: nueva indicación predicha, Trastorno de liberación primaria de las plaquetas (nivel de evidencia L5). Indicación original: Deficiencia de factor XIII, subunidad A"
monitor_inn: "CATRIDECACOG"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia"]
---

# Catridecacog
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **3** 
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

## Catridecacog: De Deficiencia de Factor XIII (subunidad A) a Trastorno primario de liberación plaquetaria
{: .text-alpha }

## Resumen en Una Frase

Catridecacog es el factor XIII de la coagulación recombinante (subunidad A), utilizado originalmente para la deficiencia congénita de la subunidad A del factor XIII.
El modelo TxGNN predice que podría ser efectivo para el **trastorno de liberación primaria de las plaquetas**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Deficiencia de factor XIII, subunidad A |
| Nueva Indicación Predicha | Trastorno de liberación primaria de las plaquetas |
| Puntaje de Predicción TxGNN | 0,9929 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Catridecacog es el factor XIII A-subunidad recombinante, una transglutaminasa que entrecruza la fibrina y estabiliza el coágulo. Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Catridecacog es (traducción no oficial): «Proteína exógena del factor XIII de coagulación». Texto original en inglés: "Coagulation factor XIII exogenous protein" ([ChEMBL CHEMBL2108282 (catridecacog): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108282), CC BY-SA 3.0; consultado el 2026-11-19).

Los trastornos de liberación plaquetaria (defectos de secreción de gránulos) alteran la hemostasia primaria. La suplementación con factor XIII actúa más adelante en la cascada, sobre la estabilidad del coágulo, por lo que no corregiría el defecto de secreción plaquetaria en sí. El vínculo es plausible solo como un efecto adyuvante indirecto sobre la firmeza del coágulo.

El puntaje elevado de TxGNN (0,9929) es únicamente una predicción computacional del modelo TxGNN (deep learning) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica ni una justificación mecanística sólida.

### Otras predicciones del modelo (para referencia)

| Posición | Nueva Indicación Predicha | Puntaje TxGNN | Nivel de Evidencia | Comentario |
|------|------|------|------|------|
| 2 | Enfermedad de pseudo-von Willebrand | 0,9929 | L5 | El defecto está en la interacción plaqueta-VWF (GPIbα con ganancia de función); el factor XIII no lo corrige. Solo un beneficio teórico sobre la estabilidad de la fibrina. |
| 3 | Trombastenia de Glanzmann | 0,9915 | L5 | El defecto es del receptor integrina αIIbβ3; los tratamientos establecidos (transfusión de plaquetas, factor VIIa recombinante) actúan sobre el defecto primario. |

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 12775001 | NOVOTHIRTEEN 2500 UI POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE | POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE | Novo Nordisk A/S | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-catridecacog-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de NOVOTHIRTEEN 2500 UI POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE (número de registro 12775001), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Profilaxis a largo plazo de hemorragias en pacientes con deficiencia congénita de la subunidad A del factor XIII.
> Tratamiento de hemorragias intercurrentes durante la profilaxis regular.
> NovoThirteen se puede utilizar en todos los grupos de edad.

Fuente: [NOVOTHIRTEEN 2500 UI POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/12775001/FT_12775001.html), sección 4.1 Indicaciones terapéuticas; número de registro 12775001; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-catridecacog-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el modelo (L5), sin ensayos ni literatura, y el mecanismo del factor XIII no aborda el defecto primario de estos trastornos plaquetarios; además, falta la información de seguridad del prospecto.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de AEMPS (advertencias y contraindicaciones), requisito previo para cualquier evaluación de seguridad
- Completar los datos del mecanismo de acción (MOA) desde DrugBank
- Revisión sistemática de literatura y de registros de ensayos que respalden el uso en trastornos de función plaquetaria
- Datos preclínicos o de mecanismo que demuestren un beneficio sobre la estabilidad del coágulo en estos trastornos
- Evaluar la compatibilidad de vía de administración y la similitud con la indicación original

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL2108282 (catridecacog): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108282) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de NOVOTHIRTEEN 2500 UI POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE | Sección con fuente añadida | [NOVOTHIRTEEN 2500 UI POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/12775001/FT_12775001.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

