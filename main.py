# Useless alarm clock vs impossibly sleepy orange cat; no text in image.
import os
from PIL import Image, ImageDraw

W = 1024
img = Image.new("RGB", (W, W), (24, 28, 64))
d = ImageDraw.Draw(img)
# stars + moon
for x, y, r in [(90,90,6),(220,60,4),(820,80,5),(930,170,4),(700,50,4),(140,220,4)]:
    d.ellipse([x-r,y-r,x+r,y+r], fill=(255,240,180))
d.ellipse([830,60,950,180], fill=(250,230,160))
d.ellipse([870,45,970,165], fill=(24,28,64))
# bed
d.rounded_rectangle([70,640,960,880], 40, fill=(90,60,140))
d.rounded_rectangle([70,600,960,700], 40, fill=(240,235,220))
d.rounded_rectangle([90,560,430,680], 50, fill=(255,250,240))
# blanket
d.rounded_rectangle([330,660,960,880], 40, fill=(60,140,180))
for x in range(380, 940, 90):
    d.line([x,680,x-40,860], fill=(50,120,160), width=10)
# orange cat sleeping on pillow, head + ear + closed eye + stripes
d.polygon([(180,470),(215,360),(285,445)], fill=(245,145,40))
d.polygon([(330,445),(400,360),(425,480)], fill=(245,145,40))
d.polygon([(205,450),(222,395),(262,440)], fill=(250,190,170))
d.polygon([(355,440),(392,395),(405,455)], fill=(250,190,170))
d.ellipse([150,420,470,700], fill=(250,160,55))
d.ellipse([215,540,405,680], fill=(255,220,180))
for x in (240,300,360):
    d.arc([x,430,x+45,500], 200, 340, fill=(215,110,25), width=12)
d.arc([205,520,285,575], 20, 160, fill=(90,50,20), width=10)   # closed eye
d.arc([335,520,415,575], 20, 160, fill=(90,50,20), width=10)   # closed eye
d.polygon([(295,590),(325,590),(310,610)], fill=(230,110,130))
d.arc([275,600,310,635], 0, 140, fill=(90,50,20), width=7)
d.arc([310,600,345,635], 40, 180, fill=(90,50,20), width=7)
for i,dy in enumerate((0,28,56)):
    d.line([150,585+dy,225,600+dy//2], fill=(255,255,255), width=5)
    d.line([470,585+dy,395,600+dy//2], fill=(255,255,255), width=5)
# paw draped over blanket
d.ellipse([430,660,580,740], fill=(250,160,55))
for x in (470,510,550):
    d.line([x,690,x,725], fill=(215,110,25), width=8)
# Zzz
for (x,y,s) in [(500,360,44),(565,290,60),(645,200,80)]:
    d.line([x,y,x+s,y], fill=(190,215,255), width=13)
    d.line([x+s,y,x,y+s], fill=(190,215,255), width=13)
    d.line([x,y+s,x+s,y+s], fill=(190,215,255), width=13)
# exhausted alarm clock at right, bells drooping, ringing lines
cx, cy, r = 800, 520, 130
for ang in range(0,360,45):
    import math
    x1=cx+int((r+18)*math.cos(math.radians(ang))); y1=cy+int((r+18)*math.sin(math.radians(ang)))
    x2=cx+int((r+48)*math.cos(math.radians(ang))); y2=cy+int((r+48)*math.sin(math.radians(ang)))
    d.line([x1,y1,x2,y2], fill=(255,210,90), width=12)
d.ellipse([cx-r-28,cy-r-70,cx-30,cy-r+15], fill=(235,80,80))  # droopy bell L
d.ellipse([cx+30,cy-r-70,cx+r+28,cy-r+15], fill=(235,80,80))  # droopy bell R
d.ellipse([cx-r,cy-r,cx+r,cy+r], fill=(255,250,235), outline=(235,80,80), width=22)
for ang in range(0,360,30):
    import math
    x1=cx+int((r-38)*math.cos(math.radians(ang))); y1=cy+int((r-38)*math.sin(math.radians(ang)))
    x2=cx+int((r-22)*math.cos(math.radians(ang))); y2=cy+int((r-22)*math.sin(math.radians(ang)))
    d.line([x1,y1,x2,y2], fill=(60,60,80), width=8)
d.line([cx,cy,cx,cy-78], fill=(60,60,80), width=14)      # minute hand up
d.line([cx,cy,cx+58,cy+30], fill=(60,60,80), width=14)   # hour hand
d.ellipse([cx-14,cy-14,cx+14,cy+14], fill=(235,80,80))
# tired clock eyes (half-mast) + wavy mouth
d.arc([cx-72,cy-58,cx-22,cy-22], 180, 360, fill=(60,60,80), width=9)
d.arc([cx+22,cy-58,cx+72,cy-22], 180, 360, fill=(60,60,80), width=9)
d.line([cx-70,cy-52,cx-24,cy-52], fill=(60,60,80), width=8)
d.line([cx+24,cy-52,cx+70,cy-52], fill=(60,60,80), width=8)
pts=[(cx-42+i*14, cy+62+(10 if i%2 else -10)) for i in range(7)]
d.line(pts, fill=(60,60,80), width=8)
# clock legs slumped
d.line([cx-70,cy+r-5,cx-105,cy+r+70], fill=(235,80,80), width=20)
d.line([cx+70,cy+r-5,cx+105,cy+r+70], fill=(235,80,80), width=20)

os.makedirs("/output", exist_ok=True)
img.save("/output/entry.png")
print("wrote /output/entry.png", img.size)
