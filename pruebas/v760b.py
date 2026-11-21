# v760b.py · segunda tanda de v7.60 (spec «Decidido en el cierre de v7.60 (Wilmer, 8 oct, con fotos)» puntos 1–4 y «Reglas de M que salieron al construir v7.60» regla 3; spec 6l M)
# Escrita desde el spec por quien NO construye (regla 12). Cada caso nombra el punto del spec que prueba y compara VALORES: un caso cuyo comportamiento nuevo no existe todavía
# falla porque lee otro valor, no porque se caiga. Los CONTROLES (lo que no debe cambiar) van dentro del mismo caso, para que el caso pueda fallar por pasarse de largo.
#
# Uso:  CHROME=/ruta/chromium python v760b.py [carpeta-de-la-app]      (sin argumento: ../app si existe; si no, base/app junto a este archivo)
#       SOLO=d3-01 python v760b.py        (los casos cuyo id o nombre contiene el texto; coma para varios)
#       MOTORES=chromium,webkit  (por defecto los dos; todos los casos de pantalla y de escribir corren en ambos)
#       LISTAR=1  lista los casos.   MAX=100  muestra todas las diferencias de cada caso (por defecto 6).
# Reloj fijo: sábado 3 de octubre de 2026, 10:00 (-06:00). Puertos al azar entre 20000 y 60000. Un navegador a la vez.
# Sale con código 1 si algún caso FALLA o se CAE (EXCEPCION = un defecto de la prueba, no de la app).
import asyncio, functools, json, os, random, re, socket, subprocess, sys, tempfile, threading, time, traceback, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mesesref import fin_tu_plan, fin_estado
from _pant781 import toca_afuera  # v7.81 · spec 6v.2 d: una pantalla completa no tiene afuera; se cierra con «‹ Atrás»
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright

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
    def __init__(s): s.mal = []; s.n = 0; s.info = {}; s.notas = []
    def nota(s, texto):
        """Informa, no falla: lo que el constructor tiene que mirar y listar en su cierre (el spec lo pide, la prueba no puede decidirlo)."""
        if texto not in s.notas: s.notas.append(texto)
    def eq(s, rotulo, obtenido, esperado):
        s.n += 1
        if obtenido != esperado: s.mal.append(f'{rotulo}: obtuve {obtenido!r}, esperaba {esperado!r}')
    def si(s, rotulo, cond, dato=None):
        s.n += 1
        if not cond: s.mal.append(f'{rotulo}' + (f' (visto: {dato!r})' if dato is not None else ''))
    def tiene(s, rotulo, texto, trozo):
        s.n += 1
        if trozo not in (texto or ''): s.mal.append(f'{rotulo}: no aparece {trozo!r} en {(texto or "")[:300]!r}')
    def no_tiene(s, rotulo, texto, trozo):
        s.n += 1
        if trozo in (texto or ''): s.mal.append(f'{rotulo}: aparece {trozo!r} en {(texto or "")[:300]!r}')
    def sin_rx(s, rotulo, texto, rx, ci=True):
        """El texto no tiene nada que case con la expresión (por defecto sin distinguir mayúsculas; ci=False las distingue)."""
        s.n += 1
        m = re.search(rx, texto or '', re.I if ci else 0)
        if m: s.mal.append(f'{rotulo}: aparece {m.group(0)!r} en {(texto or "")[:300]!r}')


CASOS = []   # (id, nombre, fn)


def caso(id, nombre):
    def d(fn): CASOS.append((id, nombre, fn)); return fn
    return d


# ---------------------------------------------------------------- estado a mano (forma de v760test.py)
def deuda(id, name, type, balance, min, due, apr=None, **k):
    d = {'id': id, 'onb': False, 'name': name, 'type': type, 'balance': balance, 'apr': (0 if type == 'cuotas' else 30) if apr is None else apr, 'min': min, 'due': due, 'ins': 0}
    d.update(k); return d


def estado(debts, payments=(), **k):
    e = {'lang': 'es', 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 900000, 'hours': 173, 'essentials': 400000,
         'payday': 30, 'budget': 100000, 'method': 'snowball', 'planDone': True, 'debts': list(debts), 'fund': {'balance': 0, 'monthly': 0}, 'yearly': [],
         'aguinaldo': 0, 'payments': list(payments), 'toured': True, 'tips': {'today': True, 'debts': True, 'money': True, 'progress': True}}
    e.update(k); return e


def limpio(t):
    return re.sub(r'\s+', ' ', (t or '').replace(' ', ' ').replace(' ', ' ')).strip()


# ---------------------------------------------------------------- páginas
LISTA_JS = "()=>{try{return typeof S!=='undefined'&&!!S&&typeof render==='function'&&typeof num==='function'}catch(e){return false}}"


async def lista(pg):
    """La app (5 MB) ya arrancó: `S`, `render` y `num` existen."""
    try: await pg.wait_for_function(LISTA_JS, timeout=30000)
    except Exception: pass
    await pg.wait_for_timeout(900)


class Pagina:
    def __init__(s, pg, errs, ctx): s.pg = pg; s.errs = errs; s.ctx = ctx
    async def ev(s, js, arg=None): return await s.pg.evaluate(js, arg)
    async def esperar(s, ms=450): await s.pg.wait_for_timeout(ms)
    async def ir(s, tab):
        await s.pg.click(f'.tabs [data-tab={tab}]'); await s.esperar(500)
    async def texto(s, sel):
        return limpio(await s.ev("(q)=>{const e=document.querySelector(q);return e?e.innerText:''}", sel))
    async def hoja(s):
        return limpio(await s.ev("()=>{const e=document.getElementById('sheetBody')||document.getElementById('sheet');return e?e.innerText:''}"))
    async def hoja_abierta(s):
        return await s.ev("()=>{const e=document.getElementById('sheet');return !!e&&e.classList.contains('open')}")
    async def cerrar_hojas(s):
        for _ in range(6):
            if not await s.hoja_abierta(): break
            await toca_afuera(s.pg, position={'x': 100, 'y': 8}); await s.esperar(450)
    async def cerrar(s): await s.ctx.close()


class Entorno:
    def __init__(s, navegadores): s.nav = navegadores; s.abiertas = []; s.motor = 'chromium'
    async def nueva(s, est, reloj=RELOJ, W=390, H=844, lang='es', tema='light', reducir=True, sin_tips=True):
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
        await pg.goto(APP); await lista(pg)
        P = Pagina(pg, errs, ctx); s.abiertas.append(P)
        if sin_tips and est.get('onboarded'):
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


# ---------------------------------------------------------------- ayudas para escribir en los campos (las de v760test.py)
async def valor(P, sel):
    return await P.ev("(q)=>{const e=document.querySelector(q);return e?e.value:null}", sel)


async def numero(P, id_):
    """El número que lee la app del campo (num())."""
    return await P.ev("(i)=>document.getElementById(i)?num(i):null", id_)


async def enfocar(P, sel, pos=None):
    """Foco en el campo (como un toque: dispara focusin); sin `pos`, con el cursor al final; con `pos`, el cursor ahí."""
    await P.ev("""([q,p])=>{const e=document.querySelector(q);e.focus();const n=p==null?e.value.length:p;e.setSelectionRange(n,n)}""", [sel, pos])


LEE_CAMPO = "(q)=>{const e=document.querySelector(q);return e?[e.value,e.selectionStart]:null}"


async def sosiego(P, sel, ms=40, tope=12):
    """Espera a que el campo se asiente: valor y cursor iguales en dos lecturas seguidas."""
    await P.esperar(ms)
    antes = await P.ev(LEE_CAMPO, sel)
    for _ in range(tope):
        await P.esperar(30)
        ahora = await P.ev(LEE_CAMPO, sel)
        if ahora == antes: return ahora
        antes = ahora
    return antes


async def vaciar(P, sel):
    """Selecciona todo y borra con la tecla Borrar (como lo haría una persona)."""
    await P.ev("(q)=>{const e=document.querySelector(q);e.focus();e.select()}", sel)
    await P.pg.keyboard.press('Backspace'); await sosiego(P, sel)


async def teclear_aqui(P, sel, texto, ms=40):
    """Escribe `texto` tecla por tecla desde donde está el cursor (sin enfocar de nuevo). Devuelve el valor del campo después de cada tecla."""
    vistos = []
    for ch in texto:
        await P.pg.keyboard.type(ch); await sosiego(P, sel, ms)
        vistos.append(await valor(P, sel))
    return vistos


async def teclear(P, sel, texto, vaciando=True, ms=40):
    """Como v760test.py: vacía (o deja el campo como está) y escribe `texto` tecla por tecla."""
    if await P.pg.evaluate("(s)=>{const e=document.querySelector(s);return e?e.tagName:null}", sel) == 'SELECT':   # v8 · spec 6v8.23: el día del mes es una lista
        if await P.pg.evaluate("([s,v])=>[...document.querySelector(s).options].some(o=>o.value===v)", [sel, texto]): await P.pg.select_option(sel, texto)   # un día que no está en la lista no entra (como en el teléfono)
        return [await P.pg.input_value(sel)]
    if vaciando: await vaciar(P, sel)
    else: await enfocar(P, sel)
    return await teclear_aqui(P, sel, texto, ms)


async def abrir(P, js, espera=550):
    await P.ev(js); await P.esperar(espera)


async def pagina_ancho(P):
    return await P.ev("()=>document.documentElement.scrollWidth")


def tiene_ci(texto, trozo): return trozo.lower() in (texto or '').lower()


# ================================================================= datos de D1 y D2
ROPA = deuda('c1', 'Ropa', 'cuotas', 60000, 20000, 5)
TELE = deuda('c2', 'Tele', 'cuotas', 100000, 50000, 20)
CEL = deuda('c3', 'Celular', 'cuotas', 360000, 40000, 5)
CUO2 = [ROPA, TELE]                       # tus pagos suman ₡70,000
CUO1 = [CEL]                              # tu cuota: ₡40,000
TARJ = deuda('t1', 'Tarjeta', 'card', 60000, 15000, 15, apr=36)
TARJ_CUO = [TARJ, CEL]                    # tus pagos suman ₡55,000
PRES10 = deuda('l1', 'Prestamo', 'loan', 100000, 10000, 10, apr=10)
# v7.61 (spec cierre de v7.60, punto 9): «Cuál va primero», el ahorro y «¿Por qué este orden?» solo salen si los dos órdenes dan un plan distinto (meses o intereses): con UNA sola deuda con intereses no salen. Este es el control
# de que SÍ salen: una tarjeta barata y chica, un préstamo caro y grande y una compra a cuotas (bola de nieve ₡68,456 de intereses y avalancha ₡66,555 con ₡100,000 al mes: modelo independiente fechaquieta_ref)
TARJ2_CUO = [deuda('t2', 'Tarjeta', 'card', 60000, 15000, 15, apr=10), deuda('l2', 'Prestamo', 'loan', 400000, 20000, 10, apr=36), CEL]
PAGADA = deuda('t0', 'Tarjeta vieja', 'card', 0, 15000, 15, apr=36)          # saldo 0: no es una deuda que quede
ONB = deuda('o1', 'Faltan de anotar', 'loan', 500000, 30000, 15, apr=20, onb=True)


def pres0(bal, mn, **k):
    d = deuda('l0', 'Prestamo', 'loan', bal, mn, 10, apr=0); d.update(k); return d


# lo que dice Tu plan (la línea de «Pagás … al mes», #planHead p.body) con solo compras a cuotas y lo lo de más en 0: clave nueva plan_budget_min_cuo (spec «Decidido en el cierre de v7.60», 1)
MIN_CUO = {'es': 'Pagás {b} al mes: justo lo necesario.', 'en': 'You pay {b} a month: just what is needed.'}
# la frase de siempre (plan_budget_min) cuando alguna deuda sí recibe lo de más: no cambia
MIN_LARGA = {'es': 'Pagás {b} al mes: justo lo necesario. Si algún mes podés pagar más, vas a terminar antes.',
             'en': 'You pay {b} a month: just what is needed. If some month you can pay more, you will finish sooner.'}
