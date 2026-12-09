"""新しい2-1 の、とけた水たまりの絵（part.a21h_melt）を、銭湯の裏の地面の絵から作る。使い方：python3 scripts/a21_melt.py 見本の絵の書き出し先.png"""
from PIL import Image, ImageFilter, ImageDraw
import numpy as np, sys
im = Image.open('public/assets/maps/a21_bath_ground.webp').convert('RGB')
x0, y0, x1, y1 = 418, 206, 536, 522
crop = im.crop((x0, y0, x1, y1))
W, H = crop.size
# 形：氷の帯を少し大きく覆う、縁のゆらいだ角丸の四角
m = Image.new('L', (W, H), 0)
d = ImageDraw.Draw(m)
rng = np.random.default_rng(3)
pts = []
cx, cy, rx, ry = W / 2, H / 2, W / 2 - 14, H / 2 - 14
for i in range(120):
    t = 2 * np.pi * i / 120
    c, s = np.cos(t), np.sin(t)
    k = 4.0
    px = np.sign(c) * abs(c) ** (2 / k); py = np.sign(s) * abs(s) ** (2 / k)
    wob = 1 + 0.06 * np.sin(t * 9 + 1) + 0.04 * np.sin(t * 17 + 2) + 0.03 * np.sin(t * 29)
    pts.append((cx + rx * px * wob, cy + ry * py * wob))
d.polygon(pts, fill=255)
m = m.filter(ImageFilter.GaussianBlur(5))
# 色：近くのむき出しの土の絵を敷きつめ、濡れて少し暗く・空を映して少し青く
src = im.crop((330, 162, 420, 222))
tile = Image.new('RGB', (W, H))
for j in range(0, H, 60):
    for i in range(0, W, 90):
        piece = src if (j // 60) % 2 == 0 else src.transpose(Image.FLIP_LEFT_RIGHT)
        tile.paste(piece, (i, j))
tile = tile.filter(ImageFilter.GaussianBlur(0.8))
col = np.asarray(tile).astype(float) * 1.08 + np.array([6, 10, 18], float)
yy = np.linspace(0, 1, H)[:, None, None]; xx = np.linspace(0, 1, W)[None, :, None]
# 水の照り返し（ゆるい縦の筋）
col += 22 * np.exp(-((xx - 0.38) ** 2) / 0.006) * (0.6 + 0.4 * np.sin(yy * 18)) * np.array([0.8, 0.9, 1.0])
out = Image.fromarray(np.clip(col, 0, 255).astype('uint8')).convert('RGBA'); out.putalpha(m)
out.save('public/assets/sprites/parts/a21h_melt.webp', quality=90)
print('cells', x0 / 32, y0 / 32, 'w', W / 32, 'h', H / 32)
prev = im.copy(); prev.paste(out, (x0, y0), out)
prev.crop((320, 160, 640, 544)).resize((640, 768)).save(sys.argv[1])
