# 段階336d（docs/milestones/M3_explore_feel.md の 19-3）：お化け屋敷の教室の「奥へ向かう暗幕の壁」の絵を、届いた短い暗幕の絵から組み立てる。
# 見下ろしの角度では、奥へ並ぶ机は「天板が奥へ続く細い帯」と「手前の端の暗幕の面」だけが見える（届いた縦向きの絵は机を上へ積み上げた形で、角度が合わなかった）。
# 机1つの天板を切り出し、1マスに2つずつ奥へ並べ、いちばん手前の机の正面（暗幕）を下に付ける。
# 使い方：python3 scripts/a22_curtain_col.py → public/assets/sprites/parts/a22h_curtain_col<奥行き>.webp（奥行き1〜4マス）
from PIL import Image

SRC = 'public/assets/sprites/parts/a22h_curtain_short.webp'
im = Image.open(SRC).convert('RGBA')
W, H = im.size
desk = W // 3
# 真ん中の机（左右の机と重ならない所）
x0, x1 = desk + 4, 2 * desk - 4
TOP = 40  # 天板（縁の金具まで）の下の端
top = im.crop((x0, 0, x1, TOP))
front = im.crop((x0, TOP - 6, x1, H))
cw = x1 - x0
# 1マス＝机の幅÷0.55（横の壁は机1つが約0.52マス）。天板は1マスに2つ
cell = round(cw / 0.55)
tile_h = cell // 2
tile = top.resize((cw, tile_h), Image.LANCZOS)
for d in range(1, 5):
    tops_h = d * cell
    out = Image.new('RGBA', (cw, tops_h + front.height), (0, 0, 0, 0))
    for k in range(d * 2):
        out.alpha_composite(tile, (0, k * tile_h))
    out.alpha_composite(front, (0, tops_h - 6))
    out.save(f'public/assets/sprites/parts/a22h_curtain_col{d}.webp', 'WEBP', quality=90)
    print(d, out.size, 'cell', cell)
