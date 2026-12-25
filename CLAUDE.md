# ESTxGNN - Claude CLI 使用指引

本站（西班牙，AEMPS CIMA）的維運規則。站群共用流程見母 repo yao-care/txgnn 的 CLAUDE.md；本檔只記本站自己的機制。

- 本專案結果僅供研究參考，不構成醫療建議
- 老藥新用候選需經過臨床驗證才能應用
- 所有網站頁面需包含 YMYL 免責聲明

---

## 藥物頁查核機制（2026-11-12 起）

用戶 2026-11-12 決定：30 站各有自己的查核機制，核心流程比照 TwTxGNN（Tw 的 CLAUDE.md「藥物頁人工查核紀錄」「藥物頁許可證表與張數」兩節；
做法同 UsTxGNN，見 UsTxGNN/CLAUDE.md 同名一節）。規則與程式都在本 repo；頁面文字用西班牙文，依據是AEMPS CIMA（已上市／授權未上市／撤銷或暫停分開寫）。本站的在地設定集中在 `src/estxgnn/regulatory/site.py`。

| 環節 | 本站檔案 | 說明 |
|------|----------|------|
| 查核紀錄 | `docs/_data/drug_reviews.json` | 單一真實來源，欄位同 Tw（correct／annotate／rereview／rereview_result／header_level／description_level、history、status） |
| 套用 | `scripts/apply_drug_reviews.py` | 套到 `docs/_drugs/*.md`：查核框 `<!-- review:begin id -->`、每頁查核紀錄表；可重複執行；`--check` 只檢查、`--touch` 連 last_modified_at 一起改 |
| 頁首等級 | `src/estxgnn/regulatory/page_format.py`（規則在 site.py 的 HEADER_RULE） | 頁首＝Resumen rápido「Nivel de Evidencia」格的**第一個**等級（主預測）。2026-11-12 實測 830 頁有總覽等級，全部符合；整格取最高會有 7 頁不同 |
| 撤回預測 | `src/estxgnn/regulatory/withdrawn.py` | verdict=withdraw 的預測不進證據監測（`scripts/extract_drug_list.py`）、搜尋索引與 FHIR（母目錄 `.claude/rebuild_search_index.py`、`.claude/sync_fhir_levels.py` 會讀本站這支） |
| 許可證 | `scripts/sync_license_tables.py`（程式表前後有 `<!-- licenses:begin/end -->` 標記，2026-11-24 起）、`snapshots/es_licenses.json.gz`、`scripts/build_license_snapshot.py`、`src/estxgnn/regulatory/licenses.py` | 快照存本藥號碼、事實層與程式表列；gate 依快照驗程式區塊、市場段落表格的號碼歸屬、狀態列與張數列、表格列狀態 |
| 刪改轉紀錄 | `scripts/reviews_from_edits.py` | 依成分重建刪句後（`scripts/license_rebuild_run.py` 有的話會自動跑）或依 git 前後版本，把正文刪改轉成 correct 紀錄 |
| 待查清單 | `docs/_data/drug_reviews_uncertain.json`、`scripts/check_original_indications.py` | 原適應症交叉驗證；本站**證據包**的 CIMA 紀錄沒有適應症文字，可比對 0 頁（程式照實回報）。注意：這只是證據包沒有，**CIMA 本身有分節 API**，`https://cima.aemps.es/cima/rest/docSegmentado/contenido/1?nregistro=<號>&seccion=4.1` 可直接取得適應症原文（2026-12-25 實測 200；5.1 藥理也取得到），之後做在地仿單區塊時用快照已存的 nregistro 當鍵 |
| gate | `scripts/check_seo_docs.py` 第 17–20、22 項 | 紀錄都已套用、許可證＝快照（含程式表）、頁首＝本站規則算出的等級、撤回預測沒有對外發布、正文張數＝程式改寫結果 |

原則（同 Tw）：基本事實照主管機關資料更正；模型預測原文不刪不改寫，只加註；證據等級與決策只經重審（rereview → rereview_result）變更。

改頁之後要跑：

```bash
python3 scripts/apply_drug_reviews.py          # 重套查核紀錄（sync_notes_to_docs.py、license_rebuild_run.py、每週排程結尾都會自動跑）
python3 scripts/build_license_snapshot.py --ws <工作目錄>   # 證據包或事實層變了才要（排程與重建會自動跑）
python3 scripts/check_seo_docs.py              # 必須 exit 0
```

2026-10-31～11-06 依成分重建後直接刪掉的矛盾子句，2026-11-12 已用 `scripts/reviews_from_edits.py --git` 轉成 247 筆紀錄（241 頁；沒有因 AI 重產而原句已不在頁面的；f64d05ef 的部分還原併進 8c11d4af 的整句刪除，成為子句級更正）。另 2026-11-12 人工更正 indacaterol（11-09 Release 事實層：12 張中已上市 2、授權未上市 6、撤銷 4）：概覽狀態列與張數列用 `tools/txgnn/.claude/license_table_sync_20261029.py` 的 sync_market_rows 程式同步，正文「12 autorizaciones vigentes」記成一筆 correct 紀錄。
`scripts/sync_notes_to_docs.py` 依 notes 重寫整頁時，會重套紀錄（有程式許可證表的站也保留舊頁的程式區塊），notes 裡的舊錯句會被紀錄再更正一次。
2026-11-12 正文許可證張數對事實層的掃描：codeine（第六張 20709 寫有效，CIMA 為 Revocada）、phenytoin（第六張 65303 寫有效、六張全有效，實為 4 張有效、65340 與 65303 撤銷）以 `es-lic-20261112-*` 更正；錨在 codeine 那句的 es-lic-20261105-codeine-1 改錨，前版存 history。


## 市場段落許可證表與正文張數改由程式維護（2026-11-24）

