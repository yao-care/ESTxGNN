---
layout: default
title: Ozenoxacin
parent: Solo predicción del modelo (L5)
nav_order: 601
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
description: "Ozenoxacin: nueva indicación predicha, Malaria (nivel de evidencia L5). Indicación original: Acné"
monitor_inn: "ozenoxacin"
predicted_indications: ["malaria"]
---

# Ozenoxacin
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

## Ozenoxacino: De Acné a Malaria
{: .text-alpha }

## Resumen en Una Frase

Ozenoxacino es una quinolona tópica no fluorada, originalmente utilizada en crema para el tratamiento de enfermedades cutáneas como el acné (según la base de conocimiento del modelo) y, de acuerdo con su perfil conocido, el impétigo.
El modelo TxGNN predice que podría ser efectivo para **malaria**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; el único sustento es la puntuación del modelo.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Acné (según la base de conocimiento del modelo; el texto de indicación autorizado no está disponible en la licencia) |
| Nueva Indicación Predicha | Malaria |
| Puntaje de Predicción TxGNN | 0,9916 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Ozenoxacin es (traducción no oficial): «Inhibidor de la ADN girasa; inhibidor de la topoisomerasa IV; inhibidor de la ADN topoisomerasa IV». Texto original en inglés: "DNA gyrase inhibitor; Topoisomerase IV inhibitor; DNA topoisomerase IV inhibitor" ([ChEMBL CHEMBL3990047 (ozenoxacin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3990047), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, ozenoxacino es una quinolona no fluorada de uso tópico que inhibe la ADN girasa y la topoisomerasa IV bacterianas, y se emplea en infecciones cutáneas superficiales como el impétigo.

Una relación plausible, aunque no demostrada, es que *Plasmodium* posee en su apicoplasto una ADN girasa de origen procariota, y se ha descrito que quinolonas como el ciprofloxacino la inhiben *in vitro*. Desde ese punto de vista, un antibacteriano que actúe sobre girasas podría tener alguna actividad teórica frente al parásito.

Sin embargo, esta justificación es especulativa. Ozenoxacino está formulado únicamente para uso tópico y tiene una absorción sistémica mínima, por lo que es muy improbable que alcance concentraciones sanguíneas o hepáticas eficaces contra la malaria. La predicción carece, por tanto, de respaldo farmacocinético. La compatibilidad de vías de administración tampoco ha sido evaluada.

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
| 82357 | OZANEX 10 MG/G CREMA | CREMA | Ferrer Internacional S.A. | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

---

<!-- review:begin es-lsmpc-20261225-ozenoxacin-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de OZANEX 10 MG/G CREMA (número de registro 82357), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Ozanex está indicado para el tratamiento a corto plazo del impétigo no ampolloso en adultos, adolescentes, niños y lactantes (de 6 meses de edad y mayores) (ver sección 4.4 y 5.1).
> Se deben tener en cuenta las recomendaciones oficiales sobre el uso adecuado de medicamentos antibacterianos.

Fuente: [OZANEX 10 MG/G CREMA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/82357/FT_82357.html), sección 4.1 Indicaciones terapéuticas; número de registro 82357; ficha técnica actualizada: 2025-11-17; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-ozenoxacin-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

No se registraron interacciones farmacológicas en los datos compilados para este informe.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en una puntuación alta del modelo (nivel de evidencia L5), sin ensayos ni publicaciones. Además, la formulación tópica con absorción sistémica mínima hace muy improbable alcanzar niveles eficaces frente a *Plasmodium*.

**Para avanzar se necesita:**
- Datos de mecanismo de acción confirmados (por ejemplo, desde DrugBank).
- Estudios preclínicos *in vitro* de la actividad de ozenoxacino frente a *Plasmodium* (girasa del apicoplasto).
- Evaluación farmacocinética y de viabilidad de vía de administración sistémica, dado que hoy solo existe la forma tópica.
- Obtención y revisión del prospecto de la AEMPS (advertencias y contraindicaciones) y del texto de indicación autorizada para completar el análisis de seguridad.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL3990047 (ozenoxacin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3990047) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de OZANEX 10 MG/G CREMA | Sección con fuente añadida | [OZANEX 10 MG/G CREMA — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/82357/FT_82357.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

