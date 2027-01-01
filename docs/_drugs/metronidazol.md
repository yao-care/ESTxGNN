---
layout: default
title: Metronidazol
parent: Solo predicción del modelo (L5)
nav_order: 693
evidence_level: L5
indication_count: 10
drugbank_id: DB00916
monitor_inn: "Metronidazole"
predicted_indications: ["pneumocystosis", "punctate epithelial keratoconjunctivitis", "ulcerative proctosigmoiditis", "nocardiosis", "postmenopausal atrophic vaginitis", "Cryptococcal meningitis", "papillary conjunctivitis", "myiasis", "cap polyposis", "ulceration of vulva"]
last_modified_at: 2027-01-01
description: "Metronidazol: nueva indicación predicha, Neumocistosis (pneumocystosis) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 17 (comercializadas: 12; autorizadas no comercializadas: 1)"
---

# Metronidazol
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

## Metronidazol: Neumocistosis (pneumocystosis)
{: .text-alpha }

## Resumen en Una Frase

Metronidazol es un antimicrobiano de la familia de los nitroimidazoles, con autorizaciones vigentes en España en varias formas farmacéuticas.
El modelo TxGNN predice que podría ser efectivo para **Neumocistosis (pneumocystosis)**, pero **no hay ensayos clínicos** y la literatura recuperada (**10 publicaciones**) no estudia la eficacia de metronidazol en esta enfermedad.
La evidencia real es por tanto nula (nivel L5) y la recomendación es **Hold**.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Neumocistosis (pneumocystosis) |
| Puntaje de Predicción TxGNN | 0.9999 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 12 de 17; autorizadas no comercializadas: 1; revocadas o suspendidas: 4) |
| Número de Autorizaciones | 17 (comercializadas: 12) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Metronidazol (traducción no oficial): «El metronidazol, un nitroimidazol, ejerce efectos antibacterianos en un entorno anaerobio contra la mayoría de los anaerobios obligados. Una vez que el metronidazol ingresa en el microorganismo por difusión pasiva y se activa en el citoplasma de las bacterias anaerobias sensibles, se reduce; este proceso incluye donantes intracelulares de transporte de electrones, como la ferredoxina, y la transferencia de un electrón al grupo nitro del metronidazol, lo que conduce a la formación de un radical libre nitroso de vida corta.» Texto original en inglés: "Metronidazole, a nitroimidazole, exerts antibacterial effects in an anaerobic environment against most obligate anaerobes. Once metronidazole enters the organism by passive diffusion and activated in the cytoplasm of susceptible anaerobic bacteria, it is reduced; this process includes intra-cellular electron transport donors such as ferredoxin and transfer of an electron to the nitro group of the metronidazole leading to formation of a short-lived nitroso free radical." ([DailyMed: metronidazole prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49360d6f-c8b3-420e-af75-154cf7b05255), versión del 2026-11-02; consultado el 2026-12-21). Por conocimiento general, metronidazol es un profármaco nitroimidazólico: su grupo nitro se reduce en condiciones de bajo potencial redox, propias del metabolismo anaerobio, y genera metabolitos que dañan el ADN de bacterias anaerobias y protozoos.

Ese mecanismo **no** respalda la predicción. *Pneumocystis jirovecii* es un hongo y no depende del metabolismo anaerobio que activa al fármaco. El análisis de los datos compilados concluye que no existe un vínculo mecanístico plausible. El puntaje tan alto probablemente refleja una asociación artefactual del modelo, por vecindad con el VIH y las infecciones oportunistas, y no una señal de eficacia.

