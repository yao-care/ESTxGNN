---
layout: default
title: Tasonermin
parent: Solo predicción del modelo (L5)
nav_order: 765
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "tasonermin"
predicted_indications: ["prostatic urethra urothelial carcinoma", "kidney pelvis sarcomatoid transitional cell carcinoma", "infiltrating bladder urothelial carcinoma sarcomatoid variant", "renal pelvis papillary urothelial carcinoma", "HER2 positive breast carcinoma", "uterine ligament adenocarcinoma", "endocervical carcinoma", "uterine ligament serous adenocarcinoma", "adenoid cystic carcinoma of the cervix uteri", "uterine ligament clear cell adenocarcinoma"]
description: "Tasonermin: nueva indicación predicha, Carcinoma urotelial de la uretra prostática (prostatic urethra urothelial carcinoma) (nivel de evidencia L5). Indicación original: No consta en los datos locale"
---

# Tasonermin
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

## Tasonermin: Carcinoma urotelial de la uretra prostática (prostatic urethra urothelial carcinoma)
{: .text-alpha }

## Resumen en Una Frase

Tasonermin es el factor de necrosis tumoral alfa (TNF-alfa) humano recombinante, utilizado originalmente en perfusión aislada de extremidades para el tratamiento del sarcoma de tejidos blandos.
El modelo TxGNN predice que podría ser efectivo para **carcinoma urotelial de la uretra prostática**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: es una predicción puramente computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Carcinoma urotelial de la uretra prostática (prostatic urethra urothelial carcinoma) |
| Puntaje de Predicción TxGNN | 0.9981 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Tasonermin es TNF-alfa humano recombinante. Se utiliza junto con melfalán en perfusión aislada de extremidades para el sarcoma de tejidos blandos. Su actividad propuesta consiste en la destrucción selectiva de la vasculatura tumoral y en un aumento de la penetración del quimioterápico en el tumor. Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Tasonermin es (traducción no oficial): «Desconocido». Texto original en inglés: "Unknown" ([ChEMBL CHEMBL2107891 (tasonermin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107891), CC BY-SA 3.0; consultado el 2026-11-19).

La relación entre la indicación original y la nueva es débil. Ambas son neoplasias, pero el sarcoma es de origen mesenquimal y el carcinoma urotelial es epitelial. El puntaje alto del modelo TxGNN (aprendizaje profundo) (0,9981) proviene del modelo y puede reflejar similitudes que este aprendió entre enfermedades relacionadas, como una asociación genérica con la categoría "cáncer", no evidencia biológica ni un vínculo mecanístico específico.

Además, existen obstáculos importantes de aplicabilidad. La uretra prostática no permite una perfusión aislada como la de una extremidad, y el TNF-alfa sistémico tiene toxicidad limitante de dosis (hipotensión, síndrome similar al shock séptico). No se identifica una vía de administración plausible.

Otras predicciones del modelo (todas con evidencia L5 y recomendación Hold) incluyen carcinoma sarcomatoide de células transicionales de la pelvis renal (0.9980), carcinoma urotelial de vejiga infiltrante variante sarcomatoide (0.9979), carcinoma urotelial papilar de la pelvis renal (0.9979) y carcinoma de mama HER2 positivo (0.9970), entre otras. Ninguna cuenta con ensayos ni literatura.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 99097001 | BEROMUN 1 mg POLVO PARA SOLUCION PARA PERFUSION | POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE | Belpharma S.A. | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-tasonermin-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de BEROMUN 1 mg POLVO PARA SOLUCION PARA PERFUSION (número de registro 99097001), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Beromun está indicado en adultos, como coadyuvante en la cirugía para la extirpación posterior del tumor, con el fin de evitar o retrasar la amputación o como medida paliativa, en caso de sarcoma de tejidos blandos de las extremidades inextirpable, utilizado en asociación con melfalán por perfusión de extremidad aislada (PEA) con hipertermia leve.

Fuente: [BEROMUN 1 mg POLVO PARA SOLUCION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/99097001/FT_99097001.html), sección 4.1 Indicaciones terapéuticas; número de registro 99097001; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-tasonermin-1 -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Inmunoterapia / modificador de la respuesta biológica (citocina TNF-alfa recombinante), usada junto con quimioterapia citotóxica (melfalán) |
| Riesgo de Mielosupresión | Consultar las advertencias y precauciones del prospecto |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Constantes hemodinámicas (presión arterial), hemograma, función hepática y renal; vigilancia de fuga sistémica durante la perfusión |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto; seguir las regulaciones de manejo de fármacos antineoplásicos del centro |

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

No se han encontrado interacciones farmacológicas registradas en las consultas realizadas. Como referencia general no verificada con el prospecto, el TNF-alfa sistémico se asocia a hipotensión y a un síndrome similar al shock séptico.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo (L5), sin ensayos clínicos ni literatura, y existen barreras anatómicas y de toxicidad sistémica que impiden una vía de administración viable en la uretra prostática.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de la AEMPS (advertencias y contraindicaciones), un vacío de datos bloqueante para el cribado de seguridad
- Completar los datos del mecanismo de acción desde DrugBank
- Definir una vía de administración viable (por ejemplo, intravesical o regional) con respaldo preclínico
- Realizar una búsqueda sistemática de literatura y ensayos sobre TNF-alfa en carcinoma urotelial
- Evaluar si alguna de las otras predicciones (p. ej., variantes sarcomatoides) tiene un vínculo biológico más sólido

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL2107891 (tasonermin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107891) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de BEROMUN 1 mg POLVO PARA SOLUCION PARA PERFUSION | Sección con fuente añadida | [BEROMUN 1 mg POLVO PARA SOLUCION PARA PERFUSION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/99097001/FT_99097001.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

