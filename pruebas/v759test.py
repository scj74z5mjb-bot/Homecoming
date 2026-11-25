# v759test.py · v7.59 «Matemática» (spec 6l S: 8, pago a medias, D1, D7 fila; 6l U7: W1, W2; 6l U2 entero; 6l U «Orden de construcción»)
# Escrita desde el spec por quien NO construye (regla 12). Cada caso nombra el punto del spec que prueba y compara VALORES: un caso cuyo
# comportamiento nuevo no existe todavía falla porque lee otro valor (o ninguno), no porque se caiga.
#
# Uso:  CHROME=/ruta/chromium python v759test.py [carpeta-de-la-app]      (sin argumento: ../app si existe; si no, base/app junto a este archivo)
#       SOLO=u2-04 python v759test.py        (los casos cuyo id o nombre contiene el texto; coma para varios)
#       MOTORES=chromium,webkit  (por defecto los dos; los casos de pantalla corren en ambos, los de cuenta solo en chromium)
#       LISTAR=1  lista los casos.
# Reloj fijo: sábado 3 de octubre de 2026, 10:00 (-06:00), salvo donde el caso dice otra cosa. Puertos al azar entre 20000 y 60000.
# Sale con código 1 si algún caso FALLA o se CAE (EXCEPCION = un defecto de la prueba, no de la app). Un caso «control» pasa con la base por
# diseño (el comportamiento ya existe) y trae su mutación en LEEME.md.
import asyncio, datetime, functools, json, math, os, random, re, socket, sys, threading, time, traceback
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright
from _pant781 import toca_afuera  # v7.81 · spec 6v.2 d: una pantalla completa no tiene afuera; se cierra con «‹ Atrás»

AQUI = os.path.dirname(os.path.abspath(__file__))
_arg = sys.argv[1] if len(sys.argv) > 1 else os.environ.get('APP')
CARPETA = os.path.abspath(_arg) if _arg else (os.path.join(AQUI, '..', 'app') if os.path.exists(os.path.join(AQUI, '..', 'app', 'index.html')) else os.path.join(AQUI, 'base', 'app'))
if CARPETA.endswith('.html'): CARPETA = os.path.dirname(CARPETA)
CHROME = os.environ.get('CHROME') or ('/opt/pw-browsers/chromium-1194/chrome-linux/chrome' if os.path.exists('/opt/pw-browsers/chromium-1194/chrome-linux/chrome') else None)
RELOJ = '2026-10-03T10:00:00-06:00'
FUENTE_HTML = open(os.path.join(CARPETA, 'index.html'), encoding='utf8').read()
KEY = re.search(r"const KEY='([^']+)'", FUENTE_HTML).group(1)


def _puerto():
    for _ in range(300):
        p = random.randint(20000, 60000)
        with socket.socket() as s:
            try: s.bind(('127.0.0.1', p)); return p
            except OSError: pass
    raise RuntimeError('sin puerto libre')


class _H(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


for _ in range(20):
    try:
        _SRV = ThreadingHTTPServer(('127.0.0.1', _puerto()), functools.partial(_H, directory=CARPETA)); break
    except OSError: continue
threading.Thread(target=_SRV.serve_forever, daemon=True).start()
BASE = f'http://127.0.0.1:{_SRV.server_address[1]}'; APP = BASE + '/index.html'


# ---------------------------------------------------------------- observaciones (nada lanza: todo se compara)
class Obs:
    def __init__(s): s.mal = []; s.n = 0; s.info = {}
    def eq(s, rotulo, obtenido, esperado):
        s.n += 1
        if obtenido != esperado: s.mal.append(f'{rotulo}: obtuve {obtenido!r}, esperaba {esperado!r}')
    def cerca(s, rotulo, obtenido, esperado, tol):
        s.n += 1
        if obtenido is None or abs(obtenido - esperado) > tol: s.mal.append(f'{rotulo}: obtuve {obtenido!r}, esperaba {esperado!r} ±{tol}')
    def si(s, rotulo, cond, dato=None):
        s.n += 1
        if not cond: s.mal.append(f'{rotulo}' + (f' (visto: {dato!r})' if dato is not None else ''))
    def tiene(s, rotulo, texto, trozo):
        s.n += 1
        if trozo not in (texto or ''): s.mal.append(f'{rotulo}: no aparece {trozo!r} en {(texto or "")[:300]!r}')
    def no_tiene(s, rotulo, texto, trozo):
        s.n += 1
        if trozo in (texto or ''): s.mal.append(f'{rotulo}: aparece {trozo!r} en {(texto or "")[:300]!r}')


CASOS = []   # (id, nombre, pantalla, control, fn)


def caso(id, nombre, pantalla=True, control=False):
    def d(fn): CASOS.append((id, nombre, pantalla, control, fn)); return fn
    return d


# ---------------------------------------------------------------- estado a mano (forma de lista6l/_comun.py)
def deuda(id, name, type, balance, min, due, apr=None, **k):
    d = {'id': id, 'onb': False, 'name': name, 'type': type, 'balance': balance, 'apr': (0 if type == 'cuotas' else 30) if apr is None else apr, 'min': min, 'due': due, 'ins': 0}
    d.update(k); return d


def estado(debts, payments=(), **k):
    e = {'lang': 'es', 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 900000, 'hours': 173, 'essentials': 400000,
         'payday': 30, 'budget': 100000, 'method': 'snowball', 'planDone': True, 'debts': list(debts), 'fund': {'balance': 0, 'monthly': 0}, 'yearly': [],
         'aguinaldo': 0, 'payments': list(payments), 'toured': True, 'tips': {'today': True, 'debts': True, 'money': True, 'progress': True}}
    e.update(k); return e


def pago(id, debt, date, total, interest=0, **k):
    p = {'id': id, 'debt': debt, 'date': date, 'total': total, 'interest': interest, 'ins': 0}; p.update(k); return p


def bienvenida_deuda(balance=400000, minimo=40000, **k):
    return deuda('onb', 'Todas mis deudas', 'loan', balance, minimo, 15, apr=20, onb=True, aprAssumed=True, **k)


# ---------------------------------------------------------------- páginas
class Pagina:
    def __init__(s, pg, errs, ctx): s.pg = pg; s.errs = errs; s.ctx = ctx
    async def ev(s, js, arg=None): return await s.pg.evaluate(js, arg)
    async def esperar(s, ms=450): await s.pg.wait_for_timeout(ms)
    async def ir(s, tab):
        await s.pg.click(f'.tabs [data-tab={tab}]'); await s.esperar(500)
    async def texto(s, sel):
        return limpio(await s.ev("(q)=>{const e=document.querySelector(q);return e?e.innerText:''}", sel))
    async def hoja(s):
        # v7.81 · spec 6v.2 b/c: en una pantalla completa (#sheet.full) el título está en la franja #fullT y el h3 va escondido; se pone delante, como antes salía el h3
        return limpio(await s.ev("()=>{const e=document.getElementById('sheetBody')||document.getElementById('sheet'),sh=document.getElementById('sheet'),ft=document.getElementById('fullT');return (sh&&sh.classList.contains('full')&&ft?ft.textContent+'\\n':'')+(e?e.innerText:'')}"))
    async def hoja_abierta(s):
        return await s.ev("()=>{const e=document.getElementById('sheet');return !!e&&e.classList.contains('open')}")
    async def cerrar_hojas(s):
        for _ in range(6):
            if not await s.hoja_abierta(): break
            await toca_afuera(s.pg, position={'x': 100, 'y': 8}); await s.esperar(450)
    async def cerrar(s): await s.ctx.close()


def limpio(t):
    return re.sub(r'\s+', ' ', (t or '').replace(' ', ' ').replace(' ', ' ')).strip()


class Entorno:
    def __init__(s, navegadores): s.nav = navegadores; s.abiertas = []; s.motor = 'chromium'
    async def nueva(s, est, reloj=RELOJ, W=390, H=844, lang='es', tema='light', reducir=True):
        est = json.loads(json.dumps(est)); est['lang'] = lang; est['theme'] = tema
        b = s.nav[s.motor]
        ctx = await b.new_context(viewport={'width': W, 'height': H}, locale='es-CR' if lang == 'es' else 'en-US', timezone_id='America/Costa_Rica', service_workers='block',
                                  reduced_motion='reduce' if reducir else 'no-preference')
        ctx.set_default_timeout(15000); ctx.set_default_navigation_timeout(60000)
        pg = await ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
        pg.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' and 'favicon' not in (m.location.get('url', '') or '') and 'Failed to load resource' not in m.text else None)
        if reloj: await pg.clock.install(time=reloj)
        await pg.goto(BASE + '/manifest.webmanifest')
        await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(est)])
        await pg.goto(APP); await pg.wait_for_timeout(900)
        P = Pagina(pg, errs, ctx); s.abiertas.append(P)
        await P.ev("()=>{try{S.tips={today:true,debts:true,money:true,progress:true};S.toured=true;save(true);}catch(e){}}")
        sk = pg.locator('#tourSkip')
        if await sk.count() and await sk.first.is_visible():
            await sk.first.click(); await P.esperar(400)
        return P
    async def cerrar_todo(s):
        for P in s.abiertas:
            try: await P.ctx.close()
            except Exception: pass
        s.abiertas = []


# ---------------------------------------------------------------- «Ya pagué»: ayudas
async def abrir_pago(P, did, monto, espera=550):
    """Abre la hoja «Ya pagué» de la deuda con ese monto de entrada (lo mismo que hace el botón de Hoy o el de la fila)."""
    await P.ev("([i,a])=>shPay(i,a)", [did, monto]); await P.esperar(espera)
    await P.ev("()=>document.querySelectorAll('#sheet details').forEach(x=>x.open=true)")   # v7.65 · 6n.10 h: los campos, #pHint y la fecha van dentro de «Cambiar intereses o fecha»; se abre como lo haría la persona


async def campo(P, id_):
    """El valor numérico del campo (num(): lee '18,600' y '18600' igual, como pide el spec 6l U2)."""
    return await P.ev("(i)=>document.getElementById(i)?num(i):null", id_)


async def linea_pago(P):
    """Texto de la hoja «Ya pagué» (sin el título): ahí sale la línea pay_hint / pay_int_*."""
    return await P.hoja()


async def confirmar_pago(P, espera=900):
    await P.pg.click('#sheet [data-action=pay-confirm]'); await P.esperar(espera)


async def saldo(P, did):
    return await P.ev("(i)=>{const d=S.debts.find(x=>x.id===i);return d?d.balance:null}", did)


def fmt_apr(x):
    return ('%g' % x)

# textos del spec 6l U2 (tabla «Textos»; la fuente es el spec, no la app); v7.65 · spec 6n.2 (P31): el «%» va pegado al número
U2_ES = {
    'pay_int_est_card': 'Calculado con tu tasa ({apr}%). Si tu estado de cuenta dice otro número, cambialo.',
    'pay_int_est_loan': 'Calculado con tu tasa ({apr}%). Si tu comprobante dice otro número, cambialo.',
    'pay_int_est_guess': 'Calculado con {apr}% porque no sabés tu tasa. Buscala en tu estado de cuenta o en tu comprobante.',
    'pay_int_est_assumed': 'Calculado con {apr}%, una tasa que supusimos. Buscá la tuya en tu estado de cuenta o en tu comprobante.',
    'pay_int_done': 'Los intereses de este mes ya están en tu pago del {date}.',
    'pay_int_eq': 'Este pago cubre justo los intereses que faltan este mes: la deuda no baja.',
    'pay_int_over': 'Este pago no alcanza para los intereses del mes (unos {interest}). Si no pagás más este mes, la deuda sube.',
}
U2_EN = {
    'pay_int_est_card': 'Worked out with your rate ({apr}%). If your statement shows a different number, change it.',
    'pay_int_est_loan': 'Worked out with your rate ({apr}%). If your receipt shows a different number, change it.',
    'pay_int_est_guess': "Worked out at {apr}% because you don't know your rate. Look for it on your statement or receipt.",
    'pay_int_est_assumed': 'Worked out at {apr}%, a rate we assumed. Look for yours on your statement or receipt.',
    'pay_int_done': "This month's interest is already in your payment on {date}.",
    'pay_int_eq': "This payment exactly covers the interest still due this month: the debt doesn't go down.",
    'pay_int_over': "This payment doesn't cover this month's interest (about {interest}). If you don't pay more this month, the debt goes up.",
}


def u2(clave, lang='es', **k):
    s = (U2_ES if lang == 'es' else U2_EN)[clave]
    for a, b in k.items(): s = s.replace('{' + a + '}', str(b))
    return s


FRAG_ES = {'pay_int_est_card': 'estado de cuenta dice otro número', 'pay_int_est_loan': 'comprobante dice otro número', 'pay_int_est_guess': 'porque no sabés tu tasa',
           'pay_int_est_assumed': 'una tasa que supusimos', 'pay_int_done': 'ya están en tu pago del', 'pay_int_eq': 'cubre justo los intereses que faltan',
           'pay_int_over': 'no alcanza para los intereses del mes'}
FRAG_EN = {'pay_int_est_card': 'statement shows a different number', 'pay_int_est_loan': 'receipt shows a different number', 'pay_int_est_guess': "because you don't know your rate",
           'pay_int_est_assumed': 'a rate we assumed', 'pay_int_done': 'is already in your payment on', 'pay_int_eq': 'exactly covers the interest still due',
           'pay_int_over': "doesn't cover this month's interest"}


def lineas_u2(texto, lang='es'):
    """Cuáles de las siete líneas pay_int_* se ven en el texto (por un trozo fijo de cada frase del spec)."""
    fr = FRAG_ES if lang == 'es' else FRAG_EN
    return sorted(k for k, v in fr.items() if v in texto)


HINT_VIEJO = {'es': 'Lo que pagás por encima de los intereses baja tu deuda', 'en': 'What you pay above the interest lowers your debt'}   # v7.65 · 6n.10 g: pay_hint es F3 (65-P1 A: va afuera, debajo de las cajitas)


# ================================================================= U2 · «Ya pagué» con el interés del mes (spec 6l U2, tabla de pruebas 1–22)
def tarjeta620(**k): return deuda('t1', 'Tarjeta BAC', 'card', 620000, 55500, 15, apr=36, **k)


