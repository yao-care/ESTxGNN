---
layout: default
title: Dienogest
parent: Solo predicción del modelo (L5)
nav_order: 248
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Dienogest: nueva indicación predicha, Amenorrea (nivel de evidencia L5). Indicación original: No disponible en los datos de las autorizaciones"
monitor_inn: "DIENOGEST"
predicted_indications: ["amenorrhea (disease)", "primary ovarian failure", "breast fibrocystic disease", "isolated growth hormone deficiency", "symptomatic form of fragile X syndrome in female carrier", "blepharophimosis-epicanthus inversus-ptosis", "hypogonadotropic hypogonadism with or without anosmia", "partial trisomy/tetrasomy of the short arm of chromosome 5", "blepharophimosis-epicanthus inversus-ptosis due to 3q23 rearrangement syndrome", "partial trisomy/tetrasomy of the short arm of chromosome 18"]
---

# Dienogest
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

## Dienogest: De Indicación No Especificada en la Ficha a Amenorrea
{: .text-alpha }

## Resumen en Una Frase

Dienogest es un progestágeno selectivo comercializado en España en comprimidos de 2 mg; en los datos compilados no figura el texto de la indicación aprobada, aunque la literatura lo describe como tratamiento hormonal de la endometriosis.
El modelo TxGNN predice que podría ser efectivo para **amenorrea**, pero la amenorrea es en realidad un efecto farmacológico esperado del fármaco y no una enfermedad que trate.
La evidencia es indirecta: **0 ensayos clínicos** y **7 publicaciones** (revisiones, una cohorte retrospectiva y casos clínicos), ninguna que demuestre eficacia en esta indicación.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los datos de las autorizaciones (el texto de indicación está vacío en las 7 licencias) |
| Nueva Indicación Predicha | Amenorrea |
| Puntaje de Predicción TxGNN | 0,9971 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 6 de 8; autorizadas no comercializadas: 2) |
| Número de Autorizaciones | 8 (comercializadas: 6) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Dienogest es (traducción no oficial): «Desconocido». Texto original en inglés: "Unknown" ([ChEMBL CHEMBL1201864 (dienogest): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201864), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, dienogest es un progestágeno de cuarta generación con fuerte efecto sobre el endometrio y actividad antiovulatoria y antigonadotrópica. Provoca atrofia endometrial y decidualización, y por ello a menudo induce amenorrea.

Esta relación explica el alto puntaje del modelo, pero invierte el sentido clínico: la amenorrea es un efecto esperado del tratamiento (y figura entre sus efectos adversos), no una enfermedad que el fármaco cure. No hay respaldo para usar dienogest en la amenorrea patológica, por ejemplo como terapia de privación de progestágeno o de protección endometrial en estados hipoestrogénicos. Además, un progestágeno no restablecería la menstruación en la mayoría de las causas de amenorrea.

En conclusión, el vínculo mecanístico es plausible solo en el sentido de supresión menstrual. El puntaje de 0,9971 debe interpretarse con cautela y probablemente refleja proximidad en la red de conocimiento.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [39090694](https://pubmed.ncbi.nlm.nih.gov/39090694/) | 2024 | Revisión sistemática/Metaanálisis | BMC Pharmacol Toxicol | Resume los eventos adversos de dienogest en endometriosis y adenomiosis, donde es opción de primera línea para el dolor pélvico |
| [29161960](https://pubmed.ncbi.nlm.nih.gov/29161960/) | 2018 | Cohorte retrospectiva | Reprod Sci | 514 mujeres con endometrioma tratadas con dienogest 2 mg/día; evalúa eficacia, seguridad y recurrencia más allá de 12 meses |
| [34405378](https://pubmed.ncbi.nlm.nih.gov/34405378/) | 2022 | Revisión | Rev Endocr Metab Disord | Tratamientos hormonales de la endometriosis y su base endocrina (dependencia de estrógenos y resistencia a progesterona) |
| [41329046](https://pubmed.ncbi.nlm.nih.gov/41329046/) | 2026 | Estudio farmacodinámico/endometrial | Eur J Contracept Reprod Health Care | Evidencia adicional del uso de dienogest 2 mg en endometriosis; los tratamientos buscan inducir amenorrea e hipoestrogenismo |
| [40543564](https://pubmed.ncbi.nlm.nih.gov/40543564/) | 2025 | Revisión | J Pediatr Adolesc Gynecol | Visualización avanzada de anomalías müllerianas para diagnóstico y planificación quirúrgica; relación solo indirecta |
| [34918698](https://pubmed.ncbi.nlm.nih.gov/34918698/) | 2021 | Reporte de caso | Medicine | Tumor de células de la granulosa ovárico en una paciente con síndrome de ovario poliquístico; relación solo indirecta |
| [42438810](https://pubmed.ncbi.nlm.nih.gov/42438810/) | 2026 | Reporte de caso | JCEM Case Rep | Hiperparatiroidismo primario desenmascarado tras cambios en la dinámica estrogénica con dienogest |

Ninguna publicación evalúa dienogest como tratamiento de la amenorrea.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 84765 | DIENOGEST ARISTO 2 MG COMPRIMIDOS EFG | COMPRIMIDO | Aristo Pharma Gmbh | Comercializada |
| 85463 | ADIENOCARE 2 MG COMPRIMIDOS EFG | COMPRIMIDO | Procare Health Iberia S.L. | Comercializada |
| 84820 | ENDOVELLE 2 MG COMPRIMIDOS EFG | COMPRIMIDO | Exeltis Healthcare S.L. | Comercializada |
| 84015 | DIMETRIO 2 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Cinfa S.A. | Comercializada |
| 71929 | VISANNETTE 2 mg COMPRIMIDOS | COMPRIMIDO | Bayer Hispania S.L. | Comercializada |
| 84833 | ZAFRIL 2 MG COMPRIMIDOS EFG | COMPRIMIDO | Gedeon Richter Plc. | Comercializada |
| 89468 | DIENOGEST ADALVO 2 MG COMPRIMIDOS EFG | COMPRIMIDO | Adalvo Limited | Autorizada, no comercializada |
| 91481 | DIMETRIO 2 MG COMPRIMIDOS EFG | COMPRIMIDO | Laboratorios Cinfa S.A. | Autorizada, no comercializada |

Se muestran las 8 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Todas las autorizaciones son de monofármaco.

<!-- review:begin es-lic-20261124b-dienogest-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Hay 7 autorizaciones vigentes en total, todas de monofármaco; se muestran las 5 principales." Corregido: se elimina la descripción de las filas de la tabla anterior y el número de autorizaciones; se conserva el resto del contenido. La tabla de Información de Mercado en España se genera desde el 2026-11-24 por programa a partir de los datos de CIMA (AEMPS); las cifras actuales están en el Resumen rápido y bajo la tabla. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261124b-dienogest-1 -->

<!-- review:begin es-lsmpc-20261225-dienogest-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ZAFRIL 2 MG COMPRIMIDOS EFG (número de registro 84833), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento de la endometriosis.

Fuente: [ZAFRIL 2 MG COMPRIMIDOS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/84833/FT_84833.html), sección 4.1 Indicaciones terapéuticas; número de registro 84833; ficha técnica actualizada: 2026-06-12; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-dienogest-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones sugeridas por el grafo de conocimiento** (relaciones fármaco-enfermedad de TxGNN, no texto del prospecto): hipertensión, epilepsia, trastornos de ansiedad, porfiria, enfermedad renal, enfermedad hepática, enfermedad de la vesícula biliar, hipotiroidismo, lupus eritematoso sistémico, asma, diabetes mellitus, hipertrigliceridemia, hipercalcemia, carcinoma de mama femenino y tromboflebitis.
- **Interacciones farmacológicas**: se identificaron 37 interacciones, de las cuales se muestran 20. Las de nivel **mayor** incluyen sugammadex, griseofulvina, bexaroteno, brigatinib, dabrafenib y encorafenib. Hay varias de nivel moderado (por ejemplo linaclotida, metreleptina, prucaprida, miltefosina, adalimumab, anakinra, cladribina) y una menor (etanol).
- **Señales de la literatura**: un reporte de caso describe hiperparatiroidismo primario desenmascarado tras iniciar dienogest, y la amenorrea figura entre los efectos adversos esperados.

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La amenorrea es un efecto esperado de dienogest, no una indicación terapéutica, y no hay ensayos clínicos ni literatura que respalden su eficacia en amenorrea patológica. El alto puntaje de TxGNN (0,9971) probablemente refleja proximidad en la red y no utilidad clínica; el nivel de evidencia es L4.

**Para avanzar se necesita:**
- Obtener el texto de indicaciones, advertencias y contraindicaciones de los prospectos de la AEMPS (hoy vacíos).
- Completar los datos del mecanismo de acción desde DrugBank.
- Aclarar si la hipótesis es tratar amenorrea patológica (p. ej., protección endometrial) y no la amenorrea como efecto del fármaco.
- Si se persigue, diseñar estudios preclínicos o piloto que definan la población y el beneficio frente a los tratamientos estándar.
- Valorar las demás predicciones: *enfermedad fibroquística de mama* (L4, con una única revisión indirecta) merece seguimiento como pregunta de investigación; el resto carece de evidencia y de vínculo mecanístico plausible.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL1201864 (dienogest): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201864) |
| 2026-11-24 | Eliminado: descripción de la tabla anterior y número de autorizaciones; se conserva el resto | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ZAFRIL 2 MG COMPRIMIDOS EFG | Sección con fuente añadida | [ZAFRIL 2 MG COMPRIMIDOS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/84833/FT_84833.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

