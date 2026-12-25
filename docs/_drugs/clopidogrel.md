---
layout: default
title: Clopidogrel
parent: Solo predicción del modelo (L5)
nav_order: 200
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
monitor_inn: "CLOPIDOGREL"
predicted_indications: ["migraine with brainstem aura", "migraine disorder", "osteoarthritis", "tendinitis", "idiopathic granulomatous myositis", "myositis fibrosa", "rheumatoid arthritis"]
description: "Clopidogrel: nueva indicación predicha, Migraña con aura del tronco encefálico (migraine with brainstem aura) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: al menos 20"
---

# Clopidogrel
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **7** 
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

## Clopidogrel: Migraña con aura del tronco encefálico (migraine with brainstem aura)
{: .text-alpha }

## Resumen en Una Frase

Clopidogrel es un antiagregante plaquetario utilizado originalmente en el síndrome coronario agudo, el infarto de miocardio con elevación del ST y la embolia intracraneal.
El modelo TxGNN predice que podría ser efectivo para **migraña con aura del tronco encefálico**, pero actualmente hay **0 ensayos clínicos** y **15 publicaciones recuperadas** para esta indicación concreta. Solo unas pocas tratan directamente de clopidogrel en migraña con aura, sobre todo en pacientes con foramen oval permeable (FOP), y casi todas son estudios observacionales.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Migraña con aura del tronco encefálico (migraine with brainstem aura) |
| Puntaje de Predicción TxGNN | 0.9944 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 9; autorizadas no comercializadas: 7; revocadas o suspendidas: 4) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Clopidogrel (traducción no oficial): «El clopidogrel es un inhibidor de la activación y la agregación plaquetarias mediante la unión irreversible de su metabolito activo a la clase P2Y 12 de receptores de ADP de las plaquetas.» Texto original en inglés: "Clopidogrel is an inhibitor of platelet activation and aggregation through the irreversible binding of its active metabolite to the P2Y 12 class of ADP receptors on platelets." ([DailyMed: Plavix (clopidogrel) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de8b0b67-eb25-4684-83b5-7ad785314227), versión del 2025-05-30; consultado el 2026-11-19). Según lo conocido, clopidogrel es un antagonista del receptor plaquetario P2Y12. Su eficacia como antitrombótico en patología coronaria y cerebrovascular está comprobada, y mecanísticamente podría ser aplicable a ciertos tipos de migraña con aura.

La hipótesis de trabajo es que, en pacientes con cortocircuito derecha-izquierda (por ejemplo, FOP), la activación plaquetaria y la microembolia paradójica, junto con la liberación de mediadores vasoactivos y serotoninérgicos, podrían desencadenar el aura. Al inhibir la agregación plaquetaria, clopidogrel podría reducir esos episodios. Existe además cierta base preclínica sobre receptores P2Y12 en modelos animales de migraña.

Hay que ser cautos. Los datos disponibles se refieren sobre todo a la migraña con aura en pacientes con FOP o tras el cierre de defectos septales, no específicamente al aura del tronco encefálico. La evidencia se extrapola, por tanto, de una población más amplia, y la relación con las indicaciones cardiovasculares originales es indirecta (ambas comparten un componente trombótico/embólico).

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para esta indicación específica.

