# «Empezar» y «Ver con datos de ejemplo» siguen llevando adonde llevaban, en las tres opciones (y sin opción). Cada caso falla si el botón no está o no hace lo suyo.
import sys, asyncio, json
sys.path.insert(0, '/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad/maq-L/tools')
from escenas import *
async def main():
    out = []
    async with async_playwright() as p:
        for cl in ['', 'bienv-1', 'bienv-2', 'bienv-3', 'bienv-3 menos-texto']:
            for boton in ['onb-next', 'onb-demo']:
                b, ctx, pg, errs = await abrir(p, NUEVA, 390, 'light', 844, cl)
                await escena(pg, 'bienv0')
                n = await pg.locator('[data-action=%s]' % boton).count()
                if n:
                    await pg.locator('[data-action=%s]' % boton).first.click(); await pg.wait_for_timeout(900)
                r = await pg.evaluate("({onbStep:typeof onbStep==='undefined'?null:onbStep,onboarded:S.onboarded,demo:S.demo||null,debts:(S.debts||[]).length,h1:(document.querySelector('#view h1')||{}).textContent||''})")
                ok = (r['onbStep'] == 1 and r['onboarded'] is False) if boton == 'onb-next' else (r['onboarded'] is True and (r['demo'] or r['debts'] > 0))
                out.append({'clase': cl or '-', 'boton': boton, 'hay_boton': n, 'ok': bool(ok and n), 'estado': r, 'errores': errs})
                await b.close()
    for o in out: print(json.dumps(o, ensure_ascii=False))
    print('TODOS OK' if all(o['ok'] for o in out) else 'HAY FALLAS')
asyncio.run(main())
