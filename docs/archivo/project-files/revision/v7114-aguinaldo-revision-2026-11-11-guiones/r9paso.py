"""Revisión · 6bn.8: en Hoy, el paso del aguinaldo va primero del 1 nov al 20 dic (sin el monto de este año). Vieja contra nueva.
Uso: python3 r9paso.py <app_vieja> <app_nueva>"""
import sys, json, asyncio, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r9base import *
async def main():
    bv, bn = servir(sys.argv[1]), servir(sys.argv[2])
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])
        pg, errs = await nueva(br)
        for hoy in ('2026-10-31', '2026-11-01', '2026-11-15', '2026-12-20', '2026-12-21'):
            for agu, ay in ((0, None), (600000, 2025), (600000, 2026)):
                est = estado([deuda('c', 'Tarjeta', 'card', 104500, 10000, 20, apr=0)], [], essentials=0, aguinaldo=agu, budget=10000, dismissed={})
                if ay: est['aguiYear'] = ay
                fila = {'hoy': hoy, 'agui': agu, 'anio': ay}
                for nm, b in (('vieja', bv), ('nueva', bn)):
                    await cargar(pg, b, hoy, est)
                    fila[nm] = await pg.evaluate("()=>({lista:stepsList().map(x=>x.k),cont:setupDone(),hoy:(()=>{const v=document.getElementById('view');const e=v.querySelector('[data-action=agui-step],.steps,.step');return e?e.innerText.replace(/\\s+/g,' ').slice(0,80):null})()})")
                print(json.dumps(fila, ensure_ascii=False), flush=True)
        print('errores', [e for e in errs if 'favicon' not in e and '404' not in e])
        await br.close()
asyncio.run(main())
