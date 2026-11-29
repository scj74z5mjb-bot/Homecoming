# ysicuotas.py · spec punto 17b (Wilmer, 14 oct): un pago de una sola vez en ¿Y si…? («Pongo un pago extra») y las compras a cuotas.
# Escrita por quien NO construye (regla 12), desde el spec y desde docs/investigacion/2026-10-12/cuotas-ysi/INFORME.md (secciones 1, 4 y 6).
#
# La prueba: «lo que dice ¿Y si…? = lo que pasa si lo anotás».
#   1. Deudas → «¿Y si…?» → «Pongo un pago extra» → se escribe el monto → se lee el texto de #wRes.
#   2. Del texto se saca: cuánto va a cada deuda («así, una vez por deuda: …»), «Terminás N meses antes» / «no cambia» y «Pagás ₡X menos de intereses».
#   3. En una página nueva con el mismo estado, cada parte se anota con «Anotar un pago extra» (Hoy). Se compara con plan(): los meses, el mes en que termina
#      y los intereses. Lo de «antes» tiene que cuadrar: meses antes de anotar − N = meses después de anotar.
#   4. Aparte, un modelo propio en Python (sin intereses, escrito desde el spec 17b y no copiado de simulate) da los meses con el pago puesto en el mes 1.
#   5. Controles: sin pago de una vez, lo de más del mes sigue libre con solo cuotas (P2 b); «Gasto sorpresa» da lo mismo que v7.60.2; sin cuotas nada cambia.
# Todo en ES y EN, con el reloj fijo (14 oct 2026, 10:00, America/Costa_Rica) y sin errores de consola.
#
# Uso:   CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome python ysicuotas.py
#        APP=/ruta/a/otro/index.html python ysicuotas.py     (otra versión de la app; se sirve una copia de app/ con ese index.html)
#        SOLO=a65 python ysicuotas.py                        (los casos cuyo id contiene el texto; coma para varios)
#        LISTAR=1 lista los casos.
#        SALTAR=interes salta los casos «interes-*» (el desacuerdo de intereses con tarjeta que ya existía antes de 17b; por defecto SÍ corren y fallan)
# Imprime una línea JSON por caso y por idioma. Usa assert: corre todos los casos, imprime los que fallan en stderr y al final sale con código 1 (AssertionError).
import asyncio, os, sys, json, re, random, threading, functools, shutil, tempfile
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
APP_DIR = os.path.normpath(os.path.join(AQUI, '..', 'app'))
APP = os.path.abspath(os.environ.get('APP') or os.path.join(APP_DIR, 'index.html'))
_tmp = None
if os.path.normpath(APP) == os.path.join(APP_DIR, 'index.html'):
    CARPETA = APP_DIR
else:  # otra versión: copia de app/ (imágenes, manifiesto) con el index.html pedido
    _tmp = tempfile.mkdtemp(prefix='ysi-'); CARPETA = os.path.join(_tmp, 'app'); shutil.copytree(APP_DIR, CARPETA); shutil.copyfile(APP, os.path.join(CARPETA, 'index.html'))
KEY = re.search(r"const KEY='([^']+)'", open(os.path.join(CARPETA, 'index.html'), encoding='utf8').read()).group(1)

