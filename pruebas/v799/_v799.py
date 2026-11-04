"""_v799.py · lo que comparten las pruebas de la v7.99 (spec «## 6aw» y «## 6ax»). No es una prueba.

Regla 12: la escribió un agente que NO construye la v7.99, desde el texto de 6aw y 6ax (y de 6v para saber qué es una pantalla), sin leer el
código nuevo de app/index.html. De la app se usa solo lo que ya existía para LLEGAR y para LEER: S, save(), render(), tab, closeSheet(),
shPay, shExtra, shYearly, shBgGroup, shBgSplit, shDebt, I18N, #sheet, #sheetBody, los campos que la hoja dibuja (se buscan en la pantalla)
y los data-action de sus botones. El estado y las páginas salen de pruebas/v790/_v790.py (reloj fijo 28 oct 2026, reducir movimiento).

La app se elige con el primer argumento (carpeta o index.html), o con APP=..., como en lista6l/_comun.py.
"""
import asyncio, json, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v790'))
sys.path.insert(0, os.path.join(AQUI, '..', 'v780'))
from _v790 import (abrir, esperar, ok, resultado, correr, est, deuda, CHROME, FUENTE, LETRA, async_playwright)  # noqa: E402,F401

# 6aw.5 e: se mide a 320, 390 y 440, de día y de noche, en español y en inglés
TAMANOS = [(320, 568), (390, 844), (440, 956)]
TEMAS = ['light', 'dark']
IDIOMAS = ['es', 'en']
# El teclado simulado: 378 px a 440 × 956 (6aw.5 b). A 390 y 320 el spec no da número: se usa el alto típico del teclado de esos iPhone.
TECLADO = {440: 378, 390: 336, 320: 260}


def estado(lang='es'):
    """El de _v790.est (PRO prendido, grupos de la maqueta A, lo básico ₡800,000) más una segunda deuda (para cambiar la deuda en
    «Anotar un pago extra») y un gasto del año."""
    e = est(lang)
    e['debts'] = [deuda('d1', 'Tarjeta BAC', 'card', 300000, 25000, 15), deuda('d2', 'Préstamo', 'loan', 900000, 60000, 5, apr=18)]
    e['yearly'] = [{'id': 'y1', 'name': 'Marchamo', 'amount': 120000, 'month': 12}]
    return e


# ---------------------------------------------------------------- las hojas de 6aw.5 a (hoja = no es pantalla, tiene campos)
# nombre: (cómo se abre, el campo de monto, el monto que se escribe)
HOJAS = {
    'ya_pague': ("()=>{tab='today';render(true);shPay('d1')}", '#pTotal', '15000'),
    'pago_extra': ("()=>{tab='debts';render(true);shExtra()}", '#xAmt', '15000'),
    'gasto_del_ano': ("()=>{tab='savings';render(true);shYearly()}", '#yAmt', '15000'),
    'grupo_casa': ("()=>{tab='savings';render(true);shBgGroup('casa')}", '#bgAmt', '15000'),
}
# pantallas (6v) con campos
PANTALLAS = {
    'bgsplit': ("()=>{tab='savings';render(true);shBgSplit()}", '#bgA_casa', '1'),
    'deuda': ("()=>{tab='debts';render(true);shDebt('d1')}", None, '1'),
}

LEER = """()=>{const s=document.getElementById('sheet');if(!s)return null;const r=s.getBoundingClientRect();
  const b=document.getElementById('sheetBody');const h=b&&b.querySelector('h3');
  return {abierta:s.classList.contains('open'),full:s.classList.contains('full'),top:Math.round(r.top*10)/10,bottom:Math.round(r.bottom*10)/10,
    alto:Math.round(r.height*10)/10,titulo:h?h.textContent.trim().slice(0,60):'',H:innerHeight,W:innerWidth,st:s.scrollTop}}"""


async def leer(pg):
    return await pg.evaluate(LEER)


async def cerrar(pg):
    await pg.evaluate("()=>{try{for(let i=0;i<4;i++)closeSheet(true)}catch(e){}}"); await esperar(pg, 300)


async def abrir_hoja(pg, js, espera=650):
    await cerrar(pg)
    await pg.evaluate(js); await esperar(pg, espera)
    return await leer(pg)


# ---------------------------------------------------------------- arrastrar con el dedo (TouchEvent en #sheet, como v781test c06)
ARRASTRAR = """async ([dy,soltar])=>{const sh=document.getElementById('sheet');if(!sh)return null;
  const r=sh.getBoundingClientRect();const x=Math.round(r.left+r.width/2),y=Math.round(Math.max(2,r.top)+14);
  const wait=ms=>new Promise(res=>setTimeout(res,ms));const n=10;
  const mk=yy=>new Touch({identifier:7,target:sh,clientX:x,clientY:yy,pageX:x,pageY:yy,screenX:x,screenY:yy,radiusX:2,radiusY:2,force:1});
  const ev=(type,yy,fin)=>{const t=mk(yy);return new TouchEvent(type,{bubbles:true,cancelable:true,composed:true,touches:fin?[]:[t],targetTouches:fin?[]:[t],changedTouches:[t]})};
  sh.dispatchEvent(ev('touchstart',y));
  for(let i=1;i<=n;i++){await wait(20);sh.dispatchEvent(ev('touchmove',y+dy*i/n))}
  await wait(40);const medio=sh.getBoundingClientRect().top;
  if(soltar)sh.dispatchEvent(ev('touchend',y+dy,true));
  return {x,y,top_con_el_dedo:Math.round(medio*10)/10}}"""


