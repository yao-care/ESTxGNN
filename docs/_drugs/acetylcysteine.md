---
layout: default
title: Acetylcysteine
parent: Evidencia alta (L1-L2)
nav_order: 20
evidence_level: L2
indication_count: 10
monitor_inn: "Acetylcysteine"
predicted_indications: ["thrombotic disease", "closed-angle glaucoma", "nasal cavity disease", "dry eye syndrome", "pharyngitis", "acute laryngopharyngitis", "tracheal disease", "transient ischemic attack (disease)", "laryngotracheitis", "angle-closure glaucoma"]
last_modified_at: 2026-12-25
description: "Acetylcysteine: nueva indicación predicha, Enfermedad trombótica (thrombotic disease) (nivel de evidencia L2). En España, autorizaciones de la AEMPS: al menos 20"
---

# Acetylcysteine
{: .fs-9 }

Nivel de evidencia: **L2** | Indicaciones predichas: **10** 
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

## Acetylcysteine: Enfermedad trombótica (thrombotic disease)
{: .text-alpha }

## Resumen en Una Frase

La acetilcisteína es un fármaco mucolítico y antioxidante que está comercializado en España con numerosas autorizaciones.
El modelo TxGNN predice que podría ser útil en **enfermedad trombótica (thrombotic disease)**, sobre todo en microangiopatía trombótica asociada a trasplante y púrpura trombocitopénica trombótica.
Esta dirección cuenta con **7 ensayos clínicos** y **20 publicaciones**, de relevancia muy desigual. El nivel de evidencia es **L2**.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Enfermedad trombótica (thrombotic disease) |
| Puntaje de Predicción TxGNN | 0.9996 |
| Nivel de Evidencia | L2 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 17; autorizadas no comercializadas: 2; revocadas o suspendidas: 1) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Proceed with Guardrails |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Acetylcysteine (traducción no oficial): «Se ha demostrado que la acetilcisteína reduce la extensión de la lesión hepática tras una sobredosis de paracetamol. Las dosis de paracetamol de 150 mg/kg o superiores se han asociado con hepatotoxicidad. Probablemente, la acetilcisteína protege el hígado al mantener o restablecer los niveles de glutatión, o al actuar como sustrato alternativo para la conjugación con el metabolito reactivo del paracetamol y, por tanto, para su destoxificación.» Texto original en inglés: "Acetylcysteine has been shown to reduce the extent of liver injury following acetaminophen overdose. Acetaminophen doses of 150 mg/kg or greater have been associated with hepatotoxicity. Acetylcysteine probably protects the liver by maintaining or restoring the glutathione levels, or by acting as an alternate substrate for conjugation with, and thus detoxification of, the reactive metabolite of acetaminophen." ([DailyMed: Acetadote (acetylcysteine) prescribing information, Cumberland Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=472f158a-5ab9-4308-8e49-1116e6ea3d39), versión del 2025-04-30; consultado el 2026-11-19). Aun así, la acetilcisteína es un tiol capaz de reducir puentes disulfuro. Esto es relevante porque los multímeros ultragrandes del factor de von Willebrand (VWF) dependen de esos puentes para agregar plaquetas. Al reducirlos, se podría disminuir la agregación plaquetaria mediada por VWF. Este es el fundamento en la púrpura trombocitopénica trombótica (PTT) y en la microangiopatía trombótica asociada a trasplante (TA-TMA), y cuenta con respaldo de modelos preclínicos en ratón y babuino.

Además, la acetilcisteína tiene efectos antioxidantes y protectores del endotelio, lo que aporta un segundo vínculo mecanístico con los procesos trombóticos. En la trombocitopenia inmune (PTI) se ha propuesto combinarla con atorvastatina o dexametasona para modular vías inmunes y plaquetarias.

