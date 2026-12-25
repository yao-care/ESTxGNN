---
layout: default
title: Simoctocog Alfa
parent: Solo predicción del modelo (L5)
nav_order: 737
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "SIMOCTOCOG ALFA"
predicted_indications: ["pseudo-von Willebrand disease", "primary release disorder of platelets", "Glanzmann thrombasthenia", "Scott syndrome", "acquired coagulation factor deficiency", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "fetal and neonatal alloimmune thrombocytopenia", "thrombotic thrombocytopenic purpura"]
description: "Simoctocog Alfa: nueva indicación predicha, Pseudo-enfermedad de von Willebrand (pseudo-von Willebrand disease) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 8 (comercializadas: 5; autorizadas no comercializadas: 3)"
---

# Simoctocog Alfa
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **9** 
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

## Simoctocog Alfa: Pseudo-enfermedad de von Willebrand (pseudo-von Willebrand disease)
{: .text-alpha }

## Resumen en Una Frase

Simoctocog alfa es un factor VIII de coagulación humano recombinante (con el dominio B eliminado), utilizado originalmente para el tratamiento de la **hemofilia**.
El modelo TxGNN predice que podría ser efectivo para la **pseudo-enfermedad de von Willebrand**, aunque actualmente no hay **ningún ensayo clínico** ni **ninguna publicación** en los datos compilados que respalden esta dirección. Se trata de una predicción puramente basada en el modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Pseudo-enfermedad de von Willebrand (pseudo-von Willebrand disease) |
| Puntaje de Predicción TxGNN | 1.0000 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 5 de 8; autorizadas no comercializadas: 3) |
| Número de Autorizaciones | 8 (comercializadas: 5) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Simoctocog alfa es un factor VIII recombinante humano, con el dominio B eliminado y producido en una línea celular humana. Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Simoctocog Alfa es (traducción no oficial): «Proteína exógena del factor VIII de la coagulación». Texto original en inglés: "Coagulation factor VIII exogenous protein" ([ChEMBL CHEMBL2108319 (simoctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108319), CC BY-SA 3.0; consultado el 2026-11-19).

La pseudo-enfermedad de von Willebrand (de tipo plaquetario) se debe a una ganancia de función del receptor plaquetario GPIbα, que aumenta su unión al factor von Willebrand (VWF) y provoca la pérdida de multímeros de alto peso molecular de VWF. La reposición de FVIII no corrige este defecto plaquetario. El único vínculo es indirecto, a través del eje VWF–FVIII (el VWF estabiliza el FVIII circulante).

Por tanto, la puntuación alta del modelo refleja una proximidad en la red de conocimiento y no una eficacia demostrada. La plausibilidad mecanística es débil.

**Otras indicaciones predichas (todas con nivel L5 y sin evidencia clínica ni bibliográfica):**

| Posición | Indicación | Puntaje TxGNN | Comentario |
|---|---|---|---|
| 2 | Trastorno primario de liberación plaquetaria | 1,0000 | Vínculo débil e indirecto; el FVIII no corrige la secreción plaquetaria |
| 3 | Trombastenia de Glanzmann | 1,0000 | Defecto de la integrina αIIbβ3; el tratamiento estándar es transfusión de plaquetas o FVIIa recombinante |
| 4 | Síndrome de Scott | 0,9997 | Conexión teórica con el complejo tenasa, pero el FVIII no restaura la superficie fosfolipídica ausente |
| 5 | Déficit adquirido de factores de coagulación | 0,9995 | Más plausible mecanísticamente (p. ej., hemofilia A adquirida), pero los inhibidores pueden neutralizar el producto y la indicación es demasiado amplia |
| 6 | Diátesis hemorrágica por defecto del receptor de colágeno | 0,9992 | Sin vínculo mecanístico directo |
| 7 | Trastorno hemorrágico por trombocitopenia constitucional | 0,9992 | El FVIII no corrige el recuento plaquetario |
| 8 | Trombocitopenia aloinmune fetal y neonatal | 0,9984 | Sin fundamento mecanístico |
| 10 | Púrpura trombótica trombocitopénica | 0,9972 | Posible riesgo de seguridad por aporte procoagulante en una microangiopatía protrombótica |

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en España

Las autorizaciones de la tabla son de medicamento único y del titular Octapharma AB. Los textos de indicación aprobada no figuran en los datos compilados.

<!-- review:begin es-lic-20261124b-simoctocog_alfa-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "*Se muestran las 5 primeras de 8 autorizaciones; las restantes corresponden a las presentaciones de 1500, 3000 y 4000 UI.*" Eliminado: la frase describía cuántas filas mostraba la tabla anterior y repetía el número de autorizaciones. La tabla de Información de Mercado en España se genera desde el 2026-11-24 por programa a partir de los datos de CIMA (AEMPS); las cifras actuales están en el Resumen rápido y bajo la tabla. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261124b-simoctocog_alfa-1 -->

<!-- review:begin es-lic-20261201s-simoctocog_alfa-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Se identificaron 8 autorizaciones vigentes (todas de medicamento único, ninguna cancelada), todas del titular Octapharma AB." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-simoctocog_alfa-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 114936002 | NUWIQ 500 UI POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE | POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE | Octapharma Ab | Comercializada |
| 114936001 | NUWIQ 250 UI POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE | POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE | Octapharma Ab | Comercializada |
| 114936003 | NUWIQ 1000 UI POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE | POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE | Octapharma Ab | Comercializada |
| 114936006 | NUWIQ 3000 UI POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE | POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE | Octapharma Ab | Comercializada |
| 114936004 | NUWIQ 2000 UI POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE | POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE | Octapharma Ab | Comercializada |
| 114936007 | NUWIQ 4000 UI POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE | POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE | Octapharma Ab | Autorizada, no comercializada |
| 114936008 | NUWIQ 1500 UI POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE | POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE | Octapharma Ab | Autorizada, no comercializada |
| 114936005 | NUWIQ 2500 UI POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE | POLVO Y DISOLVENTE PARA SOLUCIÓN INYECTABLE | Octapharma Ab | Autorizada, no comercializada |

Se muestran las 8 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-simoctocog_alfa-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de NUWIQ 250 UI POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE (número de registro 114936001), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento y profilaxis de hemorragias en pacientes con hemofilia A (deficiencia congénita del factor VIII).
> Nuwiq se puede usar en todos los grupos de edad.

Fuente: [NUWIQ 250 UI POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/114936001/FT_114936001.html), sección 4.1 Indicaciones terapéuticas; número de registro 114936001; ficha técnica actualizada: —; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-simoctocog_alfa-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para informacion de seguridad.

No obstante, cabe señalar una preocupación derivada del análisis mecanístico: en la púrpura trombótica trombocitopénica (TTP), aportar FVIII no se espera que sea beneficioso y podría ser perjudicial al añadir carga procoagulante en una microangiopatía protrombótica. En el resto de las indicaciones predichas no se identificó una señal de seguridad específica en los datos compilados. Tampoco se encontraron interacciones farmacológicas registradas.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo (nivel L5), sin ensayos clínicos ni literatura que la respalden, y el mecanismo de la pseudo-enfermedad de von Willebrand (defecto plaquetario GPIbα) no es corregible mediante reposición de FVIII. Ninguna de las diez indicaciones predichas presenta evidencia que justifique avanzar.

**Para avanzar se necesita:**
- Obtener el prospecto de la AEMPS (advertencias y contraindicaciones) y el texto de indicaciones aprobadas de las autorizaciones.
- Completar los datos del mecanismo de acción desde DrugBank.
- Realizar una revisión bibliográfica dirigida del eje VWF–FVIII en la pseudo-enfermedad de von Willebrand.
- Si se desea priorizar, evaluar con clínicos el déficit adquirido de factores de coagulación (p. ej., hemofilia A adquirida), acotando la indicación y considerando el efecto de los inhibidores.
- Aclarar si «hemofilia A con anomalía vascular» queda dentro de la indicación ya autorizada, por lo que no sería un reposicionamiento real.
- Evaluar específicamente el riesgo de seguridad en TTP antes de cualquier consideración adicional.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL2108319 (simoctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108319) |
| 2026-11-24 | Eliminado: descripción de la tabla anterior («las 5 primeras de 8…; las restantes…») | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-01 | «8 vigentes; ninguna cancelada» → sin cifra ni estado | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de NUWIQ 250 UI POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE | Sección con fuente añadida | [NUWIQ 250 UI POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/114936001/FT_114936001.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