class H(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
while True:
    port = random.randint(20000, 60000)
    try: srv = ThreadingHTTPServer(('127.0.0.1', port), functools.partial(H, directory=CARPETA)); break
    except OSError: continue
threading.Thread(target=srv.serve_forever, daemon=True).start(); BASE = f'http://127.0.0.1:{port}'

# ---------- datos ----------
def cu(id, name, balance, cuota, due): return {'id': id, 'onb': False, 'name': name, 'type': 'cuotas', 'balance': balance, 'apr': 0, 'min': cuota, 'due': due, 'ins': 0}
def pr(id, name, balance, min, due, apr=0): return {'id': id, 'onb': False, 'name': name, 'type': 'loan', 'balance': balance, 'apr': apr, 'min': min, 'due': due, 'ins': 0}
def tj(id, name, balance, min, due, apr=36): return {'id': id, 'onb': False, 'name': name, 'type': 'card', 'balance': balance, 'apr': apr, 'min': min, 'due': due, 'ins': 0}
def estado(debts, lang, budget, method='snowball'):
    return {'lang': lang, 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 900000, 'hours': 173, 'essentials': 400000, 'payday': 30,
            'budget': budget, 'method': method, 'planDone': True, 'debts': debts, 'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'aguinaldo': 0, 'payments': [], 'toured': True,
            'tips': {'today': True, 'debts': True, 'money': True, 'progress': True}}

ROPA = lambda: cu('ropa', 'Ropa', 60000, 20000, 5)
TELE = lambda: cu('tele', 'Tele', 100000, 50000, 20)
CEL = lambda: cu('cel', 'Celular', 360000, 40000, 12)
# Cada caso: id, qué prueba, deudas, pago del mes, monto del pago extra, orden en que el spec 17b manda la plata (ids), parts = lo que el spec manda a cada deuda cuando la hoja
# lo dice (None: la hoja no dice adónde, todo va a la primera del orden), antes = «Terminás N meses antes» según el spec (None: no se fija), py = sin intereses, el modelo propio aplica.
CASOS = [
    dict(id='a65', que='Caso A del informe: ₡65,000 → Ropa ₡40,000 y Tele ₡25,000; «Terminás 1 mes antes»', debts=lambda: [ROPA(), TELE()], budget=70000, monto=65000, orden=['ropa', 'tele'], antes=1, parts=[('ropa', 40000), ('tele', 25000)], py=True),
    dict(id='a40', que='Caso A, ₡40,000: justo Ropa', debts=lambda: [ROPA(), TELE()], budget=70000, monto=40000, orden=['ropa', 'tele'], antes=1, parts=[('ropa', 40000)], py=True),
    dict(id='a30', que='Caso A, ₡30,000: no alcanza a pagar Ropa, la hoja no dice adónde; baja el saldo de Ropa (la de menor saldo) y adelanta la última', debts=lambda: [ROPA(), TELE()], budget=70000, monto=30000, orden=['ropa', 'tele'], antes=1, parts=None, py=True),
    dict(id='a300', que='Caso A, ₡300,000 (el monto con que se abre): alcanza para las dos', debts=lambda: [ROPA(), TELE()], budget=70000, monto=300000, orden=['ropa', 'tele'], antes=None, parts=[('ropa', 40000), ('tele', 50000)], py=True),
    dict(id='tres', que='Tres cuotas (+ Celular ₡360,000/₡40,000, pago ₡110,000), ₡300,000: Ropa y Tele pagadas y ₡210,000 a Celular; 9 meses → 4', debts=lambda: [ROPA(), TELE(), CEL()], budget=110000, monto=300000, orden=['ropa', 'tele', 'cel'], antes=5, parts=[('ropa', 40000), ('tele', 50000), ('cel', 210000)], py=True),
    dict(id='c', que='Caso C: Ropa ₡60,000/₡30,000 + Tele ₡100,000/₡10,000, pago ₡40,000, ₡50,000 → Ropa ₡30,000 y Tele ₡20,000; 10 meses → 8',
         debts=lambda: [cu('ropa', 'Ropa', 60000, 30000, 5), cu('tele', 'Tele', 100000, 10000, 20)], budget=40000, monto=50000, orden=['ropa', 'tele'], antes=2, parts=[('ropa', 30000), ('tele', 20000)], py=True),
    dict(id='avalancha', que='Caso A con el camino «avalancha»: las cuotas no cobran interés, mismo orden (menor saldo)', debts=lambda: [ROPA(), TELE()], budget=70000, monto=65000, orden=['ropa', 'tele'], antes=1, parts=[('ropa', 40000), ('tele', 25000)], py=True, method='avalanche'),
    dict(id='demas', que='Caso A con ₡30,000 de más cada mes (pago ₡100,000) y ₡65,000 de una vez: lo de más del mes no se suma al pago de una vez', debts=lambda: [ROPA(), TELE()], budget=100000, monto=65000, orden=['ropa', 'tele'], antes=1, parts=[('ropa', 40000), ('tele', 25000)], py=True),
    dict(id='cero', que='Préstamo al 0 % + dos cuotas: primero el préstamo, después las cuotas, aunque Ropa (₡60,000) tenga menos saldo que el préstamo (₡90,000)',
         debts=lambda: [pr('prest', 'Préstamo', 90000, 30000, 10), ROPA(), TELE()], budget=120000, monto=100000, orden=['prest', 'ropa', 'tele'], antes=1, parts=[('prest', 40000), ('ropa', 40000), ('tele', 20000)], py=True),
    dict(id='cero2', que='Préstamo al 0 % + dos cuotas, ₡30,000: todo al préstamo; las cuotas no reciben nada', debts=lambda: [pr('prest', 'Préstamo', 90000, 30000, 10), ROPA(), TELE()], budget=120000, monto=30000, orden=['prest', 'ropa', 'tele'], antes=None, parts=None, py=True),
    dict(id='g', que='Caso G: tarjeta ₡100,000 al 36 % (mínimo ₡10,000) + Ropa + Tele, pago ₡100,000, ₡100,000: la tarjeta primero, lo que sobra a Ropa',
         debts=lambda: [tj('tj', 'Tarjeta', 100000, 10000, 15), ROPA(), TELE()], budget=100000, monto=100000, orden=['tj', 'ropa', 'tele'], antes=1, parts=[('tj', 73000), ('ropa', 27000)], py=False),
    # Los intereses que dice la hoja contra los que da anotarlo, con una deuda que cobra intereses. NO es del punto 17b: el informe (Visto de paso 1) ya lo vio: ¿Y si…? cobra el interés del
    # mes sobre el saldo entero antes de restar el pago de una vez; anotarlo primero baja el saldo antes del interés. Va aparte para que se vea de quién es el desacuerdo.
    dict(id='interes-g', que='Caso G, solo los intereses (tarjeta al 36 % con cuotas): lo que dice «Pagás ₡X menos» contra lo que da anotarlo', debts=lambda: [tj('tj', 'Tarjeta', 100000, 10000, 15), ROPA(), TELE()], budget=100000, monto=100000, orden=['tj', 'ropa', 'tele'], antes=1, parts=[('tj', 73000), ('ropa', 27000)], py=False, interes=True),
    dict(id='interes-tj', que='Tarjeta sola (sin cuotas), ₡50,000 de una vez: lo que dice «Pagás ₡X menos» contra lo que da anotarlo', debts=lambda: [tj('tj', 'Tarjeta', 100000, 10000, 15)], budget=30000, monto=50000, orden=['tj'], antes=None, parts=None, py=False, interes=True),
    dict(id='interes-tj40', que='v7.61 (spec 17c): el control «sin-cuotas-tj40» con su ahorro de intereses contra lo que da anotarlo', debts=lambda: [tj('tj', 'Tarjeta', 100000, 10000, 15)], budget=40000, monto=40000, orden=['tj'], antes=None, parts=None, py=False, interes=True),
]
# «Gasto sorpresa» (monto de apertura, ₡450,000, sin ahorro) tiene que dar EXACTAMENTE lo de v7.60.2: texto y (meses, intereses) del motor
SORPRESA = [
    dict(id='a', debts=lambda: [ROPA(), TELE()], budget=70000),
    dict(id='cero', debts=lambda: [pr('prest', 'Préstamo', 90000, 30000, 10), ROPA(), TELE()], budget=120000),
    dict(id='g', debts=lambda: [tj('tj', 'Tarjeta', 100000, 10000, 15), ROPA(), TELE()], budget=100000),
]
# Sin compras a cuotas el pago de una vez no cambia: el texto es el de v7.60.2
SINCUOTAS = [
    dict(id='tj', debts=lambda: [tj('tj', 'Tarjeta', 100000, 10000, 15)], budget=40000, monto=73000),
    dict(id='tj40', debts=lambda: [tj('tj', 'Tarjeta', 100000, 10000, 15)], budget=40000, monto=40000),
    dict(id='dos', debts=lambda: [tj('tj', 'Tarjeta', 100000, 10000, 15), pr('prest', 'Préstamo', 90000, 30000, 10)], budget=80000, monto=120000),
]
# valores de v7.60.2 (v7602.html), copiados de su corrida (los mismos que da v7.61: «Gasto sorpresa» y lo que no tiene cuotas no cambian)
# v7.65 · spec 6n.11 (65-P2 A, tabla T5): los textos esperados pasan a cajitas (rótulo y número); los números son los mismos de la v7.60.2, pasados a mano
# según T5 («Tu ahorro cubre → f · Sale de tus pagos → v − f · Terminás después → meses»; «Con ₡N» ya no va en la línea; «Va a {name}.» y las cajitas)
SORPRESA_ESPERADO = {
    ('a', 'es'): ('Tu ahorro cubre ₡0 Sale de tus pagos ₡450,000 Terminás después 6 meses', (9, 0)),
    ('cero', 'es'): ('Tu ahorro cubre ₡0 Sale de tus pagos ₡450,000 Terminás después 4 meses', (7, 0)),
    ('g', 'es'): ('Tu ahorro cubre ₡0 Sale de tus pagos ₡450,000 Terminás después 5 meses', (8, 22423)),
    ('a', 'en'): ('Your savings cover ₡0 Comes out of your payments ₡450,000 You finish later 6 months', (9, 0)),
    ('cero', 'en'): ('Your savings cover ₡0 Comes out of your payments ₡450,000 You finish later 4 months', (7, 0)),
    ('g', 'en'): ('Your savings cover ₡0 Comes out of your payments ₡450,000 You finish later 5 months', (8, 22423)),
}
SINCUOTAS_ESPERADO = {
    ('tj', 'es'): 'Quedan pagadas todas tus deudas. Los otros ₡10,000 son tuyos: ponelos en tu ahorro. Anotalo en Hoy, en «Anotar un pago extra», una vez por deuda: ₡63,000 a Tarjeta.',
    ('dos', 'es'): 'Quedan pagadas todas tus deudas. Los otros ₡7,000 son tuyos: ponelos en tu ahorro. Anotalo en Hoy, en «Anotar un pago extra», una vez por deuda: ₡20,000 a Préstamo y ₡93,000 a Tarjeta.',
    ('tj', 'en'): 'All your debts get paid off. The other ₡10,000 is yours: put it in your savings. Log it on Today, in “Log an extra payment”, once per debt: ₡63,000 to Tarjeta.',
    ('dos', 'en'): 'All your debts get paid off. The other ₡7,000 is yours: put it in your savings. Log it on Today, in “Log an extra payment”, once per debt: ₡20,000 to Préstamo and ₡93,000 to Tarjeta.',
    ('tj40', 'es'): 'Va a Tarjeta. Terminás antes 1 mes Menos intereses ₡3,183',   # v7.61 (spec 17c, Wilmer 14 oct): el ahorro es el de anotarlo (v7.60.2 decía ₡1,947); lo comprueba «interes-tj40»; el resto del texto, igual
    ('tj40', 'en'): 'It goes to Tarjeta. You finish sooner 1 month Less interest ₡3,183',   # v7.61 (spec 17c, Wilmer 14 oct): el ahorro es el de anotarlo (v7.60.2 decía ₡1,947); lo comprueba «interes-tj40»; el resto del texto, igual
}

# ---------- modelo propio (Python), spec 17b, solo sin intereses ----------
def modelo(debts, budget, method, uno=0, ya=None):
    """Meses hasta pagar todo. ya: {id: monto} ya restado del saldo (lo anotado). uno: pago de una sola vez en el mes 1 (spec 17b)."""
    ds = [{'id': d['id'], 'cu': d['type'] == 'cuotas', 'b': float(d['balance'] - (ya or {}).get(d['id'], 0)), 'min': float(d['min'])} for d in debts]
    hoy = {d['id']: d['b'] for d in ds}
    for mes in range(1, 1201):
        if all(d['b'] <= .005 for d in ds): return mes - 1
        pot = budget + (uno if mes == 1 else 0)
        for d in ds:
            p = min(d['b'], d['min'], pot); d['b'] -= p; pot -= p
        for d in sorted([d for d in ds if not d['cu'] and d['b'] > .005], key=lambda d: d['b']):  # sin intereses los dos caminos mandan primero a la de menor saldo
            p = min(d['b'], pot); d['b'] -= p; pot -= p
        if mes == 1 and uno > 0:  # lo que sobra del pago de una vez va a las cuotas, de menor saldo de hoy, y les baja el saldo; lo de más del mes no se suma
            one = min(pot, uno)
            for d in sorted([d for d in ds if d['cu'] and d['b'] > .005], key=lambda d: hoy[d['id']]):
                p = min(d['b'], one); d['b'] -= p; one -= p
    return float('inf')

# ---------- página ----------
def num(s): return int(re.sub(r'\D', '', s) or 0)
async def pagina(b, est):
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica')
    pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
    pg.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' and 'Failed to load resource' not in m.text else None)
    await pg.clock.install(time='2026-10-14T10:00:00-06:00')
    await pg.goto(BASE + '/manifest.webmanifest'); await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(est)])
    await pg.goto(BASE + '/index.html'); await pg.wait_for_timeout(700); pg.errs = errs; return pg

