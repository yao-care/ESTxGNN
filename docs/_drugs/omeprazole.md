---
layout: default
title: Omeprazole
parent: Solo predicción del modelo (L5)
nav_order: 590
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
monitor_inn: "Omeprazole"
predicted_indications: ["duodenal obstruction"]
description: "Omeprazole: nueva indicación predicha, Duodenal obstruction (nivel de evidencia L5). En España, autorizaciones de la AEMPS: al menos 20"
---

# Omeprazole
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

## Omeprazole: Duodenal obstruction
{: .text-alpha }

## Resumen en Una Frase

Omeprazol es un inhibidor de la bomba de protones, utilizado originalmente para el tratamiento de la úlcera gástrica, la úlcera duodenal, la enfermedad por reflujo gastroesofágico y el síndrome de Zollinger-Ellison.
El modelo TxGNN predice que podría ser efectivo para el **reflujo duodenogástrico**, pero la evidencia es limitada: **1 ensayo clínico** (no interventivo y sin relación directa con el fármaco) y **15 publicaciones**, en su mayoría estudios pequeños, en animales o de contexto general.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Duodenal obstruction |
| Puntaje de Predicción TxGNN | 0.9964 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 12; autorizadas no comercializadas: 1; revocadas o suspendidas: 7) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Omeprazole (traducción no oficial): «El omeprazol pertenece a una clase de compuestos antisecretores, los bencimidazoles sustituidos, que suprimen la secreción de ácido gástrico mediante la inhibición específica del sistema enzimático H + /K + ATPasa en la superficie secretora de la célula parietal gástrica. Dado que este sistema enzimático se considera la bomba de ácido (protones) de la mucosa gástrica, el omeprazol se ha caracterizado como un inhibidor de la bomba de ácido gástrico, en el sentido de que bloquea el paso final de la producción de ácido.» Texto original en inglés: "Omeprazole belongs to a class of antisecretory compounds, the substituted benzimidazoles, that suppress gastric acid secretion by specific inhibition of the H + /K + ATPase enzyme system at the secretory surface of the gastric parietal cell. Because this enzyme system is regarded as the acid (proton) pump within the gastric mucosa, omeprazole has been characterized as a gastric acid-pump inhibitor, in that it blocks the final step of acid production." ([DailyMed: Prilosec (omeprazole magnesium) prescribing information, Covis Pharma US, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6761f84-53ac-4745-a8c8-1e5427d7e179), versión del 2024-03-19; consultado el 2026-11-19). Según la información conocida, omeprazol es un inhibidor de la bomba de protones que suprime la secreción de ácido gástrico; los datos farmacológicos lo vinculan con la diana ATP4A (la H+/K+-ATPasa gástrica), y su eficacia en reflujo gastroesofágico, esofagitis y úlcera péptica está comprobada.

El reflujo duodenogástrico (paso de bilis y contenido duodenal al estómago y, en ocasiones, al esófago) comparte una fisiopatología solapada con esas indicaciones. Algunos estudios clínicos pequeños sugieren que omeprazol podría reducir el reflujo biliar en el esófago de Barrett y en el reflujo biliar esofágico pediátrico, lo que respalda parcialmente la predicción.

Sin embargo, la supresión ácida no bloquea directamente el reflujo biliar. Además, estudios en ratas indican que combinar bloqueo ácido con reflujo duodenogástrico puede estimular el crecimiento de la mucosa y promover la carcinogénesis gástrica. Por ello, la puntuación alta del modelo refleja sobre todo la cercanía con el mecanismo del reflujo gastroesofágico, no una demostración de eficacia.

