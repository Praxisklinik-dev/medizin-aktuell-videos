from PIL import Image, ImageDraw, ImageFilter
import math,sys
def poly(cx,cy,r,n,rot): return [(cx+r*math.cos(rot+2*math.pi*i/n),cy+r*math.sin(rot+2*math.pi*i/n)) for i in range(n)]
def base(W,H,gx,gy):
    img=Image.new('RGB',(W,H)); d=ImageDraw.Draw(img)
    for y in range(H):
        t=y/H; d.line([(0,y),(W,y)],fill=(int(10+20*t),int(32+40*t),int(64+50*t)))
    glow=Image.new('RGBA',(W,H),(0,0,0,0)); g=ImageDraw.Draw(glow)
    g.ellipse((gx-450,gy-450,gx+450,gy+450),fill=(60,180,220,80)); glow=glow.filter(ImageFilter.GaussianBlur(140))
    return Image.alpha_composite(img.convert('RGBA'),glow)
gold=(240,196,90,255); teal=(110,220,230,255); white=(235,245,250,255)
def molecule(d,ox,oy,s):
    P=lambda x,y:(ox+x*s,oy+y*s)
    hexa=poly(*P(0,80),95*s,6,math.pi/6); pent=poly(*P(220,0),80*s,5,-math.pi/2)
    ph=[P(380,-60),P(480,-60)]; pent2=poly(*P(640,0),80*s,5,-math.pi/2)
    hex2=poly(*P(840,80),90*s,6,math.pi/6); pen3=poly(*P(990,50),70*s,5,0)
    w=int(14*s)
    for pts,c in ((hexa,teal),(pent,white),(pent2,white),(hex2,teal),(pen3,teal)): d.line(pts+[pts[0]],fill=c,width=w,joint='curve')
    d.line([hexa[0],pent[3]],fill=white,width=w-2); d.line([pent[1],ph[0]],fill=white,width=w-2)
    d.line([ph[0],ph[1]],fill=gold,width=w-2); d.line([ph[1],pent2[4]],fill=white,width=w-2); d.line([pent2[1],hex2[3]],fill=white,width=w-2)
    for p in ph: r=30*s; d.ellipse((p[0]-r,p[1]-r,p[0]+r,p[1]+r),fill=gold)
    for pts in (hexa,pent,pent2,hex2,pen3):
        for p in pts: r=11*s; d.ellipse((p[0]-r,p[1]-r,p[0]+r,p[1]+r),fill=white)
W,H=1080,1920
img=base(W,H,540,640); d=ImageDraw.Draw(img); molecule(d,105,600,0.8)
img.convert('RGB').save('assets/longevity_nad_grafik/01.jpg',quality=90)
img=base(W,H,540,700); d=ImageDraw.Draw(img)
bx=330
d.rounded_rectangle((bx,380,bx+160,1180),radius=30,outline=(120,150,180,255),width=8)
d.rounded_rectangle((bx+12,500,bx+148,1168),radius=24,fill=(110,220,230,235))
d.rounded_rectangle((bx+260,380,bx+420,1180),radius=30,outline=(120,150,180,255),width=8)
d.rounded_rectangle((bx+272,1090,bx+408,1168),radius=18,fill=(240,196,90,235))
d.line([(bx-40,1210),(bx+460,1210)],fill=(150,175,200,255),width=6)
img.convert('RGB').save('assets/longevity_nad_grafik/02.jpg',quality=90)
