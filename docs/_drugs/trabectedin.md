---
layout: default
title: Trabectedin
parent: Solo predicción del modelo (L5)
nav_order: 808
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
description: "Trabectedin: nueva indicación predicha, Carcinoma de mama femenino (nivel de evidencia L5). Indicación original: Cáncer de ovario"
monitor_inn: "trabectedin"
predicted_indications: ["female breast carcinoma"]
---

# Trabectedin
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

## Trabectedina: De Cáncer de Ovario a Carcinoma de Mama Femenino
{: .text-alpha }

## Resumen en Una Frase

Trabectedina es un agente antitumoral de origen marino, utilizado originalmente para el tratamiento del cáncer de ovario (en combinación con doxorrubicina liposomal pegilada en enfermedad recurrente sensible a platino) y del sarcoma de tejidos blandos.
El modelo TxGNN predice que podría ser efectivo para el **carcinoma de mama femenino**,
con **1 ensayo clínico** (de relevancia limitada) y **20 publicaciones** que actualmente respaldan esta dirección, incluidos varios estudios de fase 2 en cáncer de mama avanzado.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Cáncer de ovario |
| Nueva Indicación Predicha | Carcinoma de mama femenino |
| Puntaje de Predicción TxGNN | 0.9973 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 10 de 14; autorizadas no comercializadas: 2; revocadas o suspendidas: 2) |
| Número de Autorizaciones | 14 (comercializadas: 10) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Trabectedin (traducción no oficial): «Trabectedina es un fármaco alquilante que se une a residuos de guanina en el surco menor del ADN, formando aductos y provocando una flexión de la hélice del ADN hacia el surco mayor. La formación de aductos desencadena una cascada de eventos que puede afectar la actividad posterior de las proteínas de unión al ADN, incluidos algunos factores de transcripción, y de las vías de reparación del ADN, lo que da lugar a una alteración del ciclo celular y, finalmente, a la muerte celular.» Texto original en inglés: "Trabectedin is an alkylating drug that binds guanine residues in the minor groove of DNA, forming adducts and resulting in a bending of the DNA helix towards the major groove. Adduct formation triggers a cascade of events that can affect the subsequent activity of DNA binding proteins, including some transcription factors, and DNA repair pathways, resulting in perturbation of the cell cycle and eventual cell death." ([DailyMed: Evdi (trabectedin) prescribing information, Apotex Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c1d50f5c-4202-27f3-4798-a9708114ddea), versión del 2026-06-29; consultado el 2026-11-19). Según la información conocida y la literatura compilada, trabectedina es un agente alquilante que se une al surco menor del ADN, provoca daño en el ADN y una citotoxicidad dependiente de la reparación por escisión de nucleótidos acoplada a la transcripción (TC-NER). Además, modula el microambiente tumoral al reducir los macrófagos asociados al tumor.

El cáncer de ovario y el cáncer de mama comparten rasgos biológicos relevantes, en especial la deficiencia de recombinación homóloga (por ejemplo, mutaciones en BRCA1/2), que aumenta la sensibilidad a trabectedina en modelos preclínicos. Hay también trabajos preclínicos que sugieren que podría potenciar la inmunoterapia (por ejemplo, IL-12) en cáncer de mama triple negativo.

El puntaje TxGNN (0.9973) es una predicción computacional que sirve para priorizar, pero no constituye evidencia clínica. La señal clínica existente proviene de estudios de fase 2 en cáncer de mama avanzado previamente tratado con antraciclinas y taxanos, con actividad limitada y posiblemente concentrada en un subgrupo con deficiencia de BRCA o triple negativo.

