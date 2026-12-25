---
layout: default
title: Procaine
parent: Evidencia moderada (L3-L4)
nav_order: 664
evidence_level: L4
indication_count: 10
last_modified_at: 2026-12-25
description: "Procaine: nueva indicación predicha, Metahemoglobinemia (nivel de evidencia L4). Indicación original: No disponible en las autorizaciones de la AEMPS (el texto de indicaci…"
monitor_inn: "procaine"
predicted_indications: ["methemoglobinemia", "methemoglobinemia, alpha type", "Tourette syndrome", "anaphylaxis", "methemoglobin reductase deficiency", "hyperthyroidism", "fibromyalgia", "tendinitis", "myositis fibrosa", "idiopathic granulomatous myositis"]
---

# Procaine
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

## Procaína: De Anestésico Local a Metahemoglobinemia (predicción con dirección adversa)
{: .text-alpha }

## Resumen en Una Frase

La procaína es un anestésico local de tipo éster que consta en los datos de CIMA (AEMPS) en solución inyectable (y como componente de una asociación con penicilina). Los datos compilados no incluyen el texto de la indicación aprobada.
El modelo TxGNN predice que podría ser efectiva para **metahemoglobinemia**, pero la literatura disponible (**5 publicaciones**, sin ensayos clínicos) indica que la procaína **provoca** esta condición, por lo que la predicción refleja una asociación adversa y no terapéutica.

