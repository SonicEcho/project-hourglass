# 2026-12-01 段階319：地面に貼る物（parts_a12_decals.png。3行3列）を切り出す。
# 地面ごと描かれた絵で、縁が白へ溶けているので、白からの離れ具合で透明にする（props_cut の足もとの影の扱いを使うと、地面の下半分が暗くなった）。
# 使い方：python3 scripts/a12_decals_cut.py 一覧の絵.png
import sys
import numpy as np
from PIL import Image
from scipy import ndimage

# 地面の色を抜く物：（抜く近さ, なめらかさ, 縁を削る幅）
GROUNDLESS = {'wet': (14, 30, 28), 'chalk': (22, 30, 24), 'litter': (22, 30, 22), 'cracks': (16, 30, 28), 'tires': (12, 26, 28), 'weeds': (22, 30, 6)}
NAMES = ['puddle', 'manhole', 'wet', 'chalk', 'litter', 'gutter', 'cracks', 'tires', 'weeds']
src = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32)
H, W = src.shape[:2]
for i, n in enumerate(NAMES):
    r, c = divmod(i, 3)
    cell = src[r * H // 3:(r + 1) * H // 3, c * W // 3:(c + 1) * W // 3]
    # 白からの離れ具合（いちばん暗い色の値）。離れているほど不透明。縁はなめらかに
    a = np.clip((255 - cell.min(axis=2) - 8) / 70, 0, 1)
    rgb = np.where(a[..., None] > 0.01, (cell - (1 - a[..., None]) * 255) / np.maximum(a[..., None], 0.01), 0)
    # 地面ごと描かれた物（落書き・打ち水・落ち葉・ひび割れ・タイヤの跡・かべぎわの草）は、地面の色（いちばん多い色）を抜いて、
    # 線・汚れ・草・物だけを残す（灰色の地面のかたまりが、まわりの地面から浮いて見えた。2026-12-01）
    if n in GROUNDLESS:
        near, soft, shrink = GROUNDLESS[n]
        # 地面のかたまりの形（白い所の外）を、縁の明るい輪の分だけ内側へ削り、ぼかす
        region = ndimage.binary_fill_holes(a > 0.3)
        region = ndimage.binary_erosion(region, iterations=shrink)
        region = ndimage.gaussian_filter(region.astype(np.float32), 4)
        base = np.median(cell[region > 0.9], axis=0)
        dist = np.sqrt(((cell - base) ** 2).sum(axis=2))
        keep = ndimage.gaussian_filter(np.clip((dist - near) / soft, 0, 1), 1.0)
        a = region * keep
        rgb = cell
    # 離れた小さなかけら（となりのマスからはみ出した物）は消す
    lab, k = ndimage.label(ndimage.binary_dilation(a > 0.1, iterations=3))
    if k > 1 and n not in GROUNDLESS:
        sz = ndimage.sum(a > 0.1, lab, range(k + 1))
        keep = sz >= sz.max() * 0.05
        keep[0] = False
        a = np.where(keep[lab], a, 0)
    out = np.dstack([np.clip(rgb, 0, 255), a * 255]).astype(np.uint8)
    ys, xs = np.nonzero(out[..., 3] > 16)
    im = Image.fromarray(out[ys.min():ys.max() + 1, xs.min():xs.max() + 1], 'RGBA')
    k = 320 / max(im.size)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    im.save(f'public/assets/sprites/parts/a12d_{n}.webp', 'WEBP', quality=90, method=6)
    print(n, im.size)
