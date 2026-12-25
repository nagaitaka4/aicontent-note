# -*- coding: utf-8 -*-
import sys,os
import numpy as np
from PIL import Image
T=np.asarray(Image.open('truth.png').convert('L')).astype(float)/255
H,W=T.shape
fgsoft=(T>.3)
# 髪の外側だけ（肩より上）で、細い毛＝正解の周囲25pxの塗られた割合が低い所
from PIL import ImageFilter
dens=np.asarray(Image.open('truth.png').convert('L').filter(ImageFilter.BoxBlur(12))).astype(float)/255
up=np.zeros_like(T,bool); up[:int(H*.52)]=True
thin=fgsoft&up&(dens<.5); bgm=(T<.02)&up&(dens>.02)
ims=[Image.open('v.png')]
rows=[]
for n in ('plain','busy'):
    src=Image.open(n+'.jpg').convert('RGB')
    for m in ('plain','refine'):
        f='out_%s_%s.png'%(n,m)
        if not os.path.exists(f): continue
        M=np.asarray(Image.open(f).convert('L')).astype(float)/255
        print(n,m,'細い毛の残った割合 %.0f%%'%(100*np.minimum(M,T)[thin].sum()/T[thin].sum()),' 毛のすき間に残った背景 %.0f%%'%(100*M[bgm].mean()),' 全体の平均誤差 %.4f'%np.abs(M-T).mean())
        rgb=np.asarray(src).astype(float); a=M[...,None]
        out=rgb*a+np.array([236,72,92])*(1-a)
        rows.append((n+' '+m,Image.fromarray(out.astype('uint8'))))
tr=Image.open('plain.jpg')
box=(int(W*.60),int(H*.10),int(W*.60)+420,int(H*.10)+420)
v=Image.new('RGB',(430*max(1,len(rows)),430*2),'white')
for i,(n,im) in enumerate(rows):
    v.paste(im.crop(box),(430*i,0)); v.paste(im.resize((346,420)),(430*i,430))
v.save('cmp.png')
