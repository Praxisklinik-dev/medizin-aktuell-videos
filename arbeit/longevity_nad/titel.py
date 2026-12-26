from PIL import Image, ImageDraw, ImageFilter
import math
W,H=1920,1080
img=Image.new('RGB',(W,H))
d=ImageDraw.Draw(img)
for y in range(H):
    t=y/H
    d.line([(0,y),(W,y)],fill=(int(10+20*t),int(32+40*t),int(64+50*t)))
glow=Image.new('RGBA',(W,H),(0,0,0,0));g=ImageDraw.Draw(glow)
g.ellipse((300,180,1100,980),fill=(60,180,220,70));glow=glow.filter(ImageFilter.GaussianBlur(120))
img=Image.alpha_composite(img.convert('RGBA'),glow)
d=ImageDraw.Draw(img)
def poly(cx,cy,r,n,rot):
    return [(cx+r*math.cos(rot+2*math.pi*i/n),cy+r*math.sin(rot+2*math.pi*i/n)) for i in range(n)]
gold=(240,196,90,255); teal=(110,220,230,255); white=(235,245,250,255)
# molecule: hexagon ring (nicotinamide) - pentagon (ribose) - phosphate - pentagon - fused rings (adenine)
hexa=poly(420,560,95,6,math.pi/6); d.line(hexa+[hexa[0]],fill=teal,width=14,joint='curve')
pent=poly(640,480,80,5,-math.pi/2); d.line(pent+[pent[0]],fill=white,width=14,joint='curve')
d.line([hexa[0],pent[3]],fill=white,width=12)
ph=[(800,420),(900,420)]
d.line([pent[1],ph[0]],fill=white,width=12)
for p in ph: d.ellipse((p[0]-30,p[1]-30,p[0]+30,p[1]+30),fill=gold)
d.line([ph[0],ph[1]],fill=gold,width=12)
pent2=poly(1060,480,80,5,-math.pi/2); d.line(pent2+[pent2[0]],fill=white,width=14,joint='curve')
d.line([ph[1],pent2[4]],fill=white,width=12)
hex2=poly(1260,560,90,6,math.pi/6); d.line(hex2+[hex2[0]],fill=teal,width=14,joint='curve')
pen3=poly(1260+150,560-30,70,5,0); d.line(pen3+[pen3[0]],fill=teal,width=14,joint='curve')
d.line([pent2[1],hex2[3]],fill=white,width=12)
for pts in (hexa,pent,pent2,hex2,pen3):
    for p in pts: d.ellipse((p[0]-11,p[1]-11,p[0]+11,p[1]+11),fill=white)
# right side: two bars - tall glowing (NAD level) vs empty outline (benefit)
bx=1600
d.rounded_rectangle((bx,330,bx+90,880),radius=20,outline=(120,150,180,255),width=6)
d.rounded_rectangle((bx+8,420,bx+82,872),radius=16,fill=(110,220,230,230))
d.rounded_rectangle((bx+140,330,bx+230,880),radius=20,outline=(120,150,180,255),width=6)
d.rounded_rectangle((bx+148,820,bx+222,872),radius=12,fill=(240,196,90,230))
d.line([(bx-20,900),(bx+250,900)],fill=(150,175,200,255),width=5)
img=img.convert('RGB').resize((960,540),Image.LANCZOS)
img.save('titelbild-nmn-nr-nad.webp','WEBP',quality=82)
