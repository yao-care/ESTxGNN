---
layout: default
title: Ertapenem
parent: Solo predicción del modelo (L5)
nav_order: 305
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
monitor_inn: "ERTAPENEM"
predicted_indications: ["bacterial arthritis"]
description: "Ertapenem: nueva indicación predicha, Artritis bacteriana (bacterial arthritis) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 8 (comercializadas: 6; autorizadas no comercializadas: 1)"
---

# Ertapenem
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

## Ertapenem: Artritis bacteriana (bacterial arthritis)
{: .text-alpha }

## Resumen en Una Frase

Ertapenem es un antibiótico carbapenémico de administración intravenosa. Sus indicaciones de partida incluyen la neumonía bacteriana, la neumonía estreptocócica y las infecciones por *Peptostreptococcus*.
El modelo TxGNN predice que podría ser efectivo para la **artritis bacteriana**, pero por ahora hay **0 ensayos clínicos** y solo **10 publicaciones** (casos clínicos, series pequeñas y estudios in vitro). Se trata, por tanto, de una hipótesis con respaldo clínico débil.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Artritis bacteriana (bacterial arthritis) |
| Puntaje de Predicción TxGNN | 0.9972 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 6 de 8; autorizadas no comercializadas: 1; revocadas o suspendidas: 1) |
| Número de Autorizaciones | 8 (comercializadas: 6) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Ertapenem (traducción no oficial): «El ertapenem sódico es un antibiótico carbapenémico. […] El ertapenem tiene actividad in vitro contra bacterias aerobias y anaerobias grampositivas y gramnegativas. La actividad bactericida del ertapenem se debe a la inhibición de la síntesis de la pared celular y está mediada por la unión del ertapenem a las proteínas de unión a penicilina (PBP).» Texto original en inglés: "Ertapenem sodium is a carbapenem antibiotic. […] Ertapenem has in vitro activity against Gram-positive and Gram-negative aerobic and anaerobic bacteria. The bactericidal activity of ertapenem results from the inhibition of cell wall synthesis and is mediated through ertapenem binding to penicillin binding proteins (PBPs)." ([DailyMed: Invanz (ertapenem sodium) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=33f3b99b-fa82-42e0-26bf-f49891ae3d22), versión del 2026-02-04; consultado el 2026-11-19). Según el conocimiento general, ertapenem es un carbapenémico de amplio espectro que inhibe la síntesis de la pared celular bacteriana al unirse a las proteínas fijadoras de penicilina (PBP). Es eficaz en infecciones respiratorias bacterianas, lo que es coherente con sus indicaciones de partida.

La neumonía bacteriana y la artritis bacteriana son ambas infecciones causadas por bacterias sensibles a este antibiótico. Ertapenem tiene actividad frente a muchas enterobacterias (incluidas las productoras de BLEE) y frente a anaerobios, que son causas plausibles de artritis séptica e infecciones osteoarticulares. Por eso el vínculo mecanístico es coherente.

