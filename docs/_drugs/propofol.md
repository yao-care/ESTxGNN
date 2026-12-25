---
layout: default
title: Propofol
parent: Evidencia alta (L1-L2)
nav_order: 669
evidence_level: L2
indication_count: 5
last_modified_at: 2026-12-25
monitor_inn: "PROPOFOL"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "Prinzmetal angina", "nephrogenic syndrome of inappropriate antidiuresis", "Tourette syndrome"]
description: "Propofol: nueva indicación predicha, Migraña (migraine disorder) (nivel de evidencia L2). En España, autorizaciones de la AEMPS: 19 (comercializadas: 8; autorizadas no comercializadas: 4)"
---

# Propofol
{: .fs-9 }

Nivel de evidencia: **L2** | Indicaciones predichas: **5** 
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

## Propofol: Migraña (migraine disorder)
{: .text-alpha }

## Resumen en Una Frase

Propofol es un anestésico general intravenoso, utilizado originalmente para la inducción y el mantenimiento de la anestesia y la sedación.
El modelo TxGNN predice que podría ser efectivo para **migraña (trastorno migrañoso)**,
con **3 ensayos clínicos** y **20 publicaciones** que actualmente respaldan esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Migraña (migraine disorder) |
| Puntaje de Predicción TxGNN | 0.9969 |
| Nivel de Evidencia | L2 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 8 de 19; autorizadas no comercializadas: 4; revocadas o suspendidas: 7) |
| Número de Autorizaciones | 19 (comercializadas: 8) |
| Decisión Recomendada | Proceed with Guardrails |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Propofol (traducción no oficial): «El mecanismo de acción, como el de todos los anestésicos generales, no se conoce bien. Sin embargo, se cree que el propofol produce sus efectos sedantes/anestésicos mediante la modulación positiva de la función inhibidora del neurotransmisor GABA a través de los receptores GABA A activados por ligando.» Texto original en inglés: "The mechanism of action, like all general anesthetics, is poorly understood. However, propofol is thought to produce its sedative/anesthetic effects by the positive modulation of the inhibitory function of the neurotransmitter GABA through the ligand-gated GABA A receptors." ([DailyMed: Diprivan (propofol) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e3105799-a4b6-f3f4-e6e2-b2b29bbdb538), versión del 2025-09-11; consultado el 2026-11-19). Según el conocimiento disponible, propofol actúa como modulador alostérico positivo del receptor GABA-A, lo que potencia la neurotransmisión inhibitoria. Esto podría atenuar la señalización nociceptiva trigeminovascular y la hiperexcitabilidad cortical.

Existen datos preclínicos que respaldan este vínculo: un derivado de propofol (hemisuccinato de propofol) suprime la depresión cortical propagada, considerada el sustrato de la aura migrañosa. Esto aporta un mecanismo plausible para un efecto abortivo en migraña refractaria.

La relación con la indicación original es farmacológica más que clínica: un anestésico/sedante con acción sobre la inhibición neuronal se emplea, a dosis subanestésicas, en cuadros dolorosos neurológicos refractarios. No se dispone de una medida de similitud formal entre ambas indicaciones.

