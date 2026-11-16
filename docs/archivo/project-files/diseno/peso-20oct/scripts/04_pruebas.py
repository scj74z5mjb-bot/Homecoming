# Recompresiones de cada imagen del WEBP. Escribe pruebas.csv y guarda cada candidato en cand/.
import sys,csv,json,os,io
sys.path.insert(0,'/tmp/claude-0/-home-user/74ec13ee-952a-5a87-8c78-b2c0c13ea488/scratchpad/peso/scripts')
from common import *;from medidas_lib import *
from multiprocessing import Pool
P='/tmp/claude-0/-home-user/74ec13ee-952a-5a87-8c78-b2c0c13ea488/scratchpad/peso/'
disp=json.load(open(P+'inv/mostrado.json'))
s,lines,idx,obj=load()
def b64len(n): return 4*((n+2)//3)
def work(args):
    k,v=args;raw=blob(obj[k][v]);im=open_webp(raw);W=im.size[0]
    cm=disp[k]['css_max'];cp=disp[k]['css_phone']
    Wref=min(W,round(3*cm)) if cm else W
    lossless_src=b'VP8L' in raw[:30]
    rows=[]
    def add(cfg,b,note=''):
        c=open_webp(b);m=compare(im,c,v,Wref)
        open(P+f'cand/{k}.{v}.{cfg}.webp','wb').write(b)
        rows.append(dict(clave=k,variante=v,config=cfg,ancho_orig=W,ancho_nuevo=c.size[0],alto_nuevo=c.size[1],css_mostrado_max=cm if cm else '',
          ancho_ref_ssim=Wref,x_mostrado=(round(c.size[0]/cm,2) if cm else ''),bytes_antes=len(raw),bytes_despues=len(b),
          b64_antes=b64len(len(raw)),b64_despues=b64len(len(b)),cambio_pct=round((len(b)/len(raw)-1)*100,1),
          ssim_obj=round(m['ssim_obj'],5),ssim_full=round(m['ssim_full'],5),ssim_alpha=round(m['ssim_alpha'],5),ssim_obj_p1=round(m['ssim_obj_p1'],4),
          psnr_obj=round(m['psnr_obj'],2),ssim_decision=round(decision(m),5),nota=note))
    # metadatos
    meta=sum(sz+8 for c,sz in chunks(raw) if c in('EXIF','XMP ','ICCP'))
    rows.append(dict(clave=k,variante=v,config='quitar_metadatos',ancho_orig=W,ancho_nuevo=W,alto_nuevo=im.size[1],css_mostrado_max=cm or '',ancho_ref_ssim=Wref,x_mostrado='',
        bytes_antes=len(raw),bytes_despues=len(raw)-meta,b64_antes=b64len(len(raw)),b64_despues=b64len(len(raw)-meta),cambio_pct=round(-meta/len(raw)*100,1),
        ssim_obj=1.0,ssim_full=1.0,ssim_alpha=1.0,ssim_obj_p1=1.0,psnr_obj=99.0,ssim_decision=1.0,nota=f'EXIF/XMP/ICCP encontrados: {meta} bytes (se quitan sin tocar pixeles)'))
    if lossless_src:
        add('nativo_lossless_m6',enc(im,lossless=True),'original era lossless (VP8L)')
    for q in (80,85,90): add(f'nativo_q{q}',enc(im,q=q))
    if cm and cp is not None:
        for kx in (2,3,4):
            tw=round(kx*cm)
            if tw>=W-8: continue
            for q in (80,85,90): add(f'{kx}x_q{q}',enc(im,w=tw,q=q),f'{kx}x del ancho mostrado ({cm} px CSS)')
            if lossless_src and kx>=3: add(f'{kx}x_lossless',enc(im,w=tw,lossless=True),f'{kx}x lossless')
    # control: 1x (debe salir con SSIM bajo)
    if cm and cp is not None and round(cm)<W//2:
        tw=round(cm); add('control_1x_q90',enc(im,w=tw,q=90),'CONTROL: 1x, tiene que salir con SSIM bajo')
    return rows
if __name__=='__main__':
    todo=[(k,v) for k,d in obj.items() for v in d]
    only=sys.argv[1:] 
    if only: todo=[t for t in todo if t[0] in only]
    allrows=[]
    with Pool(4) as p:
        for i,r in enumerate(p.imap_unordered(work,todo)):
            allrows+=r
            if i%10==0: print(i,len(todo),flush=True)
    allrows.sort(key=lambda r:(r['clave'],r['variante'],r['config']))
    out=P+('inv/pruebas.csv' if not only else 'inv/pruebas_parcial.csv')
    with open(out,'w',newline='',encoding='utf8') as f:
        w=csv.DictWriter(f,fieldnames=list(allrows[0].keys()));w.writeheader();w.writerows(allrows)
    print('listo',len(allrows))
