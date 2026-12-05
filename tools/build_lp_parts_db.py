#!/usr/bin/env python3
"""LPパーツDB（Excel）を作る。

使い方:
  python3 tools/build_lp_parts_db.py <spec.json> <dict.json> <lp_elements.json> <出力.xlsx>

spec.json の形（キーはすべて必須。値がない項目は空文字か空リスト）:
{
  "project": "prior", "category": "allinone-skincare", "category_name": "オールインワン化粧品",
  "date": "2026-11-24",
  "lps": [{
    "id": "PR01", "brand": "...", "page": "...", "url": "...", "page_type": "特設LP|商品ページ|ブランドトップ",
    "shot": "captures/<案件>/<日付>/<名前>.png", "x_range": [815, 1315],
    "parts": [{
      "no": 1, "y": [0, 700], "fv": "○|一部|", "display": "開いている|閉じている",
      "part_type": "<lp_elements.json の part_types>",
      "consumer": ["<dict の選ぶ条件の語、または不安の分類名>"],
      "unconfirmed": ["<辞書にない言葉>"],
      "elements": ["E01", ...], "expressions": ["X01", ...],
      "heading": "", "body": "", "image_text": "", "source": "テキスト|画像|両方",
      "evidence": "", "note": ""
    }]
  }],
  "firecrawl_log": [{"stage": "", "tool": "", "formats": "", "target": "", "purpose": "", "result": "", "credits": 1}]
}
切り抜き画像は <出力.xlsx> と同じ場所の crops/ に保存する。
"""
import json, re, os, sys
from PIL import Image as PImage
from openpyxl import Workbook
from openpyxl.drawing.image import Image as XImage
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

F = "Arial"
HF = Font(name=F, bold=True, color="FFFFFF", size=10); HFILL = PatternFill("solid", fgColor="1F3864")
B = Font(name=F, size=10); BB = Font(name=F, size=10, bold=True)
thin = Side(style="thin", color="BFBFBF"); BD = Border(left=thin, right=thin, top=thin, bottom=thin)
WR = Alignment(wrap_text=True, vertical="top")
SEP = "／"
IMG_W, IMG_MAXH = 300, 460


def header(ws, cols, widths):
    for i, (c, w) in enumerate(zip(cols, widths), 1):
        x = ws.cell(row=1, column=i, value=c); x.font = HF; x.fill = HFILL; x.border = BD
        x.alignment = Alignment(wrap_text=True, vertical="center")
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.freeze_panes = "A2"


def put(ws, r, c, v, font=B):
    x = ws.cell(row=r, column=c, value=v); x.font = font; x.border = BD; x.alignment = WR
    return x


def shot_path(p, base):
    """実行した場所（リポジトリの直下）から見たパスを優先し、なければ spec.json の場所から探す"""
    return p if os.path.exists(p) else os.path.join(base, p)


def tags(lst):
    return (SEP + SEP.join(lst) + SEP) if lst else ""


