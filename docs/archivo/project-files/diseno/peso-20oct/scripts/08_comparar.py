# uso: python3 08_comparar.py <carpeta> -> compara antes_X vs despues_X, escribe comparaciones/ y comparacion.csv
import sys,os,glob,csv
sys.path.insert(0,'/tmp/claude-0/-home-user/74ec13ee-952a-5a87-8c78-b2c0c13ea488/scratchpad/peso/scripts')
from medidas_lib import *
import numpy as np
from PIL import Image
D=sys.argv[1];os.makedirs(D+'/comparaciones',exist_ok=True);rows=[]
for a in sorted(glob.glob(D+'/antes_*.png')):
    n=os.path.basename(a)[len('antes_'):];b=D+'/despues_'+n
    if not os.path.exists(b): continue
    A=Image.open(a).convert('RGB');B=Image.open(b).convert('RGB');assert A.size==B.size,(A.size,B.size)
    x=np.asarray(A,dtype=np.float64);y=np.asarray(B,dtype=np.float64)
    sm=np.mean([ssim_map(x[...,i],y[...,i]) for i in range(3)],axis=0)
    d=np.abs(x-y).max(axis=2)
    mse=((x-y)**2).mean();psnr=99.0 if mse<1e-9 else 10*np.log10(255**2/mse)
    rows.append(dict(par=n[:-4],tam=f'{A.size[0]}x{A.size[1]}',ssim=round(float(sm.mean()),5),ssim_min_bloque=round(float(sm.min()),4),psnr=round(float(psnr),2),
      dif_max=int(d.max()),pix_dif_gt8_pct=round(float((d>8).mean()*100),4),pix_dif_gt32_pct=round(float((d>32).mean()*100),4),pix_dif_gt0_pct=round(float((d>0).mean()*100),3)))
    # lado a lado (antes | despues | diferencia x8)
    k=0.4;w,h=A.size;t=lambda im:im.resize((int(w*k),int(h*k)),Image.LANCZOS)
    diff=Image.fromarray(np.clip(np.abs(x-y)*8,0,255).astype('uint8'))
    S=Image.new('RGB',(int(w*k)*3+20,int(h*k)),(128,128,128));S.paste(t(A),(0,0));S.paste(t(B),(int(w*k)+10,0));S.paste(t(diff),(int(w*k)*2+20,0))
    S.save(D+'/comparaciones/par_'+n)
with open(D+'/comparacion.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys()));w.writeheader();w.writerows(rows)
for r in rows: print(r)
