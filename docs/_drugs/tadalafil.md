---
layout: default
title: Tadalafil
parent: Solo predicción del modelo (L5)
nav_order: 759
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
monitor_inn: "tadalafil"
predicted_indications: ["Ambras type hypertrichosis universalis congenita", "hypertrichosis (disease)", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "familial isolated trichomegaly", "kyphoscoliotic heart disease", "migraine with brainstem aura"]
description: "Tadalafil: nueva indicación predicha, Ambras type hypertrichosis universalis congenita (nivel de evidencia L5). En España, autorizaciones de la AEMPS: al menos 20"
---

# Tadalafil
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

## Tadalafil: Ambras type hypertrichosis universalis congenita
{: .text-alpha }

## Resumen en Una Frase

Tadalafilo es un inhibidor de la fosfodiesterasa 5 (PDE5), utilizado originalmente para la hiperplasia prostática benigna, la hipertensión pulmonar y la disfunción eréctil.
El modelo TxGNN predice que podría ser efectivo para **hipertricosis universal congénita de tipo Ambras**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata únicamente de una predicción computacional.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Ambras type hypertrichosis universalis congenita |
| Puntaje de Predicción TxGNN | 0.9998 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 11; autorizadas no comercializadas: 4; revocadas o suspendidas: 5) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Tadalafil (traducción no oficial): «La erección del pene durante la estimulación sexual se produce por el aumento del flujo sanguíneo peniano resultante de la relajación de las arterias del pene y del músculo liso de los cuerpos cavernosos. Esta respuesta está mediada por la liberación de óxido nítrico (NO) desde las terminaciones nerviosas y las células endoteliales, que estimula la síntesis de cGMP en las células del músculo liso. […] El tadalafilo inhibe la PDE5.» Texto original en inglés: "Penile erection during sexual stimulation is caused by increased penile blood flow resulting from the relaxation of penile arteries and corpus cavernosal smooth muscle. This response is mediated by the release of nitric oxide (NO) from nerve terminals and endothelial cells, which stimulates the synthesis of cGMP in smooth muscle cells. […] Tadalafil inhibits PDE5." ([DailyMed: Cialis (tadalafil) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bcd8f8ab-81a2-4891-83db-24a0b0e25895), versión del 2026-06-03; consultado el 2026-11-19). Según la información conocida, tadalafilo es un inhibidor de PDE5 que aumenta el GMP cíclico (cGMP) y produce vasodilatación. Su eficacia en disfunción eréctil, hiperplasia prostática benigna e hipertensión arterial pulmonar está establecida.

Sin embargo, la razonabilidad mecanística de esta predicción es **débil**. El síndrome de Ambras es un trastorno genético raro (reordenamientos cromosómicos que afectan a la regulación de TRPS1), y no existe un mecanismo plausible basado en PDE5 que pueda corregirlo. Una conexión especulativa con la biología del folículo piloso mediante vasodilatación no puede descartarse, pero carece de respaldo.

Además, la hipertricosis es un efecto adverso conocido de algunos vasodilatadores (por ejemplo, minoxidilo). Es probable que el puntaje alto refleje la cercanía en la red con estos fármacos, es decir, una asociación con hipertricosis inducida por fármacos y no un efecto terapéutico. La **dirección del efecto es incierta** y podría ser la opuesta a un beneficio.

Otras predicciones del modelo (hipertricosis, anomalías del tallo piloso, tricomegalia familiar, síndromes malformativos) siguen el mismo patrón: todas son de nivel L5 y sin evidencia clínica. La excepción es la cardiopatía cifoescoliótica, con una justificación indirecta plausible (hipertensión pulmonar), aunque solo hipotética.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para la indicación principal.

