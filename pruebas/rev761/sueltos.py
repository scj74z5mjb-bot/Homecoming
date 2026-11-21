# Casos sueltos del revisor (15 oct): (1) todas las deudas pagadas enteras este mes: ¿Y si…? «Pongo un pago extra»; (2) hueco 3 (spec 8c): «Me cayó plata extra» contra ¿Y si…?;
# Imprime lo que dice la pantalla. APP=... python3 sueltos.py
import asyncio, os, sys, json, re, random, threading, functools, shutil, tempfile
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright
APP = os.path.abspath(os.environ['APP']); CARPETA = tempfile.mkdtemp(prefix='sue-')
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
def estado(debts, pays, bud, met, lang='es'):
    return {'lang': lang, 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 900000, 'hours': 173, 'essentials': 400000, 'payday': 30, 'budget': bud, 'method': met,
            'planDone': True, 'debts': debts, 'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'aguinaldo': 0, 'payments': pays, 'toured': True, 'tips': {'today': True, 'debts': True, 'money': True, 'progress': True}}
def armar(base, pagos):
    hoy = [dict(d) for d in base]; ps = []
    for k, (id, tot) in enumerate(pagos):
        d = next(x for x in hoy if x['id'] == id); b = next(x for x in base if x['id'] == id); it = round(b['balance'] * b['apr'] / 1200)
        d['balance'] = max(0, d['balance'] - max(0, tot - it)); ps.append({'id': f'p{k}', 'debt': id, 'date': '2026-10-05', 'total': tot, 'interest': it, 'ins': 0, 'extra': False})
    return hoy, ps
async def abrir(b, st):
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica'); pg = await ctx.new_page(); pg.errs = []
    pg.on('pageerror', lambda e: pg.errs.append(str(e)))
    await pg.clock.install(time='2026-10-14T10:00:00-06:00'); await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(st)]); await pg.goto(BASE + '/index.html'); await pg.wait_for_timeout(500); return ctx, pg
async def ysi(pg, monto):
    await pg.click('#nav [data-tab=debts]'); await pg.wait_for_timeout(300)
    tp = await pg.evaluate("()=>document.querySelector('#planCard').innerText.replace(/\\s+/g,' ').trim()")
    await pg.click('#planCard [data-action=whatif], #view .rc-acciones [data-action=whatif]'); await pg.wait_for_timeout(300); await pg.fill('#wAmt', str(monto)); await pg.wait_for_timeout(250)
    return tp, await pg.evaluate("()=>document.querySelector('#wRes').innerText.replace(/\\s+/g,' ').trim()")
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        # (1) las dos deudas pagadas enteras este mes («Ya pagué» con el interés del mes)
        T = deuda('t', 'Tarjeta', 'card', 200000, 20000, 36); U = deuda('u', 'Préstamo', 'loan', 150000, 15000, 24)
        hoy, ps = armar([T, U], [('t', 206000), ('u', 153000)])
        for lang in ['es', 'en']:
            ctx, pg = await abrir(b, estado(hoy, ps, 100000, 'snowball', lang)); tp, r = await ysi(pg, 300000)
            print(json.dumps({'caso': '(1) todo pagado este mes', 'lang': lang, 'saldos_hoy': [d['balance'] for d in hoy], 'tu_plan': tp[:260], 'ysi': r, 'errs': pg.errs}, ensure_ascii=False)); await ctx.close()
        # (2) hueco 3: el ejemplo del spec 8c (bola de nieve, ₡50,000, Tarjeta Alta pagada entera hoy)
        CA = deuda('a', 'Tarjeta Alta', 'card', 50000, 5000, 36); CB = deuda('b', 'Tarjeta Media', 'card', 300000, 15000, 30); CC = deuda('c', 'Préstamo Chico', 'loan', 20000, 10000, 12)
        hoy, ps = armar([CA, CB, CC], [('a', 51500)])
        ctx, pg = await abrir(b, estado(hoy, ps, 50000, 'snowball')); tp, r = await ysi(pg, 10000)
        await pg.evaluate("()=>closeSheet(true)"); await pg.click('#nav [data-tab=today]'); await pg.wait_for_timeout(300)
        sug = await pg.evaluate("()=>{shExtra();const s=document.querySelector('#xDebt');return s?s.options[s.selectedIndex].text:null}")
        print(json.dumps({'caso': '(2) hueco 3', 'tu_plan': tp[-200:], 'ysi': r, 'me_cayo_sugiere': sug, 'errs': pg.errs}, ensure_ascii=False)); await ctx.close()
        # agregado por App (15 oct, spec 8d.2): «Me cayó plata extra» sugiere la deuda que nombra ¿Y si…?
        # Puesta al día (12 nov) · spec 6n (v7.65), T3 y T5: `wi_goes` «Va a {name}.» / «It goes to {name}.» («Pago extra que no termina ninguna deuda |
        # Va a {name}.»); antes la frase era «Esa plata va a {name}.». Es la primera línea de lo que dice ¿Y si…?; lo que se mide (8d.2: la misma
        # deuda que sugiere «Me cayó plata extra») no cambia.
        m = re.match(r'Va a ([^.]+)\.', r or ''); assert m and sug == m.group(1) and not pg.errs, ('8d.2', sug, r); print('TODO PASA 8d.2')
        await b.close()
asyncio.run(main())
