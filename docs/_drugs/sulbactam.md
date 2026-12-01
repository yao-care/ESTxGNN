---
layout: default
title: Sulbactam
parent: Solo predicción del modelo (L5)
nav_order: 749
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "sulbactam"
predicted_indications: ["bacterial arthritis"]
description: "Sulbactam: nueva indicación predicha, Artritis bacteriana (bacterial arthritis) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 1 (comercializadas: 0; autorizadas no comercializadas: 1)"
---

# Sulbactam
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

## Sulbactam: Artritis bacteriana (bacterial arthritis)
{: .text-alpha }

## Resumen en Una Frase

Sulbactam es un inhibidor irreversible de las betalactamasas, utilizado junto con ampicilina en infecciones bacterianas como las causadas por *Staphylococcus aureus* y *Escherichia coli*, así como en colangitis.
El modelo TxGNN predice que podría ser efectivo para **artritis bacteriana**,
pero actualmente **no hay ensayos clínicos registrados** y existen **20 publicaciones** de apoyo, la mayoría de baja calidad (informes de caso, estudios in vitro y estudios antiguos).

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Artritis bacteriana (bacterial arthritis) |
| Puntaje de Predicción TxGNN | 0.9979 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Autorizado pero no comercializado (registros: 1) |
| Número de Autorizaciones | 1 (comercializadas: 0) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para ampicillin and sulbactam (combinación que contiene Sulbactam) (traducción no oficial): «En estudios bioquímicos con sistemas bacterianos libres de células se ha demostrado que una amplia variedad de betalactamasas presentes en microorganismos resistentes a las penicilinas y las cefalosporinas son inhibidas de forma irreversible por el sulbactam. Aunque el sulbactam por sí solo posee escasa actividad antibacteriana útil, excepto frente a las Neisseriaceae, los estudios con organismos enteros han demostrado que el sulbactam restablece la actividad de la ampicilina frente a cepas productoras de betalactamasas.» Texto original en inglés: "A wide range of beta-lactamases found in microorganisms resistant to penicillins and cephalosporins have been shown in biochemical studies with cell free bacterial systems to be irreversibly inhibited by sulbactam. Although sulbactam alone possesses little useful antibacterial activity except against the Neisseriaceae, whole organism studies have shown that sulbactam restores ampicillin activity against beta-lactamase producing strains." ([DailyMed: ampicillin and sulbactam prescribing information, Avenacy, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4446d4c8-056d-4bc3-8f58-21255b063398), versión del 2026-11-12; consultado el 2026-11-19). Según la información conocida, sulbactam es un inhibidor irreversible de las betalactamasas que, además, tiene actividad intrínseca frente a *Acinetobacter baumannii* mediante la unión a proteínas de unión a penicilina (PBP).

<!-- review:begin es-lic-20261105-sulbactam-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Según la información conocida, sulbactam es un inhibidor irreversible de las betalactamasas que, además, tiene actividad intrínseca frente a *Acinetobacter baumannii* mediante la unión a proteínas de unión a penicilina (PBP). En el producto comercializado en España se presenta combinado con ampicilina." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-sulbactam-1 -->

La combinación amplía la cobertura de la ampicilina a *S. aureus*, *E. coli* y anaerobios productores de betalactamasas. Estos son patógenos frecuentes en la artritis séptica y en las infecciones óseas y articulares. Por ello, la predicción es una extensión plausible del espectro antibacteriano ya conocido, y no implica un mecanismo nuevo.

