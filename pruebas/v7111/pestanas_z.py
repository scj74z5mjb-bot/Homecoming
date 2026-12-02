"""v7111/pestanas_z.py · spec 6bj.5: las pestañas van por encima de todo lo de la página; las rayitas de la barra del ahorro ya no se pintan
encima («De.udas»).

Regla 12: la escribe un agente que no hizo el arreglo, desde el texto de 6bj.5 («cuando la barra de “Ahorro de emergencia” queda detrás de
las pestañas, sus rayitas de 1, 2 y 3 meses (z-index 1) se pintan encima … se comprobó con elementsFromPoint (la barra sale encima del botón
de la pestaña)»; «las pestañas van por encima de todo lo de la página, y debajo de la sombra, las hojas, el recorrido y los avisos»).
De la app se usa lo que ya usaban las pruebas de v7100 para LLEGAR (datos de ejemplo, las pestañas, Progreso) y para LEER: .tabs (las
pestañas), #view (la página), la tarjeta del ahorro (la sección que tiene «Agregué», [data-action=fund][data-k=add]) y #sheet.

Datos de ejemplo (loadDemo('base'): ahorro con la barra y sus marcas), todos los recorridos vistos, a 320 × 568, 390 × 844 y 440 × 956, de
día y de noche. En Progreso se baja la página de 8 en 8 px, de arriba al final, con puntos sobre las pestañas cada 6 px de ancho y a 3
alturas; y donde la tarjeta del ahorro pasa por detrás de las pestañas, de 2 en 2 px con un punto por píxel de ancho (las rayitas son finas):
  · ok_*_pestanas_encima      en todos los puntos y todas las posiciones, lo de más arriba (elementsFromPoint[0]) es de las pestañas
  · ok_control_*_ahorro_detras  en alguna posición, algo de la tarjeta del ahorro con z-index propio (las rayitas: 6bj.5 dice z-index 1)
                              está debajo de esos puntos: la prueba llega al caso del error (si no, no probaría nada)
  · ok_*_hoja_encima          con «Agregué» (una hoja) abierta, en ningún punto de las pestañas lo de más arriba es de las pestañas (la
                              sombra y la hoja van encima, 6bj.5)
  · ok_*_sin_errores          ni errores de consola ni pageerror
Falla con f5808fe1 (la v7.111 sin 6bj.5: las rayitas salen encima de «Deudas») y pasa con 78ea61ed.
Solo Chromium; no comprobado en iPhone (donde se vio, en una captura).

Uso (desde pruebas/):  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python v7111/pestanas_z.py [carpeta-de-la-app]     (sin nada: ../app)     Z_COMBOS=440_light_es elige
Un JSON y termina con assert.
"""
import os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v7100'))
sys.path.insert(0, os.path.join(AQUI, '..'))
from _v7100 import abrir, base_vacia, ejemplo, ir, ok, correr, combos, TIPS_TODOS  # noqa: E402
from _comun import esperar  # noqa: E402

TAM = [(320, 568), (390, 844), (440, 956)]
TEMAS = ['light', 'dark']

