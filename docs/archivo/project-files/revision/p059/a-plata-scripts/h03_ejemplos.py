"""H03 · «Datos de ejemplo»: cada ejemplo, en varios días, ¿cuadran Hoy, Tu plata, Tu mes, quincena, «Por día»?"""
import asyncio, json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _h import *
import h02_azar as H  # reusa chk (no corre main al importar: se protege abajo)
RELOJES = ['2026-11-02T10:00:00-06:00', '2026-11-15T23:59:30-06:00', '2026-11-16T00:00:30-06:00', '2026-11-30T10:00:00-06:00', '2027-02-28T10:00:00-06:00', '2026-12-31T23:59:00-06:00']
async def main(nueva):
    ctx, pg, errs = await nueva(est=est_base(), reloj=RELOJ)
    res = []
    for reloj in RELOJES:
        for k in ['base', 'cards', 'small', 'house', 'tight', 'split', 'cuotas']:
            for q in [None, 'mitad']:
                await pg.clock.set_fixed_time(reloj)
                await pg.evaluate("(k)=>{try{closeSheet(true)}catch(_){};loadDemo(k);}", k); await esperar(pg, 80)
                if q:
                    await pg.evaluate("()=>{const p=proS();p.q={on:true,a:Math.round(S.salary/2)};p.g=[{id:'z1',d:localISO(),a:150000,k:'otros',m:'',src:'mano'}];save(true)}")
                o = await leer_todo(pg)
                cur = await pg.evaluate("()=>S.cur||'₡'")
                b = H.chk(o, None, cur)
                res.append({'reloj': reloj, 'ej': k, 'q': q, 'bad': b, 'errs': list(errs), 'LN': o['js']['LN'], 'filas': [(f['n'], f['a']) for f in o['filas']], 'mp': o['js']['mp']})
                errs.clear()
    await ctx.close()
    malos = [r for r in res if r['bad'] or r['errs']]
    print('casos', len(res), 'malos', len(malos))
    for r in malos: print(json.dumps(r, ensure_ascii=False)[:1500])
asyncio.run(con_nav(main))
