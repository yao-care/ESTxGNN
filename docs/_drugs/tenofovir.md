---
layout: default
title: Tenofovir
parent: Solo predicción del modelo (L5)
nav_order: 775
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "TENOFOVIR"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
description: "Tenofovir: nueva indicación predicha, Síndrome de inmunodeficiencia adquirida felina (feline acquired immunodeficiency syndrome) (nivel de evidencia L5). Indicación original: No consta en los datos l…"
---

# Tenofovir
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

## Tenofovir: Síndrome de inmunodeficiencia adquirida felina (feline acquired immunodeficiency syndrome)
{: .text-alpha }

## Resumen en Una Frase

Tenofovir es un inhibidor nucleotídico de la transcriptasa inversa, originalmente utilizado para el tratamiento de la infección crónica por el virus de la hepatitis B, la infección por VIH y el SIDA.
El modelo TxGNN predice que podría ser efectivo para **síndrome de inmunodeficiencia adquirida felina**, con **0 ensayos clínicos** y **2 publicaciones** preclínicas en animales que respaldan esta dirección. Se trata de una indicación veterinaria, no de una nueva indicación en humanos.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Síndrome de inmunodeficiencia adquirida felina (feline acquired immunodeficiency syndrome) |
| Puntaje de Predicción TxGNN | 0.9996 |
| Nivel de Evidencia | L5 (solo estudios preclínicos en animales; la clasificación interna de los datos indica L3) |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 11 de 17; autorizadas no comercializadas: 2; revocadas o suspendidas: 4) |
| Número de Autorizaciones | 17 (comercializadas: 11) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Tenofovir (traducción no oficial): «El tenofovir alafenamida es un fármaco antiviral contra el virus de la hepatitis B. […] El tenofovir alafenamida es un profármaco fosfonamidato del tenofovir (análogo del 2'-desoxiadenosín monofosfato). El tenofovir alafenamida, como compuesto lipofílico permeable a las células, ingresa en los hepatocitos primarios por difusión pasiva y a través de los transportadores de captación hepática OATP1B1 y OATP1B3.» Texto original en inglés: "Tenofovir alafenamide is an antiviral drug against the hepatitis B virus. […] Tenofovir alafenamide is a phosphonamidate prodrug of tenofovir (2'-deoxyadenosine monophosphate analog). Tenofovir alafenamide as a lipophilic cell-permeant compound enters primary hepatocytes by passive diffusion and by the hepatic uptake transporters OATP1B1 and OATP1B3." ([DailyMed: Vemlidy (tenofovir alafenamide) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=72e6b33c-0351-4070-9172-eeaa186c01d2), versión del 2025-07-14; consultado el 2026-12-01). Según la información conocida, tenofovir es un análogo nucleotídico que, tras su activación intracelular a tenofovir difosfato, inhibe la transcriptasa inversa viral. Su eficacia en VIH y hepatitis B está establecida.

El virus de la inmunodeficiencia felina (FIV) es un lentivirus con una transcriptasa inversa homóloga a la del VIH-1, por lo que el mecanismo original podría trasladarse. Hay un estudio en gatos infectados con FIV tratados con el compuesto original PMPA (tenofovir) y otro de 2023 con terapia antirretroviral combinada.

Cabe señalar que el puntaje TxGNN, muy alto, refleja en gran medida la similitud con el VIH, que ya es una indicación aprobada. La enfermedad es veterinaria y no hay ensayos clínicos en humanos, por lo que el hallazgo no es directamente aplicable al reposicionamiento en medicina humana.