Como dato de contexto, para otra predicción (migraña con aura del tronco encefálico) existe un único caso clínico:

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [17059442](https://pubmed.ncbi.nlm.nih.gov/17059442/) | 2006 | Reporte de caso | Cephalalgia | Tadalafilo asociado con aura migrañosa típica sin cefalea; sugiere un posible desencadenante, no un beneficio terapéutico |

---

## Información de Mercado en España

El texto de indicación aprobada no está disponible en los datos compilados.

<!-- review:begin es-lic-20261105-tadalafil-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Se listan 5 de las 20 autorizaciones vigentes (todas de principio activo único). El texto de indicación aprobada no está disponible en los datos compilados." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-tadalafil-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 02237003IP3 | CIALIS 20 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Eli Lilly Nederland B.V. | Comercializada |
| 82192 | VIRVIRILO 10 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Industria Quimica Y Farmaceutica Vir S.A. | Comercializada |
| 85659 | TADALAFILO NORMOGEN 20 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Normon S.A. | Comercializada |
| 84404 | ACORE 5 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Gp Pharm S.A. | Comercializada |
| 82289 | TADALAFILO PENSA 10 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Towa Pharmaceutical S.A. | Comercializada |
| 02237003IP6 | CIALIS 20 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Eli Lilly Nederland B.V. | Comercializada |
| 114961001 | TADALAFILO MYLAN 10 MG COMPRIMIDOS RECUBIERTOS CON PELÍCULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Mylan Pharmaceuticals Limited | Comercializada |
| 02237001IP2 | CIALIS 10 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO | Eli Lilly Nederland B.V. | Comercializada |
| 83536 | TADALAFILO NORMON 20 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Normon S.A. | Comercializada |
| 89732 | TADALAFILO TARBIS FARMA 10 MG COMPRIMIDOS RECUBIERTOS CON PELÍCULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Tarbis Farma S.L. | Comercializada |

Se muestran 10 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

---

<!-- review:begin es-lsmpc-20261225-tadalafil-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TADALAFILO NORMOGEN 20 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG (número de registro 85659), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Adultos
> Tratamiento de la hipertensión arterial pulmonar (HAP) clase funcional II y III (clasificación de la OMS), para mejorar la capacidad de ejercicio (ver sección 5.1).
> Se ha demostrado eficacia en HAP idiopática y en HAP asociada con enfermedades del colágeno.

Fuente: [TADALAFILO NORMOGEN 20 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/85659/FT_85659.html), sección 4.1 Indicaciones terapéuticas; número de registro 85659; ficha técnica actualizada: 2025-12-11; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-tadalafil-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento** (no proviene del texto del prospecto): insuficiencia hepática, epilepsia, estenosis aórtica y enfermedad de la válvula aórtica, trastornos hipotensivos, trastornos de la coagulación, síndrome coronario agudo, anemia falciforme y hemoglobinopatías, ictus y trastornos cerebrovasculares, infarto de miocardio, mieloma de células plasmáticas, leucemia, priapismo, enfermedad de Peyronie y otras alteraciones del pene, pérdida auditiva, y miocardiopatía hipertrófica (incluida la familiar).
- **Interacciones farmacológicas**: se identificaron 132 interacciones. Entre las de nivel moderado figuran aprepitant, dexametasona, lorcaserina, cimetidina, claritromicina, miconazol, clotrimazol y los inhibidores de SGLT2 (canagliflozina, dapagliflozina, empagliflozina, ertugliflozina), además de sapropterina y troglitazona. Papaverina es de nivel leve; pantoprazol, glimepirida, doxiciclina, morfina, metformina y omeprazol tienen nivel desconocido.
- **Señal de seguridad adicional**: el único reporte de literatura vincula tadalafilo con aura migrañosa, lo que apunta a un posible riesgo y no a una oportunidad terapéutica.

Para las advertencias del prospecto, consultar el prospecto oficial de la AEMPS.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción es únicamente computacional (L5), sin ensayos ni publicaciones, con un mecanismo no plausible para un trastorno genético estructural y con indicios de que el modelo captura hipertricosis como efecto adverso de vasodilatadores. No hay base para avanzar.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (consulta a DrugBank) y análisis del vínculo mecanístico con la biología del folículo piloso
- Descarga y análisis del prospecto de la AEMPS (advertencias y contraindicaciones), que es un requisito bloqueante para el cribado de seguridad
- Estudios preclínicos que justifiquen la dirección del efecto (tratamiento frente a inducción de hipertricosis)
- Evaluar si alguna de las otras predicciones (p. ej., cardiopatía cifoescoliótica por su vínculo con la hipertensión pulmonar) merece priorizarse

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Se listan 5 de las 20 autorizaciones vigentes (todas de principio activo único)" | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Cialis (tadalafil) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bcd8f8ab-81a2-4891-83db-24a0b0e25895) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TADALAFILO NORMOGEN 20 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | Sección con fuente añadida | [TADALAFILO NORMOGEN 20 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/85659/FT_85659.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

