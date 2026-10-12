# repro.py · pago extra a una compra a cuotas en ¿Y si…?, «Anotar un pago extra», aguinaldo, consejos y recorrido.
# Solo lee: no cambia la app. Uso: CHROME=... python3 repro.py <carpeta app> <carpeta salida>
import asyncio, functools, json, os, random, re, socket, sys, threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright

CARPETA = os.path.abspath(sys.argv[1]); SALIDA = os.path.abspath(sys.argv[2])
CHROME = os.environ.get('CHROME')
FUENTE = open(os.path.join(CARPETA, 'index.html'), encoding='utf8').read()
KEY = re.search(r"const KEY='([^']+)'", FUENTE).group(1)
RELOJ = '2026-10-03T10:00:00-06:00'
os.makedirs(os.path.join(SALIDA, 'capturas'), exist_ok=True)


class _H(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


def _srv():
    for _ in range(50):
        p = random.randint(20000, 60000)
        try:
            s = ThreadingHTTPServer(('127.0.0.1', p), functools.partial(_H, directory=CARPETA)); return s
        except OSError: continue
    raise RuntimeError('sin puerto')


SRV = _srv(); threading.Thread(target=SRV.serve_forever, daemon=True).start()
BASE = f'http://127.0.0.1:{SRV.server_address[1]}'


def deuda(id, name, type, balance, min, due, apr=None, **k):
    d = {'id': id, 'onb': False, 'name': name, 'type': type, 'balance': balance, 'apr': (0 if type == 'cuotas' else 30) if apr is None else apr, 'min': min, 'due': due, 'ins': 0}
    d.update(k); return d


def estado(debts, **k):
    e = {'lang': 'es', 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 900000, 'hours': 173, 'essentials': 400000,
         'payday': 30, 'budget': 70000, 'method': 'snowball', 'planDone': True, 'debts': list(debts), 'fund': {'balance': 0, 'monthly': 0}, 'yearly': [],
         'aguinaldo': 0, 'payments': [], 'toured': True, 'tips': {'today': True, 'debts': True, 'money': True, 'progress': True}}
    e.update(k); return e


def limpio(t):
    return re.sub(r'\s+', ' ', (t or '').replace(' ', ' ').replace(' ', ' ')).strip()


ROPA = deuda('r', 'Ropa', 'cuotas', 60000, 20000, 5)
TELE = deuda('t', 'Tele', 'cuotas', 100000, 50000, 20)
CELU = deuda('c', 'Celular', 'cuotas', 360000, 40000, 12)
ESTADOS = {
    'A': estado([ROPA, TELE], budget=70000),
    'A100': estado([ROPA, TELE], budget=100000, aguinaldo=300000),
    'B3': estado([ROPA, TELE, CELU], budget=110000),
    # contraejemplo de extra_tip: la más pequeña (Ropa) no es la que termina de última
    'C': estado([deuda('r', 'Ropa', 'cuotas', 60000, 30000, 5), deuda('t', 'Tele', 'cuotas', 100000, 10000, 20)], budget=40000),
    # mezcla: tarjeta con intereses + dos cuotas (fuera de «solo cuotas», mismo reparto)
    'G': estado([deuda('k', 'Tarjeta', 'card', 100000, 10000, 15, apr=36), ROPA, TELE], budget=100000),
}
MOTOR_JS = """()=>{const P=plan();const nm=i=>S.debts[i].name;
 return {ok:P.ok,months:P.months,interest:P.interest,payoff:Object.fromEntries(Object.entries(P.payoff).map(([k,v])=>[S.debts.find(d=>d.id===k).name,v])),
  cuoOnly:wizCuoOnly(S.debts),target:(targetDebt()||{}).name||null,rank:rank(S.debts,S.method).map(nm),
  reparto:rank(S.debts,S.method).filter(i=>S.debts[i].type!=='cuotas').map(nm),
  mes:monthPayments().map(x=>[x.d.name,x.amount]),saldos:S.debts.map(d=>[d.name,d.balance,cuoLeft(d)])};}"""


async def nueva(b, est, lang='es', reloj=RELOJ):
    est = json.loads(json.dumps(est)); est['lang'] = lang
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, locale='es-CR' if lang == 'es' else 'en-US',
                              timezone_id='America/Costa_Rica', service_workers='block', reduced_motion='reduce')
    pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
    pg.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' and 'Failed to load resource' not in m.text else None)
    await pg.clock.install(time=reloj)
    await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(est)])
    await pg.goto(BASE + '/index.html')
    await pg.wait_for_function("()=>{try{return typeof S!=='undefined'&&!!S&&typeof render==='function'}catch(e){return false}}", timeout=30000)
    await pg.wait_for_timeout(900)
    sk = pg.locator('#tourSkip')
    if await sk.count() and await sk.first.is_visible(): await sk.first.click(); await pg.wait_for_timeout(300)
    return ctx, pg, errs