@caso('u2-01', 'U2 prueba 1 + regla 8 · tarjeta ₡620,000 al 36 %: el campo trae 18600, sale pay_int_est_card (y NO pay_hint), vista previa ₡121,400 con ₡140,000')
async def u2_01(E, o):
    for lang in ('es', 'en'):
        P = await E.nueva(estado([tarjeta620()], budget=140000), lang=lang)
        await abrir_pago(P, 't1', 140000)
        tx = await linea_pago(P)
        o.eq(f'{lang} interés del campo', await campo(P, 'pInt'), 18600)
        o.eq(f'{lang} líneas pay_int_*', lineas_u2(tx, lang), ['pay_int_est_card'])
        o.tiene(f'{lang} frase exacta', tx, u2('pay_int_est_card', lang, apr='36'))
        o.no_tiene(f'{lang} F3 dentro de #pHint (65-P1 A: #pHint lleva solo la línea de U2)', await P.ev("()=>document.getElementById('pHint').textContent"), HINT_VIEJO[lang])
        o.tiene(f'{lang} vista previa', tx, '121,400')
        await P.cerrar()


@caso('u2-02', 'U2 prueba 2 · préstamo (carro ₡9,200,000 al 11.5 %, póliza ₡18,000): interés 88167 y póliza 18000 sin sumarse dos veces; pay_int_est_loan')
async def u2_02(E, o):
    P = await E.nueva(estado([deuda('c1', 'Carro', 'loan', 9200000, 160000, 15, apr=11.5, ins=18000)], budget=160000))
    await abrir_pago(P, 'c1', 160000)
    tx = await linea_pago(P)
    o.eq('interés del campo', await campo(P, 'pInt'), 88167)
    o.eq('póliza del campo', await campo(P, 'pIns'), 18000)
    o.eq('líneas', lineas_u2(tx), ['pay_int_est_loan'])
    o.tiene('frase', tx, u2('pay_int_est_loan', apr='11.5'))
    # el capital que baja es total − interés − póliza
    await confirmar_pago(P)
    o.cerca('saldo después', await saldo(P, 'c1'), 9200000 - (160000 - 88167 - 18000), 0.01)
    await P.cerrar()


@caso('u2-03', 'U2 prueba 3 (control) · compra a cuotas: sin campo de intereses ni líneas pay_int_*', control=True)
async def u2_03(E, o):
    P = await E.nueva(estado([deuda('q1', 'Celular', 'cuotas', 360000, 40000, 15)], budget=40000))
    await abrir_pago(P, 'q1', 40000)
    tx = await linea_pago(P)
    o.eq('hay campo pInt', await P.ev("()=>!!document.getElementById('pInt')"), False)
    o.eq('líneas', lineas_u2(tx), [])
    await P.cerrar()


@caso('u2-04', 'U2 prueba 4 + regla 7 · «No la sé» usa la tasa GUARDADA (36.48 / 30.11) con pay_int_guess; la de la bienvenida, 20 con pay_int_est_assumed; no capRate() en vivo')
async def u2_04(E, o):
    for lang in ('es', 'en'):
        P = await E.nueva(estado([deuda('t1', 'Tarjeta', 'card', 620000, 55500, 15, apr=36.48, aprUnknown=True), deuda('l1', 'Prestamo', 'loan', 620000, 55500, 15, apr=36.48, aprUnknown=True)], budget=120000), lang=lang)
        for did, nombre in (('t1', 'tarjeta'), ('l1', 'préstamo')):
            await abrir_pago(P, did, 100000); tx = await linea_pago(P)
            o.eq(f'{lang} {nombre} «No la sé»: interés (36.48 %)', await campo(P, 'pInt'), 18848)
            o.eq(f'{lang} {nombre} líneas', lineas_u2(tx, lang), ['pay_int_est_guess'])
            o.tiene(f'{lang} {nombre} frase con 36.48', tx, u2('pay_int_est_guess', lang, apr='36.48'))
            await P.cerrar_hojas()
        await P.cerrar()
    # dólares: tope 30.11
    P = await E.nueva(estado([deuda('t1', 'Tarjeta', 'card', 5000, 300, 15, apr=30.11, aprUnknown=True)], cur='$', budget=600))
    await abrir_pago(P, 't1', 600); tx = await linea_pago(P)
    o.cerca('dólares «No la sé»: interés', await campo(P, 'pInt'), 125.46, 0.001)
    o.tiene('dólares: frase con 30.11', tx, u2('pay_int_est_guess', apr='30.11'))
    await P.cerrar()
    # tasa guardada, no en vivo: creada en colones (36.48) y la moneda pasa a dólares en Ajustes
    P = await E.nueva(estado([deuda('t1', 'Tarjeta', 'card', 5000, 300, 15, apr=36.48, aprUnknown=True)], cur='$', budget=600))
    await abrir_pago(P, 't1', 600); tx = await linea_pago(P)
    o.cerca('tasa guardada 36.48 aunque la moneda sea $ (daría 125.46 si llamara capRate() en vivo)', await campo(P, 'pInt'), 152.0, 0.001)
    o.tiene('frase con 36.48', tx, u2('pay_int_est_guess', apr='36.48'))
    await P.cerrar()
    # la deuda de la bienvenida: 20 %, supuesta (no «porque no sabés»)
    for lang in ('es', 'en'):
        P = await E.nueva(estado([bienvenida_deuda(400000, 40000)], budget=40000, planDone=False), lang=lang)
        await abrir_pago(P, 'onb', 40000); tx = await linea_pago(P)
        o.eq(f'{lang} bienvenida: interés al 20 %', await campo(P, 'pInt'), 6667)
        o.eq(f'{lang} bienvenida: líneas', lineas_u2(tx, lang), ['pay_int_est_assumed'])
        o.tiene(f'{lang} bienvenida: frase con 20', tx, u2('pay_int_est_assumed', lang, apr='20'))
        await P.cerrar()


async def tarjeta_quincena(E, **k):
    return await E.nueva(estado([tarjeta620()], budget=140000, **k))


@caso('u2-05', 'U2 prueba 5 + reglas 2–3 · quincena: 1.º de ₡15,000 → 15000 con pay_int_over; 2.º de ₡30,000 → 3600; de ₡3,600 → 3600 con pay_int_eq; de ₡2,000 → 2000 con pay_int_over')
async def u2_05(E, o):
    for lang in ('es', 'en'):
        P = await tarjeta_quincena(E) if lang == 'es' else await E.nueva(estado([tarjeta620()], budget=140000), lang='en')
        await abrir_pago(P, 't1', 15000); tx = await linea_pago(P)
        o.eq(f'{lang} 1.er pago: campo', await campo(P, 'pInt'), 15000)
        o.eq(f'{lang} 1.er pago: línea', lineas_u2(tx, lang), ['pay_int_over'])
        o.tiene(f'{lang} 1.er pago: frase con el interés del mes (₡18,600)', tx, u2('pay_int_over', lang, interest='₡18,600'))
        await confirmar_pago(P)
        o.cerca(f'{lang} saldo tras el 1.er pago (todo interés)', await saldo(P, 't1'), 620000, 0.01)
        for monto, campo_esp, clave in ((30000, 3600, 'pay_int_est_card'), (3600, 3600, 'pay_int_eq'), (2000, 2000, 'pay_int_over')):
            await abrir_pago(P, 't1', monto); tx = await linea_pago(P)
            o.eq(f'{lang} 2.º pago de {monto}: campo', await campo(P, 'pInt'), campo_esp)
            o.eq(f'{lang} 2.º pago de {monto}: línea', lineas_u2(tx, lang), [clave])
            await P.cerrar_hojas()
        await P.cerrar()


@caso('u2-06', 'U2 prueba 6 + regla 1/5 · fecha VACÍA o FUTURA tipeada: el mes es el de hoy (okDate); (a) 18600 est_card, no 0 pay_int_done; (b) 3600, no 18600; se guarda con la fecha de hoy')
async def u2_06(E, o):
    # (a) pago del 20 de setiembre que ya trae 21600 de interés; ninguno en octubre
    P = await E.nueva(estado([tarjeta620()], [pago('p0', 't1', '2026-09-20', 121600, 21600)], budget=140000))
    await abrir_pago(P, 't1', 30000)
    await P.pg.fill('#pDate', ''); await P.esperar(300)
    tx = await linea_pago(P)
    o.eq('(a) fecha vacía: campo', await campo(P, 'pInt'), 18600)
    o.eq('(a) fecha vacía: línea', lineas_u2(tx), ['pay_int_est_card'])
    await confirmar_pago(P)
    o.eq('(a) fecha del pago guardado', await P.ev("()=>S.payments[S.payments.length-1].date"), '2026-10-03')
    await P.cerrar()
    # (b) el primer pago de ₡15,000 del 2 de octubre; fecha futura 2026-11-15
    P = await E.nueva(estado([tarjeta620()], [pago('p1', 't1', '2026-10-02', 15000, 15000)], budget=140000))
    await abrir_pago(P, 't1', 30000)
    await P.pg.fill('#pDate', '2026-11-15'); await P.esperar(300)
    o.eq('(b) fecha futura: campo (el mes de hoy, no noviembre)', await campo(P, 'pInt'), 3600)
    await confirmar_pago(P)
    o.eq('(b) fecha del pago guardado', await P.ev("()=>S.payments[S.payments.length-1].date"), '2026-10-03')
    await P.cerrar()


@caso('u2-07', 'U2 prueba 7 + regla 3 · pago menor que el interés: capital 0, el saldo no cambia y el pago se guarda')
async def u2_07(E, o):
    P = await E.nueva(estado([tarjeta620()], budget=140000))
    await abrir_pago(P, 't1', 10000)
    o.eq('campo = todo el pago', await campo(P, 'pInt'), 10000)
    await confirmar_pago(P)
    o.cerca('saldo', await saldo(P, 't1'), 620000, 0.01)
    o.eq('pago guardado', await P.ev("()=>S.payments.map(p=>[p.total,p.interest])"), [[10000, 10000]])
    await P.cerrar()


@caso('u2-08', 'U2 prueba 8 · pago igual al interés (₡1,000,000 al 24 %, pago ₡20,000): pay_int_eq y no pay_int_over')
async def u2_08(E, o):
    P = await E.nueva(estado([deuda('t1', 'Tarjeta', 'card', 1000000, 40000, 15, apr=24)], budget=100000))
    await abrir_pago(P, 't1', 20000); tx = await linea_pago(P)
    o.eq('campo', await campo(P, 'pInt'), 20000)
    o.eq('línea', lineas_u2(tx), ['pay_int_eq'])
    await P.cerrar()


@caso('u2-09', 'U2 prueba 9 (control) · lo que la persona escribió (17,530) no se pisa al cambiar el monto', control=True)
async def u2_09(E, o):
    P = await E.nueva(estado([tarjeta620()], budget=140000))
    await abrir_pago(P, 't1', 30000)
    await P.pg.fill('#pInt', '17,530'); await P.esperar(200)
    await P.pg.fill('#pTotal', '50000'); await P.esperar(300)
    o.eq('campo tras cambiar el monto', await campo(P, 'pInt'), 17530)
    await P.cerrar()


@caso('u2-10', 'U2 prueba 10 + regla 4 · el tope: ₡1,000,000 al 24 %, el pago pasa de 30000 a 15000 sin tocar intereses y el campo pasa de 20000 a 15000; edited(pInt) sigue falso')
async def u2_10(E, o):
    P = await E.nueva(estado([deuda('t1', 'Tarjeta', 'card', 1000000, 40000, 15, apr=24)], budget=100000))
    await abrir_pago(P, 't1', 30000)
    o.eq('campo con 30000', await campo(P, 'pInt'), 20000)
    await P.pg.fill('#pTotal', '15000'); await P.esperar(300)
    o.eq('campo con 15000', await campo(P, 'pInt'), 15000)
    o.eq('edited(pInt) (la app lo cambió, no la persona)', await P.ev("()=>edited('pInt')"), False)
    await P.cerrar()


@caso('u2-11', 'U2 prueba 11 · el campo trae el interés calculado y Deshacer deja el saldo exacto, al céntimo')
async def u2_11(E, o):
    P = await E.nueva(estado([tarjeta620()], budget=140000))
    await abrir_pago(P, 't1', 140000)
    o.eq('campo trae el interés', await campo(P, 'pInt'), 18600)
    await confirmar_pago(P)
    o.cerca('saldo tras pagar', await saldo(P, 't1'), 498600, 0.001)
    await P.ir('progress')
    # v7.111 · spec 6cb (Y): «Deshacer el último pago» ya no está en Progreso: va al final de la hoja «Historial de pagos» (la fila de Progreso la abre),
    # con el mismo botón y la misma confirmación
    await P.pg.click('#view [data-action=pays]'); await P.esperar(600)
    await P.pg.click('#sheet [data-action=undo-pay]'); await P.esperar(600)
    await P.pg.click('#confirmYes'); await P.esperar(700)
    o.cerca('saldo tras Deshacer', await saldo(P, 't1'), 620000, 0.001)
    o.eq('pagos tras Deshacer', await P.ev("()=>S.payments.length"), 0)
    await P.cerrar()


@caso('u2-12', 'U2 prueba 12 (control) · abrir la app no recalcula pagos viejos: ningún pago ni saldo cambia', control=True)
async def u2_12(E, o):
    est = estado([tarjeta620()], [pago('p0', 't1', '2026-09-20', 100000, 0)], budget=140000)
    P = await E.nueva(est)
    o.eq('pagos', await P.ev("()=>S.payments.map(p=>[p.id,p.total,p.interest,p.ins])"), [['p0', 100000, 0, 0]])
    o.cerca('saldo', await saldo(P, 't1'), 620000, 0.001)
    await abrir_pago(P, 't1', 30000); await P.cerrar_hojas()
    o.eq('pagos después de abrir y cerrar la hoja', await P.ev("()=>S.payments.map(p=>[p.id,p.total,p.interest,p.ins])"), [['p0', 100000, 0, 0]])
    await P.cerrar()


@caso('u2-13', 'U2 prueba 13 (control) · «Me cayó plata extra» guarda el interés en 0', control=True)
async def u2_13(E, o):
    P = await E.nueva(estado([tarjeta620()], budget=140000))
    await P.ev("()=>shExtra()"); await P.esperar(500)
    await P.pg.fill('#xAmt', '5000')
    if await P.pg.locator('#xFromSeg [data-v=otro]').is_visible(): await P.pg.click('#xFromSeg [data-v=otro]'); await P.esperar(200)  # 6v8.78 (P210): sin contestar no guarda; «De otro lado» es lo de antes
    await P.pg.click('#sheet [data-action=extra-confirm]'); await P.esperar(900)
    o.eq('pago extra', await P.ev("()=>S.payments.map(p=>[p.total,p.interest,!!p.extra])"), [[5000, 0, True]])
    await P.cerrar()