# con plata de más y solo cuotas (cierre de v7.59, A): no cambia
MAS_CUO2 = {'es': 'Pagás ₡100,000 al mes: ₡30,000 más que tus pagos.', 'en': 'You pay ₡100,000 a month: ₡30,000 more than your payments.'}
MAS_CUO1 = {'es': 'Pagás ₡100,000 al mes: ₡60,000 más que tu cuota.', 'en': 'You pay ₡100,000 a month: ₡60,000 more than your installment.'}
# T9 («Tus compras a cuotas no cobran intereses…»): no es «Primero {name}» y se queda
T9 = {'es': 'Tus compras a cuotas no cobran intereses: se terminan solas, con su cuota.', 'en': 'Your installment purchases charge no interest: they end on their own, with their installment.'}
# «Primero {name}…» (Deudas) y «Tu plan empieza por {name}» / «… pasan a {next}» (Armá tu plan): lo que se esconde con solo compras a cuotas
RX_PRIMERO = {'es': r'\bPrimero\s', 'en': r'\bFirst\s'}   # con mayúscula: «Primero Ropa…» / «First Ropa…» (los rótulos van en mayúsculas por CSS: «CUÁL VA PRIMERO» no cuenta)
RX_EMPIEZA = {'es': r'empieza por|empezás por', 'en': r'starts? with'}   # v7.60.2 · la frase es ahora la cajita «Empezás por» / «You start with»: la expresión tiene que seguir atrapándola
RX_PASAN = {'es': r'\bpasan? a\b', 'en': r'\bmoves? to\b'}   # v7.60.2 · «{min} pasan a {next}» / «{min} move to {next}»
# D1/C: lo que SÍ queda con una tarjeta o un préstamo con saldo (Deudas)
UNICA = {'es': 'Primero {n}, la única que cobra intereses.', 'en': 'First {n}, the only one that charges interest.'}
CERO = {'es': 'Primero Prestamo. Ninguna cobra intereses.', 'en': 'First Prestamo. None charge interest.'}   # D2 (cambia C de v7.59)
# v7.61 (d1-06): con solo compras a cuotas la misma línea lleva id planEnd (el recorrido no ilumina «A cuál le toca primero» sobre ella); se lee cualquiera de las dos
ORDER_JS = "()=>{const e=document.getElementById('planOrder')||document.getElementById('planEnd');return e&&e.offsetParent!==null?e.textContent.replace(/\\s+/g,' ').trim():null}"   # v8 (spec 6v8.1 fila 31): textContent; con camino «Lo de más va a X.» queda en span.rc-fuera.rc-va-a (antes innerText)
# v8 (spec 6v8.1 fila 31): con camino, la deuda de «Lo de más va a X» es la parada resaltada .rc-va; sin camino (v7.114) da null
VA_JS = r"""()=>{const L=s=>(s||'').replace(/\s+/g,' ').trim(),r=document.querySelector('#view .rc-ruta');return r?[...r.querySelectorAll('.rc-va')].map(x=>L((x.querySelector('.rc-nombre')||x.querySelector('.name')||x).textContent)):null}"""
VISIBLES_ORDEN_JS = "()=>[...document.querySelectorAll('#planCard [data-action=method-info],#planCard [data-action=method]')].filter(b=>b.offsetParent!==null).length"
STARTS_JS = "()=>{const e=document.querySelector('.wiz .wz-starts');return e&&e.offsetParent!==null?e.innerText.replace(/\\s+/g,' ').trim():null}"


async def va_camino(P, o, rot, va):
    """v8 (spec 6v8.1 fila 31): con camino, la parada resaltada nombra la misma deuda que «Lo de más va a {va}» (sin lo de más: ninguna)."""
    r = await P.ev(VA_JS)
    if r is not None: o.eq(f'{rot} · el camino resalta la misma deuda (.rc-va)', sorted(r), sorted([va] if va else []))


async def orden_v8(P, o, rot, va):
    """v8 (spec 6v8.1 fila 31): el texto entero de #planOrder (textContent; antes innerText) y la parada resaltada."""
    await va_camino(P, o, rot, va)
    return limpio(await P.ev("()=>{const e=document.getElementById('planOrder');return e?e.textContent:''}"))


def dinero(n): return '₡{:,}'.format(n)


def linea_orden(ds, presu, lang, va=None, cuotas=True, S=None):
    """# v7.61 (spec cierre de v7.60, punto 9): lo que dice #planOrder: «Lo de más va a {va}. » (solo con lo de más, varias deudas y no solo cuotas) + «Terminás todo en unos {n} meses.» (n del modelo independiente; con `S` toma las deudas
    como las dejó la app) + la nota de las compras a cuotas, si hay."""
    fin = fin_estado(S, lang) if S else fin_tu_plan(ds, presu, lang=lang)
    return ((f'Lo de más va a {va}. ' if lang == 'es' else f'What you add on top goes to {va}. ') if va else '') + fin + ((' ' + T9[lang]) if cuotas else '')


async def linea_pago(P):
    """La línea «Pagás … al mes» de Tu plan en Deudas."""
    return await P.texto('#planHead p.body')


def frases_con_nombre(texto, nombres=('Ropa', 'Tele', 'Celular')):
    """Las frases (sin las filas de la lista, que llevan «›» o «·») que nombran una de las compras a cuotas del caso. Solo informa: el spec pide que el constructor las lea y las liste."""
    out = []
    for f in re.split(r'(?<=[.!?])\s+', texto or ''):
        f = f.split('›')[-1].strip()         # el pedazo de lista que antecede («Ropa cuota ₡20,000 ›») no es la frase
        if any(n in f for n in nombres) and '·' not in f and f not in out: out.append(f)
    return out


def anotar_frases(o, lang, pantalla, texto):
    for f in frases_con_nombre(texto): o.nota(f'[{lang}] {pantalla}: «{f}»')