async def tab(pg, t):
    await pg.click(f'.tabs [data-tab={t}]'); await pg.wait_for_timeout(600)


async def hoja(pg):
    return limpio(await pg.evaluate("()=>{const e=document.getElementById('sheetBody')||document.getElementById('sheet');return e?e.innerText:''}"))


async def cerrar(pg):
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await pg.wait_for_timeout(350)


async def whatif(pg, k, monto=None, foto=None):
    """Abre ¿Y si…? desde Deudas con su botón, toca el chip y escribe el monto. Devuelve el texto del resultado."""
    await tab(pg, 'debts')
    await pg.click('#view [data-action=whatif]'); await pg.wait_for_timeout(500)
    if k != 'extra':
        await pg.click(f'#sheet [data-action=whatif][data-k={k}]'); await pg.wait_for_timeout(400)
    if monto is not None:
        await pg.fill('#wAmt', str(monto)); await pg.wait_for_timeout(250)
    r = limpio(await pg.evaluate("()=>$('wRes').innerText"))
    eng = await pg.evaluate("(k)=>{const P=plan();const v=k==='extra'?num('wAmt'):0;const R=simulate(S.debts,S.budget,S.method,{oneTime:v});return {v,P:[P.ok,P.months,P.interest],R:[R.ok,R.months,R.interest]};}", k)
    if foto: await pg.screenshot(path=os.path.join(SALIDA, 'capturas', foto))
    await cerrar(pg)
    return r, eng


async def extra_ui(pg, deuda_id, monto):
    """Hoy → «Anotar un pago extra» con el botón de la app; elige la deuda, escribe el monto y confirma."""
    await tab(pg, 'today')
    await pg.click('#view [data-action=extra]'); await pg.wait_for_timeout(500)
    await pg.select_option('#xDebt', deuda_id); await pg.fill('#xAmt', str(monto)); await pg.wait_for_timeout(200)
    await pg.click('[data-action=extra-confirm]'); await pg.wait_for_timeout(1200)


