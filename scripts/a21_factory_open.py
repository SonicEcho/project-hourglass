"""新しい2-1 の工場の正面の、扉が開いた絵（part.a21f_factory_open）を、扉の閉じた絵（part.a21f_factory）から作る。
2026-12-09（開発者：室内に入るドアが開いていない時と開いている時の差が分からない）。使い方：python3 scripts/a21_factory_open.py [見本の書き出し先.png]"""
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
import numpy as np, sys
src = Image.open('public/assets/sprites/parts/a21f_factory.webp').convert('RGBA')
out = src.copy()
# 扉の枠の内側（扉2枚）
x0, y0, x1, y1 = 129, 256, 274, 349
W, H = x1 - x0, y1 - y0
# 中：暗い工場の中に、奥の電灯のあたたかい明かり
yy, xx = np.mgrid[0:H, 0:W].astype(float)
base = np.stack([28 + 22 * yy / H, 22 + 16 * yy / H, 20 + 10 * yy / H], -1)
glow = np.exp(-(((xx - W * 0.5) / (W * 0.32)) ** 2 + ((yy - H * 0.42) / (H * 0.45)) ** 2))
base += glow[..., None] * np.array([150, 105, 55])
# 床（入口から差しこむ雪あかり）
floor = np.clip((yy - H * 0.78) / (H * 0.22), 0, 1)
base += floor[..., None] * np.array([40, 42, 48])
inner = Image.fromarray(np.clip(base, 0, 255).astype('uint8')).convert('RGBA')
d = ImageDraw.Draw(inner)
# 奥に吊るした電灯と、機械の影
d.line([(W * 0.5, 0), (W * 0.5, H * 0.18)], fill=(20, 16, 14, 255), width=1)
d.ellipse([W * 0.5 - 6, H * 0.18, W * 0.5 + 6, H * 0.18 + 6], fill=(255, 226, 160, 255))
d.rectangle([W * 0.16, H * 0.55, W * 0.36, H * 0.8], fill=(34, 28, 26, 255))
d.rectangle([W * 0.66, H * 0.5, W * 0.84, H * 0.8], fill=(34, 28, 26, 255))
inner = inner.filter(ImageFilter.GaussianBlur(0.6))
out.paste(inner, (x0, y0))
# 開いた扉：左右の扉を、外へ開いて横から見えるように細くして両わきへ
mid = (x0 + x1) // 2
for (a, b, at) in [(x0, mid, x0), (mid, x1, x1 - 20)]:
    leaf = src.crop((a, y0 - 2, b, y1 + 1)).resize((20, H + 3))
    leaf = ImageEnhance.Brightness(leaf).enhance(0.72)
    out.paste(leaf, (at, y0 - 2), leaf)
out.save('public/assets/sprites/parts/a21f_factory_open.webp', quality=92)
if len(sys.argv) > 1:
    bg = Image.new('RGBA', src.size, (90, 90, 90, 255))
    a = bg.copy(); a.paste(src, (0, 0), src)
    b = bg.copy(); b.paste(out, (0, 0), out)
    c = Image.new('RGB', (src.width * 2 + 10, src.height), 'white'); c.paste(a.convert('RGB'), (0, 0)); c.paste(b.convert('RGB'), (src.width + 10, 0)); c.save(sys.argv[1])
