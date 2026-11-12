# Casos (a)-(j) de «Tu plan»: carga cada estado en la app de beta-prueba (v7.60, sin tocarla) y guarda
# el texto de la tarjeta (ES y EN) y los números del motor. Reloj fijo: 8 oct 2026, 10:00 (-06:00).
# Uso: python3 -I casos.py <carpeta-app> <salida.json>
import asyncio, functools, json, os, random, re, socket, sys, threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright

APPDIR = os.path.abspath(sys.argv[1]); OUT = sys.argv[2]
CHROME = '/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
RELOJ = '2026-10-08T10:00:00-06:00'
SRC = open(os.path.join(APPDIR, 'index.html'), encoding='utf8').read()
KEY = re.search(r"const KEY='([^']+)'", SRC).group(1)
del SRC

class H(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

def puerto():
    while True:
        p = random.randint(20000, 60000)
        with socket.socket() as s:
            try: s.bind(('127.0.0.1', p)); return p
            except OSError: pass

SRV = ThreadingHTTPServer(('127.0.0.1', puerto()), functools.partial(H, directory=APPDIR))
threading.Thread(target=SRV.serve_forever, daemon=True).start()
BASE = f'http://127.0.0.1:{SRV.server_address[1]}'

def deuda(id, name, type, balance, min, due, apr=None, **k):
    d = {'id': id, 'onb': False, 'name': name, 'type': type, 'balance': balance,
         'apr': (0 if type == 'cuotas' else 30) if apr is None else apr, 'min': min, 'due': due, 'ins': 0}
    d.update(k); return d

def estado(debts, budget, method='snowball', **k):
    e = {'lang': 'es', 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 900000, 'hours': 173,
         'essentials': 400000, 'payday': 30, 'budget': budget, 'method': method, 'planDone': True, 'debts': list(debts),
         'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'aguinaldo': 0, 'payments': [], 'toured': True,
         'tips': {'today': True, 'debts': True, 'money': True, 'progress': True}}
    e.update(k); return e

TAR = lambda: deuda('tar', 'Tarjeta', 'card', 900000, 45000, 5, apr=36)
PRE = lambda: deuda('pre', 'Préstamo', 'loan', 450000, 25000, 15, apr=18)
ROPA = lambda: deuda('ropa', 'Ropa', 'cuotas', 60000, 20000, 10)
TELE = lambda: deuda('tele', 'Tele', 'cuotas', 100000, 50000, 20)
CASOS = {
    'a': ('Una tarjeta sola', estado([deuda('bac', 'Tarjeta BAC', 'card', 620000, 31000, 5, apr=36)], 60000)),
    'b': ('Tarjeta + préstamo, la más pequeña primero', estado([TAR(), PRE()], 120000, 'snowball')),
    'c': ('Tarjeta + préstamo, la más cara primero', estado([TAR(), PRE()], 120000, 'avalanche')),
    'd': ('Tarjeta + compras a cuotas', estado([deuda('bac', 'Tarjeta BAC', 'card', 620000, 31000, 5, apr=36), ROPA(), TELE()], 150000)),
    'e': ('Solo compras a cuotas, con plata de más', estado([ROPA(), TELE()], 100000)),
    'f': ('Solo compras a cuotas, sin plata de más', estado([ROPA(), TELE()], 70000)),
    'g': ('Préstamo al 0 % mayor que las compras a cuotas', estado([deuda('p0', 'Préstamo', 'loan', 500000, 25000, 15, apr=0), ROPA(), TELE()], 150000)),
    'h': ('«Faltan de anotar» + compras a cuotas', estado([deuda('onb', 'Faltan de anotar', 'loan', 400000, 40000, 15, apr=20, onb=True, aprAssumed=True), ROPA(), TELE()], 140000)),
    'i': ('El pago no alcanza para los pagos', estado([TAR(), PRE()], 60000)),
    'j': ('Empate de tasas, la más cara primero', estado([deuda('bac', 'Tarjeta BAC', 'card', 620000, 31000, 5, apr=36), deuda('bn', 'Tarjeta BN', 'card', 400000, 20000, 12, apr=36), deuda('pop', 'Préstamo', 'loan', 300000, 20000, 15, apr=18)], 120000, 'avalanche')),
}

MOTOR_JS = r"""()=>{
 const P=plan(),tg=targetDebt(),m=mins(),A=simulate(S.debts,S.budget,'avalanche'),Sn=simulate(S.debts,S.budget,'snowball');
 const by=R=>Object.fromEntries(S.debts.map(d=>[d.name,R.payoff[d.id]||null]));
 let mp=[];try{mp=monthPayments().map(x=>({name:x.d.name,amount:x.amount,clears:!!x.clears}))}catch(e){mp=String(e)}
 let end=null;try{end=P.ok?planEndLabel(S.debts,P,monthPayments()):null}catch(e){end=String(e)}
 let nxt=null;try{nxt=tg&&P.ok?(cuoNext(tg,P)||{}).name||null:null}catch(e){nxt=String(e)}
 const hits=[];simulate(S.debts,S.budget,S.method,{hits:hits});
 return {ok:P.ok,short:!!P.short,months:P.months,payoff:by(P),target:tg?tg.name:null,mins:m,budget:S.budget,extra:S.budget-m,
   tgFree:tg&&P.ok?planPay(S.debts,S.budget,tg,P):null,cuoNext:nxt,end,
   rankSnow:rank(S.debts,'snowball').map(i=>S.debts[i].name),rankAval:rank(S.debts,'avalanche').map(i=>S.debts[i].name),
   intAval:Math.round(A.interest),intSnow:Math.round(Sn.interest),payoffAval:by(A),payoffSnow:by(Sn),monthsAval:A.months,monthsSnow:Sn.months,
   hits:hits.slice(0,4).map(h=>h.map(i=>S.debts[i].name)),monthCost:Math.round(monthCost()),hourly:Math.round(hourly()),mp};
}"""

async def main():
    res = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for k, (nombre, est) in CASOS.items():
            res[k] = {'nombre': nombre}
            for lang in ('es', 'en'):
                e = json.loads(json.dumps(est)); e['lang'] = lang
                ctx = await b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica', reduced_motion='reduce')
                pg = await ctx.new_page(); errs = []
                pg.on('pageerror', lambda x: errs.append(str(x)))
                pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' and 'Failed to load resource' not in m.text else None)
                await pg.clock.install(time=RELOJ)
                await pg.goto(BASE + '/manifest.webmanifest')
                await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(e)])
                await pg.goto(BASE + '/index.html'); await pg.wait_for_timeout(700)
                sk = pg.locator('#tourSkip')
                if await sk.count() and await sk.first.is_visible(): await sk.first.click(); await pg.wait_for_timeout(300)
                await pg.click('.tabs [data-tab=debts]'); await pg.wait_for_timeout(600)
                txt = await pg.evaluate("()=>{const e=document.getElementById('planCard');return e?e.innerText:''}")
                order = await pg.evaluate("()=>{const e=document.getElementById('planOrder');return e?e.innerText:null}")
                res[k][lang] = {'card': txt, 'planOrder': order, 'errs': errs}
                if lang == 'es': res[k]['motor'] = await pg.evaluate(MOTOR_JS)
                await ctx.close()
        await b.close()
    json.dump(res, open(OUT, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('ok', len(res))

asyncio.run(main())
