"""Vuelve a abrir los estados guardados (dump) en varias versiones y compara lo que se ve. Uso: python redo.py dump.json salida.json app1 app2 ..."""
import asyncio, json, sys
sys.path.insert(0, '/tmp/claude-0/-home-user-Homecoming/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/rev')
from h1 import servir, JS_SNAP, JS_LOAD, JS_SEED, KEY, CH, gen
import random
from playwright.async_api import async_playwright
BASE = '/tmp/claude-0/-home-user-Homecoming/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/rev/'


async def main():
    dump = json.load(open(sys.argv[1])); out = sys.argv[2]; apps = sys.argv[3:]
    R = [{'k': x['k'], 'm': x['m'], 'hoy': x['hoy'], 'cuando': x['cuando']} for x in dump]
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CH)
        for app in apps:
            url = servir(BASE + app)
            ctx = await br.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica', reduced_motion='reduce', locale='es-CR')
            pg = await ctx.new_page()
            await pg.clock.set_fixed_time('2026-10-10T10:00:00-06:00')
            await pg.goto(url + '/manifest.webmanifest')
            st0, _ = gen(random.Random(1), 0)
            await pg.evaluate("([k,v])=>localStorage.setItem(k,v)", [KEY, json.dumps(st0, ensure_ascii=False)])
            await pg.goto(url + '/index.html')
            await pg.wait_for_function("()=>typeof monthPayments==='function'")
            for i, x in enumerate(dump):
                await pg.clock.set_fixed_time(x['hoy'] + 'T10:00:00-06:00')
                await pg.evaluate(JS_SEED, 5)
                await pg.evaluate(JS_LOAD, [KEY, json.dumps(x['S'], ensure_ascii=False)])
                o = await pg.evaluate(JS_SNAP)
                R[i][app] = {'T': o['parts']['debt'], 'B': round(x['S']['budget']), 'hint': (o.get('split') or {}).get('hint'), 'left': o['left'],
                             'rows': [(r['id'], r['dtm'], r['paid'], r['all'], r['fin'], r['gone'], r['plan'], r['paidTotal'], r['part'], r['amount']) for r in o['rows']],
                             'q': ({k: o['q'][k] for k in ('dA', 'dB', 's1', 's2', 'q1p', 'q2p')} if o.get('q') else None), 'qs': o.get('qs'), 'quinC': o.get('quinC'),
                             'tm': o['tm'], 'sheet': {k: (o.get('sheet') or {}).get(k) for k in ('pagaste', 'porpagar')}}
            await ctx.close()
        await br.close()
    json.dump(R, open(out, 'w'), ensure_ascii=False)

asyncio.run(main())
