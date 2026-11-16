"""h.py · arnés de la revisión 6bw: abre una app (o varias) una vez y mide proQuin()/monthParts() para (estado, día) con load() en la página.
No escribe en el repo. Uso: import h; async with h.Apps({'v116': carpeta, 'v115': carpeta}) as A: r = await A.medir('v116', estado, '2026-11-02')"""
import asyncio, functools, json, os, threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright

V = '<revisor>/v116'
APP116 = V + '/tree/app'
APP115 = V + '/v115/app'
CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
KEY = 'homecoming.v7.proto'


class _H(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def servir(carpeta):
    srv = ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(_H, directory=carpeta))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f'http://127.0.0.1:{srv.server_address[1]}'


def deuda(id, name, balance, min, due, type='card', apr=0):
    return {'id': id, 'onb': False, 'name': name, 'type': type, 'balance': balance, 'apr': apr, 'min': min, 'due': due, 'ins': 0}


def pago(id, debt, date, total, **k):
    p = {'id': id, 'debt': debt, 'date': date, 'total': total, 'interest': 0, 'ins': 0}
    p.update(k)
    return p


def estado(debts, pays, P=30, a=500000, inc=1000000, ess=400000, fund=0, budget=100000, gastos=(), lang='es'):
    gs = [{'id': f'x{i + 1}', 'd': f, 'a': am, 'k': k, 'm': '', 'src': 'mano'} for i, (am, f, k) in enumerate(gastos)]
    return {'lang': lang, 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': inc, 'hours': 173,
            'essentials': ess, 'payday': P, 'budget': budget, 'method': 'snowball', 'planDone': True, 'debts': list(debts),
            'fund': {'balance': 0, 'monthly': fund}, 'yearly': [], 'aguinaldo': 0, 'payments': list(pays), 'toured': True, 'diaOk': True,
            'tips': {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True},
            'pro': {'on': False, 'g': gs, 'q': {'on': True, 'a': a}}}


JS = r"""([k,v])=>{localStorage.clear();localStorage.setItem(k,v);load();
 const q=proQuin(),p=monthParts();
 const mp=monthPayments().map(x=>({id:x.d.id,gone:!!x.d.gone,due:dueThisMonth(x.d),paid:!!x.paid,paidTotal:x.paidTotal,amount:x.amount,part:x.part}));
 return {hoy:localISO(),L:localISO(paydays().last),
   q:q&&{a1:q.a1,a2:q.a2,dA:q.dA,dB:q.dB,q1:q.q1,q2:q.q2,q1p:q.q1p,q2p:q.q2p,move:q.move,short:q.short,h:q.h,G1:q.G1,G2:q.G2,Gh:q.Gh},
   p:{debt:p.debt,paid:p.paid,live:p.live,pm:p.pm},mp,free:freeCash(),left:(typeof leftNow==='function'?leftNow():null),
   npays:S.payments.length}}"""


class Apps:
    def __init__(self, carpetas):
        self.carpetas = carpetas
        self.pg = {}
        self.errs = {}

    async def __aenter__(self):
        self.pw = await async_playwright().start()
        self.b = await self.pw.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])
        for nm, c in self.carpetas.items():
            ctx = await self.b.new_context(viewport={'width': 390, 'height': 844}, locale='es-CR', timezone_id='America/Costa_Rica', service_workers='block')
            pg = await ctx.new_page()
            self.errs[nm] = []
            pg.on('pageerror', lambda e, nm=nm: self.errs[nm].append(str(e)[:300]))
            await pg.clock.set_fixed_time('2026-11-02T10:00:00-06:00')
            base = servir(c)
            await pg.goto(base + '/manifest.webmanifest')
            await pg.evaluate("()=>localStorage.clear()")
            await pg.goto(base + '/index.html')
            await pg.wait_for_function("()=>typeof proQuin==='function'")
            self.pg[nm] = pg
        return self

    async def __aexit__(self, *a):
        await self.b.close()
        await self.pw.stop()

    async def medir(self, nm, e, hoy):
        pg = self.pg[nm]
        await pg.clock.set_fixed_time(hoy + 'T10:00:00-06:00')
        return await pg.evaluate(JS, [KEY, json.dumps(e, ensure_ascii=False)])


def jround(x):
    """Math.round de JS (mitad hacia arriba)."""
    import math
    return math.floor(x + 0.5)
