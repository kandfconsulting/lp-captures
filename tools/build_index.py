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


def lp_rows():
    """specs/<案件>/<日付>/lp_parts*.json の LP ごとに、ブランド・ページ・URL・画像と撮影日を返す。"""
    out = []
    for f in sorted(glob.glob(os.path.join(ROOT, "specs", "*", "*", "lp_parts*.json")), reverse=True):
        case, day = f.split(os.sep)[-3:-1]
        if case in SKIP:
            continue
        try:
            d = json.load(open(f, encoding="utf-8"))
        except (OSError, ValueError):
            continue
        for lp in d.get("lps", []):
            shot = lp.get("shot", "")
            m = re.search(r"/(\d{8})/", shot)
            out.append({"case": case, "day": day, "file": os.path.basename(f), "id": lp.get("id", ""),
                        "brand": lp.get("brand", ""), "page": lp.get("page", ""), "url": lp.get("url", ""),
                        "shot": shot or "—", "shot_day": datetime.datetime.strptime(m[1], "%Y%m%d").date().isoformat() if m else "—",
                        "parts": len(lp.get("parts", []))})
    seen, uniq = set(), []
    for r in out:   # lp_parts.json と lp_parts_nomall.json に同じLPがあれば1行にする
        k = (r["case"], r["day"], r["id"], r["url"])
        if k not in seen:
            seen.add(k); uniq.append(r)
    return uniq


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "INDEX.md")
    rs = rows()
    today = datetime.date.today().isoformat()
    L = [f"# lp-captures 索引（{today} 更新）", "",
         "どこに何があるかだけを書いた一覧です。`python3 tools/build_index.py` で作り直します。手で直さないでください。", "",
         "## 読み方", "",
         "| 知りたいこと | 場所 |", "|---|---|",
         "| LPの全画面画像 | captures/<案件>/<日付>/ |",
         "| パーツ分解・事業者側DB・照合の元データ | specs/<案件>/<日付>/ |",
         "| 作り直しの手順 | specs/<案件>/<日付>/README.md |",
         "| 言葉・ブランド・検索数 | dictionary-jp の INDEX.md（案件名は下の表の「辞書の案件」） |", "",
         f"## 案件と日付（{len(rs)}）", "",
         "画像・specs とも消しません（保存期間の制限なし）。撮影日は captures/<案件>/<日付>/ の日付です。", "",
         "| 案件 | 日付 | 辞書の案件 | 画像 | 撮影日 | specs |",
         "|---|---|---|---|---|---|"]
    for r in rs:
        L.append(f"| {r['case']} | {r['day']} | {r['dict']} | {r['imgs']} | {r['shot']} | {r['specs']} |")
    lr = lp_rows()
    L += ["", f"## LPパーツのLP（{len(lr)}）", "",
          "案件ごとに、パーツ分解したLPのブランドとURL。元は specs/<案件>/<日付>/lp_parts*.json。", "",
          "| 案件 | 日付 | LP_ID | ブランド | ページ | URL | 画像 | 撮影日 | パーツ数 |",
          "|---|---|---|---|---|---|---|---|---|"]
    for r in lr:
        L.append(f"| {r['case']} | {r['day']} | {r['id']} | {r['brand']} | {r['page']} | {r['url']} | {r['shot']} | {r['shot_day']} | {r['parts']} |")
    L.append("")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(L))
    print(f"{out}: {len(rs)}件")


if __name__ == "__main__":
    main()