<!-- review:begin es-lic-20261201s-procaine-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "La procaína es un anestésico local de tipo éster, comercializado en España en solución inyectable (y como componente de una asociación con penicilina)." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-procaine-1 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en las autorizaciones de la AEMPS (el texto de indicación está vacío). Uso conocido: anestesia local |
| Nueva Indicación Predicha | Metahemoglobinemia |
| Puntaje de Predicción TxGNN | 0,9950 |
| Nivel de Evidencia | L4 (solo estudios preclínicos, casos clínicos y de mecanismo; sin ensayos clínicos) |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 4; autorizadas no comercializadas: 1; revocadas o suspendidas: 1) |
| Número de Autorizaciones | 4 (comercializadas: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Procaine es (traducción no oficial): «Bloqueador de la subunidad alfa del canal de sodio». Texto original en inglés: "Sodium channel alpha subunit blocker" ([ChEMBL CHEMBL1200841 (procaine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200841), CC BY-SA 3.0; consultado el 2026-12-01). Según la información conocida, la procaína es un anestésico local que bloquea canales de sodio. Las bases farmacológicas también la relacionan con los receptores de rianodina RyR1 y RyR2, aunque sin datos de bioactividad que confirmen un objetivo principal.

**La predicción no parece razonable en sentido terapéutico.** La literatura describe que la procaína (y otros anestésicos locales como la lidocaína) **causa** metahemoglobinemia, principalmente por metabolitos de amina aromática con capacidad oxidante (como el ácido para-aminobenzoico). La puntuación alta proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica; además, la dirección de la asociación en la literatura es adversa. No hay evidencia de que la procaína trate la metahemoglobinemia.

Otras predicciones del modelo siguen el mismo patrón: metahemoglobinemia tipo alfa y déficit de metahemoglobina reductasa (donde la procaína empeoraría el cuadro). Las predicciones con cierta plausibilidad analgésica local son fibromialgia y tendinitis. La tendinitis es la que cuenta con más respaldo relativo (nivel L3).

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [5529388](https://pubmed.ncbi.nlm.nih.gov/5529388/) | 1970 | Reporte de caso | Acta physiologica latino americana | Metahemoglobinemia causada por procaína intravenosa |
| [14246695](https://pubmed.ncbi.nlm.nih.gov/14246695/) | 1965 | Reporte de caso | Lancet | Metahemoglobinemia tras el uso de lidocaína |
| [3691245](https://pubmed.ncbi.nlm.nih.gov/3691245/) | 1987 | Estudio observacional clínico | Zhonghua Wai Ke Za Zhi | Efecto de la anestesia con procaína intravenosa sobre los niveles de metahemoglobina |
| [6705717](https://pubmed.ncbi.nlm.nih.gov/6705717/) | 1984 | Revisión | Drugs | Uso racional de anestésicos locales |
| [5644303](https://pubmed.ncbi.nlm.nih.gov/5644303/) | 1968 | Estudio farmacocinético | Am J Obstet Gynecol | Paso de procaína y ácido para-aminobenzoico a través de la placenta humana |

Ninguna de estas publicaciones respalda un efecto terapéutico de la procaína en la metahemoglobinemia.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 37923 | PROCAINA SERRA 10 MG/ML SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Laboratorios Serra Pamies S.A. | Comercializada |
| 37925 | PROCAINA SERRA 20 MG/ML SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Laboratorios Serra Pamies S.A. | Comercializada |
| 91841 | PROCASTESIC 10 MG/ML SOLUCIÓN INYECTABLE EFG | SOLUCIÓN INYECTABLE | Mesoestetic Pharma Group S.L. | Autorizada, no comercializada |
| 38676 | BENZETACIL 6.3.3. | POLVO Y DISOLVENTE PARA SUSPENSIÓN INYECTABLE | Laboratorio Reig Jofre, S.A. | Revocada |

Se muestran las 4 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-procaine-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de PROCAINA SERRA 10 MG/ML SOLUCION INYECTABLE (número de registro 37923), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Anestesia local por infiltración en adultos (dolor asociado a heridas, cirugía menor, quemaduras, abrasiones).
> - Posología y forma administración
> Posología
> Anestesia local por infiltración: en general, la dosificación dependerá de la acción anestésica requerida, de la extensión de la zona a anestesiar, etc. La dosis máxima, en 24 horas, en anestesia por infiltración, es de 1 gramo en adultos.

Fuente: [PROCAINA SERRA 10 MG/ML SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/37923/FT_37923.html), sección 4.1 Indicaciones terapéuticas; número de registro 37923; ficha técnica actualizada: 2026-09-10; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-procaine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no proceden del prospecto):** síndrome de QT largo (incluida la forma familiar), torsades de pointes, enfermedad renal, enfermedad hepática, enfermedad de la vesícula biliar, trombocitopenia, lupus eritematoso sistémico, deficiencia de potasio, trastornos hipotensivos, colitis por *Clostridium difficile*, miastenia gravis y enfermedad de la unión neuromuscular, deficiencia de butirilcolinesterasa, enfermedad cardiovascular, bloqueo auriculoventricular, agranulocitosis y neutropenia (incluidas formas congénitas).
- **Interacciones farmacológicas (17 registros):**
  - Mayor: ácido nitroso (Major).
  - Moderadas: sulfasalazina y otros anestésicos locales (lidocaína, benzocaína, cocaína, tetracaína, oxibuprocaína, cinchocaína).
  - Menores: laronidasa, hialuronidasa, doxorrubicina (incluida la liposomal).
  - Dianas farmacológicas: RyR1 y RyR2.
- **Riesgos señalados en la literatura:** metahemoglobinemia, reacciones alérgicas y seudoalérgicas (anafilaxia, síndrome de Hoigné, dermatitis de contacto).

Consultar el prospecto para las advertencias y contraindicaciones oficiales, que no figuran en los datos compilados.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción principal (metahemoglobinemia) tiene dirección adversa: la procaína la induce, no la trata. No hay ensayos clínicos y el nivel de evidencia es L4. Entre las predicciones secundarias, la tendinitis (L3) y la fibromialgia son candidatas a pregunta de investigación por su plausibilidad como analgesia local.

**Para avanzar se necesita:**
- Descartar formalmente la metahemoglobinemia como indicación y registrarla como señal de seguridad.
- Obtener y analizar el prospecto de la AEMPS (indicaciones, advertencias y contraindicaciones).
- Obtener datos del mecanismo de acción desde DrugBank.
- Evaluar con mayor profundidad la tendinitis (estudio de terapia neural de 2022) y la fibromialgia mediante revisión sistemática y ensayos controlados modernos.
- Evaluar la compatibilidad de vía de administración y el riesgo cardiovascular y hematológico en las poblaciones de interés.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | «comercializado (y asociación con penicilina)» → consta en CIMA | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL1200841 (procaine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200841) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de PROCAINA SERRA 10 MG/ML SOLUCION INYECTABLE | Sección con fuente añadida | [PROCAINA SERRA 10 MG/ML SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/37923/FT_37923.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

