# 緑の背景（グリーンバック）で届いた部品の絵から、緑を抜いて切り出す（2027-01-02。白い背景だと足もとの影や白い物が抜けにくいため）
# 使い方：python3 scripts/parts_cut_green.py 元の絵 出力 [長い辺(0=縮めない)] [左 上 右 下（元の絵の割合 0〜1。切り出す範囲）]
import sys
import numpy as np
from PIL import Image, ImageFilter
src, out = sys.argv[1], sys.argv[2]
longest = int(sys.argv[3]) if len(sys.argv) > 3 else 400
im = Image.open(src).convert('RGB')
if len(sys.argv) > 7:
    l, t, r, b = (float(v) for v in sys.argv[4:8])
    im = im.crop((round(l * im.width), round(t * im.height), round(r * im.width), round(b * im.height)))
a = np.asarray(im).astype(np.float32)
R, G, B = a[..., 0], a[..., 1], a[..., 2]
# 緑の強さ：緑が赤・青よりどれだけ多いか。強いほど背景
green = G - np.maximum(R, B)
alpha = np.clip(1 - (green - 40) / 80, 0, 1)
# 縁の緑のにじみを消す（緑を赤と青の大きい方までに抑える）
spill = (green > 0) & (alpha > 0)
a[..., 1] = np.where(spill, np.minimum(G, np.maximum(R, B) + 6), G)
A = Image.fromarray((alpha * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.5))
res = Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert('RGBA')
res.putalpha(A)
bbox = Image.fromarray((alpha > 0.1).astype(np.uint8) * 255).getbbox()
res = res.crop(bbox)
if longest:
    k = longest / max(res.size)
    if k < 1:
        res = res.resize((round(res.width * k), round(res.height * k)), Image.LANCZOS)
res.save(out, 'WEBP', quality=90)
print(res.size)
