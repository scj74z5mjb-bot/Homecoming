"""t65-p32 · spec 6n.8 (P32; W2 «b»): «Esta deuda ya está en cero.» en la lista de Deudas y en la hoja de la deuda.

REGLA DE HOY · spec 6n.8 c (v7.114; Wilmer, 11 nov 15:58:54Z: «b», con la foto app/maquetas-m/cero-320/A-B-cero-320.png):
  con el punto de color de la lista (6bq.5b 1, M1), a 320 px la frase ya no cabe en un renglón en la lista de Deudas. Se acepta en 2 renglones
  solo ahí, con «en cero.» juntos: en dh_zero el espacio entre «en» y «cero.» (y entre «at» y «zero.» en inglés) es un espacio que no parte
  (U+00A0). Las palabras no cambian. A 360, 390 y 440 px, y en la hoja de la deuda, sigue en un renglón.
  «Prueba: a 320 px, 2 renglones como mucho y «en cero.» / «at zero.» en el mismo renglón; a 360 px o más, un renglón; falla con la v7.114 sin
  el espacio que no parte (medido en Chromium; no comprobado en iPhone).»

PUEDE FALLAR (6n.8 c): con la v7.114 sin el espacio que no parte (proto/v7114-int, 91950b5f) a 320 px «cero.» / «zero.» queda solo en el segundo
renglón y fallan ok_es_320_lista_en_cero_juntos_6n8c y ok_en_320_lista_at_zero_juntos_6n8c. Visto fallar así con la letra del contenedor (Inter) y
con letra-angosta.conf (Liberation Sans): «Esta deuda ya está en» / «cero.» y «This debt is already at» / «zero.».
Los puntos a y b de 6n.8 (un renglón también a 320; «solo de regresión») valían hasta la v7.113: el punto de color de M1 los cambió a 320.

Qué mide, en español y en inglés, a 320, 360, 390 y 440 px, con la letra que esté puesta (correr también con letra-angosta.conf), con una deuda
en ₡0 (Visa) y dos con saldo:
  - la frase que se ve en la fila de Visa de la lista (#dList), con los espacios duros leídos como espacios, es la del spec, palabra por palabra
    («Las palabras no cambian»); el texto esperado está escrito aquí, no se toma del diccionario de la app;
  - a 320 px (6n.8 c): 2 renglones como mucho, y las dos últimas palabras («en» y «cero.»; «at» y «zero.») están en el mismo renglón. Se mide
    con rangos de texto (Range.getClientRects de cada letra de cada palabra), no mirando si el diccionario trae U+00A0;
  - a 360, 390 y 440 px: un renglón, como antes;
  - en todos los anchos el texto no se sale de su fila;
  - en la hoja de la deuda (se toca la fila de Visa): la misma frase en un renglón en los cuatro anchos (6n.8 c: «y en la hoja de la deuda»).
Controles: la frase está en la lista y en la hoja; la lista es lo único que hay (6bq.5b 1). info_*: los renglones palabra por palabra y si el
texto de la pantalla trae U+00A0 (solo se lee; lo que cuenta es dónde caen las palabras).

v7.114 · spec 6bq.5b 1 (M1): «Tus deudas» muestra solo la lista; se quitaron el carrusel y el botón «Ver todas en lista» / «Ver de a una». Desde entonces
esta prueba mide solo la fila de Visa en la lista (#dList), tal como sale, y comprueba que no queda carrusel ni botón del modo
(ok_control_*_solo_lista_6bq5b). Las claves del carrusel (ok_*_carrusel_un_renglon) ya no existen.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v765 import solo_este, EST, a_pestana, esperar, js  # noqa: E402

# spec 6n.8 c: «Las palabras no cambian». La frase entera y las dos palabras que no se separan, por idioma (del spec, no de la app)
FRASE = {'es': 'Esta deuda ya está en cero.', 'en': 'This debt is already at zero.'}
JUNTAS = {'es': ('en', 'cero.'), 'en': ('at', 'zero.')}

# mide(raíz, frase): los elementos visibles más hondos de la raíz cuyo texto, con U+00A0 leído como espacio, es la frase. De cada uno:
#   lineas: las palabras de cada renglón, de arriba abajo. Cada letra se mide con un rango de texto (Range.getClientRects) y va al renglón
#           de su «top» (3 px de tolerancia, como RENGLONES_JS de _v765); las palabras se cortan en espacios y en U+00A0;
#   pal:    [palabra, renglones en que tiene letras] (una palabra partida saldría con dos);
#   dentro: no se sale de su fila ni se recorta; nbsp: el texto de la pantalla trae U+00A0 (solo se informa)
MIDE_JS = r"""
const nb=s=>String(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
const esEsp=c=>/[\s  ]/.test(c);
const mide=(e)=>{const tops=[],pal=[];let cur=null;const w=document.createTreeWalker(e,NodeFilter.SHOW_TEXT);let tn;
  while(tn=w.nextNode()){const s=tn.textContent;for(let i=0;i<s.length;i++){if(esEsp(s[i])){cur=null;continue}
    if(!cur){cur={p:'',r:[]};pal.push(cur)}cur.p+=s[i];const rg=document.createRange();rg.setStart(tn,i);rg.setEnd(tn,i+1);
    for(const q of rg.getClientRects()){if(q.width<=0)continue;let k=tops.findIndex(t=>Math.abs(t-q.top)<3);if(k<0){tops.push(q.top);k=tops.length-1}if(!cur.r.includes(k))cur.r.push(k)}}}
  const orden=tops.map((t,i)=>[t,i]).sort((a,b)=>a[0]-b[0]).map(x=>x[1]);const pos=k=>orden.indexOf(k);
  const lineas=orden.map(k=>pal.filter(x=>x.r[0]===k).map(x=>x.p).join(' '));
  const r=e.getBoundingClientRect();const c=e.closest('button,section,li')||e.parentElement;const rc=c.getBoundingClientRect();
  return {renglones:tops.length,lineas,pal:pal.map(x=>[x.p,x.r.map(pos)]),dentro:r.left>=rc.left-0.5&&r.right<=rc.right+0.5&&e.scrollWidth<=e.clientWidth+1,
    ancho:Math.round(r.width),nbsp:/ /.test(e.textContent)}};
const [donde,T]=arg;const root=donde==='hoja'?document.getElementById('sheet'):view();
if(!root||(donde==='hoja'&&!root.classList.contains('open')))return [];
const L=[...root.querySelectorAll('*')].filter(e=>!e.closest('script,style,template')&&vis(e)&&nb(e.textContent)===T&&![...e.children].some(c=>nb(c.textContent)===T));
if(donde==='toca'){const b=L.length?L[0].closest('button[data-action=dhist]'):null;if(b)b.click();return !!b}
return L.map(mide)"""


def juntas(x, par):
    """Las dos últimas palabras de la frase son las del spec y todas sus letras están en un mismo renglón (rangos de texto)."""
    pal = x['pal']
    return len(pal) >= 2 and (pal[-2][0], pal[-1][0]) == par and len(pal[-2][1]) == 1 and pal[-2][1] == pal[-1][1]


async def caso(nueva):
    R = {}
    for lang in ('es', 'en'):
        a, b = JUNTAS[lang]
        par = f'{a}_{b.rstrip(".")}'   # en_cero / at_zero
        for W, H in ((320, 568), (360, 740), (390, 844), (440, 956)):
            k = f'{lang}_{W}'
            est = EST(lang=lang)
            est['debts'][2]['balance'] = 0
            ctx, pg, errs = await nueva(W, H, est=est)
            await a_pestana(pg, 'debts')
            T = FRASE[lang]
            # v7.114 · spec 6bq.5b 1 (M1): solo la lista, sin carrusel ni «Ver todas en lista» (antes se medía primero la tarjeta del carrusel y después se tocaba f2_list)
            R[f'ok_control_{k}_solo_lista_6bq5b'] = await pg.evaluate("()=>!!document.querySelector('#view #dList')&&!document.querySelector('#view #dcar,#view .dcar-card,#view [data-action=dmode]')")
            l = await pg.evaluate(js(MIDE_JS), ['lista', T])
            R[f'info_{k}_lista'] = l
            # control: la frase del spec, palabra por palabra, está en la lista (6n.8 c: «Las palabras no cambian»)
            R[f'ok_control_{k}_en_la_lista'] = len(l) >= 1
            R[f'ok_{k}_lista_dentro'] = len(l) >= 1 and all(x['dentro'] for x in l)
            if W == 320:
                # spec 6n.8 c: a 320 px, en la lista de Deudas, 2 renglones como mucho…
                R[f'ok_{k}_lista_2_renglones_como_mucho_6n8c'] = len(l) >= 1 and all(1 <= x['renglones'] <= 2 for x in l)
                # …y «en cero.» / «at zero.» en el mismo renglón (rangos de texto de cada palabra). Falla con la v7.114 sin el espacio que no parte
                R[f'ok_{k}_lista_{par}_juntos_6n8c'] = len(l) >= 1 and all(juntas(x, JUNTAS[lang]) for x in l)
            else:
                # spec 6n.8 c: «A 360, 390 y 440 px […] sigue en un renglón» (6n.8 a)
                R[f'ok_{k}_lista_un_renglon'] = len(l) >= 1 and all(x['renglones'] == 1 for x in l)
                R[f'ok_{k}_lista_{par}_juntos_6n8c'] = len(l) >= 1 and all(juntas(x, JUNTAS[lang]) for x in l)
            # spec 6n.8 c: «y en la hoja de la deuda, sigue en un renglón», en los cuatro anchos
            toco = await pg.evaluate(js(MIDE_JS), ['toca', T]); await esperar(pg, 700)
            h = await pg.evaluate(js(MIDE_JS), ['hoja', T])
            R[f'info_{k}_hoja'] = h
            R[f'ok_control_{k}_en_la_hoja'] = bool(toco) and len(h) >= 1
            R[f'ok_{k}_hoja_un_renglon_6n8c'] = len(h) >= 1 and all(x['renglones'] == 1 and x['dentro'] and juntas(x, JUNTAS[lang]) for x in h)
            R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t65-p32', caso)
