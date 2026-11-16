# h.py · arnés común de la revisión v7.114 K-2 a (onb, opción A). Solo lee la app; no la cambia.
import asyncio, json, os, functools, threading, random, math
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright
CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
APPS = {'nueva': '/tmp/claude-0/-home-user/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/onbA/A3snap', 'A3': '/tmp/claude-0/-home-user/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/onbA/A3snap', 'A2': '/tmp/claude-0/-home-user/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/onbA/A2snap', 'A1': '/tmp/claude-0/-home-user/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/onbA/A1', 'vieja': '/tmp/claude-0/wfix2/app', 'v7113': '/tmp/claude-0/w7113/app'}
KEY = 'homecoming.v7.proto'

class H(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

def servir(c):
    for _ in range(50):
        try:
            srv = ThreadingHTTPServer(('127.0.0.1', random.randint(20000, 60000)), functools.partial(H, directory=c)); break
        except OSError: continue
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f'http://127.0.0.1:{srv.server_address[1]}'

def deuda(id, name, type, balance, min, due, apr=30, **k):
    d = {'id': id, 'onb': False, 'name': name, 'type': type, 'balance': balance, 'apr': 0 if type == 'cuotas' else apr, 'min': min, 'due': due, 'ins': 0}
    d.update(k); return d

def estado(debts, payments=(), **k):
    e = {'lang': 'es', 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 900000, 'hours': 173, 'essentials': 300000,
         'payday': 30, 'budget': 100000, 'method': 'snowball', 'planDone': True, 'debts': list(debts), 'fund': {'balance': 0, 'monthly': 0}, 'yearly': [],
         'aguinaldo': 0, 'payments': list(payments), 'toured': True, 'diaOk': True,
         'tips': {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}}
    e.update(k); return e

def reloj(iso, hh='10:00'): return f'{iso}T{hh}:00-06:00'

class Pag:
    def __init__(s, b, base): s.b = b; s.base = base; s.errs = []
    async def open(s, est, iso='2026-11-11', W=390, H=844, lang='es'):
        s.ctx = await s.b.new_context(viewport={'width': W, 'height': H}, locale='es-CR' if lang == 'es' else 'en-US', service_workers='block',
                                      timezone_id='America/Costa_Rica', reduced_motion='reduce')
        s.pg = await s.ctx.new_page()
        s.pg.on('pageerror', lambda e: s.errs.append('pageerror: ' + str(e)[:300]))
        s.pg.on('console', lambda m: s.errs.append('console: ' + m.text[:300]) if m.type == 'error' and 'favicon' not in (m.location or {}).get('url', '') and '/api/' not in (m.location or {}).get('url', '') else None)
        await s.pg.clock.install(time=reloj(iso))
        await s.pg.goto(s.base + '/manifest.webmanifest')
        await s.pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(est)])
        await s.pg.goto(s.base + '/index.html'); await s.pg.wait_for_timeout(700)
        return s.pg
    async def ev(s, js, arg=None): return await s.pg.evaluate(js, arg) if arg is not None else await s.pg.evaluate(js)
    async def close(s): await s.ctx.close()

async def con_navegador(fn, cual='nueva'):
    base = servir(APPS.get(cual, cual))
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        try: return await fn(lambda: Pag(b, base))
        finally: await b.close()

# filas del mes como las ve la app: [id, nombre, amount, part, paidTotal, plan, pagada]
FILAS = """()=>monthPayments().map(x=>[x.d.id,x.d.name,x.amount,x.part||0,x.paidTotal||0,x.plan,!!x.paid,!!x.d.gone])"""
ONB = """()=>S.debts.filter(isOnbDebt).map(d=>({id:d.id,balance:d.balance,min:d.min,o0:d.o0,m0:d.m0,minFix:!!d.minFix}))"""
# pagar una fila del mes desde la hoja de pagar, con lo que la app propone (intereses del campo, fecha de hoy)
PAGAR = """async([id,amt])=>{shPay(id,amt);await new Promise(r=>setTimeout(r,60));const b=document.querySelector('#sheet [data-action=pay-confirm]');
  payConfirm(id,b&&b.dataset.mes||undefined);await new Promise(r=>setTimeout(r,60));
  const c=document.querySelector('#sheet [data-action=pay-all][data-v="1"]');if(c){c.click();await new Promise(r=>setTimeout(r,60));}
  await new Promise(r=>setTimeout(r,320));return S.payments.length}"""
