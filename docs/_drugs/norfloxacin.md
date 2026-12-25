---
layout: default
title: Norfloxacin
parent: Solo predicción del modelo (L5)
nav_order: 575
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "Norfloxacin"
predicted_indications: ["polyclonal hyperviscosity syndrome", "hyperamylasemia", "congenital analbuminemia", "blood group incompatibility", "punctate epithelial keratoconjunctivitis", "premalignant hematological system disease", "diffuse scleroderma", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "septicemic plague"]
description: "Norfloxacin: nueva indicación predicha, Síndrome de hiperviscosidad policlonal (polyclonal hyperviscosity syndrome) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 9 (comercializadas: 4)"
---

# Norfloxacin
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

## Norfloxacin: Síndrome de hiperviscosidad policlonal (polyclonal hyperviscosity syndrome)
{: .text-alpha }

## Resumen en Una Frase

Norfloxacino es una fluoroquinolona antibacteriana, utilizada originalmente para tratar infecciones como las del tracto urinario, la disentería, la fiebre tifoidea y la bronquitis.
El modelo TxGNN predice que podría ser efectivo para el **síndrome de hiperviscosidad policlonal**, pero **no existen ensayos clínicos ni publicaciones** que respalden esta predicción.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Síndrome de hiperviscosidad policlonal (polyclonal hyperviscosity syndrome) |
| Puntaje de Predicción TxGNN | 0.9970 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 4 de 9; revocadas o suspendidas: 5) |
| Número de Autorizaciones | 9 (comercializadas: 4) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Norfloxacin es (traducción no oficial): «Inhibidor de la topoisomerasa IV; inhibidor de la ADN girasa bacteriana». Texto original en inglés: "Topoisomerase IV inhibitor; Bacterial DNA gyrase inhibitor" ([ChEMBL CHEMBL9 (norfloxacin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL9), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, norfloxacino es una fluoroquinolona que inhibe la ADN girasa y la topoisomerasa IV bacterianas, y su eficacia en infecciones bacterianas está bien establecida.

Sin embargo, **no se identifica un vínculo mecanístico plausible** con el síndrome de hiperviscosidad policlonal. El norfloxacino no tiene efecto conocido sobre los niveles de proteínas séricas ni sobre la viscosidad sanguínea. El puntaje alto de TxGNN (0.9970) refleja una predicción del modelo TxGNN (aprendizaje profundo), sin respaldo clínico ni bibliográfico, y debe interpretarse como una hipótesis no sustentada.

Cabe señalar que otras predicciones del modelo con el mismo perfil (hiperamilasemia, analbuminemia congénita, incompatibilidad de grupo sanguíneo, esclerodermia difusa) tampoco cuentan con vínculo mecanístico ni evidencia. Las únicas con plausibilidad indirecta son la queratoconjuntivitis epitelial punteada y la peste septicémica (ambas nivel L4, "pregunta de investigación"), aunque con evidencia limitada y sin datos específicos de norfloxacino en humanos.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 62622 | NORFLOXACINO SANDOZ 400 mg COMPRIMIDOS EFG | COMPRIMIDO RECUBIERTO | Sandoz Farmaceutica S.A. | Comercializada |
| 68627 | NORFLOXACINO CINFA 400 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Cinfa S.A. | Comercializada |
| 63159 | NORFLOXACINO NORMON 400 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO | Laboratorios Normon S.A. | Comercializada |
| 63202 | NORFLOXACINO STADA 400 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorio Stada S.L. | Comercializada |
| 59248 | CHIBROXIN 3 mg/ml COLIRIO EN SOLUCION | COLIRIO EN SOLUCIÓN | Laboratorios Thea S.A. | Suspendida |
| 68626 | NORFLOXACINO PENSA 400 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Towa Pharmaceutical S.A. | Suspendida |
| 56901 | NORFLOXACINO QUALIGEN 400 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Neuraxpharm Spain S.L. | Revocada |
| 62309 | NORFLOXACINO LESVI 400 MG COMPRIMIDOS EFG | COMPRIMIDO RECUBIERTO | Laboratorios Lesvi Sl | Revocada |
| 64083 | NORFLOXACINO DARI PHARMA 400 MG COMPRIMIDOS RECUBIERTOS CON PELÍCULA EFG | COMPRIMIDO RECUBIERTO | Dari Pharma S.L. | Revocada |

Se muestran las 9 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Entre las autorizaciones figura también Chibroxin 3 mg/ml colirio en solución (Laboratorios Thea), de uso oftálmico.

<!-- review:begin es-lic-20261105-norfloxacin-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Nota: se muestran 5 de las 9 autorizaciones vigentes (todas de principio activo único). Entre las no listadas figura Chibroxin 3 mg/ml colirio en solución (Laboratorios Thea), de uso oftálmico." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-norfloxacin-1 -->

<!-- review:begin es-lsmpc-20261225-norfloxacin-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de NORFLOXACINO SANDOZ 400 mg COMPRIMIDOS EFG (número de registro 62622), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Norfloxacino está indicado para el tratamiento de las siguientes infecciones causadas por bacterias aerobias sensibles al norfloxacino (ver secciones 4.2 y 5.1):
> - cistitis aguda no complicada, en esta indicación norfloxacino solo se debe utilizar cuando no se considere apropiado el uso de otros antibacterianos recomendados de forma habitual para el tratamiento de estas infecciones,
> - prostatitis bacteriana,
> - orquiepididimitis, casos causados por Neisseria gonorrhoeae sensible,
> - uretritis incluidos casos causados por Neisseria gonorrhoeae sensible,
> - infecciones del tracto urinario complicadas (excepto pielonefritis complicada),
> - cistitis aguda complicada.

Fuente: [NORFLOXACINO SANDOZ 400 mg COMPRIMIDOS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/62622/FT_62622.html), sección 4.1 Indicaciones terapéuticas; número de registro 62622; ficha técnica actualizada: 2025-06-06; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-norfloxacin-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento** (no proceden del texto del prospecto): síndrome de QT largo (incluido el familiar), torsades de pointes, insuficiencia hepática, enfermedad hepática y cirrosis, enfermedad renal, epilepsia, trastornos psiquiátricos (ansiedad, psicosis, esquizoafectivo, trastorno distímico, entre otros), trombocitopenia, anemia, diabetes mellitus y cetoacidosis diabética, déficit de potasio, neuropatía periférica, tendinitis y otras afecciones tendinosas, y rabdomiólisis.
- **Interacciones farmacológicas**: se identificaron 100 interacciones en total; entre las principales de nivel **mayor** figuran hidrocortisona, dexametasona, betametasona, triamcinolona (corticosteroides, con mayor riesgo de lesión tendinosa), bupropión y clorpropamida. Entre las de nivel moderado destacan antidiabéticos (metformina, pioglitazona, acarbosa, alogliptina, canagliflozina, albiglutida), famotidina, loperamida, ácido acetilsalicílico y sales de calcio.
- Para advertencias y contraindicaciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para el síndrome de hiperviscosidad policlonal se basa únicamente en el modelo (nivel L5), sin ensayos, sin literatura y sin vínculo mecanístico plausible. Además, el perfil de seguridad es relevante (QT, tendones, SNC, hepático y renal).

**Para avanzar se necesita:**
- Un fundamento mecanístico creíble que relacione norfloxacino con la hiperviscosidad sérica (actualmente inexistente).
- Datos del mecanismo de acción y de advertencias/contraindicaciones del prospecto de la AEMPS.
- Si se desea explorar alternativas, priorizar como preguntas de investigación la queratoconjuntivitis epitelial punteada (vía oftálmica, con Chibroxin como formulación existente) y la peste septicémica, teniendo en cuenta que para esta última serían preferibles fluoroquinolonas de mayor exposición sistémica.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "Nota: se muestran 5 de las 9 autorizaciones vigentes (todas de principio activo único)" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL9 (norfloxacin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL9) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de NORFLOXACINO SANDOZ 400 mg COMPRIMIDOS EFG | Sección con fuente añadida | [NORFLOXACINO SANDOZ 400 mg COMPRIMIDOS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/62622/FT_62622.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