Conviene subrayar que el puntaje elevado de TxGNN es solo una predicción computacional, y que el vínculo mecanístico se infiere de la farmacología general de la clase, no de datos específicos del fármaco.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Se muestran las publicaciones más relevantes para sulbactam/ampicilina en infecciones osteoarticulares (no se identificaron ECA de calidad moderna).

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [2677956](https://pubmed.ncbi.nlm.nih.gov/2677956/) | 1989 | Estudio prospectivo aleatorizado | Pediatr Infect Dis J | Ampicilina/sulbactam vs. ceftriaxona en niños con infecciones de tejidos blandos y esqueléticas (incluye 11 casos de artritis supurativa y 9 de osteomielitis) |
| [3026009](https://pubmed.ncbi.nlm.nih.gov/3026009/) | 1986 | Estudio abierto aleatorizado | Rev Infect Dis | Sulbactam/ampicilina vs. cefotaxima en infecciones graves de tejidos blandos, óseas y articulares (13 vs. 9 pacientes); curación o mejoría clínica en los 13 pacientes del grupo de sulbactam/ampicilina |
| [3026018](https://pubmed.ncbi.nlm.nih.gov/3026018/) | 1986 | Estudio clínico | Rev Infect Dis | Tratamiento secuencial con sulbactam/ampicilina parenteral y sultamicilina oral en 9 niños con osteomielitis o artritis séptica; patógenos identificados sensibles a la combinación |
| [3252119](https://pubmed.ncbi.nlm.nih.gov/3252119/) | 1988 | Ensayo clínico | Mikrobiyol Bul | 84 pacientes con infecciones diversas tratados con ampicilina/sulbactam parenteral, incluidos 5 con artritis séptica y osteomielitis |
| [1745624](https://pubmed.ncbi.nlm.nih.gov/1745624/) | 1991 | Comparación in vitro y revisión | Pharmacotherapy | Compara ampicilina-sulbactam con ticarcilina-clavulánico: extiende el espectro a *Enterobacteriaceae*, *H. influenzae*, estafilococos y *B. fragilis* |
| [9263167](https://pubmed.ncbi.nlm.nih.gov/9263167/) | 1997 | Reporte de caso | J Rheumatol | Artritis por *Pasteurella multocida* tras mordedura de gato, tratada con ampicilina/sulbactam con resolución de la infección |
| [36804370](https://pubmed.ncbi.nlm.nih.gov/36804370/) | 2023 | Revisión | Int J Antimicrob Agents | Uso fuera de indicación frente a recomendaciones formales de antibióticos en infecciones por bacterias multirresistentes |
| [39193962](https://pubmed.ncbi.nlm.nih.gov/39193962/) | 2024 | Cohorte | Clin Lab | Distribución de patógenos y resistencia antimicrobiana en infecciones osteoarticulares en menores de cuatro años |
| [36550469](https://pubmed.ncbi.nlm.nih.gov/36550469/) | 2022 | Reporte de caso | BMC Infect Dis | Artritis séptica por *Ureaplasma parvum* con hiperamonemia |
| [36533253](https://pubmed.ncbi.nlm.nih.gov/36533253/) | 2022 | Reporte de caso | Infect Drug Resist | Artritis recurrente de tobillo por *Brucella melitensis* |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 88957 | AMPICILINA/SULBACTAM REIWA HEALTHCARE 1 G/0,5 G POLVO PARA SOLUCION INYECTABLE Y PARA PERFUSION EFG | POLVO PARA SOLUCIÓN INYECTABLE Y PARA PERFUSIÓN | Reiwa Healthcare S.L. | Autorizada, no comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no proviene del prospecto)**: enfermedad renal, piouréter, colitis por *Clostridium difficile*, enterocolitis necrosante perinatal, mononucleosis infecciosa y síndrome de infección crónica por virus de Epstein-Barr.

No se dispone de datos de interacciones farmacológicas. Consultar el prospecto para obtener información de seguridad completa.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción es mecanísticamente coherente y el puntaje de TxGNN es muy alto, pero la evidencia se limita a estudios pequeños y antiguos, informes de caso y datos in vitro, sin ensayos clínicos registrados (nivel L4). Además, faltan los datos de seguridad del prospecto, lo que impide avanzar al cribado de seguridad.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de AEMPS (advertencias y contraindicaciones), así como el texto de la indicación aprobada
- Completar los datos del mecanismo de acción
- Revisar sistemáticamente la literatura sobre ampicilina/sulbactam en artritis séptica y evaluar la necesidad de ensayos clínicos
- Evaluar la sensibilidad de los patógenos locales y el ajuste de dosis en insuficiencia renal
- Confirmar la compatibilidad de la vía de administración y la similitud con la indicación original

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "En el producto comercializado en España se presenta combinado con ampicilina" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: ampicillin and sulbactam prescribing information, Avenacy, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4446d4c8-056d-4bc3-8f58-21255b063398) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

