# 2026-12-01 使わなくなった：石段は描き直してもらった絵（ground_a12h_middle5.png）の石段の所を貼る形にした（継ぎ足すと継ぎ接ぎに見えた）。経緯のために残す
# 2026-12-01 新しい1-2 の中ほどの地面：直してもらった絵（ground_a12h_middle2.png）の石段を、台形から長方形に引き伸ばし、縮めて縦に継ぎ足し、入口の地面に貼る（開発者：石段の高さが縮尺に合っていない）。
# 使い方：python3 scripts/a12_middle_steps.py 絵のあるフォルダ 幅 高さ 出力名（中ほどは 270 125）。フォルダの art/ に ground_a12h_gate2.png と ground_a12h_middle2_rejected.png
import sys
from PIL import Image, ImageDraw, ImageFilter
SP=sys.argv[1]; W1=int(sys.argv[2]); H1=int(sys.argv[3]); out=sys.argv[4]
a=Image.open(f'{SP}/art/ground_a12h_gate2.png').convert('RGBA'); b=Image.open(f'{SP}/art/ground_a12h_middle2_rejected.png').convert('RGB')
# 台形（左上・左下・右下・右上）を長方形に引き伸ばす
quad=(568,0, 552,250, 880,250, 858,0)
tile=b.transform((W1,H1),Image.QUAD,quad,Image.BICUBIC).convert('RGBA')
cx=716
layer=Image.new('RGBA',a.size,(0,0,0,0))
y=250-H1
while y>-H1:
    layer.alpha_composite(tile,(round(cx-W1/2),y)); y-=H1
m=Image.new('L',a.size,0); d=ImageDraw.Draw(m); d.rectangle([round(cx-W1/2),0,round(cx+W1/2)-1,251],fill=255)
m=m.filter(ImageFilter.GaussianBlur(2)); layer.putalpha(Image.composite(m,Image.new('L',a.size,0),layer.getchannel('A')))
a.alpha_composite(layer); a=a.convert('RGB'); a.save(f'{SP}/art/{out}.png')
print(W1/52.25,H1/52.25)
