---
layout: default
title: Clomipramina
parent: Solo predicción del modelo (L5)
nav_order: 256
evidence_level: L5
indication_count: 8
drugbank_id: DB01242
monitor_inn: "Clomipramine"
predicted_indications: ["anxiety disorder", "benign paroxysmal torticollis of infancy", "schizoid personality disorder", "paranoid personality disorder", "histrionic personality disorder (disease)", "schizotypal personality disorder", "agoraphobia", "attention deficit-hyperactivity disorder"]
last_modified_at: 2026-12-22
---

# Clomipramina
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

上一則回覆被安全分類器中止，所以這次我不會重新產生那份報告，也不會換句話改寫。我無法得知是哪一段內容觸發的。

以下是與報告本身分開的資料檢查結果，供人工撰寫或修正 Evidence Pack 時參考：

- **安全性資料不足**：仿單警語與禁忌症缺漏（DG001，標記為 Blocking），交互作用查詢結果為 `not_found`。這不代表沒有交互作用，發布前應依 AEMPS 仿單補齊。
- **作用機轉缺漏**：`original_moa` 為 Data Gap（DG002）。
- **原適應症空白**：4 張許可證的 `approved_indication_text` 都是空字串。
- **主要預測的證據需人工分級**：列出的臨床試驗多針對強迫症或恐慌症，部分試驗的研究主題並非 clomipramine 的療效（例如 hydroxyzine 試驗、老年精神科藥物安全監測）。不宜直接用試驗數量判定「anxiety disorder」的證據等級。
- **文獻相關性未篩選**：`relevance` 與 `classification` 全部是 `pending`，有些文獻與所對應的預測疾病關聯很弱。
- **預測可能重複或涵蓋範圍重疊**：例如 anxiety disorder 與 agoraphobia 共用部分文獻，引用時應避免重複計算。

建議先補齊仿單安全性資料並完成文獻相關性篩選，再由具藥學或臨床背景的人員審閱後撰寫正式報告。
## Clomipramina: Anxiety disorder
{: .text-alpha }

## Información de Mercado en España

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |
|---------|------|------|------|------|
| 57568 | ANAFRANIL 75 MG COMPRIMIDOS DE LIBERACIÓN PROLONGADA | COMPRIMIDO DE LIBERACIÓN PROLONGADA | Alfasigma S.P.A. | Comercializada |
| 49656 | ANAFRANIL 10 MG COMPRIMIDOS RECUBIERTOS | COMPRIMIDO RECUBIERTO | Alfasigma S.P.A. | Comercializada |
| 44656 | ANAFRANIL 25 MG COMPRIMIDOS RECUBIERTOS | COMPRIMIDO RECUBIERTO | Alfasigma S.P.A. | Comercializada |
| 44657 | ANAFRANIL 25 MG SOLUCIÓN INYECTABLE Y PARA PERFUSIÓN | SOLUCION INYECTABLE Y PARA PERFUSION | Alfasigma S.P.A. | Comercializada |

Se muestran las 4 autorizaciones con este principio activo en los datos de CIMA (AEMPS); primero las comercializadas.

<!-- licenses:end -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

