"""Revisión v7.111 · el ahorro −₡1 que queda (un pago con céntimos, plan = solo el mínimo): f5Base redondea lo pagado (own = Math.round(Σ total))
y el medio colón de más cuenta como «pagado de más». Prueba: la misma copia de corto.py, y otra que además usa cents(Σ total) en vez de Math.round.
Uso: python redondeo.py ESTADOS.json"""
import asyncio, json, sys
from playwright.async_api import async_playwright
from base import *

JS = r"""()=>{const a=f5Base.toString(),m=minVsPlan.toString();
 const mk=(src,tag)=>{window['__f'+tag]=eval('('+src.replace(/^function f5Base/,'function')+')');return eval('('+m.replace('E=Q.q?Q.E:ds','E=Q.q?__f'+tag+'(ds,S.budget,S.method):ds').replace(/^function minVsPlan/,'function')+')');};
 const b1=a.replace('sp.short?0:','sp.short?dueMin(d):'),b2=b1.replace('own=Math.round(monthRegular(d).reduce((t,p)=>t+(+p.total||0),0))','own=cents(monthRegular(d).reduce((t,p)=>t+(+p.total||0),0))');
 if(b1===a||b2===b1)return {err:1};
 return {V:minVsPlan(),V1:mk(b1,'1')(),V2:mk(b2,'2')()};}"""

async def main():
    E = json.load(open(sys.argv[1]))
    sel = [o for o in E if o['fn']['V'] and not o['fn']['V']['never'] and o['fn']['V']['save'] < 0]
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CH)
        ctx, pg, e = await abrir(br, servir(V111))
        n = {'cambia con cents': 0, 'estados': 0}
        for o in sel:
            await cargar(pg, o['S'], o['hoy'])
            print(o['k'], o['hoy'], json.dumps(await pg.evaluate(JS), ensure_ascii=False))
        # control: ¿cuántos de los 1,800 cambian con cents(Σ total)?
        for o in E:
            await cargar(pg, o['S'], o['hoy'])
            r = await pg.evaluate(JS)
            n['estados'] += 1
            if r['V1'] != r['V2']:
                n['cambia con cents'] += 1
                if n['cambia con cents'] <= 6: print('   cambia', o['k'], o['hoy'], json.dumps({k: (v and {kk: v.get(kk) for kk in ('A', 'B', 'save', 'mA', 'mB')}) for k, v in r.items()}, ensure_ascii=False))
        print(n)
        await ctx.close(); await br.close()

asyncio.run(main())