用戶 2026-11-24 決定（30 站逐站做，本站第二波、A＋B 都做；照 COTxGNN 同日的同名程式，同為西班牙文）：每週許可證排程只改概覽表狀態列／張數列，AI 寫的自由格式許可證表
（多數只有號碼、品名、劑型與一欄寫「No disponible」的「Indicación Aprobada」，少數另寫 Vigente／Cancelado）與正文寫死的張數會跟每週變的 CIMA 矛盾，checker 擋頁、要人處理。
- A. `scripts/sync_license_tables.py`：市場段落（Información de Mercado en España）的第一張表換成程式依證據包產生的表
  「| Número de Autorización | Nombre del Producto | Forma Farmacéutica | Titular | Estado |」（欄位全取 CIMA 原文：nregistro、nombre、forma farmacéutica、titular，不翻譯；
  原表第四欄「Indicación Aprobada」CIMA 資料沒有內容，改放持有人）。狀態照 CIMA：Autorizada＋comercializado→Comercializada、Autorizada (no comercializada)→
  Autorizada, no comercializada、Revocada、Suspendida（cima_not_listed 的號碼證據包原本就是 Revocada，照寫）；排序上市→授權未上市→暫停→撤銷。
  列數＝原表列數與 min(10, 總數) 取大（上限 20；CO 是 5，本站 AI 正文常在表下補講第 6、7 張）；段落裡有 AI 寫的「表上列了幾筆」說明句（se muestran／se listan／
  la tabla／la lista muestra／las N principales／no listadas…）時照原表列數。表下程式句「Se muestran N de M autorizaciones con este principio activo en los datos de CIMA (AEMPS)…」
  （部分紀錄寫「de al menos K」，列滿時「las K … recogidas … para este informe」）；沒有紀錄時寫 NONE_LINE；段落沒有表的頁在標題下補程式區塊；known_use_pages 的舊部分紀錄提示句拿掉。
  gate 由 `site.program_block_problems` 依快照（rows、total、partial、listed）重算比對。快照另存 susp（Suspendida 筆數）與 single_real／valid_single_real
  （依證據包成分欄「 + 」重算的單方張數：事實層 single_total 把複方也算成單方，2026-11-24 實測 104 頁不符；只給正文改寫用，事實層不改）。
  接進：每週排程（`scripts/license_adapter.py` 的 sync_tables＋PAGE_NOTE）、`build_license_snapshot.py` 結尾（全站重排＋B；`--no-rewrite` 不跑）、`sync_notes_to_docs.py` 的 carry_block。
- B. `scripts/rewrite_license_counts.py`＋`src/estxgnn/regulatory/count_prose.py`（照 CO 的版本，句型改 CIMA 寫法）：comercializad→上市數；no comercializad→授權未上市數；
  revocad／suspendid／cancelad→非有效數（只寫 revocad 而有暫停的，讀法另含 非有效−暫停）；vigente／válid→上市數或上市＋授權未上市數都算對、要改時兩者相同才改；
  有保留、相對數、劑型或廠商子集、顯示筆數、部分紀錄頁不改，同一行有判斷不了的整行不動；改成 0 或跨過 1 張（單複數）列 plural、不改。
  `apply_drug_reviews.py`（非 --check）結尾、`build_license_snapshot.py` 結尾都會跑；gate 第 22 項擋「再跑一次會變」。
- 2026-11-24 套用（Release data-20261123-143851）：公開藥物頁 859 頁中 855 頁有市場段落，849 頁的 AI 表換掉、6 頁補程式區塊（連 noindex 共 856 頁有變，last_modified_at 改 2026-11-24）；
  沒有錨在舊表列上的查核紀錄（superseded 0 筆）。B 評估 76 句（非部分紀錄頁）：56 句已等於事實、17 句有保留或子集、3 句判斷不了，改寫 0 句（11-12 起的紀錄已把張數改對）。
  換表後跟新表或事實對不上的 17 句以 17 筆 `es-lic-20261124-*` 更正：舊表「沒列第六張／límite de cinco」「la sexta es…」「las otras dos…」（maraviroc、palbociclib、urofollitropin、
  fosaprepitant、golimumab、olopatadine、methionine、norepinephrine、rifampicin）、單方說法依成分欄是複方（ephedrine、hexetidine、insulin_degludec、oxytetracycline、phenylbutazone）、
  「ambas／todas vigentes」而有撤銷或暫停（gadobenic_acid、remdesivir、methylphenidate、urofollitropin）。
  查核紀錄更正文字裡寫死的張數（用戶同日追加決定）：147 筆刪句紀錄 note 的「El medicamento tiene N autorizaciones (comercializadas: M)」拿掉、只留「las cifras actuales están en el Resumen rápido…」，
  codeine、indacaterol、phenytoin、salmeterol、norfloxacin 5 筆的張數／舊表筆數改成號碼或「見表」寫法，共 152 筆同 id 重發（前版存 history）。
  部分紀錄頁寫死的張數跟已收錄紀錄不符的 4 句（adalimumab、amlodipine、azithromycin、pseudoephedrine）列進待查清單（程式不改 partial 頁）。
- 2026-11-24 第二輪（用戶決定：舊錯句逐句寫紀錄、劑型說法、張數樣板）：待查清單 4 句部分紀錄頁張數（adalimumab、amlodipine、azithromycin、pseudoephedrine）依 CIMA 全量清單（Release data-20261123 的
  data/raw/cima_medicamentos_raw.json，依 vtm）確認實際張數比證據包多，以 `es-lic-20261124b-*` 改成不寫數字的寫法（實際張數記在紀錄 finding），待查標 resolved；同類（部分紀錄頁把收錄的 20 張寫成總數、沒有保留語）
  另 18 句（ceftriaxone、diazepam、docetaxel、filgrastim×2、fluconazole、paliperidone、sacubitril、tolvaptan、clotrimazole、denosumab×2、lamotrigine、loperamide、nintedanib、perampanel、safinamide、vortioxetine）一併更正。
  舊 AI 表外的品項說法（la sexta／las restantes／las demás／el resto／otras N／no listada）與「Se muestran 5 de las N…」這類舊表說明句（含總張數，跟程式表下方說明句重複、張數不會跟著更新）：
  全站逐句處理；第二輪合計新紀錄 73 筆（含上面的部分紀錄頁 22 句與下面劑型 3 句）、既有紀錄更正文字同 id 重發 22 筆（前版存 history；piroxicam 1 筆改錨），92 頁，改成「Entre las autorizaciones figuran…」或刪掉；順帶更正的事實：desogestrel 的 NACREZ、DESOGESTREL STADA 已撤銷，
  epinephrine 的 EMERADE、ketoprofen 的 ORUDIS RETARD、melphalan 的 Melfalan Medac、triflusal 的 Triflusal Aristo、orlistat 的 Orlistat Aristo、oxcarbazepine 的 Teva、imidapril 的 Asibilan 已撤銷，guanfacine Paxneury 有 1～7 mg。
  說明句拿掉後 42 頁程式表依規則改列 min(10, 總數) 列。沒有張數、跟程式表一致的引導句（「Principales autorizaciones:」「Se muestran las 5 principales:」、部分紀錄頁「5 de al menos 20」約 80 句）不動。
  劑型說法全站 51 句逐句對照證據包與 CIMA 全量：azathioprine（注射劑已撤銷）、cabozantinib（Cometriq 未上市）、midazolam（另有 DORMICUM 錠劑；併在既有紀錄重發）、ebastine（另有口溶凍晶、口服液）更正，其餘成立。
  `site._fig`（reviews_from_edits 寫紀錄說明的張數樣板）改成不寫數字。checker 0→0、gate exit 0。