async def leer_ysi(pg, k, monto):
    await pg.click('#nav [data-tab=debts]'); await pg.wait_for_timeout(450)
    await pg.click('#planCard [data-action=whatif], #view .rc-acciones [data-action=whatif]'); await pg.wait_for_timeout(450)
    if k != 'extra': await pg.click(f'#sheet [data-action=whatif][data-k={k}]'); await pg.wait_for_timeout(250)
    if monto is not None: await pg.fill('#wAmt', str(monto)); await pg.wait_for_timeout(250)
    return await pg.evaluate("()=>({txt:document.querySelector('#wRes').innerText.replace(/\\s+/g,' ').trim(), how:(document.querySelector('#wRes .hint:not(.wi-same)')||{innerText:''}).innerText.replace(/\\s+/g,' ').trim(), caj:[...document.querySelectorAll('#wRes .cajita')].map(c=>[(c.querySelector('.eyebrow')||{textContent:''}).textContent.trim(),(c.querySelector('.num')||{textContent:''}).textContent.trim()])})")   # v7.65 · 6n.11 (T5): los números van en cajitas; la instrucción es la .hint que no es «no cambia»

async def anotar(pg, id, monto):
    await pg.click('#nav [data-tab=today]'); await pg.wait_for_timeout(450)
    await pg.evaluate("document.querySelector('#extraCard [data-action=extra]').click()"); await pg.wait_for_timeout(450)
    await pg.select_option('#xDebt', id); await pg.fill('#xAmt', str(int(monto))); await pg.wait_for_timeout(150)
    await pg.evaluate("()=>{const b=document.querySelector('#sheet.open #xFromSeg [data-v=otro]');if(b)b.click();}")  # 6v8.78 (P210): «¿De dónde salió esta plata?» → «De otro lado», el pago extra de siempre (K175, 29 nov)
    await pg.click('[data-action=extra-confirm]'); await pg.wait_for_timeout(900)