El tratamiento estándar de esta infección es otro (trimetoprima-sulfametoxazol, como recoge una de las revisiones citadas). En las publicaciones recuperadas, metronidazol aparece por tratar otras infecciones concurrentes en pacientes con VIH, no como tratamiento de la neumocistosis.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Se recuperaron 10 publicaciones, ninguna es un ECA y ninguna evalúa metronidazol en neumocistosis. Se muestran las 8 más pertinentes, ordenadas con las revisiones primero.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [1545596](https://pubmed.ncbi.nlm.nih.gov/1545596/) | 1992 | Revisión | Mayo Clin Proc | Revisión general de antiparasitarios: nuevos agentes, resistencias y toxicidad. No aporta datos de eficacia de metronidazol en neumocistosis. |
| [7355683](https://pubmed.ncbi.nlm.nih.gov/7355683/) | 1980 | Revisión | Am Fam Physician | Resume los fármacos de elección antiparasitarios; para la neumonía por *Pneumocystis* cita trimetoprima-sulfametoxazol, no metronidazol. |
| [2996829](https://pubmed.ncbi.nlm.nih.gov/2996829/) | 1985 | Revisión | Clin Pharm | Revisión de infecciones oportunistas en el SIDA; la neumonía por *P. carinii* es la más frecuente. Sin datos de metronidazol. |
| [1782741](https://pubmed.ncbi.nlm.nih.gov/1782741/) | 1991 | Revisión | Clin Pharmacokinet | Justificación farmacocinética de la terapia antiprotozoaria en huéspedes normales e inmunodeprimidos. |
| [26518395](https://pubmed.ncbi.nlm.nih.gov/26518395/) | 2015 | Revisión | Top Antivir Med | Las infecciones oportunistas asociadas al VIH siguen siendo relevantes y conllevan mortalidad considerable. Sin datos de metronidazol. |
| [6771863](https://pubmed.ncbi.nlm.nih.gov/6771863/) | 1980 | Revisión | Rev Infect Dis | Crítica de ensayos de profilaxis antimicrobiana; no trata la neumocistosis de forma específica. |
| [6282154](https://pubmed.ncbi.nlm.nih.gov/6282154/) | 1982 | Caso clínico | Am Rev Respir Dis | Neumonía por *P. carinii* y citomegalovirus en un adulto previamente sano, tratado antes con metronidazol y tetraciclina por diarrea. El fármaco es un antecedente, no el tratamiento. |
| [2338506](https://pubmed.ncbi.nlm.nih.gov/2338506/) | 1990 | Caso clínico | Kansenshogaku Zasshi | Dos pacientes con SIDA; en uno, metronidazol resolvió una disentería amebiana y la neumonía por *P. carinii* apareció después. No hay efecto sobre la neumocistosis. |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 62224 | METRONIDAZOL NORMON 5 MG/ML SOLUCIÓN PARA PERFUSIÓN EFG | SOLUCIÓN PARA PERFUSIÓN | Laboratorios Normon S.A. | Comercializada |
| 60536 | ROZEX 7,5 MG/G GEL | GEL | Laboratorios Galderma S.A. | Comercializada |
| 34985 | FLAGYL 500 mg COMPRIMIDOS VAGINALES | COMPRIMIDO VAGINAL | Laboratorios Fidia Farmaceutica S.L. | Comercializada |
| 47656 | FLAGYL 125mg/5 ml SUSPENSION ORAL | SUSPENSIÓN ORAL | Laboratorios Fidia Farmaceutica S.L. | Comercializada |
| 90065 | METRONIDAZOL BASI 5 MG/ML SOLUCION PARA PERFUSION EFG | SOLUCIÓN PARA PERFUSIÓN | Laboratorios Basi Industria Farmaceutica S.A. | Comercializada |
| 89284 | INTIZOL VAGINAL 1.000 MG OVULOS | ÓVULO | Seid S.A. | Comercializada |
| 84614 | METRONIDAZOL AUROVITAS 250 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Aurovitas Spain, S.A.U. | Comercializada |
| 63884 | METRONIDAZOL VIÑAS 7,5 MG/G GEL | GEL | Laboratorios Vinas S.A. | Comercializada |
| 68091 | METRONIDAZOL ALTAN 5 MG/ML SOLUCION PARA PERFUSION EFG | SOLUCIÓN PARA PERFUSIÓN | Altan Pharmaceuticals Sa | Comercializada |
| 62223 | METRONIDAZOL NORMON 250 mg COMPRIMIDOS EFG | COMPRIMIDO | Laboratorios Normon S.A. | Comercializada |

Se muestran 10 de 17 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-metronidazol-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de METRONIDAZOL ALTAN 5 MG/ML SOLUCION PARA PERFUSION EFG (número de registro 68091), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Este medicamento se emplea en el tratamiento de infecciones graves causadas por microorganismos sensibles (ver sección 5.1).
> - Sepsis, Bacteriemia.
> - Infecciones de las heridas operatorias.
> - Absceso cerebral.

Fuente: [METRONIDAZOL ALTAN 5 MG/ML SOLUCION PARA PERFUSION EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/68091/FT_68091.html), sección 4.1 Indicaciones terapéuticas; número de registro 68091; ficha técnica actualizada: 2026-10-15; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-metronidazol-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existe ningún ensayo clínico ni estudio que evalúe metronidazol en neumocistosis. El mecanismo de acción del fármaco es incompatible con un hongo como *P. jirovecii*, y el puntaje alto del modelo parece un artefacto. Además, existe un tratamiento estándar establecido y distinto.

**Para avanzar se necesita:**
- Datos de mecanismo de acción confirmados desde una fuente farmacológica de referencia.
- Evidencia preclínica *in vitro* o en modelo animal que muestre actividad frente a *Pneumocystis*, antes de plantear cualquier estudio clínico.
- Información de seguridad completa (advertencias, contraindicaciones e interacciones) tomada de los prospectos autorizados.
- Reevaluar la priorización de otras predicciones del modelo con mayor respaldo biológico, ya que esta no justifica inversión adicional con los datos actuales.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: metronidazole prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49360d6f-c8b3-420e-af75-154cf7b05255) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: metronidazole prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49360d6f-c8b3-420e-af75-154cf7b05255) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de METRONIDAZOL ALTAN 5 MG/ML SOLUCION PARA PERFUSION EFG | Sección con fuente añadida | [METRONIDAZOL ALTAN 5 MG/ML SOLUCION PARA PERFUSION EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/68091/FT_68091.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

