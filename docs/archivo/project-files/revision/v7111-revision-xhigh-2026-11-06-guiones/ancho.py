"""Revisión v7.111 · la tarjeta «Tus intereses», la fila «Historial de pagos» y las filas del ahorro a 320 px, con los números más largos de tarjeta.py, en ES y EN.
Mide: nada se sale de la tarjeta (scrollWidth), el monto y el rótulo de cada fila no se tapan. Uso: python ancho.py ESTADOS.json"""
import asyncio, json, sys
from playwright.async_api import async_playwright
from base import *

JS = r"""()=>{tab='progress';render(true);const out=[];
 ['#intCard','#fundProg','#paysRow','#stkCard'].forEach(s=>{const c=document.querySelector('#view '+s);if(!c)return;
  const bad=[];c.querySelectorAll('.runway,.door').forEach(r=>{const a=r.firstElementChild,b=r.querySelector('strong,.val');if(!a||!b)return;const A=a.getBoundingClientRect(),B=b.getBoundingClientRect();
   if(A.right>B.left+0.5&&A.bottom>B.top+0.5&&B.bottom>A.top+0.5)bad.push((r.innerText||'').replace(/\s+/g,' ').slice(0,60));});
  out.push({s,sw:c.scrollWidth,cw:c.clientWidth,right:Math.round(c.getBoundingClientRect().right),vw:innerWidth,tapa:bad});});
 return out;}"""

async def main():
    E = json.load(open(sys.argv[1]))
    E.sort(key=lambda o: -max(len((o['card'] or {}).get('big') or ''), len((o['sheet'] or {}).get('save') or '')))
    sel = E[:12]
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CH)
        malo = 0; n = 0
        for lang in ('es', 'en'):
            ctx, pg, e = await abrir(br, servir(V111), lang=lang, W=320, H=700)
            for o in sel:
                S = dict(o['S']); S['lang'] = lang
                await cargar(pg, S, o['hoy'])
                r = await pg.evaluate(JS)
                for x in r:
                    n += 1
                    if x['sw'] > x['cw'] + 1 or x['right'] > x['vw'] or x['tapa']:
                        malo += 1; print(lang, o['k'], o['hoy'], x)
            print(lang, 'errores', e[:3])
            await ctx.close()
        await br.close()
    print('medidas', n, 'con problema', malo, '| montos más largos:', [ (o['card'] or {}).get('big') for o in sel[:3]], [o['sheet']['save'] for o in sel[:3]])

asyncio.run(main())