PLAN = "()=>{const P=plan();return {ok:P.ok,months:P.months,interest:Math.round(P.interest),payoff:P.payoff,end:P.ok?monthsLabel(P.months):null,bal:S.debts.map(d=>[d.id,Math.round(d.balance)])}}"

def de_cajitas(caj, txt, todas):
    """v7.65 · 6n.11 (T5): «Terminás antes» → los meses; «Menos intereses» → lo que baja, «Más intereses» → lo que sube (se lee con signo menos, como 8e.8);
    sin cajita de intereses (da ₡0) y con algo que decir de los meses, el ahorro es 0 (antes la frase decía «₡0 menos»)"""
    d = {e: n for e, n in (caj or [])}
    m = next((d[k] for k in ('Terminás antes', 'You finish sooner') if k in d), None)
    antes = int(re.match(r'\d+', m).group()) if m else None
    igual = ('El mes en que terminás todo no cambia' in txt) or ('The month you finish everything stays the same' in txt)
    i = next((num(d[k]) for k in ('Menos intereses', 'Less interest') if k in d), None)
    if i is None: i = next((-num(d[k]) for k in ('Más intereses', 'More interest') if k in d), None)
    if i is None and not todas and (antes is not None or igual): i = 0
    return antes, igual, i

def analizar(txt, how, lang, nombres, caj=()):
    es = lang == 'es'
    todas = ('Quedan pagadas todas tus deudas' in txt) if es else ('All your debts get paid off' in txt)   # v7.65 · 6n.11: wi_all / wi_c_all_fund
    antes, igual, interes = de_cajitas(caj, txt, todas)
    partes = []
    for id, nm in nombres.items():
        mm = re.search(r'₡([\d.,]+) (?:a|to) ' + re.escape(nm) + r'(?![\wáéíóúñ])', how)
        if mm: partes.append((mm.start(), id, num(mm.group(1))))
    partes.sort()
    return dict(antes=antes, igual=igual, interes=interes, todas=todas, partes=[(a, b) for _, a, b in partes])