- 2026-11-24 第三輪（用戶決定）：
  B. 公開頁（非 noindex）整頁沒有市場段落、但證據包有紀錄的（比照 JpTxGNN 第二輪 add_section）：`scripts/sync_license_tables.py` 的 `add_section` 在「## Consideraciones de Seguridad」之前
  （沒有就「## Conclusión y Próximos Pasos」、再沒有就「## Descargo de responsabilidad」之前）補「## Información de Mercado en España」與程式區塊；`carry_block` 遇到整頁重寫後沒有市場段落的頁也照同一位置補回舊區塊。
  全量量測：公開頁 859 頁中 4 頁沒有「Información de Mercado」段落：acarbose、artemether、carboplatin 補段落（12、1、6 張），carbenoxolone 的報告用「## Informe de Mercado en España」標題、
  下面是 AI 表——`SEC_RE`／`site.MARKET_SEC` 改成也認這個標題，AI 表換成程式表（標題不改）。gate 第 18 項加「公開頁有證據包紀錄卻沒有市場段落」就擋（licenses.page_problems）；
  `scripts/license_adapter.py` 的 PAGE_NOTE 放行新標題行。carbenoxolone 結論裡「la formulación disponible en España (pomada bucal)」（唯一一張 44352 已撤銷）以 `es-lic-20261124c-carbenoxolone-1` 更正。
  C. 部分紀錄頁帶保留語（según los datos compilados／puede ser parcial／al menos）、數字等於證據包收錄筆數（或其中的上市／撤銷張數）而 CIMA 全量（data/raw/cima_medicamentos_raw.json，依 vtm；
  另加證據包裡已不在 CIMA 的撤銷號）較多的張數句：全量掃部分紀錄頁 177 頁，24 句依全量改成不寫數字的寫法（`es-lic-20261124c-*`，note 指向概覽表與程式表，實際張數記在 finding）；
  apixaban 另更正「solo una figura como vigente y comercializada (Eliquis)」（CIMA 有多張上市的學名藥）。agomelatine 的「hay 20 autorizaciones registradas」照 CIMA 全量（19＋1 張，全在證據包）成立，不改。
  「Se muestran las 5 principales:」「Se muestran 5 de al menos 20」「se muestran solo 5」這類只講表上列數的句子照第二輪決定不動（程式表照原表列數）。checker 0→0、gate exit 0。
- 母目錄 `.claude/license_labels/ESTxGNN.json` 還沒有程式表的狀態字（Comercializada、Autorizada, no comercializada、Revocada、Suspendida）；lts.apply 認不得就跳過、不會列 unsynced，
  程式表由 sync_tables 重排，但要讓 checker 的表格列狀態檢查也驗程式表，需在母目錄加這 4 個字。

## 新資料查不到的許可證（2026-11-17）

每週排程把「CIMA 新資料查不到」的許可號保留原狀態，2026-11-17 列出 232 張（超過 2% 開 issue）。用戶要求確認實際狀態：
CIMA REST 清單（/medicamentos）本身就是完整登錄，含已撤銷（rev）與暫停（susp）的；這 232 張在清單與單筆查詢
（/medicamento?nregistro=…）都查不到，在 2026-03 的 CIMA 清單（Release data-20261029-handoff 的 data/raw/cima_medicamentos_raw.json）
則全部是 Revocada，撤銷日 2021-03-30～2021-11-15；同一份 3 月清單裡 2021-11-15 以前撤銷的 777 張 11 月都已不在 CIMA、
2021-11-18 以後撤銷的仍在——CIMA 撤銷約 5 年後移除紀錄。證據包本來就標 Revocada，事實層與頁面都不用改（0 頁）。
另找 AEMPS Nomenclátor de prescripción（listadomedicamentos.aemps.gob.es/prescripcion.zip）比對，雲端主機下載回 403，沒有用到。
- `scripts/license_adapter.py`：fetch() 把清單上的全部 nregistro 存進 LISTED（少於 MIN_LISTED＝20000 不判定）；preprocess 對清單沒有的號
  標 `license_status: cancelled`＋`cima_not_listed`（第一次發現日），status 原文不動，又出現在清單就取消；`confirmed_absent()` 讓排程把這些列成
  「主管機關現行清單確認已不列」，不算「查不到」、不開 issue（母目錄 license_refresh 的掛鉤）。之後每週會有撤銷滿 5 年的號陸續移除，照同樣處理。
- 這 232 張（證據包裡 328 筆、223 個藥）另記 `cima_revocada_fecha`（3 月清單的撤銷日）。沒有有效許可的 15 個證據包（8 個有藥物頁）依 CIMA practiv1 查成分確認沒有其他現行產品
  （catumaxomab 的 KORJUNY、interferon alfa-2b 的授權未上市品項與事實層一致）。

## 作用機轉段的資料來源與查核機制（2026-11-19）

用戶 2026-11-19 決定把 NZTxGNN 同日的作法推到各站（seo-ops 轉交：搜「<藥名> mechanism of action」落在藥物頁排名 30–99，因為頁面寫「作用機轉資料不可得」）。
2026-11-19 量測：本站公開藥物頁（排除 noindex、轉址頁）有 705 頁在正文章節寫這種句子（證據包 drugbank.source＝vocab_only、沒有作用機轉文字，AI 照實寫「沒有資料」；本站最常見的寫法：「Actualmente no se dispone de datos detallados sobre el mecanismo de acción en los datos compilados para este informe.」）。
作用機轉是藥物本身的基本藥理事實、不是模型預測，所以照查核機制補：每段都節錄官方仿單或資料庫原文、附可點的出處與取用日期，不自己寫。

- 來源（理由同 NZTxGNN/CLAUDE.md 同名一節）：美國 FDA 核准仿單（openFDA drug label，連結到 NLM DailyMed 同一份 SPL setid；FDA 仿單是美國政府公開資料），美國沒有仿單時用 ChEMBL drug mechanism 表（CC BY-SA 3.0）；證據包的 DrugBank 欄位只有 vocab，DrugBank 文字授權也不允許轉載，不用。
  2026-11-19 這次用 openFDA 的 drug label 全量下載檔（download.open.fda.gov，同一批資料，只留 human prescription 仿單；`--fda-bulk <目錄>`），不吃 API 每日 1,000 次配額；之後少量重跑可直接用 API（不給 `--fda-bulk`）。快取目錄各站共用。
- `scripts/build_mechanism_reviews.py --cache <目錄> [--fda-bulk <目錄>]`：掃公開頁正文章節（排除結論／下一步的待辦、安全性、摘要、總覽表、查核紀錄、免責聲明等）裡同時有「作用機轉」「資料」「沒有」字樣的短句（本站語言的字樣在檔內 L 的 KW／DATA／NEG／EXCL）→ 依 front matter monitor_inn（INN 另對 USAN，表在 US_NAME）查 openFDA，選仿單規則同 NZ：只用單一成分、主成分名（去鹽類；酯類要相同）跟本頁相同的處方藥仿單；排序全身給藥→節錄夠長→有 12.1→有品牌名→版本新；美國只有複方仿單的只節錄 12.1 裡講本藥成分的句子並寫明是複方；節錄照原文 2～4 句、不改寫。
  紀錄寫進 `docs/_data/drug_reviews.json`（action＝mechanism，id `es-moa-<日期>-<藥>-1`，sources 附 url、accessed、excerpt、label_version、section、set_id 或 chembl_id）；仿單與 ChEMBL 都沒有的，列進 `docs/_data/drug_reviews_uncertain.json`（source＝mechanism of action，附原因）。已有紀錄或已列待查的頁不重抓。`--list` 只列仍寫「不可得」的頁。
