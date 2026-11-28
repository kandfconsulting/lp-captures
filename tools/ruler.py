#!/usr/bin/env python3
"""パーツの境目を決めるための、目盛り付きの縦長分割画像を作る。
使い方: python3 tools/ruler.py <スクリーンショット.png> <x左> <x右> <出力の接頭辞> [目盛りpx=100] [1枚の高さpx=3000] [縮小率=0.75]
出力: <接頭辞>0.jpg, <接頭辞>1.jpg ...（左端の赤い数字が、元画像の上からのpx）
x左・x右は本文の列の範囲。分からなければ 0 と画像の幅を指定する。
同じ場所に <スクリーンショット>.blank.json（tools/blank_check.py の出力）があれば、
空白の範囲は画像に入れず、灰色の帯「BLANK 上端-下端 skipped」に置き換える。目盛りの数字は元画像のpxのまま。
"""
import json, os, sys
from PIL import Image, ImageDraw

Image.MAX_IMAGE_PIXELS = None
BAND = 40  # 省略を示す帯の高さ

def segments(src, h):
    """空白を除いた残す範囲 [(上端, 下端), ...] を返す。"""
    p = src.rsplit(".", 1)[0] + ".blank.json"
    runs = json.load(open(p))["blank_runs"] if os.path.exists(p) else []
    segs, y = [], 0
    for a, b in sorted(runs):
        if a > y: segs.append((y, a))
        y = max(y, b)
    if y < h: segs.append((y, h))
    return segs, runs

def main(src, x0, x1, prefix, step=100, chunk=3000, scale=0.75):
    im = Image.open(src).convert("RGB"); h = im.height
    segs, runs = segments(src, h)
    # 残す範囲を chunk の高さごとに詰める（長い範囲は分ける）
    pages, cur, used = [], [], 0
    for a, b in segs:
        while a < b:
            take = min(b - a, chunk - used)
            cur.append((a, a + take)); used += take; a += take
            if used >= chunk: pages.append(cur); cur, used = [], 0
    if cur:
        if pages and used < 300: pages[-1].extend(cur)  # 短い端数は前の1枚に足す
        else: pages.append(cur)
    n = 0
    for page in pages:
        H = sum(b - a for a, b in page) + BAND * (len(page) - 1)
        out = Image.new("RGB", (x1 - x0 + 90, H), "white"); d = ImageDraw.Draw(out); r0 = 0
        for i, (a, b) in enumerate(page):
            if i:
                d.rectangle([0, r0, out.width, r0 + BAND - 1], fill=(200, 200, 200))
                gap = [r for r in runs if page[i - 1][1] <= r[0] and r[1] <= a]
                label = f"BLANK {gap[0][0]}-{gap[-1][1]} skipped" if gap else "(cont.)"
                d.text((95, r0 + 12), label, fill=(80, 80, 80)); r0 += BAND
            out.paste(im.crop((x0, a, x1, b)), (90, r0))
            for yy in range(((a + step - 1) // step) * step, b, step):
                r = r0 + yy - a; d.line([(0, r), (out.width, r)], fill=(255, 0, 0), width=1); d.text((2, r + 2), str(yy), fill=(255, 0, 0))
            r0 += b - a
        if scale != 1.0: out = out.resize((int(out.width * scale), int(out.height * scale)))
        out.save(f"{prefix}{n}.jpg", quality=80); n += 1
    skipped = sum(b - a for a, b in runs)
    print(f"{n}枚 {prefix}0.jpg 〜 （高さ {h}px、空白 {skipped}px を省略）")

if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 4: print(__doc__); sys.exit(2)
    main(a[0], int(a[1]), int(a[2]), a[3], *(int(v) for v in a[4:6]), *(float(v) for v in a[6:7]))
