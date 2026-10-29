import numpy as np, json
from PIL import Image
AP='/home/user/Homecoming/arte/aprobadas/2-nuevas-11-noche/sunrise-night.png'
N2='/mnt/project-files/diseno/franjas-26oct/hoy-noche/regenerada/noche-2.png'
N2T='/mnt/project-files/diseno/franjas-26oct/hoy-noche/regenerada/noche-2-transparente.png'
N1='/mnt/project-files/diseno/franjas-26oct/hoy-noche/regenerada/noche-1.png'
def load(p):
    im=Image.open(p).convert('RGBA'); a=np.asarray(im).astype(int); return a
def medir(p):
    a=load(p); H,W,_=a.shape; rgb=a[...,:3]; al=a[...,3]
    r={'archivo':p.split('/')[-1],'tam':[W,H]}
    r['transparente_%']=round(100*(al==0).mean(),1); r['semitransp_%']=round(100*((al>0)&(al<255)).mean(),2)
    # fondo (esquina) color
    r['esquina_rgb']='#%02X%02X%02X'%tuple(rgb[5,5]); r['esquina_alfa']=int(al[5,5])
    # pixeles "oscuros" (marco/cielo): navy
    dark=(rgb.sum(-1)<300)&(al>0)
    ys,xs=np.where(dark); r['bbox_oscuro_%']=[round(100*xs.min()/W,1),round(100*ys.min()/H,1),round(100*xs.max()/W,1),round(100*ys.max()/H,1)]
    # telon: indigo-ish: b>r+40, b>g+20, b>120
    cur=(rgb[...,2]>rgb[...,0]+40)&(rgb[...,2]>110)&(rgb[...,0]<110)&(al>0)
    # curtain region: left 45% of width
    m=cur.copy(); m[:, int(W*.45):]=False
    ys,xs=np.where(m); 
    r['telon_bbox_%']=[round(100*xs.min()/W,1),round(100*ys.min()/H,1),round(100*xs.max()/W,1),round(100*ys.max()/H,1)]
    r['telon_rgb_mediana']='#%02X%02X%02X'%tuple(np.median(rgb[m],0).astype(int))
    # cielo (navy) color: sample at center top of window
    r['cielo_rgb']='#%02X%02X%02X'%tuple(np.median(rgb[int(H*.25):int(H*.3), int(W*.5):int(W*.6)].reshape(-1,3),0).astype(int))
    # sol: cream pixels inside window: min>200 and within x 40-80%, y 30-60%
    cream=(rgb.min(-1)>195)&(al>0)
    sub=np.zeros_like(cream); sub[int(H*.3):int(H*.6), int(W*.4):int(W*.8)]=True
    s=cream&sub
    # largest blob approx via bbox of pixels with many neighbors: use scipy label
    from scipy import ndimage
    lab,n=ndimage.label(s); sizes=ndimage.sum(s,lab,range(1,n+1)); k=int(np.argmax(sizes))+1
    ys,xs=np.where(lab==k)
    r['sol_bbox_%']=[round(100*xs.min()/W,1),round(100*ys.min()/H,1),round(100*xs.max()/W,1),round(100*ys.max()/H,1)]
    r['sol_rgb']='#%02X%02X%02X'%tuple(np.median(rgb[lab==k],0).astype(int))
    # taza: apricot pixels r>200, g 140-200, b<170 in lower band
    ap=(rgb[...,0]>200)&(rgb[...,1]>130)&(rgb[...,1]<200)&(rgb[...,2]<175)&(al>0)
    sub=np.zeros_like(ap); sub[int(H*.6):int(H*.85), int(W*.55):int(W*.8)]=True
    s=ap&sub; lab,n=ndimage.label(s); sizes=ndimage.sum(s,lab,range(1,n+1)); k=int(np.argmax(sizes))+1
    ys,xs=np.where(lab==k); r['taza_bbox_%']=[round(100*xs.min()/W,1),round(100*ys.min()/H,1),round(100*xs.max()/W,1),round(100*ys.max()/H,1)]
    r['taza_rgb']='#%02X%02X%02X'%tuple(np.median(rgb[lab==k],0).astype(int))
    # jamba derecha: pixeles calidos (r-b>18, r>170, b<215) en la franja x 74-80%, y 18-72%
    x0,x1,y0,y1=int(W*.74),int(W*.80),int(H*.18),int(H*.70)
    box=rgb[y0:y1,x0:x1]; cal=((box[...,0]-box[...,2])>18)&(box[...,0]>170)&(box[...,2]<215)
    r['jamba_calidos_px']=int(cal.sum()); 
    if cal.sum():
        ys,xs=np.where(cal); r['jamba_calidos_bbox_%']=[round(100*(x0+xs.min())/W,1),round(100*(y0+ys.min())/H,1),round(100*(x0+xs.max())/W,1),round(100*(y0+ys.max())/H,1)]
        # ancho típico por fila
        anch=cal.sum(1); r['jamba_ancho_fila_mediana_px']=int(np.median(anch[anch>0]))
    # alfombra: pixeles cálidos en toda la imagen fuera de la repisa (y<62%)
    cal_all=((rgb[...,0]-rgb[...,2])>18)&(rgb[...,0]>170)&(rgb[...,2]<215)&(al>0)
    top=cal_all[:int(H*.62)]
    r['calidos_arriba_de_la_repisa_%']=round(100*top.mean(),2)
    return r
for p in (AP,N1,N2,N2T): print(json.dumps(medir(p),ensure_ascii=False))
