"""Medianoche: (a) un gasto anotado a las 23:30 de Costa Rica queda con la fecha del teléfono (no la de UTC); (b) Hoy cambia de fecha sola al pasar la medianoche
con la app abierta; (c) al cruzar el 31 dic → 1 ene con la app abierta, «Hoy es…» y la cajita de días se ponen al día."""
import json, sys
sys.path.insert(0, '/tmp/claude-0/p059/c')
from _base import *
async def main(b):
    out = {}
    est = V.est_base(grp=V.grp_de(V.MAQUETA_A))
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, locale='es-CR', timezone_id='America/Costa_Rica', service_workers='block', reduced_motion='reduce')
    pg = await ctx.new_page(); errs = []; V.vigilar(pg, errs)
    await pg.clock.install(time='2026-12-31T23:59:30-06:00')
    await V.poner(pg, est)
    g = await pg.evaluate("(()=>{const x=proAdd(1500,'comida','PRUEBA','mano');return x.d})()")
    out['gasto_2359_d'] = g
    out['antes'] = await pg.evaluate("document.querySelector('#view .lead')?.innerText")
    out['antes_lastDay'] = await pg.evaluate("typeof lastDay!=='undefined'?lastDay:null")
    await pg.clock.run_for(60000)
    await pg.wait_for_timeout(300)
    out['despues'] = await pg.evaluate("document.querySelector('#view .lead')?.innerText")
    out['localISO_despues'] = await pg.evaluate("localISO()")
    out['errores'] = errs[:3]
    await ctx.close()
    print(json.dumps(out, ensure_ascii=False, indent=1))
correr(main)