Conviene tener presente que "enfermedad trombótica" es un término general que agrupa PTT, TA-TMA, PTI y un fenotipo trombótico asociado a insuficiencia renal. La evidencia más directa se concentra en TA-TMA y PTT, y los resultados de eficacia aún deben confirmarse.

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT03252925](https://clinicaltrials.gov/study/NCT03252925) | Fase 3 | Completado | 170 | Seguridad y eficacia de acetilcisteína en TA-TMA. Es el ensayo tardío más directo, pero no se dispone de resultados del criterio principal. |
| [NCT07279610](https://clinicaltrials.gov/study/NCT07279610) | Fase 2/3 | Activo, sin reclutar | 44 | Ensayo multicéntrico de un solo brazo con acetilcisteína en TA-TMA. Aún sin resultados. |
| [NCT03636932](https://clinicaltrials.gov/study/NCT03636932) | Fase 2 | Completado | 40 | Ensayo aleatorizado, doble ciego, cruzado y controlado con placebo sobre el fenotipo trombótico en insuficiencia renal. Es indirecto, pues evalúa un fenotipo biológico y no una enfermedad trombótica definida. |
| [NCT01808521](https://clinicaltrials.gov/study/NCT01808521) | Fase 1 temprana | Completado | 3 | Piloto con acetilcisteína intravenosa en sospecha de PTT durante el recambio plasmático. Muestra demasiado pequeña para inferir eficacia. |
| [NCT04368598](https://clinicaltrials.gov/study/NCT04368598) | Fase 2 | Desconocido | 44 | Dexametasona a dosis altas más acetilcisteína en PTI de reciente diagnóstico. La combinación impide atribuir el efecto a la acetilcisteína. |
| [NCT03460808](https://clinicaltrials.gov/study/NCT03460808) | Fase 1/2 | Desconocido | 200 | Atorvastatina, acetilcisteína y danazol en PTI resistente a esteroides o en recaída. Indicación indirecta y combinación de varios fármacos. |
| [NCT05551624](https://clinicaltrials.gov/study/NCT05551624) | Fase 1 temprana | Completado | 15 | Efecto de atorvastatina y acetilcisteína sobre el recuento plaquetario en PTI. Muestra pequeña y no es una indicación trombótica. |

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [41977015](https://pubmed.ncbi.nlm.nih.gov/41977015/) | 2026 | Revisión sistemática | Journal of Clinical Medicine | Revisión y valoración crítica de la acetilcisteína en PTT, en el contexto de enfermedad refractaria o en recaída. |
| [42338865](https://pubmed.ncbi.nlm.nih.gov/42338865/) | 2026 | Revisión sistemática | Cureus | Acetilcisteína como tratamiento adyuvante en PTT, por su capacidad de reducir puentes disulfuro. |
| [37311880](https://pubmed.ncbi.nlm.nih.gov/37311880/) | 2023 | Estudio de cohortes | Annals of Hematology | Cohorte retrospectiva sobre la asociación entre acetilcisteína y mortalidad hospitalaria en PTT adquirida. Su uso se considera controvertido. |
| [28011677](https://pubmed.ncbi.nlm.nih.gov/28011677/) | 2017 | Preclínico (ratón/babuino) | Blood | Evaluación de la acetilcisteína en modelos animales de PTT como nueva opción terapéutica. |
| [32243196](https://pubmed.ncbi.nlm.nih.gov/32243196/) | 2020 | Revisión | Expert Review of Hematology | Fármacos reposicionados y nuevos agentes en PTT inmune, entre ellos la acetilcisteína. |
| [28416507](https://pubmed.ncbi.nlm.nih.gov/28416507/) | 2017 | Revisión | Blood | Revisión general de la PTT y su base fisiopatológica (déficit de ADAMTS13). |
| [33540569](https://pubmed.ncbi.nlm.nih.gov/33540569/) | 2021 | Revisión | Journal of Clinical Medicine | Fisiopatología, diagnóstico y manejo de la PTT. |
| [28645643](https://pubmed.ncbi.nlm.nih.gov/28645643/) | 2017 | Revisión | Transfusion Clinique et Biologique | Manejo de la PTT: recambio plasmático y rituximab como avances principales. |
| [32614622](https://pubmed.ncbi.nlm.nih.gov/32614622/) | 2021 | Revisión | Platelets | Estrategias antiplaquetarias dirigidas a VWF y GPIb en microangiopatías trombóticas. |
| [36410267](https://pubmed.ncbi.nlm.nih.gov/36410267/) | 2022 | Revisión | Journal of Infection and Public Health | Papel propuesto de la acetilcisteína frente al estado protrombótico y el estrés oxidativo en COVID-19. |

## Información de Mercado en España

Hay autorizaciones comercializadas, otras autorizadas sin comercializar y algunas revocadas; los datos de este informe solo recogen parte de ellas. Todas son de medicamentos con acetilcisteína como único principio activo. A continuación se muestran las cinco principales:

<!-- review:begin es-lic-20261124c-acetylcysteine-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Hay al menos 20 autorizaciones registradas, de las cuales 17 constan como válidas; el listado puede ser parcial." Corregido: la cifra solo correspondía a las autorizaciones recogidas para este informe (una parte del total); según el listado completo de CIMA (AEMPS), datos del 2026-11-23, hay más autorizaciones con este principio activo. Las cifras recogidas están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261124c-acetylcysteine-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 62663 | FLUIMUCIL FORTE 600 mg COMPRIMIDOS EFERVESCENTES | COMPRIMIDO EFERVESCENTE | Zambon S.A.U. | Comercializada |
| 66340 | ACETILCISTEINA PENSA 200 mg POLVO PARA SOLUCION ORAL EFG | POLVO PARA SOLUCIÓN ORAL | Towa Pharmaceutical S.A. | Comercializada |
| 63268 | ACETILCISTEINA TEVA-RATIOPHARM 600 mg COMPRIMIDOS EFERVESCENTES EFG | COMPRIMIDO EFERVESCENTE | Teva Pharma S.L.U. | Comercializada |
| BE150202 | FLUIMUCIL FORTE 600 MG COMPRIMIDOS EFERVESCENTES | COMPRIMIDO EFERVESCENTE | Zambon | Comercializada |
| 66458 | ACETILCISTEINA CINFA 600 mg POLVO PARA SOLUCION ORAL EFG | POLVO PARA SOLUCIÓN ORAL | Laboratorios Cinfa S.A. | Comercializada |

Se muestran 5 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-acetylcysteine-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ACETILCISTEINA TEVA-RATIOPHARM 600 mg COMPRIMIDOS EFERVESCENTES EFG (número de registro 63268), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Acetilcisteína está indicada como tratamiento coadyuvante en los procesos respiratorios que cursan con hipersecreción mucosa excesiva o espesa tales como bronquitis aguda y crónica, enfermedad pulmonar obstructiva crónica (EPOC), enfisema, atelectasia debida a obstrucción mucosa, complicaciones pulmonares de la fibrosis quística y otras patologías relacionadas.

Fuente: [ACETILCISTEINA TEVA-RATIOPHARM 600 mg COMPRIMIDOS EFERVESCENTES EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/63268/FT_63268.html), sección 4.1 Indicaciones terapéuticas; número de registro 63268; ficha técnica actualizada: 2026-11-20; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-acetylcysteine-1 -->

## Consideraciones de Seguridad

- **Interacciones farmacológicas**: la consulta de interacciones identificó 100 fármacos con posible interacción. Entre los principales:
  - Carbón activado (nivel menor).
  - Insulina humana inhalada de acción rápida (nivel moderado).
  - Otros fármacos con nivel no clasificado: manitol, bupropión, calcitriol, pantoprazol, glimepirida, doxiciclina, morfina, metformina, omeprazol, sucralfato y vancomicina, entre otros.

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Existe un ensayo de Fase 3 completado en microangiopatía trombótica asociada a trasplante, un ensayo aleatorizado cruzado en un fenotipo trombótico renal y revisiones sistemáticas en PTT, lo que sitúa la evidencia en L2. Sin embargo, no se dispone de resultados de eficacia, y la indicación predicha agrupa entidades muy distintas.

**Para avanzar se necesita:**
- Obtener y analizar los resultados del ensayo NCT03252925 y seguir los del NCT07279610.
- Definir la subindicación concreta (por ejemplo TA-TMA o PTT) y la población objetivo.
- Confirmar la ruta de administración y la dosis adecuadas, en particular la vía intravenosa.
- Completar las advertencias y contraindicaciones del prospecto y los datos detallados del mecanismo de acción.
- Evaluar las interacciones relevantes, incluida la insulina, en pacientes con comorbilidades.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Acetadote (acetylcysteine) prescribing information, Cumberland Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=472f158a-5ab9-4308-8e49-1116e6ea3d39) |
| 2026-11-24 | «al menos 20 autorizaciones … 17 válidas» → sin cifras | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de ACETILCISTEINA TEVA-RATIOPHARM 600 mg COMPRIMIDOS EFERVESCENTES EFG | Sección con fuente añadida | [ACETILCISTEINA TEVA-RATIOPHARM 600 mg COMPRIMIDOS EFERVESCENTES EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/63268/FT_63268.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

