---
layout: default
title: Articaine
parent: Solo predicción del modelo (L5)
nav_order: 67
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-21
description: "Articaine: nueva indicación predicha, Gota (nivel de evidencia L5). Indicación original: No disponible en los datos compilados (los textos de indicación de la…"
monitor_inn: "articaine"
predicted_indications: ["gout", "exostosis", "allergic asthma", "intrinsic asthma"]
---

# Articaine
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **4** 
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

## Articaína: De Anestesia Local a Gota
{: .text-alpha }

## Resumen en Una Frase

Articaína es un anestésico local de tipo amida, comercializado en España en combinación con epinefrina (adrenalina) en solución inyectable.
El modelo TxGNN predice que podría ser efectivo para **gota**, pero no existen **ensayos clínicos** ni **publicaciones** que respalden esta dirección: se trata únicamente de una predicción computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los datos compilados (los textos de indicación de las autorizaciones están vacíos) |
| Nueva Indicación Predicha | Gota |
| Puntaje de Predicción TxGNN | 0.9958 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 10 de 12; revocadas o suspendidas: 2) |
| Número de Autorizaciones | 12 (comercializadas: 10) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Articaine es (traducción no oficial): «Bloqueador de la subunidad alfa del canal de sodio». Texto original en inglés: "Sodium channel alpha subunit blocker" ([ChEMBL CHEMBL1200819 (articaine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200819), CC BY-SA 3.0; consultado el 2026-12-01). Según la información conocida, articaína es un anestésico local de tipo amida que bloquea los canales de sodio dependientes de voltaje, y su uso establecido es la anestesia local (principalmente en odontología).

**No se identifica un vínculo mecanístico plausible** entre este mecanismo y la gota. Nada en los datos conecta el bloqueo de canales de sodio con el metabolismo del ácido úrico ni con la cascada inflamatoria de la gota (por ejemplo, NLRP3/IL-1β). El puntaje alto de TxGNN (0.9958) proviene del modelo TxGNN (aprendizaje profundo) y es una predicción computacional que, por sí sola, no constituye evidencia de eficacia; puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica ni una justificación farmacológica definida.

Otras predicciones del modelo (exóstosis, asma alérgica, asma intrínseca) tampoco cuentan con respaldo mecanístico ni clínico. La similitud con la indicación original está pendiente de evaluación.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para gota.

<!-- review:begin es-lic-20261124b-articaine-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Se muestran 5 de las 12 autorizaciones vigentes." Eliminado: la frase describía cuántas filas mostraba la tabla anterior y repetía el número de autorizaciones. La tabla de Información de Mercado en España se genera desde el 2026-11-24 por programa a partir de los datos de CIMA (AEMPS); las cifras actuales están en el Resumen rápido y bajo la tabla. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261124b-articaine-1 -->

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 68104 | ARTICAINA / EPINEFRINA DERMOGEN 40 MG/ML + 5 MICROGRAMOS/ML SOLUCION INYECTABLE EFG | SOLUCIÓN INYECTABLE | Farmalider S.A. | Comercializada |
| 59942 | SEPTANEST CON ADRENALINA 40 MG/ML + 10 MICROGRAMOS/ML SOLUCION INYECTABLE. | SOLUCIÓN INYECTABLE EN CARTUCHO | Septodont | Comercializada |
| 68103 | ARTICAINA / EPINEFRINA DERMOGEN 40 MG/ML + 10 MICROGRAMOS/ML SOLUCION INYECTABLE EFG | SOLUCIÓN INYECTABLE | Farmalider S.A. | Comercializada |
| 89153 | ARTICAINA/EPINEFRINA NORMON 40 MG/ML + 5 MICROGRAMOS/ML SOLUCIÓN INYECTABLE EFG | SOLUCIÓN INYECTABLE | Laboratorios Normon S.A. | Comercializada |
| 61480 | ARTINIBSA 40 MG/ML + 5 MICROGRAMOS/ML SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE EN CARTUCHO | Laboratorios Inibsa S.A. | Comercializada |
| 55034 | ULTRACAIN CON ADRENALINA 40 MG/ML + 5 MICROGRAMOS/ML SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE EN CARTUCHO | Laboratorios Normon S.A. | Comercializada |
| 89154 | ARTICAINA/EPINEFRINA NORMON 40 MG/ML + 10 MICROGRAMOS/ML SOLUCIÓN INYECTABLE EFG | SOLUCIÓN INYECTABLE | Laboratorios Normon S.A. | Comercializada |
| 61479 | ARTINIBSA 40 MG/ML + 10 MICROGRAMOS/ML SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE EN CARTUCHO | Laboratorios Inibsa S.A. | Comercializada |
| 55033 | ULTRACAIN CON ADRENALINA 40 MG/ML + 10 MICROGRAMOS/ML SOLUCION INYECTABLE | SOLUCIÓN INYECTABLE EN CARTUCHO | Laboratorios Normon S.A. | Comercializada |
| 59941 | SEPTANEST CON ADRENALINA 40 MG/ML + 5 MICROGRAMOS/ML SOLUCIÓN INYECTABLE | SOLUCIÓN INYECTABLE EN CARTUCHO | Septodont | Comercializada |

Se muestran 10 de 12 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (TxGNN/PrimeKG, no proviene del texto del prospecto)**: hipertensión, enfermedad renal, enfermedad hepática, enfermedad de la vesícula biliar, diabetes mellitus y cetoacidosis diabética, enfermedad coronaria e infarto de miocardio, parada cardíaca súbita, enfermedad del sistema de conducción cardíaco, miocardiopatía dilatada, glaucoma de ángulo cerrado, miastenia gravis y enfermedades de la unión neuromuscular, deficiencia de butirilcolinesterasa, hipertiroidismo (enfermedad de Graves, tiroticosis), enfermedad de Parkinson y hemoglobinopatías.
- **Interacciones Farmacológicas** (10 identificadas):
  - **Mayor**: ácido nitroso.
  - **Moderada**: morfina liposomal, benzocaína tópica, lidocaína (oftálmica y tópica), oxibuprocaína oftálmica, cinchocaína tópica, tetracaína (oftálmica y tópica).
  - **Menor**: hialuronidasa.
- **Hipersensibilidad**: la literatura recuperada para asma alérgica trata de alergia a anestésicos locales, no de eficacia terapéutica, y apunta a una consideración de hipersensibilidad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para gota se basa solo en el modelo (nivel L5), sin ensayos clínicos, sin literatura y sin vínculo mecanístico plausible. Dado el perfil de un anestésico local con vasoconstrictor, no hay base actual para avanzar.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de AEMPS (advertencias y contraindicaciones), cuya ausencia bloquea el cribado de seguridad.
- Completar los datos del mecanismo de acción (por ejemplo, desde DrugBank).
- Definir una hipótesis mecanística concreta que conecte el bloqueo de canales de sodio con la fisiopatología de la gota, y respaldarla con estudios preclínicos.
- Evaluar la compatibilidad de vías de administración (las formulaciones actuales son inyectables de uso local/dental).
- Reevaluar la utilidad de otras predicciones solo si aparece evidencia independiente.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: descripción de la tabla anterior y número de autorizaciones | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL1200819 (articaine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200819) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

