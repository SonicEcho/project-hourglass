"""新しい2-1 の工場の正面の、扉が開いた絵（part.a21f_factory_open）を作る。
届いた扉の開いた絵（ART_QUEUE の AU.）は、塀の上の雪や地面が閉じた絵と少し違って描かれた（閉じた絵の添付で、その部分が透けていたため）。
2026-12-10（開発者：塀の上の雪や地面が少しだけ差分になっている）：閉じた絵（part.a21f_factory）に、届いた絵の扉の所だけを重ねる。
位置は門柱で合わせた（同じ大きさで、届いた絵を下へ 13 ずらす）。使い方：python3 scripts/a21_factory_open.py 届いた絵を切り出したもの.webp"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
closed = Image.open('public/assets/sprites/parts/a21f_factory.webp').convert('RGBA')
opened = Image.open(sys.argv[1]).convert('RGBA')
DY = 13
shifted = Image.new('RGBA', closed.size, (0, 0, 0, 0))
shifted.paste(opened, (0, DY))
# 門柱の内側（扉の枠と、開いた扉・中・敷居の雪）だけ
mask = Image.new('L', closed.size, 0)
ImageDraw.Draw(mask).rectangle([129, 250, 274, 355], fill=255)
mask = mask.filter(ImageFilter.GaussianBlur(1.2))
out = Image.composite(shifted, closed, mask)
out.save('public/assets/sprites/parts/a21f_factory_open.webp', 'WEBP', quality=90, method=6)
if len(sys.argv) > 2:
    bg = Image.new('RGBA', closed.size, (70, 90, 70, 255))
    a = bg.copy(); a.alpha_composite(closed)
    b = bg.copy(); b.alpha_composite(out)
    c = Image.new('RGB', (closed.width * 2 + 10, closed.height), 'white'); c.paste(a.convert('RGB'), (0, 0)); c.paste(b.convert('RGB'), (closed.width + 10, 0))
    c.resize((c.width * 2, c.height * 2)).save(sys.argv[2])