BARRIDO = r"""async (paso)=>{const tb=document.querySelector('.tabs');if(!tb)return {tabs:false};
  const add=document.querySelector('#view [data-action=fund][data-k=add]');const fund=add?(add.closest('section')||add.closest('.card')):null;
  const desc=e=>e?(e.tagName+(e.id?'#'+e.id:'')+(e.className&&typeof e.className==='string'&&e.className?'.'+e.className.trim().split(/\s+/)[0]:'')):null;
  // z-index propio del elemento o de su ::before/::after (elementsFromPoint devuelve el elemento cuando se toca su ::before/::after)
  // K344 (2 dic): en la v8 la barra es una pastilla flotante con esquinas redondas (6v8 «Vidrio con crema», tabla fila 1), no de borde a borde:
  // los puntos van solo dentro de su forma (su caja menos las esquinas de su border-radius). Lo de fuera de la pastilla es la página y no cuenta
  const enBarra=(r,x,y)=>{const q=getComputedStyle(tb);const rad=Math.min(parseFloat(q.borderTopLeftRadius)||0,r.height/2,r.width/2);
    if(x<r.left+1||x>r.right-1||y<r.top+1||y>r.bottom-1)return false;const cx=Math.min(Math.max(x,r.left+rad),r.right-rad),cy=Math.min(Math.max(y,r.top+rad),r.bottom-rad);
    return Math.hypot(x-cx,y-cy)<=rad-1};
  const zPropio=e=>[null,'::before','::after'].some(p=>getComputedStyle(e,p).zIndex!=='auto');
  const max=Math.max(0,document.documentElement.scrollHeight-innerHeight);const malos=[];let detras=0,posiciones=0,puntos=0;
  const espera=()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));
  // toda la página de 8 en 8 px con puntos cada 6 px; y donde la tarjeta del ahorro pasa por detrás de las pestañas, de 2 en 2 px con un
  // punto por píxel de ancho (las rayitas miden 1 o 2 px)
  const ys0=[];for(let y=0;y<=max+paso;y+=paso)ys0.push(Math.min(y,max));
  if(fund){window.scrollTo(0,0);await espera();const t0=fund.getBoundingClientRect().top,b0=fund.getBoundingClientRect().bottom,tr=tb.getBoundingClientRect();
    for(let y=Math.max(0,t0-tr.bottom);y<=Math.min(max,b0-tr.top);y+=2)ys0.push(-1-y);}
  for(const y0 of ys0){const fino=y0<0;const y=fino?-1-y0:y0;window.scrollTo(0,y);await espera();posiciones++;
    const r=tb.getBoundingClientRect();const ys=[r.top+3,(r.top+r.bottom)/2,r.bottom-3];
    for(let x=fino?0.5:3;x<innerWidth-0.5;x+=fino?1:6)for(const yy of ys){if(yy<0||yy>=innerHeight)continue;if(!enBarra(r,x,yy))continue;puntos++;
      const els=document.elementsFromPoint(x,yy);const top=els[0];
      if(!top||!tb.contains(top))malos.push({scroll:Math.round(scrollY),x,y:Math.round(yy),arriba:desc(top),del_ahorro:!!(fund&&top&&fund.contains(top))});
      if(fund&&els.some(e=>fund.contains(e)&&e!==fund&&zPropio(e)))detras++;}}
  window.scrollTo(0,0);
  return {tabs:true,fund:!!fund,posiciones,puntos,detras,malos:malos.slice(0,8),n_malos:malos.length,max}}"""

HOJA = r"""()=>{const tb=document.querySelector('.tabs');const sh=document.getElementById('sheet');if(!tb)return {tabs:false};
  const r=tb.getBoundingClientRect();const out=[];let n=0;
  const q=getComputedStyle(tb);const rad=Math.min(parseFloat(q.borderTopLeftRadius)||0,r.height/2,r.width/2);   // K344: solo dentro de la pastilla (ver BARRIDO)
  const enBarra=(x,y)=>{if(x<r.left+1||x>r.right-1)return false;const cx=Math.min(Math.max(x,r.left+rad),r.right-rad),cy=Math.min(Math.max(y,r.top+rad),r.bottom-rad);return Math.hypot(x-cx,y-cy)<=rad-1};
  for(let x=3;x<innerWidth-2;x+=12)for(const yy of [r.top+3,(r.top+r.bottom)/2]){if(!enBarra(x,yy))continue;n++;const e=document.elementFromPoint(x,yy);if(e&&tb.contains(e))out.push({x,y:Math.round(yy)})}
  return {tabs:true,abierta:!!sh&&sh.classList.contains('open'),n,de_pestanas:out.slice(0,6),n_de_pestanas:out.length}}"""


async def caso(b):
    R = {'errores': []}
    for W, H, tema, lang in combos(var='Z_COMBOS', idiomas=('es',), temas=TEMAS, tamanos=TAM):
        k = f'{W}_{tema}_{lang}'
        ctx, pg, errs = await abrir(b, W, H, base_vacia(lang), tema, lang)
        try:
            await ejemplo(pg, tips=TIPS_TODOS)
            await ir(pg, 'progress'); await esperar(pg, 2500)   # que terminen de rodar los números y de llenarse la barra
            v = await pg.evaluate(BARRIDO, 8)
            R[f'info_{k}_barrido'] = {x: v.get(x) for x in ('posiciones', 'puntos', 'detras', 'n_malos', 'max')}
            ok(R, f'control_{k}_ahorro_detras', v.get('fund') and v.get('detras', 0) > 0, v)
            ok(R, f'{k}_pestanas_encima', v.get('tabs') and v.get('puntos', 0) > 0 and v.get('n_malos', 1) == 0, v.get('malos'))
            await pg.evaluate("()=>{const a=document.querySelector('#view [data-action=fund][data-k=add]');a.scrollIntoView({block:'center'})}")
            await esperar(pg, 300)
            await pg.click('#view [data-action=fund][data-k=add]'); await esperar(pg, 800)
            h = await pg.evaluate(HOJA)
            ok(R, f'{k}_hoja_encima', h.get('abierta') and h.get('n_de_pestanas', 1) == 0, h)
        finally:
            ok(R, f'{k}_sin_errores', not errs, errs[:3])
            R['errores'] += errs[:3]
            await ctx.close()
    return R


if __name__ == '__main__':
    import asyncio
    asyncio.run(correr([('pestanas_z', caso)], 'v7111/pestanas_z'))