Como contexto, para la indicación más amplia de *migraña* (predicción de rango 2) sí existen ensayos con clopidogrel, entre ellos [NCT00799045](https://clinicaltrials.gov/study/NCT00799045) (CANOA, Fase 4, completado, 220 participantes) y [NCT05546320](https://clinicaltrials.gov/study/NCT05546320) (COMPETE, Fase 2, completado, 1000 participantes). No evalúan el aura del tronco encefálico específicamente.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [24836213](https://pubmed.ncbi.nlm.nih.gov/24836213/) | 2014 | ECA piloto | Cephalalgia | Estudio piloto aleatorizado de clopidogrel como tratamiento profiláctico de la migraña |
| [39989443](https://pubmed.ncbi.nlm.nih.gov/39989443/) | 2025 | Revisión sistemática | Headache | Revisa el papel de los fármacos antitrombóticos en la prevención de la migraña |
| [26908949](https://pubmed.ncbi.nlm.nih.gov/26908949/) | 2016 | ECA (cierre de FOP, no farmacológico) | European Heart Journal | Ensayo PRIMA de cierre percutáneo del FOP en migraña con aura; contexto, no evalúa clopidogrel |
| [32848048](https://pubmed.ncbi.nlm.nih.gov/32848048/) | 2020 | Cohorte/serie de casos | J Investig Med | Clopidogrel 75 mg/día añadido a la profilaxis habitual en migraña refractaria con FOP |
| [24770421](https://pubmed.ncbi.nlm.nih.gov/24770421/) | 2014 | Revisión retrospectiva | Cephalalgia | Clopidogrel como tratamiento primario en migrañosos con cortocircuito derecha-izquierda |
| [30478066](https://pubmed.ncbi.nlm.nih.gov/30478066/) | 2018 | Revisión retrospectiva | Neurology | Uso fuera de indicación de tienopiridinas en migraña con FOP |
| [16103551](https://pubmed.ncbi.nlm.nih.gov/16103551/) | 2005 | Cohorte | Heart | Clopidogrel redujo la migraña con aura tras el cierre transcatéter de FOP y defectos septales auriculares |
| [30478067](https://pubmed.ncbi.nlm.nih.gov/30478067/) | 2018 | Estudio piloto abierto (clase relacionada) | Neurology | Ticagrelor en migraña refractaria con FOP (estudio TRACTOR) |
| [15966922](https://pubmed.ncbi.nlm.nih.gov/15966922/) | 2005 | Serie de casos | J Interv Cardiol | Migraña intensa en 5 de 13 pacientes tras el cierre de defectos septales; alivio rápido con 300 mg de clopidogrel |
| [22992406](https://pubmed.ncbi.nlm.nih.gov/22992406/) | 2012 | Caso clínico (ticlopidina) | Cephalalgia | Migraña de novo tras el cierre de comunicación interauricular; respuesta a ticlopidina, análogo de clopidogrel |

---

## Información de Mercado en España

Los textos de indicación aprobada no están disponibles para estas autorizaciones.

<!-- review:begin es-lic-20261105-clopidogrel-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Se muestran 5 de las 20 autorizaciones vigentes, todas de medicamentos con clopidogrel como único principio activo. Las 20 están en vigor y ninguna está cancelada. Los textos de indicación aprobada no están disponibles para estas autorizaciones." Eliminado: afirmaba que el medicamento no está autorizado o comercializado en España, o que sus autorizaciones están revocadas o suspendidas, lo que no coincide con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-clopidogrel-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 109556003 | CLOPIDOGREL KRKA 75 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Krka D.D. Novo Mesto | Comercializada |
| 98069009 | PLAVIX 300 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Sanofi Winthrop Industrie | Comercializada |
| 89625 | CLOPIDOGREL MABO-FARMA 75 MG COMPRIMIDOS RECUBIERTOS CON PELÍCULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Mabo Farma S.A. | Comercializada |
| 76987 | CLOPIDOGREL AUROVITAS 75 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Aurovitas Spain, S.A.U. | Comercializada |
| 109556004 | CLOPIDOGREL KRKA 75 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Krka D.D. Novo Mesto | Comercializada |
| 98070001 | ISCOVER 75 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Sanofi Winthrop Industrie | Comercializada |
| 71676 | CLOPIDOGREL ALTER 75 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Laboratorios Alter S.A. | Comercializada |
| 71774 | CLOPIDOGREL ALMUS 75 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Almus Farmaceutica S.A.U. | Comercializada |
| 77638 | CLOPIDOGREL SUN 75 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Sun Pharmaceutical Industries (Europe) B.V. | Comercializada |
| 9555001 | CLOPIDOGREL TAD 75 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Tad Pharma Gmbh | Autorizada, no comercializada |

Se muestran 10 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

---

<!-- review:begin es-lsmpc-20261225-clopidogrel-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de CLOPIDOGREL MABO-FARMA 75 MG COMPRIMIDOS RECUBIERTOS CON PELÍCULA EFG (número de registro 89625), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Prevención secundaria de acontecimientos aterotrombóticos
> Clopidogrel está indicado en:
> - Pacientes adultos que han sufrido recientemente un infarto agudo de miocardio (desde pocos días antes hasta un máximo de 35 días), un infarto cerebral (desde 7 días antes hasta un máximo de 6 meses después) o que padecen enfermedad arterial periférica establecida.
> - Pacientes adultos que presentan un síndrome coronario agudo:
> - Síndrome coronario agudo sin elevación del segmento ST (angina inestable o infarto agudo de miocardio sin onda Q), incluyendo pacientes a los que se le ha colocado un stent después de una intervención coronaria percutánea, en combinación con ácido acetilsalicílico (AAS).
> - Pacientes con infarto agudo de miocardio con elevación del segmento ST, que son candidatos a terapia trombolítica, en combinación con AAS en pacientes sometidos a una intervención coronaria percutánea (incluyendo pacientes sometidos a la colocación de un stent) o que son candidatos a terapia trombolítica/fibrinolítica.

Fuente: [CLOPIDOGREL MABO-FARMA 75 MG COMPRIMIDOS RECUBIERTOS CON PELÍCULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/89625/FT_89625.html), sección 4.1 Indicaciones terapéuticas; número de registro 89625; ficha técnica actualizada: 2025-12-02; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-clopidogrel-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones (según el grafo de conocimiento, no el prospecto)**: insuficiencia hepática aguda, hepatitis, trastornos de la coagulación sanguínea, lesiones/traumatismos, púrpura trombocitopénica, úlcera péptica activa y hemorragia intracraneal.
- **Interacciones farmacológicas**: se registraron 100 interacciones. Entre las de nivel **mayor** figuran rabeprazol, omeprazol, esomeprazol (inhibidores de la bomba de protones), pioglitazona, loperamida y repaglinida. Entre las de nivel moderado figuran ácido acetilsalicílico, cimetidina, claritromicina, bupropión, morfina y lansoprazol.

Para las advertencias y precauciones oficiales, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Para la migraña con aura del tronco encefálico no hay ensayos clínicos y la evidencia se limita a estudios observacionales y series de casos extrapolados de migraña con aura asociada a FOP (L3). El puntaje de TxGNN es alto (0.9944), pero no compensa esa falta de evidencia directa. Para la indicación más amplia de migraña con cortocircuito derecha-izquierda hay evidencia más sólida, incluido un ECA publicado de clopidogrel más aspirina tras el cierre de comunicación interauricular (CANOA) y un ensayo multicéntrico reciente de tratamiento antitrombótico en migraña con FOP. Aun así, ningún ensayo de Fase 3 evalúa directamente clopidogrel en migraña.

**Para avanzar se necesita:**
- Reorientar la hipótesis hacia migraña con aura asociada a FOP o cortocircuito derecha-izquierda, donde existen más datos.
- Analizar los resultados detallados de los ensayos CANOA y COMPETE.
- Casos o series específicas de aura del tronco encefálico tratados con clopidogrel.
- Datos detallados del mecanismo de acción y del prospecto (advertencias y contraindicaciones oficiales).
- Un plan de seguimiento del riesgo hemorrágico y de las interacciones, en particular con inhibidores de la bomba de protones (omeprazol, esomeprazol) y otros antitrombóticos.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Se muestran 5 de las 20 autorizaciones vigentes, todas de medicamentos con clopidogrel como único principio activo. Las 20 están en vigor y " | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Plavix (clopidogrel) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de8b0b67-eb25-4684-83b5-7ad785314227) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de CLOPIDOGREL MABO-FARMA 75 MG COMPRIMIDOS RECUBIERTOS CON PELÍCULA EFG | Sección con fuente añadida | [CLOPIDOGREL MABO-FARMA 75 MG COMPRIMIDOS RECUBIERTOS CON PELÍCULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/89625/FT_89625.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

