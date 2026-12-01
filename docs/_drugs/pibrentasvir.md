---
layout: default
title: Pibrentasvir
parent: Evidencia moderada (L3-L4)
nav_order: 635
evidence_level: L4
indication_count: 10
last_modified_at: 2026-11-25
monitor_inn: "pibrentasvir"
predicted_indications: ["hepatitis B virus infection", "HIV infectious disease", "hepatitis E virus infection", "hepatitis A virus infection", "hepatitis, viral, animal", "Omsk hemorrhagic fever", "Kyasanur forest disease", "simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
description: "Pibrentasvir: nueva indicación predicha, Infección por virus de la hepatitis B (hepatitis B virus infection) (nivel de evidencia L4). En España, autorizaciones de la AEMPS: 3 (comercializadas: 2; autorizadas no comercializadas: 1)"
---

# Pibrentasvir
{: .fs-9 }

Nivel de evidencia: **L4** | Indicaciones predichas: **10** 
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

## Pibrentasvir: Infección por virus de la hepatitis B (hepatitis B virus infection)
{: .text-alpha }

## Resumen en Una Frase

Pibrentasvir es un inhibidor de la proteína NS5A del virus de la hepatitis C (VHC), utilizado en combinación con glecaprevir (Maviret) para el tratamiento de la infección crónica por VHC.
El modelo TxGNN predice que podría ser efectivo para **infección por virus de la hepatitis B**, pero **no existen ensayos clínicos** y las **20 publicaciones** asociadas se centran en el VHC, por lo que la predicción carece de respaldo directo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Infección por virus de la hepatitis B (hepatitis B virus infection) |
| Puntaje de Predicción TxGNN | 0.9984 |
| Nivel de Evidencia | L4 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 3; autorizadas no comercializadas: 1) |
| Número de Autorizaciones | 3 (comercializadas: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Pibrentasvir es (traducción no oficial): «Inhibidor de la proteína no estructural 5A». Texto original en inglés: "Nonstructural protein 5A inhibitor" ([ChEMBL CHEMBL3545123 (pibrentasvir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3545123), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, pibrentasvir es un inhibidor de NS5A que se coformula con glecaprevir (inhibidor de la proteasa NS3/4A). Su eficacia en la hepatitis C crónica está bien establecida: los estudios disponibles muestran tasas de respuesta virológica sostenida superiores al 95 %.

Mecanísticamente, el vínculo con la hepatitis B es débil. El VHB es un virus de ADN (hepadnavirus) que se replica por transcripción inversa y no tiene un homólogo de NS5A, por lo que no existe un vínculo mecanístico directo. La puntuación alta del modelo probablemente refleja la proximidad en la red de conocimiento a los nodos de hepatitis C y hepatitis viral, y no una diana compartida.

La única relevancia clínica real es la coinfección VHC/VHB, incluido el riesgo de reactivación del VHB durante el tratamiento con antivirales de acción directa. Esto no equivale a una actividad anti-VHB del fármaco.

Otras predicciones del modelo (VIH, hepatitis E, hepatitis A, flavivirus como la fiebre hemorrágica de Omsk y la enfermedad del bosque de Kyasanur, entre otras) presentan la misma limitación: los ensayos asociados evalúan la curación del VHC, incluso en poblaciones con coinfección por VIH, y no demuestran actividad frente a esas otras enfermedades.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para la infección por el virus de la hepatitis B.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [31981264](https://pubmed.ncbi.nlm.nih.gov/31981264/) | 2020 | Cohorte | J Viral Hepat | Glecaprevir/pibrentasvir en 108 pacientes con VHC y enfermedad renal crónica grave (estadios 4-5) en Taiwán, 8-12 semanas de tratamiento |
| [30982721](https://pubmed.ncbi.nlm.nih.gov/30982721/) | 2019 | Revisión | Lancet Gastroenterol Hepatol | Los antivirales de acción directa han transformado el tratamiento del VHC en niños y adolescentes |
| [35579223](https://pubmed.ncbi.nlm.nih.gov/35579223/) | 2022 | Revisión | Eur J Gen Pract | Diagnóstico y tratamiento simplificado de la hepatitis C crónica |
| [34092970](https://pubmed.ncbi.nlm.nih.gov/34092970/) | 2021 | Revisión | World J Gastroenterol | Manejo de hepatitis virales pediátricas; los avances en VHC contrastan con un tratamiento del VHB aún no curativo |
| [31041789](https://pubmed.ncbi.nlm.nih.gov/31041789/) | 2019 | Revisión | Semin Liver Dis | Retratamiento de pacientes con VHC tras fracaso de antivirales de acción directa |
| [31114957](https://pubmed.ncbi.nlm.nih.gov/31114957/) | 2019 | Revisión | Clin Pharmacokinet | Consideraciones farmacocinéticas y farmacodinámicas de las terapias para el VHC, incluida glecaprevir/pibrentasvir |
| [29369303](https://pubmed.ncbi.nlm.nih.gov/29369303/) | 2018 | Informe de congreso | AIDS Rev | Resumen de la conferencia internacional sobre hepatitis virales 2017, con carga de VHB y VHC |
| [34344581](https://pubmed.ncbi.nlm.nih.gov/34344581/) | 2021 | Reporte de caso | J Infect Chemother | Tratamiento exitoso con glecaprevir/pibrentasvir de una exacerbación de hepatitis C tras un régimen con daratumumab |
| [42127258](https://pubmed.ncbi.nlm.nih.gov/42127258/) | 2026 | Resumen de congreso | Top Antivir Med | CROI 2026: avances en hepatitis B y otras hepatitis virales, sin datos específicos de pibrentasvir |
| [30964552](https://pubmed.ncbi.nlm.nih.gov/30964552/) | 2019 | Estudio de mecanismo | Hepatology | Vías evolutivas de resistencia del VHC a inhibidores de la proteasa |

Toda la literatura se centra en el VHC; ninguna publicación aporta datos de pibrentasvir en hepatitis B.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1171213002 | MAVIRET 50 MG/20 MG GRANULOS RECUBIERTOS EN SOBRE | GRANULOS RECUBIERTOS EN SOBRES | Abbvie Deutschland Gmbh & Co. Kg | Comercializada |
| 1171213001 | MAVIRET 100 MG/40 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Abbvie Deutschland Gmbh & Co. Kg | Comercializada |
| 1171213001IP | MAVIRET 100 MG/40 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Abbvie Deutschland Gmbh & Co. Kg | Autorizada, no comercializada |

Se muestran las 3 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No hay ensayos clínicos para hepatitis B, la literatura se refiere exclusivamente al VHC y no existe un vínculo mecanístico plausible (el VHB carece de homólogo de NS5A). La puntuación elevada del modelo TxGNN (aprendizaje profundo) puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica ni una actividad antiviral real.

**Para avanzar se necesita:**
- Datos in vitro de actividad de pibrentasvir frente al VHB, que hoy no existen
- Datos del mecanismo de acción del fármaco
- Texto de indicaciones y prospecto de AEMPS (advertencias y contraindicaciones) para la evaluación de seguridad
- Si el interés es clínico, centrarse en la coinfección VHC/VHB y en el riesgo de reactivación del VHB durante el tratamiento del VHC, que no constituye un reposicionamiento
- Reevaluar las demás predicciones, en particular la de VIH, que corresponde a tratamiento del VHC en pacientes coinfectados y no a actividad anti-VIH

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL3545123 (pibrentasvir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3545123) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