@caso('u2-14', 'U2 prueba 14 + 6l S «Pago a medias» (P6 a) · dos fórmulas: 15,000 y 30,000 el mismo mes → 2.º con 3600; interés pendiente 0 (pay_int_done); lo que falta del pago del mes ₡95,000 (con el total) y Hoy lo pide')
async def u2_14(E, o):
    P = await E.nueva(estado([tarjeta620()], budget=140000))
    await abrir_pago(P, 't1', 15000); await confirmar_pago(P)
    await abrir_pago(P, 't1', 30000)
    o.eq('2.º pago: interés que faltaba', await campo(P, 'pInt'), 3600)
    await confirmar_pago(P)
    await abrir_pago(P, 't1', 5000); tx = await linea_pago(P)
    o.eq('3.er pago: interés pendiente', await campo(P, 'pInt'), 0)
    o.eq('3.er pago: línea', lineas_u2(tx), ['pay_int_done'])
    await P.cerrar_hojas()
    await P.ir('today')
    foco = await P.texto('#view .focus-card')
    o.tiene('Hoy pide lo que falta del pago del mes (140,000 − 45,000)', foco, '95,000')
    o.no_tiene('Hoy no dice que todo está pagado', foco, 'Todo lo de este mes está pagado')
    # regla 3, fila «pendiente = 0»: todo el disponible es capital (crítica: el caso no confirmaba el 3.er pago)
    o.cerca('saldo antes del 3.er pago (620,000 − 26,400 de capital del 2.º)', await saldo(P, 't1'), 593600, 0.01)
    await abrir_pago(P, 't1', 5000); await confirmar_pago(P)
    o.cerca('3.er pago con el interés ya cubierto: los ₡5,000 son todos capital', await saldo(P, 't1'), 588600, 0.01)
    o.eq('3.er pago guardado con interés 0', await P.ev("()=>S.payments[S.payments.length-1].interest"), 0)
    foco = await hoy_foco(P)
    o.tiene('Hoy pide lo que falta con el total de los tres (140,000 − 50,000)', foco, '90,000')
    await P.cerrar()
    # ₡140,000 de una vez: faltan ₡0 (si se restara solo el capital, quedarían ₡18,600 pendientes)
    P = await E.nueva(estado([tarjeta620()], budget=140000))
    await abrir_pago(P, 't1', 140000); await confirmar_pago(P)
    await P.ir('today')
    foco = await P.texto('#view .focus-card')
    o.tiene('140,000 de una vez: Hoy dice pagado', foco, 'Todo lo de este mes está pagado')
    await P.cerrar()


@caso('u2-15', 'U2 prueba 15 + D1 · un pago a «Todas mis deudas» antes de armar el plan trae el interés al 20 % (6667) con pay_int_est_assumed; el total pagado (₡40,000) es el que cuenta para D1 (ver d1-01)')
async def u2_15(E, o):
    P = await E.nueva(estado([bienvenida_deuda(400000, 40000)], budget=40000, planDone=False))
    await abrir_pago(P, 'onb', 40000)
    o.eq('interés al 20 %', await campo(P, 'pInt'), 6667)
    o.tiene('línea assumed', await linea_pago(P), u2('pay_int_est_assumed', apr='20'))
    await confirmar_pago(P)
    o.eq('el pago se guardó con total 40000 e interés 6667', await P.ev("()=>S.payments.map(p=>[p.total,p.interest])"), [[40000, 6667]])
    await P.cerrar()


@caso('u2-16', 'U2 prueba 16 + regla 7 · RATE_CAP_HASTA existe (2026-12-31), hoy no la pasa, y con el reloj en 2027-01-01 el chequeo falla (la prueba puede fallar)', pantalla=False)
async def u2_16(E, o):
    P = await E.nueva(estado([tarjeta620()]))
    o.eq('RATE_CAP_HASTA', await P.ev("()=>typeof RATE_CAP_HASTA==='undefined'?null:RATE_CAP_HASTA"), '2026-12-31')
    o.eq('hoy ≤ RATE_CAP_HASTA (3 oct 2026)', await P.ev("()=>typeof RATE_CAP_HASTA==='undefined'?null:localISO()<=RATE_CAP_HASTA"), True)
    # crítica: la prueba del spec «falla si la fecha de hoy pasa RATE_CAP_HASTA» tiene que mirar la fecha REAL; con el reloj fijo (arriba) nunca caería y el recordatorio de enero no serviría
    cap_app = await P.ev("()=>typeof RATE_CAP_HASTA==='undefined'?'':RATE_CAP_HASTA")
    o.si('la fecha REAL de hoy (' + datetime.date.today().isoformat() + ') no pasa RATE_CAP_HASTA (' + cap_app + '): actualizá RATE_CAP y la fecha en enero de 2027 (BCCR)', bool(cap_app) and datetime.date.today().isoformat() <= cap_app)
    o.eq('RATE_CAP intacto (₡ 36.48, $ 30.11)', await P.ev("()=>JSON.stringify(RATE_CAP)"), json.dumps({'₡': 36.48, '$': 30.11}, ensure_ascii=False, separators=(',', ':')))
    await P.cerrar()
    P = await E.nueva(estado([tarjeta620()]), reloj='2027-01-01T10:00:00-06:00')
    o.eq('con el reloj en 2027-01-01 el chequeo da falso (así se ve fallar)', await P.ev("()=>typeof RATE_CAP_HASTA==='undefined'?null:localISO()<=RATE_CAP_HASTA"), False)
    await P.cerrar()


@caso('u2-17', 'U2 prueba 17 + tabla «Textos» · pay_int_over dice «Si no pagás más este mes» y las siete claves existen en ES y EN con el texto del spec y los mismos marcadores', pantalla=False)
async def u2_17(E, o):
    P = await E.nueva(estado([tarjeta620()]))
    for lang, dic in (('es', U2_ES), ('en', U2_EN)):
        for k, esp in dic.items():
            o.eq(f'I18N.{lang}.{k}', await P.ev("([l,k])=>(I18N[l]||{})[k]===undefined?null:I18N[l][k]", [lang, k]), esp)
    o.tiene('es: condición', U2_ES['pay_int_over'], 'Si no pagás más este mes')
    for k in U2_ES:
        o.eq(f'marcadores de {k}', sorted(re.findall(r'\{\w+\}', U2_ES[k])), sorted(re.findall(r'\{\w+\}', U2_EN[k])))
    await P.cerrar()


async def medir_linea(P, trozo):
    """Mide el elemento más chico de la hoja que trae ese trozo de texto: ¿cabe? (sin desborde horizontal, dentro de la pantalla)."""
    return await P.ev("""(t)=>{const sh=document.getElementById('sheet');if(!sh)return null;const norm=s=>s.replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ');
      let best=null;for(const e of sh.querySelectorAll('p,div,span,small,strong')){if(!norm(e.textContent).includes(t))continue;if([...e.children].some(c=>norm(c.textContent).includes(t)))continue;best=e;}
      if(!best)return null;const r=best.getBoundingClientRect();return {l:Math.round(r.left),r:Math.round(r.right),w:innerWidth,sw:best.scrollWidth,cw:best.clientWidth,h:Math.round(r.height),doc:document.documentElement.scrollWidth}}""", trozo)


@caso('u2-18', 'U2 prueba 18 · las líneas nuevas caben a 320/360/390, de día y de noche, en español y en inglés (sin desborde horizontal) y salen todas')
async def u2_18(E, o):
    combos = [(390, 'light', 'es'), (390, 'dark', 'en'), (360, 'light', 'en'), (360, 'dark', 'es'), (320, 'light', 'es'), (320, 'light', 'en'), (320, 'dark', 'es'), (320, 'dark', 'en')]
    if E.motor != 'chromium': combos = [(390, 'light', 'es'), (390, 'dark', 'en'), (320, 'light', 'en'), (320, 'dark', 'es')]
    for W, tema, lang in combos:
        if True:
            if True:
                etq = f'{W}px {tema} {lang}'
                est = estado([tarjeta620(), deuda('g1', 'Prestamo G', 'loan', 620000, 55500, 15, apr=36.48, aprUnknown=True), deuda('l2', 'Prestamo L', 'loan', 620000, 55500, 15, apr=18)],
                             [pago('p0', 't1', '2026-10-02', 18600, 18600)], budget=200000)
                P = await E.nueva(est, W=W, lang=lang, tema=tema)
                visto = {}
                async def mira(clave, did, monto, fecha=None, total=None):
                    await abrir_pago(P, did, monto)
                    if fecha: await P.pg.fill('#pDate', fecha); await P.esperar(250)
                    if total is not None: await P.pg.fill('#pTotal', str(total)); await P.esperar(250)
                    tx = await linea_pago(P); fr = (FRAG_ES if lang == 'es' else FRAG_EN)[clave]
                    visto[clave] = (clave in lineas_u2(tx, lang), await medir_linea(P, fr))
                    await P.cerrar_hojas()
                await mira('pay_int_done', 't1', 30000)
                await mira('pay_int_est_card', 't1', 30000, fecha='2026-09-20')
                await mira('pay_int_eq', 't1', 18600, fecha='2026-09-20')
                await mira('pay_int_over', 't1', 10000, fecha='2026-09-20')
                await mira('pay_int_est_guess', 'g1', 100000)
                await mira('pay_int_est_loan', 'l2', 100000)
                await P.cerrar()
                P = await E.nueva(estado([bienvenida_deuda(400000, 40000)], budget=40000, planDone=False), W=W, lang=lang, tema=tema)
                await mira('pay_int_est_assumed', 'onb', 40000)
                for clave, (esta, m) in visto.items():
                    o.si(f'{etq} · {clave} sale', esta)
                    o.si(f'{etq} · {clave} se mide', m is not None)
                    if m:
                        o.si(f'{etq} · {clave} sin desborde horizontal', m['sw'] <= m['cw'] + 1 and m['l'] >= 0 and m['r'] <= m['w'] and m['doc'] <= m['w'], m)
                await P.cerrar()


# ---- reimplementación de est_interest (spec 6l U2 regla 1 y prueba 19), escrita desde el spec: NO round() de Python
def est_interest(balance, apr, cur):
    x = balance * apr / 1200
    return math.floor(x + 0.5) if cur == '₡' else math.floor(x * 100 + 0.5) / 100


@caso('u2-19', 'U2 prueba 19 + mathcheck est_interest · empate fijo ₡123,450 al 12 % → 1235 (no 1234); 70 escenarios al azar: el campo coincide con est_interest en colones (exacto) y en dólares (al céntimo); anotar cada fila de «Pagos de este mes» deja el saldo del mes 1 de la reimplementación', pantalla=False)
async def u2_19(E, o):
    P = await E.nueva(estado([deuda('t1', 'Tarjeta', 'card', 123450, 5000, 15, apr=12)], budget=20000))
    await abrir_pago(P, 't1', 5000)
    o.eq('empate fijo: el campo', await campo(P, 'pInt'), 1235)
    o.eq('empate fijo: est_interest', est_interest(123450, 12, '₡'), 1235)
    rnd = random.Random(1959); malos = 0; n = 0
    for k in range(70):
        cur = rnd.choice(['₡', '₡', '$', '€', '£', 'MX$']); apr = round(rnd.uniform(1, 45), 2)
        bal = rnd.randint(2000, 3000000) if cur == '₡' else round(rnd.uniform(50, 40000), 2)
        x = bal * apr / 1200
        if cur != '₡' and abs(x * 100 - math.floor(x * 100) - 0.5) < 1e-6: continue   # empates de medio céntimo: ni la app y mathcheck coinciden (spec)
        ty = rnd.choice(['card', 'loan'])
        monto = math.ceil(x) + rnd.randint(1, 2000)
        await P.ev("([d,c])=>{S.cur=c;S.debts=[d];}", [deuda('t1', 'Tarjeta', ty, bal, max(1, round(bal * .03)), 15, apr=apr), cur])
        await abrir_pago(P, 't1', monto, 150)
        got = await campo(P, 'pInt'); esp = est_interest(bal, apr, cur); n += 1
        if abs(got - esp) > (0 if cur == '₡' else 0.0001):
            malos += 1
            if malos <= 5: o.mal.append(f'est_interest {cur} saldo {bal} al {apr}%: el campo trae {got}, esperaba {esp}')
        await P.cerrar_hojas()
    o.si('escenarios comparados', n >= 60, n); o.eq('escenarios con interés distinto de est_interest', malos, 0)
    # anotar cada fila de «Pagos de este mes» sin tocar la hoja → saldos del mes 1 de la reimplementación (±₡1)
    rnd = random.Random(7)
    for k in range(14):
        ds = []
        for j in range(rnd.randint(1, 3)):
            bal = rnd.randint(150, 2500) * 1000; apr = round(rnd.uniform(5, 40), 2); mn = max(8000, round(bal * rnd.uniform(.03, .07), -3))
            ds.append(deuda(f'd{j}', f'D{j}', rnd.choice(['card', 'loan']), bal, mn, rnd.randint(1, 28), apr=apr))
        bud = sum(d['min'] for d in ds) + rnd.choice([0, 20000, 90000])
        Q = await E.nueva(estado(ds, budget=bud))
        filas = await Q.ev("()=>monthPayments().map(x=>[x.d.id,x.amount])")
        antes = {d['id']: d['balance'] for d in ds}; aprs = {d['id']: d['apr'] for d in ds}
        for did, monto in filas:
            if monto <= est_interest(antes[did], aprs[did], '₡'): continue            # regla 3: los pagos que no cubren el interés se excluyen
            await abrir_pago(Q, did, monto, 200); await confirmar_pago(Q, 450)
        for did, monto in filas:
            if monto <= est_interest(antes[did], aprs[did], '₡'): continue
            esp = antes[did] + est_interest(antes[did], aprs[did], '₡') - monto
            o.cerca(f'mes 1 (escenario {k}) saldo de {did}', await saldo(Q, did), esp, 1.01)
        await Q.cerrar()
    await P.cerrar()