async def main():
    out = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for lang in ('es', 'en'):
            L = out.setdefault(lang, {})
            # ---------- A: Ropa + Tele, pago 70,000
            ctx, pg, errs = await nueva(b, ESTADOS['A'], lang)
            A = L.setdefault('A', {})
            A['motor'] = await pg.evaluate(MOTOR_JS)
            await tab(pg, 'debts'); A['deudas'] = limpio(await pg.evaluate("()=>$('view').innerText"))
            await tab(pg, 'today'); A['hoy'] = limpio(await pg.evaluate("()=>$('view').innerText"))
            await pg.click('#view [data-action=extra]'); await pg.wait_for_timeout(500)
            A['shExtra'] = await hoja(pg); A['shExtra_sel'] = await pg.evaluate("()=>$('xDebt').selectedOptions[0].textContent")
            if lang == 'es': await pg.screenshot(path=os.path.join(SALIDA, 'capturas', 'A-es-anotar-extra.png'))
            await cerrar(pg)
            for v in (45000, 65000, 80000, 300000):
                A[f'whatif_extra_{v}'] = await whatif(pg, 'extra', v, foto=f'A-{lang}-ysi-{v}.png' if v in (65000,) else None)
            A['whatif_raise_10'] = await whatif(pg, 'raise', None, foto=f'A-{lang}-ysi-me-entra-mas.png')
            # seguir la instrucción de ¿Y si…? con 65,000: «₡40,000 a Ropa y ₡25,000 a Tele»
            if lang == 'es':
                await extra_ui(pg, 'r', 40000); await extra_ui(pg, 't', 25000)
                A['tras_seguir_instruccion'] = await pg.evaluate(MOTOR_JS)
                await tab(pg, 'debts'); A['deudas_tras'] = limpio(await pg.evaluate("()=>$('view').innerText"))
                await pg.screenshot(path=os.path.join(SALIDA, 'capturas', 'A-es-deudas-tras-extra.png'))
                A['pagos'] = await pg.evaluate("()=>S.payments")
            A['errores'] = errs; await ctx.close()

            # ---------- A100: pago 100,000 y aguinaldo 300,000 (H4)
            ctx, pg, errs = await nueva(b, ESTADOS['A100'], lang)
            X = L.setdefault('A100', {})
            X['motor'] = await pg.evaluate(MOTOR_JS)
            await tab(pg, 'savings'); X['tuplata'] = limpio(await pg.evaluate("()=>$('view').innerText"))
            X['agui'] = await pg.evaluate("()=>{const e=[...document.querySelectorAll('#view *')].find(x=>x.children.length<4&&/aguinaldo|Christmas bonus|December/i.test(x.innerText||'')&&/(Ropa)/.test(x.innerText||''));return e?e.innerText:null}")
            X['whatif_raise_10'] = await whatif(pg, 'raise', None)
            X['whatif_extra_300000'] = await whatif(pg, 'extra', 300000)
            if lang == 'es':
                await extra_ui(pg, 'r', 60000)
                X['tras_aguinaldo_a_ropa'] = await pg.evaluate(MOTOR_JS)
            X['errores'] = errs; await ctx.close()

            # ---------- B3: tres cuotas, el monto por defecto de ¿Y si…? (300,000)
            ctx, pg, errs = await nueva(b, ESTADOS['B3'], lang)
            Y = L.setdefault('B3', {})
            Y['motor'] = await pg.evaluate(MOTOR_JS)
            Y['whatif_extra_defecto'] = await whatif(pg, 'extra', None, foto=f'B3-{lang}-ysi-defecto.png')
            Y['errores'] = errs; await ctx.close()

            # ---------- C: contraejemplo de extra_tip
            ctx, pg, errs = await nueva(b, ESTADOS['C'], lang)
            Z = L.setdefault('C', {})
            Z['motor'] = await pg.evaluate(MOTOR_JS)
            await tab(pg, 'today'); await pg.click('#view [data-action=extra]'); await pg.wait_for_timeout(500)
            Z['shExtra'] = await hoja(pg); await cerrar(pg)
            for v in (30000, 50000):
                Z[f'whatif_extra_{v}'] = await whatif(pg, 'extra', v)
            if lang == 'es':
                await extra_ui(pg, 'r', 30000); Z['tras_extra_a_ropa_30000'] = await pg.evaluate(MOTOR_JS)
            Z['errores'] = errs; await ctx.close()

            # ---------- G: tarjeta + cuotas
            ctx, pg, errs = await nueva(b, ESTADOS['G'], lang)
            G = L.setdefault('G', {})
            G['motor'] = await pg.evaluate(MOTOR_JS)
            for v in (100000,):
                G[f'whatif_extra_{v}'] = await whatif(pg, 'extra', v, foto=f'G-{lang}-ysi-{v}.png' if lang == 'es' else None)
            G['sim_si_el_resto_va_a_ropa'] = await pg.evaluate("""()=>{const ds=S.debts.map(d=>({...d}));const mp=monthPayments();const k=ds.find(d=>d.id==='k'),r=ds.find(d=>d.id==='r');
                const nk=Math.ceil(k.balance+Math.round(k.balance*k.apr/1200)-mp.find(x=>x.d.id==='k').amount);k.balance=Math.max(0,k.balance-nk);r.balance=Math.max(0,r.balance-(100000-nk));const R=simulate(ds,S.budget,S.method);return {nk,resto:100000-nk,months:R.months,payoff:R.payoff};}""")
            G['errores'] = errs; await ctx.close()

            # ---------- consejos del día con solo cuotas (H5): 11 oct (tip04) y 18 nov (tip42)
            for reloj, nom in (('2026-10-11T10:00:00-06:00', 'oct11'), ('2026-11-18T10:00:00-06:00', 'nov18')):
                ctx, pg, errs = await nueva(b, ESTADOS['A'], lang, reloj)
                await tab(pg, 'savings')
                L[f'tip_{nom}'] = {'tipOfDay': await pg.evaluate("()=>{const n=today(),d=Math.floor((Date.UTC(n.getFullYear(),n.getMonth(),n.getDate())-Date.UTC(2026,0,1))/864e5);return 'tip'+String(((d%TIP_T.length)+TIP_T.length)%TIP_T.length+1).padStart(2,'0')}"),
                                   'tuplata_tip': limpio(await pg.evaluate("()=>{const e=$('moneyTip');return e?e.innerText:null}")), 'errores': errs}
                await ctx.close()

            # ---------- recorrido de Hoy, paso 4 (H3)
            ctx, pg, errs = await nueva(b, ESTADOS['A'], lang)
            await tab(pg, 'today')
            await pg.evaluate("()=>startTour('today',0)"); await pg.wait_for_timeout(900)
            pasos = []
            for _ in range(6):
                pasos.append([limpio(await pg.evaluate("()=>$('tourN').innerText")), limpio(await pg.evaluate("()=>$('tourT').innerText")), limpio(await pg.evaluate("()=>$('tourB').innerText"))])
                if await pg.evaluate("()=>tourI<0") : break
                await pg.click('#tourNext'); await pg.wait_for_timeout(900)
                if await pg.evaluate("()=>tourI<0"): break
            L['recorrido_hoy'] = pasos
            await tab(pg, 'debts'); L['deudas_tiene_primero'] = bool(re.search(r'Primero|First |le toca primero|goes first', limpio(await pg.evaluate("()=>$('view').innerText"))))
            L['recorrido_errores'] = errs; await ctx.close()
        await b.close()
    json.dump(out, open(os.path.join(SALIDA, 'repro-salida.json'), 'w'), ensure_ascii=False, indent=1)
    print(json.dumps(out, ensure_ascii=False, indent=1))


asyncio.run(main())