- 替換句格式：本站語言（español）的出處句＋節錄的忠實翻譯（標明「非官方翻譯」）＋英文原文（照引、為準）＋DailyMed 連結、仿單版本、取用日期（用戶 2026-11-19 決定「當地語言摘要＋英文原文」）。只換「不可得」那一句（英文站句首子句後接 so／but 的後半句是 AI 推論，保留），不加框；查核紀錄表列原句與出處。模型預測與其他正文不動。
- 翻譯：節錄的翻譯是 AI 輔助的忠實翻譯（不增不減，藥名、基因與受體符號、數字、「[…]」照原文），2026-11-19 批次產生，存在紀錄 sources 的 translation（translation_lang、translation_note 註明非官方、英文原文為準）；頁面上同時列英文原文。`--translations <檔>` 讀翻譯、`--need <檔>` 列出還沒翻的節錄（這些頁那次不寫紀錄，gate 會擋，翻好再跑）。
- 2026-11-19 結果：604 頁寫入紀錄（美國仿單 519、ChEMBL 85），101 頁列待查（美國沒有單一成分處方藥仿單、仿單段落不是作用機轉，且 ChEMBL 沒有已核准分子的機轉紀錄；多是胺基酸、維生素、礦物質、賦形劑、生物製劑或只在別國上市的藥）。
- `scripts/apply_drug_reviews.py` 支援 mechanism；gate 第 21 項（`scripts/check_seo_docs.py`，函式在 build_mechanism_reviews.gate_errors）：公開頁仍寫「不可得」、既沒有 mechanism 紀錄也沒列待查的，擋下；有紀錄沒套上的由查核紀錄那一項擋。
- 注意：節錄的是美國仿單，劑型與適應症可能跟本站市場的產品不同（例如取到外用仿單）；文字上已寫明是美國 FDA 核准仿單。`sync_notes_to_docs.py` 整頁重寫後會重套紀錄（claim 是頁面原句）；報告重產、原句改寫後要再跑 build_mechanism_reviews.py。
- 2026-11-20 補做：程式更新：同頁不只一句「不可得」時每句各一筆紀錄（-1、-2…）；同頁別筆紀錄的更正文字、錨點與已套上的節錄不再當成「不可得」句；gate 改成公開頁仍寫「不可得」、又沒列待查就擋（不再只看該頁有沒有紀錄）；ChEMBL 譯文（詞組清單）後補句號 85 筆；同 id 重發，前版 replacement 存 history。
- 2026-11-20 試跑母目錄「交付前驗證」規則時補做：偵測改成原條件不動、另加新增寫法（L2，比中的再用 NOT 排除以缺資料為前提的模型推論），字樣用獨立、更寬的偵測全量掃出的候選句逐句標註校準（A 沒有漏、B 沒有誤中）；偵測漏抓的「不可得」句補 5 筆紀錄、1 頁列待查；節錄後面接著 AI 說明「上面描述依據」的句子（會讀成美國仿單的出處）1 筆改成那句在節錄前（原文不改，只換順序）；以上同 id 重發，前版存 history。程式另加 reorder_src_tail、同頁已引用同一段節錄時改指向上方（產生器 txgnn/.claude/moa_rollout_20261119/fix_20261120/）。
- 2026-12-01 放寬比對重抓（用戶決定「放寬比對重跑，查不到的結案」）：`scripts/build_mechanism_reviews.py` 原規則不動，另加一組只在原規則找不到時才試的規則（PRODRUG_MOIETIES：前驅藥載體與鹽類字樣，例 olmesartan medoxomil、perindopril erbumine，每筆附理由，不同的活性酯照舊不放寬；US_NAME_EXTRA：INN→USAN 補表，例 calcipotriol→calcipotriene；keep_own_tokens：藥名本身就是鹽類字樣的 arginine、magnesium sulfate 等以前被當成沒有 INN），`--retry-uncertain` 重抓已列待查的頁。結果：作用機轉待查 open 102 項 → 0；找到來源 7 頁（7 筆：美國仿單 7、ChEMBL 0），仍查不到的 95 頁標 unresolvable（searched 列出試過的名稱與來源），頁面已不寫「不可得」的 0 項標 resolved。
- 2026-12-01 補做（用戶要求不留待決事項）：ethinylestradiol 美國只有複方仿單，原節錄的 12.1 句子講的是複方與痤瘡改善的關係、不是本藥作用機轉，`es-moa-20261201-ethinylestradiol-1` 同 id 重發改用 ChEMBL CHEMBL691（Estrogen receptor alpha agonist），前版存 history；`scripts/apply_drug_reviews.py` 的 mechanism 分支補上「頁面停在前版節錄時換成新版」（以前同 id 重發的 mechanism 紀錄套不上，要手改頁面）；ChEMBL 來源紀錄的查核紀錄表摘要原本照樣板寫成美國仿單節錄，87 筆改成 ChEMBL 資料庫寫法（只改顯示摘要），`scripts/build_mechanism_reviews.py` 之後的 ChEMBL 紀錄用 SUMMARY_CHEMBL。

## 說明頁與證據等級頁的在地資料（2026-11-19）

用戶 2026-11-19 決定的第一批改版（母目錄 `.claude/gen_local_pages_20261119.py` 產生，不逐站手改）：說明頁（about／guide／sources／downloads／methodology，自有結構站只有證據等級頁與隱私頁）加本站資料區塊（`<!-- local-facts -->`）、證據等級頁的事實段與藥名表（`<!-- tier-facts -->`、`<!-- tier-table -->`）、隱私頁的適用法律／權利／著作權與資料來源段（`<!-- privacy-law -->`）；en／es／de 樣板站的共用長段落縮成一段（`<!-- local-condensed -->`）。
資料檔 `docs/_data/local_facts.json`、`docs/_data/evidence_tier_facts.json` 由 `scripts/local_facts.py`（＝母目錄 `.claude/local_facts_lib.py`）依藥物頁、許可證快照、查核紀錄、FHIR 算；`apply_drug_reviews.py`、許可證快照程式結尾會自動 `--write`，`check_seo_docs.py` 跑 `--check` 擋過期。跨站欄位（cross：本站獨有預測、30 站中位數）與頁面區塊只由母目錄產生器更新；藥物頁改等級、noindex 或預測後要在母目錄重跑。

## 藥物頁 description 句尾在地化（2026-11-19）