@caso('u2-20', 'U2 prueba 20 + regla 1 y 5 · saldo de inicio de un mes pasado: A) 21600 en setiembre y 18600 en octubre; variante: 0 con pay_int_done; B) 22200 / 19200 (no monthRegular); C) fecha vacía o futura → 19200')
async def u2_20(E, o):
    # Caso A
    P = await E.nueva(estado([tarjeta620()], [pago('p0', 't1', '2026-09-20', 100000, 0)], budget=140000))
    await abrir_pago(P, 't1', 30000)
    await P.pg.fill('#pDate', '2026-09-25'); await P.esperar(300)
    o.eq('A) 25 de setiembre', await campo(P, 'pInt'), 21600)
    await P.pg.fill('#pDate', '2026-10-02'); await P.esperar(300)
    o.eq('A) cambiar la fecha a octubre recalcula', await campo(P, 'pInt'), 18600)
    await P.pg.fill('#pDate', '2026-09-25'); await P.esperar(300)
    o.eq('A) volver a setiembre', await campo(P, 'pInt'), 21600)
    o.eq('A) regla 4: el cambio de fecha lo hizo la app: edited(pInt) sigue falso', await P.ev("()=>edited('pInt')"), False)
    await P.pg.fill('#pTotal', '15000'); await P.esperar(300)
    o.eq('A) y como no es de la persona, el tope sigue recalculando (15000 < 21600)', await campo(P, 'pInt'), 15000)
    await P.cerrar()
    # Variante: el pago de setiembre ya trae 21600 de interés
    P = await E.nueva(estado([tarjeta620()], [pago('p0', 't1', '2026-09-20', 121600, 21600)], budget=140000))
    await abrir_pago(P, 't1', 30000)
    await P.pg.fill('#pDate', '2026-09-25'); await P.esperar(300)
    tx = await linea_pago(P)
    o.eq('variante: interés pendiente de setiembre', await campo(P, 'pInt'), 0)
    o.eq('variante: línea', lineas_u2(tx), ['pay_int_done'])
    o.tiene('variante: la fecha del último pago, armada con t(date_dm)', tx, limpio(await P.ev("()=>t('date_dm',{day:20,month:monthName(8)})")))
    await P.cerrar()
    # Caso B y C
    est = estado([tarjeta620()], [pago('p0', 't1', '2026-09-20', 100000, 0), pago('p1', 't1', '2026-10-02', 20000, 0)], budget=140000)
    P = await E.nueva(est)
    await abrir_pago(P, 't1', 30000)
    await P.pg.fill('#pDate', '2026-09-25'); await P.esperar(300)
    o.eq('B) setiembre: 740,000 de saldo de inicio (no 720,000 de monthRegular)', await campo(P, 'pInt'), 22200)
    await P.pg.fill('#pDate', '2026-10-02'); await P.esperar(300)
    o.eq('B) octubre', await campo(P, 'pInt'), 19200)
    await P.pg.fill('#pDate', ''); await P.esperar(300)
    o.eq('C) fecha vacía = el mes de hoy', await campo(P, 'pInt'), 19200)
    await P.pg.fill('#pDate', '2026-09-25'); await P.esperar(300)
    await P.pg.fill('#pDate', '2026-11-15'); await P.esperar(300)
    o.eq('C) fecha futura de otro mes = el mes de hoy', await campo(P, 'pInt'), 19200)
    await P.cerrar()


@caso('u2-23', 'U2 regla 3 («{date} es la fecha del ÚLTIMO pago regular de esa deuda en ese mes», t(date_dm)) · dos pagos de setiembre (10 y 20) que ya cubren el interés: el pago nuevo de setiembre dice «20», no «10», en ES y EN')
async def u2_23(E, o):
    for lang in ('es', 'en'):
        est = estado([tarjeta620()], [pago('a', 't1', '2026-09-10', 15000, 15000), pago('b', 't1', '2026-09-20', 3600, 3600)], budget=140000)
        P = await E.nueva(est, lang=lang)
        await abrir_pago(P, 't1', 30000)
        await P.pg.fill('#pDate', '2026-09-25'); await P.esperar(300)
        tx = await linea_pago(P)
        o.eq(f'{lang}: interés pendiente de setiembre (18,600 − 15,000 − 3,600)', await campo(P, 'pInt'), 0)
        o.eq(f'{lang}: línea', lineas_u2(tx, lang), ['pay_int_done'])
        ult = limpio(await P.ev("()=>t('pay_int_done',{date:t('date_dm',{day:20,month:monthName(8)})})"))
        o.tiene(f'{lang}: con la fecha del último pago (20), armada con t(date_dm)', tx, ult)
        await P.cerrar()


@caso('u2-21', 'U2 prueba 21 + regla 1 · redondeo por moneda: ₡1,234,560 al 18.5 % → 19033 y la línea dice «18.5»; US$1,234.56, €, £ y MX$ → 19.03 (nunca 19)')
async def u2_21(E, o):
    P = await E.nueva(estado([deuda('t1', 'Tarjeta', 'card', 1234560, 60000, 15, apr=18.5)], budget=100000))
    await abrir_pago(P, 't1', 100000); tx = await linea_pago(P)
    o.eq('colones', await campo(P, 'pInt'), 19033)
    o.tiene('línea con 18.5', tx, u2('pay_int_est_card', apr='18.5'))
    await P.cerrar()
    for cur in ('$', '€', '£', 'MX$'):
        P = await E.nueva(estado([deuda('t1', 'Tarjeta', 'card', 1234.56, 60, 15, apr=18.5)], cur=cur, budget=100))
        await abrir_pago(P, 't1', 100)
        o.cerca(f'{cur} al céntimo', await campo(P, 'pInt'), 19.03, 0.0001)
        await P.cerrar()


@caso('u2-22', 'U2 prueba 22 + regla 3 y 7 (control) · disponible ≤ 0 y tasa 0 %: el campo trae 0, no sale pay_int_over/done y queda pay_hint (con pay_bad si el total no cubre la póliza)', control=True)
async def u2_22(E, o):
    P = await E.nueva(estado([deuda('c1', 'Carro', 'loan', 1000000, 50000, 15, apr=24, ins=18000)], budget=60000))
    for etq, tot in (('10000 (menos que la póliza)', '10000'), ('vacío', ''), ('0', '0')):
        await abrir_pago(P, 'c1', 50000)
        await P.pg.fill('#pTotal', tot); await P.esperar(300); tx = await linea_pago(P)
        o.eq(f'total {etq}: interés', await campo(P, 'pInt'), 0)
        o.eq(f'total {etq}: sin líneas pay_int_*', lineas_u2(tx), [])
        o.tiene(f'total {etq}: queda pay_hint', tx, HINT_VIEJO['es'])
        if tot == '10000': o.tiene('pay_bad con el total menor que la póliza', tx, 'no pueden ser más que el pago')
        await P.cerrar_hojas()
    await P.cerrar()
    P = await E.nueva(estado([deuda('t1', 'Tarjeta', 'card', 500000, 20000, 15, apr=0)], budget=20000))
    await abrir_pago(P, 't1', 20000); tx = await linea_pago(P)
    o.eq('tasa 0 %: interés 0', await campo(P, 'pInt'), 0)
    o.eq('tasa 0 %: sin líneas pay_int_*', lineas_u2(tx), [])
    o.tiene('tasa 0 %: pay_hint', tx, HINT_VIEJO['es'])
    await P.cerrar()


# ================================================================= 8 · «Faltan N», el calendario y «Terminás en» cuentan igual (6l S 8, P2 b; T9)
# Reimplementación aparte de simulate() con la regla nueva: lo de más NUNCA va a una compra a cuotas (type 'cuotas'); si solo quedan compras a cuotas,
# lo de más queda libre (no va a ninguna). «Faltan de anotar» (onb) sigue de última (6l Q). Escrita desde el spec; copia las reglas de §3 de mathcheck.py.
def cents(x): return math.floor(x * 100 + 0.5) / 100


def due_min(d):
    if d['balance'] <= .005: return 0
    return math.ceil(min(d['min'], d.get('ins', 0) + cents(d['balance'] + cents(max(d['balance'], 0) * d['apr'] / 1200))) - .005)


def rank_nuevo(ds, method):
    idx = [i for i, d in enumerate(ds) if d['balance'] > .005 and d.get('type') != 'cuotas']
    c = lambda i: 2 if ds[i].get('onb') is True else 0
    if method == 'avalanche': return sorted(idx, key=lambda i: (c(i), -ds[i]['apr'], ds[i]['balance']))
    return sorted(idx, key=lambda i: (c(i), ds[i]['balance']))


def sim_nuevo(debts, budget, method):
    ds = [dict(d) for d in debts]; interest = 0; payoff = {}; alloc = [0] * len(ds)
    if sum(d['balance'] for d in ds) <= .005: return dict(ok=True, months=0, interest=0, payoff=payoff, alloc=alloc)
    budget = cents(budget)
    if budget < cents(sum(due_min(d) for d in ds)) - .005: return dict(ok=False, short=True, months=None, interest=0, payoff=payoff, alloc=None)
    carry = 0
    for month in range(1, 1201):
        opening = sum(d['balance'] for d in ds)
        for d in ds:
            it = cents(max(d['balance'], 0) * d['apr'] / 1200); d['balance'] = cents(d['balance'] + it); interest = cents(interest + it)
        pot = cents(budget + carry); full = pot >= budget - .005; carry = 0
        if pot < 0: carry = pot; pot = 0
        for i, d in enumerate(ds):
            if d['balance'] > .005 and d.get('ins', 0) > 0:
                f = cents(min(d['ins'], pot)); pot = cents(pot - f)
                if month == 1: alloc[i] = cents(alloc[i] + f)
        for i, d in enumerate(ds):
            p = cents(min(d['balance'], max(0, d['min'] - d.get('ins', 0)), pot)); d['balance'] = cents(d['balance'] - p); pot = cents(pot - p)
            if month == 1: alloc[i] = cents(alloc[i] + p)
        for i in rank_nuevo(ds, method):
            if pot <= .005: break
            p = cents(min(pot, ds[i]['balance'])); ds[i]['balance'] = cents(ds[i]['balance'] - p); pot = cents(pot - p)
            if month == 1: alloc[i] = cents(alloc[i] + p)
        for d in ds:
            if d['balance'] <= .005 and d['id'] not in payoff: payoff[d['id']] = month
        bal = cents(sum(max(d['balance'], 0) for d in ds))
        if bal <= .005: return dict(ok=True, months=month, interest=interest, payoff=payoff, alloc=alloc)
        if full and carry == 0 and month > 2 and bal >= opening - .005: return dict(ok=False, months=None, interest=interest, payoff=payoff, alloc=alloc)
    return dict(ok=False, months=None, interest=interest, payoff=payoff, alloc=alloc)


def planes_azar(n_mixtos=150, n_solo=40, n_onb=20, n_cero=30, semilla=759):
    rnd = random.Random(semilla); out = []
    def cuota(j):
        c = rnd.randint(5, 60) * 1000; left = rnd.randint(1, 24)
        return {'id': f'c{j}', 'name': f'C{j}', 'type': 'cuotas', 'balance': c * left, 'apr': 0, 'min': c, 'due': rnd.randint(1, 28), 'ins': 0}
    def caliente(j):
        bal = rnd.randint(100, 3000) * 1000; apr = round(rnd.uniform(8, 40), 2)
        return {'id': f'h{j}', 'name': f'H{j}', 'type': rnd.choice(['card', 'loan']), 'balance': bal, 'apr': apr, 'min': max(5000, round(bal * rnd.uniform(.02, .08), -3)), 'due': rnd.randint(1, 28), 'ins': 0}
    for k in range(n_mixtos + n_solo + n_onb + n_cero):
        if k < n_mixtos: ds = [cuota(j) for j in range(rnd.randint(1, 6))] + [caliente(j) for j in range(rnd.randint(1, 2))]
        elif k < n_mixtos + n_solo: ds = [cuota(j) for j in range(rnd.randint(1, 6))]
        elif k >= n_mixtos + n_solo + n_onb:
            # crítica: un préstamo al 0 % (type 'loan', no compra a cuotas) SÍ recibe lo de más; si la regla excluyera por tasa 0, nadie lo vería
            bal0 = rnd.randint(50, 900) * 1000
            ds = [cuota(j) for j in range(rnd.randint(1, 3))] + [{'id': 'z0', 'name': 'Prestamo0', 'type': 'loan', 'balance': bal0, 'apr': 0, 'min': max(5000, round(bal0 * .05, -3)), 'due': rnd.randint(1, 28), 'ins': 0}]
            if rnd.random() < .5: ds.append(caliente(9))
        else:
            ob = rnd.choice([10000, 40000, 150000, 700000])
            ds = [cuota(j) for j in range(rnd.randint(1, 3))] + [{'id': 'onb', 'name': 'Faltan de anotar', 'type': 'loan', 'onb': True, 'balance': ob, 'apr': rnd.choice([20, 36.48]), 'min': max(1000, round(ob * .05, -3)), 'due': 15, 'ins': 0}]
        rnd.shuffle(ds); mins = sum(due_min(d) for d in ds)
        out.append((ds, mins + rnd.choice([0, 10000, 30000, 80000, 200000])))
    return out


@caso('e8-01', '6l S 8 (P2 b) · el motor nunca le manda lo de más a una compra a cuotas: 240 planes al azar (tarjeta + 1–6 compras, solo compras, con «Faltan de anotar», con un préstamo al 0 %) coinciden con la reimplementación y cada compra termina en ceil(saldo ÷ cuota) meses', pantalla=False)
async def e8_01(E, o):
    P = await E.nueva(estado([tarjeta620()]))
    planes = planes_azar()
    res = await P.ev("""(cs)=>cs.map(([d,b])=>['snowball','avalanche'].map(m=>{const R=simulate(d,b,m,{trace:true});return {ok:R.ok,months:R.ok?R.months:null,interest:R.interest,payoff:R.payoff,alloc:R.alloc,short:!!R.short}}))""", planes)
    malos = 0; cuotas_malas = 0; nc = 0
    for (ds, b), pr in zip(planes, res):
        for m, got in zip(('snowball', 'avalanche'), pr):
            ref = sim_nuevo(ds, b, m)
            ok_ = (got['ok'] == ref['ok'] and got['months'] == ref['months'] and abs((got['interest'] or 0) - (ref['interest'] or 0)) < .02 and got['payoff'] == ref['payoff']
                   and (ref['alloc'] is None or got['alloc'] is None or all(abs(a - r) < .006 for a, r in zip(got['alloc'], ref['alloc']))))
            if not ok_:
                malos += 1
                if malos <= 4: o.mal.append(f'plan con {len(ds)} deudas, pago {b}, {m}: la app da meses={got["months"]} intereses={got["interest"]}, la reimplementación meses={ref["months"]} intereses={ref["interest"]}')
            if got['ok']:
                for d in ds:
                    if d.get('type') == 'cuotas':
                        nc += 1
                        if got['payoff'].get(d['id']) != math.ceil(d['balance'] / d['min'] - 1e-9): cuotas_malas += 1
    o.eq('planes (de 420 corridas) que no coinciden con la reimplementación', malos, 0)
    o.eq(f'compras a cuotas ({nc}) que no terminan en ceil(saldo ÷ cuota) meses', cuotas_malas, 0)
    # lo de más queda libre: solo compras a cuotas y pago de ₡200,000 con cuotas de ₡70,000
    cu = [deuda('c1', 'Celular', 'cuotas', 360000, 40000, 5), deuda('c2', 'Zapatos', 'cuotas', 90000, 30000, 20)]
    r = await P.ev("(d)=>{const R=simulate(d,200000,'snowball',{trace:true});return {months:R.months,payoff:R.payoff,alloc:R.alloc}}", cu)
    o.eq('solo compras a cuotas: meses', r['months'], 9)
    o.eq('solo compras a cuotas: lo que recibe cada una el mes 1 (su cuota, nada más)', r['alloc'], [40000, 30000])
    await P.cerrar()


