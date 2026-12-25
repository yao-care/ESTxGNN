---
layout: default
title: Budesonida
parent: Solo predicción del modelo (L5)
nav_order: 160
evidence_level: L5
indication_count: 10
drugbank_id: DB01222
monitor_inn: "Budesonide"
predicted_indications: ["atopic eczema", "bronchitis", "dermatitis, atopic", "polyp of vocal cord", "polyp of middle ear", "epulis", "fibroepithelial polyp", "uterine polyp", "polyp of frontal sinus", "polyp of external auditory canal"]
last_modified_at: 2026-12-25
description: "Budesonida: nueva indicación predicha, eccema atópico (atopic eczema) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: al menos 20"
---

# Budesonida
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

## Budesonida: eccema atópico (atopic eczema)
{: .text-alpha }

## Resumen en Una Frase

Budesonida es un glucocorticoide con actividad antiinflamatoria e inmunosupresora, comercializado en España en múltiples formas farmacéuticas (inhalación, nasal, rectal, oral y bucodispersable).
El modelo TxGNN predice que podría ser efectivo para **eccema atópico (atopic eczema)**, pero actualmente **no hay ensayos clínicos** y la literatura recuperada **no evalúa a la budesonida como tratamiento de esta enfermedad**.
La predicción se apoya, por tanto, solo en el modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | eccema atópico (atopic eczema) |
| Puntaje de Predicción TxGNN | 0.9996 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: al menos 19; revocadas o suspendidas: 1) |
| Número de Autorizaciones | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Budesonida (traducción no oficial): «La budesonida es un corticosteroide antiinflamatorio que presenta una potente actividad glucocorticoide y una débil actividad mineralocorticoide. En modelos estándar in vitro y en animales, la budesonida tiene una afinidad por el receptor de glucocorticoides aproximadamente 200 veces mayor y una potencia antiinflamatoria tópica 1000 veces mayor que el cortisol (ensayo de edema auricular inducido por aceite de crotón en ratas).» Texto original en inglés: "Budesonide is an anti-inflammatory corticosteroid that exhibits potent glucocorticoid activity and weak mineralocorticoid activity. In standard in vitro and animal models, budesonide has approximately a 200-fold higher affinity for the glucocorticoid receptor and a 1000-fold higher topical anti-inflammatory potency than cortisol (rat croton oil ear edema assay)." ([DailyMed: Budesonide Inhalation Suspension (budesonide) prescribing information, Cipla USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c52c5382-1400-44b9-95be-a30e1cf706da), versión del 2026-06-10; consultado el 2026-12-21). Según la información conocida, la budesonida es un glucocorticoide con actividad antiinflamatoria e inmunosupresora, y mecanísticamente esa acción podría ser aplicable a una enfermedad inflamatoria de la piel como el eccema atópico.

Sin embargo, la literatura recuperada no prueba la budesonida como tratamiento de esta enfermedad. La mayoría de los artículos tratan de alergia de contacto e hipersensibilidad a la propia budesonida (pruebas epicutáneas, dermatitis alérgica sistémica), esofagitis eosinofílica y asma. Solo un trabajo de formulación sobre retención cutánea de budesonida (PMID 35056927) se relaciona con la administración tópica.

Por ello, el puntaje elevado del modelo no está respaldado por datos clínicos directos. Los estudios sobre sensibilización a corticoides añaden además una señal de precaución.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para esta predicción.

## Evidencia de Literatura

