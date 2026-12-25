---
layout: default
title: Conestat Alfa
parent: Solo predicción del modelo (L5)
nav_order: 207
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
monitor_inn: "CONESTAT ALFA"
predicted_indications: ["serpinopathy with toxic serpin polymerization", "primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "Scott syndrome", "hemorrhagic disorder due to a constitutional thrombocytopenia", "bleeding diathesis due to a collagen receptor defect", "fetal and neonatal alloimmune thrombocytopenia"]
description: "Conestat Alfa: nueva indicación predicha, Serpinopathy with toxic serpin polymerization (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 2 (comercializadas: 0; autorizadas no comercializadas: 2)"
---

# Conestat Alfa
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **8** 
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

## Conestat Alfa: Serpinopathy with toxic serpin polymerization
{: .text-alpha }

## Resumen en Una Frase

Conestat alfa es un inhibidor de la C1 esterasa humano recombinante, utilizado originalmente para el tratamiento del angioedema hereditario.
El modelo TxGNN predice que podría ser efectivo para **Deficiencia de C1 inhibidor**, con **4 ensayos clínicos** registrados (3 directamente relevantes) y **9 publicaciones** que respaldan esta dirección. Cabe señalar que esta predicción coincide con la indicación original del fármaco, por lo que no constituye un caso de reposicionamiento propiamente dicho.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Serpinopathy with toxic serpin polymerization |
| Puntaje de Predicción TxGNN | 1.0000 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Autorizado pero no comercializado (registros: 2) |
| Número de Autorizaciones | 2 (comercializadas: 0) |
| Decisión Recomendada | Proceed with Guardrails |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Conestat Alfa es (traducción no oficial): «Proteína exógena del inhibidor de la proteasa C1 plasmática». Texto original en inglés: "Plasma protease C1 inhibitor exogenous protein" ([ChEMBL CHEMBL2108350 (conestat alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108350), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, conestat alfa es una forma recombinante del inhibidor de C1 esterasa humano (C1-INH), producida en conejos transgénicos. Su mecanismo está bien establecido en la literatura: repone el inhibidor deficiente o disfuncional y restablece el control de las vías del complemento, de contacto y de calicreína-cinina.

La deficiencia de C1 inhibidor es la causa del angioedema hereditario de tipo I/II. Al restablecer la actividad de C1-INH se reduce la generación de bradicinina, mediador principal de la inflamación y el edema característicos de los ataques. Por ello, la indicación predicha y la original describen en esencia la misma enfermedad.

Por tanto, la alta puntuación de TxGNN refleja una asociación ya conocida y respaldada por ensayos de Fase 3, no un hallazgo nuevo. El modelo también propone otras nueve indicaciones (trastornos plaquetarios, serpinopatías, etc.); ninguna cuenta con ensayos ni literatura, y no se identifica un vínculo mecanístico plausible, por lo que quedan en espera (Hold).

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00262301](https://clinicaltrials.gov/study/NCT00262301) | Fase 3 | Completado | 75 | ECA doble ciego controlado con placebo de eficacia y seguridad en ataques agudos de angioedema hereditario |
| [NCT00225147](https://clinicaltrials.gov/study/NCT00225147) | Fase 2/3 | Completado | 77 | ECA doble ciego controlado con placebo de seguridad, eficacia y farmacocinética/farmacodinamia en ataques agudos |
| [NCT02247739](https://clinicaltrials.gov/study/NCT02247739) | Fase 2 | Completado | 32 | ECA cruzado de 3 períodos controlado con placebo sobre profilaxis de ataques de angioedema |
| [NCT04414631](https://clinicaltrials.gov/study/NCT04414631) | Fase 2 | Terminado | 80 | Prevención de COVID-19 grave en pacientes hospitalizados; no relacionado con esta indicación |

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [30021471](https://pubmed.ncbi.nlm.nih.gov/30021471/) | 2018 | ECA / revisión de ECA | Expert Rev Clin Immunol | Conestat alfa como profilaxis para prevenir ataques en adultos y adolescentes con angioedema hereditario |
| [22946752](https://pubmed.ncbi.nlm.nih.gov/22946752/) | 2012 | Revisión | BioDrugs | Eficacia en ataques de angioedema evaluada en dos ECA doble ciego controlados con placebo |
| [23420425](https://pubmed.ncbi.nlm.nih.gov/23420425/) | 2013 | Revisión sistemática | Pneumonol Alergol Pol | Comparación de conestat alfa, C1-INH humano e icatibant en ataques agudos |
| [24801469](https://pubmed.ncbi.nlm.nih.gov/24801469/) | 2014 | Cohorte | Allergy Asthma Proc | Tratamiento domiciliario de 65 episodios en dos pacientes; perfil de eficacia y seguridad en condiciones reales |
| [24556385](https://pubmed.ncbi.nlm.nih.gov/24556385/) | 2014 | Cohorte | Eur J Dermatol | Uso en pacientes con ataques frecuentes o resistentes de angioedema hereditario o adquirido |
| [29357215](https://pubmed.ncbi.nlm.nih.gov/29357215/) | 2018 | Revisión | Skin Therapy Lett | Nuevos tratamientos, incluida la forma recombinante de C1-INH y fármacos dirigidos a la vía calicreína-cinina |
| [23776358](https://pubmed.ncbi.nlm.nih.gov/23776358/) | 2010 | Revisión | Appl Clin Genet | Avances en el tratamiento de ataques abdominales y faciales con C1-INH |
| [19093699](https://pubmed.ncbi.nlm.nih.gov/19093699/) | 2008 | Revisión | Drugs | Opciones de manejo actuales y emergentes del angioedema hereditario en EE. UU. |
| [39675680](https://pubmed.ncbi.nlm.nih.gov/39675680/) | 2025 | Cohorte | J Allergy Clin Immunol | Respuesta clínica y vías del transcriptoma sanguíneo antes y después del tratamiento de pródromos frente a ataques activos |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 110641002 | RUCONEST 2100 U POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE | POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE | Pharming Group N.V. | Autorizada, no comercializada |
| 110641001 | RUCONEST 2100 U POLVO PARA SOLUCION INYECTABLE | POLVO PARA SOLUCIÓN INYECTABLE | Pharming Group N.V. | Autorizada, no comercializada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

Las autorizaciones de la tabla son de tipo monofármaco y su titular es Pharming Group N.V.

<!-- review:begin es-lic-20261201s-conestat_alfa-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Ambas autorizaciones son vigentes, de tipo monofármaco, y su titular es Pharming Group N.V." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-conestat_alfa-1 -->

<!-- review:begin es-lsmpc-20261225-conestat_alfa-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de RUCONEST 2100 U POLVO PARA SOLUCION INYECTABLE (número de registro 110641001), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Ruconest está indicado para el tratamiento de las crisis agudas de angioedema en adultos, adolescentes y niños (a partir de 2 años) con angioedema hereditario (AEH) debido a un déficit de inhibidor de la C1 esterasa.

Fuente: [RUCONEST 2100 U POLVO PARA SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/110641001/FT_110641001.html), sección 4.1 Indicaciones terapéuticas; número de registro 110641001; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-conestat_alfa-1 -->

## Consideraciones de Seguridad

**Interacciones Farmacológicas:** se identificaron 41 interacciones en total. La principal de nivel mayor es:
- **Carfilzomib** (mayor)

Entre las de nivel moderado, destacan:
- Andrógenos y anabolizantes: oxandrolona, oximetolona, estanozolol, testosterona, danazol, prasterona enantato
- Estrógenos: etinilestradiol, estradiol (incluido tópico), estrógenos conjugados y esterificados, dietilestilbestrol, drospirenona
- Trombolíticos: alteplasa, anistreplasa
- Agentes eritropoyéticos: darbepoetina alfa, eritropoyetina

Para advertencias y contraindicaciones específicas, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Dos ECA de Fase 3 (incluido uno de Fase 2/3) completados respaldan la eficacia y seguridad en el angioedema hereditario por deficiencia de C1-INH. Sin embargo, esto corresponde a su indicación aprobada, no a un reposicionamiento; las demás indicaciones predichas carecen de evidencia y deben mantenerse en espera.

<!-- review:begin es-lic-20261105-conestat_alfa-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Dos ECA de Fase 3 (incluido uno de Fase 2/3) completados respaldan la eficacia y seguridad en el angioedema hereditario por deficiencia de C1-INH, y el fármaco ya está comercializado en España." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-conestat_alfa-1 -->

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de la AEMPS (advertencias y contraindicaciones), una carencia de datos que bloquea el cribado de seguridad
- Completar los datos oficiales del mecanismo de acción desde DrugBank
- Confirmar el texto de la indicación aprobada en las autorizaciones españolas
- Revisar las interacciones con andrógenos, estrógenos y trombolíticos, y la interacción mayor con carfilzomib
- Si se desea explorar indicaciones nuevas (p. ej., trastornos plaquetarios), generar primero evidencia mecanística y preclínica, pues actualmente no existe respaldo

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "y el fármaco ya está comercializado en España" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL2108350 (conestat alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108350) |
| 2026-12-01 | «ambas vigentes» → sin estado | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de RUCONEST 2100 U POLVO PARA SOLUCION INYECTABLE | Sección con fuente añadida | [RUCONEST 2100 U POLVO PARA SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/110641001/FT_110641001.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

