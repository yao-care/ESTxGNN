---
layout: default
title: Letrozol
parent: Solo predicción del modelo (L5)
nav_order: 615
evidence_level: L5
indication_count: 4
drugbank_id: DB01006
monitor_inn: "Letrozole"
predicted_indications: ["nipple carcinoma", "Ehrlich tumor carcinoma", "breast fibrocystic disease", "benign mammary dysplasia"]
last_modified_at: 2026-12-25
description: "Letrozol: nueva indicación predicha, carcinoma del pezón (nipple carcinoma) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: al menos 20"
---

# Letrozol
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **4** 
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

## Letrozol: carcinoma del pezón (nipple carcinoma)
{: .text-alpha }

## Resumen en Una Frase

Letrozol es un inhibidor de la aromatasa que reduce la síntesis de estrógenos.
El modelo TxGNN predice que podría ser efectivo para **carcinoma del pezón (nipple carcinoma)**,
pero actualmente no hay ensayos clínicos registrados y solo **7 publicaciones** (casos clínicos y revisiones, ninguna con datos de eficacia de letrozol en esta enfermedad) se relacionan con esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | carcinoma del pezón (nipple carcinoma) |
| Puntaje de Predicción TxGNN | 0.9976 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 14; autorizadas no comercializadas: 1; revocadas o suspendidas: 5) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Letrozol (traducción no oficial): «El crecimiento de algunos cánceres de mama es estimulado o mantenido por los estrógenos. El tratamiento del cáncer de mama que se considera hormonosensible (es decir, positivo para receptores de estrógeno y/o de progesterona o con estado de receptores desconocido) ha incluido diversos intentos de disminuir los niveles de estrógeno (ovariectomía, adrenalectomía, hipofisectomía) o de inhibir los efectos estrogénicos (antiestrógenos y agentes progestacionales). […] El letrozol es un inhibidor competitivo no esteroideo del sistema enzimático de la aromatasa; inhibe la conversión de andrógenos en estrógenos.» Texto original en inglés: "The growth of some cancers of the breast is stimulated or maintained by estrogens. Treatment of breast cancer thought to be hormonally responsive (i.e., estrogen and/or progesterone receptor positive or receptor unknown) has included a variety of efforts to decrease estrogen levels (ovariectomy, adrenalectomy, hypophysectomy) or inhibit estrogen effects (antiestrogens and progestational agents). […] Letrozole is a nonsteroidal competitive inhibitor of the aromatase enzyme system; it inhibits the conversion of androgens to estrogens." ([DailyMed: Femara (letrozole) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=82b77d74-085f-45ac-a7dd-1f5c038bf406), versión del 2026-06-11; consultado el 2026-12-21). Según la información conocida, letrozol es un inhibidor de la aromatasa que suprime la síntesis periférica de estrógenos.

Los carcinomas del pezón y del tejido mamario con receptores hormonales positivos pueden depender de los estrógenos, por lo que la terapia endocrina tiene una lógica biológica coherente. Mecanísticamente, el fármaco podría ser aplicable a esta nueva indicación.