Las otras predicciones del modelo tienen un puntaje casi idéntico: simian immunodeficiency virus infection (modelo animal del VIH, con 20 publicaciones, mayormente estudios en macacos de profilaxis pre y postexposición) y un trastorno del neurodesarrollo raro sin ninguna evidencia ni vínculo mecanístico (nivel L5, Hold). Esto sugiere un poder discriminativo limitado del puntaje.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [37112803](https://pubmed.ncbi.nlm.nih.gov/37112803/) | 2023 | Preclínico in vivo | Viruses | Evaluó la farmacocinética y los resultados clínicos de una terapia antirretroviral combinada (dolutegravir, tenofovir y emtricitabina) en gatos infectados con FIV, que carecen de una terapia definitiva |
| [24782459](https://pubmed.ncbi.nlm.nih.gov/24782459/) | 2015 | Preclínico in vivo | J Feline Med Surg | Tratamiento antiviral con PMPA (tenofovir) en gatos infectados naturalmente con FIV; los antivirales humanos usados experimentalmente se han asociado a efectos adversos graves |

## Información de Mercado en España

Los textos de indicación aprobada no están disponibles en los datos compilados.

<!-- review:begin es-lic-20261105-tenofovir-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Se listan 5 de las 17 autorizaciones vigentes (todas de principio activo único). Los textos de indicación aprobada no están disponibles en los datos compilados." Eliminado: el número o el estado de comercialización de las autorizaciones no coincidía con los datos de CIMA (AEMPS) reconstruidos por principio activo el 2026-11-05. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261105-tenofovir-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 82360 | TENOFOVIR DISOPROXILO GLENMARK 245 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Glenmark Arzneimittel Gmbh | Comercializada |
| 83226 | TENOFOVIR DISOPROXILO CIPLA 245 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Cipla Europe N.V. | Comercializada |
| 84407 | TENOFOVIR DISOPROXILO ACCORPHARMA 245 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Accord Healthcare S.L.U. | Comercializada |
| 80476 | TENOFOVIR DISOPROXILO TEVA 245 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Teva Pharma S.L.U. | Comercializada |
| 101200004 | Viread 123 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Gilead Sciences Ireland Unlimited Company | Comercializada |
| 101200003 | Viread 33 mg/g GRANULOS | GRANULADO | Gilead Sciences Ireland Unlimited Company | Comercializada |
| 101200008 | Viread 204 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Gilead Sciences Ireland Unlimited Company | Comercializada |
| 82332 | TENOFOVIR DISOPROXILO AUROVITAS 245 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Aurovitas Spain, S.A.U. | Comercializada |
| 01200001 | VIREAD 245 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Gilead Sciences Ireland Unlimited Company | Comercializada |
| 83134 | TENOFOVIR DISOPROXILO MACLEODS 245 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Macleods Pharma Espana S.L.U. | Comercializada |

Se muestran 10 de 17 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

<!-- review:begin es-lsmpc-20261225-tenofovir-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TENOFOVIR DISOPROXILO TEVA 245 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG (número de registro 80476), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Infección por VIH-1
> Tenofovir Disoproxilo Teva está indicado en combinación con otros fármacos antirretrovirales para el tratamiento de adultos infectados por el VIH-1.

Fuente: [TENOFOVIR DISOPROXILO TEVA 245 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/80476/FT_80476.html), sección 4.1 Indicaciones terapéuticas; número de registro 80476; ficha técnica actualizada: 2026-10-05; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-tenofovir-1 -->

## Consideraciones de Seguridad

- **Enfermedades asociadas a contraindicación o precaución en el grafo de conocimiento** (no proceden del prospecto): insuficiencia hepática, enfermedad hepática, enfermedad renal, síndrome de Fanconi, hipofosfatemia, osteomalacia, raquitismo, acidosis láctica, hígado graso y esteatohepatitis no alcohólica, hipertrigliceridemia, síndrome de QT largo y torsade de pointes, epilepsia, hepatitis C, entre otras.
- No se dispone de datos de interacciones farmacológicas en los datos compilados.
- Consultar el prospecto para la información oficial de advertencias y contraindicaciones.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La única evidencia disponible son dos estudios preclínicos en gatos, sin ensayos clínicos, y la indicación es veterinaria, por lo que no constituye un reposicionamiento en humanos. El puntaje TxGNN alto refleja sobre todo la similitud con el VIH, ya aprobado.

**Para avanzar se necesita:**
- Decidir si el interés es veterinario o humano; en este último caso, la predicción no aporta una nueva indicación.
- Obtener advertencias y contraindicaciones del prospecto de AEMPS (hueco de datos bloqueante para el cribado de seguridad).
- Obtener datos del mecanismo de acción desde DrugBank.
- Disponer de estudios controlados en gatos (tamaño muestral, controles) y evaluar la seguridad renal y ósea en esa especie.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "Se listan 5 de las 17 autorizaciones vigentes (todas de principio activo único)" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Vemlidy (tenofovir alafenamide) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=72e6b33c-0351-4070-9172-eeaa186c01d2) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de TENOFOVIR DISOPROXILO TEVA 245 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | Sección con fuente añadida | [TENOFOVIR DISOPROXILO TEVA 245 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/80476/FT_80476.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

