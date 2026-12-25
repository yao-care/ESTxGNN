---
layout: default
title: Dihydrocodeine
parent: Solo predicción del modelo (L5)
nav_order: 251
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
monitor_inn: "dihydrocodeine"
predicted_indications: ["nasal cavity disease", "allergic urticaria", "papillary conjunctivitis", "faucial diphtheria", "cervical disc degenerative disorder", "headache disorder", "cold urticaria", "trigeminal autonomic cephalalgia"]
description: "Dihydrocodeine: nueva indicación predicha, Enfermedad de la cavidad nasal (nasal cavity disease) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 2 (comercializadas: 2)"
---

# Dihydrocodeine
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

## Dihydrocodeine: Enfermedad de la cavidad nasal (nasal cavity disease)
{: .text-alpha }

## Resumen en Una Frase

La dihidrocodeína es un analgésico opioide con efecto antitusígeno, asociado en las fuentes consultadas a indicaciones respiratorias de vías altas (rinitis alérgica, rinitis vasomotora, faringitis, resfriado común, nasofaringitis).
El modelo TxGNN predice que podría ser efectiva para **enfermedad de la cavidad nasal**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; se trata solo de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Enfermedad de la cavidad nasal (nasal cavity disease) |
| Puntaje de Predicción TxGNN | 0.9999 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 2) |
| Número de Autorizaciones | 2 (comercializadas: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Dihydrocodeine es (traducción no oficial): «Agonista del receptor opioide mu». Texto original en inglés: "Mu opioid receptor agonist" ([ChEMBL CHEMBL2062266 (dihydrocodeine bitartrate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2062266), CC BY-SA 3.0; consultado el 2026-12-01). Según la información conocida, la dihidrocodeína es un agonista opioide con efectos antitusígeno y analgésico, y mecanísticamente podría aliviar síntomas de las vías respiratorias altas, como la tos y el dolor de garganta.

La predicción es coherente con las indicaciones respiratorias altas ya asociadas al fármaco (rinitis, nasofaringitis, resfriado común). Sin embargo, el mecanismo no está establecido, y el puntaje alto podría reflejar en gran medida el solapamiento con las indicaciones de rinitis existentes más que un uso verdaderamente nuevo.

Cualquier beneficio sería, en el mejor de los casos, sintomático y no modificador de la enfermedad. No hay datos clínicos que lo confirmen.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para la indicación principal (enfermedad de la cavidad nasal).

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 30982 | TOSIDRIN 10 mg/ml GOTAS ORALES EN SOLUCION | GOTAS ORALES EN SOLUCIÓN | Laboratorio De Aplicaciones Farmacodinamicas S.A. | Comercializada |
| 3160 | PARACODINA 2,4 mg/ml JARABE | JARABE | Teofarma S.R.L. | Comercializada |

Se muestran las 2 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-dihydrocodeine-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de PARACODINA 2,4 mg/ml JARABE (número de registro 3160), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento sintomático de la tos improductiva.

Fuente: [PARACODINA 2,4 mg/ml JARABE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/3160/FT_3160.html), sección 4.1 Indicaciones terapéuticas; número de registro 3160; ficha técnica actualizada: 2024-07-29; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-dihydrocodeine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones (según el grafo de conocimiento, no texto de prospecto)**: hipertensión, insuficiencia hepática y enfermedad hepática, epilepsia, insomnio, EPOC, enfermedad renal, pancreatitis, enfermedad de la vesícula biliar, trombocitopenia, hipotiroidismo y mixedema, úlcera péptica, enfermedad inflamatoria intestinal, diabetes mellitus y cetoacidosis diabética, hiperplasia prostática benigna, hipotensión, gota, abuso/dependencia de sustancias, hemofilia, enfermedad coronaria e infarto de miocardio, hemoglobinopatías.
- **Interacciones Farmacológicas**: se registraron 119 interacciones. Entre las de nivel **mayor** figuran alvimopán y bupropión. Entre las de nivel **moderado** figuran aprepitant, atropina, cimetidina, dexametasona, dicicloverina, loperamida, glicopirronio, granisetrón e hiosciamina, entre otros (anticolinérgicos, antieméticos y antidiarreicos).
- **Señal de uso indebido**: un estudio clínico sobre el abuso de un jarabe antitusígeno (que, en su formulación anterior, contenía dihidrocodeína) señala riesgo de dependencia con este tipo de fármacos.
- No se dispone de advertencias principales del prospecto; consultar el prospecto para información de seguridad completa.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el modelo (L5), sin ensayos ni literatura, y probablemente refleja las indicaciones de rinitis ya conocidas. Además, el perfil de seguridad (dependencia, numerosas contraindicaciones e interacciones) exige cautela.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de la AEMPS (advertencias y contraindicaciones oficiales), actualmente una brecha de datos bloqueante.
- Completar los datos del mecanismo de acción (por ejemplo, desde DrugBank).
- Aclarar las indicaciones aprobadas en las autorizaciones españolas, hoy vacías.
- Realizar una búsqueda de literatura y ensayos específica para enfermedad de la cavidad nasal.
- Evaluar si la predicción aporta algo más allá de las indicaciones de rinitis y nasofaringitis ya existentes.
- Valorar el riesgo-beneficio frente al riesgo de dependencia y uso indebido.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL2062266 (dihydrocodeine bitartrate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2062266) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de PARACODINA 2,4 mg/ml JARABE | Sección con fuente añadida | [PARACODINA 2,4 mg/ml JARABE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/3160/FT_3160.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

