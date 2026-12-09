"""新しい2-1 の煙突の張り紙（part.a21p_note）を描く。2026-12-09（開発者：氷をとかす順番が簡単すぎる）で、ボイラーの火入れの手がかりの張り紙を置くため"""
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
W, H = 72, 92
rng = np.random.default_rng(7)
im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(im)
# 少し傾いた、日に焼けた紙
paper = [(6, 8), (W - 5, 5), (W - 7, H - 6), (8, H - 4)]
d.polygon([(x + 2, y + 2) for x, y in paper], fill=(0, 0, 0, 90))
d.polygon(paper, fill=(226, 212, 176, 255))
# 墨の字（読めない程度の線）
for i in range(5):
    y = 22 + i * 12
    x = 14
    while x < W - 16:
        w = int(rng.integers(3, 8))
        d.line([(x, y + rng.integers(-1, 2)), (x + w, y + rng.integers(-1, 2))], fill=(40, 32, 28, 230), width=2)
        x += w + int(rng.integers(2, 5))
d.line([(16, 12), (W - 18, 11)], fill=(150, 40, 30, 230), width=3)  # 朱の見出し
# 画びょう
d.ellipse([W / 2 - 4, 3, W / 2 + 4, 11], fill=(170, 160, 150, 255), outline=(60, 50, 45, 255))
# しみと、上の縁に少し雪
a = np.asarray(im).astype(float)
noise = rng.normal(0, 7, a.shape[:2])
a[..., :3] = np.clip(a[..., :3] + noise[..., None], 0, 255)
im = Image.fromarray(a.astype('uint8'))
d = ImageDraw.Draw(im)
d.polygon([(6, 8), (W - 5, 5), (W - 5, 9), (6, 12)], fill=(245, 248, 255, 255))
im = im.filter(ImageFilter.SMOOTH)
im.save('public/assets/sprites/parts/a21p_note.webp', quality=92)
