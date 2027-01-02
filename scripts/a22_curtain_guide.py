# 段階336e：縦の暗幕の壁を頼む時の「形の手本の図」。見下ろしの角度で、横の壁（左）と、奥へ続く縦の壁（右）の見え方を描く
# 使い方：python3 scripts/a22_curtain_guide.py → docs/sketches/a22_v1/curtain_col_guide.png
from PIL import Image, ImageDraw

C = 90  # 1マス
W, H = C * 12, C * 8
im = Image.new('RGB', (W, H), (255, 255, 255))
d = ImageDraw.Draw(im)
for x in range(0, W + 1, C):
    d.line([x, 0, x, H], fill=(228, 228, 228), width=2)
for y in range(0, H + 1, C):
    d.line([0, y, W, y], fill=(228, 228, 228), width=2)
WOOD, WOOD2, CUR, CUR2, LEG = (196, 150, 104), (140, 100, 64), (40, 38, 52), (75, 70, 95), (160, 160, 172)
fh, th, dw = int(C * 1.3), int(C * 0.35), int(C * 0.5)
# 左：横の壁（机6つ・3マス）。正面の暗幕が見え、その上に天板の帯
fx0, fy = C * 1, C * 7
for k in range(6):
    x0 = fx0 + k * dw
    d.rectangle([x0 + 2, fy - fh - th, x0 + dw - 2, fy - fh], fill=WOOD, outline=WOOD2, width=3)
d.rectangle([fx0, fy - fh, fx0 + C * 3, fy - 8], fill=CUR, outline=CUR2, width=3)
for k in range(7):
    d.line([fx0 + k * dw, fy - fh, fx0 + k * dw, fy - 8], fill=CUR2, width=2)
d.rectangle([fx0, fy - 8, fx0 + C * 3, fy], fill=LEG)
# 右：縦の壁（机8つ・奥へ4マス）。天板が1列に奥（上）へ続く細い帯。正面の暗幕は手前の端の1つだけ。左右のふちに細い暗幕のへり
vx0, vw, vy = int(C * 7.22), int(C * 0.56), C * 7
d.rectangle([vx0 - 5, vy - fh - C * 4, vx0 + vw + 5, vy - fh], fill=CUR)
for k in range(8):
    y1 = vy - fh - k * dw
    d.rectangle([vx0, y1 - dw + 2, vx0 + vw, y1 - 2], fill=WOOD, outline=WOOD2, width=3)
d.rectangle([vx0 - 5, vy - fh, vx0 + vw + 5, vy - 8], fill=CUR, outline=CUR2, width=3)
d.rectangle([vx0 - 5, vy - 8, vx0 + vw + 5, vy], fill=LEG)
im.save('docs/sketches/a22_v1/curtain_col_guide.png')