def main(spec_p, dict_p, el_p, out_p):
    spec = json.load(open(spec_p)); dic = json.load(open(dict_p)); el = json.load(open(el_p))
    base = os.path.dirname(os.path.abspath(spec_p))
    crops = os.path.join(os.path.dirname(os.path.abspath(out_p)), "crops"); os.makedirs(crops, exist_ok=True)
    E, X = el["elements"], el["expressions"]

    # 消費者の言葉の一覧（辞書の選ぶ条件の語＋悩み・目的の語＋不安の分類名）
    vocab = [(f"選ぶ条件：{g}", t) for g, ts in dic.get("choice_conditions", {}).items() for t in ts]
    vocab += [(f"悩み・目的：{g}", t) for g, ts in dic.get("concerns_goals", {}).items() for t in ts]
    vocab += [("不安", a) for a in dic.get("anxiety", {})]
    known = {t for _, t in vocab}

    # 入力の検査
    errs = []
    for lp in spec["lps"]:
        for p in lp["parts"]:
            for t in p["consumer"]:
                if t not in known: errs.append(f'{lp["id"]}-{p["no"]}: 辞書にない語「{t}」は consumer ではなく unconfirmed に入れる')
            for e in p["elements"]:
                if e not in E: errs.append(f'{lp["id"]}-{p["no"]}: 訴求要素 {e} は一覧にない')
            for x in p["expressions"]:
                if x not in X: errs.append(f'{lp["id"]}-{p["no"]}: 表現手法 {x} は一覧にない')
            if p["part_type"] not in el["part_types"]:
                errs.append(f'{lp["id"]}-{p["no"]}: パーツ種別「{p["part_type"]}」は一覧にない')
    if errs:
        print("\n".join(errs)); sys.exit(1)

    wb = Workbook()
    ws = wb.active; ws.title = "使い方"; ws.column_dimensions["A"].width = 112
    lines = [
        (f"LPパーツDB　{spec.get('category_name', '')}　（{spec['date']}）", True),
        ("LPを上から順にパーツへ区切り、何をどんな言葉と表現で伝えているかを1行ずつ記録したデータ。", False),
        ("", False), ("シート", True),
        ("LP一覧：対象LPと取得情報／比較_消費者の言葉：カテゴリ辞書の選ぶ条件・不安が、どのLPのどこに出るか", False),
        ("比較_LP訴求要素：実績・口コミ・価格などLPの作りの比較／パーツDB_<LP_ID>：LPごとに1パーツ1行（切り抜き画像つき）", False),
        ("分類一覧：パーツ種別・訴求要素・表現手法／Firecrawl使用記録：使った機能とクレジット", False),
        ("", False), ("パーツDBの列の決まり", True),
        ("消費者の言葉：カテゴリ辞書（dictionary-jp の dict.json）の語だけ。複数は「／」で区切り、前後にも「／」を付ける", False),
        ("辞書にない言葉：LPに出たが辞書にない言葉。dictionary-jp の candidates.json に候補として足してある（未確認）", False),
        ("FV内：最初の画面（横440px・高さ956px）に入るか。○＝入る、一部＝途中で切れる", False),
        ("表示状態：開いている＝最初から見える／閉じている＝アコーディオンやQ&Aで、開かないと見えない（本文はHTMLから取得）", False),
        ("画像内の文字：テキスト取得では取れず、スクリーンショットを読んで分かった文字", False),
        ("キャプチャ：全画面スクリーンショットから位置の列の範囲を切り抜いた縮小画像。境目は数十px程度ずれることがある", False),
    ]
    for i, (t, b) in enumerate(lines, 1):
        c = ws.cell(row=i, column=1, value=t); c.font = Font(name=F, size=12 if i == 1 else 10, bold=b); c.alignment = Alignment(wrap_text=True)

    # LP一覧
    ws = wb.create_sheet("LP一覧")
    header(ws, ["LP_ID", "ブランド", "商品・ページ", "ページの種類", "URL", "スクリーンショット（lp-captures内）", "撮影日", "縦の長さ(px)", "パーツ数"],
           [8, 22, 36, 12, 44, 42, 11, 11, 9])
    for r, lp in enumerate(spec["lps"], 2):
        h = PImage.open(shot_path(lp["shot"], base)).height
        m = re.search(r"/(\d{4})(\d{2})(\d{2})/", lp["shot"])   # 撮影日＝captures/<案件>/<日付>/ の日付（画像は消さない）
        day = f"{m[1]}-{m[2]}-{m[3]}" if m else ""
        for c, v in enumerate([lp["id"], lp["brand"], lp["page"], lp["page_type"], lp["url"], lp["shot"], day, h], 1):
            put(ws, r, c, v)
        ws.cell(row=r, column=8).number_format = "#,##0"
        put(ws, r, 9, f"=COUNTA('パーツDB_{lp['id']}'!A:A)-1")

    # 比較シート（消費者の言葉・LP訴求要素）
    def compare(title, rows, col_letter, extra_note):
        ws = wb.create_sheet(title)
        cols = ["区分", "項目"]; widths = [18, 26]
        for lp in spec["lps"]:
            cols += [f"{lp['id']} パーツ数", f"{lp['id']} 初出の順番", f"{lp['id']} FV内"]; widths += [10, 10, 8]
        header(ws, cols, widths)
        for i, (g, t) in enumerate(rows, 2):
            put(ws, i, 1, g); x = put(ws, i, 2, t)
            if str(t).startswith("="): x.data_type = "s"  # 辞書の「=語」（語全体の一致）を数式にしない
            for k, lp in enumerate(spec["lps"]):
                sh = f"'パーツDB_{lp['id']}'"; c0 = 3 + k * 3
                crit = f'"*{SEP}"&$B{i}&"{SEP}*"'
                put(ws, i, c0, f"=COUNTIFS({sh}!${col_letter}:${col_letter},{crit})")
                put(ws, i, c0 + 1, f'=IF({get_column_letter(c0)}{i}=0,"-",_xlfn.MINIFS({sh}!$B:$B,{sh}!${col_letter}:${col_letter},{crit}))')
                put(ws, i, c0 + 2, f'=IF(COUNTIFS({sh}!${col_letter}:${col_letter},{crit},{sh}!$D:$D,"○")+COUNTIFS({sh}!${col_letter}:${col_letter},{crit},{sh}!$D:$D,"一部")>0,"○","")')
        n = len(rows) + 3
        ws.cell(row=n, column=1, value="読み方：パーツ数＝その項目を含むパーツの数。初出の順番＝上から何番目のパーツで初めて出るか。FV内＝最初の画面に出るか。" + extra_note).font = Font(name=F, size=9, italic=True)
        ws.auto_filter.ref = f"A1:{get_column_letter(len(cols))}{len(rows)+1}"
        return ws, n

    ws, n = compare("比較_消費者の言葉", vocab, "G", "どのLPにも0件の語は、消費者は探しているのにLPが触れていない候補。")
    r = n + 2
    ws.cell(row=r, column=1, value="辞書にない言葉（LPごと・未確認）").font = BB
    for lp in spec["lps"]:
        r += 1
        words = []
        for p in lp["parts"]:
            for w in p["unconfirmed"]:
                if w not in words: words.append(w)
        ws.cell(row=r, column=1, value=lp["id"]).font = B
        ws.cell(row=r, column=2, value="、".join(words)).font = B
    compare("比較_LP訴求要素", [(k, v["name"]) for k, v in E.items()], "I", "")
    # 訴求要素の行は「項目」に名前を出し、照合はパーツDB側も名前で持つ

    # パーツDB_<LP_ID>
    cols = ["LP_ID", "順番", "キャプチャ", "FV内", "表示状態", "パーツ種別", "消費者の言葉（辞書）", "辞書にない言葉",
            "LPの訴求要素", "表現手法", "見出し・キャッチ（原文）", "本文・要点（原文）", "画像内の文字", "取得元",
            "根拠・注記", "備考", "位置（上端px）", "位置（下端px）"]
    widths = [8, 6, 44, 6, 9, 14, 26, 20, 22, 20, 34, 44, 32, 8, 30, 26, 10, 10]
    for lp in spec["lps"]:
        ws = wb.create_sheet(f"パーツDB_{lp['id']}")
        header(ws, cols, widths)
        src = PImage.open(shot_path(lp["shot"], base)).convert("RGB")
        x0, x1 = lp["x_range"]
        for r, p in enumerate(lp["parts"], 2):
            vals = [lp["id"], p["no"], None, p["fv"], p["display"], p["part_type"], tags(p["consumer"]),
                    "、".join(p["unconfirmed"]), tags([E[e]["name"] for e in p["elements"]]),
                    tags([X[x]["name"] for x in p["expressions"]]), p["heading"], p["body"], p["image_text"],
                    p["source"], p["evidence"], p["note"], p["y"][0], p["y"][1]]
            for c, v in enumerate(vals, 1):
                put(ws, r, c, v)
            ws.cell(row=r, column=17).number_format = "#,##0"; ws.cell(row=r, column=18).number_format = "#,##0"
            y0, y1 = p["y"]
            if y1 > y0:
                crop = src.crop((x0, y0, x1, min(y1, src.height)))
                s = min(IMG_W / crop.width, IMG_MAXH / crop.height)
                crop = crop.resize((max(1, int(crop.width * s)), max(1, int(crop.height * s))), PImage.LANCZOS)
                f = os.path.join(crops, f"{lp['id']}_{p['no']:02d}.jpg"); crop.save(f, quality=82)
                ws.add_image(XImage(f), f"C{r}")
                ws.row_dimensions[r].height = max(crop.height * 0.75 + 6, 60)
            else:
                ws.row_dimensions[r].height = 60
        ws.auto_filter.ref = f"A1:R{len(lp['parts'])+1}"
        dv = DataValidation(type="list", formula1=f"=分類一覧!$A$2:$A${1+len(el['part_types'])}", allow_blank=True); ws.add_data_validation(dv); dv.add("F2:F500")
        dv2 = DataValidation(type="list", formula1='"テキスト,画像,両方"', allow_blank=True); ws.add_data_validation(dv2); dv2.add("N2:N500")
        dv3 = DataValidation(type="list", formula1='"○,一部"', allow_blank=True); ws.add_data_validation(dv3); dv3.add("D2:D500")
        dv4 = DataValidation(type="list", formula1='"開いている,閉じている"', allow_blank=True); ws.add_data_validation(dv4); dv4.add("E2:E500")

    # 比較_LP訴求要素は名前で照合するので、項目列を名前に、区分列をIDにしてある（compare の rows）

    # 分類一覧
    ws = wb.create_sheet("分類一覧")
    header(ws, ["パーツ種別", "", "ID", "LPの訴求要素", "目安", "", "ID", "表現手法", "目安"], [20, 3, 6, 20, 36, 3, 6, 18, 34])
    for i, t in enumerate(el["part_types"], 2): ws.cell(row=i, column=1, value=t).font = B
    for i, (k, v) in enumerate(E.items(), 2):
        for c, val in ((3, k), (4, v["name"]), (5, v["hint"])): ws.cell(row=i, column=c, value=val).font = B
    for i, (k, v) in enumerate(X.items(), 2):
        for c, val in ((7, k), (8, v["name"]), (9, v["hint"])): ws.cell(row=i, column=c, value=val).font = B
    n = max(len(el["part_types"]), len(E), len(X)) + 3
    ws.cell(row=n, column=1, value=f"消費者の言葉は dictionary-jp の categories/{spec['category']}/dict.json（選ぶ条件・不安）、上の3分類は common/lp_elements.json（{el.get('version', '')}）").font = Font(name=F, size=9, italic=True)

    # Firecrawl使用記録
    ws = wb.create_sheet("Firecrawl使用記録")
    header(ws, ["No", "段階", "Firecrawlの機能", "指定した形式", "対象", "目的", "結果", "クレジット"], [5, 12, 18, 30, 48, 26, 40, 10])
    log = spec.get("firecrawl_log", [])
    for r, l in enumerate(log, 2):
        for c, v in enumerate([r - 1, l["stage"], l["tool"], l["formats"], l["target"], l["purpose"], l["result"], l["credits"]], 1):
            put(ws, r, c, v)
    r = len(log) + 2
    ws.cell(row=r, column=7, value="合計").font = BB
    ws.cell(row=r, column=8, value=f"=SUM(H2:H{max(r-1, 2)})").font = BB
    ws.cell(row=r + 2, column=1, value="クレジット数は各ツールの応答（creditsUsed）の値。404でも1クレジット消費する。スクリーンショットは scrape 1回に含まれる。").font = Font(name=F, size=9, italic=True)

    wb.save(out_p)
    print("saved", out_p)


if __name__ == "__main__":
    if len(sys.argv) != 5:
        print(__doc__); sys.exit(2)
    main(*sys.argv[1:])
