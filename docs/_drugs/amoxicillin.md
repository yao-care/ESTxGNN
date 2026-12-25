---
layout: default
title: Amoxicillin
parent: Solo predicción del modelo (L5)
nav_order: 53
evidence_level: L5
indication_count: 8
monitor_inn: "Amoxicillin"
predicted_indications: ["polyclonal hyperviscosity syndrome", "hyperamylasemia", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "septicemic plague"]
last_modified_at: 2026-12-25
description: "Amoxicillin: nueva indicación predicha, Síndrome de hiperviscosidad policlonal (polyclonal hyperviscosity syndrome) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: al menos 20"
---

# Amoxicillin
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

## Amoxicilina: antibacteriano betalactámico (inhibidor de la síntesis de pared celular bacteriana) → síndrome de hiperviscosidad policlonal (polyclonal hyperviscosity syndrome)
{: .text-alpha }

## Resumen en Una Frase

Amoxicilina es un antibiótico betalactámico de uso antibacteriano, comercializado en España en múltiples presentaciones.
El modelo TxGNN predice que podría ser efectivo para el **síndrome de hiperviscosidad policlonal (polyclonal hyperviscosity syndrome)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; se trata únicamente de una predicción computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Síndrome de hiperviscosidad policlonal (polyclonal hyperviscosity syndrome) |
| Puntaje de Predicción TxGNN | 0,9963 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 13; autorizadas no comercializadas: 4; revocadas o suspendidas: 3) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Amoxicillin (traducción no oficial): «La amoxicilina es un fármaco antibacteriano. […] La amoxicilina es similar a la penicilina en su acción bactericida contra las bacterias sensibles durante la fase de multiplicación activa. Actúa mediante la inhibición de la biosíntesis de la pared celular, lo que provoca la muerte de las bacterias.» Texto original en inglés: "Amoxicillin is an antibacterial drug. […] Amoxicillin is similar to penicillin in its bactericidal action against susceptible bacteria during the stage of active multiplication. It acts through the inhibition of cell wall biosynthesis that leads to the death of the bacteria." ([DailyMed: amoxicillin prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=98e9274c-c02e-44d9-8cc5-17536ef03a77), versión del 2026-11-13; consultado el 2026-11-19). Según la información conocida, la amoxicilina es un betalactámico que inhibe la síntesis de la pared celular bacteriana.

El síndrome de hiperviscosidad policlonal se debe a un aumento de inmunoglobulinas u otras proteínas séricas, un proceso que la amoxicilina no actúa sobre. No se identifica un vínculo mecanístico plausible entre ambos.

Por ello, el puntaje elevado (0,9963) debe interpretarse con cautela: no está respaldado por ningún dato clínico ni bibliográfico y probablemente es un artefacto del modelo.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

Los datos compilados solo recogen parte de las autorizaciones, por lo que la lista puede ser parcial. Principales autorizaciones:

<!-- review:begin es-lic-20261124c-amoxicillin-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Los datos compilados muestran al menos 20 autorizaciones, por lo que la lista puede ser parcial." Corregido: la cifra solo correspondía a las autorizaciones recogidas para este informe (una parte del total); según el listado completo de CIMA (AEMPS), datos del 2026-11-23, hay más autorizaciones con este principio activo. Las cifras recogidas están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261124c-amoxicillin-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 64117 | AMOXICILINA CINFA 1000 MG POLVO PARA SUSPENSIÓN ORAL EN SOBRES EFG | POLVO PARA SUSPENSIÓN ORAL | Laboratorios Cinfa S.A. | Comercializada |
| 50239 | CLAMOXYL 500 mg CAPSULAS DURAS | CÁPSULA DURA | Glaxosmithkline S.A. | Comercializada |
| 64390 | AMOXICILINA NORMON 1000 MG COMPRIMIDOS EFG | COMPRIMIDO | Laboratorios Normon S.A. | Comercializada |
| 62437 | AMOXICILINA NORMON 500 MG CÁPSULAS DURAS EFG | CÁPSULA DURA | Laboratorios Normon S.A. | Comercializada |
| 64388 | AMOXICILINA NORMON 500 MG COMPRIMIDOS EFG | COMPRIMIDO | Laboratorios Normon S.A. | Comercializada |
| 84016 | AMOXICILINA COMBIX 1000 MG COMPRIMIDOS DISPERSABLES EFG | COMPRIMIDO DISPERSABLE | Laboratorios Combix S.L.U. | Comercializada |
| 83825 | AMOXICILINA ALTER 500 MG CAPSULAS DURAS EFG | CÁPSULA DURA | Laboratorios Alter S.A. | Comercializada |
| 52371 | AMOXICILINA ARDINE 500 mg POLVO PARA SUSPENSION ORAL EN SOBRES EFG | POLVO PARA SUSPENSIÓN ORAL | Laboratorio Reig Jofre, S.A. | Comercializada |
| 83136 | AMOXICILINA ALMUS 500 MG CAPSULAS DURAS EFG | CÁPSULA DURA | Almus Farmaceutica S.A.U. | Comercializada |
| 53623 | AMOXICILINA ARDINE 500 mg COMPRIMIDOS EFG | COMPRIMIDO | Laboratorio Reig Jofre, S.A. | Comercializada |

Se muestran 10 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-amoxicillin-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de AMOXICILINA ARDINE 500 mg COMPRIMIDOS EFG (número de registro 53623), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Amoxicilina Ardine está indicado para el tratamiento de las siguientes infecciones en adultos y niños (ver secciones 4.2, 4.4 y 5.1):
> - Sinusitis bacteriana aguda.
> - Otitis media aguda
> - Amigdalitis y faringitis estreptocócica aguda
> - Exacerbación aguda de bronquitis crónica
> - Neumonía adquirida en la comunidad
> - Cistitis aguda
> - Bacteriuria asintomática en el embarazo

Fuente: [AMOXICILINA ARDINE 500 mg COMPRIMIDOS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/53623/FT_53623.html), sección 4.1 Indicaciones terapéuticas; número de registro 53623; ficha técnica actualizada: 2026-08-26; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-amoxicillin-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas** (100 registradas; principales):
  - Mayor: metotrexato; vacuna viva de *Vibrio cholerae* (cepa CVD 103-HgR).
  - Moderada: doxiciclina, minociclina, demeclociclina, etinilestradiol, estradiol, anisindiona, dicumarol, balsalazida, entecavir, micofenolato de mofetilo, entre otros.
  - Menor: alopurinol, amilorida, azitromicina, claritromicina, eritromicina.

No se dispone de advertencias ni contraindicaciones de prospecto en los datos compilados; consultar el prospecto para información de seguridad completa.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción carece de ensayos clínicos y de literatura, no tiene un mecanismo plausible y su nivel de evidencia es L5. No hay base para avanzar.

**Para avanzar se necesita:**
- Datos del mecanismo de acción de la amoxicilina y una hipótesis biológica que la vincule con la hiperviscosidad policlonal
- Estudios preclínicos o clínicos que investiguen directamente esta enfermedad
- Advertencias y contraindicaciones del prospecto de la AEMPS para el cribado de seguridad

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: amoxicillin prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=98e9274c-c02e-44d9-8cc5-17536ef03a77) |
| 2026-11-24 | «al menos 20 autorizaciones» → sin cifras | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de AMOXICILINA ARDINE 500 mg COMPRIMIDOS EFG | Sección con fuente añadida | [AMOXICILINA ARDINE 500 mg COMPRIMIDOS EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/53623/FT_53623.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

