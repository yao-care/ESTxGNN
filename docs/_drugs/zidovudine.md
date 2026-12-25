---
layout: default
title: Zidovudine
parent: Solo predicción del modelo (L5)
nav_order: 865
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
monitor_inn: "Zidovudine"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "obsolete familial combined hyperlipidemia"]
description: "Zidovudine: nueva indicación predicha, Síndrome de inmunodeficiencia adquirida felina (feline acquired immunodeficiency syndrome) (nivel de evidencia L5). Indicación original: No consta en los datos …"
---

# Zidovudine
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

## Zidovudine: Síndrome de inmunodeficiencia adquirida felina (feline acquired immunodeficiency syndrome)
{: .text-alpha }

## Resumen en Una Frase

Zidovudina es un inhibidor nucleosídico de la transcriptasa inversa, utilizado originalmente para tratar la infección por VIH y el SIDA.
El modelo TxGNN predice que podría ser efectivo para el **síndrome de inmunodeficiencia adquirida felina**, una indicación **veterinaria** y no humana.
La respaldan **0 ensayos clínicos** y **20 publicaciones**, todas ellas estudios en animales, observacionales o revisiones.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Síndrome de inmunodeficiencia adquirida felina (feline acquired immunodeficiency syndrome) |
| Puntaje de Predicción TxGNN | 0.9996 |
| Nivel de Evidencia | L5 (solo estudios preclínicos y veterinarios; sin ensayos en humanos) |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 3 de 3) |
| Número de Autorizaciones | 3 (comercializadas: 3) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Zidovudine (traducción no oficial): «La zidovudina es un antirretroviral. […] La zidovudina es un análogo de nucleósido sintético. A nivel intracelular, la zidovudina se fosforila a su metabolito activo 5′-trifosfato, el trifosfato de zidovudina (ZDV-TP). El principal modo de acción del ZDV-TP es la inhibición de la transcriptasa inversa (RT) mediante la terminación de la cadena de ADN tras la incorporación del análogo de nucleótido.» Texto original en inglés: "Zidovudine is an antiretroviral agent. […] Zidovudine is a synthetic nucleoside analogue. Intracellularly, zidovudine is phosphorylated to its active 5′-triphosphate metabolite, zidovudine triphosphate (ZDV-TP). The principal mode of action of ZDV-TP is inhibition of reverse transcriptase (RT) via DNA chain termination after incorporation of the nucleotide analogue." ([DailyMed: Retrovir (zidovudine) prescribing information, ViiV Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6df09f15-b102-431c-adde-d7aeef6f5d84), versión del 2024-11-13; consultado el 2026-11-19). Según el conocimiento general, zidovudina es un análogo de la timidina que actúa como profármaco. Se fosforila en los linfocitos y bloquea la transcriptasa inversa del VIH, lo que detiene la replicación viral.

El virus de la inmunodeficiencia felina (FIV) es un lentivirus cuya transcriptasa inversa es muy parecida a la del VIH. Por eso la inhibición de su replicación es mecanísticamente plausible. Es la misma lógica por la que el gato infectado con FIV se usa como modelo animal del VIH humano.

Los estudios en gatos con FIV (infección natural o experimental) muestran reducciones de la carga viral plasmática y, en algunos casos, mejor función inmunitaria. Sin embargo, la zidovudina no evitó la infección en los modelos de profilaxis. Esta predicción es una extensión veterinaria del mecanismo ya conocido en humanos, no una nueva indicación para personas.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para esta indicación. Esto es esperable, porque se trata de una indicación veterinaria.

---

## Evidencia de Literatura