async def caso_par(b, c, lang):
    """el par: ¿Y si…? en una página, anotar lo que dice en otra"""
    debts = c['debts'](); nombres = {d['id']: d['name'] for d in debts}; method = c.get('method', 'snowball')
    pg = await pagina(b, estado(debts, lang, c['budget'], method))
    antes = await pg.evaluate(PLAN)
    motor = await pg.evaluate("(v)=>{const R=simulate(S.debts,S.budget,S.method,{oneTime:v});return {ok:R.ok,months:R.months,interest:Math.round(R.interest),payoff:R.payoff}}", c['monto'])
    r = await leer_ysi(pg, 'extra', c['monto']); a = analizar(r['txt'], r['how'], lang, nombres, r['caj'])
    fin_dicho = await pg.evaluate("(n)=>n>0?monthsLabel(n):null", antes['months'] - (a['antes'] or 0))  # el mes en que termina si es verdad lo que dice la hoja
    errs1 = list(pg.errs); await pg.context.close()
    partes = a['partes'] or [(c['orden'][0], min(c['monto'], next(d['balance'] for d in debts if d['id'] == c['orden'][0])))]  # si la hoja no dice adónde: todo a la primera del orden
    pg2 = await pagina(b, estado(c['debts'](), lang, c['budget'], method))
    for id, v in partes: await anotar(pg2, id, v)
    despues = await pg2.evaluate(PLAN); errs2 = list(pg2.errs); await pg2.context.close()
    out = dict(caso=c['id'], lang=lang, texto=r['txt'], partes=a['partes'], dice_antes=a['antes'], dice_igual=a['igual'], dice_interes=a['interes'], meses_hoy=antes['months'], meses_motor=motor['months'],
               meses_anotado=despues['months'], fin_dicho=fin_dicho, fin_anotado=despues['end'], interes_hoy=antes['interest'], interes_motor=motor['interest'], interes_anotado=despues['interest'], saldos=despues['bal'])
    fallas = []
    def ok(cond, msg):
        if not cond: fallas.append(msg)
    # 1 · el texto
    ok(a['antes'] is not None or a['igual'] or a['todas'], f'el texto no dice ni «antes» ni «no cambia» ni «todas pagadas»: {r["txt"]}')
    if c['parts'] is not None: ok(a['partes'] == c['parts'], f'adónde va: la hoja dice {a["partes"]} y el spec manda {c["parts"]}')
    elif a['partes']: ok([p[0] for p in a['partes']] == c['orden'][:len(a['partes'])], f'el orden de las partes {a["partes"]} no es el del spec {c["orden"]}')
    if a['partes'] and not a['todas']: ok(sum(v for _, v in a['partes']) == c['monto'], f'las partes {a["partes"]} no suman el monto {c["monto"]}')
    if c['antes'] is not None: ok(a['antes'] == c['antes'], f'«Terminás N antes»: la hoja dice {a["antes"]} (igual={a["igual"]}) y el spec da {c["antes"]}')
    # 2 · lo anotado contra lo dicho (el corazón de la prueba)
    if a['todas']: ok(despues['months'] <= 1, f'la hoja dice que quedan pagadas todas; anotado el plan sigue en {despues["months"]} meses')
    elif a['antes'] is not None: ok(antes['months'] - a['antes'] == despues['months'], f'la hoja dice «terminás {a["antes"]} antes» ({antes["months"]}→{antes["months"] - a["antes"]}); anotado da {despues["months"]}')
    elif a['igual']: ok(antes['months'] == despues['months'], f'la hoja dice «no cambia» ({antes["months"]}); anotado da {despues["months"]}')
    if not a['todas'] and (a['antes'] is not None or a['igual']): ok(despues['end'] == fin_dicho, f'mes en que termina: la hoja lleva a «{fin_dicho}» y anotado es «{despues["end"]}»')
    if a['interes'] is not None and (c['py'] or c.get('interes')): ok(antes['interest'] - despues['interest'] == a['interes'], f'intereses: la hoja dice ₡{a["interes"]} menos; anotado {antes["interest"]}→{despues["interest"]}')
    # 3 · el motor (lo que calcula ¿Y si…?) contra lo anotado, deuda por deuda
    ok(motor['months'] == despues['months'], f'el motor con el pago extra da {motor["months"]} meses; anotado da {despues["months"]}')
    if c['py']:
        if not a['todas']: ok(all(motor['payoff'].get(k) == despues['payoff'].get(k) for k in nombres), f'cuándo termina cada una: motor {motor["payoff"]}; anotado {despues["payoff"]}')
    # 4 · modelo propio
    if c['py']:
        mod_hoy = modelo(debts, c['budget'], method); mod_con = modelo(debts, c['budget'], method, uno=c['monto']); mod_anot = modelo(debts, c['budget'], method, ya=dict(partes))
        out.update(py_hoy=mod_hoy, py_con_pago=mod_con, py_anotado=mod_anot)
        ok(mod_hoy == antes['months'], f'modelo propio: hoy {mod_hoy}, la app {antes["months"]}')
        ok(mod_con == despues['months'], f'modelo propio: con el pago de una vez {mod_con}; anotado en la app {despues["months"]}')
        ok(mod_anot == despues['months'], f'modelo propio: con lo anotado {mod_anot}; la app {despues["months"]}')
    ok(not errs1 and not errs2, f'errores de consola: {errs1 + errs2}')
    out['ok'] = not fallas; out['fallas'] = fallas; print(json.dumps(out, ensure_ascii=False)); return fallas

