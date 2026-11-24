#!/usr/bin/env python3
"""パーツの境目を決めるための、目盛り付きの縦長分割画像を作る。
使い方: python3 tools/ruler.py <スクリーンショット.png> <x左> <x右> <出力の接頭辞> [目盛りpx=100] [1枚の高さpx=3000] [縮小率=0.75]
出力: <接頭辞>0.jpg, <接頭辞>1.jpg ...（左端の赤い数字が、元画像の上からのpx）
x左・x右は本文の列の範囲。分からなければ 0 と画像の幅を指定する。
"""
import sys
from PIL import Image, ImageDraw

def main(src, x0, x1, prefix, step=100, chunk=3000, scale=0.75):
    im = Image.open(src).convert("RGB"); h = im.height; n = 0
    for y in range(0, h, chunk):
        c = im.crop((x0, y, x1, min(y + chunk, h)))
        out = Image.new("RGB", (c.width + 90, c.height), "white"); out.paste(c, (90, 0)); d = ImageDraw.Draw(out)
        for yy in range(((y + step - 1) // step) * step, min(y + chunk, h), step):
            r = yy - y; d.line([(0, r), (out.width, r)], fill=(255, 0, 0), width=1); d.text((2, r + 2), str(yy), fill=(255, 0, 0))
        if scale != 1.0: out = out.resize((int(out.width * scale), int(out.height * scale)))
        out.save(f"{prefix}{n}.jpg", quality=80); n += 1
    print(f"{n}枚 {prefix}0.jpg 〜 （高さ {h}px）")

if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 4: print(__doc__); sys.exit(2)
    main(a[0], int(a[1]), int(a[2]), a[3], *(int(v) for v in a[4:6]), *(float(v) for v in a[6:7]))
