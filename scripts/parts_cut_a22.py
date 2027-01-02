# 段階336c（docs/milestones/M3_explore_feel.md の 19-3）：部品の白い背景と、絵の外側からつながる地面の影（白〜薄い灰色）を抜く。輪郭で囲まれた内側の明るい色は残す
# 使い方：python3 cutfinal.py 元のマス 出力 [長い辺(0=縮めない)] [--net 上から何割までを金網として抜く]
import sys
import numpy as np
from PIL import Image
from scipy import ndimage
src, out = sys.argv[1], sys.argv[2]
longest = int(sys.argv[3]) if len(sys.argv) > 3 else 400
net = float(sys.argv[sys.argv.index('--net') + 1]) if '--net' in sys.argv else 0
rgb = np.asarray(Image.open(src).convert('RGB')).astype(np.int16)
mx, mn = rgb.max(axis=2), rgb.min(axis=2)
sat = mx - mn
# 背景と影：明るく、色みのない所（影は灰色〜うすい茶色の灰色）
bgish = (mn >= 150) & (sat < 22)
# 絵の下のほう（足もと）は、うすい茶色がかった影も背景として扱う
foot = np.zeros_like(bgish)
foot[int(mn.shape[0] * 0.55):] = True
bgish |= foot & (mn >= 135) & (sat < 34)
lab, n = ndimage.label(bgish)
edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
outside = np.isin(lab, list(edge))
# 物の輪郭ぎわ1〜2点のにじみも、外とつながる明るい所なら抜く
soft = ndimage.binary_dilation(outside, iterations=2) & (mn >= 120) & (sat < 30)
alpha = np.full(mn.shape, 255, np.uint8)
alpha[outside | soft] = 0
if net > 0:
    # 金網：上から net の割合までの、物の範囲の中の明るい所（網の目）は、外とつながっていなくても抜く
    h = mn.shape[0]
    rows = np.nonzero((alpha > 0).sum(axis=1) > 3)[0]
    top = rows.min()
    band = np.zeros_like(bgish)
    band[top:top + int((rows.max() - top) * net)] = True
    hole = band & (mn >= 182) & (sat < 30)
    alpha[hole] = 0
    # 網の線（少し暗い灰色）は半分透かす
    wire = band & (mn >= 120) & (mn < 182) & (sat < 30) & (alpha > 0)
    alpha[wire] = 150
# すき間に閉じこめられた紙の白（ベンチの板の間など）
if '--gaps' in sys.argv:
    white = ndimage.binary_opening((mn >= 244) & (sat < 10), iterations=2)
    alpha[white] = 0
# --floor：脚の間から見える床（いすの下など、絵の下半分の明るい所）も抜く
if '--floor' in sys.argv:
    fl = np.zeros_like(bgish)
    fl[int(mn.shape[0] * 0.5):] = True
    alpha[fl & (mn >= 185) & (sat < 40)] = 0
# 小さな島（抜け残りのごみ）を消す
lab2, n2 = ndimage.label(alpha > 0)
if n2 > 1:
    sz = ndimage.sum(np.ones_like(lab2), lab2, range(1, n2 + 1))
    keep = np.isin(lab2, np.nonzero(sz >= max(40, sz.max() * 0.002))[0] + 1)
    alpha[~keep] = 0
# 縁を少しやわらかく
a = Image.fromarray(alpha).filter(__import__('PIL.ImageFilter', fromlist=['x']).GaussianBlur(0.6))
im = Image.fromarray(rgb.astype(np.uint8)).convert('RGBA')
im.putalpha(a)
bbox = Image.fromarray(alpha).getbbox()
im = im.crop(bbox)
if longest:
    k = longest / max(im.size)
    if k < 1:
        im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
im.save(out, 'WEBP', quality=90)
print(im.size)