Conviene ser prudente: las publicaciones disponibles son casos clínicos y revisiones sobre presentaciones raras de tumores mamarios (originados en el pezón, mama accesoria, recidiva axilar). La señal refleja en gran parte el uso ya establecido de letrozol en cáncer de mama con receptores hormonales positivos, más que un reposicionamiento genuino. Ninguno de los estudios citados evalúa directamente letrozol en el carcinoma del pezón, por lo que el nivel de evidencia se limita a L5.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [33120755](https://pubmed.ncbi.nlm.nih.gov/33120755/) | 2020 | Cohorte/Retrospectivo (relevancia indirecta) | Medicine | Caso sobre terapia endocrina neoadyuvante en carcinoma neuroendocrino mamario poco diferenciado; el efecto en esta enfermedad no está claro |
| [41607681](https://pubmed.ncbi.nlm.nih.gov/41607681/) | 2026 | Caso clínico/Revisión | Clinical Case Reports | Carcinoma papilar sólido in situ originado en el pezón; evidencia limitada sobre diagnóstico y tratamiento estandarizados |
| [34495428](https://pubmed.ncbi.nlm.nih.gov/34495428/) | 2021 | Caso clínico/Revisión | Surgical Case Reports | Cáncer de mama accesoria en la región inframamaria, caso extremadamente raro |
| [39682607](https://pubmed.ncbi.nlm.nih.gov/39682607/) | 2024 | Caso clínico | Diagnostics (Basel) | Cáncer de mama accesoria inframamaria metastásico sincrónico con cáncer de mama ipsilateral |
| [40395253](https://pubmed.ncbi.nlm.nih.gov/40395253/) | 2025 | Caso clínico | Cureus | Recidiva axilar inusual en cáncer de mama con secreción sanguinolenta por el pezón |
| [42040393](https://pubmed.ncbi.nlm.nih.gov/42040393/) | 2026 | Caso clínico | Clinical Case Reports | Carcinoma de células altas de mama con polaridad invertida y mutación IDH1 R132 (relevancia indirecta) |
| [42416948](https://pubmed.ncbi.nlm.nih.gov/42416948/) | 2026 | Caso clínico | Cureus | Carcinoma lobulillar in situ florido: hallazgos de imagen en ecografía (relevancia indirecta) |
| [42305961](https://pubmed.ncbi.nlm.nih.gov/42305961/) | 2026 | Caso clínico | Frontiers in Medicine | Tríada de neoplasias sincrónicas: cáncer de mama accesoria, carcinoma papilar de tiroides y papiloma nasal inflamatorio (relevancia indirecta) |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 72124 | LETROZOL ALTER 2,5 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Alter S.A. | Comercializada |
| 61628 | FEMARA 2,5 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Novartis Farmaceutica S.A. | Comercializada |
| 70995 | LETROZOL TECNIGEN 2,5 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Tecnimede España Industria Farmaceutica S.A. | Comercializada |
| 70933 | LETROZOL SANDOZ 2,5 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Sandoz Farmaceutica S.A. | Comercializada |
| 85626 | LETROZOL AUROVITAS 2,5 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Eugia Pharma (Malta) Limited | Comercializada |
| 303848-10-2001 | FEMARA 2,5 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Novartis Hellas S.A.C.I. | Comercializada |
| 62079 | LOXIFAN 2,5 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Novartis Farmaceutica S.A. | Comercializada |
| 72125 | LETROZOL CINFA 2,5 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Cinfa S.A. | Comercializada |
| 30384-08-10-2001IP1 | FEMARA 2,5 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Novartis Hellas S.A.C.I. | Comercializada |
| 837871425042018 | FEMARA 2,5 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Novartis Hellas S.A.C.I. | Comercializada |

Se muestran 10 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-letrozol-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de LETROZOL TEVA-RATIOPHARM 2,5 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG (número de registro 72500), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> - Tratamiento adyuvante del cáncer de mama temprano invasivo con receptor hormonal positivo en mujeres posmenopáusicas.
> - Tratamiento adyuvante de continuación del cáncer de mama invasivo hormonodependiente en mujeres posmenopáusicas que hayan recibido con anterioridad una terapia adyuvante estándar con tamoxifeno durante 5 años.

Fuente: [LETROZOL TEVA-RATIOPHARM 2,5 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/72500/FT_72500.html), sección 4.1 Indicaciones terapéuticas; número de registro 72500; ficha técnica actualizada: 2026-09-30; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-letrozol-1 -->

## Citotoxicidad

Letrozol es un fármaco antineoplásico, pero no se dispone de datos de citotoxicidad en los datos compilados. Consultar las advertencias y precauciones del prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existen ensayos clínicos y las publicaciones disponibles son casos clínicos y revisiones que no evalúan directamente letrozol en el carcinoma del pezón. El puntaje alto del modelo (0,9976) no basta por sí solo para respaldar un avance.

**Para avanzar se necesita:**
- Obtener las advertencias y contraindicaciones del prospecto de la AEMPS (laguna de datos bloqueante para el cribado de seguridad)
- Completar los datos del mecanismo de acción desde DrugBank
- Revisar series de casos o estudios que evalúen directamente terapia endocrina con letrozol en carcinoma del pezón, según estado de receptores hormonales
- Valorar la pregunta de investigación frente al uso ya establecido en cáncer de mama con receptores hormonales positivos, para distinguir reposicionamiento genuino de indicación existente

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Femara (letrozole) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=82b77d74-085f-45ac-a7dd-1f5c038bf406) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Femara (letrozole) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=82b77d74-085f-45ac-a7dd-1f5c038bf406) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de LETROZOL TEVA-RATIOPHARM 2,5 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | Sección con fuente añadida | [LETROZOL TEVA-RATIOPHARM 2,5 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/72500/FT_72500.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

