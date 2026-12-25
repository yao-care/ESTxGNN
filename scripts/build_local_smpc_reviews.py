#!/usr/bin/env python3
"""藥物頁的「在地仿單（ficha técnica）」區塊 —— ESTxGNN 薄殼（2026-12-25；NlTxGNN 試點後推來的第二批）。

共用程式在母 repo `.claude/local_smpc_lib.py`＋adapter `.claude/local_smpc_cima.py`，由 .claude/sync_site_tools.py
同步到 `tools/txgnn/.claude/`；本檔只給一份設定（adapter 名、語言、段落名稱、從許可證快照取哪個欄位當鍵、頁面文字），
不重複實作抓取、節錄、gate。

為什麼取 4.1（Indicaciones terapéuticas），不是 5.1：
  (1) 本站藥物頁已經有一個作用機轉區塊，取自**美國 FDA 仿單**（2026-11-19 起）。CIMA 的 5.1 講的也是
      作用機轉與藥效學，兩段會講同一件事，差別只在語言——加上去是重複，不是差異化。
  (2) 4.1 是「這個藥在西班牙核准治什麼」，頁面上目前沒有任何地方講：快速總覽的原適應症格寫
      「No consta en los datos locales」（許可證快照只有 nregistro 與狀態，沒有適應症文字）。
  (3) 核准適應症是各國真的會不一樣的東西，是 30 站之間最不會重複的一段文字。
  不翻譯：原文本來就是西班牙文（本站語言），所以 2026-11-19 的「當地語言摘要＋英文原文」與 auto_translate、
  譯文 gate 一律不跑，這條線也不相依 claude CLI。

鍵：`snapshots/es_licenses.json.gz` 的 own（nregistro，例「84740」「1221706001」）→ CIMA 清單完全比對。
  對不到就列進待查清單，不做名稱比對（母 CLAUDE.md「讀不到資料就停」）。

CIMA 有分節 API（`docSegmentado/contenido/1?nregistro=…&seccion=4.1`），所以不用切段、不用解 PDF：
  head_re 只是「從頭開始」、next_re 永遠不比中，共用流程一個字都不用改。

用法：
  python3 scripts/build_local_smpc_reviews.py --cache <目錄> [--dry-run] [--out x.json] [藥 ...]
  python3 scripts/build_local_smpc_reviews.py --list     # 只列公開頁有沒有區塊（不連網）
  python3 scripts/build_local_smpc_reviews.py --check    # gate 用（不連網）
  python3 scripts/build_local_smpc_reviews.py --cache <目錄> --verify   # 對 CIMA 重新取一次段複查
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools" / "txgnn" / ".claude"))
import local_smpc_lib as L  # noqa: E402
import local_smpc_cima  # noqa: E402,F401  （只為了把 `cima` adapter 註冊進共用程式）

DOCS = ROOT / "docs"

CFG = {
    "site": "ESTxGNN",
    "label": "在地仿單（ficha técnica）區塊",
    "adapter": "cima",
    "lang": "es",
    "prefix": "es-lsmpc",
    "key_name": "número de registro (CIMA)",
    "heading": "## Indicaciones autorizadas en España",
    # 插入位置：細胞毒性／安全性段之前（跟 scripts/sync_license_tables.py 的 ADD_BEFORE 同一順序）
    "before": [r"^## Citotoxicidad\b", r"^## Consideraciones de [Ss]eguridad\b",
               r"^## Conclusi[oó]n y Pr[oó]ximos Pasos\b", r"^<!-- review:begin log -->",
               r"^## Registro de revisi[oó]n\b", r"^## Descargo de responsabilidad\b"],
    "section": "4.1 Indicaciones terapéuticas",
    # CIMA 的分節 API 已經只回 4.1，所以不切段：從頭開始、沒有下一段
    "head_re": re.compile(r"\A"),
    "next_re": re.compile(r"(?!x)x"),
    # min_len 200（Nl 試點是 60）：CIMA 的 4.1 常是「適應症小標／引言＋一串 <li>」，60 會讓節錄停在
    # 小標加第一個項目（ibuprofeno 只剩「發燒」），讀起來像那是唯一的適應症。
    "excerpt_opts": {"min_len": 200, "max_sent": 4, "max_len": 700, "hard_max": 1100,
                     "max_lines": 8, "min_total": 8},
    # 節錄要真的是適應症內容（程式判定，不靠人讀）
    "indication_words": re.compile(
        r"indicad|indicaci[oó]n|tratamiento|tratar|prevenci[oó]n|prevenir|profilaxis|alivio|aliviar|"
        r"sintom[aá]tic|destinado a|anticoncep|diagn[oó]stic|anestesia|analgesia|sustituci[oó]n|"
        r"suplement|vacunaci[oó]n|inmunizaci[oó]n|terapia|se utiliza|est[aá] autorizado|"
        r"en (?:adultos|ni[nñ]os|pacientes|adolescentes)", re.I),
    # 2026-12-25（照 NlTxGNN 的做法）：原條件（上面）不動，另加一組——4.1 有時只是一串病名
    # （「Hipertensión arterial.」），沒有任何「indicado／tratamiento」字樣。那種也算合法的適應症文字，
    # 只要不是別的段落的內容（劑量、禁忌、警告）就收。
    "not_indication": re.compile(r"^\s*(?:Posolog[ií]a|Contraindicaciones|Hipersensibilidad a|No (?:usar|administrar)|"
                                 r"Advertencias|Forma de administraci[oó]n|La dosis recomendada)", re.I),
    "snapshot": ROOT / "snapshots" / "es_licenses.json.gz",
    "snapshot_key": "own",
    "drugs_dir": DOCS / "_drugs",
    "reviews_file": DOCS / "_data" / "drug_reviews.json",
    "uncertain_file": DOCS / "_data" / "drug_reviews_uncertain.json",
    # 取回的 4.1 原文＋來源回應的 sha256：gate 用它把區塊重算一次；--verify 會對 CIMA 複查
    "sections_file": ROOT / "config" / "local_smpc_sections.json",
    "uncertain_source": "local smpc",
    "uncertain_issue": "No se ha encontrado la sección 4.1 de una ficha técnica española para esta página",
    # 待查清單裡的說明字樣（共用程式的預設是荷蘭文，試點站留下的；這裡換成本站語言）
    "why_no_key": "no hay {key} para este medicamento en {snap}",
    "why_no_section": "sin sección {section} en este documento",
    "why_unusable": "(sección {section} sin texto utilizable)",
    "max_candidates": 6,
    "via": "AEMPS CIMA, REST /medicamentos + /docSegmentado",
    # 頁面文字（西班牙文；全部由程式填）
    "lead": ("El texto siguiente está tomado literalmente de la sección {section} de la ficha técnica española "
             "de {product} (número de registro {licence_id}), publicada por la {regulator}. Se refiere a la "
             "indicación autorizada en España de este medicamento, no a una predicción de esta página. Otros "
             "medicamentos con el mismo principio activo pueden tener una indicación autorizada distinta."),
    "tail": ("Fuente: [{title}]({url}), sección {section}; número de registro {licence_id}; "
             "ficha técnica actualizada: {doc_date}; consultado el {accessed}."),
    "source_title": "{product} — ficha técnica ({regulator})",
    "summary": "Se cita la sección {section} de la ficha técnica española de {product}",
    "finding": ("頁面原本沒有西班牙核准適應症的原文（快速總覽的原適應症格寫「No consta en los datos locales」）。"
                "核准適應症是藥品本身的事實、不是模型預測，依 AEMPS CIMA 的西班牙文 ficha técnica 4.1 原文節錄補上一個區塊，"
                "附可點的出處、登記號、仿單更新日與取用日期。模型預測、證據等級與其他正文不動。"),
    "note": ("La indicación autorizada no figuraba en los datos recopilados para este informe; esta sección cita "
             "la sección {section} de la ficha técnica española publicada por la {regulator}."),
    "method": "scripts/build_local_smpc_reviews.py（2026-12-25 建；共用程式 tools/txgnn/.claude/local_smpc_lib.py＋local_smpc_cima.py）",
    "reason_no_candidate": ("ninguno de los {n} números de registro de CIMA de este medicamento corresponde a un "
                            "producto con un solo principio activo y ficha técnica seccionada "
                            "(no se usan las asociaciones)"),
    "reason_no_section": "las fichas técnicas encontradas no tienen una sección {section} utilizable",
}


def gate_errors():
    """gate（scripts/check_seo_docs.py）用。"""
    return L.gate_errors(CFG)


if __name__ == "__main__":
    sys.exit(L.main(CFG))
