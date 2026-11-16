# SSIM solo en la region del arte: la caja donde la copia ROTA (1x) difiere del original. Compara la copia buena y la rota contra el original.
import sys,csv,glob,os
sys.path.insert(0,'/tmp/claude-0/-home-user/74ec13ee-952a-5a87-8c78-b2c0c13ea488/scratchpad/peso/scripts')
from medidas_lib import *
import numpy as np;from PIL import Image
C=sys.argv[1]+'/';rows=[]
L=lambda n:np.asarray(Image.open(C+n).convert('RGB'),dtype=float)
def ss(A,B,box):
    x0,y0,x1,y1=box;A=A[y0:y1,x0:x1];B=B[y0:y1,x0:x1]
    return float(np.mean([ssim_map(A[...,i],B[...,i]).mean() for i in range(3)]))
for a in sorted(glob.glob(C+'antes_*.png')):
    n=os.path.basename(a)[6:]
    if 'pagina' in n: continue
    A=L('antes_'+n);G=L('despues_'+n);R=L('rota_'+n)
    d=np.abs(A-R).max(axis=2)>8
    if d.sum()==0: rows.append(dict(pantalla=n[:-4],caja='(la copia rota no cambia nada en esta pantalla)',ssim_buena='',ssim_rota='',pix_caja=0));continue
    ys,xs=np.where(d);box=(int(xs.min()),int(ys.min()),int(xs.max())+1,int(ys.max())+1)
    rows.append(dict(pantalla=n[:-4],caja='x%d-%d y%d-%d'%(box[0],box[2],box[1],box[3]),ssim_buena=round(ss(A,G,box),4),ssim_rota=round(ss(A,R,box),4),pix_caja=(box[2]-box[0])*(box[3]-box[1])))
w=csv.DictWriter(open(C+'comparacion_regiones.csv','w',newline=''),fieldnames=list(rows[0].keys()));w.writeheader();w.writerows(rows)
for r in rows: print(r)
