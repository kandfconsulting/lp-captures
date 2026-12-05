#!/usr/bin/env python3
"""LP画像の元データ（出どころの情報とページの本文）を、画像と同じフォルダに保存する。

使い方:
  python3 tools/save_source.py captures/<案件>/<YYYYMMDD>/<名前> --brand ブランド --url LPのURL
         [--page ページ名] [--page-type 特設LP|商品ページ|ブランドトップ|モール]
         [--md 本文.md] [--html 本文.html] [--status 200] [--note メモ]
  python3 tools/save_source.py --backfill        specs の lp_parts*.json から、出どころの情報がない画像に付ける（本文なし）

保存するもの（captures/<案件>/<YYYYMMDD>/）:
  <名前>.source.json  ブランド・ページ・URL・ページの種類・撮影日・本文の有無・取得元
  <名前>.md           Firecrawl が返した markdown（--md を渡したとき）
  <名前>.html         Firecrawl が返した html（--html を渡したとき）
撮影日はフォルダの日付。画像と同じく消さない。
"""
import argparse
import datetime
import glob
import json
import os
import re
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAFE = re.compile(r"^[A-Za-z0-9_-]{1,64}$")


def die(m):
    print("エラー: " + m)
    sys.exit(1)


def stem_parts(stem):
    p = os.path.normpath(stem).split(os.sep)
    if len(p) < 4 or p[-4] != "captures":
        die("画像の場所は captures/<案件>/<YYYYMMDD>/<名前>（拡張子なし）で渡す")
    case, day, name = p[-3:]
    if not (SAFE.match(case) and re.fullmatch(r"\d{8}", day) and SAFE.match(name)):
        die("案件・名前は英数字と - _ だけ、日付は YYYYMMDD")
    return case, day, name


def write(stem, meta, md=None, html=None):
    case, day, name = stem_parts(stem)
    d = os.path.join(ROOT, "captures", case, day)
    os.makedirs(d, exist_ok=True)
    imgs = [f for f in os.listdir(d) if os.path.splitext(f)[0] == name and f.lower().endswith((".png", ".jpg", ".jpeg", ".webp"))]
    meta = dict(meta)
    meta.update({"案件": case, "撮影日": datetime.datetime.strptime(day, "%Y%m%d").date().isoformat(),
                 "画像": f"captures/{case}/{day}/{imgs[0]}" if imgs else "", "保存日": datetime.date.today().isoformat()})
    for src, ext, key in ((md, ".md", "本文（markdown）"), (html, ".html", "本文（html）")):
        if src:
            if not os.path.exists(src):
                die(f"{src} がありません")
            shutil.copyfile(src, os.path.join(d, name + ext))
            meta[key] = f"captures/{case}/{day}/{name}{ext}"
    p = os.path.join(d, name + ".source.json")
    old = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}
    old.update({k: v for k, v in meta.items() if v not in (None, "")})
    json.dump(old, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"保存 {p}" + ("（画像がまだない）" if not imgs else ""))


def backfill():
    n = 0
    for f in sorted(glob.glob(os.path.join(ROOT, "specs", "*", "*", "lp_parts*.json"))):
        try:
            d = json.load(open(f, encoding="utf-8"))
        except (OSError, ValueError):
            continue
        for lp in d.get("lps", []):
            shot = lp.get("shot", "")
            m = re.fullmatch(r"captures/([^/]+)/(\d{8})/([^/]+)\.(png|jpe?g|webp)", shot)
            if not m or os.path.exists(os.path.join(ROOT, "captures", m[1], m[2], m[3] + ".source.json")):
                continue
            if not os.path.exists(os.path.join(ROOT, shot)):
                continue
            write(os.path.join(ROOT, "captures", m[1], m[2], m[3]),
                  {"ブランド": lp.get("brand", ""), "ページ": lp.get("page", ""), "URL": lp.get("url", ""),
                   "ページの種類": lp.get("page_type", ""), "取得元": "Firecrawl（specs の lp_parts から後で付けた。本文なし）",
                   "パーツ分解": f"{os.path.relpath(f, ROOT)}（{lp.get('id', '')}）"})
            n += 1
    print(f"付けた画像 {n}")


if __name__ == "__main__":
    if sys.argv[1:] == ["--backfill"]:
        backfill(); sys.exit(0)
    a = argparse.ArgumentParser()
    a.add_argument("stem"); a.add_argument("--brand", required=True); a.add_argument("--url", required=True)
    a.add_argument("--page", default=""); a.add_argument("--page-type", default=""); a.add_argument("--md"); a.add_argument("--html")
    a.add_argument("--status", default=""); a.add_argument("--note", default="")
    x = a.parse_args()
    if not x.url.startswith("http"):
        die("URL は http で始める")
    write(x.stem, {"ブランド": x.brand, "ページ": x.page, "URL": x.url, "ページの種類": x.page_type,
                   "取得元": "Firecrawl", "statusCode": x.status, "メモ": x.note}, x.md, x.html)
