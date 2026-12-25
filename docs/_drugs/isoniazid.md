---
layout: default
title: Isoniazid
parent: Solo predicción del modelo (L5)
nav_order: 432
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
monitor_inn: "isoniazid"
predicted_indications: ["conjunctivitis"]
description: "Isoniazid: nueva indicación predicha, Conjuntivitis (conjunctivitis) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 7 (comercializadas: 7)"
---

# Isoniazid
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

## Isoniazid: Conjuntivitis (conjunctivitis)
{: .text-alpha }

## Resumen en Una Frase

Isoniazida es un fármaco antituberculoso, utilizado originalmente para el tratamiento de la tuberculosis pulmonar.
El modelo TxGNN predice que podría ser efectivo para **conjuntivitis**, pero actualmente no hay ensayos clínicos registrados y las **12 publicaciones** recuperadas son en su mayoría informes de casos o revisiones que no demuestran eficacia.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Conjuntivitis (conjunctivitis) |
| Puntaje de Predicción TxGNN | 0.9936 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 7 de 7) |
| Número de Autorizaciones | 7 (comercializadas: 7) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Isoniazid (traducción no oficial): «La isoniazida inhibe la síntesis de los ácidos micólicos, un componente esencial de la pared celular bacteriana. En concentraciones terapéuticas, la isoniazida es bactericida contra los microorganismos de Mycobacterium tuberculosis intracelulares y extracelulares en crecimiento activo.» Texto original en inglés: "Isoniazid inhibits the synthesis of mycoloic acids, an essential component of the bacterial cell wall. At therapeutic levels isoniazid is bactericidal against actively growing intracellular and extracellular Mycobacterium tuberculosis organisms." ([DailyMed: isoniazid prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6dab7b7b-a3a9-47ef-b423-134bc6970d8b), versión del 2026-09-04; consultado el 2026-11-19). Según la información conocida, la isoniazida es un agente antituberculoso con acción bactericida frente a *Mycobacterium tuberculosis*, mediante la inhibición de la síntesis de ácidos micólicos. Su eficacia en tuberculosis está comprobada.

El único vínculo plausible con la conjuntivitis es indirecto: la enfermedad ocular asociada a la tuberculosis, en concreto la queratoconjuntivitis flictenular (una reacción de hipersensibilidad a antígenos micobacterianos) y la tuberculosis conjuntival primaria. En esos casos la isoniazida trata o previene la infección micobacteriana subyacente, no la conjuntivitis en general.

No hay evidencia de actividad frente a conjuntivitis bacteriana, vírica o alérgica común. El puntaje elevado de TxGNN (0.9936) proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica. Varias de las publicaciones recuperadas tratan de efectos adversos oculares o sistémicos, o de artritis reactiva por BCG, y no respaldan la eficacia.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