<!-- review:begin es-lic-20261105-propofol-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Se muestran 5 de las 19 autorizaciones vigentes (todas de medicamento único)." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-propofol-1 -->

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT01604785](https://clinicaltrials.gov/study/NCT01604785) | Fase 2/3 | Completado | 74 | Propofol a dosis bajas como tratamiento abortivo de la migraña pediátrica en urgencias; evalúa directamente la indicación, aunque la población pediátrica limita la generalización |
| [NCT02485418](https://clinicaltrials.gov/study/NCT02485418) | No aplica | Completado | 40 | Infusión de propofol a dosis bajas como tratamiento abortivo en migraña pediátrica; evalúa eficacia, límites de dosificación seguros y duración del efecto. Estudio pequeño |
| [NCT02492295](https://clinicaltrials.gov/study/NCT02492295) | No aplica | Terminado | 12 | Propofol a dosis bajas en migraña refractaria grave en urgencias; la inscripción mínima y la terminación temprana lo hacen poco informativo |

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [31621134](https://pubmed.ncbi.nlm.nih.gov/31621134/) | 2020 | Revisión sistemática | Acad Emerg Med | Evalúa seguridad y eficacia de propofol en migraña aguda en urgencias; la evidencia es limitada |
| [26790849](https://pubmed.ncbi.nlm.nih.gov/26790849/) | 2016 | Revisión sistemática | Headache | Revisión cualitativa de tratamientos agudos de migraña pediátrica en urgencias |
| [39364614](https://pubmed.ncbi.nlm.nih.gov/39364614/) | 2024 | Revisión sistemática y análisis en red | Headache | Compara agentes parenterales para reducir recaídas tras migraña aguda grave |
| [41321235](https://pubmed.ncbi.nlm.nih.gov/41321235/) | 2026 | Guía clínica | Headache | Actualización 2025 de la guía de la American Headache Society sobre farmacoterapia parenteral de la migraña en urgencias |
| [32705801](https://pubmed.ncbi.nlm.nih.gov/32705801/) | 2020 | ECA piloto | Emerg Med Australas | Propofol a dosis de sedación procedimental frente a tratamiento estándar en migraña en urgencias |
| [29456086](https://pubmed.ncbi.nlm.nih.gov/29456086/) | 2018 | ECA | J Emerg Med | Propofol a dosis bajas en migraña pediátrica; evalúa eficacia, perfil de efectos secundarios y duración de la estancia |
| [35402989](https://pubmed.ncbi.nlm.nih.gov/35402989/) | 2022 | ECA doble ciego | Arch Acad Emerg Med | Propofol + granisetrón frente a propofol + metoclopramida en el manejo sintomático de la migraña aguda |
| [35573713](https://pubmed.ncbi.nlm.nih.gov/35573713/) | 2022 | ECA | Arch Acad Emerg Med | Sumatriptán + propofol frente a sumatriptán solo en migraña aguda |
| [27454834](https://pubmed.ncbi.nlm.nih.gov/27454834/) | 2016 | Revisión | Expert Rev Neurother | Perfil del fármaco en migrañas refractarias; dosis subanestésicas con beneficio reportado |
| [10759925](https://pubmed.ncbi.nlm.nih.gov/10759925/) | 2000 | Serie clínica | Headache | Efectividad de propofol intravenoso en migraña intratable en un centro ambulatorio de cefaleas |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 70956 | PROPOFOL LIPURO 5 mg/ml EMULSIÓN INYECTABLE Y PARA PERFUSIÓN | EMULSIÓN INYECTABLE Y PARA PERFUSIÓN | B. Braun Melsungen Ag | Comercializada |
| 67164 | PROPOFOL LIPOVEN FRESENIUS 10 mg/ml EMULSION INYECTABLE Y PARA PERFUSION | EMULSIÓN INYECTABLE Y PARA PERFUSIÓN | Fresenius Kabi Deutschland Gmbh | Comercializada |
| 84394 | PROPOFOL BAXTER 10MG/ML EMULSION INYECTABLE Y PARA PERFUSION EFG | EMULSIÓN INYECTABLE Y PARA PERFUSIÓN | Baxter Holding B.V. | Comercializada |
| 62953 | PROPOFOL LIPURO 10 mg/ml EMULSIÓN INYECTABLE Y PARA PERFUSIÓN | EMULSIÓN INYECTABLE Y PARA PERFUSIÓN | B. Braun Melsungen Ag | Comercializada |
| 60744 | DIPRIVAN 20 mg/ml EMULSION PARA PERFUSION | EMULSIÓN INYECTABLE Y PARA PERFUSIÓN | Aspen Pharma Trading Limited | Comercializada |
| 67216 | PROPOFOL LIPOVEN FRESENIUS 20 mg/ml EMULSION INYECTABLE Y PARA PERFUSION | EMULSIÓN INYECTABLE Y PARA PERFUSIÓN | Fresenius Kabi Deutschland Gmbh | Comercializada |
| 64868 | PROPOFOL LIPURO 20 mg/ml EMULSIÓN INYECTABLE y PARA PERFUSIÓN | EMULSIÓN INYECTABLE Y PARA PERFUSIÓN | B. Braun Melsungen Ag | Comercializada |
| 84395 | PROPOFOL BAXTER 20MG/ML EMULSION INYECTABLE Y PARA PERFUSION EFG | EMULSIÓN INYECTABLE Y PARA PERFUSIÓN | Baxter Holding B.V. | Comercializada |
| 89617 | PROPOFOL FARMAK 20 MG/ML EMULSION INYECTABLE Y PARA PERFUSION EFG | EMULSIÓN INYECTABLE Y PARA PERFUSIÓN | Farmak International Sp. Z O.O. | Autorizada, no comercializada |
| 89616 | PROPOFOL FARMAK 10 MG/ML EMULSION INYECTABLE Y PARA PERFUSION EFG | EMULSIÓN INYECTABLE Y PARA PERFUSIÓN | Farmak International Sp. Z O.O. | Autorizada, no comercializada |

Se muestran 10 de 19 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-propofol-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de DIPRIVAN 20 mg/ml EMULSION PARA PERFUSION (número de registro 60744), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Diprivan 20 mg/ml es un anestésico intravenoso general de acción corta, indicado para,
> - La inducción y mantenimiento de la anestesia general en adultos y niños mayores de 3 años de edad.
> - La sedación para intervenciones quirúrgicas y técnicas diagnósticas, solo o en combinación con anestesia local o regional en adultos y niños mayores de 3 años de edad.

Fuente: [DIPRIVAN 20 mg/ml EMULSION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/60744/FT_60744.html), sección 4.1 Indicaciones terapéuticas; número de registro 60744; ficha técnica actualizada: 2026-04-02; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-propofol-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no proceden del prospecto)**: epilepsia, trastornos hipotensivos, insuficiencia respiratoria, arteriosclerosis intracraneal, trastornos hereditarios del metabolismo lipídico e hiperlipidemia familiar.
- **Interacciones Farmacológicas**: se identificaron 100 interacciones; entre las principales (nivel moderado) figuran morfina (incluida liposomal), opio, ondansetrón, granisetrón, dolasetrón, claritromicina, levofloxacino, cisaprida, famotidina y loperamida, además de varios laxantes (bisacodilo, lactulosa, lactitol, citrato e hidróxido de magnesio, glicerina, aceite de ricino, aceite mineral). Metronidazol presenta interacción de nivel leve.
- **Señal de seguridad adicional**: la literatura describe casos de espasmo coronario asociados a la anestesia con propofol.

Consultar el prospecto para las advertencias y contraindicaciones oficiales.

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Hay un ensayo completado de Fase 2/3 (n=74) y varios ECA publicados que evalúan directamente propofol en migraña aguda, lo que sitúa la evidencia en L2. Sin embargo, el uso requiere entorno hospitalario y monitorización, y los ensayos son pequeños y mayormente pediátricos o de urgencias.

**Para avanzar se necesita:**
- Obtener y revisar el prospecto de AEMPS (advertencias, contraindicaciones e indicaciones aprobadas), actualmente sin datos.
- Completar los datos del mecanismo de acción desde DrugBank.
- ECA de Fase 3 confirmatorios en adultos, con resultados de eficacia y recaída.
- Definir dosis subanestésica, ámbito de administración y plan de monitorización (función respiratoria, hemodinámica), dadas las contraindicaciones del grafo y las interacciones con opioides.
- Evaluar la señal de vasoespasmo coronario en pacientes con riesgo cardiovascular.

**Otras predicciones del modelo (de menor soporte):**
- *Migraña con aura del tronco encefálico* (0.9958, L3, "Research Question"): extrapolación de la migraña general, sin ensayos específicos del subtipo.
- *Angina de Prinzmetal* (0.9923, L4, Hold): la literatura sugiere una señal de seguridad, no un beneficio terapéutico.
- *Síndrome nefrogénico de antidiuresis inapropiada* (0.9920, L5, Hold): solo predicción computacional.
- *Síndrome de Tourette* (0.9903, L4, Hold): el propofol se usó solo como anestésico en estudios de registro durante cirugía de estimulación cerebral profunda.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "Se muestran 5 de las 19 autorizaciones vigentes (todas de medicamento único)" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Diprivan (propofol) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e3105799-a4b6-f3f4-e6e2-b2b29bbdb538) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de DIPRIVAN 20 mg/ml EMULSION PARA PERFUSION | Sección con fuente añadida | [DIPRIVAN 20 mg/ml EMULSION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/60744/FT_60744.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

