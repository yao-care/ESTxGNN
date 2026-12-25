---
layout: default
title: Adapaleno
parent: Solo predicción del modelo (L5)
nav_order: 28
evidence_level: L5
indication_count: 1
drugbank_id: DB00210
monitor_inn: "Adapalene"
predicted_indications: ["zinc, elevated plasma"]
last_modified_at: 2026-12-25
description: "Adapaleno: nueva indicación predicha, zinc plasmático elevado (zinc, elevated plasma) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 2 (comercializadas: 2)"
---

# Adapaleno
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

## Adapaleno: zinc plasmático elevado (zinc, elevated plasma)
{: .text-alpha }

## Resumen en Una Frase

Adapaleno es un retinoide de uso tópico que activa de forma selectiva los receptores del ácido retinoico beta y gamma (RAR-beta y RAR-gamma).
El modelo TxGNN predice que podría ser efectivo para **zinc plasmático elevado (zinc, elevated plasma)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata solo de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | zinc plasmático elevado (zinc, elevated plasma) |
| Puntaje de Predicción TxGNN | 0.9951 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 2) |
| Número de Autorizaciones | 2 (comercializadas: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Adapaleno (traducción no oficial): «El adapaleno se une a receptores nucleares específicos del ácido retinoico, pero no se une a la proteína receptora citosólica. Los estudios de perfil bioquímico y farmacológico han demostrado que el adapaleno es un modulador de la diferenciación celular, la queratinización y los procesos inflamatorios.» Texto original en inglés: "Adapalene binds to specific retinoic acid nuclear receptors but does not bind to cytosolic receptor protein. Biochemical and pharmacological profile studies have demonstrated that adapalene is a modulator of cellular differentiation, keratinization, and inflammatory processes." ([DailyMed: Differin (adapalene) prescribing information, Galderma Laboratories, L.P.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a0031324-92a6-4c11-90e2-c2818f7278ec), versión del 2023-12-27; consultado el 2026-12-21). Según la información conocida, el adapaleno es un retinoide tópico que activa de forma selectiva RAR-beta y RAR-gamma.

No se ha validado ningún vínculo mecanístico con la nueva indicación. Una conexión meramente especulativa es que la señalización de los retinoides y el estado de la vitamina A interactúan con la homeostasis del zinc: el zinc es necesario para la síntesis de la proteína de unión al retinol y para el metabolismo del retinol, y los retinoides pueden modular factores de transcripción dependientes de zinc.

Sin embargo, la absorción sistémica del adapaleno tópico es muy baja, por lo que un efecto medible sobre el zinc plasmático es farmacológicamente poco plausible. Además, el "zinc plasmático elevado" es un hallazgo de laboratorio más que una enfermedad bien definida, lo que debilita conceptualmente una indicación terapéutica. El puntaje alto (0,9951) es solo una predicción derivada del modelo y no está respaldado por evidencia clínica ni bibliográfica en los datos compilados.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 61066 | DIFFERINE 1 mg/g GEL | GEL | Laboratorios Galderma S.A. | Comercializada |
| 66158 | DIFFERINE 1 mg/g CREMA | CREMA | Laboratorios Galderma S.A. | Comercializada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-adapaleno-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de DIFFERINE 1 mg/g GEL (número de registro 61066), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento cutáneo del acné vulgar, en el que predominan los comedones, pápulas y pústulas. Differine es apropiado para el tratamiento del acné de la cara, pecho y espalda.

Fuente: [DIFFERINE 1 mg/g GEL — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/61066/FT_61066.html), sección 4.1 Indicaciones terapéuticas; número de registro 61066; ficha técnica actualizada: 2024-05-23; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-adapaleno-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el puntaje del modelo (nivel de evidencia L5), sin ensayos clínicos ni literatura. Además, la baja absorción sistémica del adapaleno tópico y el carácter de hallazgo de laboratorio del "zinc plasmático elevado" hacen poco plausible un beneficio terapéutico.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (MOA) del adapaleno, por ejemplo desde DrugBank
- Prospecto de la AEMPS con advertencias y contraindicaciones, para el cribado de seguridad
- Evidencia preclínica o clínica que vincule el adapaleno con la regulación del zinc plasmático
- Una definición clara de la entidad clínica "zinc plasmático elevado" como objetivo terapéutico

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Differin (adapalene) prescribing information, Galderma Laboratories, L.P.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a0031324-92a6-4c11-90e2-c2818f7278ec) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Differin (adapalene) prescribing information, Galderma Laboratories, L.P.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a0031324-92a6-4c11-90e2-c2818f7278ec) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de DIFFERINE 1 mg/g GEL | Sección con fuente añadida | [DIFFERINE 1 mg/g GEL — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/61066/FT_61066.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