<!-- review:begin es-lic-20261124b-isoniazid-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Hay 7 autorizaciones vigentes en total; se muestran las 5 principales." Eliminado: la frase describía cuántas filas mostraba la tabla anterior y repetía el número de autorizaciones. La tabla de Información de Mercado en España se genera desde el 2026-11-24 por programa a partir de los datos de CIMA (AEMPS); las cifras actuales están en el Resumen rápido y bajo la tabla. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261124b-isoniazid-1 -->

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [14253168](https://pubmed.ncbi.nlm.nih.gov/14253168/) | 1965 | Cohorte / profilaxis | Am Rev Respir Dis | Estudio de campo de profilaxis con isoniazida para queratoconjuntivitis flictenular en población esquimal de Alaska; es el estudio más cercano a una señal de eficacia, pero es antiguo y sin resumen disponible |
| [33607832](https://pubmed.ncbi.nlm.nih.gov/33607832/) | 2021 | Reporte de caso y revisión | Medicine | Queratoconjuntivitis flictenular pediátrica asociada a tuberculosis sinonasal primaria |
| [10641112](https://pubmed.ncbi.nlm.nih.gov/10641112/) | 1999 | Serie de casos | Oftalmologia | 28 casos de queratoconjuntivitis tuberculosa, muchos en niños con tuberculosis primaria |
| [14089390](https://pubmed.ncbi.nlm.nih.gov/14089390/) | 1964 | Reporte de caso | Arch Ophthalmol | Tuberculosis primaria de la conjuntiva |
| [5103251](https://pubmed.ncbi.nlm.nih.gov/5103251/) | 1971 | Sin clasificar | Annales d'oculistique | Uso local de isoniazida en tuberculosis ocular (sin resumen disponible) |
| [10084171](https://pubmed.ncbi.nlm.nih.gov/10084171/) | 1999 | Reporte/serie de casos | Rev Rhum (Engl Ed) | Artropatía refractaria tras BCG intravesical; se discute la utilidad de isoniazida (no es conjuntivitis) |
| [1363080](https://pubmed.ncbi.nlm.nih.gov/1363080/) | 1992 | Revisión | Optom Clin | Efectos adversos oculares de fármacos sistémicos; relevante para seguridad, no para eficacia |
| [10084173](https://pubmed.ncbi.nlm.nih.gov/10084173/) | 1999 | Reporte de caso y revisión | Rev Rhum (Engl Ed) | Poliartritis tras BCG intravesical; la conjuntivitis aparece como parte de un síndrome reactivo |
| [12226788](https://pubmed.ncbi.nlm.nih.gov/12226788/) | 2002 | Reporte de caso | Dtsch Med Wochenschr | Artritis reactiva crónica con conjuntivitis tras BCG |
| [8136810](https://pubmed.ncbi.nlm.nih.gov/8136810/) | 1993 | Serie de casos | Rev Rhum (Ed Fr) | Poliartritis en 4 pacientes tratados con BCG intravesical |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 18697 | CEMIDON 60 MG/ML SOLUCIÓN INYECTABLE | SOLUCIÓN INYECTABLE | Chiesi España S.A.U. | Comercializada |
| 63335 | CEMIDON B6 300 MG/50 MG COMPRIMIDOS | COMPRIMIDO | Chiesi España S.A.U. | Comercializada |
| 54213 | RIFINAH 300 MG/150 MG COMPRIMIDOS RECUBIERTOS CON PELÍCULA | COMPRIMIDO RECUBIERTO | Sanofi Aventis S.A. | Comercializada |
| 40689 | CEMIDON B6 150 MG/25 MG COMPRIMIDOS | COMPRIMIDO | Chiesi España S.A.U. | Comercializada |
| 38394 | CEMIDON B6 50 MG/15 MG COMPRIMIDOS | COMPRIMIDO | Chiesi España S.A.U. | Comercializada |
| 58299 | RIFATER COMPRIMIDOS RECUBIERTOS | COMPRIMIDO RECUBIERTO | Sanofi Aventis S.A. | Comercializada |
| 65904 | RIMSTAR COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Sandoz Gmbh | Comercializada |

Se muestran las 7 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-isoniazid-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de CEMIDON 60 MG/ML SOLUCIÓN INYECTABLE (número de registro 18697), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Este medicamento está indicado para:
> - Tratamiento curativo de la tuberculosis activa pulmonar o extrapulmonar.
> - Tratamiento de la primoinfección tuberculosa sintomática.
> - Excepcionalmente, tratamiento de infecciones por mycobacterias atípicas sensibles (sensibilidad determinada por la CMI).

Fuente: [CEMIDON 60 MG/ML SOLUCIÓN INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/18697/FT_18697.html), sección 4.1 Indicaciones terapéuticas; número de registro 18697; ficha técnica actualizada: 2025-08-07; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-isoniazid-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones o precauciones según el grafo de conocimiento** (no proceden del prospecto): insuficiencia hepática y hepatopatías (incluida hepatitis e insuficiencia hepática aguda), porfiria, enfermedad de la vesícula biliar, diabetes mellitus y cetoacidosis diabética, gota, enfermedad del sistema nervioso periférico y neuropatía periférica, abuso/dependencia de sustancias y acetilación lenta.
- **Interacciones farmacológicas**: se identificaron 242 interacciones en total. Entre las mostradas predominan las de nivel moderado, por ejemplo con antidiabéticos (acarbosa, albiglutida, alogliptina, metformina, pioglitazona, canagliflozina, clorpropamida, dapagliflozina), metronidazol, budesonida, vitamina D y derivados (colecalciferol, calcifediol, calcitriol), alosetrón y ácido picosulfúrico. Las interacciones con corticoides (hidrocortisona, triamcinolona, dexametasona, betametasona) son de nivel menor.

Para las advertencias y contraindicaciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el modelo (L4, sin ensayos clínicos) y la literatura es mayoritariamente de casos o de seguridad. El único hallazgo cercano es un estudio de profilaxis de 1965 en queratoconjuntivitis flictenular, que es de origen tuberculoso y no equivale a conjuntivitis en general.

**Para avanzar se necesita:**
- Acotar la indicación a conjuntivitis de origen tuberculoso o queratoconjuntivitis flictenular, en lugar de conjuntivitis general.
- Datos del mecanismo de acción y del texto de indicaciones aprobadas.
- Advertencias y contraindicaciones del prospecto de la AEMPS (dato bloqueante para el cribado de seguridad).
- Revisión crítica del estudio de 1965 y búsqueda de estudios más recientes.
- Evaluación de la compatibilidad de vías de administración (la vía oftálmica no está respaldada por las formas autorizadas).

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: isoniazid prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6dab7b7b-a3a9-47ef-b423-134bc6970d8b) |
| 2026-11-24 | Eliminado: descripción de la tabla anterior y número de autorizaciones | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de CEMIDON 60 MG/ML SOLUCIÓN INYECTABLE | Sección con fuente añadida | [CEMIDON 60 MG/ML SOLUCIÓN INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/18697/FT_18697.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

