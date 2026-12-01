---
layout: default
title: Voxilaprevir
parent: Solo predicción del modelo (L5)
nav_order: 860
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "voxilaprevir"
predicted_indications: ["hepatitis B virus infection", "hepatitis E virus infection", "hepatitis, viral, animal", "hepatitis A virus infection", "Omsk hemorrhagic fever", "Kyasanur forest disease", "HIV infectious disease", "chronic hepatitis B virus infection", "simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome"]
description: "Voxilaprevir: nueva indicación predicha, Infección por virus de la hepatitis B (hepatitis B virus infection) (nivel de evidencia L5). En España, autorizaciones de la AEMPS: 1 (comercializadas: 1)"
---

# Voxilaprevir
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

## Voxilaprevir: Infección por virus de la hepatitis B (hepatitis B virus infection)
{: .text-alpha }

## Resumen en Una Frase

Voxilaprevir es un inhibidor de la proteasa NS3/4A del virus de la hepatitis C (VHC), utilizado originalmente para tratar la infección crónica por VHC, y en los datos de CIMA (AEMPS) consta dentro de la combinación Vosevi.
El modelo TxGNN predice que podría ser efectivo para **infección por virus de la hepatitis B**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección.

<!-- review:begin es-lic-20261201s-voxilaprevir-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Voxilaprevir es un inhibidor de la proteasa NS3/4A del virus de la hepatitis C (VHC), utilizado originalmente para tratar la infección crónica por VHC, y se comercializa en Espana dentro de la combinación Vosevi." Se retiran las cifras o el estado de las autorizaciones escritos en el texto (revisión 2026-12-01), porque cambian con los datos de CIMA (AEMPS), que se actualizan cada semana. Las cifras y el estado actuales figuran en el Resumen rápido y en la tabla de Información de Mercado en España. Fuente: [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html).

<!-- review:end es-lic-20261201s-voxilaprevir-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Infección por virus de la hepatitis B (hepatitis B virus infection) |
| Puntaje de Predicción TxGNN | 0.9984 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en España | Comercializado (autorizaciones comercializadas: 1 de 1) |
| Número de Autorizaciones | 1 (comercializadas: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Voxilaprevir es (traducción no oficial): «Inhibidor de la serina proteasa NS3/NS4A del virus de la hepatitis C». Texto original en inglés: "Hepatitis C virus serine protease, NS3/NS4A inhibitor" ([ChEMBL CHEMBL3707372 (voxilaprevir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3707372), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, voxilaprevir es un inhibidor de la proteasa NS3/4A del VHC que se administra en combinación con sofosbuvir y velpatasvir, y su eficacia en la hepatitis C está bien establecida.

La relación mecanística con la hepatitis B es débil. El VHB no codifica una proteasa de tipo NS3/4A; sus dianas clave son la polimerasa y la cápside/core. El puntaje elevado proviene del modelo TxGNN (deep learning) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas dentro de la categoría "hepatitis viral", no evidencia biológica ni una base farmacológica concreta.

Además, la necesidad terapéutica en hepatitis B ya está cubierta por los análogos de nucleós(t)idos. Por ello la predicción debe considerarse una hipótesis computacional sin respaldo experimental.

**Otras predicciones del modelo (todas con nivel L5, salvo VIH en L4, y decisión Hold):** hepatitis E (0.9971), hepatitis viral animal (0.9970), hepatitis A (0.9970), fiebre hemorrágica de Omsk (0.9970), enfermedad del bosque de Kyasanur (0.9969), infección por VIH (0.9932), hepatitis B crónica (0.9921), infección por virus de inmunodeficiencia simia (0.9907) e inmunodeficiencia adquirida felina (0.9907). Solo en los flavivirus (Omsk y Kyasanur) existe un vínculo especulativo, por la proteasa NS2B/NS3 distantemente homóloga a la del VHC; no hay datos que demuestren inhibición por voxilaprevir.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para la hepatitis B.

*Nota:* para otras indicaciones predichas aparecen ensayos que son en realidad estudios de VHC (por ejemplo, NCT02185794, NCT02402452, NCT04695769 para hepatitis A; NCT03823911 para VIH). Se trata de evidencia indirecta, no evalúan voxilaprevir en esas enfermedades y no respaldan las nuevas indicaciones.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para la hepatitis B.

*Nota:* la literatura asociada a la predicción de VIH (revisiones sobre antivirales de acción directa, estudios de retratamiento de VHC en pacientes coinfectados) trata del uso de voxilaprevir en VHC y no respalda una indicación anti-VIH.

---

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 1171223001 | VOSEVI 400 MG/100 MG/100 MG COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Gilead Sciences Ireland Unlimited Company | Comercializada |

Se muestra la única autorización con este principio activo en los datos de CIMA (AEMPS).

<!-- licenses:end -->

---

## Consideraciones de Seguridad

- **Interacciones Farmacológicas:** se identificaron 19 interacciones. Las de gravedad **mayor** son:
  - Rosuvastatina
  - Edoxabán
  - Ciclosporina

  Las de gravedad **moderada** incluyen eluxadolina, ácido obeticólico, cobicistat, apixabán, eltrombopag, artesunato, afatinib, bosutinib, cobimetinib, etinilestradiol, idelalisib, lapatinib, lenvatinib, olaparib, pazopanib y teriflunomida.

Para advertencias y contraindicaciones, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo (nivel L5), sin ensayos ni literatura, y el VHB no posee una diana mecanísticamente comparable a la proteasa NS3/4A. Además, existen tratamientos eficaces para la hepatitis B.

**Para avanzar se necesita:**
- Datos del mecanismo de acción y evidencia preclínica (por ejemplo, ensayos in vitro de actividad anti-VHB)
- Revisión de advertencias y contraindicaciones del prospecto de la AEMPS
- Análisis de la relación de similitud con la indicación original y de la compatibilidad de vías de administración
- Evaluación del riesgo de interacciones mayores (rosuvastatina, edoxabán, ciclosporina) si se planteara un estudio

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (AEMPS, CIMA). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL3707372 (voxilaprevir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3707372) |
| 2026-12-01 | «se comercializa dentro de Vosevi» → consta en CIMA dentro de Vosevi | Corregido | [AEMPS: CIMA, Centro de Información online de Medicamentos](https://cima.aemps.es/cima/publico/home.html) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

