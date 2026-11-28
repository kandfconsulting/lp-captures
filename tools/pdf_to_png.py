#!/usr/bin/env python3
"""手動で保存したLPのPDFを、幅440pxの縦長PNG 1枚にする（Firecrawlで空白が多かったときの撮り直し用）。
使い方: python3 tools/pdf_to_png.py <LP.pdf> <出力.png> [幅px=440]
各ページを画像にして幅をそろえ、上から順につなぐ。ページの切れ目で白い余白が入ることがある
（blank_check.py が空白として拾い、ruler.py が省く）。
"""
import subprocess, sys, tempfile, glob, os
from PIL import Image

Image.MAX_IMAGE_PIXELS = None

def main(pdf, out, width=440):
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["pdftoppm", "-r", "150", "-png", pdf, os.path.join(d, "p")], check=True)
        pages = [Image.open(p).convert("RGB") for p in sorted(glob.glob(os.path.join(d, "p*.png")), key=lambda s: int(s.rsplit("-", 1)[1].split(".")[0]))]
        pages = [p.resize((width, max(1, round(p.height * width / p.width))), Image.LANCZOS) for p in pages]
        h = sum(p.height for p in pages)
        im = Image.new("RGB", (width, h), "white"); y = 0
        for p in pages: im.paste(p, (0, y)); y += p.height
        im.save(out, optimize=True)
    print(f"{len(pages)}ページ → {out}（{width}x{h}）")

if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 2: print(__doc__); sys.exit(2)
    main(a[0], a[1], *(int(v) for v in a[2:3]))
