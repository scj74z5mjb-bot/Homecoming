# Guion propio 3: caso general. Uso: v3.py <app> <salida> '<json del caso>'
# caso = {"id":..., "lang":"es", "budget":N, "debts":[[id,name,type,balance,min,due,apr],...], "extra":N, "clock":"..."}
# Hace: plan() antes; ¿Y si…? por la pantalla (frase y la línea de «anotala»); simula con oneTime; anota CADA parte que la hoja le dice a la persona
# (leída de la pantalla, no inventada), con los botones de Hoy; plan() después y el texto de ¿Y si…? otra vez.
import asyncio, functools, json, os, re, socket, sys, threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright

APPDIR, OUT, CASO = sys.argv[1], sys.argv[2], json.loads(sys.argv[3])
CHROME = os.environ.get('CHROME'); LANG = CASO.get('lang', 'es')
html = open(os.path.join(APPDIR, 'index.html'), encoding='utf8').read(); KEY = re.search(r"const KEY='([^']+)'", html).group(1); del html
s = socket.socket(); s.bind(('127.0.0.1', 0)); port = s.getsockname()[1]; s.close()
class H(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = ThreadingHTTPServer(('127.0.0.1', port), functools.partial(H, directory=APPDIR)); threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = f'http://127.0.0.1:{port}'

def estado():
    ds = []
    for i, n, t, b, m, du, apr in CASO['debts']:
        ds.append({'id': i, 'onb': False, 'name': n, 'type': t, 'balance': b, 'apr': 0 if t == 'cuotas' else apr, 'min': m, 'due': du, 'ins': 0})
    return {'lang': LANG, 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 900000, 'hours': 173, 'essentials': 400000,
            'payday': 30, 'budget': CASO['budget'], 'method': CASO.get('method', 'snowball'), 'planDone': True, 'debts': ds, 'fund': {'balance': 0, 'monthly': 0},
            'yearly': [], 'aguinaldo': 0, 'payments': [], 'toured': True, 'tips': {'today': True, 'debts': True, 'money': True, 'progress': True}}
def lim(t): return re.sub(r'\s+', ' ', (t or '').replace(' ', ' ').replace(' ', ' ')).strip()
PLAN = "()=>{const P=plan();return {ok:P.ok,months:P.months,interest:Math.round(P.interest*100)/100,payoff:P.payoff}}"

async def main():
    r = {'caso': CASO['id'], 'lang': LANG, 'extra': CASO['extra']}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        ctx = await b.new_context(viewport={'width': 390, 'height': 844}, locale='es-CR' if LANG == 'es' else 'en-US', timezone_id='America/Costa_Rica', service_workers='block', reduced_motion='reduce')
        if os.environ.get('NOINTL'): await ctx.add_init_script('delete Intl.ListFormat;')
        ctx.set_default_timeout(15000); pg = await ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
        pg.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' and 'Failed to load resource' not in m.text else None)
        await pg.clock.install(time=CASO.get('clock', '2026-10-03T10:00:00-06:00'))
        await pg.goto(BASE + '/manifest.webmanifest')
        await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(estado())])
        await pg.goto(BASE + '/index.html')
        await pg.wait_for_function("()=>typeof S!=='undefined'&&!!S&&typeof render==='function'", timeout=40000); await pg.wait_for_timeout(900)
        r['plan_antes'] = await pg.evaluate(PLAN)
        r['motor_oneTime'] = await pg.evaluate("(v)=>{const R=simulate(S.debts,S.budget,S.method,{oneTime:v});return {months:R.months,interest:Math.round(R.interest*100)/100}}", CASO['extra'])
        await pg.click('.tabs [data-tab=debts]'); await pg.wait_for_timeout(500)
        await pg.click('button[data-action=whatif]'); await pg.wait_for_timeout(700)
        await pg.click('#wAmt'); await pg.keyboard.press('Control+A'); await pg.keyboard.type(str(CASO['extra'])); await pg.wait_for_timeout(500)
        r['ysi_frase'] = lim(await pg.inner_text('#wRes'))
        how = await pg.query_selector('#wRes p.hint'); how = lim(await how.inner_text()) if how else ''
        r['ysi_how'] = how
        await pg.click('#shade', position={'x': 100, 'y': 8}); await pg.wait_for_timeout(500)
        # partes que la hoja le pide anotar a la persona (leídas de la pantalla)
        sep = ' a ' if LANG == 'es' else ' to '
        tail = how.split(': ', 1)[1] if ': ' in how else ''
        partes = [(m.group(2).strip(), int(m.group(1).replace(',', ''))) for m in re.finditer(r'₡([\d,]+)' + sep + r'(.+?)(?=,? (?:y |e |and )?₡[\d,]+' + sep + r'|\.?\s*$)', tail)]
        r['partes_leidas'] = partes
        if CASO.get('anotar'): partes = [(n, m) for n, m in CASO['anotar']]; r['partes_manuales'] = partes
        await pg.click('.tabs [data-tab=today]'); await pg.wait_for_timeout(500)
        for nombre, monto in partes:
            await pg.click('[data-action=extra]'); await pg.wait_for_timeout(700)
            await pg.click('#xAmt'); await pg.keyboard.type(str(monto)); await pg.wait_for_timeout(200)
            await pg.select_option('#xDebt', label=nombre); await pg.wait_for_timeout(200)
            await pg.click('[data-action=extra-confirm]'); await pg.wait_for_timeout(1500)
        r['saldos_despues'] = await pg.evaluate("()=>S.debts.map(d=>[d.name,d.balance])")
        r['plan_despues'] = await pg.evaluate(PLAN)
        await pg.click('.tabs [data-tab=debts]'); await pg.wait_for_timeout(500)
        await pg.click('button[data-action=whatif]'); await pg.wait_for_timeout(700)
        await pg.click('#wAmt'); await pg.keyboard.press('Control+A'); await pg.keyboard.type(str(CASO['extra'])); await pg.wait_for_timeout(500)
        r['ysi_despues'] = lim(await pg.inner_text('#wRes'))
        r['errores_consola'] = errs
        await b.close()
    r['dice_no_cambia'] = ('no cambia' in r['ysi_frase']) or ('stays the same' in r['ysi_frase'])
    r['meses_antes_despues'] = [r['plan_antes']['months'], r['plan_despues']['months']]
    r['interes_antes_despues'] = [r['plan_antes']['interest'], r['plan_despues']['interest']]
    json.dump(r, open(os.path.join(OUT, f"v4_{CASO['id']}_{LANG}{'_sinintl' if os.environ.get('NOINTL') else ''}.json"), 'w'), ensure_ascii=False, indent=1)
    print(json.dumps(r, ensure_ascii=False))
asyncio.run(main())
