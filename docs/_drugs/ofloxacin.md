---
layout: default
title: Ofloxacin
parent: Solo predicción del modelo (L5)
nav_order: 583
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "ofloxacin"
predicted_indications: ["polyclonal hyperviscosity syndrome", "hyperamylasemia", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "septicemic plague", "congenital hematological disorder", "punctate epithelial keratoconjunctivitis"]
description: "Ofloxacin: nueva indicación predicha, Síndrome de hiperviscosidad policlonal (polyclonal hyperviscosity syndrome) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 9 (comercializadas: 4)"
---

# Ofloxacin
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **10** 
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

## Ofloxacin: Síndrome de hiperviscosidad policlonal (polyclonal hyperviscosity syndrome)
{: .text-alpha }

## Resumen en Una Frase

Ofloxacino es una fluoroquinolona antibacteriana, utilizada originalmente para infecciones como la fiebre tifoidea, las infecciones urinarias, la bronquitis, la neumonía bacteriana y el carbunco.
El modelo TxGNN predice que podría ser efectivo para **síndrome de hiperviscosidad policlonal**, pero **no hay ensayos clínicos ni publicaciones** que respalden esta predicción; se trata solo de una señal del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Síndrome de hiperviscosidad policlonal (polyclonal hyperviscosity syndrome) |
| Puntaje de Predicción TxGNN | 0.9991 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 4 de 9; revocadas o suspendidas: 5) |
| Número de Autorizaciones | 9 (comercializadas: 4) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Ofloxacin (traducción no oficial): «La ofloxacina ejerce su actividad antibacteriana mediante la inhibición de la ADN girasa, una topoisomerasa bacteriana. La ADN girasa es una enzima esencial que controla la topología del ADN y participa en la replicación, la reparación, la desactivación y la transcripción del ADN.» Texto original en inglés: "Ofloxacin exerts its antibacterial activity by inhibiting DNA gyrase, a bacterial topoisomerase. DNA gyrase is an essential enzyme which controls DNA topology and assists in DNA replication, repair, deactivation, and transcription." ([DailyMed: Ofloxacin Otic (ofloxacin) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=42366170-e536-46a1-9735-d76e5820a9de), versión del 2026-10-23; consultado el 2026-11-19). Según la información conocida, ofloxacino pertenece a la clase de las fluoroquinolonas, que inhiben la ADN girasa y la topoisomerasa IV bacterianas, y su eficacia en infecciones bacterianas está establecida.

Sin embargo, el síndrome de hiperviscosidad policlonal es una afección hematológica ligada a proteínas e inmunoglobulinas, no a un patógeno. No se identifica un vínculo mecanístico plausible entre un antibacteriano y esta enfermedad. El puntaje alto de TxGNN refleja únicamente una predicción del modelo TxGNN (aprendizaje profundo), sin ensayos ni literatura que la sustenten.

Cabe señalar que otras predicciones de la lista tampoco muestran respaldo: hiperamilasemia, analbuminemia congénita y varias enfermedades hematológicas carecen de vínculo mecanístico. La única predicción biológicamente plausible es la **peste septicémica** (nivel L4), que sería una extensión del uso antibacteriano y no un reposicionamiento propiamente dicho. Se apoya en datos in vitro y modelos animales, sin ensayos en humanos.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