Sin embargo, el puntaje de 0,9972 es una predicción computacional y no constituye evidencia clínica. No hay ensayos registrados para esta indicación y la literatura disponible se compone sobre todo de casos clínicos y series pequeñas.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Varias publicaciones son solo tangenciales a la indicación; se señalan en la tabla.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [24709258](https://pubmed.ncbi.nlm.nih.gov/24709258/) | 2014 | Cohorte retrospectiva | Antimicrob Agents Chemother | Estudio de seguridad y eficacia de ertapenem ambulatorio a largo plazo en 306 pacientes; las indicaciones más frecuentes fueron infecciones intraabdominales (38 %) y neumonía (12 %), seguidas de infecciones óseas y articulares |
| [22233826](https://pubmed.ncbi.nlm.nih.gov/22233826/) | 2011 | Caso clínico | J Chemother | Artritis séptica de muñeca por *Klebsiella pneumoniae* tratada con éxito con ertapenem y levofloxacino |
| [31352398](https://pubmed.ncbi.nlm.nih.gov/31352398/) | 2019 | Caso clínico | BMJ Case Rep | Osteomielitis por *Citrobacter koseri* en pie diabético con artritis gotosa concomitante, tratada con éxito con ertapenem |
| [31220276](https://pubmed.ncbi.nlm.nih.gov/31220276/) | 2019 | Cohorte (10 pacientes) | J Antimicrob Chemother | Terapia antibiótica supresora subcutánea con β-lactámicos en infecciones óseas y articulares cuando la cirugía óptima no es posible; analiza seguridad y evolución |
| [31585203](https://pubmed.ncbi.nlm.nih.gov/31585203/) | 2020 | Caso clínico y revisión | Anaerobe | Primer caso de artritis séptica y osteomielitis de hombro por *Clostridium paraputrificum* |
| [37578166](https://pubmed.ncbi.nlm.nih.gov/37578166/) | 2023 | Caso clínico y revisión | J Investig Med High Impact Case Rep | Artritis séptica de rodilla por *Prevotella bivia* (anaerobio) en una adulta inmunocompetente |
| [39193962](https://pubmed.ncbi.nlm.nih.gov/39193962/) | 2024 | Cohorte | Clin Lab | Distribución de patógenos y resistencia antimicrobiana en infecciones osteoarticulares de niños menores de 4 años (relación indirecta con ertapenem) |
| [38924836](https://pubmed.ncbi.nlm.nih.gov/38924836/) | 2024 | Estudio in vitro | Diagn Microbiol Infect Dis | Auranofina restablece la sensibilidad a ertapenem en *E. coli* resistente a carbapenémicos (no es un estudio en artritis) |
| [41878879](https://pubmed.ncbi.nlm.nih.gov/41878879/) | 2026 | Cohorte / estudio in vitro | J Antimicrob Chemother | Evalúa la temocilina como alternativa a los carbapenémicos en infecciones osteoarticulares por enterobacterias resistentes a cefalosporinas de 3.ª generación |
| [29183082](https://pubmed.ncbi.nlm.nih.gov/29183082/) | 2017 | Revisión | JAMA | Avances en el diagnóstico y tratamiento de la hidradenitis supurativa (relevancia baja para esta indicación) |

---

## Información de Mercado en España

Los textos de indicación aprobada no están disponibles en los datos compilados.

<!-- review:begin es-lic-20261105-ertapenem-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Se muestran 5 de las 8 autorizaciones vigentes, todas de fármaco único. Los textos de indicación aprobada no están disponibles en los datos compilados." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-ertapenem-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 02216001 | INVANZ 1 G POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Merck Sharp & Dohme B.V. | Comercializada |
| 83011 | ERTAPENEM AUROVITAS 1 G POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Aurovitas Spain, S.A.U. | Comercializada |
| 89595 | ERTAPENEM QILU 1 G POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Qilu Pharma Spain S.L. | Comercializada |
| 83978 | ERTAPENEM CIPLA 1 G POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Cipla Europe N.V. | Comercializada |
| 89668 | ERTAPENEM LORIEN 1 G POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Laboratorios Lorien S.L. | Comercializada |
| 83230 | ERTAPENEM HIKMA 1 G POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Hikma Farmaceutica (Portugal) S.A. | Comercializada |
| 1221656001 | ERTAPENEM SUN 1 G POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Sun Pharmaceutical Industries (Europe) B.V. | Autorizada, no comercializada |
| 82293 | ERTAPENEM FRESENIUS KABI 1 G POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | POLVO PARA CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Fresenius Kabi España, S.A.U. | Suspendida |

Se muestran las 8 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

---

<!-- review:begin es-lsmpc-20261225-ertapenem-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ERTAPENEM QILU 1 G POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG (número de registro 89595), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento
> Ertapenem Qilu está indicado en pacientes pediátricos (de 3 meses a 17 años de edad) y en adultos para el tratamiento de las siguientes infecciones cuando son causadas por bacterias sensibles o muy probablemente sensibles a ertapenem y cuando se requiere tratamiento parenteral (ver secciones 4.4 y 5.1):
> - Infecciones intraabdominales
> - Neumonía adquirida en la comunidad
> - Infecciones ginecológicas agudas
> - Infecciones de pie diabético que afectan a la piel y tejidos blandos (ver sección 4.4).

Fuente: [ERTAPENEM QILU 1 G POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/89595/FT_89595.html), sección 4.1 Indicaciones terapéuticas; número de registro 89595; ficha técnica actualizada: 2026-08-20; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-ertapenem-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones o enfermedades de precaución (según relaciones del grafo de conocimiento, no según el texto del prospecto):** epilepsia, enfermedad renal, piouréter, colitis por *Clostridium difficile* y enterocolitis necrosante perinatal.
- **Interacciones farmacológicas:** se identificaron 38 interacciones en total; los datos revisados incluyen 20.
  - **Mayor:** bupropión.
  - **Moderada:** ácido picosulfúrico, polietilenglicol 3350 con electrolitos y sulfato de sodio.
  - **Nivel no clasificado:** calcitriol, pantoprazol, doxiciclina, morfina, metformina, omeprazol, rosiglitazona, vancomicina, prednisona, simvastatina, ranitidina, ondansetrón, metronidazol, famotidina, ácido acetilsalicílico y metoclopramida, entre otros.

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción es mecanísticamente coherente, pero no hay ensayos clínicos para artritis bacteriana y la evidencia se limita a casos clínicos, series pequeñas y estudios indirectos (nivel L4). El puntaje alto de TxGNN no sustituye a la evidencia clínica.

**Para avanzar se necesita:**
- Estudios comparativos o ensayos clínicos específicos en artritis séptica e infecciones osteoarticulares con ertapenem.
- Datos de penetración en hueso y líquido sinovial, y de dosificación y duración del tratamiento en esta indicación.
- Información detallada del mecanismo de acción.
- Advertencias y contraindicaciones del prospecto de la AEMPS, y los textos de indicación aprobada de las autorizaciones españolas.
- Revisión clínica de las interacciones, en especial con bupropión, y de las precauciones en epilepsia e insuficiencia renal.
- Como referencia, otra indicación predicha para este fármaco, la **infección por *Staphylococcus aureus*** (ertapenem combinado con cefazolina), tiene evidencia más sólida (nivel L2, con un ensayo de Fase 2 y uno de Fase 4 en curso) y podría priorizarse para evaluación.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "Se muestran 5 de las 8 autorizaciones vigentes, todas de fármaco único" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Invanz (ertapenem sodium) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=33f3b99b-fa82-42e0-26bf-f49891ae3d22) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ERTAPENEM QILU 1 G POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG | Sección con fuente añadida | [ERTAPENEM QILU 1 G POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/89595/FT_89595.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

