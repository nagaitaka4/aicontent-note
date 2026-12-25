# -*- coding: utf-8 -*-
# mask.py 記号 大きさ：1枚だけ切り抜いてマスクを保存。上限と見張りつき（超えたら自分だけ止まる）
import os,sys,time,threading,subprocess
R=os.environ.get('RATIO','0.5')
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',PYTORCH_ENABLE_MPS_FALLBACK='1',PYTORCH_MPS_HIGH_WATERMARK_RATIO=R,PYTORCH_MPS_LOW_WATERMARK_RATIO=str(float(R)*0.8))
def sysv(n): return subprocess.run(['/usr/sbin/sysctl','-n',n],capture_output=True,text=True).stdout.strip()
def swap(): return float(sysv('vm.swapusage').split('used =')[1].split('M')[0])
lo=[100]; hi=[0]; s0=swap()
if int(sysv('kern.memorystatus_level'))<35: print('余裕が35%未満なので始めない'); sys.exit(3)
def watch():
    while True:
        l=int(sysv('kern.memorystatus_level')); s=swap()-s0; lo[0]=min(lo[0],l); hi[0]=max(hi[0],s)
        if l<12 or s>2500: print('見張りが停止：余裕%d%% スワップ+%.0fMB'%(l,s),flush=True); os._exit(9)
        time.sleep(0.25)
threading.Thread(target=watch,daemon=True).start()
import torch, numpy as np, importlib.util, types, gc
from PIL import Image
from torchvision import transforms
from safetensors.torch import load_file
P='/Users/nagaitakashi/Documents/GitHub/aicontent-note/operations/review-packs/'; M=P+'birefnet/model/'
pkg=types.ModuleType('brnpkg'); pkg.__path__=[M]; sys.modules['brnpkg']=pkg
def imp(n):
    s=importlib.util.spec_from_file_location('brnpkg.'+n,M+n+'.py'); m=importlib.util.module_from_spec(s); sys.modules['brnpkg.'+n]=m; s.loader.exec_module(m); return m
k,N=sys.argv[1],int(sys.argv[2])
net=imp('birefnet').BiRefNet(bb_pretrained=False,config=imp('BiRefNet_config').BiRefNetConfig(bb_pretrained=False)).half()
r=net.load_state_dict(load_file(M+'model.safetensors'),strict=False); print('足りない',len(r.missing_keys),'余り',len(r.unexpected_keys))
net=net.to('mps').eval(); gc.collect()
print('推奨上限 %.1fGB'%(torch.mps.recommended_max_memory()/1e9),flush=True)
im=Image.open(P+'hair-photos/%s.jpg'%k).convert('RGB')
x=transforms.Compose([transforms.Resize((N,N)),transforms.ToTensor(),transforms.Normalize([.485,.456,.406],[.229,.224,.225])])(im).unsqueeze(0).half().to('mps')
t=time.time()
with torch.inference_mode(): y=net(x)[-1].sigmoid().float().cpu()[0,0].numpy()
print('%s %d 切り抜き%.1f秒 GPU確保%.1fGB 余裕の最低%d%% スワップ+%.0fMB'%(k,N,time.time()-t,torch.mps.driver_allocated_memory()/1e9,lo[0],hi[0]),flush=True)
np.save(P+'hair-out/%s_mask%d.npy'%(k,N),y.astype('float16'))
