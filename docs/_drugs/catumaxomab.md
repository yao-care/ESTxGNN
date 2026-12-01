---
layout: default
title: Catumaxomab
parent: Solo predicción del modelo (L5)
nav_order: 153
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "CATUMAXOMAB"
predicted_indications: ["severe nonproliferative diabetic retinopathy", "drug-induced osteoporosis", "diabetic retinopathy"]
description: "Catumaxomab: nueva indicación predicha, Retinopatía diabética no proliferativa grave (severe nonproliferative diabetic retinopathy) (nivel de evidencia L5). Indicación original: No consta en los dato…"
---

# Catumaxomab
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **3** 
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

## Catumaxomab: Retinopatía diabética no proliferativa grave (severe nonproliferative diabetic retinopathy)
{: .text-alpha }

## Resumen en Una Frase

Catumaxomab es un anticuerpo biespecífico trifuncional (EpCAM x CD3), cuya indicación original no figura en los datos de autorización compilados para este informe. El modelo TxGNN predice que podría ser efectivo para la **retinopatía diabética no proliferativa grave**, pero **no existen ensayos clínicos ni publicaciones** que respalden esta dirección: se trata únicamente de una predicción computacional.

<!-- review:begin es-lic-20261105-catumaxomab-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Catumaxomab es un anticuerpo biespecífico trifuncional (EpCAM x CD3) comercializado en España, cuya indicación original no figura en los datos de autorización compilados para este informe. El modelo TxGNN predice que podría ser efectivo para la **retinopatía diabética no proliferativa grave**, pero **no existen ensayos clínicos ni publicaciones** que respalden esta dirección: se trata únicamente de una predicción computacional." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-catumaxomab-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Retinopatía diabética no proliferativa grave (severe nonproliferative diabetic retinopathy) |
| Puntaje de Predicción TxGNN | 0.9964 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Autorizado pero no comercializado (registros: 4) |
| Número de Autorizaciones | 4 (comercializadas: 0) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Catumaxomab es un anticuerpo biespecífico trifuncional que se une a EpCAM (presente en células tumorales epiteliales) y a CD3ε (en linfocitos T). Además, mediante su región Fc recluta células accesorias, dirigiendo la destrucción inmunitaria hacia las células tumorales. Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Catumaxomab es (traducción no oficial): «Agente de entrecruzamiento de la glucoproteína de superficie de linfocitos T CD3; agente de entrecruzamiento de la molécula de adhesión de células epiteliales». Texto original en inglés: "T cell surface glycoprotein CD3 cross-linking agent; Epithelial cell adhesion molecule cross-linking agent" ([ChEMBL CHEMBL2108581 (catumaxomab): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108581), CC BY-SA 3.0; consultado el 2026-11-19).

**La predicción no cuenta con un vínculo mecanístico respaldado por los datos.** La retinopatía diabética es una enfermedad microvascular, dependiente de VEGF e inflamatoria, y no una neoplasia que exprese EpCAM. Las terapias establecidas actúan sobre VEGF, la inflamación y el control glucémico y vascular, vías con las que catumaxomab no se alinea. El puntaje elevado (0,9964) proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica.

Las otras dos predicciones del modelo (osteoporosis inducida por fármacos, 0.9958, y retinopatía diabética general, 0.9947) tampoco tienen respaldo clínico ni bibliográfico. La retinopatía diabética es la categoría general de la primera indicación, por lo que probablemente comparten patrones de embedding y no constituyen señales biológicas independientes. Además, la activación de linfocitos T implicaría riesgos de inflamación ocular y síndrome de liberación de citocinas.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

---

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1241826001 | KORJUNY 10 MICROGRAMOS CONCENTRADO PARA SOLUCION PARA PERFUSION | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Atnahs Pharma Netherlands Bv. | Autorizada, no comercializada |
| 1241826002 | KORJUNY 50 MICROGRAMOS CONCENTRADO PARA SOLUCION PARA PERFUSION | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Atnahs Pharma Netherlands Bv. | Autorizada, no comercializada |
| 09512001 | REMOVAB 10 microgramos CONCENTRADO PARA SOLUCION PARA PERFUSION | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Fresenius Biotech Gmbh | Revocada |
| 09512002 | REMOVAB 50 microgramos CONCENTRADO PARA SOLUCION PARA PERFUSION | CONCENTRADO PARA SOLUCIÓN PARA PERFUSIÓN | Fresenius Biotech Gmbh | Revocada |

Se muestran las 4 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

KORJUNY corresponde a Atnahs Pharma Netherlands y REMOVAB a Fresenius Biotech. Según la información farmacológica de referencia, la autorización europea para la ascitis maligna en cánceres EpCAM positivos se retiró en 2017 por motivos comerciales y se reautorizó a principios de 2025.

<!-- review:begin es-lic-20261105-catumaxomab-2 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Las cuatro autorizaciones están vigentes. KORJUNY corresponde a Atnahs Pharma Netherlands y REMOVAB a Fresenius Biotech." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-catumaxomab-2 -->

---

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Inmunoterapia (anticuerpo biespecífico EpCAM x CD3; código ATC L01XC09) |
| Riesgo de Mielosupresión | Consultar las advertencias y precauciones del prospecto |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Consultar las advertencias y precauciones del prospecto; por su mecanismo, vigilar signos de liberación de citocinas |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

---

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: la consulta se completó y registró una única entrada, correspondiente a la diana farmacológica CD3ε (no a un fármaco concomitante), sin nivel de gravedad asignado. No se identificaron interacciones con otros fármacos.

Para advertencias y contraindicaciones, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Las tres indicaciones predichas se basan solo en el modelo (nivel L5), sin ensayos ni publicaciones, y carecen de un vínculo mecanístico plausible con un anticuerpo dirigido a EpCAM y CD3. Además, no se dispone de la información de seguridad del prospecto, lo que impide avanzar al cribado de seguridad.

**Para avanzar se necesita:**
- Descargar y analizar el prospecto de la AEMPS (advertencias y contraindicaciones), que es un bloqueo actual.
- Obtener datos detallados del mecanismo de acción desde DrugBank.
- Confirmar la indicación original autorizada en España.
- Estudios preclínicos que demuestren una base biológica para la retinopatía diabética, incluida la evaluación de la seguridad ocular y del riesgo de liberación de citocinas.
- Evaluar la compatibilidad de vías de administración (la forma actual es perfusión; una indicación oftálmica requeriría otra estrategia).

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "comercializado en España" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-24 | Eliminado: "Las cuatro autorizaciones están vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL2108581 (catumaxomab): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108581) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

