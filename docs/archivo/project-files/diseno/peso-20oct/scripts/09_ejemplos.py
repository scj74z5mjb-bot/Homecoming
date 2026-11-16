# Para cada pieza reescalada: antes | despues, a la resolucion mostrada x 3, ampliado 2x (vecino cercano) sobre el fondo de tarjeta. Solo para mirar.
import sys,csv,os
sys.path.insert(0,'/tmp/claude-0/-home-user/74ec13ee-952a-5a87-8c78-b2c0c13ea488/scratchpad/peso/scripts')
from common import *;from medidas_lib import *
from PIL import Image,ImageDraw
P='/tmp/claude-0/-home-user/74ec13ee-952a-5a87-8c78-b2c0c13ea488/scratchpad/peso/'
import json
disp=json.load(open(P+'inv/mostrado.json'))
sel=list(csv.DictReader(open(P+'inv/seleccion.csv')))
s,lines,idx,obj=load()
os.makedirs(P+'ejemplos',exist_ok=True)
def flat(im,var):
    bg=Image.new('RGBA',im.size,BG[var]+(255,));bg.alpha_composite(im);return bg.convert('RGB')
pick=[r for r in sel if r['accion']=='reescalada']
tiles=[]
for r in pick:
    k,v=r['clave'],r['variante'];cm=disp[k]['css_max'];W=round(3*cm)
    a=open_webp(blob(obj[k][v]));b=open_webp(open(P+f"cand/{k}.{v}.{r['config']}.webp",'rb').read())
    a3=flat(resize(a,W),v);b3=flat(resize(b,W),v)
    z=lambda im:im.resize((im.size[0]*2,im.size[1]*2),Image.NEAREST)
    t=Image.new('RGB',(a3.size[0]*4+30,a3.size[1]*2+22),(120,120,120));d=ImageDraw.Draw(t)
    t.paste(z(a3),(0,22));t.paste(z(b3),(a3.size[0]*2+30,22));d.text((4,4),f"{k}.{v} antes {r['bytes_antes']} B | despues {r['config']} {r['bytes_despues']} B ssim {r['ssim_decision']}",fill=(255,255,255))
    t.save(P+f'ejemplos/{k}_{v}.png')
print(len(pick))
