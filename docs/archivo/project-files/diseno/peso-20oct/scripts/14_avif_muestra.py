# Solo informativo: AVIF en unas pocas piezas (no se usa en la copia: cambiaria el formato y el codigo; Safari < 16.4 no lo abre).
import sys,io,csv,json
sys.path.insert(0,'/tmp/claude-0/-home-user/74ec13ee-952a-5a87-8c78-b2c0c13ea488/scratchpad/peso/scripts')
from common import *;from medidas_lib import *
P='/tmp/claude-0/-home-user/74ec13ee-952a-5a87-8c78-b2c0c13ea488/scratchpad/peso/'
disp=json.load(open(P+'inv/mostrado.json'));s,lines,idx,obj=load();rows=[]
for k,v,wd in [('sunrise','day',1200),('wallet','night',1200),('houseBase','day',1020),('umbrella','day',288),('jarL4','night',460),('stk_plan','day',288),('door','night',780)]:
    raw=blob(obj[k][v]);im=open_webp(raw);Wref=min(im.size[0],round(3*disp[k]['css_max']))
    base=resize(im,wd)
    for q in (50,60,70,80):
        b=io.BytesIO();base.save(b,'AVIF',quality=q,speed=4);c=Image.open(io.BytesIO(b.getvalue()));c=c.convert('RGBA')
        m=compare(im,c,v,Wref)
        rows.append(dict(clave=k,variante=v,ancho=wd,formato='AVIF',q=q,bytes_webp_original=len(raw),bytes_avif=len(b.getvalue()),ssim_decision=round(decision(m),4)))
        print(rows[-1])
w=csv.DictWriter(open(P+'inv/avif_muestra.csv','w',newline=''),fieldnames=list(rows[0].keys()));w.writeheader();w.writerows(rows)