用戶 2026-11-19 決定（「藥物頁簡述在地化」，SEO 工具判定 30 站藥物頁近似重複，原因之一是 description 句尾都是同一句「原適應症：本地資料未記載」）：公開藥物頁（排除 noindex、轉址頁）front matter description 句尾的「Indicación original: No consta en los datos locales」換成本站許可證快照事實層（`snapshots/*_licenses.json.gz`，經 `src/*/regulatory/licenses.py` 的 snapshot()）的品項數句子，資料名稱照本站口徑：AEMPS 許可（comercializadas／autorizadas no comercializadas）。藥名、預測新適應症、等級字樣不動（母目錄 sync_description_levels.py 照舊對得到）；已有原適應症原文的頁不動。
例：abatacept「Indicación original: No consta en los datos locales」→「En España, autorizaciones de la AEMPS: 3 (comercializadas: 3)」；2026-11-19 改了 537 頁。
由母目錄 `.claude/drug_meta_description.py --apply --site ESTxGNN` 產生（站上複本 `tools/txgnn/.claude/drug_meta_description.py --apply --root .`），改動記在 `docs/_data/description_local_log.json`（pages＝目前句尾與原字樣、entries＝每次改動前後整行，可還原）。快照數字變了重跑會換新數字；`apply_drug_reviews.py`、`build_license_snapshot.py` 結尾會自動 --apply，`check_seo_docs.py` 跑 --check 擋「還是未記載句尾」或「數字跟快照不符」。只改 front matter，lastmod_fix 不算正文改動、last_modified_at 不動。
同日修：`apply_drug_reviews.py`、`build_license_snapshot.py` 結尾重算 local_facts 的 atexit 掛鉤在結束時取不到 `__file__`（NameError，之前其實沒跑成），改成先算好路徑。

## 事實層單方／複方依本站成分欄切分（2026-11-24）

用戶 2026-11-24 決定：事實層依各站成分欄正確切分。reviewer/drug_evidence_pack.py 原本用「;;」切成分，本站 CIMA practiv 的複方以「 + 」（少數「, 」）連接，都算成單方；改用 `src/estxgnn/regulatory/ingredients.py`，scripts/sync_license_tables.py 快照的 single_real 也改用同一規則（tezacaftor「deutivacaftor, tezacaftor, vanzacaftor」原本漏判）。
事實層 1534 藥中 102 藥 single_total 改變；證據包 100 個重算（data-overlay）。寬偵測掃事實有變的頁，跟成分欄矛盾 1 句（alanine 待辦「autorización monocomponente según el registro」，TEBETANE COMPUESTO 實為複方），以 `es-lic-20261124d-alanine-1` 更正。B 改寫 0 句；checker 0→0。

## 依原收集規則補收 CIMA 新許可（2026-11-25 第五輪）

用戶 2026-11-25 決定（第五輪第 2 條「新許可補收接進每週排程」）：證據包的許可是 collectors/esfda.py 依 data/processed/drug_mapping.csv（2026-03 CIMA 清單的 principiosActivos → DrugBank ID → nregistro）收的，2026-03 之後核准的許可（含平行輸入 IP 號）不在 drug_mapping，永遠收不進來。
- 原收集規則照收平行輸入：drug_mapping 本來就有 1,302 個 IP 號、208 個證據包收了 540 筆 IP 紀錄，所以 IP 照收（IP 號的 labtitular 是原廠持有人）。
- 證據包收集時用的對照不一樣：2026-10-12 rescue_mapping（複方拆成分等）之前收的照 drug_mapping.csv.bak_20261012，之後收的照現行 drug_mapping.csv。`scripts/add_current_licenses.py` 第一次跑時，對每個證據包照兩份對照在 es_fda_drugs.json（2026-03 清單）重算原收集器，張數正好等於 total_matches、現有紀錄都在裡面的就是它的規則（兩份都對用現行），記在 tfda.collection_rule；當時算進 total_matches、因 20 筆上限沒存的號碼回填 tfda.records_not_stored（防重複計數）。1,534 個證據包全部重算得出（現行 1,241、rescue 前 293；回填 340 個）；重算不出的整個不補（停損）。
- 補收：CIMA 現行清單（license_adapter.fetch()，含撤銷、暫停、IP）每筆，nregistro 在該證據包那份 drug_mapping 的照號碼對照；不在的（新許可）用 vtm（與 2026-03 principiosActivos 寫法 99.7% 相同）對同一份 drug_mapping 的原始成分字串，沒見過的字串用本站 Phase 1 mapping/drugbank_mapper（現行對照另照 rescue 拆「a + b」、每個成分都要對到）。證據包沒有的就補：records 未滿 20 存進 records（單方在前），滿了只記號碼在 records_not_stored，都算進 total_matches；每筆記 source（清單與日期、規則）、added；狀態照 adapter。只加不刪、可重複執行。`.github/workflows/license-refresh.yml` 在 license_refresh 前以 `--download` 跑。
- 2026-11-25 套用（CIMA 清單 2026-11-23，Release data-20261124-145945）：334 個證據包補 1,129 筆（存進 records 347、只算張數 782；不重複號碼 789 個，IP 168 個；狀態 Autorizada (no comercializada) 983、Autorizada 139、Revocada 7）；公開頁 183 頁（590 筆，IP 132），其餘 151 個證據包沒有藥物頁。部分收錄證據包 340→361（原本完整、補收後超過 20 筆的頁改寫「al menos」）。第二次跑 0 筆。
  證據包 local_regulatory 重算（refresh_pack_regulatory）；概覽狀態列／張數列 102 頁 204 格（sync_market_rows）；程式表 102 頁；description 句尾 64 頁；正文張數程式改寫 1 句（modafinil，之後改寫成紀錄）。
- 量測報告的 1,535 筆是全部證據包都用現行對照算的；照各證據包自己的收集規則是 1,129 筆，差的 406 筆是 rescue 前收的 293 個證據包裡、只有現行對照才對得到的複方新許可。這 293 個證據包若改用現行對照，另會多出 8,790 筆（2026-03 就有的複方為主，291 個證據包、公開頁 131 頁 3,329 筆）——那是收集規則換版的落差、不是新許可，這次沒做，待用戶決定。
- 正文：另寫的寬偵測掃補收的 183 頁（市場與摘要段的張數、Ambas／todas／las N、titular、劑型全稱、únicamente 等）216 句逐句對照證據包全部紀錄：跟新事實矛盾的 21 句以 16 筆 `es-lic-20261125-*` 與 5 筆同 id 重發（insulin_aspart、pertuzumab、cabozantinib、ivermectin 的 24b 紀錄與 oxytetracycline 的 24 紀錄，前版存 history）更正，更正文字不寫死張數（例 alectinib、avibactam、glecaprevir、polatuzumab「Ambas autorizaciones」→ todas；haloperidol、ipilimumab、lomitapide、ramucirumab「Las N autorizaciones」→ todas；insulin_aspart 加 DAZPARDA（Sandoz）、pertuzumab 加 POHERDY（Organon）、cabozantinib 加 Sun 學名藥、prucalopride 加 Tarbis、oxytetracycline 加 DEXABIOX（Horus Pharma，含 dexametasona）、ivermectin 新增一張 Revocada 拿掉「todas … vigentes」、modafinil 的 6+1≠8、paclitaxel 的「12 vigentes」）。持有人說法查過：IP 號的 labtitular 是原廠，alectinib、asenapine、efmoroctocog、elvitegravir、glecaprevir、guselkumab、insulin_degludec、ofatumumab、siponimod 的「titular」說法仍成立。「N vigentes」等於上市數的（famotidine、metoclopramide、misoprostol、trastuzumab）照本站 vigente 口徑成立、不改。
- 驗證：checker 全量前後 0（中途 ivermectin M3 1 句，已更正）、--row-status 0；gate exit 0；apply --check 0；rewrite_license_counts --check 0；add_current_licenses 第二次 0 筆；正文有變的 102 頁 last_modified_at 改 2026-11-25。

