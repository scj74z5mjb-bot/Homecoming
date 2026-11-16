# Archivos de app/stk/ (960x960, se bajan al abrir un sticker de cerca): recompresion q80/85/90 con SSIM a 960 (=3x de 320 px CSS).
import sys,csv,glob,os,io
sys.path.insert(0,'/tmp/claude-0/-home-user/74ec13ee-952a-5a87-8c78-b2c0c13ea488/scratchpad/peso/scripts')
from medidas_lib import *
from multiprocessing import Pool
P='/tmp/claude-0/-home-user/74ec13ee-952a-5a87-8c78-b2c0c13ea488/scratchpad/peso/'
def work(f):
    raw=open(f,'rb').read();im=open_webp(raw);rows=[]
    for q in (80,85,90):
        b=enc(im,q=q);m=compare(im,open_webp(b),'day',im.size[0])
        rows.append(dict(clave='stk/'+os.path.basename(f),variante='archivo',config=f'nativo_q{q}',ancho_orig=im.size[0],ancho_nuevo=im.size[0],alto_nuevo=im.size[1],css_mostrado_max=320,ancho_ref_ssim=960,x_mostrado=3.0,
          bytes_antes=len(raw),bytes_despues=len(b),b64_antes='',b64_despues='',cambio_pct=round((len(b)/len(raw)-1)*100,1),ssim_obj=round(m['ssim_obj'],5),ssim_full=round(m['ssim_full'],5),ssim_alpha=round(m['ssim_alpha'],5),
          ssim_obj_p1=round(m['ssim_obj_p1'],4),psnr_obj=round(m['psnr_obj'],2),ssim_decision=round(decision(m),5),nota='archivo suelto de stk/'))
    return rows
if __name__=='__main__':
    fs=sorted(glob.glob('/tmp/claude-0/-home-user/74ec13ee-952a-5a87-8c78-b2c0c13ea488/scratchpad/bp/app/stk/*.webp'))
    with Pool(4) as p: R=[r for rr in p.map(work,fs) for r in rr]
    with open(P+'inv/pruebas_stk.csv','w',newline='',encoding='utf8') as f:
        w=csv.DictWriter(f,fieldnames=list(R[0].keys()));w.writeheader();w.writerows(R)
    print(len(R))
