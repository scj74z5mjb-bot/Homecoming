# Une las medidas del navegador en un ancho mostrado (px CSS) por clave: max 440 (iPhone) y max entre todos los anchos probados (440/768/1280).
import json,collections,sys,math
sys.path.insert(0,'/tmp/claude-0/-home-user/74ec13ee-952a-5a87-8c78-b2c0c13ea488/scratchpad/peso/scripts')
from common import *
D='/tmp/claude-0/-home-user/74ec13ee-952a-5a87-8c78-b2c0c13ea488/scratchpad/peso/inv/'
d=json.load(open(D+'tamanos_antes.json'))
s,lines,idx,obj=load()
phone=collections.defaultdict(float);anyv=collections.defaultdict(float);ctx=collections.defaultdict(str)
for name,v in d.items():
    for i in v['imgs']:
        for k in i['keys'].split('|'):
            kk=k.split('.')[0]
            if name.startswith('440'): phone[kk]=max(phone[kk],i['w'])
            if i['w']>anyv[kk]: anyv[kk]=i['w'];ctx[kk]=name+' / '+i['ctx'].split('<')[0].strip()
# no vistas en la corrida: se toman del CSS (card-art=96) o se marcan
MANUAL={'mug':(96,'CSS .card-art 96x72 (tarjeta de consejo tras pagar; no salio en la corrida)'),
 'stk_ontime1':(127,'igual que los otros stickers del album'),}
out={}
for k in obj:
    if k in anyv: out[k]=dict(css_phone=round(phone[k],1),css_max=round(anyv[k],1),fuente='medido: '+ctx[k])
    elif k.startswith('stk_'): out[k]=dict(css_phone=127,css_max=170,fuente='album de stickers (igual que los 8 medidos)')
    elif k=='mug': out[k]=dict(css_phone=96,css_max=96,fuente=MANUAL['mug'][1])
    elif k in('jarL3','jarL5','jarL7'): out[k]=dict(css_phone=190,css_max=190,fuente='.jar-r 190px (igual que los otros niveles)')
    elif k=='coin': out[k]=dict(css_phone=26,css_max=26,fuente='CSS .bcoin 26px')
    elif k in('chair','house'): out[k]=dict(css_phone=None,css_max=None,fuente='solo respaldo del sticker de codigo (STK_ART); si se usara, hasta 320px (hoja del sticker)')
    else: out[k]=dict(css_phone=None,css_max=None,fuente='SIN USO: la clave no aparece en el codigo')
for k in out:
    if k.startswith('stk_'):
        out[k]['css_max']=max(out[k]['css_max'] or 0,320);out[k]['fuente']+=' ; hoja del sticker de cerca: 320px mientras baja stk/stk-NN.webp (960) o sin red'
import math
for k,v in out.items():   # se redondea hacia ARRIBA: asi 3x del ancho mostrado nunca queda por debajo de 3x (antes round() dejaba 2,99x en house_chair)
    for f in ('css_phone','css_max'):
        if v[f] is not None: v[f]=math.ceil(v[f]-1e-9)
json.dump(out,open(D+'mostrado.json','w'),indent=1,ensure_ascii=False)
for k,v in out.items(): print(k,v['css_phone'],v['css_max'],v['fuente'][:60])