## 正文寫死的許可證狀態改成不寫死（2026-12-01 試點）

用戶 2026-12-01 決定（先試做 DE、ES，再決定其他站）：每週 CIMA 資料一改某張許可的狀態，正文寫死狀態的句子（「Todas las autorizaciones están vigentes」「la única autorización está cancelada」「se comercializa en España en …」「ninguna está cancelada」）就跟新事實矛盾，checker 擋頁、排程失敗（例 2026-11-30 iloprost：86227 暫停）。程式張數改寫（count_prose）管不到這類全稱／唯一／在市說法。
- 找法：模擬「每頁許可證狀態變一張（一張失效，或多一張新許可）」，先套 count_prose、再跑 checker M3，留下會被擋的句子（母目錄 `.claude/status_claim_sim.py <站> <輸出.json>`）；另寫獨立寬掃（todas／ambas／la única／ninguna＋autorización＋vigente／cancelada／revocada／comercializada、se comercializa en España、N autorizaciones vigentes）逐句讀過。
- 2026-12-01 處理：模擬 141 句全部成立要改、寬掃另 75 句；新紀錄 `es-lic-20261201s-*` 180 筆、既有紀錄同 id 重發 36 筆（前版存 history）。只拿掉寫死的狀態與張數，其他事實保留（劑型、持有人只寫程式表上有的），改成指向 Resumen rápido 與程式許可證表；待辦與決策理由只拿掉前提，模型預測、證據等級、決策不動。更正文字避開「todas／ambas／única／ninguna＋狀態字」寫法（checker 會讀成全部有效／全部註銷；iloprost 第一版就是這樣被擋）。順帶更正現在就不成立的句子：talc、pridinol（暫停不是撤銷）、haloperidol 等 7 頁「全部有效」而有未上市、methionine 等。
- 驗證：同一支模擬重掃 0 句；checker 全量 0、row-status 0；gate 通過；本機排程 exit 0；full_check.sh ESTxGNN 通過。
- 部分收錄頁（2026-12-01 同日，用戶決定）：證據包只存部分許可證、checker 不檢查的頁，沒有保留語的全稱或寫死張數的狀態句一律改寫，新紀錄 `es-lic-20261201p-*` 11 筆；「至少 N」這類保留句不動。
- 之後新寫或重產的報告若又出現這類句子，會在下一次狀態變動時被擋；重跑 `python3 .claude/status_claim_sim.py <站> <輸出.json>`（母目錄）即可找出。

## 搜尋索引的原適應症改讀頁面（2026-12-01）

用戶 2026-12-01 決定「全部改讀頁面」（照 TwTxGNN 第七輪、JpTxGNN 51bc129）：搜尋索引 `docs/data/search-index.json` 的 drugs[].original 以前取自證據包（知識圖譜的英文已知適應症，或收錯品項的適應症），跟頁面對不上，SMART App 與站內搜尋顯示的是這個值。
- `scripts/sync_search_index_originals.py`：值＝頁面快速總覽「原適應症」列（列名照母目錄 drug_meta_description.py 的 ORIG_LABEL；原文照抄，只拿掉只有連結的「…PDF」與 markdown）；沒有這列用 front matter description 的「<原適應症標籤>：…」；都沒有＝空字串（SMART 顯示「—」）。截 50 字。母目錄 rebuild_search_index.py 會沿用既有 original，同步後重產不會被改回。
- `scripts/apply_drug_reviews.py`（非 --check）結尾每次跑；`scripts/check_seo_docs.py` 擋索引跟頁面不一致。
- 2026-12-01 套用：859 個藥中 854 個改變（頁面寫「本地資料未記載」的照抄那句；空字串 31 個）。頁面沒有改。

## 作用機轉節錄防重複（2026-12-01）

用戶 2026-12-01 問「未來不會重複發生吧」：ethinylestradiol 那筆是複方仿單講複方療效的句子被當成本藥機轉，原因在程式，所以補程式防線並照同一規則全量更正。
- `scripts/build_mechanism_reviews.py`（另成一組，原規則不動，標記 WEAK_EXCERPT_2026_12_01）：`weak_excerpt` 判定節錄沒有本藥作用機轉內容（講複方「the combination of／fixed-dose combination／consists of」、只寫機轉不明而沒有機轉內容、「X and Y is …」複方當主詞而後文不再提本藥）；複方仿單路徑的句子也過這個判定；選到的美國仿單節錄是 weak 時，ChEMBL 有具體機轉（不是 Unknown）就改用 ChEMBL，沒有就照用仿單。`chembl_source` 在本體編號查不到機轉時依 parent_molecule_chembl_id 查同一成分的鹽類（例 doxylamine succinate、minocycline hydrochloride、abacavir sulfate），來源附 note 寫明鹽類。
- 既有紀錄照同一規則更正：weak 的美國仿單節錄 7 筆同 id 重發改用 ChEMBL（前版存 history；ChEMBL 也沒有具體機轉的 cantharidin、edaravone、pentosan polysulfate、pirfenidone 照留仿單原文）。
- 之前標 unresolvable、ChEMBL 依鹽類查得到的頁：31 頁、新紀錄 31 筆（待查項目標 resolved，resolution 寫明依鹽類補查；仿單不重查，2026-12-01 已查過）。作用機轉待查剩 unresolvable 64 項（美國仿單與 ChEMBL 本體、鹽類都沒有）。
- `scripts/apply_drug_reviews.py` 查核紀錄說明寫明「官方仿單或資料庫」的節錄（ChEMBL 來源不是仿單）。
- 驗證：apply --check 0、gate 通過、逐語言抽頁讀過成品；full_check.sh 通過。
- 2026-12-01 追加（用戶：「不能每次重產後都靠 AI 去驗證」）：改成全部由程式做，不需要人或 AI 讀過才放行。
  - gate（`scripts/check_seo_docs.py` 作用機轉那一項，函式 build_mechanism_reviews.gate_errors＋weak_record_errors）：已套用的作用機轉紀錄，美國仿單節錄沒有本藥機轉內容、又沒有 weak_kept（程式查過 ChEMBL 也沒有具體機轉）就擋。
  - `scripts/build_mechanism_reviews.py --fix-weak`：程式自動把這類節錄同 id 重發改用 ChEMBL（前版存 history），ChEMBL 也沒有就標 weak_kept 並寫明查過的日期；ChEMBL 連不上時不動、回報，gate 照擋。
  - `scripts/sync_notes_to_docs.py` 重寫頁面後自動跑 `auto_after_regen`（補「不可得」句的附出處紀錄＋fix_weak），再重套紀錄；查不到來源的頁照舊列待查。
  - 翻譯記憶：非英文站同語言同一段英文節錄，沿用本站與同層各站紀錄裡已有的翻譯；真的沒有的新節錄才列出待翻（這時頁面維持原句，gate 會擋，不會發布未翻譯的節錄）。
  - 測試：拿掉 riluzole 紀錄、頁面還原「不可得」原句（模擬重產）→ gate 擋 → 只跑 auto_after_regen → 程式自動判定仿單節錄 weak、改用 ChEMBL、沿用翻譯 → gate 通過；把 abacavir 紀錄換回舊的複方節錄 → weak_record_errors 擋下。
