#!/usr/bin/env python3
"""切り抜き画像を一覧にして、境目のずれを目で確かめる。
使い方: python3 tools/contact_sheet.py <cropsフォルダ> <LP_ID> <出力.jpg>
"""
import glob, os, sys
from PIL import Image, ImageDraw

def main(folder, lpid, out):
    fs = sorted(glob.glob(os.path.join(folder, f"{lpid}_*.jpg")))
    ims = [Image.open(f) for f in fs]; W = 1400; x = y = rowh = 0; pos = []
    for f, i in zip(fs, ims):
        if x + i.width > W: x = 0; y += rowh + 24; rowh = 0
        pos.append((f, i, x, y)); x += i.width + 8; rowh = max(rowh, i.height)
    sheet = Image.new("RGB", (W, y + rowh + 24), "white"); d = ImageDraw.Draw(sheet)
    for f, i, x, y in pos:
        sheet.paste(i, (x, y + 18)); d.text((x, y + 2), os.path.basename(f), fill=(255, 0, 0))
    sheet.save(out, quality=80); print(out, len(fs), "枚")

if __name__ == "__main__":
    if len(sys.argv) != 4: print(__doc__); sys.exit(2)
    main(*sys.argv[1:])
