---
layout: default
title: Tobramicina
parent: Solo predicción del modelo (L5)
nav_order: 1060
evidence_level: L5
indication_count: 10
drugbank_id: DB00684
monitor_inn: "Tobramycin"
predicted_indications: ["exposure keratitis", "non-human animal disease", "otitis externa", "postinfectious vasculitis", "post-bacterial disorder", "post-infectious syndrome", "infective urethral stricture", "Chagas cardiomyopathy", "infection-related hemolytic uremic syndrome", "epidemic keratoconjunctivitis"]
last_modified_at: 2026-12-25
description: "Tobramicina: nueva indicación predicha, Queratitis por exposición (exposure keratitis) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 18 (comercializadas: 10)"
---

# Tobramicina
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

## Tobramicina: Queratitis por exposición (exposure keratitis)
{: .text-alpha }

## Resumen en Una Frase

Tobramicina es un antibiótico aminoglucósido que ya se comercializa en España en varias formas farmacéuticas.
El modelo TxGNN predice que podría ser útil para **Queratitis por exposición (exposure keratitis)**, pero actualmente hay **0 ensayos clínicos** y **8 publicaciones** relacionadas con el tema.
Ninguna de esas publicaciones estudia la tobramicina en esta enfermedad, por lo que la predicción sigue siendo muy preliminar.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Queratitis por exposición (exposure keratitis) |
| Puntaje de Predicción TxGNN | 0.9993 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 10 de 18; revocadas o suspendidas: 8) |
| Número de Autorizaciones | 18 (comercializadas: 10) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Tobramicina (traducción no oficial): «La tobramicina es un antibacteriano aminoglucósido. […] La tobramicina es un antibacteriano aminoglucósido producido por Streptomyces tenebrarius. Actúa principalmente alterando la síntesis de proteínas, lo que provoca una alteración de la permeabilidad de la membrana celular, la disrupción progresiva de la envoltura celular y, finalmente, la muerte celular.» Texto original en inglés: "Tobramycin is an aminoglycoside antibacterial. […] Tobramycin is an aminoglycoside antibacterial produced by Streptomyces tenebrarius. It acts primarily by disrupting protein synthesis leading to altered cell membrane permeability, progressive disruption of the cell envelope, and eventual cell death." ([DailyMed: Tobi Podhaler (tobramycin) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c4b5bb1f-e158-4ac1-9c35-e98a416c743a), versión del 2026-04-15; consultado el 2026-12-21). Se sabe que la tobramicina pertenece a la clase de los aminoglucósidos y que se usa como antibacteriano en distintas vías de administración, incluida la oftálmica. Mecanísticamente, su papel en la queratitis por exposición se limitaría a tratar una posible infección bacteriana sobre una córnea dañada.

La queratitis por exposición se debe a una cobertura insuficiente de la córnea por los párpados y a su desecación. No es, en principio, una enfermedad infecciosa. La tobramicina no corregiría esa causa de fondo y, como mucho, serviría para tratar una sobreinfección bacteriana secundaria. Uno de los casos clínicos recogidos describe una queratitis bacteriana por *Shewanella algae* multirresistente en un paciente que no podía cerrar los ojos voluntariamente. Es un contexto parecido, pero no demuestra que la tobramicina sea eficaz.

