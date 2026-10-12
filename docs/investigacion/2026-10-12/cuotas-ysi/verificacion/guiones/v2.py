# Guion propio de la revisión (no reusa nada del informe). Caso del pedido:
# Ropa ₡60,000 cuota ₡20,000; Tele ₡100,000 cuota ₡50,000; pago al mes ₡70,000; reloj 3 oct 2026 10:00 (-06:00).
# Lee lo que se ve en pantalla en ¿Y si…? con ₡65,000; después anota con los botones de la app (₡40,000 a Ropa, ₡25,000 a Tele) y lee de nuevo.
import asyncio, functools, json, os, re, socket, sys, threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright

APPDIR = sys.argv[1]; OUT = sys.argv[2]
CHROME = os.environ.get('CHROME')
DIAS = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (5, 20)
EXTRA = int(sys.argv[5]) if len(sys.argv) > 5 else 65000
LANG = os.environ.get('LANG_APP', 'es')

html = open(os.path.join(APPDIR, 'index.html'), encoding='utf8').read()
KEY = re.search(r"const KEY='([^']+)'", html).group(1)
del html

s = socket.socket(); s.bind(('127.0.0.1', 0)); port = s.getsockname()[1]; s.close()
class H(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = ThreadingHTTPServer(('127.0.0.1', port), functools.partial(H, directory=APPDIR))
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = f'http://127.0.0.1:{port}'

def deuda(i, name, bal, cuota, due):
    return {'id': i, 'onb': False, 'name': name, 'type': 'cuotas', 'balance': bal, 'apr': 0, 'min': cuota, 'due': due, 'ins': 0}

def estado():
    return {'lang': LANG, 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 900000, 'hours': 173,
            'essentials': 400000, 'payday': 30, 'budget': 70000, 'method': 'snowball', 'planDone': True,
            'debts': [deuda('ropa', 'Ropa', 60000, 20000, DIAS[0]), deuda('tele', 'Tele', 100000, 50000, DIAS[1])],
            'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'aguinaldo': 0, 'payments': [], 'toured': True,
            'tips': {'today': True, 'debts': True, 'money': True, 'progress': True}}

def lim(t): return re.sub(r'\s+', ' ', (t or '').replace(' ', ' ').replace(' ', ' ')).strip()

async def hoja_cuotas(pg):
    try:
        await pg.click('.tabs [data-tab=debts]'); await pg.wait_for_timeout(500)
        await pg.click('[data-action=cuotas]'); await pg.wait_for_timeout(700)
        t = lim(await pg.evaluate("()=>{const e=document.getElementById('sheetBody')||document.getElementById('sheet');return e?e.innerText:''}"))
        await pg.click('#shade', position={'x': 100, 'y': 8}); await pg.wait_for_timeout(500)
        return t
    except Exception as e:
        return 'ERROR ' + str(e)[:200]

async def main():
    res = {'dias': DIAS, 'extra': EXTRA, 'lang': LANG}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        ctx = await b.new_context(viewport={'width': 390, 'height': 844}, locale='es-CR' if LANG == 'es' else 'en-US', timezone_id='America/Costa_Rica',
                                  service_workers='block', reduced_motion='reduce')
        ctx.set_default_timeout(15000)
        pg = await ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
        pg.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' and 'Failed to load resource' not in m.text else None)
        await pg.clock.install(time='2026-10-03T10:00:00-06:00')
        await pg.goto(BASE + '/manifest.webmanifest')
        await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(estado())])
        await pg.goto(BASE + '/index.html')
        await pg.wait_for_function("()=>typeof S!=='undefined'&&!!S&&typeof render==='function'", timeout=40000)
        await pg.wait_for_timeout(900)
        res['hoy_reloj'] = await pg.evaluate("()=>localISO()")
        res['plan_antes'] = await pg.evaluate("()=>{const P=plan();return {ok:P.ok,months:P.months,interest:P.interest,payoff:P.payoff}}")
        res['motor_oneTime_antes'] = await pg.evaluate("(v)=>{const R=simulate(S.debts,S.budget,S.method,{oneTime:v});return {ok:R.ok,months:R.months,interest:R.interest,payoff:R.payoff}}", EXTRA)
        res['hoy_antes'] = lim(await pg.evaluate("()=>document.querySelector('main, #app, body').innerText"))[:1500]
        # --- ¿Y si…? desde Deudas, con los botones
        await pg.click('.tabs [data-tab=debts]'); await pg.wait_for_timeout(500)
        res['deudas_antes'] = lim(await pg.evaluate("()=>document.querySelector('main, #app, body').innerText"))[:1800]
        await pg.click('button[data-action=whatif]'); await pg.wait_for_timeout(700)
        res['ysi_default_300000'] = lim(await pg.inner_text('#wRes'))
        await pg.click('#wAmt'); await pg.keyboard.press('Control+A'); await pg.keyboard.type(str(EXTRA)); await pg.wait_for_timeout(500)
        res['ysi_valor_campo'] = await pg.input_value('#wAmt')
        res['ysi_frase'] = lim(await pg.inner_text('#wRes'))
        await pg.screenshot(path=os.path.join(OUT, f'ysi_{LANG}_{EXTRA}_{DIAS[0]}_{DIAS[1]}.png'))
        # cierro la hoja
        await pg.click('#shade', position={'x': 100, 'y': 8}); await pg.wait_for_timeout(500)
        res['cuotas_hoja_antes'] = await hoja_cuotas(pg)
        # --- anotar con los botones de Hoy: ₡40,000 a Ropa y ₡25,000 a Tele (lo que dice la hoja)
        await pg.click('.tabs [data-tab=today]'); await pg.wait_for_timeout(500)
        res['anotado'] = []
        for nombre, monto in (('Ropa', 40000), ('Tele', 25000)):
            await pg.click('[data-action=extra]'); await pg.wait_for_timeout(700)
            await pg.click('#xAmt'); await pg.keyboard.type(str(monto)); await pg.wait_for_timeout(200)
            await pg.select_option('#xDebt', label=nombre); await pg.wait_for_timeout(200)
            prev = lim(await pg.inner_text('#xPrev'))
            await pg.click('[data-action=extra-confirm]'); await pg.wait_for_timeout(900)
            res['anotado'].append({'a': nombre, 'monto': monto, 'vista_previa': prev})
            await pg.wait_for_timeout(800)
        res['saldos_despues'] = await pg.evaluate("()=>S.debts.map(d=>[d.name,d.balance,cuoLeft(d)])")
        res['pagos_guardados'] = await pg.evaluate("()=>S.payments.map(p=>[p.debt,p.total,!!p.extra])")
        res['plan_despues'] = await pg.evaluate("()=>{const P=plan();return {ok:P.ok,months:P.months,interest:P.interest,payoff:P.payoff}}")
        res['hoy_despues'] = lim(await pg.evaluate("()=>document.querySelector('main, #app, body').innerText"))[:1500]
        await pg.click('.tabs [data-tab=debts]'); await pg.wait_for_timeout(600)
        res['cuotas_hoja_despues'] = await hoja_cuotas(pg)
        res['deudas_despues'] = lim(await pg.evaluate("()=>document.querySelector('main, #app, body').innerText"))[:1800]
        await pg.screenshot(path=os.path.join(OUT, f'deudas_despues_{LANG}_{EXTRA}_{DIAS[0]}_{DIAS[1]}.png'))
        # ¿Y si…? otra vez después de anotar, con el mismo monto: qué dice ahora
        await pg.click('button[data-action=whatif]'); await pg.wait_for_timeout(700)
        await pg.click('#wAmt'); await pg.keyboard.press('Control+A'); await pg.keyboard.type(str(EXTRA)); await pg.wait_for_timeout(500)
        res['ysi_despues_de_anotar'] = lim(await pg.inner_text('#wRes'))
        res['errores_consola'] = errs
        await b.close()
    json.dump(res, open(os.path.join(OUT, f'v2_{LANG}_{EXTRA}_{DIAS[0]}_{DIAS[1]}.json'), 'w'), ensure_ascii=False, indent=1)
    print(json.dumps(res, ensure_ascii=False, indent=1))

asyncio.run(main())
