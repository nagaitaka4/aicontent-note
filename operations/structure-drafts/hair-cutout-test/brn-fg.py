# -*- coding: utf-8 -*-
# fg.py：マスクから透明PNGを作る（4brn＝元の色のまま／5brnfg＝背景の色を計算で除去。blur fusion 2段）
import sys,site; sys.path.append(site.getusersitepackages())
import numpy as np
from PIL import Image
P='/Users/nagaitakashi/Documents/GitHub/aicontent-note/operations/review-packs/'
def b1(a,r,ax):
    n=a.shape[ax]; p=[(0,0)]*a.ndim; p[ax]=(r+1,r); c=np.cumsum(np.pad(a,p,mode='edge').astype('float64'),axis=ax)
    return ((np.take(c,range(2*r+1,2*r+1+n),axis=ax)-np.take(c,range(0,n),axis=ax))/(2*r+1)).astype('float32')
def blur(a,r): return b1(b1(a,r,0),r,1)
def fg(I,al):
    F=I;B=I;a=al[...,None]
    for rad in (max(8,I.shape[1]//27),6):
        ba=blur(al,rad)[...,None]; Fb=blur(F*a,rad)/(ba+1e-5); Bb=blur(B*(1-a),rad)/((1-ba)+1e-5)
        F=np.clip(Fb+a*(I-a*Fb-(1-a)*Bb),0,1); B=Bb
    return F
if 1:
    o=np.asarray(Image.open(P+'hair-out/A_4brn.png')); print('A 2048版',o.shape,'読める')
    Image.fromarray(o).save(P+'hair-out/A_4brn2048.png')
for k in 'ABCL':
    im=Image.open(P+'hair-photos/%s.jpg'%k).convert('RGB'); I=np.asarray(im).astype('float32')/255
    m=np.load(P+'hair-out/%s_mask1024.npy'%k).astype('float32')
    al=np.asarray(Image.fromarray(m).resize(im.size,Image.BICUBIC)).clip(0,1); A=(al*255).round().astype('uint8')
    Image.fromarray(np.dstack([np.asarray(im),A])).save(P+'hair-out/%s_4brn.png'%k)
    Image.fromarray(np.dstack([(fg(I,al)*255).round().astype('uint8'),A])).save(P+'hair-out/%s_5brnfg.png'%k); print(k,'ok',flush=True)