Además, un estudio in vitro mostró toxicidad de los aminoglucósidos sobre las células del epitelio corneal. Esto es una preocupación real en una superficie ocular ya comprometida. El puntaje del modelo es alto, pero las publicaciones aportadas no respaldan por sí solas un beneficio clínico.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Ninguna de las publicaciones evalúa la tobramicina como tratamiento de la queratitis por exposición. Se trata de estudios in vitro, casos clínicos y series sobre queratitis en general.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [2707046](https://pubmed.ncbi.nlm.nih.gov/2707046/) | 1989 | Estudio in vitro | Current Eye Research | Compara la toxicidad de cuatro aminoglucósidos (neomicina, gentamicina, tobramicina y amikacina) en cultivos de células epiteliales corneales de conejo. Es una señal de seguridad, no de eficacia. |
| [12861116](https://pubmed.ncbi.nlm.nih.gov/12861116/) | 2003 | Reporte de caso | Eye & Contact Lens | Queratitis bilateral por *Staphylococcus aureus* resistente a meticilina tras queratectomía fotorrefractiva. |
| [11581057](https://pubmed.ncbi.nlm.nih.gov/11581057/) | 2001 | Reporte de caso | Ophthalmology | Queratitis y úlcera por *Bacillus cereus* asociadas al uso de lentes de contacto. |
| [34987857](https://pubmed.ncbi.nlm.nih.gov/34987857/) | 2021 | Reporte de caso | Oxford Medical Case Reports | Queratitis bacteriana por *Shewanella algae* multirresistente en un paciente que no podía cerrar los ojos, sin exposición marina. |
| [14574976](https://pubmed.ncbi.nlm.nih.gov/14574976/) | 2003 | Reporte de caso | Yan ke xue bao (Eye Science) | Dellen corneal paracentral como signo poco frecuente de la oftalmopatía de Graves. |
| [42842711](https://pubmed.ncbi.nlm.nih.gov/42842711/) | 2026 | Cohorte retrospectiva | Cornea | Compara características, sensibilidad antimicrobiana, tratamiento y resultados de la queratitis por *S. aureus* resistente y sensible a meticilina (evidencia indirecta). |
| [17228760](https://pubmed.ncbi.nlm.nih.gov/17228760/) | 2006 | Estudio in vitro | Nippon Ganka Gakkai Zasshi | Concentración mínima inhibitoria y efecto postantibiótico de colirios antibióticos sobre aislados de queratitis infecciosa en Japón. |
| [42358321](https://pubmed.ncbi.nlm.nih.gov/42358321/) | 2026 | Estudio in vitro (veterinario) | Frontiers in Veterinary Science | Efecto de la fluorometolona sobre la sensibilidad antibiótica de bacterias oculares caninas. |

---

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 65262 | TOBRAMICINA NORMON 50 mg/2 ml SOLUCION INYECTABLE EFG | SOLUCIÓN INYECTABLE | Laboratorios Normon S.A. | Comercializada |
| 68621 | BRAMITOB 300 mg/4 ml SOLUCION PARA INHALACION POR NEBULIZADOR | SOLUCIÓN PARA INHALACIÓN POR NEBULIZADOR | Chiesi España S.A.U. | Comercializada |
| 57594 | TOBREX 3 MG/ML COLIRIO EN SOLUCIÓN | COLIRIO EN SOLUCIÓN | Novartis Farmaceutica S.A. | Comercializada |
| 65261 | TOBRAMICINA NORMON 100 mg/2 ml SOLUCION INYECTABLE EFG | SOLUCIÓN INYECTABLE | Laboratorios Normon S.A. | Comercializada |
| 57593 | TOBREX UNGÜENTO OFTÁLMICO 3 MG/G POMADA OFTÁLMICA | POMADA OFTÁLMICA | Novartis Farmaceutica S.A. | Comercializada |
| 84187 | TOBRAMICINA ALTAN 300 MG/5 ML SOLUCION PARA INHALACION POR NEBULIZADOR | SOLUCIÓN PARA INHALACIÓN POR NEBULIZADOR | Altan Pharmaceuticals Sa | Comercializada |
| 10652002 | TOBI PODHALER 28 mg POLVO PARA INHALACION (CAPSULA DURA) | POLVO PARA INHALACIÓN (CÁPSULA DURA) | Viatris Healthcare Limited | Comercializada |
| 181350001 | VANTOBRA 170 MG SOLUCION PARA INHALACION POR NEBULIZADOR | SOLUCIÓN PARA INHALACIÓN POR NEBULIZADOR | Pari Pharma Gmbh | Comercializada |
| 75344 | TOBRAMICINA ACCORD 300 mg / 5 ml SOLUCION PARA INHALACION POR NEBULIZADOR | SOLUCIÓN PARA INHALACIÓN POR NEBULIZADOR | Accord Healthcare S.L.U. | Comercializada |
| 77752 | URSITAN 3 MG/ML COLIRIO EN SOLUCION EN ENVASES UNIDOSIS | COLIRIO EN SOLUCIÓN EN ENVASE UNIDOSIS | Laboratorios Salvat S.A. | Comercializada |

Se muestran 10 de 18 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

La tobramicina figura como **comercializada** en España. Los registros locales incluyen medicamentos de un solo principio activo en estas formas farmacéuticas:

- Solución para perfusión intravenosa
- Solución inyectable
- Solución para inhalación por nebulizador
- Polvo para inhalación (cápsula dura)
- Colirio en solución, incluido el formato unidosis
- Pomada oftálmica

Esto muestra que existen presentaciones oftálmicas, la vía lógica para una posible aplicación en la superficie ocular. No implica que la queratitis por exposición sea una indicación autorizada.

---

<!-- review:begin es-lsmpc-20261225-tobramicina-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TOBRAMICINA ALTAN 300 MG/5 ML SOLUCION PARA INHALACION POR NEBULIZADOR (número de registro 84187), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> 4.1 Indicaciones terapéuticas
> Tobramicina está indicado en pacientes de 6 años de edad o mayores, con fibrosis quística (FQ) para tratamiento de larga duración de las infecciones pulmonares crónicas debidas a Pseudomonas aeruginosa.

Fuente: [TOBRAMICINA ALTAN 300 MG/5 ML SOLUCION PARA INHALACION POR NEBULIZADOR — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/84187/FT_84187.html), sección 4.1 Indicaciones terapéuticas; número de registro 84187; ficha técnica actualizada: 2026-10-28; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-tobramicina-1 -->

## Consideraciones de Seguridad

- **Toxicidad sobre el epitelio corneal:** un estudio in vitro en células epiteliales corneales de conejo mostró toxicidad de los aminoglucósidos, incluida la tobramicina. Esto es relevante en una córnea ya dañada por la desecación.

Para el resto de la información de seguridad (advertencias, contraindicaciones e interacciones), consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La queratitis por exposición no es principalmente infecciosa, y ninguna publicación ni ensayo estudia la tobramicina en esta enfermedad. Además, existe una señal de toxicidad sobre el epitelio corneal. El puntaje alto del modelo (0,9993) no basta para avanzar.

**Para avanzar se necesita:**
- Estudios clínicos o de series de casos que evalúen directamente la tobramicina tópica en queratitis por exposición, sobre todo en pacientes con sobreinfección bacteriana documentada.
- Datos sobre el mecanismo de acción y la relación entre la indicación original y la nueva.
- Evaluación de la tolerancia corneal de la tobramicina tópica en una superficie ocular comprometida.
- Revisión de las advertencias y contraindicaciones del prospecto de las presentaciones oftálmicas.
- Comparación con las medidas habituales de protección de la superficie ocular (lubricación, oclusión y cierre palpebral).

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Tobi Podhaler (tobramycin) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c4b5bb1f-e158-4ac1-9c35-e98a416c743a) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Tobi Podhaler (tobramycin) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c4b5bb1f-e158-4ac1-9c35-e98a416c743a) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TOBRAMICINA ALTAN 300 MG/5 ML SOLUCION PARA INHALACION POR NEBULIZADOR | Sección con fuente añadida | [TOBRAMICINA ALTAN 300 MG/5 ML SOLUCION PARA INHALACION POR NEBULIZADOR — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/84187/FT_84187.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