async def caso_libre(b, lang):
    """P2 b sigue valiendo para lo de más de cada mes: con solo cuotas y sin pago de una vez, el plan no cambia y lo de más queda libre"""
    debts = [ROPA(), TELE()]; pg = await pagina(b, estado(debts, lang, 100000))
    r = await pg.evaluate("""()=>{const a=simulate(S.debts,S.budget,S.method,{trace:true}),z=simulate(S.debts,S.budget,S.method,{oneTime:0,trace:true}),p=plan();
      return {meses:p.months,interes:p.interest,cero:z.months,alloc:a.alloc,target:a.target,iguales:JSON.stringify(a)===JSON.stringify(z)}}""")
    errs = pg.errs; await pg.context.close()
    mod = modelo(debts, 100000, 'snowball'); out = dict(caso='libre', lang=lang, py=mod, errores=errs, **r); fallas = []
    if r['meses'] != 3 or mod != 3: fallas.append(f'sin pago de una vez el plan (Ropa 3 cuotas, Tele 2) tenía que dar 3 meses; app {r["meses"]}, modelo {mod}')
    if not r['iguales']: fallas.append('simulate con oneTime:0 no es igual a simulate sin pago de una vez')
    if r['alloc'] != [20000, 50000]: fallas.append(f'lo de más del mes llegó a una cuota: el mes 1 recibe {r["alloc"]} y tenía que ser [20000, 50000] (P2 b)')
    if r['target'] is not None: fallas.append(f'con solo cuotas no hay meta del mes (target) y la app dice {r["target"]}')
    if errs: fallas.append(f'errores de consola: {errs}')
    out['ok'] = not fallas; out['fallas'] = fallas; print(json.dumps(out, ensure_ascii=False)); return fallas

