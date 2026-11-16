"""Sonda: carga un estado en una o varias versiones, con el reloj fijo, corre pasos y lee lo que se ve.
Uso: python probe.py caso.json   (caso: {"apps":[...], "hoy":"2026-10-10", "S":{...}, "pasos":[["js","..."],["pay",id,total|null,fecha|null,todo],["leer"]]})
"""
import asyncio, json, sys, random
sys.path.insert(0, '/tmp/claude-0/-home-user-Homecoming/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/rev2')
from h1 import servir, JS_SNAP, JS_PAY, JS_LOAD, JS_SEED, KEY, CH, gen
from playwright.async_api import async_playwright

BASE = '/tmp/claude-0/-home-user-Homecoming/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/rev2/'


def resumen(o):
    r = {'rows': [(x['id'], 'OK' if x['paid'] else 'pend', x['amount'], x['part'], x['paidTotal'], x['plan'], 'all' if x['all'] else '', 'fin' if x['fin'] else '', 'clears' if x['clears'] else '') for x in o['rows']],
         'T': o['parts']['debt'], 'pm': o['parts']['pm'], 'left': o['left'], 'hoy': o['hoy'], 'tm': o['tm'], 'tmTot': o['tmTot'], 'top': o['top'],
         'sheet': o.get('sheet'), 'split': o.get('split'), 'q': ({k: o['q'][k] for k in ('dA', 'dB', 's1', 's2', 'q1', 'q2', 'q1p', 'q2p')} if o.get('q') else None), 'qs': o.get('qs'),
         'eng': {k: o['eng'][k] for k in ('mode', 'ids', 'bud', 'short', 'alloc', 'amin', 'regX')}, 'yi': o.get('yi'),
         'balances': {d['id']: d['balance'] for d in o['S']['debts']}}
    return r


async def correr(caso):
    out = {}
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CH)
        for app in caso['apps']:
            url = servir(BASE + app)
            ctx = await br.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica', reduced_motion='reduce', locale='es-CR')
            pg = await ctx.new_page()
            errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)[:300]))
            await pg.clock.set_fixed_time(caso['hoy'] + 'T10:00:00-06:00')
            await pg.goto(url + '/manifest.webmanifest')
            await pg.evaluate("([k,v])=>localStorage.setItem(k,v)", [KEY, json.dumps(caso['S'], ensure_ascii=False)])
            await pg.goto(url + '/index.html')
            await pg.wait_for_function("()=>typeof monthPayments==='function'")
            await pg.wait_for_timeout(300)
            await pg.evaluate(JS_SEED, 77)
            res = []
            for st in caso.get('pasos', [['leer']]):
                if st[0] == 'leer':
                    res.append(resumen(await pg.evaluate(JS_SNAP)))
                elif st[0] == 'pay':
                    res.append({'pay': await pg.evaluate(JS_PAY, st[1:5])})
                    await pg.wait_for_timeout(350)
                elif st[0] == 'js':
                    res.append({'js': await pg.evaluate(st[1])})
                elif st[0] == 'reloj':
                    await pg.clock.set_fixed_time(st[1] + 'T10:00:00-06:00')
                    S = await pg.evaluate("()=>JSON.stringify(S)")
                    await pg.evaluate(JS_LOAD, [KEY, S])
                elif st[0] == 'cargar':
                    await pg.evaluate(JS_LOAD, [KEY, json.dumps(st[1], ensure_ascii=False)])
            out[app] = {'res': res, 'errs': errs}
            await ctx.close()
        await br.close()
    return out

if __name__ == '__main__':
    caso = json.load(open(sys.argv[1]))
    print(json.dumps(asyncio.run(correr(caso)), ensure_ascii=False, indent=1))