- 2026-12-02 補做（用戶：「為什麼又留下一個事情沒做」）：翻譯也改成程式做，不留給人。全新節錄沒有翻譯記憶時，`scripts/build_mechanism_reviews.py` 的 `auto_translate`（標記 AUTO_TRANSLATE_2026_12_02）用 claude CLI 依固定規則翻（不增不減；藥名、基因與受體符號、數字、單位、「[…]」照原文；附本站已核可的譯例），譯文先過 `translation_problems`（空白或沒翻、少數字、少字母數字符號、「[…]」數目、句尾標點跟原文不一致（泰文不比）、沒有本站文字、長度比例），沒過就帶問題重翻一次，再沒過不寫紀錄、頁面維持原句、gate 擋；`auto_after_regen`（sync_notes_to_docs.py 重寫後）與 `--fix-weak` 都會自動翻。claude CLI 不可用時照舊列出、gate 擋。
  - gate（作用機轉那一項，`translation_record_errors`）對所有已存的譯文跑同一支檢查。規則先用 30 站既有 8,037 筆譯文校準（希臘字母名與單一字母可在地化，如 alfa1、bêta2、ดี3；純縮寫可在地化，如 DNA→ADN；中日韓長度下限另訂），全部通過；再以少數字、少 CYP3A4、沒翻、沒有本站文字、空白的假譯文確認會擋。
  - 測試：ES 拿掉 riluzole 紀錄、頁面還原原句、停用翻譯記憶（模擬全新節錄）→ 只跑 auto_after_regen → 自動翻譯通過檢查、補上 ChEMBL 紀錄 → apply、gate 通過；之後還原原紀錄。程式檢查只擋可機械判定的錯，不判斷語意。

## 新聞關鍵字、同義詞與搜尋來源（2026-12-02）

