---
layout: default
title: Omeprazol
parent: Solo predicción del modelo (L5)
nav_order: 788
evidence_level: L5
indication_count: 1
drugbank_id: DB00338
monitor_inn: "Omeprazole"
predicted_indications: ["duodenal obstruction"]
last_modified_at: 2026-12-25
description: "Omeprazol: nueva indicación predicha, Obstrucción duodenal (duodenal obstruction) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: al menos 20"
---

# Omeprazol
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

## Omeprazol: Obstrucción duodenal (duodenal obstruction)
{: .text-alpha }

## Resumen en Una Frase

Omeprazol es un inhibidor de la bomba de protones que reduce la secreción de ácido gástrico.
El modelo TxGNN predice que podría ser útil para la **obstrucción duodenal (duodenal obstruction)**, pero la evidencia directa es muy limitada: **1 ensayo clínico** con relación solo indirecta y **5 publicaciones**, casi todas informes de casos o revisiones de baja calidad.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Obstrucción duodenal (duodenal obstruction) |
| Puntaje de Predicción TxGNN | 0.9964 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 12; autorizadas no comercializadas: 1; revocadas o suspendidas: 7) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Omeprazol (traducción no oficial): «El omeprazol pertenece a una clase de compuestos antisecretores, los bencimidazoles sustituidos, que suprimen la secreción de ácido gástrico mediante la inhibición específica del sistema enzimático H + /K + ATPasa en la superficie secretora de la célula parietal gástrica. Dado que este sistema enzimático se considera la bomba de ácido (protones) de la mucosa gástrica, el omeprazol se ha caracterizado como un inhibidor de la bomba de ácido gástrico, en el sentido de que bloquea el paso final de la producción de ácido.» Texto original en inglés: "Omeprazole belongs to a class of antisecretory compounds, the substituted benzimidazoles, that suppress gastric acid secretion by specific inhibition of the H + /K + ATPase enzyme system at the secretory surface of the gastric parietal cell. Because this enzyme system is regarded as the acid (proton) pump within the gastric mucosa, omeprazole has been characterized as a gastric acid-pump inhibitor, in that it blocks the final step of acid production." ([DailyMed: omeprazole prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=205652e1-7fbc-4b6a-bbd6-2fd346d812df), versión del 2026-11-17; consultado el 2026-12-22). Según el conocimiento farmacológico general, omeprazol bloquea de forma irreversible la bomba H+/K+-ATPasa de la célula parietal gástrica y así reduce de forma intensa la acidez.

Mecanísticamente, la supresión ácida podría ayudar cuando la obstrucción duodenal se debe a inflamación y edema de una úlcera péptica activa, porque favorece la cicatrización de la úlcera. No se espera que revierta estenosis fibróticas establecidas. Tampoco hay una justificación clara para obstrucciones mecánicas, congénitas o malignas. Un beneficio en la estenosis duodenal asociada a enfermedad de Crohn no está demostrado por los registros disponibles.