async def arrastrar(pg, dy=200, espera=900):
    """Un dedo baja dy px desde 14 px debajo del borde de arriba de la hoja y se suelta. Devuelve dónde estaba la hoja con el dedo abajo."""
    info = await pg.evaluate(ARRASTRAR, [dy, True])
    await esperar(pg, espera)
    return info


# ---------------------------------------------------------------- el teclado simulado (6aw.5 b): un visualViewport falso
TECLADO_INIT = r"""(()=>{
  const real=window.visualViewport;
  class VV extends EventTarget{
    constructor(){super();this._h=null;this._s=1;this._o=0;this.onresize=null;this.onscroll=null}
    get height(){return this._h==null?window.innerHeight/this._s:this._h}
    get width(){return window.innerWidth/this._s}
    get offsetTop(){return this._o} get offsetLeft(){return 0} get pageTop(){return this._o+(window.scrollY||0)} get pageLeft(){return 0}
    get scale(){return this._s}
    dispatchEvent(e){const r=super.dispatchEvent(e);const f=this['on'+e.type];if(typeof f==='function')try{f.call(this,e)}catch(x){setTimeout(()=>{throw x})}return r}
  }
  const vv=new VV();
  try{Object.defineProperty(window,'visualViewport',{configurable:true,get:()=>vv})}catch(e){}
  // __teclado(px, off): abre un teclado de px (0 = lo cierra); con off, lo visible está corrido off px hacia abajo (offsetTop, como cuando
  // Safari de iOS corre lo visible al tocar un campo): alto innerHeight − px, y el teclado empieza en off + alto.
  // __zoom(s): acercar con dos dedos (el alto visible se divide entre s)
  window.__teclado=(px,off)=>{vv._s=1;vv._o=px>0?(off||0):0;vv._h=px>0?window.innerHeight-px:null;vv.dispatchEvent(new Event('resize'));if(off)vv.dispatchEvent(new Event('scroll'))};
  window.__zoom=s=>{vv._s=s;vv._o=0;vv._h=null;vv.dispatchEvent(new Event('resize'));vv.dispatchEvent(new Event('scroll'))};
  window.__vv_falso=()=>window.visualViewport===vv;
})();"""

# el botón principal (6aw.2 b): la primera fila de botones que se ve y tiene un botón lleno (.btn sin .soft); el botón es ese
BOTON = """()=>{const s=document.getElementById('sheet');if(!s)return null;
  const vis=e=>{const r=e.getBoundingClientRect(),q=getComputedStyle(e);return r.width>2&&r.height>2&&q.display!=='none'&&q.visibility!=='hidden'&&+q.opacity>0};
  let c=null;for(const f of s.querySelectorAll('.btnrow')){if(!vis(f))continue;const x=[...f.querySelectorAll('button.btn:not(.soft)')].filter(vis)[0];if(x){c=x;break}}
  if(!c)return null;const r=c.getBoundingClientRect();const cx=r.left+r.width/2,cy=r.top+r.height/2;
  let encima=null;if(cy>=0&&cy<innerHeight){const el=document.elementFromPoint(cx,cy);encima=el?(c.contains(el)?'el_boton':(el.id||el.tagName)+'.'+String(el.className).split(' ')[0]):null}
  const f=c.closest('.btnrow').getBoundingClientRect();
  return {texto:c.textContent.trim().slice(0,40),accion:c.getAttribute('data-action'),top:Math.round(r.top*10)/10,bottom:Math.round(r.bottom*10)/10,encima,
    fila_top:Math.round(f.top*10)/10,fila_bottom:Math.round(f.bottom*10)/10}}"""

CAMPO = """(sel)=>{const e=document.activeElement;const c=sel?document.querySelector(sel):e;if(!c)return null;const r=c.getBoundingClientRect();
  const cx=r.left+Math.min(20,r.width/2),cy=r.top+r.height/2;let encima=null;
  if(cy>=0&&cy<innerHeight){const el=document.elementFromPoint(cx,cy);encima=el?(el===c||c.contains(el)?'el_campo':(el.id||el.tagName)+'.'+String(el.className).split(' ')[0]):null}
  return {id:c.id,foco:document.activeElement===c,top:Math.round(r.top*10)/10,bottom:Math.round(r.bottom*10)/10,encima}}"""


def cerca(a, b, tol=1.0):
    return a is not None and b is not None and abs(a - b) <= tol


async def nueva(b, W, H, tema='light', lang='es', teclado=False, est_=None):
    """Una página con la app y el estado de estado(lang); con teclado=True, el visualViewport falso puesto antes de cargar."""
    if teclado:
        import _v790
        viejo = list(_v790.EXTRA_INIT)
        _v790.EXTRA_INIT[:] = viejo + [TECLADO_INIT]
        try:
            return await abrir(b, W, H, est_ if est_ is not None else estado(lang), tema=tema, lang=lang)
        finally:
            _v790.EXTRA_INIT[:] = viejo
    return await abrir(b, W, H, est_ if est_ is not None else estado(lang), tema=tema, lang=lang)


def combos():
    """Los 12 (3 tamaños × día/noche × ES/EN). V799_COMBOS=440_light_es,320_dark_en corre solo esos (para probar la prueba; no para dar por buena una versión)."""
    elegir = [x for x in os.environ.get('V799_COMBOS', '').split(',') if x]
    for W, H in TAMANOS:
        for tema in TEMAS:
            for lang in IDIOMAS:
                if not elegir or f'{W}_{tema}_{lang}' in elegir:
                    yield W, H, tema, lang


def correr_uno(nombre, fn):
    asyncio.run(correr([(nombre, fn)], 'v799/' + nombre))
