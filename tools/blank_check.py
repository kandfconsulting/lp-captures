#!/usr/bin/env python3
"""全画面スクリーンショットの空白（ほぼ単色の行が続く部分）を調べる。
使い方: python3 tools/blank_check.py <スクリーンショット.png> [しきい値=0.2] [最小の高さpx=200]
出力: <スクリーンショット>.blank.json（空白の範囲 [[上端, 下端], ...] と割合）
終了コード: 0 = 空白の割合がしきい値以下 / 3 = しきい値を超えた（撮影の失敗とみなし、撮り直す）
最小の高さは幅440pxのときの値。幅が違う画像では幅に合わせて伸び縮みする。
空白の上下20pxは残す（パーツの余白を切りすぎないため）。
"""
import json, sys
import numpy as np
from PIL import Image

Image.MAX_IMAGE_PIXELS = None
KEEP = 20  # 空白の上下に残すpx

def blank_runs(src, min_h=200, std_max=3.0):
    a = np.asarray(Image.open(src).convert("L"), dtype=np.int16)
    h, w = a.shape
    min_h = int(min_h * w / 440)
    flat = list(a.std(axis=1) < std_max) + [False]
    runs, start = [], None
    for y, f in enumerate(flat):
        if f and start is None: start = y
        elif not f and start is not None:
            if y - start >= min_h: runs.append([start + KEEP, y - KEEP])
            start = None
    return runs, h, w

def main(src, threshold=0.2, min_h=200):
    runs, h, w = blank_runs(src, min_h)
    total = sum(b - a for a, b in runs)
    ratio = total / h if h else 0
    out = {"image": src, "width": w, "height": h, "blank_ratio": round(ratio, 3), "blank_runs": runs}
    json.dump(out, open(src.rsplit(".", 1)[0] + ".blank.json", "w"), ensure_ascii=False, indent=1)
    judge = "撮り直し" if ratio > threshold else "OK"
    print(f"{w}x{h} 空白 {ratio:.1%}（{len(runs)}か所）→ {judge}")
    sys.exit(3 if ratio > threshold else 0)

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit(2)
    main(a[0], *(float(v) for v in a[1:2]), *(int(v) for v in a[2:3]))