Por tanto, la predicción es plausible solo en un subgrupo estrecho de casos (obstrucción de origen ulceroso inflamatorio). No lo es para la obstrucción duodenal en general.

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00557921](https://clinicaltrials.gov/study/NCT00557921) | Fase 3 | Terminado | 5000 (puede ser la cifra planificada) | Estudio COGENT-1: combinación clopidogrel + omeprazol frente a clopidogrel para reducir eventos gastrointestinales altos (sangrado y úlcera sintomática) en pacientes con aspirina. La obstrucción formaba parte de un criterio de valoración compuesto, no era la condición tratada. Evidencia solo indirecta (grado C). |

Este ensayo no demuestra eficacia en obstrucción duodenal.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [7795284](https://pubmed.ncbi.nlm.nih.gov/7795284/) | 1995 | Caso clínico / estudio observacional | Ital J Gastroenterol | Adolescente con úlcera duodenal y estenosis del bulbo; cuatro meses de omeprazol 40 mg no modificaron el cuadro endoscópico, y la erradicación de *H. pylori* curó la úlcera y la estenosis. |
| [9306611](https://pubmed.ncbi.nlm.nih.gov/9306611/) | 1997 | Caso clínico | Surg Today | Enfermedad de Crohn duodenal con obstrucción persistente de la salida gástrica que requirió tratamiento quirúrgico. |
| [9005711](https://pubmed.ncbi.nlm.nih.gov/9005711/) | 1996 | Caso con revisión | Acta Med Port | Crohn gastroduodenal con obstrucción a la salida del estómago; prednisolona y omeprazol no tuvieron éxito y fue necesaria la cirugía. |
| [1475769](https://pubmed.ncbi.nlm.nih.gov/1475769/) | 1992 | Revisión | Ther Umsch | Diagnóstico de la enfermedad ulcerosa péptica; sin evidencia de tratamiento para la obstrucción. |
| [8165479](https://pubmed.ncbi.nlm.nih.gov/8165479/) | 1994 | Probable caso clínico | Surg Endosc | Úlcera marginal gigante tras gastroenterostomía; trata una condición distinta de la obstrucción duodenal. |

Los dos casos que usaron omeprazol para la obstrucción no mostraron beneficio con el fármaco solo.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 63301 | OMEPRAZOL KERN PHARMA 20 mg CAPSULAS DURAS GASTRORRESISTENTES EFG | CÁPSULA DURA GASTRORRESISTENTE | Kern Pharma S.L. | Comercializada |
| 86474 | OMEPRAZOL VIATRIS PHARMACEUTICALS 20 MG CAPSULAS DURAS GASTRORRESISTENTES | CÁPSULA DURA GASTRORRESISTENTE | Viatris Pharmaceuticals S.L. | Comercializada |
| 89376 | OMEREFLUX 20 MG CÁPSULAS DURAS GASTRORRESISTENTES | CÁPSULA DURA GASTRORRESISTENTE | Laboratorios Normon S.A. | Comercializada |
| 65688 | ARAPRIDE 40 mg CAPSULAS DURAS GASTRORRESISTENTES | CÁPSULA DURA GASTRORRESISTENTE | Arafarma Group S.A. | Comercializada |
| 64004 | OMEPRAZOL TECNIMEDE 20 MG CAPSULAS DURAS GASTRORRESISTENTES EFG | CÁPSULA DURA GASTRORRESISTENTE | Tecnimede España Industria Farmaceutica S.A. | Comercializada |
| 58428 | PEPTICUM 20 MG CÁPSULAS DURAS GASTRORRESISTENTES EFG | CÁPSULA DURA GASTRORRESISTENTE | Aristo Pharma Iberia S.L. | Comercializada |
| 68776 | OMEPRAZOL KRKA 40 mg CAPSULAS DURAS GASTRORRESISTENTES | CÁPSULA DURA GASTRORRESISTENTE | Krka D.D. Novo Mesto | Comercializada |
| 79879 | OMEPRAZOL HEALTHKERN 20 mg CÁPSULAS DURAS GASTRORRESISTENTES | CÁPSULA DURA GASTRORRESISTENTE | Kern Pharma S.L. | Comercializada |
| 63983 | OMEPRAZOL CINFA 20 mg CAPSULAS DURAS GASTRORRESISTENTES EFG | CÁPSULA DURA GASTRORRESISTENTE | Laboratorios Cinfa S.A. | Comercializada |
| 86429 | OMEPRAZOL FARMAMABO 20 MG CAPSULAS DURAS GASTRORRESISTENTES | CÁPSULA DURA GASTRORRESISTENTE | Mabo Farma S.A. | Comercializada |
| 58787 | ULCESEP 20 mg cápsulas duras gastrorresistentes | CÁPSULA DURA GASTRORRESISTENTE | Especialidades Farmaceuticas Centrum S.A. | Comercializada |
| 58382 | OMAPREN 20 mg CAPSULAS DURAS GASTRORRESISTENTES | CÁPSULA DURA GASTRORRESISTENTE | Neuraxpharm Spain S.L. | Comercializada |
| 88991 | OMEPRAZOL NORIDEM 40 MG POLVO PARA SOLUCION PARA PERFUSION EFG | POLVO PARA SOLUCIÓN PARA PERFUSIÓN | Noridem Enterprises Limited | Autorizada, no comercializada |
| 66871 | OMEPRAZOL SERRACLINICS 40 mg POLVO PARA SOLUCION PARA PERFUSION EFG | POLVO PARA SOLUCIÓN PARA PERFUSIÓN | Laboratorios Serra Pamies S.A. | Suspendida |
| 63909 | OMELIC 20 mg CAPSULAS DURAS GASTRORRESISTENTES EFG | CÁPSULA DURA GASTRORRESISTENTE | Laboratorios Liconsa S.A. | Revocada |
| 64753 | OMEPRAZOL MEIJI 40 mg CAPSULAS DURAS GASTRORRESISTENTES | CÁPSULA DURA GASTRORRESISTENTE | Meiji Pharma Spain S.A. | Revocada |
| 67273 | OMEPRAZOL ARISTO 40 mg CAPSULAS DURAS GASTRORRESISTENTES | CÁPSULA DURA GASTRORRESISTENTE | Aristo Pharma Iberia S.L. | Revocada |
| 60023 | OMEPRAZOL MEIJI 20 mg CAPSULAS DURAS GASTRORRESISTENTES | CÁPSULA DURA GASTRORRESISTENTE | Meiji Pharma Spain S.A. | Revocada |
| 63917 | OMEPRAZOL ARISTOGEN 20 mg CAPSULAS DURAS GASTRORRESISTENTES EFG | CÁPSULA DURA GASTRORRESISTENTE | Aristo Pharma Iberia S.L. | Revocada |
| 77846 | OMEPRAZOL PHARMA COMBIX 20 MG CÁPSULAS DURAS GASTRORRESISTENTES EFG | CÁPSULA DURA GASTRORRESISTENTE | Laboratorios Combix S.L.U. | Revocada |

Se muestran las 20 autorizaciones con este principio activo recogidas en los datos de CIMA (AEMPS) para este informe; primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

Omeprazol está **comercializado** en España. Las formas farmacéuticas son cápsulas duras gastrorresistentes y polvo para solución para perfusión. El número de autorizaciones es de al menos 20, por lo que la lista puede ser parcial.

<!-- review:begin es-lsmpc-20261225-omeprazol-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de OMEPRAZOL CINFA 20 mg CAPSULAS DURAS GASTRORRESISTENTES EFG (número de registro 63983), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Omeprazol cápsulas está indicado para:
> Adultos
> - Tratamiento de úlceras duodenales.
> - Prevención de la recidiva de úlceras duodenales.
> - Tratamiento de úlceras gástricas.
> - Prevención de la recidiva de úlceras gástricas.
> - En combinación con antibióticos apropiados, erradicación de Helicobacter pylori (H. Pylori) en úlceras pépticas.
> - Tratamiento de úlceras gástricas y duodenales asociadas a los AINEs.

Fuente: [OMEPRAZOL CINFA 20 mg CAPSULAS DURAS GASTRORRESISTENTES EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/63983/FT_63983.html), sección 4.1 Indicaciones terapéuticas; número de registro 63983; ficha técnica actualizada: 2026-11-17; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-omeprazol-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
El puntaje del modelo es alto (0,9964), pero ningún estudio demuestra beneficio de omeprazol en la obstrucción duodenal. El único ensayo es indirecto y los casos publicados describen fracaso del fármaco solo, por lo que el nivel de evidencia es L5.

**Para avanzar se necesita:**
- Definir el subgrupo plausible (obstrucción por úlcera péptica activa con edema) y distinguirlo de las estenosis fibróticas, mecánicas o malignas.
- Estudios clínicos o series observacionales que evalúen directamente omeprazol en esa población.
- Datos del mecanismo de acción y de seguridad obtenidos de fuentes verificadas (prospecto de la AEMPS, DrugBank).
- Confirmar la vía de administración necesaria, ya que la obstrucción puede impedir la absorción oral y haría relevante la formulación intravenosa.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de OMEPRAZOL CINFA 20 mg CAPSULAS DURAS GASTRORRESISTENTES EFG | Sección con fuente añadida | [OMEPRAZOL CINFA 20 mg CAPSULAS DURAS GASTRORRESISTENTES EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/63983/FT_63983.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