<!-- review:begin es-lic-20261105-omeprazole-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Hay 20 autorizaciones vigentes en total, todas de omeprazol como principio activo único." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-omeprazole-1 -->

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT02685150](https://clinicaltrials.gov/study/NCT02685150) | N/A (diagnóstico) | Completado | 157 | Imagen endoscópica trimodal para distinguir la dispepsia funcional de la enfermedad por reflujo. No evalúa omeprazol, por lo que no aporta evidencia directa de eficacia. |

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [9824338](https://pubmed.ncbi.nlm.nih.gov/9824338/) | 1998 | Estudio clínico | Gut | Efecto de omeprazol 20 mg dos veces al día sobre el reflujo biliar duodenogástrico y duodenogastroesofágico en el esófago de Barrett |
| [10994616](https://pubmed.ncbi.nlm.nih.gov/10994616/) | 2000 | Estudio clínico | Scand J Gastroenterol | Efecto de omeprazol sobre el reflujo duodenogástrico antral en el esófago de Barrett; trabajos previos sugieren que podría reducirlo |
| [16641575](https://pubmed.ncbi.nlm.nih.gov/16641575/) | 2006 | Estudio prospectivo | J Pediatr Gastroenterol Nutr | Tratamiento con omeprazol del reflujo biliar esofágico en niños |
| [12836018](https://pubmed.ncbi.nlm.nih.gov/12836018/) | 2003 | Cohorte/Revisión | Eur J Pediatr | Reflujo duodenogástrico primario en seis niños y adolescentes con síntomas atípicos que no respondían a antiácidos |
| [18679668](https://pubmed.ncbi.nlm.nih.gov/18679668/) | 2008 | Revisión | Eur J Clin Pharmacol | Actualización sobre el uso clínico y la farmacocinética de los inhibidores de la bomba de protones |
| [8076761](https://pubmed.ncbi.nlm.nih.gov/8076761/) | 1994 | Estudio clínico | Gastroenterology | Relación entre pH, reflujo duodenogastroesofágico y esófago de Barrett |
| [10389684](https://pubmed.ncbi.nlm.nih.gov/10389684/) | 1999 | Estudio animal | Dig Dis Sci | En ratas, el bloqueo ácido con omeprazol promueve la carcinogénesis gástrica inducida por reflujo duodenogástrico |
| [8943968](https://pubmed.ncbi.nlm.nih.gov/8943968/) | 1996 | Estudio animal | Dig Dis Sci | El reflujo duodenogástrico estimula el crecimiento de la mucosa, potenciado por el bloqueo ácido |
| [33027361](https://pubmed.ncbi.nlm.nih.gov/33027361/) | 2020 | Estudio animal | Acta Cir Bras | Posible efecto protector de omeprazol frente al adenocarcinoma gástrico en ratas con reflujo duodenogástrico |
| [20697939](https://pubmed.ncbi.nlm.nih.gov/20697939/) | 2010 | Estudio clínico (indirecto) | Chin J Integr Med | Acupuntura en el reflujo gastroesofágico; relación solo indirecta |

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

Se muestran 10 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-omeprazole-1 -->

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

<!-- review:end es-lsmpc-20261225-omeprazole-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones señaladas en el grafo de conocimiento** (no proceden del prospecto): insuficiencia hepática, enfermedad hepática, enfermedad de la vesícula biliar, insuficiencia cardíaca congestiva, osteoporosis, osteoporosis posmenopáusica, fractura ósea y gastritis atrófica crónica.
- **Riesgo específico de esta indicación**: estudios en ratas indican que el bloqueo ácido combinado con reflujo duodenogástrico puede promover la carcinogénesis gástrica y el crecimiento de la mucosa. Requiere evaluación antes de cualquier uso en esta indicación.
- **Interacciones y dianas farmacológicas**: los datos registran la interacción farmacológica con ATP4A (bomba de protones gástrica, diana principal) y con ClC-2 (canal de cloruro), sin nivel de gravedad asignado. No se dispone de una lista de interacciones con otros fármacos.

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La puntuación del modelo es muy alta, pero la evidencia clínica es escasa y mixta: el único ensayo registrado no evalúa omeprazol, los estudios clínicos son pequeños y los datos animales señalan un posible riesgo carcinogénico. El mecanismo (supresión ácida) no actúa directamente sobre el reflujo biliar.

**Para avanzar se necesita:**
- Ensayos controlados y aleatorizados de omeprazol frente a placebo o comparador en reflujo duodenogástrico, con medición objetiva del reflujo biliar.
- Evaluación de seguridad a largo plazo, en particular el riesgo de carcinogénesis gástrica con bloqueo ácido sostenido.
- Advertencias y contraindicaciones oficiales del prospecto de la AEMPS, aún no disponibles en los datos compilados.
- Datos detallados del mecanismo de acción y de las indicaciones autorizadas en España.
- Análisis de compatibilidad de vías de administración y de similitud con las indicaciones originales.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Hay 20 autorizaciones vigentes en total, todas de omeprazol como principio activo único" | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Prilosec (omeprazole magnesium) prescribing information, Covis Pharma US, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6761f84-53ac-4745-a8c8-1e5427d7e179) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de OMEPRAZOL CINFA 20 mg CAPSULAS DURAS GASTRORRESISTENTES EFG | Sección con fuente añadida | [OMEPRAZOL CINFA 20 mg CAPSULAS DURAS GASTRORRESISTENTES EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/63983/FT_63983.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

