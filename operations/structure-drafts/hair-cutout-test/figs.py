# -*- coding: utf-8 -*-
import sys,site; sys.path.append(site.getusersitepackages())
import glob,os
from PIL import Image,ImageDraw,ImageFont
P='/Users/nagaitakashi/Documents/GitHub/aicontent-note/operations/review-packs/'; O=P+'no112/'; os.makedirs(O,exist_ok=True)
fp=[p for p in glob.glob('/System/Library/Fonts/*W6.ttc')][0]
def f(n): return ImageFont.truetype(fp,n)
def cut(k,m,bg):
    im=Image.open(P+'hair-out/%s_%s.png'%(k,m)).convert('RGBA'); b=Image.new('RGBA',im.size,bg+(255,)); b.alpha_composite(im); return b.convert('RGB')
def src(k): return Image.open(P+'hair-photos/%s.jpg'%k).convert('RGB')
def crop(im,z,w,h):
    W,H=im.size; x,y,ww=z; a=int(W*x);b=int(H*y);c=int(W*ww); return im.crop((a,b,a+c,b+int(c*h/w))).resize((w,h),Image.LANCZOS)
def row(name,cells,z,h,g=12,H=54):
    n=len(cells); w=(1200-g*(n-1))//n; v=Image.new('RGB',(1200,H+h),'white'); d=ImageDraw.Draw(v)
    for i,(t,im) in enumerate(cells):
        x=i*(w+g); s=24
        while d.textlength(t,font=f(s))>w-4: s-=1
        d.text((x,14),t,font=f(s),fill=(25,25,25)); v.paste(crop(im,z if not isinstance(z,list) else z[i],w,h),(x,H))
    v.save(O+name,optimize=True); print(name,v.size,os.path.getsize(O+name)//1000,'KB')
K=(0,0,0); G=(225,225,225)
row('img_0112_01.png',[('A 無地の背景',src('A')),('B ごちゃごちゃした背景',src('B')),('C 髪と背景が近い色',src('C')),('D 画質が低い（Aを粗くした）',src('L'))],[(.12,0,.88),(.0,0,.667),(.2,0,.667),(.12,0,.88)],291)
S=[('「被写体を選択」だけ','1auto'),('＋「髪の毛を調整」','9hairbtn'),('＋「不要なカラーの除去」','10hairbtndecon')]
row('img_0112_02.png',[(t,cut('A',m,K)) for t,m in S],(.72,.27,.14),392)
row('img_0112_03.png',[(t,cut('C',m,G)) for t,m in S],(.52,.52,.20),392)
row('img_0112_04.png',[('元の写真',src('B'))]+[(t,cut('B',m,K)) for t,m in S],(.44,.02,.36),340)
row('img_0112_05.png',[('A を3つの操作で切り抜き',cut('A','10hairbtndecon',G)),('D を3つの操作で切り抜き',cut('L','10hairbtndecon',G))],(.62,.25,.26),480)
row('img_0112_06.png',[('Photoshop（「髪の毛を調整」まで）',cut('C','9hairbtn',G)),('BiRefNet（推奨の半分の大きさ）',cut('C','4brn',G))],(.52,.52,.20),480)
def gpt(k,bg):
    im=Image.open(P+'hair-gpt/%s.png'%k).convert('RGBA'); b=Image.new('RGBA',im.size,bg+(255,)); b.alpha_composite(im); return b.convert('RGB')
row('img_0112_07.png',[('元の写真',src('B')),('Photoshop（「被写体を選択」だけ）',cut('B','1auto',K)),('ChatGPT',gpt('B',K))],(.44,.02,.36),392)
row('img_0112_08.png',[('元の写真（画質が低い）',src('L')),('Photoshop（3つの操作）',cut('L','10hairbtndecon',G)),('ChatGPT',gpt('L',G))],(.62,.25,.26),392)
row('img_0112_09.png',[('元の写真',src('B')),('ChatGPT（「画像」で頼んだ）',gpt('B',K)),('ChatGPT（普通のチャットで頼んだ）',gpt('Bchat',K))],(.12,.25,.12),392)
row('img_0112_10.png',[('A：Photoshop',cut('A','10hairbtndecon',G)),('A：ChatGPT',gpt('A',G)),('C：Photoshop',cut('C','9hairbtn',G)),('C：ChatGPT',gpt('C',G))],[(.72,.27,.14)]*2+[(.52,.52,.20)]*2,291)
f=['img_0112_07.png','img_0112_08.png','img_0112_09.png','img_0112_10.png']; ims=[Image.open(O+x) for x in f]; v=Image.new('RGB',(1200,sum(i.height for i in ims)+40),'red'); y=0
for i in ims: v.paste(i,(0,y)); y+=i.height+12
v.save(O+'_all.png')