async def caso_sorpresa(b, c, lang):
    pg = await pagina(b, estado(c['debts'](), lang, c['budget']))
    P = await pg.evaluate(PLAN); r = await leer_ysi(pg, 'surprise', None)
    R = await pg.evaluate("()=>{const R=simulate(S.debts,S.budget,S.method,{oneTime:-450000});return [R.months,Math.round(R.interest)]}")
    errs = pg.errs; await pg.context.close()
    esp = SORPRESA_ESPERADO.get((c['id'], lang)); out = dict(caso='sorpresa-' + c['id'], lang=lang, texto=r['txt'], motor=R, meses_hoy=P['months'], errores=errs); fallas = []
    if esp is None: fallas.append('sin texto esperado de v7.60.2')
    else:
        if r['txt'] != esp[0]: fallas.append(f'«Gasto sorpresa» cambió: v7.60.2 decía «{esp[0]}» y sale «{r["txt"]}»')
        if R != list(esp[1]): fallas.append(f'«Gasto sorpresa», motor (meses, intereses): v7.60.2 daba {esp[1]} y da {R}')
    if errs: fallas.append(f'errores de consola: {errs}')
    out['ok'] = not fallas; out['fallas'] = fallas; print(json.dumps(out, ensure_ascii=False)); return fallas