<!-- review:begin es-lic-20261105-ofloxacin-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Se muestran 5 de las 9 autorizaciones vigentes (todas de principio activo único)." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-ofloxacin-1 -->

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 62560 | EXOCIN 3 MG/ML COLIRIO EN SOLUCION | COLIRIO EN SOLUCIÓN | Abbvie Spain, S.L.U. | Comercializada |
| 81022 | OFLOXACINO POS 3 MG/ML COLIRIO EN SOLUCION | COLIRIO EN SOLUCIÓN | Brill Pharma S.L. | Comercializada |
| 59653 | OFLOVIR 200 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO | Industria Quimica Y Farmaceutica Vir S.A. | Comercializada |
| 67741 | OFLOXACINO ALTAN 2 MG/ML SOLUCION PARA PERFUSION EFG | SOLUCIÓN PARA PERFUSIÓN | Altan Pharmaceuticals Sa | Comercializada |
| 82188 | FARMIFLOX 3 MG/ML COLIRIO EN SOLUCION | COLIRIO EN SOLUCIÓN | Farmigea S.P.A. | Revocada |
| 84143 | OCULAFLOX 3 MG/ML COLIRIO EN SOLUCION | COLIRIO EN SOLUCIÓN | Ntc S.R.L. | Revocada |
| 82189 | FARMIFLOX 3 MG/ML COLIRIO EN SOLUCION EN ENVASE UNIDOSIS | COLIRIO EN SOLUCIÓN EN ENVASE UNIDOSIS | Farmigea S.P.A. | Revocada |
| 84144 | OCULAFLOX 3 MG/ML COLIRIO EN SOLUCION EN ENVASE UNIDOSIS | COLIRIO EN SOLUCIÓN EN ENVASE UNIDOSIS | Ntc S.R.L. | Revocada |
| 77631 | OFLOXAVIS 3 mg/ml COLIRIO EN SOLUCIÓN | COLIRIO EN SOLUCIÓN | Pharma Stulln Gmbh | Revocada |

Se muestran las 9 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-ofloxacin-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de OFLOXACINO ALTAN 2 MG/ML SOLUCION PARA PERFUSION EFG (número de registro 67741), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Ofloxacino Altan está indicado para el tratamiento de las siguientes infecciones en pacientes adultos (ver secciones 4.4 y 5.1). Se debe prestar especial atención a la información disponible sobre la resistencia bacteriana a ofloxacino antes de iniciar el tratamiento.

Fuente: [OFLOXACINO ALTAN 2 MG/ML SOLUCION PARA PERFUSION EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/67741/FT_67741.html), sección 4.1 Indicaciones terapéuticas; número de registro 67741; ficha técnica actualizada: 2026-04-17; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-ofloxacin-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento** (no proceden del prospecto): síndrome de QT largo (incluido el familiar), torsades de pointes, epilepsia, insuficiencia hepática y renal, tendinitis, miastenia gravis, neuropatía periférica, rabdomiólisis, diabetes mellitus y cetoacidosis diabética, trombocitopenia, leucopenia, anemia, colitis por *Clostridium difficile*, entre otras.
- **Interacciones farmacológicas**: se identificaron 383 interacciones. Entre las de nivel **mayor** figuran hidrocortisona, triamcinolona, dexametasona, betametasona (corticoides; riesgo de tendinopatía), bupropión y clorpropamida. Entre las de nivel moderado figuran antidiabéticos (acarbosa, metformina, pioglitazona, alogliptina, canagliflozina, albiglutida), famotidina, loperamida, ácido acetilsalicílico, balsalazida, bisacodilo y suplementos de calcio y potasio.
- Un hallazgo relevante: las fluoroquinolonas se asocian a neuropatía periférica como efecto adverso, lo que va en contra de usarlas en la predicción de enfermedad hematológica asociada a neuropatía.

Consultar el prospecto para las advertencias y contraindicaciones oficiales, pues no están disponibles en los datos compilados.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción principal tiene nivel de evidencia L5: no hay ensayos, ni literatura, ni mecanismo plausible, y el puntaje alto de TxGNN no es suficiente por sí solo. Además, el perfil de seguridad es amplio y exigente.

**Para avanzar se necesita:**
- Datos del mecanismo de acción y un vínculo mecanístico que justifique la hipótesis (hoy inexistente).
- Advertencias y contraindicaciones oficiales del prospecto de la AEMPS, y los textos de indicación aprobados.
- Estudios preclínicos o clínicos específicos en síndrome de hiperviscosidad policlonal; de lo contrario, considerar priorizar candidatas con más sustento, como la peste septicémica (L4, extensión del uso antibacteriano).
- Evaluación de compatibilidad de vía de administración y similitud con las indicaciones originales, hoy pendientes.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "Se muestran 5 de las 9 autorizaciones vigentes (todas de principio activo único)" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Ofloxacin Otic (ofloxacin) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=42366170-e536-46a1-9735-d76e5820a9de) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de OFLOXACINO ALTAN 2 MG/ML SOLUCION PARA PERFUSION EFG | Sección con fuente añadida | [OFLOXACINO ALTAN 2 MG/ML SOLUCION PARA PERFUSION EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/67741/FT_67741.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

