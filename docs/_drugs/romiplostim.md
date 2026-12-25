---
layout: default
title: Romiplostim
parent: Solo predicción del modelo (L5)
nav_order: 711
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "ROMIPLOSTIM"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "fetal and neonatal alloimmune thrombocytopenia", "Scott syndrome", "hemorrhagic disorder due to a constitutional thrombocytopenia", "bleeding diathesis due to a collagen receptor defect", "platelet-type bleeding disorder", "autosomal dominant macrothrombocytopenia", "Ehlers-Danlos syndrome, fibronectinemic type"]
description: "Romiplostim: nueva indicación predicha, Trastorno primario de liberación plaquetaria (primary release disorder of platelets) (nivel de evidencia L5). Indicación original: No consta en los datos local…"
---

# Romiplostim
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

## Romiplostim: Trastorno primario de liberación plaquetaria (primary release disorder of platelets)
{: .text-alpha }

## Resumen en Una Frase

Romiplostim es un agonista del receptor de trombopoyetina (TPO), utilizado originalmente para aumentar el recuento de plaquetas en la trombocitopenia inmune (púrpura trombocitopénica idiopática) y relacionado con indicaciones como la anemia aplásica.
El modelo TxGNN predice que podría ser efectivo para **trastorno primario de liberación plaquetaria**, pero **no hay ensayos clínicos** y solo **1 publicación** de tipo preclínico/mecanístico, indirecta, que respalde esta dirección.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Trastorno primario de liberación plaquetaria (primary release disorder of platelets) |
| Puntaje de Predicción TxGNN | 1.0000 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 3 de 4; autorizadas no comercializadas: 1) |
| Número de Autorizaciones | 4 (comercializadas: 3) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Romiplostim es un péptido agonista del receptor de trombopoyetina (c-Mpl) que estimula la megacariopoyesis y aumenta la producción de plaquetas. Los datos compilados para este informe no incluyen una descripción detallada del mecanismo de acción, pero su perfil farmacológico como agonista del receptor TPO está bien establecido.

Los trastornos de liberación plaquetaria son defectos **funcionales** (por ejemplo, alteración en la secreción de gránulos), normalmente con recuento plaquetario normal. Aumentar el número de plaquetas no corregiría el defecto de base, por lo que el vínculo mecanístico es débil. La única publicación disponible (PMID 25682608) trata de autoanticuerpos antiplaquetarios que inhiben la formación de proplaquetas en la trombocitopenia inmune, lo que es un nexo indirecto con la producción, no con la disfunción de liberación.

El puntaje alto del modelo probablemente refleja la cercanía en la red del conocimiento con nodos de trombocitopenia, más que una relación terapéutica real. Debe interpretarse con cautela.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [25682608](https://pubmed.ncbi.nlm.nih.gov/25682608/) | 2015 | Preclínico/mecanístico | Haematologica | Los autoanticuerpos antiplaquetarios de pacientes con trombocitopenia inmune inhiben la formación de proplaquetas por los megacariocitos y reducen la producción de plaquetas in vitro. Vínculo indirecto con la indicación predicha. |

---

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 08497001 | NPLATE 250 microgramos POLVO PARA SOLUCION INYECTABLE | POLVO PARA SOLUCIÓN INYECTABLE | Amgen Europe B.V. | Comercializada |
| 08497005 | NPLATE 250 microgramos POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE | POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE | Amgen Europe B.V. | Comercializada |
| 08497007 | NPLATE 500 microgramos POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE | POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE | Amgen Europe B.V. | Comercializada |
| 08497002 | NPLATE 500 microgramos POLVO PARA SOLUCION INYECTABLE | POLVO PARA SOLUCIÓN INYECTABLE | Amgen Europe B.V. | Autorizada, no comercializada |

Se muestran las 4 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Titular de las autorizaciones: Amgen Europe B.V.

---

<!-- review:begin es-lsmpc-20261225-romiplostim-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de NPLATE 250 microgramos POLVO PARA SOLUCION INYECTABLE (número de registro 08497001), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Adultos:
> Nplate está indicado para el tratamiento de la trombocitopenia inmune primaria (PTI) en pacientes adultos que sean refractarios a otros tratamientos (por ejemplo, corticosteroides, inmunoglobulinas) (ver las secciones 4.2 y 5.1).

Fuente: [NPLATE 250 microgramos POLVO PARA SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/08497001/FT_08497001.html), sección 4.1 Indicaciones terapéuticas; número de registro 08497001; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-romiplostim-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 2 registros.
  - **Carfilzomib**: interacción de nivel **Mayor** (fuente: DDInter).
  - **Receptor de trombopoyetina (MPL)**: corresponde a la diana farmacológica del romiplostim (agonista), no a una interacción clínica entre fármacos.

Para advertencias y contraindicaciones, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el puntaje del modelo y en una publicación preclínica indirecta (nivel L5). Además, el mecanismo del fármaco (aumentar el número de plaquetas) no corrige un defecto funcional de liberación plaquetaria.

**Para avanzar se necesita:**
- Datos de eficacia que demuestren un beneficio en trastornos funcionales plaquetarios, o la reorientación hacia trombocitopenias constitucionales o macrotrombocitopenias, donde el mecanismo es más plausible.
- Datos detallados del mecanismo de acción.
- Revisión de las advertencias y contraindicaciones del prospecto de la AEMPS.
- Evaluación de la interacción mayor con carfilzomib.
- Los textos de indicación aprobada de las autorizaciones españolas.

**Nota adicional:** entre las otras predicciones, la trombocitopenia aloinmune fetal y neonatal (puntaje 0,9999, nivel L4) cuenta con literatura indirecta sobre trombocitopenia inmune, pero ninguna sobre esa enfermedad en concreto. Merece considerarse como pregunta de investigación, con dudas abiertas sobre el paso placentario y la seguridad fetal y neonatal.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de NPLATE 250 microgramos POLVO PARA SOLUCION INYECTABLE | Sección con fuente añadida | [NPLATE 250 microgramos POLVO PARA SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/08497001/FT_08497001.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