Se listan las 10 publicaciones más relevantes de las 20 disponibles. No hay ECA en humanos; todas son estudios en gatos, una revisión o series clínicas veterinarias.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [7688949](https://pubmed.ncbi.nlm.nih.gov/7688949/) | 1993 | Estudio animal | Archives of Virology | En gatos infectados con FIV, la zidovudina no evitó la infección, pero redujo significativamente el título viral plasmático a las 2 semanas. No modificó el título en células mononucleares de sangre periférica. |
| [22816032](https://pubmed.ncbi.nlm.nih.gov/22816032/) | 2012 | Comparación clínica en gatos | Viruses | Compara durante un año zidovudina sola o combinada con interferón-α, lamivudina o ácido valproico en gatos con infección natural por FIV. Evalúa carga viral, cociente CD4/CD8 y signos neurológicos. |
| [21723621](https://pubmed.ncbi.nlm.nih.gov/21723621/) | 2011 | Cohorte | Veterinary Immunology and Immunopathology | Estudio de 6 meses en 20 gatos con infección natural, tratados y no tratados. Analiza interacciones inmunoendocrinas (citocinas y ejes hipofisario-adrenal y tiroideo). |
| [8381867](https://pubmed.ncbi.nlm.nih.gov/8381867/) | 1993 | Estudio animal | J Acquir Immune Defic Syndr | La zidovudina profiláctica previno la viremia temprana y el descenso de linfocitos, pero no la infección primaria. |
| [10952586](https://pubmed.ncbi.nlm.nih.gov/10952586/) | 2000 | Estudio animal | Antimicrob Agents Chemother | La terapia antiviral redujo la carga viral, pero no evitó la involución tímica en gatos jóvenes infectados. |
| [7495172](https://pubmed.ncbi.nlm.nih.gov/7495172/) | 1995 | Estudio clínico veterinario | Zentralblatt für Veterinärmedizin A | Tratamiento a largo plazo con AZT (5 mg/kg, 3 veces al día) en gatos FIV-positivos sintomáticos frente a tratamiento sintomático convencional. Incluye datos farmacocinéticos (semivida de 1,5 h). |
| [1363008](https://pubmed.ncbi.nlm.nih.gov/1363008/) | 1992 | Estudio clínico veterinario | Veterinary Immunology and Immunopathology | Evalúa la eficacia terapéutica y los efectos secundarios de AZT y PMEA en gatos con infección natural por FIV o FeLV con síntomas clínicos. |
| [25855689](https://pubmed.ncbi.nlm.nih.gov/25855689/) | 2016 | Seguimiento | Journal of Feline Medicine and Surgery | Seguimiento de terapia antirretroviral a largo plazo (5-6 años) en gatos con FIV, iniciada con zidovudina. |
| [2163339](https://pubmed.ncbi.nlm.nih.gov/2163339/) | 1990 | Estudio de toxicidad animal | Fundamental and Applied Toxicology | Evalúa la toxicidad de la zidovudina (0-60 mg/kg/día) en gatos infectados con FeLV, un modelo de SIDA. Señal de seguridad relevante. |
| [8820595](https://pubmed.ncbi.nlm.nih.gov/8820595/) | 1995 | Revisión | Seminars in Veterinary Medicine and Surgery | Revisión del manejo de gatos infectados por retrovirus. Incluye la zidovudina entre las terapias específicas frente al virus. |

---

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 57486 | RETROVIR 250 mg CAPSULAS DURAS | CÁPSULA DURA | Laboratorios Viiv Healthcare S.L. | Comercializada |
| 69184 | ZIDOVUDINA ALTAN 2 MG/ML SOLUCION PARA PERFUSION | SOLUCIÓN PARA PERFUSIÓN | Altan Pharmaceuticals Sa | Comercializada |
| 64213 | ZIDOVUDINA ACCORD 50 mg/5 ml SOLUCION ORAL EFG | SOLUCIÓN ORAL | Accord Healthcare S.L.U. | Comercializada |

Se muestran las 3 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

---

<!-- review:begin es-lsmpc-20261225-zidovudine-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ZIDOVUDINA ALTAN 2 MG/ML SOLUCION PARA PERFUSION (número de registro 69184), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Zidovudina Altan 2 mg/ml solución para perfusión está indicado para el tratamiento a corto plazo de las manifestaciones graves de la infección producida por el Virus de la Inmunodeficiencia Humana (VIH) en pacientes con Síndrome de Inmunodeficiencia Adquirida (SIDA) que no pueden ser tratados con otras formas orales. Si es posible, Zidovudina Altan 2 mg/ml solución para perfusión no debe utilizarse en monoterapia para esta indicación (ver sección 5.1. Propiedades farmacodinámicas).

Fuente: [ZIDOVUDINA ALTAN 2 MG/ML SOLUCION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/69184/FT_69184.html), sección 4.1 Indicaciones terapéuticas; número de registro 69184; ficha técnica actualizada: 2026-07-08; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-zidovudine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones y condiciones de riesgo (del grafo de conocimiento, no del texto del prospecto)**:
  - Hepáticas: insuficiencia hepática, enfermedad hepática, hígado graso, esteatohepatitis no alcohólica.
  - Renales y urinarias: enfermedad renal, piouréter.
  - Digestivas: pancreatitis, enfermedad de la vesícula biliar.
  - Musculares: miopatía, enfermedades musculares y del músculo esquelético, parálisis periódica familiar, dermatomiositis, miositis.
  - Hematológicas: neutropenia, agranulocitosis, anemia, anemia macrocítica.
  - Metabólicas: hipertrigliceridemia, obesidad (incluida la monogénica), acidosis láctica.
- **Interacciones Farmacológicas**: se identificaron 100 interacciones, de las cuales se muestran las principales:
  - Moderadas: anfotericina B (incluidas las formulaciones de sulfato de colesterilo y complejo lipídico), corticosteroides (betametasona, budesonida, dexametasona, hidrocortisona, prednisolona, prednisona, triamcinolona), estatinas (rosuvastatina, simvastatina), naltrexona y orlistat.
  - Menores: cimetidina y claritromicina.
  - Sin clasificar: pantoprazol, morfina, metformina y omeprazol.
- **Seguridad en gatos**: existe un estudio de toxicidad de zidovudina en gatos infectados con FeLV (PMID 2163339), que debe tenerse en cuenta en cualquier uso veterinario.

Para las advertencias principales, consultar el prospecto de cada producto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La indicación predicha es veterinaria, y la evidencia es exclusivamente preclínica o veterinaria. No hay ensayos clínicos registrados ni estudios en humanos, y los modelos de profilaxis muestran que la zidovudina no evita la infección. Además, existe una señal de toxicidad en gatos. No se justifica avanzar como reposicionamiento para uso humano.

**Para avanzar se necesita:**
- Aclarar si el objetivo es un uso veterinario, que cae fuera del marco regulatorio humano de la AEMPS.
- Obtener el texto de indicaciones, advertencias y contraindicaciones de los prospectos de las tres autorizaciones españolas.
- Completar los datos del mecanismo de acción.
- Si se persigue la vía veterinaria, realizar ensayos controlados en gatos con evaluación de seguridad hematológica.

**Nota adicional:** otras predicciones del modelo para este fármaco, como VIH congénito y complejo relacionado con el SIDA, tienen respaldo de ensayos de Fase 3. Corresponden a usos ya establecidos, no a un reposicionamiento nuevo.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Retrovir (zidovudine) prescribing information, ViiV Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6df09f15-b102-431c-adde-d7aeef6f5d84) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ZIDOVUDINA ALTAN 2 MG/ML SOLUCION PARA PERFUSION | Sección con fuente añadida | [ZIDOVUDINA ALTAN 2 MG/ML SOLUCION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/69184/FT_69184.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

