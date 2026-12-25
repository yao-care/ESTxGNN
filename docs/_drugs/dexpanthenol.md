---
layout: default
title: Dexpanthenol
parent: Solo predicción del modelo (L5)
nav_order: 242
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
monitor_inn: "dexpanthenol"
predicted_indications: ["anorectal stricture", "imperforate anus", "anal polyp", "vulvar inverted follicular keratosis", "proctitis", "exanthem (disease)", "punctate epithelial keratoconjunctivitis"]
description: "Dexpanthenol: nueva indicación predicha, Estenosis anorrectal (anorectal stricture) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 3 (comercializadas: 2)"
---

# Dexpanthenol
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **7** 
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

## Dexpanthenol: Estenosis anorrectal (anorectal stricture)
{: .text-alpha }

## Resumen en Una Frase

Dexpanthenol es un precursor de la vitamina B5 (ácido pantoténico), utilizado originalmente en trastornos de la motilidad gastrointestinal (como el íleo paralítico y la gastroparesia) y en enfermedades de la piel como dermatitis y eccema atópico.
El modelo TxGNN predice que podría ser efectivo para **estenosis anorrectal**, aunque actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta predicción concreta.
La única señal de evidencia directa en las predicciones es un ensayo clínico de Fase 3 para otra indicación (exantema), de relevancia parcial.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Estenosis anorrectal (anorectal stricture) |
| Puntaje de Predicción TxGNN | 0.9972 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 2 de 3; revocadas o suspendidas: 1) |
| Número de Autorizaciones | 3 (comercializadas: 2) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Actualmente no se dispone de datos detallados sobre el mecanismo de acción registrado para este fármaco. Según la información conocida, dexpanthenol es un provitamina del ácido pantoténico, precursor de la coenzima A, y se considera que favorece la reparación epitelial y la cicatrización de heridas.

La relación con la indicación original es plausible pero no demostrada: dexpanthenol se ha asociado a trastornos de motilidad y obstrucción intestinal y a enfermedades cutáneas. Un posible efecto sobre la cicatrización de la mucosa podría ser relevante en estenosis anorrectal, pero se trata de una hipótesis. La similitud con las indicaciones originales aún está pendiente de evaluar.

Cabe señalar que la puntuación procede del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica. No hay ensayos ni literatura que la sustenten, por lo que debe interpretarse como una hipótesis de investigación.

### Otras predicciones del modelo (para contexto)

| Rango | Indicación Predicha | Puntaje TxGNN | Nivel de Evidencia | Recomendación |
|---|---|---|---|---|
| 2 | Ano imperforado | 0.9971 | L5 | Hold |
| 3 | Pólipo anal | 0.9962 | L5 | Hold |
| 4 | Queratosis folicular invertida vulvar | 0.9960 | L5 | Hold |
| 5 | Proctitis | 0.9960 | L5 | Hold |
| 6 | Exantema | 0.9960 | L5 | Pregunta de investigación |
| 7 | Queratoconjuntivitis epitelial punteada | 0.9934 | L5 | Hold |

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para estenosis anorrectal.

Como referencia, para otra indicación predicha (exantema, rango 6) se identificó el siguiente ensayo:

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT01136005](https://clinicaltrials.gov/study/NCT01136005) | Fase 3 | Completado | 160 | Ensayo aleatorizado y doble ciego de crema Bepanthen® frente a crema de cetomacrogol para prevenir la erupción papulopustulosa en pacientes tratados con inhibidores del EGFR. No se dispone de resultados; la relevancia para exantema es parcial |

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

---

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 17466 | BEPANMED 500 mg/2 ml, SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE | Bayer Hispania S.L. | Comercializada |
| 86165 | SEPTANASAL 1 MG/ML + 50 MG/ML SOLUCION PARA PULVERIZACION NASAL | SOLUCION PARA PULVERIZACION NASAL | Krka D.D. Novo Mesto | Comercializada |
| 83634 | FRENASAL PLUS 1 MG/ML + 50 MG/ML SOLUCION PARA PULVERIZACION NASAL | SOLUCION PARA PULVERIZACION NASAL | Jntl Consumer Health (Spain) S.L. | Revocada |

Se muestran las 3 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

---

<!-- review:begin es-lsmpc-20261225-dexpanthenol-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de BEPANMED 500 mg/2 ml, SOLUCION INYECTABLE (número de registro 17466), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Bepanmed está indicado en estados de deficiencia de ácido pantoténico, que puedan producir casos como los siguientes:
> Atonía intestinal que causa distensión abdominal en el postoperatorio por retraso en la reanudación de la motilidad intestinal o en caso de íleo paralítico.

Fuente: [BEPANMED 500 mg/2 ml, SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/17466/FT_17466.html), sección 4.1 Indicaciones terapéuticas; número de registro 17466; ficha técnica actualizada: 2026-09-16; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-dexpanthenol-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento** (no proceden del texto del prospecto): hemofilia.
- **Interacciones Farmacológicas**: no se encontraron interacciones registradas en la consulta realizada.

Consultar el prospecto para el resto de la información de seguridad (advertencias y contraindicaciones oficiales).

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para estenosis anorrectal se basa únicamente en el modelo (nivel L5), sin ensayos clínicos ni literatura. El mecanismo propuesto (reparación epitelial) es plausible pero no está validado.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de AEMPS (advertencias y contraindicaciones oficiales) para completar el cribado de seguridad
- Completar los datos del mecanismo de acción (por ejemplo, desde DrugBank)
- Realizar una revisión sistemática de la literatura sobre dexpanthenol en estenosis anorrectal y patología de la mucosa anorrectal
- Evaluar la compatibilidad de la vía de administración (la forma inyectable y la nasal disponibles pueden no ser adecuadas para uso anorrectal)
- Valorar, como alternativa de mayor evidencia, la indicación de exantema/dermatitis, apoyada en un ensayo de Fase 3, tras confirmar la condición y los resultados de ese ensayo

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de BEPANMED 500 mg/2 ml, SOLUCION INYECTABLE | Sección con fuente añadida | [BEPANMED 500 mg/2 ml, SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/17466/FT_17466.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