async def filas_mes(P):
    """Hoy → «Ver los N pagos del mes»: [{nombre, monto, visto}] de la hoja «Pagos de este mes» (visto = ✓).
    v7.64 (spec P23, L32 5c-a): cada fila es una .mp-row: el nombre en .mp-n (con la flechita aparte), el día en su small («toca pagar el {día}» o «pagado el {día}»), el monto en .amt
    (lo que falta si se pagó a medias) y el estado a la derecha («Por pagar», «Faltan {amount}» o ✓). `texto` es toda la fila, como antes."""
    await P.ir('today')
    await P.pg.click('#view [data-action=month]'); await P.esperar(600)
    filas = await P.ev("""()=>[...document.querySelectorAll('#sheetBody .mp-row')].map(r=>{const n=(r.querySelector('.mp-n span')||{}).innerText||'';const a=(r.querySelector('.amt')||{}).innerText||'';
      const m=a.replace(/[\\u00a0\\u202f]/g,' ').match(/[^\\d\\s]*\\s?([\\d,]+)/);return {nombre:n.trim(),texto:r.innerText.replace(/\\s+/g,' ').trim(),monto:m?+m[1].replace(/,/g,''):null,visto:/✓/.test(r.innerText)}})""")
    return filas


def eventos_ics(ics):
    out = {}
    for ev in ics.split('BEGIN:VEVENT')[1:]:
        s = re.search(r'SUMMARY:(.*)', ev); d = re.search(r'DTSTART:(\d+)', ev); c = re.search(r'COUNT=(\d+)', ev)
        if s: out[s.group(1).strip()] = (d.group(1) if d else None, int(c.group(1)) if c else None)
    return out


def ics_de(ev, nombre):
    for k, v in ev.items():
        if k.endswith(nombre): return v
    return (None, None)


async def faltan_de_la_hoja(P, did):
    await P.ev("(i)=>shHist(i)", did); await P.esperar(550)
    v = await P.ev("""()=>{const rs=[...document.querySelectorAll('#sheetBody .runway')].map(r=>r.innerText.replace(/\\s+/g,' ').trim());const x=rs.find(t=>/^(Cuotas que faltan|Installments left)/.test(t));if(x)return +x.replace(/\\D/g,'');const c=[...document.querySelectorAll('#sheetBody .cajita')].find(e=>/^(Cuotas que faltan|Installments left)$/.test(((e.querySelector('.eyebrow')||{}).textContent||'').trim()));const n=c&&c.querySelector('.num');return n?+n.textContent.replace(/\\D/g,''):null}""")   # v7.66.2 · 6r.4 (k6): «Sus datos» de una deuda van en cajitas; la fila suelta (.runway) quedó solo para lo que no es cajita
    await P.cerrar_hojas(); return v


async def terminas_todo(P):
    """Deudas → «Revisar mi plan paso a paso» → hasta el paso 5: (meses, texto) de «Terminás todo en N meses (mes de año)»."""
    await P.ir('debts')
    await P.pg.click('#view [data-action=wiz-open]'); await P.esperar(500)
    for _ in range(8):
        if await P.ev("()=>wiz&&wiz.step===5"): break
        if await P.pg.locator('.wiz [data-action=wiz-choose]').count(): await P.pg.click('.wiz [data-action=wiz-choose]')
        elif await P.pg.locator('.wiz [data-action=wiz-next]').count(): await P.pg.click('.wiz [data-action=wiz-next]')
        else: break
        await P.esperar(450)
    tx = await P.texto('.wiz')
    # v7.60.2 · la frase «Terminás todo en N meses (mes de año)» pasa a la cajita «Terminás»: el mes y el año arriba (.wz-v) y «en N meses» debajo (.wz-h); misma cifra, misma fecha
    r = await P.ev("""()=>{const c=document.querySelectorAll('.wz-top .wz-stat')[1];if(!c||!c.querySelector('.wz-v')||!c.querySelector('.wz-h'))return null;return {k:c.querySelector('.wz-k').innerText.trim(),v:c.querySelector('.wz-v').innerText.trim(),h:c.querySelector('.wz-h').innerText.trim()}}""")
    m = re.fullmatch(r'en (\d+) meses?', r['h']) if r else None
    return (int(m.group(1)), r['v']) if m and r['k'] == 'Terminás' else (None, tx[-300:])   # v7.60.2 (p21 B): r['v'] es la fecha CORTA («oct. 2028»); los llamadores solo miran los meses


async def mes_del_paso5(P):   # v8 (reskin): el rótulo .wz-lbl va en mayúsculas por CSS (text-transform); se lee con textContent, el texto real ("Este mes"), no innerText
    """v7.60.2 · lo que decía «Este mes pagás ₡X:» en el paso 5. Si la cuenta de las filas coincide con el plan sale el rótulo .wz-lbl («Este mes»; la cifra X es entonces «Al mes», que es lo que la app compara con la suma de las filas, mpSum);
    si no, sigue la frase larga «Este mes pagás ₡X:». Devuelve {'lbl': texto del rótulo o None, 'al': cifra de «Al mes», 'larga': X de la frase larga o None, 'filas': cuántas filas}."""
    return await P.ev("""()=>{const q=s=>document.querySelector(s),num=s=>{const m=(s||'').replace(/,/g,'').match(/(\\d+)/);return m?+m[1]:null};
      const l=q('.wiz .wz-lbl'),al=q('.wz-top .wz-stat .wz-v'),b=[...document.querySelectorAll('.wiz p.body')].map(e=>e.innerText).find(x=>/Este mes pagás|This month you pay/.test(x));
      const mm=b?b.replace(/,/g,'').match(/(?:Este mes pagás|This month you pay)\\s*₡(\\d+)/):null;
      return {lbl:l?l.textContent.replace(/\\s+/g,' ').trim():null,al:al?num(al.innerText):null,larga:mm?+mm[1]:null,filas:document.querySelectorAll('.wiz .wz-row').length}}""")


@caso('e8-02', '6l S 8 · «Faltan N» de la fila, «Cuotas que faltan» de la hoja, el COUNT del .ics (+1 si su día pasó sin anotar), los meses del motor y «Terminás todo» dicen lo mismo; el mes 1 de la compra es su cuota, sin lo de más')
async def e8_02(E, o):
    # tarjeta chica (cae en el mes 1) + una compra a cuotas de 9 cuotas, pago ₡300,000 al mes
    for etq, dia in (('día 5 (no pasó)', 5), ('día 1 (pasó sin anotar)', 1)):
        P = await E.nueva(estado([deuda('t1', 'Tarjeta', 'card', 60000, 15000, 15, apr=36), deuda('c1', 'Celular', 'cuotas', 360000, 40000, dia)], budget=300000, payday=24))
        await P.ir('debts')
        fila = await P.ev("""()=>{const b=[...document.querySelectorAll('#view .row-btn')].find(x=>/Celular/.test(x.innerText));return b?b.innerText.replace(/\\s+/g,' ').trim():null}""")
        m = re.search(r'faltan (\d+)', fila or ''); n_fila = int(m.group(1)) if m else None
        o.eq(f'{etq}: «faltan N» de la fila', n_fila, 9)
        o.eq(f'{etq}: «Cuotas que faltan» de la hoja', await faltan_de_la_hoja(P, 'c1'), 9)
        motor = await P.ev("()=>{const R=simulate(S.debts,S.budget,S.method);return {months:R.months,c1:R.payoff.c1}}")
        o.eq(f'{etq}: meses del motor para la compra', motor['c1'], 9)
        o.eq(f'{etq}: meses del motor para todo (la última cuota manda)', motor['months'], 9)
        ics = eventos_ics(await P.ev("()=>remindersICS()"))
        cnt = ics_de(ics, 'Celular')[1]
        o.eq(f'{etq}: COUNT del .ics (+1 si su día pasó sin anotar) = N', (cnt or 0) + (1 if dia < 3 else 0), 9)
        if dia == 5:
            meses, mes_txt = await terminas_todo(P)
            o.eq('«Terminás todo en N meses» (paso 5 de Revisar mi plan; 6bl.3: meses de calendario hasta la fecha, 9 cuotas con la primera este mes = 8)', meses, 8)
            filas = await filas_mes(P) if False else None
        await P.cerrar()
    # el mes 1: la compra paga su cuota; la tarjeta, lo que le toca (saldo + interés), y lo que sobra queda libre
    P = await E.nueva(estado([deuda('t1', 'Tarjeta', 'card', 60000, 15000, 15, apr=36), deuda('c1', 'Celular', 'cuotas', 360000, 40000, 5)], budget=300000, payday=24))
    filas = {f['nombre']: f['monto'] for f in await filas_mes(P)}
    o.eq('Hoy · lista del mes · Celular (su cuota, sin lo de más)', filas.get('Celular'), 40000)
    o.eq('Hoy · lista del mes · Tarjeta (cae a cero: saldo + interés)', filas.get('Tarjeta'), 61800)
    await P.cerrar()


@caso('e8-03', '6l S 8 + T9 · solo compras a cuotas (₡70,000 de cuotas, pago ₡200,000): lo de más queda libre (cada una paga su cuota) y Deudas dice el texto T9 en ES y EN')
async def e8_03(E, o):
    cu = [deuda('c1', 'Celular', 'cuotas', 360000, 40000, 5), deuda('c2', 'Zapatos', 'cuotas', 90000, 30000, 20)]
    T9 = {'es': 'Tus compras a cuotas no cobran intereses: se terminan solas, con su cuota.',
          'en': 'Your installment purchases charge no interest: they end on their own, with their installment.'}
    for lang in ('es', 'en'):
        P = await E.nueva(estado(cu, budget=200000), lang=lang)
        await P.ir('debts')
        o.tiene(f'{lang} · tarjeta «Tu plan» dice T9', await P.texto('#planCard'), T9[lang])
        await P.cerrar()
    P = await E.nueva(estado(cu, budget=200000))
    filas = {f['nombre']: f['monto'] for f in await filas_mes(P)}
    o.eq('Hoy · lista del mes · Zapatos paga su cuota (con v7.58 recibía todo su saldo ₡90,000)', filas.get('Zapatos'), 30000)
    o.eq('Hoy · lista del mes · Celular paga su cuota', filas.get('Celular'), 40000)
    await P.cerrar()


@caso('e8-04', '6l S 8 + T9 · tarjeta + compras a cuotas: «Tus compras a cuotas se terminan solas, con su cuota» (cmp_cuo_one), ya no «y después a la compra a cuotas más pequeña» (cmp_cuo_one_then), en ES y EN')
async def e8_04(E, o):
    ds = [deuda('t1', 'Tarjeta', 'card', 60000, 15000, 15, apr=36), deuda('c1', 'Celular', 'cuotas', 360000, 40000, 5)]
    frases = {'es': ('se terminan solas, con su cuota', 'compra a cuotas más pequeña'), 'en': ('end on their own, with their installment', 'smallest installment purchase')}
    for lang in ('es', 'en'):
        P = await E.nueva(estado(ds, budget=300000), lang=lang)
        await P.ir('debts'); tx = await P.texto('#planCard')
        o.tiene(f'{lang}: dice que se terminan solas', tx, frases[lang][0])
        o.no_tiene(f'{lang}: no manda lo de más a la compra más pequeña', tx, frases[lang][1])
        await P.cerrar()


@caso('e8-04b', 'T9 · cmp_cuo_one_then ya no sale en ninguna mezcla de Deudas (tarjeta + 2 o 3 compras, pago holgado o justo), ES y EN', pantalla=False)
async def e8_04b(E, o):
    mezclas = [([deuda('t1', 'Tarjeta', 'card', 60000, 15000, 15, apr=36), deuda('c1', 'Celular', 'cuotas', 360000, 40000, 5), deuda('c2', 'Zapatos', 'cuotas', 90000, 30000, 20)], 600000),
               ([deuda('t1', 'Tarjeta', 'card', 900000, 25000, 15, apr=36), deuda('c1', 'Celular', 'cuotas', 360000, 40000, 5), deuda('c2', 'Zapatos', 'cuotas', 90000, 30000, 20)], 95000),
               ([deuda('t1', 'Tarjeta', 'card', 30000, 15000, 15, apr=36), deuda('c1', 'Celular', 'cuotas', 120000, 40000, 5), deuda('c2', 'Zapatos', 'cuotas', 90000, 30000, 20), deuda('c3', 'Lentes', 'cuotas', 25000, 25000, 28)], 400000)]
    nunca = {'es': 'compra a cuotas más pequeña que te quede', 'en': 'smallest installment purchase you have left'}
    for lang in ('es', 'en'):
        for i, (ds, b) in enumerate(mezclas):
            P = await E.nueva(estado(ds, budget=b), lang=lang)
            await P.ir('debts'); tx = await P.texto('#planCard')
            o.no_tiene(f'{lang} mezcla {i}: ni rastro de cmp_cuo_one_then', tx, nunca[lang])
            await P.cerrar()


@caso('e8-05', 'T9 · cmp_cuo_none cambia en ES y EN; cmp_cuo_one_then ya no se usa (su frase no sale en ninguna pantalla)', pantalla=False)
async def e8_05(E, o):
    P = await E.nueva(estado([tarjeta620()]))
    o.eq('I18N.es.cmp_cuo_none', await P.ev("()=>I18N.es.cmp_cuo_none"), 'Tus compras a cuotas no cobran intereses: se terminan solas, con su cuota.')
    o.eq('I18N.en.cmp_cuo_none', await P.ev("()=>I18N.en.cmp_cuo_none"), 'Your installment purchases charge no interest: they end on their own, with their installment.')
    await P.cerrar()


