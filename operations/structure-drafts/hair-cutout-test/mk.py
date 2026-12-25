# -*- coding: utf-8 -*-
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
random.seed(7); np.random.seed(7)
S=2; W,H=1400*S,1700*S
fg=Image.new('RGBA',(W,H),(60,38,28,0)); d=ImageDraw.Draw(fg)
cx,cy=W//2,int(H*.40); R=int(W*.17)
def strand(x,y,ang,L,curl,w,col):
    pts=[]; n=26
    for i in range(n+1):
        t=i/n
        pts.append((x,y)); a=ang+curl*math.sin(t*3.1)+.25*t*t*math.cos(ang)
        x+=math.cos(a)*L/n; y+=math.sin(a)*L/n
        ang+= (math.pi/2-ang)*.035
    for i in range(n):
        ww=max(1,int(round(w*(1-.75*i/n)))); d.line([pts[i],pts[i+1]],fill=col,width=ww)
def hc():
    k=random.uniform(.6,1.5); return (int(62*k),int(40*k),int(29*k),255)
# 後ろ髪
d.ellipse((cx-R*1.28,cy-R*1.5,cx+R*1.28,cy+R*1.35),fill=(48,30,22,255))
for _ in range(2600):
    a=random.uniform(math.pi*.98,math.pi*2.02); x=cx+math.cos(a)*R*1.15; y=cy-R*.1+math.sin(a)*R*1.3
    out=0.25 if math.cos(a)>0 else -0.25
    strand(x,y,math.pi/2-out*random.uniform(.2,2.6),R*random.uniform(1.6,3.1),random.uniform(-.5,.5),random.choice([2,3,3,4]),hc())
# 首・肩・顔
skin=(232,190,164,255)
d.rounded_rectangle((cx-R*.36,cy+R*.7,cx+R*.36,cy+R*2),R//5,fill=(214,168,142,255))
d.rounded_rectangle((cx-R*1.95,cy+R*1.75,cx+R*1.95,H+400),int(R*.8),fill=(64,98,130,255))
d.ellipse((cx-R*.88,cy-R*1.05,cx+R*.88,cy+R*1.22),fill=skin)
for s in (-1,1):
    ex=cx+s*R*.36; d.ellipse((ex-R*.13,cy-R*.02,ex+R*.13,cy+R*.12),fill=(250,250,250,255)); d.ellipse((ex-R*.065,cy-R*.02,ex+R*.065,cy+R*.115),fill=(50,34,28,255))
    d.line((ex-R*.18,cy-R*.2,ex+R*.18,cy-R*.22),fill=(60,40,30,255),width=R//22)
d.arc((cx-R*.12,cy+R*.2,cx+R*.12,cy+R*.45),20,160,fill=(196,146,122,255),width=R//30)
d.ellipse((cx-R*.24,cy+R*.68,cx+R*.24,cy+R*.84),fill=(196,92,92,255))
# 前髪・手前の毛・浮き毛
for _ in range(1300):
    x=cx+random.uniform(-1,1)*R*.95; y=cy-R*random.uniform(1.0,1.42)
    s=1 if x>cx else -1
    strand(x,y,math.pi/2-s*random.uniform(.25,1.0),R*random.uniform(.5,.95),random.uniform(-.2,.2),random.choice([2,3,4]),hc())
for _ in range(420):
    a=random.uniform(math.pi*.9,math.pi*2.1); x=cx+math.cos(a)*R*1.15; y=cy-R*.15+math.sin(a)*R*1.3
    strand(x,y,a+random.uniform(-.7,.7),R*random.uniform(.3,1.5),random.uniform(-1.3,1.3),random.choice([1,2,2]),hc())
fg=fg.filter(ImageFilter.GaussianBlur(.6)).resize((W//S,H//S),Image.LANCZOS)
alpha=fg.split()[3]; alpha.save('truth.png')
w,h=fg.size
def comp(bg,name):
    im=bg.convert('RGBA'); im.alpha_composite(fg); a=np.asarray(im.convert('RGB')).astype(float)
    a+=np.random.normal(0,2.2,a.shape); Image.fromarray(a.clip(0,255).astype('uint8')).save(name,quality=95)
comp(Image.new('RGB',(w,h),(222,226,228)),'plain.jpg')
bg=Image.new('RGB',(w,h),(120,140,110)); b=ImageDraw.Draw(bg)
for _ in range(260):
    x,y,r=random.randint(0,w),random.randint(0,h),random.randint(20,150)
    b.ellipse((x-r,y-r,x+r,y+r),fill=random.choice([(70,95,60),(150,165,120),(96,70,52),(205,205,180),(60,48,40),(128,150,170)]))
comp(bg.filter(ImageFilter.GaussianBlur(9)),'busy.jpg')
v=Image.new('RGB',(w*3,h)); v.paste(Image.open('plain.jpg'),(0,0)); v.paste(Image.open('busy.jpg'),(w,0)); v.paste(alpha.convert('RGB'),(w*2,0)); v.resize((1500,int(1500*h/(w*3)))).save('v.png')