---

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00786838](https://clinicaltrials.gov/study/NCT00786838) | Fase 2 | Completado | 76 | Evalúa el efecto de una dosis única de trabectedina sobre el intervalo QT/QTc del electrocardiograma en pacientes con tumores sólidos avanzados. Es un estudio de seguridad cardíaca, no de eficacia en cáncer de mama (relevancia baja) |

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [25239225](https://pubmed.ncbi.nlm.nih.gov/25239225/) | 2014 | Ensayo clínico fase 2 | Clin Breast Cancer | Estudio multicéntrico aleatorizado que compara dos regímenes de trabectedina en monoterapia en cáncer de mama avanzado tras antraciclinas y taxanos |
| [27266804](https://pubmed.ncbi.nlm.nih.gov/27266804/) | 2016 | Ensayo clínico fase 2 | Clin Breast Cancer | Trabectedina en cáncer de mama avanzado RH+/HER2- según la expresión del gen XPG |
| [24692579](https://pubmed.ncbi.nlm.nih.gov/24692579/) | 2014 | Ensayo clínico fase 2 | Ann Oncol | Actividad en cáncer de mama metastásico con mutación germinal BRCA1/2 previamente tratado |
| [19114300](https://pubmed.ncbi.nlm.nih.gov/19114300/) | 2009 | Ensayo fase 1 | Eur J Cancer | Trabectedina más doxorrubicina en sarcoma de tejidos blandos y cáncer de mama avanzado (evidencia indirecta, 9 pacientes con mama) |
| [26592307](https://pubmed.ncbi.nlm.nih.gov/26592307/) | 2016 | Revisión | Expert Opin Investig Drugs | Revisión de trabectedina en cáncer de mama; destaca su efecto sobre la regulación transcripcional y los macrófagos asociados al tumor |
| [27710871](https://pubmed.ncbi.nlm.nih.gov/27710871/) | 2016 | Revisión | Cancer Treat Rev | Trabectedina como opción de quimioterapia en pacientes con deficiencia de BRCA |
| [18410797](https://pubmed.ncbi.nlm.nih.gov/18410797/) | 2008 | Revisión | Semin Oncol | Agentes emergentes en cáncer de mama metastásico refractario a antraciclinas y taxanos |
| [39777457](https://pubmed.ncbi.nlm.nih.gov/39777457/) | 2025 | Preclínico | Cancer Immunol Res | Trabectedina potencia el efecto antitumoral de IL-12 en cáncer de mama triple negativo |
| [24941346](https://pubmed.ncbi.nlm.nih.gov/24941346/) | 2014 | Preclínico | Eur Cytokine Netw | Efectos antiangiogénicos de trabectedina en células de cáncer de mama humanas |
| [23792433](https://pubmed.ncbi.nlm.nih.gov/23792433/) | 2013 | Preclínico | Toxicol Lett | Inducción diferencial de apoptosis en líneas MCF-7 y MDA-MB-453 |

---

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 88408 | TRABECTEDINA SUN 1 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Sun Pharmaceutical Industries (Europe) B.V. | Comercializada |
| 86917 | TRABECTEDINA TEVA 1 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Teva B.V. | Comercializada |
| 1241902001 | TRABECTEDINA ACCORD 0,25 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Accord Healthcare S.L.U. | Comercializada |
| 07417002 | YONDELIS 1 mg POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Pharma Mar S.A. | Comercializada |
| 07417001 | YONDELIS 0,25 mg POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Pharma Mar S.A. | Comercializada |
| 1241902002 | TRABECTEDINA ACCORD 1 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Accord Healthcare S.L.U. | Comercializada |
| 88899 | TRABECTEDINA EVER PHARMA 1 MG POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN EFG | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Ever Valinject Gmbh | Comercializada |
| 88898 | TRABECTEDINA EVER PHARMA 0,25 MG POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN EFG | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Ever Valinject Gmbh | Comercializada |
| 86916 | TRABECTEDINA TEVA 0,25 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Teva B.V. | Comercializada |
| 88407 | TRABECTEDINA SUN 0,25 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSIÓN EFG | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Sun Pharmaceutical Industries (Europe) B.V. | Comercializada |

Se muestran 10 de 14 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

---

<!-- review:begin es-lsmpc-20261225-trabectedin-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TRABECTEDINA SUN 1 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG (número de registro 88408), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Trabectedina está indicado para el tratamiento de pacientes adultos con sarcoma de tejidos blandos en estadio avanzado en los que haya fracasado el tratamiento con antraciclinas e ifosfamida, o bien que no sean candidatos a recibir dichos productos. La eficacia se basa fundamentalmente en datos de pacientes con liposarcoma y leiomiosarcoma.

Fuente: [TRABECTEDINA SUN 1 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/88408/FT_88408.html), sección 4.1 Indicaciones terapéuticas; número de registro 88408; ficha técnica actualizada: 2026-10-09; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-trabectedin-1 -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Citotóxico convencional (agente alquilante de origen marino, que se une al surco menor del ADN) |
| Riesgo de Mielosupresión | Alto (la literatura describe neutropenia y trombocitopenia de grado 3-4 en aproximadamente 50% y 20% de los pacientes, respectivamente; toxicidad también hepática) |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Hemograma con diferencial, función hepática (transaminasas, bilirrubina), CPK; vigilancia cardíaca según el prospecto |
| Protección en Manejo | Debe seguir las regulaciones de manejo de fármacos citotóxicos |

---

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 450 interacciones registradas. Entre las principales:
  - **Mayor**: claritromicina.
  - **Moderada**: aprepitant, dexametasona, cimetidina, metronidazol, miconazol, levofloxacino, minociclina, rosuvastatina, simvastatina, pioglitazona, rosiglitazona, bupropión, naltrexona, entre otros.

<!-- review:begin es-lic-20261105-trabectedin-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Hay 12 autorizaciones vigentes en total (Pharma Mar, Sun, Teva, Accord, Ever Pharma y Stada, en presentaciones de 0,25 mg y 1 mg)." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-trabectedin-1 -->

  Por el perfil metabólico del fármaco, conviene revisar especialmente los inhibidores e inductores enzimáticos antes de su uso combinado.

Para advertencias y contraindicaciones, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
El puntaje del modelo es muy alto y existe plausibilidad mecanística (deficiencia de recombinación homóloga, modulación del microambiente tumoral), pero la evidencia clínica directa se limita a estudios de fase 2 con actividad modesta en cáncer de mama previamente tratado. El único ensayo registrado no evalúa eficacia, y no se dispone aún de datos de seguridad de la ficha técnica.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de la AEMPS (advertencias y contraindicaciones), actualmente pendiente y bloqueante para el cribado de seguridad
- Completar los datos del mecanismo de acción
- Definir una población diana (por ejemplo, BRCA1/2 mutado o triple negativo) y revisar con detalle los resultados de los estudios de fase 2
- Evaluar ensayos de fase 2/3 con eficacia comparativa o combinaciones (por ejemplo, con inmunoterapia)
- Plan de monitoreo de toxicidad hematológica y hepática, y revisión de interacciones relevantes

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "Hay 12 autorizaciones vigentes en total (Pharma Mar, Sun, Teva, Accord, Ever Pharma y Stada, en presentaciones de 0,25 mg y 1 mg)" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Evdi (trabectedin) prescribing information, Apotex Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c1d50f5c-4202-27f3-4798-a9708114ddea) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TRABECTEDINA SUN 1 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | Sección con fuente añadida | [TRABECTEDINA SUN 1 MG POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/88408/FT_88408.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