@caso('d7-01', '6l S D7 (fila) · con 2 o más compras a cuotas, Deudas las junta en UNA fila «Tus cuotas · {amount} al mes» con «La próxima termina en {mes}»; abre una hoja con las compras ordenadas por cuál termina primero')
async def d7_01(E, o):
    cu = [deuda('c1', 'Celular', 'cuotas', 360000, 40000, 5), deuda('c2', 'Zapatos', 'cuotas', 90000, 30000, 20), deuda('c3', 'Lentes', 'cuotas', 25000, 25000, 28)]
    esp = {'es': ('Tus cuotas · ₡95,000 al mes', 'La próxima termina en octubre'), 'en': ('Your installments · ₡95,000 a month', 'The next one ends in October')}
    for lang in ('es', 'en'):
        P = await E.nueva(estado([deuda('t1', 'Tarjeta', 'card', 500000, 15000, 15, apr=36)] + cu, budget=300000), lang=lang)
        await P.ir('debts')
        filas = await P.ev("""()=>[...document.querySelectorAll('#view .row-btn,#view .door')].map(b=>b.innerText.replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim())""")
        la = [f for f in filas if esp[lang][0] in f]
        o.eq(f'{lang}: una sola fila «Tus cuotas · …»', len(la), 1)
        o.si(f'{lang}: la fila trae «{esp[lang][1]}»', bool(la) and esp[lang][1] in la[0], la)
        sueltas = [f for f in filas if any(n in f for n in ('Celular', 'Zapatos', 'Lentes'))]
        o.eq(f'{lang}: las compras no salen sueltas en Deudas', sueltas, [])
        if la:
            await P.ev("""(t)=>{const b=[...document.querySelectorAll('#view .row-btn,#view .door')].find(x=>x.innerText.replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').includes(t));if(b)b.click()}""", esp[lang][0]); await P.esperar(600)
            hoja = await P.hoja()
            pos = [hoja.find(n) for n in ('Lentes', 'Zapatos', 'Celular')]
            o.si(f'{lang}: la hoja trae las tres', all(p >= 0 for p in pos), hoja[:200])
            o.si(f'{lang}: ordenadas por cuál termina primero (Lentes oct., Zapatos dic., Celular jun.)', all(p >= 0 for p in pos) and pos == sorted(pos), pos)
            o.tiene(f'{lang}: título de la hoja', hoja, 'Tus cuotas' if lang == 'es' else 'Your installments')
        await P.cerrar()
    # una sola compra: su fila como hoy (control de esta parte)
    P = await E.nueva(estado([deuda('t1', 'Tarjeta', 'card', 500000, 15000, 15, apr=36), deuda('c1', 'Celular', 'cuotas', 360000, 40000, 5)], budget=300000))
    await P.ir('debts')
    filas = await P.ev("""()=>[...document.querySelectorAll('#view .row-btn')].map(b=>b.innerText.replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim())""")
    o.si('con una sola, su fila como hoy', any('Celular' in f and 'faltan 9' in f for f in filas), filas)
    o.no_tiene('con una sola, no sale «La próxima termina en»', ' '.join(filas), 'La próxima termina en')
    await P.cerrar()


@caso('d7-02', '6l S D7 (fila) + 8 («el mes sale de la misma cuenta que 8») · «La próxima termina en {mes}»: una compra de 1 cuota cuyo día ya pasó SIN anotar sigue siendo de este mes (octubre); si ya se anotó (saldo 0), la próxima es otra (diciembre), ES y EN')
async def d7_02(E, o):
    base = [deuda('c1', 'Celular', 'cuotas', 360000, 40000, 5), deuda('c2', 'Zapatos', 'cuotas', 90000, 30000, 20)]
    meses = {'es': ('octubre', 'diciembre'), 'en': ('October', 'December')}
    fr = {'es': 'La próxima termina en ', 'en': 'The next one ends in '}
    for lang in ('es', 'en'):
        for etq, lentes, pagos, esp in (('día 1 ya pasó, sin anotar', deuda('c3', 'Lentes', 'cuotas', 25000, 25000, 1), [], meses[lang][0]),
                                        ('anotada este mes (saldo 0)', deuda('c3', 'Lentes', 'cuotas', 0, 25000, 1), [pago('p', 'c3', '2026-10-02', 25000, 0)], meses[lang][1])):
            P = await E.nueva(estado([deuda('t1', 'Tarjeta', 'card', 500000, 15000, 15, apr=36)] + base + [lentes], pagos, budget=300000), lang=lang)
            await P.ir('debts')
            filas = await P.ev("""()=>[...document.querySelectorAll('#view .row-btn,#view .door')].map(b=>b.innerText.replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim())""")
            la = [f for f in filas if fr[lang] in f]
            o.eq(f'{lang} · {etq}: una fila con «{fr[lang]}…»', len(la), 1)
            o.si(f'{lang} · {etq}: dice {esp}', bool(la) and (fr[lang] + esp) in la[0], la)
            await P.cerrar()


@caso('e8-06', '6l S 8 · 60 planes al azar con compras a cuotas: el COUNT del .ics (+1 si su día pasó sin anotar) = ceil(saldo ÷ cuota) = los meses del motor, y el último mes de cada compra ≤ los meses de todo el plan', pantalla=False)
async def e8_06(E, o):
    P = await E.nueva(estado([tarjeta620()]))
    rnd = random.Random(3); malos = 0; n = 0
    for k in range(60):
        ds = [deuda(f'c{j}', f'Compra {j}', 'cuotas', (c := rnd.randint(5, 60) * 1000) * rnd.randint(1, 18), c, rnd.randint(1, 28)) for j in range(rnd.randint(1, 5))]
        for d in ds: d['min'] = d['min']
        if rnd.random() < .8: ds.append(deuda('h0', 'Tarjeta', 'card', rnd.randint(30, 900) * 1000, 15000, rnd.randint(1, 28), apr=round(rnd.uniform(10, 40), 2)))
        presu = sum(due_min(d) for d in ds) + rnd.choice([0, 20000, 100000, 200000])
        r = await P.ev("""([ds,b])=>{S.debts=ds;S.budget=b;S.payments=[];const R=simulate(S.debts,S.budget,S.method);return {ok:R.ok,months:R.months,payoff:R.payoff,ics:remindersICS()}}""", [ds, presu])
        if not r['ok']: continue
        ev = eventos_ics(r['ics'])
        for d in ds:
            if d['type'] != 'cuotas': continue
            n += 1; esperado = math.ceil(d['balance'] / d['min'] - 1e-9)
            cnt = ics_de(ev, d['name'])[1]
            vals = ((cnt or 0) + (1 if d['due'] < 3 else 0), r['payoff'].get(d['id']), r['months'] >= esperado)
            if vals != (esperado, esperado, True):
                malos += 1
                if malos <= 4: o.mal.append(f'{d["name"]} (saldo {d["balance"]}, cuota {d["min"]}, día {d["due"]}): .ics+día={vals[0]}, motor={vals[1]}, plan≥={vals[2]}, esperaba {esperado}')
    o.si('compras comparadas', n >= 80, n); o.eq('compras donde .ics, motor y plan no cuentan igual', malos, 0)
    await P.cerrar()


# ================================================================= Pago a medias (6l S, P6 a): Hoy pide lo que falta
async def hoy_foco(P):
    await P.ir('today'); return await P.texto('#view .focus-card')


@caso('p6-01', '6l S «Pago a medias» (P6 a) · anotás ₡10,000 de un mínimo de ₡15,000: Hoy pide los ₡5,000 que faltan (no «Todo lo de este mes está pagado»), «Ya pagué» trae 5000 y al completarlo Hoy dice pagado y Tu plata pone ✓ solo entonces')
async def p6_01(E, o):
    for lang in ('es', 'en'):
        P = await E.nueva(estado([deuda('t1', 'Tarjeta', 'card', 293000, 15000, 15, apr=36)], [pago('p1', 't1', '2026-10-02', 10000, 3000)], budget=15000, payday=24), lang=lang)
        foco = await hoy_foco(P)
        hecho = await P.ev("()=>t('focus_done_t')")
        o.tiene(f'{lang}: Hoy pide lo que falta', foco, '5,000')
        o.no_tiene(f'{lang}: Hoy no da el mes por pagado', foco, hecho)
        await P.ir('savings')
        o.eq(f'{lang}: Tu plata sin ✓ mientras falta (v7.70.2 · 6t.1: dos filas, la pagada con ✓ y la que falta sin ✓)', await P.ev("()=>[...document.querySelectorAll('#payOrder .row-btn')].filter(x=>/Tus deudas|Your debts/.test(x.innerText)).map(b=>b.classList.contains('ok'))"), [True, False])
        await P.ir('today')
        if await P.pg.locator('#view .focus-card [data-action=pay]').count():
            await P.pg.click('#view .focus-card [data-action=pay]'); await P.esperar(550)
            o.eq(f'{lang}: «Ya pagué» trae lo que falta', await campo(P, 'pTotal'), 5000)
            await confirmar_pago(P)
            foco = await hoy_foco(P)
            o.tiene(f'{lang}: al completar, Hoy dice pagado', foco, hecho)
            o.tiene(f'{lang}: y suma lo pagado', foco, '15,000')
            await P.ir('savings')
            o.eq(f'{lang}: Tu plata con ✓ al completar (una sola fila)', await P.ev("()=>[...document.querySelectorAll('#payOrder .row-btn')].filter(x=>/Tus deudas|Your debts/.test(x.innerText)).map(b=>b.classList.contains('ok'))"), [True])
        else:
            o.si(f'{lang}: Hoy trae el botón «Ya pagué» para lo que falta', False)
        await P.cerrar()


@caso('p6-02', '6l S «Pago a medias» (P6 a) · con lo de más: A ₡15,000 y B ₡45,000 de plan, B pagó ₡20,000 → B queda pendiente por ₡25,000 sin ✓ y A sigue en ₡15,000 (con la base A saltaba a ₡40,000)')
async def p6_02(E, o):
    ds = [deuda('a', 'Tarjeta A', 'card', 500000, 15000, 10, apr=36), deuda('b', 'Prestamo B', 'loan', 283000, 20000, 20, apr=12)]
    P = await E.nueva(estado(ds, [pago('x', 'b', '2026-10-02', 20000, 3000)], budget=60000, payday=24))
    filas = {f['nombre']: f for f in await filas_mes(P)}
    o.eq('A pendiente por su parte', (filas.get('Tarjeta A') or {}).get('monto'), 15000)
    o.eq('B pendiente por lo que falta (45,000 − 20,000)', (filas.get('Prestamo B') or {}).get('monto'), 25000)
    o.eq('B sin ✓ (no está completo)', (filas.get('Prestamo B') or {}).get('visto'), False)
    await P.cerrar_hojas()
    await abrir_pago(P, 'b', 25000); await confirmar_pago(P)
    filas = {f['nombre']: f for f in await filas_mes(P)}
    o.eq('B con ✓ al completar', (filas.get('Prestamo B') or {}).get('visto'), True)
    o.eq('A sigue en ₡15,000', (filas.get('Tarjeta A') or {}).get('monto'), 15000)
    await P.cerrar()


@caso('p6-03', '6l S «Pago a medias» (P6 a) · la última cuota pagada a medias: el resto es de este mes (Hoy pide ₡15,000) y al completarla sale «última cuota este mes»')
async def p6_03(E, o):
    P = await E.nueva(estado([deuda('q1', 'Zapatos', 'cuotas', 15000, 40000, 20)], [pago('p1', 'q1', '2026-10-01', 25000, 0)], budget=40000, payday=24))
    foco = await hoy_foco(P)
    o.tiene('Hoy pide el resto de la última cuota', foco, '15,000')
    o.no_tiene('Hoy no da el mes por pagado', foco, 'Todo lo de este mes está pagado')
    if await P.pg.locator('#view .focus-card [data-action=pay]').count():
        await P.pg.click('#view .focus-card [data-action=pay]'); await P.esperar(550)
        o.eq('«Ya pagué» trae el resto', await campo(P, 'pTotal'), 15000)
        await confirmar_pago(P)
        foco = await hoy_foco(P)
        o.tiene('al completarla, Hoy dice pagado', foco, 'Todo lo de este mes está pagado')
        o.tiene('y avisa que fue la última cuota', await P.texto('#view'), 'Zapatos: última cuota este mes')
    else:
        o.si('Hoy trae el botón «Ya pagué» para lo que falta de la última cuota', False)
    await P.cerrar()


@caso('p6-05', '6l S «Pago a medias» + U2 regla 2 (b) («pagos regulares del mes», «sin bajar de 0») · un pago «extra» y uno del mes pasado NO bajan lo que falta (Hoy sigue pidiendo ₡15,000); pagar de más no deja un pendiente negativo (Hoy dice pagado y suma ₡20,000)', control=True)
async def p6_05(E, o):
    for lang in ('es', 'en'):
        d = deuda('t1', 'Tarjeta', 'card', 293000, 15000, 15, apr=36)
        P = await E.nueva(estado([d], [pago('e', 't1', '2026-10-02', 10000, 0, extra=True), pago('v', 't1', '2026-09-20', 15000, 8000)], budget=15000, payday=24), lang=lang)
        foco = await hoy_foco(P); hecho = await P.ev("()=>t('focus_done_t')")
        o.tiene(f'{lang}: con un extra y un pago del mes pasado, Hoy pide los ₡15,000 completos', foco, '₡15,000')
        o.no_tiene(f'{lang}: …y no da el mes por pagado', foco, hecho)
        await P.cerrar()
        P = await E.nueva(estado([d], [pago('o', 't1', '2026-10-02', 20000, 8000)], budget=15000, payday=24), lang=lang)
        foco = await hoy_foco(P)
        o.tiene(f'{lang}: pagó de más: Hoy dice pagado', foco, hecho)
        o.tiene(f'{lang}: …y suma lo pagado (₡20,000)', foco, '₡20,000')
        filas = await P.ev("()=>monthPayments().map(x=>x.amount)")
        o.si(f'{lang}: ningún monto del mes negativo (monthPayments)', all(m >= 0 for m in filas), filas)
        await P.cerrar()


# ================================================================= W1 y W2 (6l U7)
@caso('w1-01', 'U7 W1 · con las 3 deudas en ₡0 y el último pago de ₡50,000 el 28 de setiembre (día de pago 24, hoy 3 de octubre): la tarjeta de Hoy, Tu plata y el período dicen ₡50,000 (la base dice ₡0 en total en Hoy)')
async def w1_01(E, o):
    ds = [deuda('a', 'Tarjeta A', 'card', 0, 15000, 10, apr=36), deuda('b', 'Prestamo B', 'loan', 0, 20000, 20, apr=12), deuda('c', 'Celular', 'cuotas', 0, 30000, 5)]
    for lang in ('es', 'en'):
        P = await E.nueva(estado(ds, [pago('x', 'b', '2026-09-28', 50000, 3000), pago('y', 'a', '2026-09-20', 9999, 0), pago('e', 'c', '2026-10-01', 7777, 0, extra=True)], budget=65000, payday=24), lang=lang)
        foco = await hoy_foco(P)
        esperado = await P.ev("()=>t('focus_done_b',{total:money(50000),payday:ordDay(24)})")
        esperado = limpio(re.sub(r'<[^>]+>', '', esperado))
        o.tiene(f'{lang}: Hoy cuenta el período desde el último día de pago (24 de setiembre), con ₡50,000', foco, esperado)
        await P.ir('savings')
        tm = await P.texto('#payOrder')
        o.tiene(f'{lang}: Tu plata resta lo mismo', tm, '−₡50,000')
        sub = limpio(await P.ev("()=>t('mn_o_debts_done')"))   # v7.82.1 · spec 6y.1 (K003 A): sin deudas con saldo el ✓ sale siempre (antes «Tus pagos de este mes», mn_o_debts_s)
        o.tiene(f'{lang}: spec U7, prueba 1, con 6y.1: la fila de Tu plata «Pagadas este mes ✓ −₡50,000» (los tres, el mismo número)', tm, sub + ' −₡50,000')
        await P.cerrar()
    # el pago de antes del día de pago (20 de setiembre, ₡9,999) no entra; con uno de hoy (2 de octubre) suman
    P = await E.nueva(estado(ds, [pago('x', 'b', '2026-09-28', 50000, 3000), pago('z', 'c', '2026-10-02', 20000, 0), pago('e', 'c', '2026-10-01', 7777, 0, extra=True)], budget=65000, payday=24))
    foco = await hoy_foco(P)
    o.tiene('con otro pago de ₡20,000 el 2 de octubre: ₡70,000 en total', foco, '70,000')
    await P.cerrar()


