# Hueco 2 (spec 8c): F5 A y la fecha con una deuda quitada que tiene un pago este mes.
# La fecha es el mes m-1+sh desde el mes de hoy (monthsLabel). Fase 1 (14 oct): se lee «Cuánto va a cada deuda» (monthPayments) y «Terminás todo en unos N meses».
# Fase 2 (14 oct): se paga con «Ya pagué» justo lo que dice «Cuánto va a cada deuda»; la fecha no tiene que moverse (F3).
# Fase 3 (3 nov): mismo estado; si se pagó lo planeado, la fecha no cambia y N baja en 1 (F4).
# Control: lo mismo sin la deuda quitada.
import asyncio, os, sys, json, re, random, threading, functools, shutil, tempfile
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright
APP = os.path.abspath(os.environ['APP']); CARPETA = tempfile.mkdtemp(prefix='quit-')
shutil.copytree(os.path.dirname(APP), CARPETA, dirs_exist_ok=True); shutil.copyfile(APP, os.path.join(CARPETA, 'index.html'))
KEY = re.search(r"const KEY='([^']+)'", open(APP, encoding='utf8').read()).group(1)
class H(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
while True:
    port = random.randint(20000, 60000)
    try: srv = ThreadingHTTPServer(('127.0.0.1', port), functools.partial(H, directory=CARPETA)); break
    except OSError: continue
threading.Thread(target=srv.serve_forever, daemon=True).start(); BASE = f'http://127.0.0.1:{port}'
def deuda(id, name, type, bal, mn, apr): return {'id': id, 'onb': False, 'name': name, 'type': type, 'balance': bal, 'apr': apr, 'min': mn, 'due': 15, 'ins': 0}
def estado(debts, pays, bud, met):
    return {'lang': 'es', 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 900000, 'hours': 173, 'essentials': 400000, 'payday': 30, 'budget': bud, 'method': met,
            'planDone': True, 'debts': debts, 'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'aguinaldo': 0, 'payments': pays, 'toured': True, 'tips': {'today': True, 'debts': True, 'money': True, 'pro': True, 'progress': True, 'progress2': True}}
LEE = "()=>{const P=plan(),mp=monthPayments(),e=planEndQ(S.debts,S.budget,S.method,P,mp);const t=document.querySelector('#planCard');return {rows:mp.map(x=>[x.d.id,x.amount,!!x.paid]),m:e.m,sh:e.sh,q:e.q,txt:t?t.innerText.replace(/\\s+/g,' ').trim():''}}"
async def leer(b, st, cuando):
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica'); pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.clock.install(time=cuando + 'T10:00:00-06:00'); await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(st)]); await pg.goto(BASE + '/index.html'); await pg.wait_for_timeout(500)
    await pg.click('#nav [data-tab=debts]'); await pg.wait_for_timeout(300)
    r = await pg.evaluate(LEE); n = re.search(r'Terminás todo en unos (\d+) meses', r['txt']); r['n'] = int(n.group(1)) if n else None; r['errs'] = errs; await ctx.close(); return r
def mes_fin(ym, n):  # ym 'AAAA-MM' es el mes 1
    y, m = map(int, ym.split('-')); k = m - 1 + n - 1; return '%04d-%02d' % (y + k // 12, k % 12 + 1)
async def escenario(b, nombre, deudas, quitado, bud, met):
    ps = [dict(id='pc', debt='c', name='Préstamo Chico', date='2026-10-03', total=quitado, interest=396 if quitado == 40000 else 0, ins=0, extra=False)] if quitado else []
    r1 = await leer(b, estado(deudas, ps, bud, met), '2026-10-14')
    hoy = [dict(d) for d in deudas]; ps2 = list(ps)
    for id, monto, pagado in r1['rows']:
        if id == 'c' or monto <= 0 or pagado: continue
        d = next(x for x in hoy if x['id'] == id); it = round(d['balance'] * d['apr'] / 1200)
        d['balance'] = max(0, d['balance'] - max(0, monto - it)); ps2.append(dict(id='p' + id, debt=id, date='2026-10-14', total=monto, interest=it, ins=0, extra=False))
    r2 = await leer(b, estado(hoy, ps2, bud, met), '2026-10-14')
    r3 = await leer(b, estado(hoy, ps2, bud, met), '2026-11-03')
    out = dict(caso=nombre, cuanto_va=r1['rows'], oct_antes=[r1['n'], mes_fin('2026-10', r1['m'] + r1['sh'])], oct_pagado=[r2['n'], mes_fin('2026-10', r2['m'] + r2['sh'])], nov=[r3['n'], mes_fin('2026-11', r3['m'] + r3['sh'])], q=[r1['q'], r2['q'], r3['q']], errs=r1['errs'] + r2['errs'] + r3['errs'])
    out['F3'] = out['oct_antes'][1] == out['oct_pagado'][1]; out['F4'] = out['nov'][1] == out['oct_pagado'][1]
    print(json.dumps(out, ensure_ascii=False)); return out
async def main():
    A = deuda('a', 'Tarjeta', 'card', 200000, 20000, 36); Bq = deuda('b', 'Préstamo', 'loan', 900000, 40000, 24)
    res = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        for q in [10000, 25000, 40000]:
            res.append(await escenario(b, f'quitada con ₡{q} pagados este mes', [A, Bq], q, 100000, 'snowball'))
        res.append(await escenario(b, 'control sin quitada', [A, Bq], 0, 100000, 'snowball'))
        # la misma deuda chica pagada entera este mes (₡40,000 con su interés): (i) se deja en ₡0, (ii) se quita
        Cq = dict(deuda('c', 'Préstamo Chico', 'loan', 0, 10000, 12)); res.append(await escenario(b, 'Préstamo Chico pagado entero y dejado en ₡0', [A, Bq, Cq], 40000, 100000, 'snowball'))
        res.append(await escenario(b, 'Préstamo Chico pagado entero y quitado', [A, Bq], 40000, 100000, 'snowball'))
        await b.close()
    print('RESUMEN', [(r['caso'], 'F3' if r['F3'] else 'F3 FALLA', 'F4' if r['F4'] else 'F4 FALLA') for r in res])
    # agregado por App (15 oct, spec 8d.1): que falle de verdad. F3 y F4 en todos, y quitar la deuda pagada da la misma fecha que dejarla en ₡0
    assert all(r['F3'] and r['F4'] and not r['errs'] for r in res), 'F3/F4 o errores'
    assert res[4]['oct_antes'] == res[5]['oct_antes'] and res[4]['nov'] == res[5]['nov'], 'quitada distinta de dejada en ₡0'
    print('TODO PASA')
asyncio.run(main())