Ninguna de las publicaciones recuperadas estudia la budesonida como tratamiento del eccema atópico. Se listan las más cercanas al tema:

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [35056927](https://pubmed.ncbi.nlm.nih.gov/35056927/) | 2021 | Preclínico/Formulación | Pharmaceutics | Estrategias de ciclodextrina e hidrogeles de poloxámero para mejorar la retención cutánea de budesonida (estudio ex vivo) |
| [9496795](https://pubmed.ncbi.nlm.nih.gov/9496795/) | 1998 | Estudio abierto longitudinal | Pediatric Dermatology | Mide con knemometría el efecto de budesonida tópica sobre el crecimiento a corto plazo en 14 niños con dermatitis atópica (evaluación de seguridad sistémica) |
| [33931866](https://pubmed.ncbi.nlm.nih.gov/33931866/) | 2021 | Cohorte (pruebas epicutáneas) | Contact Dermatitis | Alergia a budesonida en Italia, con tendencia decreciente en las dos últimas décadas |
| [26344737](https://pubmed.ncbi.nlm.nih.gov/26344737/) | 2015 | Cohorte | Actas Dermo-Sifiliográficas | Características clínicas de pacientes con alergia a corticoides en una clínica de alergia cutánea |
| [14616123](https://pubmed.ncbi.nlm.nih.gov/14616123/) | 2003 | Revisión | Allergy | Alergia de contacto e inmediata a corticoides en pacientes con asma |
| [19571596](https://pubmed.ncbi.nlm.nih.gov/19571596/) | 2009 | Revisión | Neuroimmunomodulation | Supresión suprarrenal por corticoides intranasales, con mención de la dermatitis atópica como comorbilidad |
| [35184304](https://pubmed.ncbi.nlm.nih.gov/35184304/) | 2022 | Reporte de caso | Contact Dermatitis | Dermatitis alérgica sistémica tras prueba epicutánea con budesonida |
| [37927648](https://pubmed.ncbi.nlm.nih.gov/37927648/) | 2023 | Reporte de caso | Cureus | Angioedema y urticaria inducidos por corticoides en un paciente con antecedente de dermatitis atópica |
| [31705907](https://pubmed.ncbi.nlm.nih.gov/31705907/) | 2020 | Revisión | J Allergy Clin Immunol | Terapias emergentes para la esofagitis eosinofílica (no es eccema atópico) |

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 61728 | ENTOCORD 3 mg CAPSULAS DE LIBERACION MODIFICADA | CÁPSULA DURA DE LIBERACIÓN MODIFICADA | Tillotts Pharma Gmbh | Comercializada |
| 83987 | BUDESONIDA ALDO-UNION 100 MICROGRAMOS/PULSACION SUSPENSION PARA INHALACION EN ENVASE A PRESION | SUSPENSIÓN PARA INHALACIÓN EN ENVASE A PRESIÓN | Laboratorio Aldo Union S.L. | Comercializada |
| 88386 | INTESTIFALK 4 MG SUPOSITORIOS | SUPOSITORIO | Dr. Falk Pharma Gmbh | Comercializada |
| 67103 | NOVOPULM NOVOLIZER 400 microgramos POLVO PARA INHALACION | POLVO PARA INHALACIÓN | Viatris Healthcare Limited | Comercializada |
| 1171254003 | JORVEZA 1 MG COMPRIMIDO BUCODISPERSABLE | COMPRIMIDO BUCODISPERSABLE | Dr. Falk Pharma Gmbh | Comercializada |
| 85219 | BUDENA 0,25 MG/ML SUSPENSION PARA INHALACION POR NEBULIZADOR | SUSPENSIÓN PARA INHALACIÓN POR NEBULIZADOR | Laboratorio Aldo Union S.L. | Comercializada |
| 59035 | BUDESONIDA PULMICTAN 200 microgramos/INHALACION SUSPENSION PARA INHALACION EN ENVASE A PRESION | SUSPENSIÓN PARA INHALACIÓN EN ENVASE A PRESIÓN | Laboratorio Reig Jofre, S.A. | Comercializada |
| 59298 | PULMICORT 0,25 mg/ml SUSPENSION PARA INHALACION POR NEBULIZADOR | SUSPENSIÓN PARA INHALACIÓN POR NEBULIZADOR | Astrazeneca Farmaceutica Spain S.A. | Comercializada |
| 68406 | BUDESONIDA ALDO-UNION 64 microgramos SUSPENSION PARA PULVERIZACION NASAL EFG | SUSPENSIÓN PARA PULVERIZACIÓN NASAL | Laboratorio Aldo Union S.L. | Comercializada |
| 66943 | BUDESONIDA ALDO-UNION 0,25 mg/ml SUSPENSION PARA INHALACION POR NEBULIZADOR | SUSPENSIÓN PARA INHALACIÓN POR NEBULIZADOR | Laboratorio Aldo Union S.L. | Comercializada |

Se muestran 10 de al menos 20 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas. Los datos de este informe solo incluyen parte de las autorizaciones.

<!-- licenses:end -->

La lista de autorizaciones puede ser parcial: hay al menos 20 autorizaciones, de las cuales 19 están vigentes y 1 cancelada.

<!-- review:begin es-lsmpc-20261225-budesonida-1 -->

## Indicaciones autorizadas en España

El texto siguiente está tomado literalmente de la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de BUDESONIDA EASYHALER 400 microgramos POLVO PARA INHALACION (número de registro 66671), publicada por la AEMPS (CIMA). Se refiere a la indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta.

> Tratamiento del asma persistente leve, moderado y grave.
> (Nota: Budesonida Easyhaler no es adecuada para el tratamiento de ataques de asma agudos.)

Fuente: [BUDESONIDA EASYHALER 400 microgramos POLVO PARA INHALACION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/66671/FT_66671.html), sección 4.1 Indicaciones terapéuticas; número de registro 66671; ficha técnica actualizada: 2026-04-13; consultado el 2026-12-25.

<!-- review:end es-lsmpc-20261225-budesonida-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

Como señal derivada de la literatura recuperada, se han descrito reacciones de hipersensibilidad y alergia de contacto a la budesonida y a otros corticoides, incluso en pacientes con dermatitis atópica. También se ha descrito supresión suprarrenal con corticoides intranasales.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existen ensayos clínicos ni estudios publicados que evalúen la budesonida como tratamiento del eccema atópico; las publicaciones recuperadas son indirectas (alergia de contacto, formulación, otras enfermedades). El puntaje de 0,9996 refleja solo la predicción del modelo, por lo que el nivel de evidencia es L5.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (MOA) y del prospecto (advertencias y contraindicaciones) de la AEMPS, hoy ausentes.
- Estudios clínicos que evalúen la budesonida tópica en eccema atópico, incluyendo el riesgo de sensibilización de contacto.
- Análisis de compatibilidad de vías de administración y de formulaciones tópicas, ya que ninguna de las autorizaciones listadas es de uso cutáneo.
- Evaluación de seguridad sistémica en población pediátrica.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Budesonide Inhalation Suspension (budesonide) prescribing information, Cipla USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c52c5382-1400-44b9-95be-a30e1cf706da) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Budesonide Inhalation Suspension (budesonide) prescribing information, Cipla USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c52c5382-1400-44b9-95be-a30e1cf706da) |
| 2026-12-25 | Se cita la sección 4.1 Indicaciones terapéuticas de la ficha técnica española de BUDESONIDA EASYHALER 400 microgramos POLVO PARA INHALACION | Sección con fuente añadida | [BUDESONIDA EASYHALER 400 microgramos POLVO PARA INHALACION — ficha técnica (AEMPS CIMA)](https://cima.aemps.es/cima/dochtml/ft/66671/FT_66671.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

