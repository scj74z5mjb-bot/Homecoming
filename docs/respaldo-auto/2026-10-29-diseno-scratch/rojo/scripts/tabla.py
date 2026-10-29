# Lee ../medidas.json y ../forzados.json (colores leídos de la página) y calcula contrastes WCAG con wcag.py. Incluye los controles.
import json,os,sys
from wcag import cr,parse,hex2rgb
H=os.path.dirname(os.path.abspath(__file__))
M=json.load(open(os.path.join(H,'..','medidas.json')));F=json.load(open(os.path.join(H,'..','forzados.json')))
def r2(x): return round(x,2)
out={'botones':{},'usos':[]}
print('## CONTROLES')
v=cr(hex2rgb('#F08A82'),(255,255,255));print('control 1: #F08A82 con blanco =',r2(v),'(esperado ~2,4)');assert 2.3<v<2.5
print('control 2: blanco/negro =',r2(cr((255,255,255),(0,0,0))),'; #777/blanco =',r2(cr(hex2rgb('#777777'),(255,255,255))),'(4,48 conocido)')
hoy=M['hoy|dark']['boton'];h=cr(parse(hoy['color']),parse(hoy['background']));print('control 3: botón de HOY leído de la página =',r2(h),'-> debe dar < 4,5:',h<4.5);assert h<4.5
print('control 4: copia rota (A con el token de hoy, #F08A82 y blanco) =',r2(cr(hex2rgb('#F08A82'),(255,255,255))),'< 4,5 ->','FALLA como debe')
print('\n## BOTÓN (noche)')
for op in ('hoy','a','b','c'):
    b=M[op+'|dark']['boton'];panel=parse(b['panel'])
    letra=cr(parse(b['color']),parse(b['background']));fondo=cr(parse(b['background']),panel)
    d={'letra':b['color'],'fondo':b['background'],'borde':b['border'],'bw':b['bw'],'panel':b['panel'],'letra/fondo':r2(letra),'fondo/panel':r2(fondo),'alto':b['height'],'alto_cancelar':b['no']['height']}
    if parse(b['border'])!=parse(b['color']) or b['bw']!='0px':
        if b['bw']!='0px': d['borde/panel']=r2(cr(parse(b['border']),panel))
    out['botones'][op]=d;print(op,d)
    if op!='hoy': assert letra>=4.5,(op,letra)
    # de día, el botón no cambió
    ld=M[op+'|light']['boton'];dd=(ld['color'],ld['background'],ld['border'],ld['bw'],ld['height'])
    hd=M['hoy|light']['boton'];assert dd==(hd['color'],hd['background'],hd['border'],hd['bw'],hd['height']),('día cambió',op)
print('día: los 4 botones iguales, letra/fondo =',r2(cr(parse(hd['color']),parse(hd['background']))),'; fondo/panel =',r2(cr(parse(hd['background']),parse(hd['panel']))))
print('\n## OTROS USOS DE --red (noche)')
usos={}
for op in ('hoy','a','b','c'):
    for u in M[op+'|dark']['usos']+F[op]:
        if 'sel' not in u or u['sel'].startswith('button#confirmYes'): continue
        if not u['visible'] and not u['sel'].endswith('Err.onb-err') and 'Err' not in u['sel']: continue
        k=(u['sel'],u['bgBehind']);usos.setdefault(k,{})
        col=u['color'] if 'color' in u['props'] else u['border']
        usos[k][op]=(col,cr(parse(col),parse(u['bgBehind'])))
    # sin los ocultos repetidos
for k,d in usos.items():
    row={'uso':k[0],'fondo':k[1],**{op:(r2(d[op][1]) if op in d else None) for op in ('hoy','a','b','c')}}
    row['colores']={op:d[op][0] for op in d};out['usos'].append(row);print(row)
json.dump(out,open(os.path.join(H,'..','tabla.json'),'w'),indent=1,ensure_ascii=False)
print('\n## ventana del blanco: L(card)=%.5f; el fondo del botón tiene que tener L<=%.5f (4,5 con blanco) y >=%.5f (3:1 contra la tarjeta)'%(
  __import__('wcag').lum(parse('rgb(39,46,61)')),(1.05/4.5)-0.05,3*(__import__('wcag').lum(parse('rgb(39,46,61)'))+.05)-.05))
for h_ in ('#C4342B','#D0453C','#E32C1E','#E5281E'):
    c=hex2rgb(h_);print(h_,'blanco',r2(cr(c,(255,255,255))),'vs tarjeta',r2(cr(c,(39,46,61))),'texto sobre tarjeta',r2(cr(c,(39,46,61))),'sobre #343F60',r2(cr(c,(52,63,96))))