async def caso_sincuotas(b, c, lang):
    pg = await pagina(b, estado(c['debts'](), lang, c['budget']))
    r = await leer_ysi(pg, 'extra', c['monto']); errs = pg.errs; await pg.context.close()
    esp = SINCUOTAS_ESPERADO.get((c['id'], lang)); out = dict(caso='sin-cuotas-' + c['id'], lang=lang, texto=r['txt'], errores=errs); fallas = []
    if esp is None: fallas.append('sin texto esperado de v7.60.2')
    elif r['txt'] != esp: fallas.append(f'sin compras a cuotas el texto cambió: v7.60.2 decía «{esp}» y sale «{r["txt"]}»')
    if errs: fallas.append(f'errores de consola: {errs}')
    out['ok'] = not fallas; out['fallas'] = fallas; print(json.dumps(out, ensure_ascii=False)); return fallas

async def main():
    solo = [s for s in os.environ.get('SOLO', '').split(',') if s]
    if os.environ.get('LISTAR'):
        for c in CASOS: print(c['id'], '·', c['que'])
        print('libre · sin pago de una vez, lo de más del mes sigue libre con solo cuotas')
        for c in SORPRESA: print('sorpresa-' + c['id'])
        for c in SINCUOTAS: print('sin-cuotas-' + c['id'])
        return
    saltar = [s for s in os.environ.get('SALTAR', '').split(',') if s]  # SALTAR=interes salta los casos de intereses con deudas que cobran (desacuerdo de antes de 17b, ver arriba)
    quiere = lambda id: (not solo or any(s in id for s in solo)) and not any(s in id for s in saltar)
    todas = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        for lang in ['es', 'en']:
            for c in CASOS:
                if quiere(c['id']): todas += [(c['id'] + '/' + lang, f) for f in await caso_par(b, c, lang)]
            if quiere('libre'): todas += [('libre/' + lang, f) for f in await caso_libre(b, lang)]
            for c in SORPRESA:
                if quiere('sorpresa-' + c['id']): todas += [('sorpresa-' + c['id'] + '/' + lang, f) for f in await caso_sorpresa(b, c, lang)]
            for c in SINCUOTAS:
                if quiere('sin-cuotas-' + c['id']): todas += [('sin-cuotas-' + c['id'] + '/' + lang, f) for f in await caso_sincuotas(b, c, lang)]
        await b.close()
    if _tmp: shutil.rmtree(_tmp, ignore_errors=True)
    for k, f in todas: print('FALLA', k, '·', f, file=sys.stderr)
    assert not todas, f'{len(todas)} fallas en {len(set(k for k, _ in todas))} casos/idioma (ver arriba)'
    print('TODO PASA', os.path.relpath(APP))
asyncio.run(main())
