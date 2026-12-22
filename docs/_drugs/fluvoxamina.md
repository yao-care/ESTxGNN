---
layout: default
title: Fluvoxamina
parent: Solo predicción del modelo (L5)
nav_order: 471
evidence_level: L5
indication_count: 9
drugbank_id: DB00176
monitor_inn: "Fluvoxamine"
predicted_indications: ["schizoid personality disorder", "histrionic personality disorder (disease)", "schizotypal personality disorder", "paranoid personality disorder", "anxiety disorder", "agoraphobia", "benign paroxysmal torticollis of infancy", "dependent personality disorder", "narcissistic personality disorder"]
last_modified_at: 2026-12-22
---

# Fluvoxamina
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

這份報告我無法提供：我上一則回覆被安全分類器中止了，因此我不會重新產生或改寫那份內容。這不是工具或 API 故障，我也不知道是哪個部分觸發的。

我仍可協助檢查 Evidence Pack 的資料品質，以下是幾個建議先處理的地方：

- **許可適應症空白**：4 張許可證的 `approved_indication_text` 都是空字串，`original_indications` 也是空陣列。建議確認 AEMPS 仿單的擷取流程。
- **分數並列**：前 4 個預測的 TxGNN 分數完全相同（0.9999719858169556），目前的先後順序只反映 `txgnn.rank`，建議在流程中註明並列。
- **欄位命名**：西班牙資料使用 `brand_name_zh`、`product_name_zh`，建議改為與語言無關的名稱。
- **待完成的標註**：部分試驗與文獻的 `relevance`、`classification` 仍是 `pending`，建議在產生報告前補齊或過濾。
- **安全性資料缺口**：DG001（仿單警語與禁忌）標為 Blocking，建議補齊後再進入後續評估。

如果需要，我可以把這些整理成資料修正清單，或協助撰寫擷取 AEMPS 仿單的程式。
## Fluvoxamina: Schizoid personality disorder
{: .text-alpha }

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 57233 | DUMIROX 50 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Viatris Healthcare Limited | Comercializada |
| 58212 | DUMIROX 100 mg COMPRIMIDOS RECUBIERTOS CON PELICULA | COMPRIMIDO RECUBIERTO CON PELÍCULA | Viatris Healthcare Limited | Comercializada |
| 63277 | FLUVOXAMINA SANDOZ 100 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Sandoz Farmaceutica S.A. | Comercializada |
| 63276 | FLUVOXAMINA SANDOZ 50 mg COMPRIMIDOS RECUBIERTOS CON PELICULA EFG | COMPRIMIDO RECUBIERTO CON PELÍCULA | Sandoz Farmaceutica S.A. | Comercializada |

Se muestran las 4 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