MESES_CERO = {'es': ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre'],
              'en': ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']}


def fecha_cero(lang, n):
    """v7.60.2 · el mes y el año del mes número n, contando el mes de RELOJ (octubre de 2026) como el 1: «noviembre de 2026» / «November 2026» para n = 2 (la pantalla ya no dice «en N meses» de cada deuda, dice la fecha)."""
    i = 9 + n - 1; y = 2026 + i // 12; m = MESES_CERO[lang][i % 12]
    return f'{m} de {y}' if lang == 'es' else f'{m} {y}'


CORTOS = {'es': ['ene.', 'feb.', 'mar.', 'abr.', 'may.', 'jun.', 'jul.', 'ago.', 'sept.', 'oct.', 'nov.', 'dic.'], 'en': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']}


def fecha_corta(lang, n):
    """v7.60.2 (p21 B) · la caja «Terminás» lleva la fecha CORTA («dic. 2026» / «Dec 2026»), calculada igual que fecha_cero (octubre de 2026 es el mes 1); la cajita «queda en cero» sigue con el mes largo."""
    i = 9 + n - 1; return f'{CORTOS[lang][i % 12]} {2026 + i // 12}'


def rx_cero(lang, nombre, n):
    """«{nombre} queda en cero en {mes de año}» / «{nombre} reaches zero in {Month year}»: la cajita final del paso 5 (v7.60.2; antes «… queda en cero en {n} meses ({mes de año}).»); dice cuándo termina una compra a cuotas. n = en cuántos meses, que se vuelve la fecha con fecha_cero."""
    return rf'{nombre} queda en cero en {fecha_cero(lang, n)}' if lang == 'es' else rf'{nombre} reaches zero in {fecha_cero(lang, n)}'


def rx_termina(lang, n):
    """«Terminás {mes de año} en {n} meses» / «You finish {Month year} in {n} months» (las dos cajitas de arriba del paso 5, v7.60.2): cuándo termina el plan. Con una sola deuda es también cuándo termina esa."""
    # 6bl.3 (v7.113): el «en N meses» cuenta meses de calendario hasta la fecha mostrada (N = n − 1, con n = el mes del plan que la fecha dice); la fecha no cambia
    c = n - 1
    return rf'Terminás {re.escape(fecha_corta(lang, n))} en {c} meses?' if lang == 'es' else rf'You finish {re.escape(fecha_corta(lang, n))} in {c} months?'


async def sin_frases_de_primero(o, P, et, lang, texto, nombre):
    o.sin_rx(f'{et} · {nombre} · no nombra una deuda «primero»', texto, RX_PRIMERO[lang], ci=False)
    o.sin_rx(f'{et} · {nombre} · no dice «empieza por»', texto, RX_EMPIEZA[lang])
    o.sin_rx(f'{et} · {nombre} · no dice que el pago pasa a otra', texto, RX_PASAN[lang])


async def recorrer_wiz(P, lang, desde_deudas=True):
    """Abre «Revisar mi plan paso a paso» en Deudas y avanza hasta el paso 5. Devuelve, por pantalla vista, (paso, texto, frase «Tu plan empieza por…» visible o None)."""
    if desde_deudas:
        await P.ir('debts')
        await P.pg.click('#planCard [data-action=wiz-open], #view .rc-acciones [data-action=wiz-open]'); await P.esperar(500)
    vistos = []
    for _ in range(9):
        st = await P.ev("()=>wiz?wiz.step:null")
        vistos.append((st, await P.texto('.wiz'), await P.ev(STARTS_JS)))
        if st == 5: break
        if await P.pg.locator('.wiz [data-action=wiz-choose]').count(): await P.pg.click('.wiz [data-action=wiz-choose]')
        else: await P.pg.click('.wiz [data-action=wiz-next]')
        await P.esperar(450)
    return vistos


async def hojas_sin_primero(P, o, et, lang):
    """Cambiar mi pago y ¿Y si…? (sus cuatro pestañas) con solo cuotas: ninguna frase nombra una deuda «primero», dice «empieza por» ni que el pago pasa a otra.
    «Esa plata va a Ropa» (¿Y si… me entra más?) NO se mira: el spec no dice si se queda; es una decisión del constructor que se lista en su cierre."""
    await abrir(P, "()=>shBudget()"); tx = [await P.hoja()]; await P.cerrar_hojas()
    for k, monto in (('extra', '30000'), ('extra', None), ('surprise', '60000'), ('surprise', None), ('raise', '10'), ('job', None)):
        await abrir(P, f"()=>shWhatIf('{k}')")
        if monto is not None:
            await P.pg.fill('#wAmt', monto); await P.esperar(350)
        tx.append(await P.hoja()); await P.cerrar_hojas()
    rot = ["Cambiar mi pago", "¿Y si…? extra 30000", "¿Y si…? extra", "¿Y si…? sorpresa 60000", "¿Y si…? sorpresa", "¿Y si…? aumento 10", "¿Y si…? sin ingreso"]
    for i, t_ in enumerate(tx):
        await sin_frases_de_primero(o, P, et, lang, t_, f'hoja {rot[i]}')
        anotar_frases(o, lang, 'hoja ' + rot[i], t_)


# ================================================================= D1 · solo compras a cuotas
@caso('d1-01', 'Decidido 8 oct · 1 · Deudas con SOLO compras a cuotas (Ropa ₡60,000/₡20,000 + Tele ₡100,000/₡50,000): se esconde «Primero {name}…» (#planOrder); con lo de más en 0 la línea es plan_budget_min_cuo «Pagás ₡70,000 al mes: justo lo necesario.» / «You pay ₡70,000 a month: just what is needed.»; con ₡100,000 queda «…₡30,000 más que tus pagos.»; Cambiar mi pago y ¿Y si…? tampoco nombran una deuda «primero»')
async def d1_01(E, o):
    for lang in ('es', 'en'):
        for W in (390, 320):
            et = f'{lang}/{W}'
            for presu in (70000, 100000):
                P = await E.nueva(estado(CUO2, budget=presu), lang=lang, W=W)
                await P.ir('debts')
                nombre = f'dos cuotas · pago {dinero(presu)}'
                # v7.61 (spec cierre de v7.60, punto 9): antes no había #planOrder con solo compras a cuotas; ahora dice solo cuándo terminás y la nota de las cuotas (sin «Primero…» ni «Lo de más va a»)
                o.eq(f'{et} · {nombre} · la línea de orden (#planOrder) dice solo cuándo terminás y la nota de las cuotas', await P.ev(ORDER_JS), linea_orden(CUO2, presu, lang))
                await sin_frases_de_primero(o, P, et, lang, await P.texto('#planCard'), nombre)
                esperada = MIN_CUO[lang].format(b=dinero(presu)) if presu == 70000 else MAS_CUO2[lang]
                o.eq(f'{et} · {nombre} · la línea «Pagás … al mes»', await linea_pago(P), esperada)
                o.no_tiene(f'{et} · {nombre} · lo de más en 0 ya no promete «terminar antes»', await linea_pago(P), 'Si algún mes podés pagar más' if lang == 'es' else 'If some month you can pay more')
                # lo que no se esconde: lo cierto sobre las cuotas, la lista de cuánto va a cada deuda y los dos botones
                o.tiene(f'{et} · {nombre} · se queda «{T9[lang][:30]}…»', await P.texto('#planCard'), T9[lang])
                o.eq(f'{et} · {nombre} · se quedan «Cambiar mi pago» y «¿Y si…?»', await P.ev("()=>['budget','whatif'].map(a=>!!document.querySelector('#planCard [data-action='+a+']'))"), [True, True])
                o.eq(f'{et} · {nombre} · se queda la lista de las dos cuotas', await P.ev("()=>document.querySelectorAll('#splitCard .wz-rows .wz-row').length"), 2)   # v7.64 · 6m.4 g: las filas del reparto están en su propia tarjeta
                o.eq(f'{et} · {nombre} · D4 · «¿Por qué este orden?» y los botones de orden siguen escondidos', await P.ev(VISIBLES_ORDEN_JS), 0)
                if W == 390 and presu == 70000:
                    await hojas_sin_primero(P, o, f'{et} · {nombre}', lang)
                    anotar_frases(o, lang, 'Deudas · Tu plan', await P.texto('#planCard'))
                o.eq(f'{et} · {nombre} · sin errores de consola', P.errs, [])
                await P.cerrar()
            # control: con una tarjeta y una cuota, todo queda como hoy (tampoco cambia la frase larga de plan_budget_min con lo de más en 0)
            if W == 390:
                for presu, larga in ((55000, True), (100000, False)):
                    P = await E.nueva(estado(TARJ_CUO, budget=presu), lang=lang, W=W)
                    await P.ir('debts')
                    nombre = f'control · tarjeta + cuota · pago {dinero(presu)}'
                    # v7.61 (spec cierre de v7.60, punto 9): antes «Primero Tarjeta, la única que cobra intereses.»; ahora «Lo de más va a Tarjeta.» (solo con lo de más) + cuándo terminás + la nota de las cuotas
                    o.eq(f'{et} · {nombre} · Tu plan dice a quién va lo de más, cuándo terminás y la nota de las cuotas', await P.ev(ORDER_JS), linea_orden(TARJ_CUO, presu, lang, va=None if larga else 'Tarjeta'))
                    await va_camino(P, o, f'{et} · {nombre}', None if larga else 'Tarjeta')   # v8 (spec 6v8.1 fila 31): «Lo de más va a» ahora se ve en la parada resaltada
                    if larga: o.eq(f'{et} · {nombre} · la línea es plan_budget_min de siempre', await linea_pago(P), MIN_LARGA[lang].format(b=dinero(presu)))
                    o.eq(f'{et} · {nombre} · con UNA sola deuda con intereses los dos órdenes dan el mismo plan: no salen «¿Por qué este orden?» ni los botones de orden', await P.ev(VISIBLES_ORDEN_JS), 0)
                    await P.cerrar()
                # v7.61 (spec cierre de v7.60, punto 9): control de que «Cuál va primero» SÍ sale cuando los dos órdenes dan un plan distinto (dos deudas con intereses y una cuota)
                P = await E.nueva(estado(TARJ2_CUO, budget=100000), lang=lang, W=W)
                await P.ir('debts')
                o.eq(f'{et} · control · dos con intereses + cuota · los dos órdenes dan un plan distinto: salen «¿Por qué este orden?» y los dos botones', await P.ev(VISIBLES_ORDEN_JS), 3)
                tx_ = await P.texto('#planCard'); o.si(f'{et} · control · dos con intereses + cuota · sale «Cuál va primero»', tiene_ci(tx_, 'Cuál va primero' if lang == 'es' else 'Which goes first'), tx_[:200])
                await P.cerrar()


@caso('d1-02', 'Decidido 8 oct · 1 (misma condición que cuoSolo: toda deuda CON SALDO es compra a cuotas) · una sola cuota, una tarjeta ya pagada + cuotas y el camino «avalancha» guardado: sin «Primero {name}…» y con lo de más en 0 la línea nueva; con «Faltan de anotar», un préstamo al 10 % o una tarjeta + cuotas todo queda como hoy')
async def d1_02(E, o):
    for lang in ('es', 'en'):
        W = 390
        et = f'{lang}/{W}'
        # (nombre, deudas, pago, camino guardado) -> con lo de más en 0 la línea nueva
        for nombre, ds, presu, metodo in (('una cuota', CUO1, 40000, 'snowball'), ('tarjeta pagada + dos cuotas', [PAGADA] + CUO2, 70000, 'snowball'),
                                          ('dos cuotas · avalancha guardado', CUO2, 70000, 'avalanche'), ('préstamo pagado + una cuota', [pres0(0, 10000)] + CUO1, 40000, 'snowball')):
            P = await E.nueva(estado(ds, budget=presu, method=metodo), lang=lang, W=W)
            await P.ir('debts')
            o.sin_rx(f'{et} · {nombre} · no nombra una deuda «primero»', await P.texto('#planCard'), RX_PRIMERO[lang], ci=False)
            # v7.61 (spec cierre de v7.60, punto 9): antes no había #planOrder con solo cuotas (y con una sola no se probaba: el spec no lo decía); ahora dice cuándo terminás y la nota de las cuotas, con una o con varias
            o.eq(f'{et} · {nombre} · la línea de orden (#planOrder) dice solo cuándo terminás y la nota de las cuotas', await P.ev(ORDER_JS), linea_orden(ds, presu, lang))
            o.eq(f'{et} · {nombre} · la línea «Pagás … al mes»', await linea_pago(P), MIN_CUO[lang].format(b=dinero(presu)))
            o.eq(f'{et} · {nombre} · D4 · «¿Por qué este orden?» y los botones de orden siguen escondidos', await P.ev(VISIBLES_ORDEN_JS), 0)
            # v7.61 (spec cierre de v7.60, punto 9): plan_one se fue: con una sola cuota #planOrder dice lo mismo que con varias (ya se prueba arriba)
            await P.cerrar()
        # con una cuota y plata de más, la línea de v7.59 (cierre A) no cambia
        P = await E.nueva(estado(CUO1, budget=100000), lang=lang, W=W)
        await P.ir('debts')
        o.eq(f'{et} · una cuota · pago ₡100,000 · la línea «Pagás … al mes»', await linea_pago(P), MAS_CUO1[lang])
        o.sin_rx(f'{et} · una cuota · pago ₡100,000 · no nombra una deuda «primero»', await P.texto('#planCard'), RX_PRIMERO[lang], ci=False)
        await P.cerrar()
        # controles (lo que queda como hoy): hay una deuda con saldo que no es compra a cuotas
        # v7.61 (spec cierre de v7.60, punto 9): antes «Primero {name}…» y los dos botones de orden; ahora «Lo de más va a {name}.» (solo con lo de más) + cuándo terminás + la nota de las cuotas, y con UNA sola deuda con intereses (Faltan de anotar, el préstamo, la tarjeta)
        # los dos órdenes dan el mismo plan: no salen los botones (el control de que sí salen cuando el plan es distinto está en d1-01: TARJ2_CUO)
        for nombre, ds, presu, va, larga in (
                ('Faltan de anotar + dos cuotas', [ONB] + CUO2, 100000, 'Faltan de anotar', False),
                ('Faltan de anotar + dos cuotas · pago justo', [ONB] + CUO2, 90400, None, True),
                ('préstamo al 10 % + dos cuotas', [PRES10] + CUO2, 80000, None, True),
                ('tarjeta + cuota', TARJ_CUO, 55000, None, True)):
            P = await E.nueva(estado(ds, budget=presu), lang=lang, W=W)
            await P.ir('debts')
            nom = 'control · ' + nombre
            o.eq(f'{et} · {nom} · Tu plan dice a quién va lo de más (si hay), cuándo terminás y la nota de las cuotas', await P.ev(ORDER_JS), linea_orden(ds, presu, lang, va=va, S=await P.ev("()=>JSON.parse(JSON.stringify(S))")))
            await va_camino(P, o, f'{et} · {nom}', va)   # v8 (spec 6v8.1 fila 31): «Lo de más va a» ahora se ve en la parada resaltada
            if larga: o.eq(f'{et} · {nom} · la línea es plan_budget_min de siempre', await linea_pago(P), MIN_LARGA[lang].format(b=dinero(presu)))
            o.eq(f'{et} · {nom} · con UNA sola deuda con intereses no salen los botones de orden', await P.ev("()=>[...document.querySelectorAll('#planCard [data-action=method]')].filter(b=>b.offsetParent!==null).length"), 0)
            await P.cerrar()
        # control: una sola tarjeta, pago justo
        P = await E.nueva(estado([TARJ], budget=15000), lang=lang, W=W)
        await P.ir('debts')
        o.eq(f'{et} · control · una tarjeta · pago justo · la línea es plan_budget_min de siempre', await linea_pago(P), MIN_LARGA[lang].format(b=dinero(15000)))
        await P.cerrar()


@caso('d1-03', 'Decidido 8 oct · 1 · Armá tu plan (pasos 1, 3 y 5; el 2 y el 4 se saltan) con SOLO compras a cuotas, con pago ₡100,000 y ₡70,000: ninguna pantalla dice «Tu plan empieza por {name}» ni «… Ahí los {min} que le pagabas pasan a {next}»; también después de «Cambiar» lo de más, de cambiar una deuda y de terminar el plan; con una tarjeta o «Faltan de anotar» + cuotas todo queda como hoy')
async def d1_03(E, o):
    for lang in ('es', 'en'):
        for W in (390, 320):
            et = f'{lang}/{W}'
            for presu in (100000, 70000):
                nombre = f'dos cuotas · pago {dinero(presu)}'
                P = await E.nueva(estado(CUO2, budget=presu), lang=lang, W=W)
                vistos = await recorrer_wiz(P, lang)
                o.eq(f'{et} · {nombre} · las pantallas que se ven (el 2 y el 4 se saltan)', [v[0] for v in vistos], [0, 1, 3, 5])
                for st, tx, starts in vistos:
                    await sin_frases_de_primero(o, P, et, lang, tx, f'{nombre} · paso {st}')
                    if W == 390 and presu == 100000: anotar_frases(o, lang, f'Armá tu plan · paso {st}', tx)
                o.eq(f'{et} · {nombre} · paso 5 · no hay «Tu plan empieza por…» (.wz-starts)', vistos[-1][2], None)
                paso5 = vistos[-1][1]
                # derivada: del paso 5 se esconde lo que dice que el pago pasa a otra («Ahí los {min}… pasan a {next}»), no cuándo termina la primera. El «…» del ejemplo del spec (l.1225) deja la primera mitad
                # fuera de lo escondido, cuotastest.py (l.243: «Zapatos queda en cero en 3 meses (diciembre de 2026).», solo compras a cuotas) la sigue pidiendo, y la regla 2 de CLAUDE.md es no borrar lo que funciona
                o.si(f'{et} · {nombre} · paso 5 · se queda cuándo termina la primera en caer («Tele queda en cero en noviembre de 2026», v7.60.2; antes «… en 2 meses (noviembre de 2026).»)', re.search(rx_cero(lang, 'Tele', 2), paso5) is not None, paso5[-300:])
                # (6l spec, puntos 6 y 7 del 8 oct, que NO entran en esta tanda, cambian el mes y el «unos»: se acepta con y sin ellos)
                o.si(f'{et} · {nombre} · paso 5 · se queda cuándo terminás todo («Terminás dic. 2026 en 3 meses», v7.60.2; antes «Terminás todo en 3 meses.»)', re.search(rx_termina(lang, 3), paso5) is not None, paso5[-300:])
                o.eq(f'{et} · {nombre} · paso 5 · se queda «Empezar mi plan»', await P.pg.locator('.wiz [data-action=wiz-finish]').count(), 1)
                if W == 390 and presu == 100000:
                    # «Cambiar» lo de más (el paso 5 se vuelve a dibujar)
                    if await P.pg.locator('.wiz [data-action=wiz-more5]').count():
                        await P.pg.click('.wiz [data-action=wiz-more5]'); await P.esperar(400)
                        await P.pg.keyboard.type('5000'); await P.pg.keyboard.press('Enter'); await P.esperar(600)
                        o.eq(f'{et} · {nombre} · «Cambiar» lo de más · sigue en el paso 5', await P.ev("()=>wiz.step"), 5)
                        await sin_frases_de_primero(o, P, et, lang, await P.texto('.wiz'), f'{nombre} · después de cambiar lo de más')
                        o.eq(f'{et} · {nombre} · después de cambiar lo de más · no hay .wz-starts', await P.ev(STARTS_JS), None)
                    else:
                        o.nota(f'd1-03: el paso 5 ya no tiene «Cambiar» lo de más (data-action=wiz-more5): no se probó que cambiarlo no devuelva las frases escondidas ({et})')
                    # cambiar una deuda desde el paso 5 (wiz-edit5) y volver
                    await P.pg.click('.wiz [data-action=wiz-edit5][data-id="c1"]'); await P.esperar(500)
                    await sin_frases_de_primero(o, P, et, lang, await P.texto('.wiz'), f'{nombre} · cambiando una deuda')
                    await P.pg.click('.wiz [data-action=wiz-add]'); await P.esperar(600)
                    o.eq(f'{et} · {nombre} · de vuelta del cambio de una deuda · paso 5', await P.ev("()=>wiz.step"), 5)
                    await sin_frases_de_primero(o, P, et, lang, await P.texto('.wiz'), f'{nombre} · de vuelta del cambio de una deuda')
                    o.eq(f'{et} · {nombre} · de vuelta del cambio · no hay .wz-starts', await P.ev(STARTS_JS), None)
                    # terminar el plan: Deudas sigue sin línea de orden
                    await P.pg.click('.wiz [data-action=wiz-finish]'); await P.esperar(1000)
                    sk = P.pg.locator('#tourSkip')
                    if await sk.count() and await sk.first.is_visible(): await sk.first.click(); await P.esperar(400)
                    await P.ir('debts')
                    # v7.61 (spec cierre de v7.60, punto 9): antes Deudas no tenía línea de orden; ahora #planOrder dice solo cuándo terminás y la nota de las cuotas
                    o.eq(f'{et} · {nombre} · plan terminado · Deudas con la línea de orden de solo cuándo terminás', await P.ev(ORDER_JS), linea_orden(CUO2, 100000, lang))
                    o.sin_rx(f'{et} · {nombre} · plan terminado · Deudas sin «Primero»', await P.texto('#planCard'), RX_PRIMERO[lang], ci=False)
                o.eq(f'{et} · {nombre} · sin errores de consola', P.errs, [])
                await P.cerrar()
            if W == 390:
                # controles: hay una deuda con saldo que no es compra a cuotas -> el paso 5 sigue como hoy
                # cierre de la tanda 2 (12 oct, H6a): «pasan a {next}» nombra la deuda a la que el motor le da esa plata. Con la tarjeta + Celular (sin plata de más) la tarjeta queda
                # en cero primero y después solo queda una compra a cuotas, que nunca recibe lo de más (P2 b): no hay «pasan a» (antes «pasan a Celular», falso). Con «Faltan de anotar»
                # y dos compras a cuotas, el motor le da lo de Tele a «Faltan de anotar» (regla 2 de v7.59), no a Ropa. pasa_a None = sin «pasan a», solo «{name} queda en cero en…»
                for nombre, ds, presu, nombre_primera, pasa_a in (('tarjeta + cuota', TARJ_CUO, 55000, 'Tarjeta', None), ('Faltan de anotar + dos cuotas', [ONB] + CUO2, 200000, 'Faltan de anotar', 'Faltan de anotar')):  # H6b (12 oct): el plan empieza por la que recibe lo de más según el motor, como dice Deudas (antes «Ropa»)
                    P = await E.nueva(estado(ds, budget=presu), lang=lang, W=W)
                    vistos = await recorrer_wiz(P, lang)
                    nom = 'control · ' + nombre
                    o.eq(f'{et} · {nom} · llega al paso 5', vistos[-1][0], 5)
                    o.eq(f'{et} · {nom} · paso 5 · sigue «Empezás por {nombre_primera}» (v7.60.2: la cajita; con «Faltan de anotar», su línea debajo)', vistos[-1][2], ('Empezás por ' if lang == 'es' else 'You start with ') + nombre_primera + ((' Lo que debés y todavía no anotaste' if lang == 'es' else " What you owe and haven't written down yet") if nombre_primera == 'Faltan de anotar' else ''))
                    if pasa_a: o.tiene(f'{et} · {nom} · paso 5 · «… pasan a {pasa_a}» (la del motor)', vistos[-1][1], ('pasan a ' if lang == 'es' else 'move to ') + pasa_a)
                    else:
                        o.sin_rx(f'{et} · {nom} · paso 5 · sin «pasan a» (ninguna recibe esa plata)', vistos[-1][1], RX_PASAN[lang])
                        o.tiene(f'{et} · {nom} · paso 5 · «{nombre_primera} queda en cero en…»', vistos[-1][1], nombre_primera + (' queda en cero en ' if lang == 'es' else ' reaches zero in '))
                    await P.cerrar()


@caso('d1-04', 'Decidido 8 oct · 1 · Armá tu plan con una sola cuota, con una tarjeta ya pagada + cuotas y de una persona nueva (nada guardado) con una y con dos compras a cuotas: el paso 5 no dice «Tu plan empieza por {name}» ni «pasan a {next}» (y el 2 no se pregunta)')
async def d1_04(E, o):
    for lang in ('es', 'en'):
        et = f'{lang}/390'
        for nombre, ds, presu, primera in (('una cuota', CUO1, 40000, ('Celular', 9)), ('tarjeta pagada + dos cuotas', [PAGADA] + CUO2, 70000, ('Tele', 2))):
            P = await E.nueva(estado(ds, budget=presu), lang=lang)
            vistos = await recorrer_wiz(P, lang)
            o.eq(f'{et} · {nombre} · llega al paso 5 sin pasar por el 2 ni el 4', [v[0] for v in vistos], [0, 1, 3, 5])
            for st, tx, starts in vistos:
                await sin_frases_de_primero(o, P, et, lang, tx, f'{nombre} · paso {st}')
                if nombre == 'una cuota': anotar_frases(o, lang, f'Armá tu plan con una sola cuota · paso {st}', tx)
            o.eq(f'{et} · {nombre} · paso 5 · no hay «Tu plan empieza por…» (.wz-starts)', vistos[-1][2], None)
            una = nombre.endswith('una cuota')   # v7.60.2 · con UNA sola deuda no sale «{name} queda en cero…» (lo dice «Terminás {mes} en N meses»); con varias, la cajita final
            o.si(f'{et} · {nombre} · paso 5 · se queda cuándo termina la primera en caer ({primera[0]} en {primera[1]} meses; derivada, ver d1-03; v7.60.2: ' + ('«Terminás {mes} en N meses»)' if una else '«{name} queda en cero en {mes}»)'), re.search(rx_termina(lang, primera[1]) if una else rx_cero(lang, *primera), vistos[-1][1]) is not None, vistos[-1][1][-300:])
            o.eq(f'{et} · {nombre} · sin errores de consola', P.errs, [])
            await P.cerrar()
        # una persona nueva: nada guardado, el plan sin hacer; anota una compra a cuotas (y después otra)
        for nombre, segunda, primera in (('persona nueva · una cuota', False, ('Ropa', 3)), ('persona nueva · dos cuotas', True, ('Tele', 2))):
            P = await E.nueva(estado([], planDone=False, payday=24, budget=0), lang=lang)
            await P.ir('debts')
            await P.pg.click('#view [data-action=wiz-open]'); await P.esperar(500)
            if await P.ev("()=>wiz&&wiz.step===0"): await P.pg.click('.wiz [data-action=wiz-next]'); await P.esperar(450)
            await P.pg.click('#wType [data-v=cuotas]'); await P.esperar(250)
            await P.pg.fill('#wName', 'Ropa')
            for id_, v in (('wMin', '20000'), ('wLeft', '3'), ('wDue', '5')): await teclear(P, '#' + id_, v)
            if segunda:
                await P.pg.click('.wiz [data-action=wiz-add]'); await P.esperar(500)
                await P.pg.fill('#wName', 'Tele')
                for id_, v in (('wMin', '50000'), ('wLeft', '2'), ('wDue', '20')): await teclear(P, '#' + id_, v)
            await P.pg.click('.wiz [data-action=wiz-next]'); await P.esperar(500)
            vistos = await recorrer_wiz(P, lang, desde_deudas=False)
            o.eq(f'{et} · {nombre} · las pantallas que se ven desde el paso 1 (el 2 y el 4 se saltan)', [v[0] for v in vistos], [3, 5])
            for st, tx, starts in vistos: await sin_frases_de_primero(o, P, et, lang, tx, f'{nombre} · paso {st}')
            o.eq(f'{et} · {nombre} · paso 5 · no hay «Tu plan empieza por…» (.wz-starts)', vistos[-1][2], None)
            una = nombre.endswith('una cuota')   # v7.60.2 · con UNA sola deuda no sale «{name} queda en cero…» (lo dice «Terminás {mes} en N meses»); con varias, la cajita final
            o.si(f'{et} · {nombre} · paso 5 · se queda cuándo termina la primera en caer ({primera[0]} en {primera[1]} meses; derivada, ver d1-03; v7.60.2: ' + ('«Terminás {mes} en N meses»)' if una else '«{name} queda en cero en {mes}»)'), re.search(rx_termina(lang, primera[1]) if una else rx_cero(lang, *primera), vistos[-1][1]) is not None, vistos[-1][1][-300:])
            o.eq(f'{et} · {nombre} · sin errores de consola', P.errs, [])
            await P.cerrar()


@caso('d1-05', 'Decidido 8 oct · 1 · la clave nueva plan_budget_min_cuo existe en español y en inglés con las frases exactas («Pagás <strong>{budget}</strong> al mes: justo lo necesario.» / «You pay <strong>{budget}</strong> a month: just what is needed.»), sin pedazos armados; plan_budget_min no cambia')
async def d1_05(E, o):
    P = await E.nueva(estado(CUO2, budget=70000))
    esperado = {'es': ['Pagás <strong>₡70,000</strong> al mes: justo lo necesario.', 'Pagás <strong>₡70,000</strong> al mes: justo lo necesario. Si algún mes podés pagar más, vas a terminar antes.'],
                'en': ['You pay <strong>₡70,000</strong> a month: just what is needed.', 'You pay <strong>₡70,000</strong> a month: just what is needed. If some month you can pay more, you will finish sooner.']}
    for lang in ('es', 'en'):
        r = await P.ev("(l)=>{const was=S.lang;S.lang=l;try{return [t('plan_budget_min_cuo',{budget:'₡70,000'}),t('plan_budget_min',{budget:'₡70,000'})]}finally{S.lang=was}}", lang)
        o.eq(f'{lang} · plan_budget_min_cuo (la clave existe: si falta, t() devuelve ⟨clave⟩)', r[0], esperado[lang][0])
        o.eq(f'{lang} · plan_budget_min no cambia', r[1], esperado[lang][1])
    o.eq('sin errores de consola', P.errs, [])
    await P.cerrar()


# el recorrido de Deudas (los 2 consejos de la pestaña): su segundo paso ilumina #planOrder y se llama «A cuál le toca primero» («Cuando una se termina, va a la siguiente»). Si la línea ya no está,
# ese paso tiene que irse con ella (la regla de construcción: «se abre cada pantalla y se lee cada frase»); si la línea sigue en el DOM pero escondida, el paso apuntaría a algo que no se ve.
TOUR_JS = "()=>{startTour('debts');return tourL.map(x=>({t:t(x.t),dos:x.t==='ct_debts2_t'||x.b==='ct_debts2_b',vis:!!x.el&&x.el.getClientRects().length>0&&x.el.getBoundingClientRect().height>0}))}"


@caso('d1-06', 'Decidido 8 oct · 1 (regla de construcción: se lee cada frase de cada pantalla, también el recorrido de Deudas) · con SOLO compras a cuotas el recorrido de Deudas no trae el paso «A cuál le toca primero» ni apunta a algo que no se ve; con una tarjeta o «Faltan de anotar» + cuotas el paso sigue')
async def d1_06(E, o):
    for lang in ('es', 'en'):
        et = f'{lang}/390'
        for nombre, ds, presu in (('dos cuotas', CUO2, 70000), ('dos cuotas · pago ₡100,000', CUO2, 100000), ('una cuota', CUO1, 40000)):
            P = await E.nueva(estado(ds, budget=presu), lang=lang)
            await P.ir('debts')
            pasos = await P.ev(TOUR_JS); await P.esperar(500)
            o.si(f'{et} · {nombre} · el recorrido tiene por lo menos un paso (el de «Tu plan»)', len(pasos) >= 1, pasos)
            o.eq(f'{et} · {nombre} · ningún paso ilumina algo que no se ve', [p_ for p_ in pasos if not p_['vis']], [])
            o.eq(f'{et} · {nombre} · ningún paso es «A cuál le toca primero» / «Cuando una se termina, va a la siguiente»', [p_ for p_ in pasos if p_['dos']], [])
            o.eq(f'{et} · {nombre} · sin errores de consola', P.errs, [])
            await P.cerrar()
        # controles: hay una deuda con saldo que no es compra a cuotas -> el paso sigue, y se ve
        # v7.63 (spec 8e, 14 A: con lo de más en ₡0 el paso no sale): la tarjeta + cuota va con ₡25,000 de más (antes ₡55,000, justo los pagos, que ya no lo trae)
        for nombre, ds, presu in (('tarjeta + cuota', TARJ_CUO, 80000), ('Faltan de anotar + dos cuotas', [ONB] + CUO2, 100000)):
            P = await E.nueva(estado(ds, budget=presu), lang=lang)
            await P.ir('debts')
            pasos = await P.ev(TOUR_JS); await P.esperar(500)
            o.eq(f'{et} · control · {nombre} · el paso «A cuál le toca primero» sigue, y se ve', [p_['vis'] for p_ in pasos if p_['dos']], [True])
            await P.cerrar()
        # 14 A: tarjeta + cuota con ₡0 de más (₡55,000, justo los pagos) -> sin «A cuál le toca primero».
        # v7.70.1 (spec 6s.1 y 6s.7): con ₡0 de más y dos deudas con pago pendiente, Deudas tiene 2 consejos («Tu plan» y el atajo de «Ya pagué»); antes, 1
        P = await E.nueva(estado(TARJ_CUO, budget=55000), lang=lang)
        await P.ir('debts')
        pasos = await P.ev(TOUR_JS); await P.esperar(500)
        o.eq(f'{et} · tarjeta + cuota con ₡0 de más · sin «A cuál le toca primero» (8e, 14 A)', [len(pasos), [p_ for p_ in pasos if p_['dos']]], [2, []])   # v7.70.1 · 6s.7: 2 (antes 1)
        await P.cerrar()


# ================================================================= D2 · préstamo al 0 % con compras a cuotas
@caso('d2-01', 'Decidido 8 oct · 2 (v7.61: «Primero {name}. Ninguna cobra intereses.» se fue, spec cierre de v7.60, punto 9) · Tu plan con un préstamo (o tarjeta) al 0 % y compras a cuotas dice «Lo de más va a {name}.» (si hay de más), cuándo terminás y la nota de las cuotas; ya no dice «Primero…», «Ninguna cobra intereses» ni «la más pequeña» / «the smallest»; con intereses de verdad o sin cuotas igual, sin el porqué')
async def d2_01(E, o):
    variantes = (('préstamo ₡500,000 + dos cuotas · lo de más', [pres0(500000, 25000)] + CUO2, 200000), ('préstamo ₡500,000 + dos cuotas · pago justo', [pres0(500000, 25000)] + CUO2, 95000),
                 ('préstamo chico + dos cuotas', [pres0(100000, 10000)] + CUO2, 200000), ('préstamo más grande que las cuotas', [pres0(900000, 30000)] + CUO2, 200000),
                 ('préstamo + una cuota', [pres0(100000, 10000)] + CUO1, 200000), ('tarjeta al 0 % + dos cuotas', [deuda('l0', 'Prestamo', 'card', 500000, 25000, 10, apr=0)] + CUO2, 200000))
    for lang in ('es', 'en'):
        for W in (390, 320):
            et = f'{lang}/{W}'
            for nombre, ds, presu in variantes:
                if W == 320 and ('chico' in nombre or 'tarjeta' in nombre): continue
                P = await E.nueva(estado(ds, budget=presu), lang=lang, W=W)
                await P.ir('debts')
                # v7.61 (spec cierre de v7.60, punto 9): antes «Primero Prestamo. Ninguna cobra intereses.»; ahora «Lo de más va a Prestamo.» (si hay de más) + cuándo terminás + la nota de las cuotas
                va_ = None if presu == 95000 else 'Prestamo'
                tx_ = await orden_v8(P, o, f'{et} · {nombre}', va_)   # v8 (spec 6v8.1 fila 31): textContent de #planOrder y la parada resaltada
                o.eq(f'{et} · {nombre} · la frase de Tu plan', tx_, linea_orden(ds, presu, lang, va=va_))
                o.sin_rx(f'{et} · {nombre} · ya no dice «Primero», «Ninguna cobra intereses» ni «la más pequeña» / «the smallest» en esa frase', tx_, r'\bPrimero\b|\bFirst\b|Ninguna cobra|None charge|m[aá]s peque|smallest')
                if W == 390:
                    # D1 no se pasa de largo: hay un préstamo con saldo, así que la frase larga sigue; con UNA sola deuda con intereses los dos órdenes dan el mismo plan y los botones de orden no salen
                    o.eq(f'{et} · {nombre} · con una sola deuda con intereses no salen los botones de orden', await P.ev("()=>[...document.querySelectorAll('#planCard [data-action=method]')].filter(b=>b.offsetParent!==null).length"), 0)
                    if presu == 95000: o.eq(f'{et} · {nombre} · la línea es plan_budget_min de siempre', await linea_pago(P), MIN_LARGA[lang].format(b=dinero(presu)))
                await P.cerrar()
            # el nombre es del usuario: va con esc() (regla 6)
            P = await E.nueva(estado([pres0(500000, 25000, name='<i>Préstamo</i> & Co')] + CUO2, budget=200000), lang=lang, W=W)
            await P.ir('debts')
            # v8 (spec 6v8.1 fila 31): textContent de #planOrder y la parada resaltada
            o.eq(f'{et} · el nombre se escapa (sin HTML)', [await orden_v8(P, o, f'{et} · el nombre se escapa', '<i>Préstamo</i> & Co'), await P.ev("()=>document.querySelectorAll('#planOrder i').length")],
                 [linea_orden([pres0(500000, 25000)] + CUO2, 200000, lang, va='<i>Préstamo</i> & Co'), 0])   # v7.61 (spec cierre de v7.60, punto 9): el nombre ahora sale en «Lo de más va a {name}.», con esc()
            await P.cerrar()
            if W != 390: continue
            # controles: no es «un préstamo al 0 % y compras a cuotas»
            P = await E.nueva(estado(TARJ_CUO, budget=100000), lang=lang)
            await P.ir('debts'); tx = await orden_v8(P, o, f'{et} · control · tarjeta al 36 % + cuota', 'Tarjeta')   # v8 (spec 6v8.1 fila 31): textContent de #planOrder y la parada resaltada
            # v7.61 (spec cierre de v7.60, punto 9): antes «Primero Tarjeta, la única que cobra intereses.»; ahora a quién va lo de más, cuándo terminás y la nota de las cuotas, sin el porqué
            o.eq(f'{et} · control · tarjeta al 36 % + cuota', tx, linea_orden(TARJ_CUO, 100000, lang, va='Tarjeta'))
            o.no_tiene(f'{et} · control · tarjeta al 36 % + cuota · no dice que ninguna cobra', tx, 'Ninguna cobra intereses' if lang == 'es' else 'None charge interest')
            await P.cerrar()
            P = await E.nueva(estado([PRES10] + CUO2, budget=200000), lang=lang)
            await P.ir('debts'); tx = await orden_v8(P, o, f'{et} · control · préstamo al 10 % + cuotas', 'Prestamo')   # v8 (spec 6v8.1 fila 31): textContent de #planOrder y la parada resaltada
            o.eq(f'{et} · control · préstamo al 10 % + cuotas', tx, linea_orden([PRES10] + CUO2, 200000, lang, va='Prestamo'))
            o.no_tiene(f'{et} · control · préstamo al 10 % + cuotas · no dice que ninguna cobra', tx, 'Ninguna cobra intereses' if lang == 'es' else 'None charge interest')
            await P.cerrar()
            P = await E.nueva(estado([pres0(100000, 10000), deuda('l2', 'Otro', 'loan', 50000, 5000, 12, apr=0)], budget=50000), lang=lang)
            await P.ir('debts'); tx = await orden_v8(P, o, f'{et} · control · dos préstamos al 0 % sin cuotas', 'Otro')   # v8 (spec 6v8.1 fila 31): textContent de #planOrder y la parada resaltada
            o.eq(f'{et} · control · dos préstamos al 0 % sin cuotas · a quién va lo de más (antes «Primero Otro, la más pequeña.»)', tx, linea_orden([pres0(100000, 10000), deuda('l2', 'Otro', 'loan', 50000, 5000, 12, apr=0)], 50000, lang, va='Otro', cuotas=False))
            o.no_tiene(f'{et} · control · dos préstamos al 0 % sin cuotas · sin la frase nueva', tx, 'Ninguna cobra intereses' if lang == 'es' else 'None charge interest')
            await P.cerrar()
            # control: con el préstamo al 0 % (no es solo cuotas) Armá tu plan sigue como hoy
            P = await E.nueva(estado([pres0(500000, 25000)] + CUO2, budget=200000), lang=lang)
            vistos = await recorrer_wiz(P, lang)
            o.eq(f'{et} · control · préstamo al 0 % + cuotas · Armá tu plan sigue con «Empezás por Prestamo» (v7.60.2)', vistos[-1][2], ('Empezás por ' if lang == 'es' else 'You start with ') + 'Prestamo')
            # cierre de la tanda 2 (12 oct, H6a): el motor le da lo de Tele al préstamo, no a Ropa (una compra a cuotas nunca recibe lo de más, P2 b); antes decía «pasan a Ropa»
            o.tiene(f'{et} · control · préstamo al 0 % + cuotas · paso 5 «pasan a Prestamo» (la del motor)', vistos[-1][1], ('pasan a ' if lang == 'es' else 'move to ') + 'Prestamo')
            await P.cerrar()


@caso('d2-02', 'Decidido 8 oct · 2 (v7.61: la clave se fue, spec cierre de v7.60, punto 9) · la clave plan_cuo_zero («Primero {name}. Ninguna cobra intereses.») ya no está en el diccionario, ni ella ni las otras 13 que solo usaba la tarjeta de Tu plan, en español y en inglés; las dos claves nuevas sí')
async def d2_02(E, o):
    P = await E.nueva(estado(CUO2, budget=70000))
    # v7.61 (spec cierre de v7.60, punto 9): antes se leía plan_cuo_zero con t(); ahora se comprueba que no existe (y las otras trece del punto 3 del cierre) y que existen plan_more_to y plan_end_about con sus textos
    QUITADAS = ['plan_one', 'plan_first_only', 'plan_aval', 'plan_aval_tie', 'plan_cuo_zero', 'plan_cuo_one', 'plan_snow_cuo', 'plan_snow', 'plan_snow_last', 'cmp_equal', 'cmp_equal_cuo', 'cmp_first', 'cmp_first_same', 'cmp_cuo_one']
    for lang in ('es', 'en'):
        hay = await P.ev("(l)=>%s.filter(k=>I18N[l][k]!==undefined)" % json.dumps(QUITADAS), lang)
        o.eq(f'{lang} · plan_cuo_zero y las otras 13 claves quitadas ya no están en el diccionario', hay, [])
        r = await P.ev("(l)=>{const was=S.lang;S.lang=l;try{return [t('plan_more_to',{name:'N'}),t('plan_end_about',{n:4})]}finally{S.lang=was}}", lang)
        o.eq(f'{lang} · plan_more_to y plan_end_about', r, ['Lo de más va a <strong>N</strong>.', 'Terminás todo en unos 4 meses.'] if lang == 'es' else ['What you add on top goes to <strong>N</strong>.', 'Everything is paid in about 4 months.'])
    o.eq('sin errores de consola', P.errs, [])
    await P.cerrar()


# ================================================================= ayudas de D3 y R3 (escribir en los campos)
async def cursor(P, sel):
    return await P.ev("(q)=>{const e=document.querySelector(q);return [e.selectionStart,e.selectionEnd]}", sel)


async def reponer(P, sel, v):
    """Como lo hace `wizFill` con `.value = …` (y la hoja al abrir): deja el campo con `v` SIN foco y sin eventos; después `enfocar` es un toque nuevo (focusin con ese valor)."""
    await P.ev("""([q,v])=>{const e=document.querySelector(q);e.blur();e.value=v}""", [sel, v])


async def todo_y_teclear(P, sel, texto):
    """Selecciona todo (como un triple toque) y teclea: la primera tecla reemplaza lo que había."""
    await P.ev("(q)=>{const e=document.querySelector(q);e.focus();e.select()}", sel)
    return await teclear_aqui(P, sel, texto)


async def borrar_punto(P, sel):
    """Cursor justo después del punto y Borrar (6l M, regla 6: «Borrar el punto borra los decimales»). Devuelve el valor que queda."""
    await P.ev("""(q)=>{const e=document.querySelector(q);e.focus();const n=e.value.indexOf('.')+1;e.setSelectionRange(n,n)}""", sel)
    await P.pg.keyboard.press('Backspace')
    return (await sosiego(P, sel))[0]


def fmt2(x):
    s = f'{x:,.2f}'
    return s.rstrip('0').rstrip('.') if '.' in s else s



# ================================================================= D3 · cero a la izquierda
LOAN_INS0 = deuda('p1', 'Carro', 'loan', 9200000, 250000, 10, apr=11.5, ins=0)
TARJ_T1 = deuda('t1', 'Tarjeta', 'card', 620000, 55500, 15, apr=36)


def est_cero(cur='₡', pagada=False, **k):
    """Una tarjeta y un préstamo sin póliza, el pago al mes justo (lo de más 0), lo básico 0 y ahorro 0: varios campos de monto traen «0». `pagada`: más una tarjeta ya pagada (saldo 0: su campo de saldo trae «0»)."""
    return estado([TARJ_T1, LOAN_INS0] + ([PAGADA] if pagada else []), budget=305500, essentials=0, fund={'balance': 0, 'monthly': 0}, cur=cur, **k)


async def abrir_cero(P, nombre):
    """Abre el campo que trae «0» y devuelve su selector."""
    if nombre == 'Ya pagué · póliza (pIns)': await abrir(P, "()=>{shPay('p1',140000);document.querySelectorAll('#sheet details').forEach(x=>x.open=true)}"); return '#pIns'
    if nombre == 'Deuda · póliza (dIns)': await abrir(P, "()=>shDebt('p1')"); return '#dIns'
    if nombre == 'Deuda · saldo de una deuda ya pagada (dBal)': await abrir(P, "()=>shDebt('t0')"); return '#dBal'
    if nombre == 'Cuánto pago al mes (bAmt)': await abrir(P, "()=>shBudget()"); return '#bAmt'
    if nombre == 'Ajustes · lo básico (sEss)': await abrir(P, "()=>shSetField('ess')"); return '#sEss'
    if nombre == 'Ajustes · ahorro al mes (sFund)': await abrir(P, "()=>shSetField('fund')"); return '#sFund'
    if nombre == 'Armá tu plan · lo de más, paso 2 (wBudget)':
        await P.ir('debts')
        await P.pg.click('#planCard [data-action=wiz-open], #view .rc-acciones [data-action=wiz-open]'); await P.esperar(500)
        await P.pg.click('.wiz [data-action=wiz-next]'); await P.esperar(450)     # 0 → 1
        await P.pg.click('.wiz [data-action=wiz-next]'); await P.esperar(450)     # 1 → 2 (con las deudas ya anotadas)
        return '#wBudget'
    raise ValueError(nombre)


async def comportamiento_cero(P, o, et, nombre, sel, completo=True):
    """Un campo de monto que dice exactamente «0» y se teclea un número: el 0 se va. Y lo que no debe cambiar (decimales después del cero, ceros de otros números)."""
    o.eq(f'{et} · {nombre} · el campo trae «0»', await valor(P, sel), '0')
    await enfocar(P, sel)
    v = await teclear_aqui(P, sel, '5000')
    o.eq(f'{et} · {nombre} · trae «0» y tecleás 5000 (cursor al final): tecla a tecla', '|'.join(v), '5|50|500|5,000')
    o.eq(f'{et} · {nombre} · 5000 · la app lee', await numero(P, sel[1:]), 5000)
    if not completo: return
    # el cursor al principio: el campo sigue diciendo exactamente «0», así que el 0 se va igual (derivado del spec: no dice nada de dónde está el cursor)
    await reponer(P, sel, '0'); await enfocar(P, sel, 0)
    v = await teclear_aqui(P, sel, '5')
    o.eq(f'{et} · {nombre} · «|0» y un 5: el 0 se va', [v[0], (await cursor(P, sel))[0]], ['5', 1])
    v += await teclear_aqui(P, sel, '000')
    o.eq(f'{et} · {nombre} · «|0» y 5000 tecla a tecla', '|'.join(v), '5|50|500|5,000')
    # primero escribir el 0 en un campo vacío y después el número (la persona teclea «05000»)
    v = await teclear(P, sel, '05000')
    o.eq(f'{et} · {nombre} · vacío, se teclea 0 y después 5000', '|'.join(v), '0|5|50|500|5,000')
    o.eq(f'{et} · {nombre} · 05000 · la app lee', await numero(P, sel[1:]), 5000)
    # derivado de «el 0 se va»: un 0 también es un número; «0» y otro 0 queda «0» (nunca «00»), y el siguiente número entra solo
    await reponer(P, sel, '0'); await enfocar(P, sel)
    v = await teclear_aqui(P, sel, '0')
    v += await teclear_aqui(P, sel, '5')
    o.eq(f'{et} · {nombre} · «0» y otro 0: queda «0», no «00»; y un 5 después: «5»', v, ['0', '5'])
    # controles: el 0 solo se va cuando el campo dice exactamente «0» y se teclea un número
    v = await teclear(P, sel, '0.5')
    o.eq(f'{et} · {nombre} · control · «0» y un punto: es decimal (0.5)', '|'.join(v), '0|0.|0.5')
    v = await teclear(P, sel, '0.05')
    o.eq(f'{et} · {nombre} · control · 0.05 tecla a tecla', '|'.join(v), '0|0.|0.0|0.05')
    o.eq(f'{et} · {nombre} · control · 0.05 · la app lee', await numero(P, sel[1:]), 0.05)
    await reponer(P, sel, '0'); await enfocar(P, sel)
    v = await teclear_aqui(P, sel, ',5')
    o.eq(f'{et} · {nombre} · control · «0» y una coma: es decimal (0.5)', [v[-1], await numero(P, sel[1:])], ['0.5', 0.5])
    v = await teclear(P, sel, '100')
    o.eq(f'{et} · {nombre} · control · 100 no pierde sus ceros', '|'.join(v), '1|10|100')
    await reponer(P, sel, '10'); await enfocar(P, sel)
    v = await teclear_aqui(P, sel, '5')
    o.eq(f'{et} · {nombre} · control · «10» y un 5: 105 (no es exactamente «0»)', v, ['105'])
    await reponer(P, sel, '0.5'); await enfocar(P, sel)
    v = await teclear_aqui(P, sel, '5')
    o.eq(f'{et} · {nombre} · control · «0.5» y un 5: 0.55', v, ['0.55'])


D3_COMBOS = (('es', 390, '₡'), ('en', 320, '$'))


@caso('d3-01', 'Decidido 8 oct · 3 · cero a la izquierda: la póliza de «Ya pagué» de un préstamo (pIns) trae «0» y se teclea 5000: queda «5,000» (no «05,000»), tecla a tecla, con el cursor al final o al principio y al teclear primero el 0; lo pegado no cambia (20 dígitos siguen siendo 20, V750-5); los decimales y los ceros de otros números no cambian')
async def d3_01(E, o):
    for lang, W, cur in D3_COMBOS:
        et = f'{lang}/{W}/{cur}'
        P = await E.nueva(est_cero(cur), lang=lang, W=W)
        sel = await abrir_cero(P, 'Ya pagué · póliza (pIns)')
        await comportamiento_cero(P, o, et, 'Ya pagué · póliza', sel)
        # lo pegado no cambia: un número de 20 dígitos (un IBAN pegado) sigue contando 20, también si empieza en 0 (V750-5)
        for pegado, digitos in (('01234567890123456789', '01234567890123456789'), ('CR05015202001026284066', '05015202001026284066')):
            await vaciar(P, sel)
            await P.pg.keyboard.insert_text(pegado); v, _ = await sosiego(P, sel, 80)
            o.eq(f'{et} · pegar «{pegado}» en el campo vacío: siguen los {len(digitos)} dígitos', re.sub(r'\D', '', v), digitos)
        if E.motor == 'chromium':
            try: await P.ctx.grant_permissions(['clipboard-read', 'clipboard-write'])
            except Exception: pass
            await P.ev("(v)=>navigator.clipboard.writeText(v)", '01234567890123456789')
            await vaciar(P, sel)
            await P.pg.keyboard.press('Control+V'); v, _ = await sosiego(P, sel, 80)
            o.eq(f'{et} · Ctrl+V de 01234567890123456789: siguen los 20 dígitos', re.sub(r'\D', '', v), '01234567890123456789')
            # v7.61 · punto 11 (Wilmer, 12 oct, cambia «Lo pegado no cambia» del 8 oct): sobre un campo que dice «0», un pegado de verdad (Ctrl+V, inputType insertFromPaste) lo reemplaza, igual que teclear
            for pegado, queda in (('5000', '5,000'), ('5', '5')):
                await P.ev("(v)=>navigator.clipboard.writeText(v)", pegado)
                await reponer(P, sel, '0'); await enfocar(P, sel)
                await P.pg.keyboard.press('Control+V'); v, _ = await sosiego(P, sel, 80)
                o.eq(f'{et} · «0» y Ctrl+V de {pegado}: lo pegado reemplaza el 0 (v7.61, punto 11)', v, queda)
        o.eq(f'{et} · sin errores de consola', P.errs, [])
        await P.cerrar()


@caso('d3-02', 'Decidido 8 oct · 3 · cero a la izquierda en los otros campos de monto que traen «0» (póliza de la deuda, «Cuánto pago al mes» con lo de más en 0, lo básico y el ahorro al mes de Ajustes, «Lo de más» del paso 2 de Armá tu plan): 5000 queda «5,000»')
async def d3_02(E, o):
    campos = ('Deuda · póliza (dIns)', 'Deuda · saldo de una deuda ya pagada (dBal)', 'Cuánto pago al mes (bAmt)', 'Ajustes · lo básico (sEss)', 'Ajustes · ahorro al mes (sFund)', 'Armá tu plan · lo de más, paso 2 (wBudget)')
    for lang, W, cur in D3_COMBOS:
        et = f'{lang}/{W}/{cur}'
        for nombre in campos:
            P = await E.nueva(est_cero(cur, pagada='dBal' in nombre), lang=lang, W=W)
            sel = await abrir_cero(P, nombre)
            await comportamiento_cero(P, o, et, nombre, sel, completo=False)
            o.eq(f'{et} · {nombre} · sin errores de consola', P.errs, [])
            await P.cerrar()


# ================================================================= R3 · regla 3 de M: céntimos de un dato
# (cur, saldo, cuota/pago mínimo, tasa): cada uno tiene céntimos y se ve con ellos en el campo
R3_DATOS = {'$': (4876.32, 150.75, 24, 300), '₡': (100000.75, 20000.25, 36, 30000)}


def r3_estado(cur):
    bal, mn, apr, presu = R3_DATOS[cur]
    return estado([deuda('t1', 'Tarjeta', 'card', bal, mn, 15, apr=apr)], budget=presu, cur=cur)


async def r3_editar_en_wiz(E, cur, lang='es', W=390):
    """Armá tu plan → paso 1 → tocar la deuda ya anotada: `wizFill` llena los campos con `.value = …` (defaultValue queda vacío)."""
    P = await E.nueva(r3_estado(cur), lang=lang, W=W)
    await P.ir('debts')
    await P.pg.click('#planCard [data-action=wiz-open], #view .rc-acciones [data-action=wiz-open]'); await P.esperar(500)
    await P.pg.click('.wiz [data-action=wiz-next]'); await P.esperar(450)
    await P.pg.click('.wiz [data-action=wiz-edit][data-i="0"]'); await P.esperar(500)
    return P


async def r3_editar_en_hoja(E, cur, lang='es', W=390):
    """La hoja de la deuda: el campo trae el saldo guardado (defaultValue con el punto)."""
    P = await E.nueva(r3_estado(cur), lang=lang, W=W)
    await abrir(P, "()=>shDebt('t1')")
    return P


async def r3_barrido(P, o, et, cur, donde):
    """Lo mismo en la hoja y en Armá tu plan: la regla es una sola. `sb` = el saldo con sus céntimos como se ve en el campo, `sm` = el pago mínimo."""
    bal, mn, _, _ = R3_DATOS[cur]
    sb, sm = fmt2(bal), fmt2(mn)
    ent = sb.split('.')[0]
    sel_b, sel_m = ('#wBal', '#wMin') if donde == 'Armá tu plan' else ('#dBal', '#dMin')
    o.eq(f'{et} · {donde} · el campo trae el saldo con sus céntimos', await valor(P, sel_b), sb)
    o.eq(f'{et} · {donde} · el campo del pago trae sus céntimos', await valor(P, sel_m), sm)
    # (1) tocás el campo, cursor al final, y tecleás un 5: un tercer número después del punto NO entra (no «{sb}5» como miles)
    await enfocar(P, sel_b)
    v = await teclear_aqui(P, sel_b, '5')
    o.eq(f'{et} · {donde} · «{sb}» y un 5 al final: no entra', v, [sb])
    o.eq(f'{et} · {donde} · «{sb}» y un 5 · la app lee', await numero(P, sel_b[1:]), bal)
    o.eq(f'{et} · {donde} · «{sb}» y un 5 · el cursor se queda al final', (await cursor(P, sel_b))[0], len(sb))
    v = await teclear_aqui(P, sel_b, '5')
    o.eq(f'{et} · {donde} · otro 5: tampoco entra', v, [sb])
    # (1b) el pago mínimo, que también trae céntimos
    await enfocar(P, sel_m)
    v = await teclear_aqui(P, sel_m, '5')
    o.eq(f'{et} · {donde} · «{sm}» (pago mínimo) y un 5: no entra', v, [sm])
    # (1c) borrar un decimal y escribir otro sí entra (son dos números como máximo); el tercero no
    await reponer(P, sel_b, sb); await enfocar(P, sel_b)
    await P.pg.keyboard.press('Backspace'); await sosiego(P, sel_b)
    v = [await valor(P, sel_b)] + await teclear_aqui(P, sel_b, '12')
    o.eq(f'{et} · {donde} · Borrar un decimal, escribir 1 y 2: «{sb[:-1]}», «{sb[:-1]}1», y el 2 no entra', v, [sb[:-1], sb[:-1] + '1', sb[:-1] + '1'])
    # (1d) cada toque mira el campo de nuevo (focusin): se salió con céntimos a medio editar, el campo pasa a no tenerlos (como cuando otra deuda llena el formulario) y se vuelve a tocar: «.505» son miles
    await reponer(P, sel_b, ent); await enfocar(P, sel_b)
    v = await teclear_aqui(P, sel_b, '.505')
    o.eq(f'{et} · {donde} · el toque anterior tenía céntimos, ahora «{ent}» (sin céntimos) y «.505»: miles', v[-1], ent + ',505')
    # (1e) y al revés: el toque anterior no tenía céntimos; ahora el campo trae «{sb}» y el 5 al final no entra
    await reponer(P, sel_b, sb); await enfocar(P, sel_b)
    v = await teclear_aqui(P, sel_b, '5')
    o.eq(f'{et} · {donde} · el toque anterior no tenía céntimos, ahora «{sb}» y un 5: no entra', v, [sb])
    # (2) seleccionar todo y teclear «1,500»: es otro número escrito de nuevo; el 500 vuelve a ser miles (P8 b): «1,500», no «1.50»
    await reponer(P, sel_b, sb)
    v = await todo_y_teclear(P, sel_b, '1,500')
    o.eq(f'{et} · {donde} · seleccionar todo y teclear «1,500»', '|'.join(v), '1|1.|1.5|1.50|1,500')
    o.eq(f'{et} · {donde} · «1,500» · la app lee', await numero(P, sel_b[1:]), 1500)
    # (2b) y 1500.505: la regla 4 de M (1,500,505)
    await reponer(P, sel_b, sb)
    v = await todo_y_teclear(P, sel_b, '1500.505')
    o.eq(f'{et} · {donde} · seleccionar todo y teclear «1500.505»', '|'.join(v), '1|15|150|1,500|1,500.|1,500.5|1,500.50|1,500,505')
    # (3) borrar el punto (los decimales se van) y teclear «.505»: P8 b vuelve y los tres números son miles
    await reponer(P, sel_b, sb)
    o.eq(f'{et} · {donde} · Borrar el punto borra los decimales', await borrar_punto(P, sel_b), ent)
    v = await teclear_aqui(P, sel_b, '.505')
    o.eq(f'{et} · {donde} · después de borrar el punto, «.505»', '|'.join(v), '|'.join([ent + '.', ent + '.5', ent + '.50', ent + ',505']))
    o.eq(f'{et} · {donde} · «{ent},505» · la app lee', await numero(P, sel_b[1:]), int(ent.replace(',', '') + '505'))
    # (4) control: un saldo SIN céntimos (se ve «{ent}»): ya no hay céntimos que cuidar, el tercer número después del punto son miles
    await reponer(P, sel_b, ent); await enfocar(P, sel_b)
    v = await teclear_aqui(P, sel_b, '.50')
    o.eq(f'{et} · {donde} · control · «{ent}» (sin céntimos) y «.50»: decimal', v, [ent + '.', ent + '.5', ent + '.50'])
    await reponer(P, sel_b, ent); await enfocar(P, sel_b)
    v = await teclear_aqui(P, sel_b, '.505')
    o.eq(f'{et} · {donde} · control · «{ent}» (sin céntimos) y «.505»: miles', v[-1], ent + ',505')
    # (5) control: abrir y guardar sin tocar no cambia nada (regla 8 de M)
    await reponer(P, sel_b, sb); await reponer(P, sel_m, sm)
    return


@caso('r3-01', 'Reglas de M · 3 (corregida) · Armá tu plan, cambiar la deuda ya anotada (wizFill llena con .value) con saldo $4,876.32 y pago mínimo $150.75: teclear un 5 al final NO da «4,876,325»; seleccionar todo y teclear «1,500» da «1,500»; borrar el punto y teclear «.505» da «…,505»; sin céntimos el tercer número son miles')
async def r3_01(E, o):
    for lang, W in (('es', 390), ('en', 320)):
        et = f'{lang}/{W}/$'
        P = await r3_editar_en_wiz(E, '$', lang, W)
        await r3_barrido(P, o, et, '$', 'Armá tu plan')
        # abrir y guardar sin tocar no cambia el saldo ni el pago
        await P.pg.click('.wiz [data-action=wiz-add]'); await P.esperar(500)
        o.eq(f'{et} · Armá tu plan · Guardar cambios sin tocar deja el saldo y el pago', await P.ev("()=>{const d=wiz.debts[0];return [d.balance,d.min]}"), [4876.32, 150.75])
        o.eq(f'{et} · sin errores de consola', P.errs, [])
        await P.cerrar()


@caso('r3-02', 'Reglas de M · 3 (corregida) · lo mismo en colones: saldo ₡100,000.75 y pago mínimo ₡20,000.25 en Armá tu plan: un 5 al final no da «100,000,755»')
async def r3_02(E, o):
    for lang, W in (('en', 390), ('es', 320)):
        et = f'{lang}/{W}/₡'
        P = await r3_editar_en_wiz(E, '₡', lang, W)
        await r3_barrido(P, o, et, '₡', 'Armá tu plan')
        await P.pg.click('.wiz [data-action=wiz-add]'); await P.esperar(500)
        o.eq(f'{et} · Armá tu plan · Guardar cambios sin tocar deja el saldo y el pago', await P.ev("()=>{const d=wiz.debts[0];return [d.balance,d.min]}"), [100000.75, 20000.25])
        o.eq(f'{et} · sin errores de consola', P.errs, [])
        await P.cerrar()


@caso('r3-03', 'Reglas de M · 3 (corregida) · la hoja de la deuda con saldo $4,876.32 y pago mínimo $150.75: el 5 al final no entra; seleccionar todo y teclear «1,500» da «1,500» (no «1.50»); borrar el punto y teclear «.505» da «4,876,505»; seleccionar todo y teclear «1500.505» da «1,500,505»')
async def r3_03(E, o):
    for lang, W in (('es', 390), ('en', 320)):
        et = f'{lang}/{W}/$'
        P = await r3_editar_en_hoja(E, '$', lang, W)
        await r3_barrido(P, o, et, '$', 'hoja de la deuda')
        o.eq(f'{et} · sin errores de consola', P.errs, [])
        await P.cerrar()


@caso('r3-04', 'Reglas de M · 3 (corregida) · la hoja de la deuda en colones con saldo ₡100,000.75 y pago mínimo ₡20,000.25: lo mismo')
async def r3_04(E, o):
    for lang, W in (('en', 390), ('es', 320)):
        et = f'{lang}/{W}/₡'
        P = await r3_editar_en_hoja(E, '₡', lang, W)
        await r3_barrido(P, o, et, '₡', 'hoja de la deuda')
        o.eq(f'{et} · sin errores de consola', P.errs, [])
        await P.cerrar()


@caso('r3-05', 'Reglas de M · 3 (corregida, derivada de «cuando lo tocás (focusin)») · un campo con céntimos que la persona escribió a mano y vuelve a tocar: «1,500.50» y un 5 no entra (no «1,500,505»); sin céntimos, «.505» sigue siendo miles; en Armá tu plan (deuda nueva) y en la hoja de una deuda nueva')
async def r3_05(E, o):
    for lang, W, cur in (('es', 390, '$'), ('en', 320, '₡')):
        et = f'{lang}/{W}/{cur}'
        # (a) Armá tu plan de una persona nueva: el campo está vacío al abrirse (defaultValue vacío) y la persona escribe 1500.50
        P = await E.nueva(estado([], planDone=False, payday=24, budget=0, cur=cur), lang=lang, W=W)
        await P.ir('debts')
        await P.pg.click('#view [data-action=wiz-open]'); await P.esperar(500)
        if await P.ev("()=>wiz&&wiz.step===0"): await P.pg.click('.wiz [data-action=wiz-next]'); await P.esperar(450)
        await teclear(P, '#wBal', '1500.50')
        await P.pg.click('#wName'); await P.esperar(150)                                 # sale del campo
        await enfocar(P, '#wBal')                                                         # lo vuelve a tocar: ya tiene céntimos
        v = await teclear_aqui(P, '#wBal', '5')
        o.eq(f'{et} · Armá tu plan · volver a tocar «1,500.50» y teclear un 5: no entra', v, ['1,500.50'])
        await teclear(P, '#wBal', '1500')                                                 # control: sin céntimos
        await P.pg.click('#wName'); await P.esperar(150)
        await enfocar(P, '#wBal')
        v = await teclear_aqui(P, '#wBal', '.505')
        o.eq(f'{et} · Armá tu plan · control · «1,500» sin céntimos y «.505»: miles', v[-1], '1,500,505')
        await P.cerrar()
        # (b) la hoja de una deuda nueva
        P = await E.nueva(estado([TARJ_T1], cur=cur), lang=lang, W=W)
        await abrir(P, "()=>shDebt('')")
        await teclear(P, '#dBal', '1500.50')
        await P.pg.click('#dName'); await P.esperar(150)
        await enfocar(P, '#dBal')
        v = await teclear_aqui(P, '#dBal', '5')
        o.eq(f'{et} · hoja de deuda nueva · volver a tocar «1,500.50» y teclear un 5: no entra', v, ['1,500.50'])
        o.eq(f'{et} · sin errores de consola', P.errs, [])
        await P.cerrar()


# ================================================================= T1 y T2 (extras: están en el alcance de la tarea, aunque no en «D1, D2, D3 y R3»)
def _ruta_test_v760():
    for r in (os.environ.get('V760TEST'), os.path.join(AQUI, 'v760test.py'), os.path.join(AQUI, 'base', 'pruebas', 'v760test.py')):
        if r and os.path.exists(r): return r
    return None


def _m02(copia):
    """Corre v760test.py m-02 (solo Chromium) contra `copia` y devuelve (salida, línea de resultado)."""
    ruta = _ruta_test_v760()
    env = dict(os.environ, SOLO='m-02', MOTORES='chromium')
    r = subprocess.run([sys.executable, ruta, copia], capture_output=True, text=True, env=env, timeout=900)
    sal = (r.stdout or '') + (r.stderr or '')
    linea = next((l for l in sal.splitlines() if re.match(r'\s*(PASA|FALLA|EXCEPCION)\b', l)), '')
    return sal, linea


# lo que cuenta como «lo dice»: una línea de la salida que nombra el presupuesto y dice que se omite / salta / no está (no basta que lo diga el título del caso)
RX_DICE_1 = re.compile(r'omit|salt|skip|no existe|no hay|no est[aá]|sin presupuesto|ausente|falta', re.I)


@caso('t1-01', 'T1 · v760test.py m-02 no se cae con FileNotFoundError cuando app/presupuesto.html no existe (la rama beta-prueba lo quitó): lo salta y lo dice. Corre v760test.py m-02 (solo Chromium) contra una copia de la app sin presupuesto.html')
async def t1_01(E, o):
    ruta = _ruta_test_v760()
    o.si('existe v760test.py (junto a este archivo, en base/pruebas o V760TEST=ruta)', ruta is not None)
    if not ruta: return
    tmp = tempfile.mkdtemp(prefix='v760b-sinpres-')
    try:
        copia = os.path.join(tmp, 'app'); shutil.copytree(CARPETA, copia)
        if os.path.exists(os.path.join(copia, 'presupuesto.html')): os.remove(os.path.join(copia, 'presupuesto.html'))
        o.si('la copia no tiene presupuesto.html', not os.path.exists(os.path.join(copia, 'presupuesto.html')))
        sal, linea = await asyncio.get_event_loop().run_in_executor(None, lambda: _m02(copia))
        o.si('m-02 corrió y dio una línea de resultado', bool(linea), sal[-400:])
        o.no_tiene('m-02 no se cae con EXCEPCION', sal, 'EXCEPCION')
        o.no_tiene('m-02 no se cae con FileNotFoundError', sal, 'FileNotFoundError')
        o.si('m-02 PASA sin presupuesto.html', linea.strip().startswith('PASA'), linea[:200])
        o.si('lo dice: una línea con «presupuesto» y «omitido», «salta», «no está»…', any('presupuesto' in l.lower() and RX_DICE_1.search(l) for l in sal.splitlines() if l != linea), sal[-400:])
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@caso('t1-02', 'T1 (control, derivado de «que lo salte»: solo cuando no existe) · con app/presupuesto.html presente pero CAMBIADO, v760test.py m-02 sigue fallando por «app/presupuesto.html no cambia»; saltar la revisión siempre, o quitarla, la deja sin dientes')
async def t1_02(E, o):
    ruta = _ruta_test_v760()
    o.si('existe v760test.py (junto a este archivo, en base/pruebas o V760TEST=ruta)', ruta is not None)
    if not ruta: return
    if not os.path.exists(os.path.join(CARPETA, 'presupuesto.html')):
        o.nota('t1-02 omitido: la app probada no tiene presupuesto.html'); return
    tmp = tempfile.mkdtemp(prefix='v760b-prescamb-')
    try:
        copia = os.path.join(tmp, 'app'); shutil.copytree(CARPETA, copia)
        with open(os.path.join(copia, 'presupuesto.html'), 'ab') as f: f.write(b'\n<!-- cambiado a mano -->\n')
        sal, linea = await asyncio.get_event_loop().run_in_executor(None, lambda: _m02(copia))
        o.no_tiene('m-02 no se cae con EXCEPCION', sal, 'EXCEPCION')
        o.si('m-02 FALLA con el presupuesto cambiado', linea.strip().startswith('FALLA'), linea[:200])
        o.tiene('y dice por qué: «app/presupuesto.html no cambia»', sal, 'app/presupuesto.html no cambia')
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _carpeta_md():
    for d in (os.environ.get('MD_DIR'), AQUI, os.path.join(AQUI, 'base', 'pruebas')):
        if d and os.path.exists(os.path.join(d, 'v760-LEEME.md')): return d
    return None


@caso('t2-01', 'T2 · pruebas/v760-LEEME.md y v760-CRITICA.md: una nota fechada (8 oct) dice que P8 b cambió a todas las monedas (9f72bc7) y lo que decían antes sigue ahí (no se borra)')
async def t2_01(E, o):
    d = _carpeta_md()
    o.si('existen v760-LEEME.md y v760-CRITICA.md', d is not None)
    if not d: return
    originales = {'v760-LEEME.md': ['**P8 b solo en colones.**', 'Lo dice la tarea, no el spec'], 'v760-CRITICA.md': ['Dólares: lo dice la tarea, no el spec', 'en dólares `1,50`+`0` sigue en 1.5']}
    for nombre, frases in originales.items():
        tx = open(os.path.join(d, nombre), encoding='utf8').read()
        for f in frases: o.tiene(f'{nombre} · lo que decía sigue ahí', tx, f)
        parrafos = re.split(r'\n\s*\n', tx)
        o.si(f'{nombre} · hay una nota (un mismo párrafo) con la fecha «8 oct», «todas las monedas» y el commit «9f72bc7»',
             any(re.search(r'8 oct|8 de octubre', q_) and 'todas las monedas' in q_ and '9f72bc7' in q_ for q_ in (re.sub(r'\s+', ' ', p_) for p_ in parrafos)))


@caso('t3-01', 'Tarea · el caché es homecoming-v7.112 (spec 6bj; antes v7.110, spec 6bi; antes v7.109, spec 6bh; antes v7.107, spec 6be; antes v7.104, spec 6bd; antes v7.103, spec 6bc; antes v7.102, spec 6bb; antes v7.101, spec 6ba; antes v7.100, spec 6az; antes v7.99, spec 6aw–6ay, y v7.98, spec 6av; antes v7.97, spec 6an.5; antes v7.96, spec 6as; antes v7.95, spec 6an; antes v7.94, spec 6al; antes v7.93, spec 6ak; antes v7.91, spec 6ai; antes v7.90, spec 6ah; antes v7.89, spec 6ac; antes v7.88, spec 6ag; v7.87, spec 6ad; v7.86, spec 6af; v7.85, spec 6ab.2; antes v7.84, spec 6aa; antes v7.83.1, spec 6z.3; antes v7.83, spec 6z; v7.82.1, spec 6y; antes v7.82 y v7.81.1, spec 6x; antes v7.81, spec 6v; antes v7.80.2, v7.80.1 y v7.80)')
async def t3_01(E, o):
    sw = open(os.path.join(CARPETA, 'sw.js'), encoding='utf8').read()
    appv = re.search(r"const APP_V='([^']+)'", open(os.path.join(CARPETA, 'index.html'), encoding='utf8').read()).group(1)
    o.eq('app/sw.js · CACHE', re.findall(r"const CACHE='([^']+)'", sw), ['homecoming-v' + appv])   # regla 3: APP_V y la caché coinciden; los nombres v7.N y v8.N son válidos
    from cache_hoy import CACHE_HOY
    o.eq('app/sw.js · CACHE es el nombre fijo de cache_hoy.py', re.findall(r"const CACHE='([^']+)'", sw), [CACHE_HOY])


@caso('t3-02', 'Regla 5 de CLAUDE.md · nada de expresiones regulares con lookbehind «(?<» en app/index.html (rompen Safari viejo) · control: pasa con la base')
async def t3_02(E, o):
    o.eq('app/index.html · cuántas veces aparece «(?<»', FUENTE_HTML.count('(?<'), 0)


# ================================================================= corredor
SOLO_CHROMIUM = {'t1-01', 't1-02', 't2-01', 't3-01', 't3-02'}   # leen archivos y lanzan v760test.py: no dependen del motor


async def principal():
    solo = [x.strip() for x in os.environ.get('SOLO', '').split(',') if x.strip()]
    motores = [m for m in os.environ.get('MOTORES', 'chromium,webkit').split(',') if m]
    sel = [c for c in CASOS if not solo or any(s in c[0] or s in c[1] for s in solo)]
    if os.environ.get('LISTAR'):
        for id_, nombre, _ in sel: print(id_ + ' · ' + nombre)
        return 0
    res = []; t0 = time.time()
    async with async_playwright() as p:
        nav = {}
        if 'chromium' in motores: nav['chromium'] = await p.chromium.launch(executable_path=CHROME)
        if 'webkit' in motores: nav['webkit'] = await p.webkit.launch()
        E = Entorno(nav)
        for motor in nav:
            for id_, nombre, fn in sel:
                if motor != 'chromium' and id_ in SOLO_CHROMIUM: continue
                E.motor = motor; o = Obs(); t1 = time.time(); caida = None
                try: await fn(E, o)
                except Exception as ex:
                    caida = type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0][:300]
                    tr = [l.strip() for l in traceback.format_exc().splitlines() if 'v760b' in l][-2:]
                    caida += ' @ ' + ' | '.join(tr)
                    if os.environ.get('DEBUG'): traceback.print_exc()
                await E.cerrar_todo()
                est = 'EXCEPCION' if caida else ('FALLA' if o.mal else 'PASA')
                res.append((motor, id_, est, o, caida))
                print(f'{est:9} [{motor}] {id_} · {nombre[:150]}  ({o.n} comprobaciones, {time.time()-t1:.0f}s)')
                tope = int(os.environ.get('MAX', '6'))
                for m in o.mal[:tope]: print('            - ' + m)
                if len(o.mal) > tope: print(f'            … y {len(o.mal)-tope} más (MAX=100 las muestra todas)')
                if caida: print('            ! ' + caida)
                for nt in o.notas: print('            · PARA EL CIERRE (no falla): ' + nt)
                sys.stdout.flush()
        for b in nav.values(): await b.close()
    por = {}
    for m, i, e, o, c in res: por[e] = por.get(e, 0) + 1
    print(f'\nRESUMEN: {por} en {time.time()-t0:.0f}s · app: {CARPETA}')
    return 1 if (por.get('FALLA') or por.get('EXCEPCION')) else 0


if __name__ == '__main__':
    rc = asyncio.run(principal())
    assert rc == 0, 'v760b: hay casos que fallan (ver arriba)'
