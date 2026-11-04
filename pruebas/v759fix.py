# v759fix.py · arreglos de la revisión de v7.59 (cada caso falla con 57e22d8). Usa assert. SOLO=caso para uno. APP_DIR=carpeta para probar otra versión de la app.
# 1 · una deuda que quedó en 0 con un pago anotado con 0 de interés no vuelve como pago pendiente (la parte del mes llevaba el interés que nunca se anotó)
# 2 · «La próxima termina en {mes}» lleva el año cuando el mes cae en otro año (con 14 cuotas, «noviembre» es el de 2027)
import asyncio, os, sys, json, re, random, socket, threading, functools
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright
AQUI = os.path.dirname(os.path.abspath(__file__)); CARPETA = os.environ.get('APP_DIR') or os.path.join(AQUI, '..', 'app')
KEY = re.search(r"const KEY='([^']+)'", open(os.path.join(CARPETA, 'index.html'), encoding='utf8').read()).group(1)
class H(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
while True:
    port = random.randint(20000, 60000)
    try: srv = ThreadingHTTPServer(('127.0.0.1', port), functools.partial(H, directory=CARPETA)); break
    except OSError: continue
threading.Thread(target=srv.serve_forever, daemon=True).start(); BASE = f'http://127.0.0.1:{port}'
def deuda(id, name, type, balance, min, due, apr=30): return {'id': id, 'onb': False, 'name': name, 'type': type, 'balance': balance, 'apr': apr, 'min': min, 'due': due, 'ins': 0}
def estado(debts, lang):
    return {'lang': lang, 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 900000, 'hours': 173, 'essentials': 400000, 'payday': 30, 'budget': 100000, 'method': 'snowball', 'planDone': True, 'debts': debts, 'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'aguinaldo': 0, 'payments': [], 'toured': True, 'tips': {'today': True, 'debts': True, 'money': True, 'pro': True, 'progress': True, 'progress2': True}}
async def pagina(b, est):
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica')
    pg = await ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.clock.install(time='2026-10-03T10:00:00-06:00')
    await pg.goto(BASE + '/manifest.webmanifest'); await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(est)])
    await pg.goto(BASE + '/index.html'); await pg.wait_for_timeout(800); pg.errs = errs; return pg
async def c1(b, lang):
    pg = await pagina(b, estado([deuda('t', 'Tarjeta', 'card', 50000, 10000, 5, 36), deuda('u', 'Carro', 'loan', 900000, 40000, 20, 12)], lang))
    await pg.evaluate("()=>shPay('t',50000)"); await pg.wait_for_timeout(300)
    await pg.evaluate("document.querySelectorAll('#sheet details').forEach(x=>x.open=true)"); await pg.fill('#pInt', '0'); await pg.click('[data-action=pay-confirm]'); await pg.wait_for_timeout(900)
    r = await pg.evaluate("()=>[S.debts.find(d=>d.id==='t').balance,monthPayments().map(x=>[x.d.name,Math.round(x.amount),!!x.paid])]")
    assert r[0] == 0, r
    tar = [x for x in r[1] if x[0] == 'Tarjeta']
    assert tar and tar[0][2] and tar[0][1] == 50000, ('la tarjeta en 0 debe salir pagada con lo que se pagó', r)
    car = [x for x in r[1] if x[0] == 'Carro'][0]; assert not car[2] and 0 < car[1] <= 50000, ('el Carro sigue pendiente', r)
    assert not pg.errs, pg.errs; print('c1', lang, 'PASA', r)
async def c2(b, lang):
    # hoy 3 oct 2026; dos compras con muchas cuotas (14 y 20) terminan en nov. 2027; otra con 4 (ene. 2027) y otra con 3 (dic. 2026, este año) son los controles
    esp = {'es': ('La próxima termina en ', 'noviembre de 2027', 'enero de 2027', 'diciembre'), 'en': ('The next one ends in ', 'November 2027', 'January 2027', 'December')}[lang]
    casos = [('14 y 20 cuotas: noviembre del año que viene', [deuda('c1', 'Celular', 'cuotas', 140000, 10000, 10, 0), deuda('c2', 'Moto', 'cuotas', 200000, 10000, 20, 0)], esp[1]),
             ('4 y 20 cuotas: enero del año que viene', [deuda('c1', 'Celular', 'cuotas', 40000, 10000, 10, 0), deuda('c2', 'Moto', 'cuotas', 200000, 10000, 20, 0)], esp[2]),
             ('3 y 20 cuotas: diciembre de este año, sin año', [deuda('c1', 'Celular', 'cuotas', 30000, 10000, 10, 0), deuda('c2', 'Moto', 'cuotas', 200000, 10000, 20, 0)], esp[3])]
    for etq, ds, quiero in casos:
        pg = await pagina(b, estado(ds, lang)); await pg.click('.tabs [data-tab=debts]'); await pg.wait_for_timeout(500)
        fila = await pg.evaluate("()=>document.querySelector('#cuoGroup').innerText.replace(/\\s+/g,' ').trim()")
        assert fila.replace(' ›', '').endswith(esp[0] + quiero), (lang, etq, fila)
        assert not pg.errs, pg.errs; print('c2', lang, etq, 'PASA', fila)
async def main():
    solo = os.environ.get('SOLO', '')
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        for lang in ['es', 'en']:
            if not solo or 'c1' in solo: await c1(b, lang)
            if not solo or 'c2' in solo: await c2(b, lang)
        await b.close()
asyncio.run(main())
