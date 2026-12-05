#!/usr/bin/env python3
"""リポジトリの索引 INDEX.md を作り直す。

使い方: python3 tools/build_index.py [出力先（既定: INDEX.md）]

索引は「どこに何があるか」だけを書く。
"""
import datetime
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# lp-captures の案件名 → dictionary-jp の案件名（名前が違うものだけ）
DICT_PROJECT = {
    "mametetsu": "lepeel-mamatetsu",
    "prior": "shiseido-prior",
    "graceone": "shiseido-prior",
    "iore-gpu-server": "eole-gpu",
    "glamorouspats_20261201": "glamorous-pats",
}
SKIP = {"capturetest"}


def specs_of(path):
    """specs/<案件>/<日付>/ に置いてあるものを短い言葉で返す。"""
    if not os.path.isdir(path):
        return []
    files = set(os.listdir(path))
    has = []
    if {"lp_parts.json", "lp_parts_nomall.json"} & files:
        has.append("LPパーツ")
    if {"biz.json", "product_db.xlsx"} & files:
        has.append("事業者側DB")
    if os.path.isdir(os.path.join(path, "usp")):
        has.append("照合")
    if os.path.isdir(os.path.join(path, "conf")):
        has.append("入力")
    return has


def rows():
    keys = set()
    for base in ("captures", "specs"):
        for d in glob.glob(os.path.join(ROOT, base, "*", "*")):
            case, day = d.split(os.sep)[-2:]
            if case not in SKIP and re.fullmatch(r"\d{8}", day):
                keys.add((case, day))
    out = []
    for case, day in sorted(keys, key=lambda k: (k[1], k[0]), reverse=True):
        cap = os.path.join(ROOT, "captures", case, day)
        imgs = [f for f in os.listdir(cap)
                if f.lower().endswith((".png", ".jpg", ".jpeg", ".webp"))] if os.path.isdir(cap) else []
        shot_day = datetime.datetime.strptime(day, "%Y%m%d").date().isoformat()
        out.append({
            "case": case,
            "day": day,
            "dict": DICT_PROJECT.get(case, case),
            "imgs": len(imgs),
            "shot": shot_day if imgs else "—",
            "specs": "・".join(specs_of(os.path.join(ROOT, "specs", case, day))) or "—",
        })
    return out


def image_rows():
    """captures の画像ごとに、元データ（<名前>.source.json）のブランド・ページ・URL・撮影日・本文の有無を返す。"""
    out = []
    for img in sorted(glob.glob(os.path.join(ROOT, "captures", "*", "*", "*")), reverse=True):
        if not img.lower().endswith((".png", ".jpg", ".jpeg", ".webp")):
            continue
        case, day, fn = img.split(os.sep)[-3:]
        if case in SKIP or not re.fullmatch(r"\d{8}", day):
            continue
        stem = os.path.splitext(img)[0]
        m = {}
        if os.path.exists(stem + ".source.json"):
            try:
                m = json.load(open(stem + ".source.json", encoding="utf-8"))
            except ValueError:
                m = {}
        body = "・".join(k for k, e in (("md", ".md"), ("html", ".html")) if os.path.exists(stem + e)) or "—"
        out.append({"case": case, "day": day, "img": f"captures/{case}/{day}/{fn}", "brand": m.get("ブランド", "—"),
                    "page": m.get("ページ", "—") or "—", "url": m.get("URL", "—"),
                    "shot": datetime.datetime.strptime(day, "%Y%m%d").date().isoformat(), "body": body,
                    "parts": m.get("パーツ分解", "—")})
    return out


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "INDEX.md")
    rs = rows()
    today = datetime.date.today().isoformat()
    L = [f"# lp-captures 索引（{today} 更新）", "",
         "どこに何があるかだけを書いた一覧です。`python3 tools/build_index.py` で作り直します。手で直さないでください。", "",
         "## 読み方", "",
         "| 知りたいこと | 場所 |", "|---|---|",
         "| LPの全画面画像と元データ（出どころ・本文） | captures/<案件>/<日付>/ |",
         "| パーツ分解・事業者側DB・照合の元データ | specs/<案件>/<日付>/ |",
         "| 作り直しの手順 | specs/<案件>/<日付>/README.md |",
         "| 言葉・ブランド・検索数 | dictionary-jp の INDEX.md（案件名は下の表の「辞書の案件」） |", "",
         f"## 案件と日付（{len(rs)}）", "",
         "画像・specs とも消しません（保存期間の制限なし）。撮影日は captures/<案件>/<日付>/ の日付です。", "",
         "| 案件 | 日付 | 辞書の案件 | 画像 | 撮影日 | specs |",
         "|---|---|---|---|---|---|"]
    for r in rs:
        L.append(f"| {r['case']} | {r['day']} | {r['dict']} | {r['imgs']} | {r['shot']} | {r['specs']} |")
    ir = image_rows()
    L += ["", f"## LP画像と元データ（{len(ir)}）", "",
          "画像ごとの出どころ（ブランド・URL）と本文。元データは画像と同じフォルダの <名前>.source.json・<名前>.md（tools/save_source.py）。", "",
          "| 案件 | 撮影日 | 画像 | ブランド | ページ | URL | 本文 | パーツ分解 |",
          "|---|---|---|---|---|---|---|---|"]
    for r in ir:
        L.append(f"| {r['case']} | {r['shot']} | {r['img']} | {r['brand']} | {r['page']} | {r['url']} | {r['body']} | {r['parts']} |")
    L.append("")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(L))
    print(f"{out}: {len(rs)}件")


if __name__ == "__main__":
    main()