@caso('w2-01', 'U7 W2 (control) · sin deudas con saldo, la fila «Tus deudas» de Tu plata abre «Historial de pagos» y no «Cuánto pago al mes». El recibo con su «Cambiar» ya no existe desde T6 A: la base ya cumple; ver LEEME (mutación)', control=True)
async def w2_01(E, o):
    ds = [deuda('a', 'Tarjeta A', 'card', 0, 15000, 10, apr=36), deuda('b', 'Prestamo B', 'loan', 0, 20000, 20, apr=12)]
    for lang in ('es', 'en'):
        P = await E.nueva(estado(ds, [pago('x', 'b', '2026-09-28', 50000, 3000)], budget=35000, payday=24), lang=lang)
        await P.ir('savings')
        await P.ev("""()=>{const b=[...document.querySelectorAll('#payOrder .row-btn')].find(x=>/Tus deudas|Your debts/.test(x.innerText));if(b)b.click()}"""); await P.esperar(600)
        hoja = await P.hoja()
        o.si(f'{lang}: abre el historial de pagos', hoja.startswith('Historial de pagos' if lang == 'es' else 'Payment history'), hoja[:80])
        o.no_tiene(f'{lang}: no abre «Cuánto pago al mes»', hoja, 'Cuánto pago al mes' if lang == 'es' else 'How much I pay a month')
        await P.cerrar()


# ================================================================= D1 · un pago a «Todas mis deudas» antes de armar el plan (6l S D1, P1 a/b/c)
async def fin_recorrido(P):
    sk = P.pg.locator('#tourSkip')
    if await sk.count() and await sk.first.is_visible():
        await sk.first.click(); await P.esperar(400)


async def pagar_antes(P, monto):
    """Hoy → «Ya pagué» de la deuda de la bienvenida con ese total (se escribe solo el total; los intereses quedan como los trae la hoja)."""
    await P.ir('today')
    await P.pg.click('#view .focus-card [data-action=pay]'); await P.esperar(500)
    await P.pg.fill('#pTotal', str(monto)); await P.esperar(200)
    await confirmar_pago(P)


async def armar(P, debts, mas=None, responder=None, hasta=5, bajar_a=None):
    """Deudas → Armá tu plan: anota las deudas (dicts: tipo, nombre, saldo, tasa, minimo, dia, cuotas), pone «lo de más», sigue hasta el paso 5.
    Si aparece «¿A qué deuda fue?» elige el botón de `responder`. Devuelve {pregunta: bool, paso2: texto del paso 2 con 0 de más}."""
    R = {'pregunta': False, 'paso2': ''}
    await P.ir('debts')
    await P.pg.click('#view [data-action=wiz-open]'); await P.esperar(500)
    if await P.ev("()=>wiz&&wiz.step===0"): await P.pg.click('.wiz [data-action=wiz-next]'); await P.esperar(450)
    for i, d in enumerate(debts):
        ultima = i == len(debts) - 1
        await P.pg.click(f'#wType [data-v={d["tipo"]}]'); await P.esperar(150)
        await P.pg.fill('#wName', d['nombre'])
        if d['tipo'] == 'cuotas':
            await P.pg.fill('#wMin', str(d['minimo'])); await P.pg.fill('#wLeft', str(d['cuotas']))
        else:
            await P.pg.fill('#wBal', str(d['saldo'])); await P.pg.fill('#wApr', str(d['tasa'])); await P.pg.fill('#wMin', str(d['minimo']))
        if await P.ev("()=>document.getElementById('wDue').tagName") == 'SELECT': await P.pg.select_option('#wDue', str(d['dia']))
        else: await P.pg.fill('#wDue', str(d['dia']))
        await P.pg.click('.wiz [data-action=wiz-next]' if ultima else '.wiz [data-action=wiz-add]'); await P.esperar(450)
    for _ in range(14):
        st = await P.ev("()=>wiz?wiz.step:null")
        tx = await P.texto('.wiz')
        if '¿A qué deuda fue?' in tx or 'Which debt did it go to?' in tx:
            R['pregunta'] = True
            if responder is None: break
            await P.ev("""(n)=>{const b=[...document.querySelectorAll('.wiz button,.wiz [data-action],.wiz [role=button]')].find(x=>x.innerText.replace(/\\s+/g,' ').trim().startsWith(n))||[...document.querySelectorAll('.wiz button,.wiz [data-action],.wiz [role=button]')].find(x=>x.innerText.includes(n));if(b)b.click()}""", responder); await P.esperar(500)
            continue
        if st == 2:
            if mas is not None and await P.pg.locator('#wBudget').count():
                await P.pg.fill('#wBudget', str(mas)); await P.esperar(300)
                if mas == 0: R['paso2'] = await P.texto('.wiz')
            await P.pg.click('.wiz [data-action=wiz-next]'); await P.esperar(450); continue
        if st == hasta: break
        if await P.pg.locator('.wiz [data-action=wiz-choose]').count(): await P.pg.click('.wiz [data-action=wiz-choose]')
        elif await P.pg.locator('.wiz [data-action=wiz-next]').count(): await P.pg.click('.wiz [data-action=wiz-next]')
        else: break
        await P.esperar(450)
    return R


async def terminar(P):
    await P.pg.click('.wiz [data-action=wiz-finish]'); await P.esperar(1000); await fin_recorrido(P)


TARJ = dict(tipo='card', nombre='Tarjeta', saldo=200000, tasa=36, minimo=15000, dia=10)
PREST = dict(tipo='loan', nombre='Prestamo', saldo=300000, tasa=12, minimo=25000, dia=20)


def estado_bienvenida(minimo=40000, balance=400000):
    return estado([bienvenida_deuda(balance, minimo)], budget=minimo, payday=24, planDone=False)


@caso('d1-01', '6l S D1 · mes cubierto (pagaste ₡40,000 = lo que pide el plan): el paso 5 dice «Este mes pagás ₡40,000:» con una fila, las fechas corren un mes, Hoy dice pagado, el .ics no trae octubre y la racha cuenta el mes')
async def d1_01(E, o):
    for lang in ('es', 'en'):
        P = await E.nueva(estado_bienvenida(), lang=lang)
        await pagar_antes(P, 40000)
        R = await armar(P, [TARJ, PREST], mas=0)
        o.eq(f'{lang} · mes cubierto: no pregunta «¿A qué deuda fue?»', R['pregunta'], False)
        if lang == 'es':
            o.tiene('paso 2: la fecha de «Terminás en» corre un mes (la base dice diciembre de 2027)', R['paso2'], 'enero de 2028')
            tx = await P.texto('.wiz')
            mes = await mes_del_paso5(P)
            o.eq('paso 5: la cuenta del mes (v7.60.2: rótulo «Este mes» y «Al mes» ₡40,000, antes «Este mes pagás ₡40,000:»)', (mes['lbl'], mes['al'], mes['larga']), ('Este mes', 40000, None))
            o.no_tiene('paso 5: sin «pagos distintos a tu plan»', tx, 'distintos a tu plan')
            o.eq('paso 5: una sola fila (lo pagado)', await P.ev("()=>document.querySelectorAll('.wiz .wz-row').length"), 1)
            o.tiene('paso 5: Prestamo queda en cero un mes después (noviembre de 2027, no octubre)', tx, 'noviembre de 2027')
            o.tiene('paso 5: Terminás todo un mes después (v7.60.2: fecha corta de la caja «Terminás», ene. 2028; antes «enero de 2028»)', tx, 'Terminás ene. 2028 en')
        else:
            tx = await P.texto('.wiz')
            mes = await mes_del_paso5(P)
            o.eq('en · paso 5: la cuenta del mes (v7.60.2: rótulo «This month» y «Each month» ₡40,000, antes «This month you pay ₡40,000:»)', (mes['lbl'], mes['al'], mes['larga']), ('This month', 40000, None))
            o.no_tiene('en · paso 5: sin «differ from your plan»', tx, 'differ from your plan')
        await terminar(P)
        foco = await hoy_foco(P)
        o.tiene(f'{lang} · Hoy dice pagado', foco, await P.ev("()=>t('focus_done_t')"))
        ev = eventos_ics(await P.ev("()=>remindersICS()"))
        o.eq(f'{lang} · .ics: Tarjeta empieza en noviembre', ics_de(ev, 'Tarjeta')[0], '20261110')
        o.eq(f'{lang} · .ics: Prestamo empieza en noviembre', ics_de(ev, 'Prestamo')[0], '20261120')
        o.eq(f'{lang} · la racha cuenta el mes', await P.ev("()=>onTimeStreak()"), 1)
        await P.cerrar()


@caso('d1-02', '6l S D1 · el pago NO alcanza para el plan (pagaste ₡10,000; el plan pide ₡27,000): Armá tu plan pregunta «¿A qué deuda fue?» antes del último paso; la respuesta decide qué deuda queda pendiente y lo que falta')
async def d1_02(E, o):
    for resp, esp_foco, esp_filas in (('Tarjeta', '5,000', {'Tarjeta': 5000, 'Prestamo': 12000}), ('Prestamo', '15,000', {'Tarjeta': 15000, 'Prestamo': 2000})):
        P = await E.nueva(estado_bienvenida(), lang='es')
        await pagar_antes(P, 10000)
        pr = dict(PREST, minimo=12000)
        R = await armar(P, [TARJ, pr], mas=0, responder=resp)
        o.eq(f'(fue a {resp}) Armá tu plan hace la pregunta', R['pregunta'], True)
        tx = await P.texto('.wiz')
        mes = await mes_del_paso5(P)
        o.eq(f'(fue a {resp}) paso 5: la cuenta del mes (v7.60.2: rótulo «Este mes» y «Al mes» ₡27,000, antes «Este mes pagás ₡27,000:»)', (mes['lbl'], mes['al'], mes['larga']), ('Este mes', 27000, None))
        o.no_tiene(f'(fue a {resp}) paso 5: sin «pagos distintos a tu plan»', tx, 'distintos a tu plan')
        await terminar(P)
        foco = await hoy_foco(P)
        o.tiene(f'(fue a {resp}) Hoy pide lo que falta de la primera por fecha (Tarjeta, el 10)', foco, esp_foco)
        filas = {f['nombre']: f['monto'] for f in await filas_mes(P)}
        for n, m in esp_filas.items(): o.eq(f'(fue a {resp}) lista del mes · {n}', filas.get(n), m)
        await P.cerrar()


@caso('d1-03', '6l S D1 · con una sola deuda posible no pregunta: se asigna sola (pagaste ₡10,000 de ₡27,000: Hoy pide ₡17,000)')
async def d1_03(E, o):
    P = await E.nueva(estado_bienvenida())
    await pagar_antes(P, 10000)
    R = await armar(P, [dict(TARJ, saldo=500000, minimo=27000)], mas=0)
    o.eq('no pregunta', R['pregunta'], False)
    await terminar(P)
    foco = await hoy_foco(P)
    o.tiene('Hoy pide lo que falta (27,000 − 10,000)', foco, '17,000')
    await P.cerrar()


@caso('d1-04', '6l S D1 · P1 a (control) · pagaste ₡30,000 y el plan pide ₡77,000: lo que falta (₡47,000) cubre los pagos de las dos deudas y se reparte sin preguntar; paso 5 «Este mes pagás ₡77,000:»', control=True)
async def d1_04(E, o):
    P = await E.nueva(estado_bienvenida())
    await pagar_antes(P, 30000)
    R = await armar(P, [TARJ, PREST], mas=37000)
    o.eq('no pregunta (alcanza)', R['pregunta'], False)
    tx = await P.texto('.wiz')
    mes = await mes_del_paso5(P)
    o.eq('paso 5: ₡77,000 (v7.60.2: rótulo «Este mes» y «Al mes» ₡77,000, antes «Este mes pagás ₡77,000:»)', (mes['lbl'], mes['al'], mes['larga']), ('Este mes', 77000, None))
    o.no_tiene('paso 5: sin «distintos»', tx, 'distintos a tu plan')
    await terminar(P)
    filas = await filas_mes(P)
    o.eq('Hoy · lo pendiente suma lo que falta (₡47,000)', sum(f['monto'] or 0 for f in filas if not f['visto']), 47000)
    await P.cerrar()


@caso('d1-05', '6l S D1 · P1 c · las compras a cuotas no quedan cubiertas: pagaste ₡55,000 (todo el plan de ₡55,000) y la tarjeta queda cubierta, pero la cuota de la compra (cobro fijo de la tienda) sigue pendiente')
async def d1_05(E, o):
    P = await E.nueva(estado_bienvenida(minimo=55000))
    await pagar_antes(P, 55000)
    await armar(P, [TARJ, dict(tipo='cuotas', nombre='Celular', minimo=40000, cuotas=6, dia=5)], mas=0)
    await terminar(P)
    filas = await filas_mes(P)
    pend = [f for f in filas if not f['visto'] and 'toca pagar' in f['texto']]
    o.eq('lo pendiente este mes: solo Celular', [f['nombre'] for f in pend], ['Celular'])
    o.eq('Celular pendiente por su cuota', [f['monto'] for f in pend], [40000])
    ev = eventos_ics(await P.ev("()=>remindersICS()"))
    o.eq('.ics: la Tarjeta (cubierta) empieza en noviembre', ics_de(ev, 'Tarjeta')[0], '20261110')
    o.eq('.ics: la compra a cuotas (no cubierta, P1 c) sigue este mes: octubre', ics_de(ev, 'Celular')[0], '20261005')
    await P.cerrar()


