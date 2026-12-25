# -*- coding: utf-8 -*-
# view.py 記号... ：元の写真と3通りの切り抜きを黒（Cは明るい灰色も）に置いて並べる
import sys,site; sys.path.append(site.getusersitepackages())
import glob,os
from PIL import Image,ImageDraw,ImageFont
P='/Users/nagaitakashi/Documents/GitHub/aicontent-note/operations/review-packs/'
S='/private/tmp/claude-501/s/868903438020/scratchpad/hair/'
fp=[p for p in glob.glob('/System/Library/Fonts/*W6.ttc')][0]
F=ImageFont.truetype(fp,24)
# 拡大する場所（幅・高さに対する割合：左,上,幅。正方形に切る）
Z={'A':(.66,.04,.24),'B':(.56,.02,.24),'C':(.52,.55,.22),'L':(.66,.04,.24)}
M=[('1auto',u'Photoshop：自動選択'),('3decon',u'Photoshop：＋色の除去'),('4brn',u'BiRefNet'),('5brnfg',u'BiRefNet：＋色の除去')]
def on(im,c):
    b=Image.new('RGBA',im.size,c+(255,)); b.alpha_composite(im); return b.convert('RGB')
def run(k,bg,tag):
    src=Image.open(P+'hair-photos/%s.jpg'%k).convert('RGB'); W,H=src.size
    x,y,w=Z[k]; box=(int(W*x),int(H*y),int(W*x)+int(W*w),int(H*y)+int(W*w))
    cells=[(u'元の写真',src)]
    for m,n in M:
        f=P+'hair-out/%s_%s.png'%(k,m)
        if os.path.exists(f): cells.append((n,on(Image.open(f).convert('RGBA'),bg)))
    w0=440; h0=int(w0*H/float(W)); v=Image.new('RGB',(len(cells)*(w0+14)+14,h0+w0+80),'white'); d=ImageDraw.Draw(v)
    for i,(n,im) in enumerate(cells):
        X=14+i*(w0+14); d.text((X,12),n,font=F,fill=(20,20,20))
        t=im.resize((w0,h0),Image.LANCZOS)
        ImageDraw.Draw(t).rectangle([int(q*w0/float(W)) for q in box],outline=(255,210,0),width=3)
        v.paste(t,(X,52)); v.paste(im.crop(box).resize((w0,w0),Image.LANCZOS),(X,h0+66))
    v.save(P+'hair-out/cmp_%s%s.png'%(k,tag)); print(k,tag,len(cells)-1)
for k in sys.argv[1:]:
    run(k,(0,0,0),'')
    if k=='C': run(k,(225,225,225),'_light')