用戶 2026-12-02 決定（TwTxGNN 試點後逐站推；規則與理由見 TwTxGNN/CLAUDE.md「新聞關鍵字的藥物連結：修誤連…」「新聞試點：擴大來源…」兩節）：
- 改前：keywords.json 的適應症關鍵字是空的（2026-03-29 起），新聞比對不到任何適應症；比對用子字串，適應症新聞頁不分預測與原適應症。
- `scripts/news_lang.py`：各站共用、依站名取設定。本站：語言 es、在地詞放在 keywords.json 的「es」鍵、Google News hl=es&gl=ES&ceid=ES:es、同義詞語言「Spanish as used in Spain」。
- `scripts/news_links.py`：keywords.json 每次由 synonyms.json（人工）＋ data/news/synonyms_auto.json（預測病名在地同義詞）＋每個預測病名的英文標準名重建（不沿用舊條目）；related_drugs＝預測適應症對上（related_basis 記是哪個預測、等級）、original_drugs＝原適應症提到，分開列；癌症等大類詞與程式判為太寬的詞只連 L1–L4 預測；人工同義詞表的詞不做太寬判定（大類與亞型刻意列在一起）。
- `scripts/build_news_synonyms.py`：claude CLI 依固定規則給每個預測病名 0～4 個「Spanish as used in Spain」說法（只給專指這個病的、罕見病沒有通行說法就不給），每個詞過程式檢查（本站文字、長度、不是泛稱、同一個詞不指兩個病、不跟人工表衝突，拼音文字不分大小寫）。2026-12-02：1151 個預測病名全部處理，收 684 個病名、1045 個詞，不收 150 個。
- `scripts/fetchers/google_search.py`：依 keywords.json 有預測藥物的在地詞每小時輪查 60 個（近 7 天、每詞最多 10 則），news-monitor 排程在 news_links.py 之後、process_news.py 之前跑；查到的新聞仍要被關鍵字比對到才上頁面。
- `scripts/process_news.py` 換成跟 Tw 相同的版本：適應症新聞頁分「預測適應症相關」與「原適應症提及」兩張卡、每則新聞一行「對應」依據（預測名與等級／原適應症／新聞提到本藥）、英文整詞比對、在地詞最長詞優先、全大寫短縮寫大小寫相符、沿用上次配對先以現行規則複核。
- 本站原本沒有新聞總覽頁，新增 docs/news.md（標題＝新聞頁的母頁，本站語言）。
- gate（scripts/check_seo_docs.py）擋 keywords.json 跟重算不一致、同義詞沒過檢查或有預測病名還沒處理；母目錄 .claude/rebuild_search_index.py 寫完索引會自動補同義詞並重算。
- 量測（2026-12-02 本機：搜尋跑一輪 60 詞＋既有來源）：新聞 56 則、對到 27 則；新聞頁 藥物 66、適應症 10；關鍵字 1157 個（有預測藥物 1151、有原適應症藥物 37；太寬的詞 31 個）。新聞頁由每小時排程產生，本機產生的頁沒有提交。gate exit 0。
- 異常追蹤（2026-12-03 用戶決定「每個 repo 固定一個 issue」）：news-monitor.yml 最後一步 `scripts/news_health.py`（`if: always()`，不論前面成敗都跑）。異常＝本次有步驟失敗，或某個新聞來源（data/news/*.json 裡有 fetched_at 與筆數的檔，例如 google_rss、google_search、本站 *_news）連續 3 次排程收 0 則或沒更新（google_search 全部查詢失敗也算 0 則；單次 0 則可能剛好沒新聞，不算）。異常時重開本 repo 唯一的 `news-health` issue（標題「新聞排程異常追蹤（自動）」）並留言，同樣的異常不重複留言；恢復時留言並關閉。issue 不另開，歷次重開與留言就是反覆發生的紀錄；各來源連續次數存在 issue 內文的隱藏註解，不寫進 repo。google_search.py 連線失敗或回錯誤頁（feedparser 不丟例外）改算查詢失敗。
- 來源修正（2026-12-03，用戶要求檢查 CH、FR 的 google_rss 0 則與 Tw 的慈濟嘉義來源）：`scripts/process_news.py`（30 站同一份）以前只讀來源檔的 `news` 欄，存在 `articles`／`items`（Ca／Hk／Sg 是 `{"articles": {"all": [...]}}`）的來源（多站的 google_rss.json、Ca／Hk／Sg／Eu／Th 的在地新聞）一直沒被讀到；改由 `source_items()` 轉成統一格式（日期解析不了用來源檔 fetched_at），已是統一格式的不動。`scripts/fetchers/google_rss.py` 加 `parse_with_retry`（Google News 偶爾整次回空或錯誤頁，最多試 3 次、間隔 20 秒）。`scripts/news_health.py` 來源檔從 repo 移除後不再追蹤。

## 在地仿單（ficha técnica）區塊：AEMPS CIMA 的 4.1 原文節錄（2026-12-25）

用戶 2026-12-25 決定（NlTxGNN 試點後推來的第二批，另一站是 FRTxGNN）：藥物頁差異化改做**在地資料**。
既有的作用機轉區塊取自**美國仿單**，各站逐字相同、反而加重跨站重複；西班牙核准的適應症是本站獨有的事實，
而且頁面原本沒有（快速總覽的原適應症格寫「No consta en los datos locales」）。來源量測見母目錄
`.claude/LOCAL_SOURCES_20261225.md`。

### 架構（母 repo 共用、本站只放薄殼）

| 層 | 檔案 | 內容 |
|----|------|------|
| 共用 | 母 repo `.claude/local_smpc_lib.py`＋adapter `.claude/local_smpc_cima.py` → `tools/txgnn/.claude/`（sync_site_tools.py 同步） | 索引、取段、節錄、區塊產生、紀錄寫入、gate、CLI |
| 薄殼 | `scripts/build_local_smpc_reviews.py` | 只有一份 `CFG`：adapter 名（`cima`）、語言（es）、段落名稱、從快照取哪個欄位當鍵、頁面文字 |

### 取哪一節：4.1 Indicaciones terapéuticas（不是 5.1）

頁面已經有一個取自美國仿單的作用機轉區塊，CIMA 的 5.1 講的也是作用機轉與藥效學，加上去是重複；
4.1 是「這個藥在西班牙核准治什麼」，頁面上原本沒有任何地方講，而且各國真的不一樣，是 30 站之間
最不會重複的一段文字。**不翻譯**：原文本來就是西班牙文，所以 2026-11-19 的「當地語言摘要＋英文原文」
與 `auto_translate`、譯文 gate 一律不跑，這條線也不相依 claude CLI。

### 來源、鍵與挑選規則

- 索引：`https://cima.aemps.es/cima/rest/medicamentos?pagina=N`（公開 REST、免金鑰，25,601 筆）。
- 內文：`https://cima.aemps.es/cima/rest/docSegmentado/contenido/1?nregistro=<號>&seccion=4.1`（分節 API，
  不用切段、不用解 PDF）。出處連人看得懂的 `https://cima.aemps.es/cima/dochtml/ft/<號>/FT_<號>.html`（同一份文件），
  `--verify` 會從那個網址推回 nregistro 重新取一次。
- 鍵：`snapshots/es_licenses.json.gz` 的 `own`（nregistro）→ CIMA 清單**完全比對**；對不到就列待查，
  **不做名稱比對**（母 CLAUDE.md「讀不到資料就停」）。
- 只用**單一活性主體**（`vtm.nombre` 沒有「+」，去重音後前綴相含收斂）而且有分節 ficha técnica（`docs[].secc`）
  的產品：複方的 4.1 講的是複方的適應症。候選排序：有效→已上市→仿單新的→登記號（確定性的）。
- 節錄：照原文 1～4 句、不改寫、不跳句；`<li>` 轉文字時加回「- 」（CIMA 的 4.1 常是「引言：＋一串 <li>」，
  不加的話節錄會停在第一個項目，ibuprofeno 只剩「發燒」）；`min_len` 200（Nl 試點是 60，同一個理由）。

### 紀錄與 gate

- 紀錄走既有的 `action: section`（id `es-lsmpc-<日期>-<藥>-1`），由 `scripts/apply_drug_reviews.py` 套用。
- 切段結果（整段 4.1 原文＋來源回應的 sha256）存 `config/local_smpc_sections.json`，gate 用同一支節錄程式
  重切並重組整個區塊，跟紀錄與頁面逐字比。
- gate（`scripts/check_seo_docs.py` 第 24 項，函式 `build_local_smpc_reviews.gate_errors`）四條：
  (1) 紀錄的 nregistro 不在本藥快照的 `own` 裡就擋；(2) 區塊 ≠ 依紀錄的 url＋段落重算的結果就擋；
  (3) 公開頁沒有區塊也沒列待查就擋；(4) 同一頁兩個同名標題就擋。六種假資料實測都會擋
  （改編號、手改頁面、改紀錄 markdown、刪紀錄與區塊、插第二個標題、移走段落原文檔）。
- 查不到的進 `docs/_data/drug_reviews_uncertain.json`（source＝`local smpc`），`searched` 逐筆寫明試過哪個編號。

### 2026-12-25 結果

公開藥物頁 1142：**新區塊 1045（91.5%）**、**列待查 97**（1045＋97＝1142）。
待查的原因：只有複方 53、沒有分節 ficha técnica 21、不在 CIMA 現行清單 8、兩者兼有 11、
找到的仿單沒有可用的 4.1 4。鍵的命中率：1142 頁裡 1134 頁（99.3%）的 nregistro 對得到 CIMA 清單的列。

驗證：全量跑不抽樣；另寫一支規則不同的獨立偵測全量掃（引文是否逐字在 4.1 原文裡、編號是否屬本藥、
是否只引到小標、該有區塊卻沒有、列待查但其實切得出）→ 五項都是 0；待查的 93 筆以另一套判法
（`vtm` 字串直接數「+」）重算，沒有一筆其實可用；`--verify` 對 CIMA 重新切段 1045 筆不符 0
（另清掉 15 筆快取真的重新下載，也是 0）；抽樣讀 5 頁成品；`check_seo_docs.py` exit 0；
母目錄 `full_check.sh ESTxGNN` checker 0、skipped 0、row-status 0。

資料更新後：`python3 scripts/build_local_smpc_reviews.py --cache <目錄>`（新頁才會抓，已有紀錄或已列待查的不重抓），
再跑 `scripts/apply_drug_reviews.py`。