@caso('d1-06', '6l S D1 · P1 b + P6 · «Faltan de anotar» se queda con su pago de ₡20,000: el paso 5 la muestra, lo que dice es lo que se guarda (paso 5 = S.budget) y Hoy pide lo que falta de cada una (la tarjeta su pago, «Faltan de anotar» lo que le falta de su pago)')
async def d1_06(E, o):
    P = await E.nueva(estado_bienvenida())
    await pagar_antes(P, 20000)
    R = await armar(P, [dict(TARJ, saldo=100000)], mas=0)
    o.eq('no pregunta (el pago ya es de una deuda que sigue viva)', R['pregunta'], False)
    tx = await P.texto('.wiz')
    mes = await mes_del_paso5(P)   # v7.60.2 · la cifra que decía «Este mes pagás ₡X:»: con la cuenta igual al plan, el rótulo «Este mes» y «Al mes» = X; si no, la frase larga
    paso5 = mes['al'] if mes['lbl'] == 'Este mes' and mes['larga'] is None else mes['larga']
    o.no_tiene('paso 5: sin «pagos distintos a tu plan»', tx, 'distintos a tu plan')
    await terminar(P)
    S_budget = await P.ev("()=>Math.round(S.budget)")
    o.eq('el paso 5 dice lo que se guarda (S.budget)', paso5, S_budget)
    faltan = await P.ev("()=>{const d=S.debts.find(x=>x.onb===true);return d?dueMin(d):null}")
    o.si('«Faltan de anotar» sigue como deuda con su pago', faltan is not None and faltan > 20000, faltan)
    filas = {f['nombre']: f for f in await filas_mes(P)}
    o.eq('Hoy · la tarjeta pide su pago, sin cargar con lo de la otra', (filas.get('Tarjeta') or {}).get('monto'), 15000)
    o.eq('Hoy · «Faltan de anotar» pide lo que le falta de su pago (pago − ₡20,000)', (filas.get('Faltan de anotar') or {}).get('monto'), (faltan - 20000) if faltan else None)
    o.eq('Hoy · «Faltan de anotar» sin ✓ hasta completar', (filas.get('Faltan de anotar') or {}).get('visto'), False)
    o.eq('Hoy: ₡20,000 pagados + lo pendiente = lo que dijo el paso 5', 20000 + sum(f['monto'] or 0 for f in filas.values()), paso5)
    await P.cerrar()


CLAVES_PAGO = ['id', 'debt', 'date', 'total', 'interest', 'ins', 'extra', 'name', 'gave']   # las que ya tiene un pago en la base ('gave': los stickers que ese pago dio)


@caso('d1-07a', '6l S D1 («se guarda marcado», lo que dice el spec, sin nombres): el pago hecho antes de armar el plan trae alguna marca que un pago normal no trae; un pago normal de otra deuda NO la trae')
async def d1_07a(E, o):
    P = await E.nueva(estado_bienvenida())
    await pagar_antes(P, 10000)
    marcas = await P.ev("(c)=>Object.keys(S.payments[0]).filter(k=>!c.includes(k))", CLAVES_PAGO)
    o.si('el pago de antes del plan trae una marca nueva', len(marcas) >= 1, marcas)
    await P.cerrar()
    P = await E.nueva(estado([deuda('t1', 'Tarjeta', 'card', 50000, 15000, 15, apr=36), deuda('onb', 'Faltan de anotar', 'loan', 300000, 20000, 15, apr=20, onb=True, aprAssumed=True)], budget=35000, planDone=True))
    await abrir_pago(P, 'onb', 10000); await confirmar_pago(P)
    o.eq('un pago a «Faltan de anotar» DESPUÉS de armar el plan no trae marcas nuevas (la marca es solo de antes del plan)', await P.ev("(c)=>Object.keys(S.payments[0]).filter(k=>!c.includes(k))", CLAVES_PAGO), [])
    await P.cerrar()


@caso('d1-07', '6l S D1 · lo que se guarda en el pago (nombres del plan: pre:1 y to:<id>; ver LEEME, estos dos nombres salen de plan-final D1-1/D1-9 y NO del spec: si el constructor eligió otros, cambia esto, no el spec; d1-07a es lo que el spec dice)')
async def d1_07(E, o):
    P = await E.nueva(estado_bienvenida())
    await pagar_antes(P, 10000)
    o.eq('pre', await P.ev("()=>S.payments.map(p=>p.pre)"), [1])
    await armar(P, [TARJ, dict(PREST, minimo=12000)], mas=0, responder='Tarjeta')
    await terminar(P)
    o.eq('to apunta a la Tarjeta', await P.ev("()=>{const t=S.debts.find(d=>d.name==='Tarjeta');return S.payments.length&&t?S.payments[0].to===t.id:null}"), True)
    await P.cerrar()


@caso('d1-08', '6l S D1 («antes de armar el plan») · un pago a «Faltan de anotar» DESPUÉS de armar el plan y «Revisar mi plan paso a paso»: no pregunta «¿A qué deuda fue?» y llega al paso 5 (control: pasa con la base; solo falla con una implementación que marque o pregunte por pagos de después del plan)', control=True)
async def d1_08(E, o):
    P = await E.nueva(estado([deuda('t1', 'Tarjeta', 'card', 50000, 15000, 15, apr=36), deuda('onb', 'Faltan de anotar', 'loan', 300000, 20000, 15, apr=20, onb=True, aprAssumed=True)], [pago('q', 'onb', '2026-10-02', 4000, 1667)], budget=35000, payday=24, planDone=True))
    meses, _ = await terminas_todo(P)
    txt = await P.texto('.wiz')   # v8 (reskin): innerText trae «ESTE MES» (text-transform); el rótulo se busca sin mayúsculas
    o.no_tiene('no sale la pregunta', txt, '¿A qué deuda fue?')
    o.si('«Faltan de anotar» sigue viva (si no, esta prueba no prueba nada)', await P.ev("()=>S.debts.some(d=>d.onb===true)"), None)
    o.si('llegó al paso 5 (v7.60.2: el rótulo «Este mes» o «Este mes pagás …», y el botón de empezar)', 'este mes' in txt.lower() and await P.ev("()=>!!wiz&&wiz.step===5&&!!document.querySelector('.wiz [data-action=wiz-finish]')"), txt[-200:])
    await P.cerrar()


@caso('d1-09', '6l S D1 · mes cubierto con lo pagado MAYOR que el plan (pagaste ₡60,000; el plan pide ₡40,000): sigue cubierto; el paso 5 dice «Este mes pagás ₡60,000:» (lo pagado); Hoy dice pagado')
async def d1_09(E, o):
    P = await E.nueva(estado_bienvenida())
    await pagar_antes(P, 60000)
    R = await armar(P, [TARJ, PREST], mas=0)
    o.eq('no pregunta', R['pregunta'], False)
    tx = await P.texto('.wiz')
    o.tiene('paso 5: «Este mes pagás ₡60,000:»', tx, 'Este mes pagás ₡60,000:')   # v7.60.2 · lo pagado es distinto al plan: la frase larga se queda (spec 14 oct, punto 1) y no sale el rótulo «Este mes»
    mes = await mes_del_paso5(P)
    o.eq('paso 5: frase larga con lo pagado (₡60,000) y «Al mes» sigue en el plan (₡40,000), sin rótulo', (mes['lbl'], mes['al'], mes['larga']), (None, 40000, 60000))
    o.no_tiene('paso 5: sin «pagos distintos a tu plan»', tx, 'distintos a tu plan')
    await terminar(P)
    o.tiene('Hoy dice pagado', await hoy_foco(P), await P.ev("()=>t('focus_done_t')"))
    await P.cerrar()


@caso('p6-06', '6l S «Pago a medias» (supuesto: el plan del mes se calcula con los saldos de INICIO del mes) · A ₡300,000 y B ₡310,000 al 12 %, plan ₡100,000; B pagó ₡20,000 de capital y hoy es la más pequeña: A sigue siendo la de arriba (pendiente ₡90,000) y B queda completa; el plan no cambia de deuda a mitad del mes')
async def p6_06(E, o):
    ds = [deuda('a', 'Tarjeta A', 'card', 300000, 10000, 10, apr=12), deuda('b', 'Prestamo B', 'loan', 290000, 10000, 20, apr=12)]
    P = await E.nueva(estado(ds, [pago('x', 'b', '2026-10-02', 20000, 0)], budget=100000, payday=24, method='snowball'))
    filas = await P.ev("()=>monthPayments().map(x=>({id:x.d.id,amount:x.amount,paid:!!x.paid}))")
    por = {f['id']: f for f in filas}
    o.eq('A pide los ₡90,000 (mínimo + lo de más)', (por.get('a') or {}).get('amount'), 90000)
    o.eq('A sin ✓', (por.get('a') or {}).get('paid'), False)
    o.eq('B completa (pagó ₡20,000 de ₡10,000)', (por.get('b') or {}).get('paid'), True)
    await P.cerrar()


def split_ent(alloc):
    r = [math.floor(x + 1e-9) for x in alloc]; left = round(sum(alloc)) - sum(r)
    for i in sorted([i for i in range(len(alloc)) if alloc[i] > 0], key=lambda i: -(alloc[i] - r[i])):
        if left > 0: r[i] += 1; left -= 1
    return r


@caso('p6-04', '6l S «Pago a medias» + U2 regla 2 (b) · 60 meses al azar con pagos parciales: lo pendiente de cada deuda = lo que el plan le da (sobre los saldos de inicio del mes) − la suma de los total de sus pagos, sin bajar de 0; la que no se tocó pide su parte del plan', pantalla=False)
async def p6_04(E, o):
    P = await E.nueva(estado([tarjeta620()]))
    rnd = random.Random(61); malos = 0; n = 0
    for k in range(60):
        ds = []
        for j in range(rnd.randint(2, 4)):
            bal = rnd.randint(200, 3000) * 1000; mn = max(8000, round(bal * rnd.uniform(.03, .06), -3))
            ds.append(deuda(f'd{j}', f'D{j}', rnd.choice(['card', 'loan']), bal, mn, rnd.randint(1, 28), apr=round(rnd.uniform(8, 40), 2)))
        presu = sum(d['min'] for d in ds) + rnd.choice([0, 15000, 60000, 120000]); metodo = rnd.choice(['snowball', 'avalanche'])
        ref = sim_nuevo(ds, presu, metodo)
        if not ref['ok'] and ref.get('short'): continue
        cuota = split_ent(ref['alloc']) if ref['alloc'] else [due_min(d) for d in ds]
        pagos = []; saldo_hoy = []
        for i, d in enumerate(ds):
            pagado = 0
            if rnd.random() < .6 and cuota[i] > 2000:
                pagado = math.floor(cuota[i] * rnd.choice([.3, .5, .8, 1.0]))
                it = min(pagado, round(d['balance'] * d['apr'] / 1200)); pagos.append(pago(f'x{i}', d['id'], '2026-10-02', pagado, it))
            saldo_hoy.append(d['balance'] - (pagado - (min(pagado, round(d['balance'] * d['apr'] / 1200)) if pagado else 0)))
            ds[i] = dict(d, balance=saldo_hoy[-1])
        # el plan se calcula con los saldos de inicio del mes (monthStart): los de antes de los pagos de este mes
        inicio = [dict(d, balance=d['balance'] + sum(p['total'] - p['interest'] for p in pagos if p['debt'] == d['id'])) for d in ds]
        ref = sim_nuevo(inicio, presu, metodo); cuota = split_ent(ref['alloc']) if ref['alloc'] else [due_min(d) for d in inicio]
        filas = await P.ev("""([ds,ps,b,m])=>{S.debts=ds;S.payments=ps;S.budget=b;S.method=m;return monthPayments().map(x=>({id:x.d.id,amount:x.amount,paid:!!x.paid}))}""", [ds, pagos, presu, metodo])
        por = {f['id']: f for f in filas}
        for i, d in enumerate(ds):
            T = sum(p['total'] for p in pagos if p['debt'] == d['id']); falta = max(0, cuota[i] - T); f = por.get(d['id']); n += 1
            if falta > 0.5: bien = f is not None and not f['paid'] and abs(f['amount'] - falta) <= 1
            else: bien = f is None or f['paid'] or f['amount'] <= 1
            if not bien:
                malos += 1
                if malos <= 4: o.mal.append(f'escenario {k} deuda {d["id"]}: plan {cuota[i]}, pagado {T}: debía faltar {falta}, la app da {f}')
    o.si('deudas comparadas', n >= 100, n); o.eq('deudas donde lo pendiente no es plan − pagado', malos, 0)
    await P.cerrar()


# ================================================================= corredor
async def principal():
    solo = [x.strip() for x in os.environ.get('SOLO', '').split(',') if x.strip()]
    motores = [m for m in os.environ.get('MOTORES', 'chromium,webkit').split(',') if m]
    sel = [c for c in CASOS if not solo or any(s in c[0] or s in c[1] for s in solo)]
    if os.environ.get('LISTAR'):
        for id_, nombre, pant, ctl, _ in sel: print(('[control] ' if ctl else '') + id_ + ' · ' + nombre + ('' if pant else '  (solo chromium)'))
        return 0
    res = []; t0 = time.time()
    async with async_playwright() as p:
        nav = {}
        if 'chromium' in motores: nav['chromium'] = await p.chromium.launch(executable_path=CHROME)
        if 'webkit' in motores: nav['webkit'] = await p.webkit.launch()
        E = Entorno(nav)
        for motor in nav:
            for id_, nombre, pant, ctl, fn in sel:
                if motor == 'webkit' and not pant: continue
                E.motor = motor; o = Obs(); t1 = time.time(); caida = None
                try: await fn(E, o)
                except Exception as ex:
                    caida = type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0][:300]
                    tr = [l.strip() for l in traceback.format_exc().splitlines() if 'v759test' in l][-2:]
                    caida += ' @ ' + ' | '.join(tr)
                    if os.environ.get('DEBUG'): traceback.print_exc()
                await E.cerrar_todo()
                est = 'EXCEPCION' if caida else ('FALLA' if o.mal else 'PASA')
                res.append((motor, id_, est, o, caida, ctl))
                print(f'{est:9} [{motor}] {id_} · {nombre[:150]}  ({o.n} comprobaciones, {time.time()-t1:.0f}s)')
                for m in o.mal[:6]: print('            - ' + m)
                if len(o.mal) > 6: print(f'            … y {len(o.mal)-6} más')
                if caida: print('            ! ' + caida)
                sys.stdout.flush()
        for b in nav.values(): await b.close()
    por = {}
    for m, i, e, o, c, ctl in res: por[e] = por.get(e, 0) + 1
    print(f'\nRESUMEN: {por} en {time.time()-t0:.0f}s · app: {CARPETA}')
    return 1 if (por.get('FALLA') or por.get('EXCEPCION')) else 0


if __name__ == '__main__':
    rc = asyncio.run(principal())
    assert rc == 0, 'v759test: hay casos que fallan (ver arriba)'
