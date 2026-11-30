# 2026-12-01 段階315：銭湯・ボイラー・薪・倉庫・入口の柱・石段の柵（parts_a12_back_props.png）を、1つずつ枠を決めて切り出す
# （マス目で割ると、となりの物の端が入り込んだ）。使い方：python3 scripts/a12_back_props_cut.py 一覧の絵.png
import sys
import numpy as np
from PIL import Image
sys.path.insert(0, 'scripts')
import props_cut

B = {
    'sento': (12, 8, 560, 512), 'boiler': (672, 162, 990, 508), 'firewood': (1090, 190, 1475, 518),
    'warehouse': (16, 626, 556, 975), 'pillar': (735, 570, 866, 978), 'barrier': (1060, 812, 1505, 985),
}
src = Image.open(sys.argv[1]).convert('RGB')
for n, box in B.items():
    rgb = np.asarray(src.crop(box)).astype(np.float32)
    a = props_cut.alpha_cut(rgb, soft_shadow=True, rows=1, cols=1)
    ys, xs = np.nonzero(a[..., 3] > 24)
    im = Image.fromarray(a[ys.min():ys.max() + 1, xs.min():xs.max() + 1], 'RGBA')
    k = 448 / max(im.size)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    im.save(f'public/assets/sprites/parts/a12x_{n}.webp', 'WEBP', quality=90, method=6)
    print(n, im.size)
