# v760test.py · v7.60 «M + cierre de v7.59» (spec 6l M y 6l S P8 b; «Decidido en el cierre de v7.59» A, C y .btn; 6l U «Orden de construcción», fila v7.60)
# Escrita desde el spec por quien NO construye (regla 12). Cada caso nombra el punto del spec que prueba y compara VALORES: un caso cuyo
# comportamiento nuevo no existe todavía falla porque lee otro valor (o ninguno), no porque se caiga.
#
# Uso:  CHROME=/ruta/chromium python v760test.py [carpeta-de-la-app]      (sin argumento: ../app si existe; si no, base/app junto a este archivo)
#       SOLO=m-03 python v760test.py        (los casos cuyo id o nombre contiene el texto; coma para varios)
#       MOTORES=chromium,webkit  (por defecto los dos; los casos de pantalla corren en ambos, los de cuenta solo en chromium)
#       LISTAR=1  lista los casos.   MAX=100  muestra todas las diferencias de cada caso (por defecto 6).
# Reloj fijo: sábado 3 de octubre de 2026, 10:00 (-06:00). Puertos al azar entre 20000 y 60000.
# Revisión crítica (8 oct, CRITICA.md): +m-12 (el campo conserva la coma cuando la app lo redibuja; en WebKit, salir del aguinaldo no dispara `change` si `input` reescribió el value),
# +a-03b (Armá tu plan de una persona nueva), controles de “Faltan de anotar” y de una tarjeta ya pagada en a-01..a-03, el “Cambiar” real del paso 5 (la rama anterior era vacía),
# Borrar justo después de una coma, pegados con invisibles y con Ctrl+V de verdad, esperas que se asientan (`sosiego`) en vez de 40/60 ms fijos, y la app lista antes de abrir cada página.
# Sale con código 1 si algún caso FALLA o se CAE (EXCEPCION = un defecto de la prueba, no de la app). Cada caso falla con la base (v7.59) por un valor
# nuevo; los CONTROLES (lo que no debe cambiar: tasas, tarjeta + cuota, datos con céntimos…) van dentro del mismo caso, para que el caso pueda fallar
# por pasarse de largo, y cada uno trae su mutación en LEEME.md.
import asyncio, functools, hashlib, json, os, random, re, socket, sys, tempfile, threading, time, traceback
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mesesref import linea_plan
from _pant781 import toca_afuera  # v7.81 · spec 6v.2 d: una pantalla completa no tiene afuera; se cierra con «‹ Atrás»
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright
V8_ENTRAR = "(async()=>{const q=s=>document.querySelector(s),s=q('#view>section.th');if(!s){q('[data-action=onb-finish]').click();return}const g=s.querySelector('[data-action=th-sig]'),f=c=>new Promise(r=>{const k=()=>c()?r():requestAnimationFrame(k);k()});g.click();g.click();await f(()=>__v8Th().prog>=1);s.querySelector('[data-action=onb-finish]').click();await f(()=>!__v8Th().saliendo&&!q('#view>section.onb-reveal'))})()"  # v8 · spec 6v8.1 fila 29: «Tus horas» en dos páginas; «Siguiente» dos veces (deja la cifra y pasa), «Entrar» y la salida hasta Hoy; sin la v8, el clic de antes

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


# ---------------------------------------------------------------- estado a mano (forma de v759test.py)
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


def limpio(t):
    return re.sub(r'\s+', ' ', (t or '').replace(' ', ' ').replace(' ', ' ')).strip()


# ---------------------------------------------------------------- páginas
LISTA_JS = "()=>{try{return typeof S!=='undefined'&&!!S&&typeof render==='function'&&typeof num==='function'}catch(e){return false}}"


async def lista(pg):
    """La app (5 MB) ya arrancó: `S`, `render` y `num` existen. Antes: 900 ms fijos, que con la máquina cargada podían no alcanzar (la prueba se caía con ReferenceError, no por la app)."""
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
            if await s.ev("()=>askOpen()"):   # v7.90 (6ah B3): al volver, la hoja de abajo trae lo escrito y pregunta «¿Salir sin guardar?»: se sale
                await s.pg.click('#confirmYes'); await s.esperar(450); continue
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



# ---------------------------------------------------------------- ayudas para escribir en los campos
def grupo(x):
    """Cómo se ve un número en un campo de monto (spec 6l M): coma de miles, sin símbolo, decimales solo si los hay (hasta 2), nunca «.00»."""
    if x is None: return ''
    s = f'{abs(x):,.2f}'
    if '.' in s: s = s.rstrip('0').rstrip('.')
    return ('-' if x < 0 else '') + s


async def valor(P, sel):
    return await P.ev("(q)=>{const e=document.querySelector(q);return e?e.value:null}", sel)


async def modo(P, sel):
    return await P.ev("(q)=>{const e=document.querySelector(q);return e?e.inputMode:null}", sel)


async def numero(P, id_):
    """El número que lee la app del campo (num(): quita las comas de miles y deja el decimal; spec 6l U2 «El valor del campo se lee con num()»)."""
    return await P.ev("(i)=>document.getElementById(i)?num(i):null", id_)


async def editado(P, id_):
    return await P.ev("(i)=>document.getElementById(i)?edited(i):null", id_)


async def enfocar(P, sel, pos=None):
    """Foco en el campo; sin `pos`, con el cursor al final; con `pos`, el cursor ahí."""
    await P.ev("""([q,p])=>{const e=document.querySelector(q);e.focus();const n=p==null?e.value.length:p;e.setSelectionRange(n,n)}""", [sel, pos])


LEE_CAMPO = "(q)=>{const e=document.querySelector(q);return e?[e.value,e.selectionStart]:null}"


async def sosiego(P, sel, ms=40, tope=12):
    """Espera a que el campo se asiente: valor y cursor iguales en dos lecturas seguidas. Una implementación que reescribe el campo con requestAnimationFrame o setTimeout
    tarda unos milisegundos (más con la máquina cargada); una espera fija de 40 o 60 ms podía leer a medias. No relaja nada: lee el mismo valor, solo que ya quieto."""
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
    if await P.ev("(q)=>{const e=document.querySelector(q);return e&&e.tagName}", sel) == 'SELECT':   # v8 · spec 6v8.23: la lista del día se vacía con su fila vacía
        await P.ev("(q)=>{const e=document.querySelector(q);if([...e.options].some(o=>o.value===''))e.value=''}", sel); return
    await P.ev("(q)=>{const e=document.querySelector(q);e.focus();e.select()}", sel)
    await P.pg.keyboard.press('Backspace'); await sosiego(P, sel)


async def teclear(P, sel, texto, vaciando=True, ms=40):
    """Escribe `texto` tecla por tecla (como en el teléfono). Devuelve el valor del campo después de cada tecla."""
    if await P.pg.evaluate("(s)=>{const e=document.querySelector(s);return e?e.tagName:null}", sel) == 'SELECT':   # v8 · spec 6v8.23: el día del mes es una lista
        if await P.pg.evaluate("([s,v])=>[...document.querySelector(s).options].some(o=>o.value===v)", [sel, texto]): await P.pg.select_option(sel, texto)   # un día que no está en la lista no entra (como en el teléfono)
        return [await P.pg.input_value(sel)]
    if vaciando: await vaciar(P, sel)
    else: await enfocar(P, sel)
    vistos = []
    for ch in texto:
        await P.pg.keyboard.type(ch); await sosiego(P, sel, ms)
        vistos.append(await valor(P, sel))
    return vistos


async def cursor(P, sel):
    return await P.ev("(q)=>{const e=document.querySelector(q);return [e.selectionStart,e.selectionEnd]}", sel)


async def insertar(P, sel, texto):
    """Inserta `texto` de un golpe (una sola entrada de texto: lo que hacen pegar, dictar o elegir una sugerencia)."""
    await vaciar(P, sel)
    await P.pg.keyboard.insert_text(texto); await sosiego(P, sel, 80)
    return await valor(P, sel)


async def ancho_pagina(P):
    return await P.ev("()=>document.documentElement.scrollWidth")


async def abrir(P, js, espera=550):
    await P.ev(js); await P.esperar(espera)


async def abrir_aguinaldo(P):
    """v7.64 (spec L32 7c-a): el campo del aguinaldo (#agui) ya no está en Tu plata: vive en la hoja «Lo que te llega al mes», que se abre con la fila «Te llega al mes» de «Tu mes» (data-f=sSal).
    v7.66 (spec 6o.2 b): la hoja abre con cajitas; «Cambiar» abre los campos y el del aguinaldo es #sAgui."""
    await P.ir('savings'); await P.pg.click('#payOrder [data-f=sSal]'); await P.esperar(550)
    await P.pg.click('#sheet [data-action=ing-edit]'); await P.esperar(450)

# ---------------------------------------------------------------- estado rico para recorrer todos los campos
RICO = [deuda('t1', 'Tarjeta', 'card', 620000, 55500, 15, apr=36), deuda('p1', 'Carro', 'loan', 9200000, 250000, 10, apr=11.5, ins=18000),
        deuda('c1', 'Celular', 'cuotas', 360000, 40000, 5)]


def estado_rico(**k):
    return estado(RICO, budget=500000, aguinaldo=1200000, fund={'balance': 100000, 'monthly': 20000},
                  yearly=[{'id': 'y1', 'name': 'Seguro', 'amount': 120000, 'month': 12}], **k)


def estado_bienvenida_sin_nada(**k):
    return estado([], onboarded=False, **k)


async def en_paso_onb(E, paso, lang='es', W=390, tema='light'):
    P = await E.nueva(estado_bienvenida_sin_nada(), lang=lang, W=W, tema=tema)
    await P.ev("(n)=>{onbStep=n;render()}", paso); await P.esperar(500)
    return P


SEC_1234567 = ['1', '12', '123', '1,234', '12,345', '123,456', '1,234,567']   # lo que tiene que verse después de cada tecla al escribir 1234567 (spec 6l M, 1)


# ================================================================= 6l M · coma de miles al escribir
@caso('m-01', '6l M 1 y 3 · bienvenida: escribir 520000 número por número en las tres preguntas de monto pone la coma de miles tecla a tecla («5,200», «52,000», «520,000»), el teclado pasa a decimal, el borrador guarda el número, y al volver con «Atrás» o recargar el campo trae la misma forma')
async def m_01(E, o):
    for lang, W, tema in (('es', 390, 'light'), ('en', 320, 'dark')):
        et = f'{lang}/{W}/{tema}'
        P = await en_paso_onb(E, 2, lang, W, tema)
        ancho0 = await ancho_pagina(P)   # WebKit de Playwright ya desborda unos px en la bienvenida (338 en 320): se compara contra eso, no contra cero
        for paso, clave, texto, esperado in ((2, 'debt', '520000', ['5', '52', '520', '5,200', '52,000', '520,000']),
                                             (3, 'pay', '40000', ['4', '40', '400', '4,000', '40,000']),
                                             (4, 'sal', '1450000', ['1', '14', '145', '1,450', '14,500', '145,000', '1,450,000'])):
            if paso > 2:
                await P.pg.click('[data-action=onb-next]'); await P.pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await P.esperar(450)
            vistos = await teclear(P, '#onbIn', texto)
            o.eq(f'{et} · paso {paso} · el campo después de cada tecla', '|'.join(vistos), '|'.join(esperado))
            o.eq(f'{et} · paso {paso} · inputmode', await modo(P, '#onbIn'), 'decimal')
            o.eq(f'{et} · paso {paso} · el borrador guarda el número ({clave})', await P.ev("(k)=>onbData[k]", clave), int(texto))
        for paso, esperado in ((3, '40,000'), (2, '520,000')):
            await P.pg.click('[data-action=onb-back]'); await P.esperar(450)
            o.eq(f'{et} · «Atrás» al paso {paso}: el campo trae la misma forma', await valor(P, '#onbIn'), esperado)
        await P.pg.reload(); await lista(P.pg)
        o.eq(f'{et} · recargar en el paso 2: el campo trae la misma forma', await valor(P, '#onbIn'), '520,000')
        o.eq(f'{et} · recargar: sigue el paso 2 y el número guardado', await P.ev("()=>[onbStep,onbData.debt]"), [2, 520000])
        o.si(f'{et} · el ancho de la página no crece con los números escritos', await ancho_pagina(P) <= ancho0 + 1, [ancho0, await ancho_pagina(P)])
        o.eq(f'{et} · sin errores de consola', P.errs, [])
        await P.cerrar()

PRESUPUESTO_SHA256 = 'd25ed42fd8dc08369e811243270add4d8109f85fa36aa1e38a6d7391207c0240'   # app/presupuesto.html en 46f5f1d
PRESUPUESTO_BOR_SHA256 = '08a9edb6cd279cc0e87575fb5935f0a67b08cd43180b826525803a1fd47ab9d6'   # borradores/presupuesto.html en 667b86e8 (K077)


# (nombre, JS que abre la hoja, selector del campo, número que trae al abrir o None si viene vacío)
MONTOS_HOJAS = [
    ('Ya pagué · total', "()=>{shPay('t1',140000);document.querySelectorAll('#sheet details').forEach(x=>x.open=true)}", '#pTotal', 140000),
    ('Ya pagué · intereses incluidos', "()=>{shPay('t1',140000);document.querySelectorAll('#sheet details').forEach(x=>x.open=true)}", '#pInt', 18600),
    ('Ya pagué · póliza', "()=>{shPay('p1',140000);document.querySelectorAll('#sheet details').forEach(x=>x.open=true)}", '#pIns', 18000),
    ('Anotar un pago extra', "()=>shExtra()", '#xAmt', None),
    ('Deuda · saldo', "()=>shDebt('t1')", '#dBal', 620000),
    ('Deuda · pago mínimo', "()=>shDebt('t1')", '#dMin', 55500),
    ('Préstamo · póliza', "()=>shDebt('p1')", '#dIns', 18000),
    ('Compra a cuotas · cuota', "()=>shDebt('c1')", '#dMin', 40000),
    ('Deuda nueva · saldo', "()=>shDebt('')", '#dBal', None),
    ('Deuda nueva · pago', "()=>shDebt('')", '#dMin', None),
    ('Cuánto pago al mes', "()=>shBudget()", '#bAmt', 154500),
    ('¿Y si…? plata de más cada mes', "()=>shWhatIf('extra')", '#wAmt', 300000),
    ('¿Y si…? plata inesperada', "()=>shWhatIf('surprise')", '#wAmt', 450000),
    ('Ahorro · apartar', "()=>shFund('add')", '#fAmt', None),
    ('Gasto del año nuevo', "()=>shYearly('')", '#yAmt', None),
    ('Gasto del año', "()=>shYearly('y1')", '#yAmt', 120000),
    ('Lo básico', "()=>shEss()", '#eEss', 400000),
    ('Ajustes · salario', "()=>shIng(true)", '#sSal', 900000),   # v7.66 · 6o.2 b: el campo está detrás de «Cambiar» (shIng(true) es la hoja con los campos abiertos)
    ('Ajustes · lo básico', "()=>shSetField('ess')", '#sEss', 400000),
    ('Ajustes · ahorro al mes', "()=>shSetField('fund')", '#sFund', 20000),
]
# lo que 6l M deja FUERA («tasas, cuotas que faltan, días, horas»): (nombre, JS, selector, qué se escribe, inputmode de hoy, número que trae)
FUERA_HOJAS = [
    ('Deuda · tasa (%)', "()=>shDebt('t1')", '#dApr', '36.48', 'decimal', 36),
    ('Deuda · día de pago', "()=>shDebt('t1')", '#dDue', '1234', 'numeric', 15),
    ('Compra a cuotas · cuotas que faltan', "()=>shDebt('c1')", '#dLeft', '1234', 'numeric', 9),
    ('Ajustes · horas', "()=>shSetField('hrs')", '#sHrs', '1234', 'decimal', 40),   # v7.66 · spec 6o.3 e: horas a la semana, round(173 × 12 ÷ 52) = 40
    ('Ajustes · día de pago', "()=>shSetField('pay')", '#sPay', '1234', 'decimal', 30),
    ('¿Y si…? aumento (%)', "()=>shWhatIf('raise')", '#wAmt', '1234', 'decimal', 10),
]


async def barrido_monto(P, o, et, nombre, sel, esperado_inicial=None):
    """Escribe 1234567 tecla por tecla en un campo de monto: coma de miles, teclado decimal."""
    vistos = await teclear(P, sel, '1234567')
    o.eq(f'{et} · {nombre} · después de cada tecla', '|'.join(vistos), '|'.join(SEC_1234567))
    o.eq(f'{et} · {nombre} · inputmode', await modo(P, sel), 'decimal')
    o.eq(f'{et} · {nombre} · la app lee el número entero', await numero(P, sel[1:]), 1234567)


async def barrido_fuera(P, o, et, nombre, sel, texto, modo_hoy):
    if await P.pg.evaluate("(s)=>{const e=document.querySelector(s);return e?e.tagName:null}", sel) == 'SELECT':   # v8 · spec 6v8.23: el día es una lista; escribir «1234» ya no aplica (viejo por regla)
        o.eq(f'{et} · {nombre} (fuera de M) · v8: lista del 1 al 31', await P.pg.evaluate("(s)=>[...document.querySelector(s).options].filter(x=>/^([1-9]|[12][0-9]|3[01])$/.test(x.value)).length", sel), 31)
        return
    vistos = await teclear(P, sel, texto)
    o.eq(f'{et} · {nombre} (fuera de M) · se queda como se escribe', '|'.join(vistos), '|'.join(texto[:i + 1] for i in range(len(texto))))
    o.eq(f'{et} · {nombre} (fuera de M) · inputmode como hoy', await modo(P, sel), modo_hoy)


async def barrido_hojas(P, o, et, solo=None):
    for nombre, js, sel, _ in MONTOS_HOJAS:
        if solo and nombre not in solo: continue
        await abrir(P, js)
        await barrido_monto(P, o, et, nombre, sel)
        await P.cerrar_hojas()
    for nombre, js, sel, texto, modo_hoy, _ in FUERA_HOJAS:
        if solo and nombre not in solo: continue
        await abrir(P, js)
        await barrido_fuera(P, o, et, nombre, sel, texto, modo_hoy)
        await P.cerrar_hojas()


async def a_wizard(P, paso):
    """Deudas → «Revisar mi plan paso a paso» (con las tres deudas del estado rico) → hasta el paso pedido (1, 2, 3 o 5)."""
    await P.ir('debts')
    await P.pg.click('#planCard [data-action=wiz-open], #view .rc-acciones [data-action=wiz-open]'); await P.esperar(500)
    for _ in range(8):
        st = await P.ev("()=>wiz?wiz.step:null")
        if st == paso: return
        if await P.pg.locator('.wiz [data-action=wiz-choose]').count(): await P.pg.click('.wiz [data-action=wiz-choose]')
        else: await P.pg.click('.wiz [data-action=wiz-next]')
        await P.esperar(450)


async def barrido_wizard(P, o, et):
    await a_wizard(P, 1)
    for ty, extras in (('card', (('wBal', 'monto'), ('wMin', 'monto'), ('wApr', ('36.48', 'decimal')), ('wDue', ('1234', 'numeric')))),
                       ('loan', (('wIns', 'monto'),)), ('cuotas', (('wMin', 'monto'), ('wLeft', ('1234', 'numeric'))))):
        await P.pg.click(f'#wType [data-v={ty}]'); await P.esperar(250)
        for id_, tipo in extras:
            sel = '#' + id_; nom = f'Armá tu plan · {ty} · {id_}'
            if tipo == 'monto': await barrido_monto(P, o, et, nom, sel)
            else: await barrido_fuera(P, o, et, nom, sel, tipo[0], tipo[1])
            await vaciar(P, sel)
    await P.pg.click('.wiz [data-action=wiz-next]'); await P.esperar(450)
    o.eq(f'{et} · Armá tu plan · llegó al paso 2', await P.ev("()=>wiz.step"), 2)
    await barrido_monto(P, o, et, 'Armá tu plan · paso 2 · lo de más', '#wBudget')
    await P.pg.fill('#wBudget', '154500')   # fill: el valor ya viene entero; solo hace falta que el paso siga
    await P.pg.click('.wiz [data-action=wiz-next]'); await P.esperar(450)
    o.eq(f'{et} · Armá tu plan · llegó al paso 3', await P.ev("()=>wiz.step"), 3)
    await barrido_monto(P, o, et, 'Armá tu plan · paso 3 · ahorro al mes', '#wFund')
    await vaciar(P, '#wFund')
    for _ in range(3):
        st = await P.ev("()=>wiz.step")
        if st == 5: break
        if await P.pg.locator('.wiz [data-action=wiz-choose]').count(): await P.pg.click('.wiz [data-action=wiz-choose]')
        else: await P.pg.click('.wiz [data-action=wiz-next]')
        await P.esperar(450)
    o.eq(f'{et} · Armá tu plan · llegó al paso 5', await P.ev("()=>wiz.step"), 5)
    await P.pg.click('.wiz [data-action=wiz-more5]'); await P.esperar(300)
    o.eq(f'{et} · Armá tu plan · paso 5 · el campo de «Lo de más» está', await P.pg.locator('#wMore5').count(), 1)
    if await P.pg.locator('#wMore5').count():
        await barrido_monto(P, o, et, 'Armá tu plan · paso 5 · lo de más', '#wMore5')


@caso('m-02', '6l M 1 y 3 · TODOS los campos de monto de la app (hojas, Ajustes, Armá tu plan, Tu plata) ponen la coma de miles al escribir 1234567 tecla por tecla y pasan a teclado decimal; los que M deja fuera (tasas, cuotas que faltan, días, horas, % de aumento, el presupuesto aparte) no cambian')
async def m_02(E, o):
    et = 'es/390/light'
    P = await E.nueva(estado_rico())
    await barrido_hojas(P, o, et)
    await abrir_aguinaldo(P)
    await barrido_monto(P, o, et, 'Lo que te llega al mes · aguinaldo', '#sAgui')
    await P.cerrar()
    P = await E.nueva(estado_rico())
    await barrido_wizard(P, o, et)
    o.eq(f'{et} · sin errores de consola', P.errs, [])
    await P.cerrar()
    # «Fuera: … el presupuesto aparte» (app/presupuesto.html): M no lo toca. sha256 del archivo de la base (v7.59, 46f5f1d); si cambia en v7.60, que sea a propósito
    # cierre de v7.60 (T1, 8 oct): la rama beta-prueba no trae app/presupuesto.html (la beta sale sin el presupuesto PRO). Sin el archivo no hay nada que comparar: se salta y se dice,
    # como hacen presupuestotest.py y v751/v750-1.py. Con el archivo presente y cambiado, sigue fallando
    ruta_pres = os.path.join(CARPETA, 'presupuesto.html')
    if os.path.exists(ruta_pres):
        o.eq('app/presupuesto.html no cambia', hashlib.sha256(open(ruta_pres, 'rb').read()).hexdigest(), PRESUPUESTO_SHA256)
    else:
        # K077 (23 nov): desde la v7.113 (spec 6bl.5, 667b86e8) el borrador vive en borradores/presupuesto.html, fuera del sitio. Se vigila ahí,
        # con el sha256 del archivo de 667b86e8 (lo cambiaron a propósito ab648260, e809796b y 5abde4b7, antes de moverlo).
        ruta_bor = os.path.join(CARPETA, '..', 'borradores', 'presupuesto.html')
        if os.path.exists(ruta_bor):
            o.eq('borradores/presupuesto.html no cambia (desde 667b86e8)', hashlib.sha256(open(ruta_bor, 'rb').read()).hexdigest(), PRESUPUESTO_BOR_SHA256)
        else:
            print('            (m-02: no hay presupuesto.html ni en app/ ni en borradores/, se omite la revisión de su sha256)'); sys.stdout.flush()


# ---------------------------------------------------------------- dónde se prueban las reglas de escritura (decimales, P8 b, borrar, cursor, pegar)
# dos campos de monto que no se parecen: el de una hoja (media fila) y el de la bienvenida
async def campo_hoja(E, lang='es', W=390, tema='light', cur='₡'):
    P = await E.nueva(estado_rico(cur=cur), lang=lang, W=W, tema=tema)
    await abrir(P, "()=>shDebt('')")
    return P, '#dBal'


async def campo_bienvenida(E, lang='es', W=390, tema='light', cur='₡'):
    P = await E.nueva(estado_bienvenida_sin_nada(cur=cur), lang=lang, W=W, tema=tema)
    await P.ev("()=>{onbStep=2;render()}"); await P.esperar(500)
    return P, '#onbIn'


DONDE = (('hoja', campo_hoja), ('bienvenida', campo_bienvenida))


@caso('m-03', '6l M 2 y 3 · decimales: «1500.50» se ve «1,500.50» tecla a tecla (el punto que tocás es el decimal, dos números como máximo, nunca se agrega «.00»); la coma tocada también es el decimal; con dólares, igual que en colones, un tercer número después del punto lo vuelve miles (P8 b en todas las monedas, Wilmer 6 oct; corregido el 8 oct)')
async def m_03(E, o):
    for donde, abrir_campo in DONDE:
        P, sel = await abrir_campo(E)
        et = f'{donde} · ₡'
        vistos = await teclear(P, sel, '1500.50')
        o.eq(f'{et} · 1500.50 tecla a tecla', '|'.join(vistos), '|'.join(['1', '15', '150', '1,500', '1,500.', '1,500.5', '1,500.50']))
        o.eq(f'{et} · 1500.50 · la app lo lee', await numero(P, sel[1:]), 1500.5)
        vistos = await teclear(P, sel, '1500')
        o.eq(f'{et} · 1500 no agrega «.00»', vistos[-1], '1,500')
        vistos = await teclear(P, sel, '1500,5')
        o.eq(f'{et} · la coma tocada es el decimal (1500,5): la app lee', await numero(P, sel[1:]), 1500.5)
        o.si(f'{et} · 1500,5 · el campo tiene la coma de miles y UN solo separador decimal (visto «{vistos[-1]}»)', re.fullmatch(r'1,500[.,]5', vistos[-1]) is not None, vistos[-1])
        vistos = await teclear(P, sel, '1500.5')
        vistos += await teclear(P, sel, '0', vaciando=False)
        o.eq(f'{et} · 1500.5 y después un 0', vistos[-1], '1,500.50')
        await P.cerrar()
        P, sel = await abrir_campo(E, cur='$')
        et = f'{donde} · $'
        vistos = await teclear(P, sel, '1500.505')
        o.eq(f'{et} · con dólares, como en colones, el tercer número vuelve miles (1500.505 queda 1,500,505)', vistos[-1], '1,500,505')
        o.eq(f'{et} · 1500.505 · la app lo lee', await numero(P, sel[1:]), 1500505)
        vistos = await teclear(P, sel, '1500.50')
        o.eq(f'{et} · 1500.50 tecla a tecla (con dólares también)', '|'.join(vistos), '|'.join(['1', '15', '150', '1,500', '1,500.', '1,500.5', '1,500.50']))
        await P.cerrar()


@caso('m-04', '6l S P8 b (v7.60, con M) · en colones tres números después del punto o la coma son miles: «520.000» y «520,000» quedan ₡520,000; «1,500» es 1500; «1,50» sigue siendo decimal y un 0 después lo vuelve 1,500; en dólares igual (P8 b no distingue moneda; corregido el 8 oct)')
async def m_04(E, o):
    for donde, abrir_campo in DONDE:
        P, sel = await abrir_campo(E)
        et = f'{donde} · ₡'
        for texto, campo, n in (('520.000', '520,000', 520000), ('520,000', '520,000', 520000), ('1,500', '1,500', 1500), ('2.500.000', '2,500,000', 2500000)):
            vistos = await teclear(P, sel, texto)
            o.eq(f'{et} · «{texto}» queda', vistos[-1], campo)
            o.eq(f'{et} · «{texto}» la app lo lee', await numero(P, sel[1:]), n)
        vistos = await teclear(P, sel, '520.00')
        o.eq(f'{et} · antes del tercer número «520.00» todavía es decimal (520)', [vistos[-1], await numero(P, sel[1:])], ['520.00', 520])
        vistos = await teclear(P, sel, '1,50')
        o.eq(f'{et} · «1,50» es decimal (1.5)', await numero(P, sel[1:]), 1.5)
        vistos = await teclear(P, sel, '0', vaciando=False)
        o.eq(f'{et} · «1,50» y después un 0 queda 1,500', [vistos[-1], await numero(P, sel[1:])], ['1,500', 1500])
        await P.cerrar()
        P, sel = await abrir_campo(E, cur='$')
        et = f'{donde} · $'
        for texto, campo, n in (('520.000', '520,000', 520000), ('1,500', '1,500', 1500), ('45,000', '45,000', 45000)):
            vistos = await teclear(P, sel, texto)
            o.eq(f'{et} · «{texto}» queda (P8 b también en dólares)', vistos[-1], campo)
            o.eq(f'{et} · «{texto}» la app lo lee', await numero(P, sel[1:]), n)
        vistos = await teclear(P, sel, '1,50')
        o.eq(f'{et} · «1,50» es decimal (1.5)', await numero(P, sel[1:]), 1.5)
        vistos = await teclear(P, sel, '0', vaciando=False)
        o.eq(f'{et} · «1,50» y después un 0 queda 1,500, como en colones', [vistos[-1], await numero(P, sel[1:])], ['1,500', 1500])
        await P.cerrar()


@caso('m-05', '6l S M · «Borrar el punto borra los decimales»: en «1,500.50» con el cursor después del punto, Borrar deja «1,500» (no «150,050»); lo mismo con la tecla Suprimir antes del punto; borrar un decimal solo quita ese número')
async def m_05(E, o):
    for donde, abrir_campo in DONDE:
        for cur in ('₡', '$'):
            P, sel = await abrir_campo(E, cur=cur)
            et = f'{donde} · {cur}'
            await teclear(P, sel, '1500.50')
            o.eq(f'{et} · el campo antes de borrar', await valor(P, sel), '1,500.50')
            await enfocar(P, sel, 6)   # justo después del punto
            await P.pg.keyboard.press('Backspace'); await sosiego(P, sel)
            o.eq(f'{et} · Borrar con el cursor después del punto', [await valor(P, sel), await numero(P, sel[1:])], ['1,500', 1500])
            await teclear(P, sel, '1500.50')
            await enfocar(P, sel, 5)   # justo antes del punto
            await P.pg.keyboard.press('Delete'); await sosiego(P, sel)
            o.eq(f'{et} · Suprimir con el cursor antes del punto', [await valor(P, sel), await numero(P, sel[1:])], ['1,500', 1500])
            await teclear(P, sel, '1500.50')
            await enfocar(P, sel)
            await P.pg.keyboard.press('Backspace'); await sosiego(P, sel)
            o.eq(f'{et} · Borrar el último decimal solo quita ese número', [await valor(P, sel), await numero(P, sel[1:])], ['1,500.5', 1500.5])
            await P.cerrar()


@caso('m-06', '6l M · el cursor no salta: al escribir o borrar en medio de «1,234» el cursor se queda después del número tocado, aunque aparezca o desaparezca una coma')
async def m_06(E, o):
    for donde, abrir_campo in DONDE:
        P, sel = await abrir_campo(E)
        et = donde
        await teclear(P, sel, '1234')
        o.eq(f'{et} · base', await valor(P, sel), '1,234')
        await enfocar(P, sel, 3)    # «1,2|34»
        await P.pg.keyboard.type('9'); await sosiego(P, sel)
        o.eq(f'{et} · 9 en «1,2|34»', [await valor(P, sel), (await cursor(P, sel))[0]], ['12,934', 4])
        await P.pg.keyboard.type('8'); await sosiego(P, sel)
        o.eq(f'{et} · 8 después del 9', [await valor(P, sel), (await cursor(P, sel))[0]], ['129,834', 5])
        await P.pg.keyboard.type('7'); await sosiego(P, sel)
        o.eq(f'{et} · 7 después del 8 (aparece otra coma)', [await valor(P, sel), (await cursor(P, sel))[0]], ['1,298,734', 7])
        await P.pg.keyboard.press('Backspace'); await sosiego(P, sel); await P.pg.keyboard.press('Backspace'); await sosiego(P, sel)   # una pulsación a la vez: dos Borrar en el mismo milisegundo no los da ninguna persona (y una implementación que reescribe en el siguiente cuadro se perdía)
        o.eq(f'{et} · dos Borrar seguidos (desaparece una coma)', [await valor(P, sel), (await cursor(P, sel))[0]], ['12,934', 4])
        await P.pg.keyboard.press('Backspace'); await sosiego(P, sel)
        o.eq(f'{et} · otro Borrar', [await valor(P, sel), (await cursor(P, sel))[0]], ['1,234', 3])
        await teclear(P, sel, '1234')
        await enfocar(P, sel, 0)
        await P.pg.keyboard.type('9'); await sosiego(P, sel)
        o.eq(f'{et} · un 9 al principio', [await valor(P, sel), (await cursor(P, sel))[0]], ['91,234', 1])
        await teclear(P, sel, '999')
        await enfocar(P, sel, 1)
        await P.pg.keyboard.type('1'); await sosiego(P, sel)
        o.eq(f'{et} · «9|99» más un 1 hace aparecer la primera coma', [await valor(P, sel), (await cursor(P, sel))[0]], ['9,199', 3])
        await teclear(P, sel, '1234567')
        o.eq(f'{et} · escribiendo al final el cursor queda al final', (await cursor(P, sel))[0], len('1,234,567'))
        # (crítica) Borrar justo después de una coma no se traba: en «1,|298,734» la coma que la app reescribe no puede quedar entre el cursor y el dígito para siempre.
        # No se exige cómo (puede quitar el «1» de una vez o gastar una pulsación en pasar la coma): a lo sumo en dos pulsaciones el «1» se fue y el cursor quedó al principio, no al final
        await teclear(P, sel, '1298734')
        await enfocar(P, sel, 2)
        for i in (1, 2):
            await P.pg.keyboard.press('Backspace'); v, c = await sosiego(P, sel)
            if v == '298,734': break
        o.eq(f'{et} · Borrar justo después de la primera coma quita el dígito de antes (a lo sumo en 2 pulsaciones) y el cursor no salta', [v, c], ['298,734', 0])
        await P.cerrar()


@caso('m-07', '6l M («El valor que trae el campo al abrir tiene la misma forma, así que abrir y guardar sin tocar no cuenta como cambio», v7.43) · cada campo trae «620,000» y no «620000» (los de tasa, día y cuotas, el número tal cual), edited() es falso al abrir, al enfocar y salir, y al escribir un número y borrarlo; lo que llega de otro teléfono con la hoja abierta no se pisa; «Atrás» en Ajustes sin tocar no pregunta')
async def m_07(E, o):
    et = 'es/390/light'
    P = await E.nueva(estado_rico())
    for nombre, js, sel, n in MONTOS_HOJAS:
        await abrir(P, js)
        id_ = sel[1:]
        o.eq(f'{et} · {nombre} · trae la misma forma al abrir', await valor(P, sel), grupo(n))
        o.eq(f'{et} · {nombre} · edited() falso al abrir', await editado(P, id_), False)
        await enfocar(P, sel); await P.pg.keyboard.press('Tab'); await P.esperar(80)
        o.eq(f'{et} · {nombre} · edited() falso después de enfocar y salir', [await valor(P, sel), await editado(P, id_)], [grupo(n), False])
        await enfocar(P, sel)
        await P.pg.keyboard.type('7'); await sosiego(P, sel); await P.pg.keyboard.press('Backspace'); await sosiego(P, sel)
        o.eq(f'{et} · {nombre} · escribir un 7 y borrarlo deja el campo como estaba', [await valor(P, sel), await editado(P, id_)], [grupo(n), False])
        await P.cerrar_hojas()
    for nombre, js, sel, texto, modo_hoy, n in FUERA_HOJAS:
        await abrir(P, js)
        o.eq(f'{et} · {nombre} (fuera de M) · trae el número tal cual', [await valor(P, sel), await editado(P, sel[1:])], [str(n), False])
        await P.cerrar_hojas()
    # v7.43: lo que llegó de otro teléfono con la hoja abierta no se pisa si no lo tocaste
    await abrir(P, "()=>shDebt('t1')")
    await P.ev("()=>{const d=S.debts.find(x=>x.id==='t1');d.balance=600000;d.min=50000}")
    await P.pg.click('[data-action=debt-save]'); await P.esperar(400)
    o.eq(f'{et} · Guardar sin tocar nada no pisa lo que llegó de otro teléfono', await P.ev("()=>{const d=S.debts.find(x=>x.id==='t1');return [d.balance,d.min]}"), [600000, 50000])
    await abrir(P, "()=>shDebt('t1')")
    await P.ev("()=>{const d=S.debts.find(x=>x.id==='t1');d.balance=580000}")
    await teclear(P, '#dMin', '48000')
    o.eq(f'{et} · el pago cambiado sí es edición y el saldo no', [await editado(P, 'dMin'), await editado(P, 'dBal')], [True, False])
    await P.pg.click('[data-action=debt-save]'); await P.esperar(400)
    o.eq(f'{et} · Guardar escribe solo lo que cambiaste', await P.ev("()=>{const d=S.debts.find(x=>x.id==='t1');return [d.balance,d.min]}"), [580000, 48000])
    # Ajustes: «Atrás» sin tocar no pregunta «¿Salir sin guardar?»; con un cambio real sí
    await abrir(P, "()=>shIng(true)")   # v7.66 · 6o.2 b: los campos del ingreso, detrás de «Cambiar»; su «Atrás» es ing-back
    await P.pg.click('[data-action=ing-back]'); await P.esperar(400)
    o.eq(f'{et} · Ajustes · «Atrás» sin tocar no pregunta', await P.ev("()=>askOpen()"), False)
    await P.cerrar_hojas()
    await abrir(P, "()=>shIng(true)")
    await teclear(P, '#sSal', '950000')
    await P.pg.click('[data-action=ing-back]'); await P.esperar(400)
    o.eq(f'{et} · Ajustes · «Atrás» con un cambio real sí pregunta', await P.ev("()=>askOpen()"), True)
    # «Ya pagué»: el interés que la app recalcula al cambiar el monto sale con la misma forma y no cuenta como escrito (spec 6l U2, reglas 4 y 5; «se ve 18,600»)
    await P.cerrar()
    P = await E.nueva(estado_rico())
    await abrir(P, "()=>{shPay('t1',140000);document.querySelectorAll('#sheet details').forEach(x=>x.open=true)}")
    o.eq(f'{et} · Ya pagué · el interés que trae el campo se ve «18,600» (spec 6l U2)', await valor(P, '#pInt'), '18,600')
    await teclear(P, '#pTotal', '15000')
    o.eq(f'{et} · Ya pagué · con un pago menor al interés, «Intereses incluidos» baja a 15,000 con la misma forma y sigue sin contar como escrito', [await valor(P, '#pInt'), await editado(P, 'pInt')], ['15,000', False])
    await teclear(P, '#pTotal', '140000')
    o.eq(f'{et} · Ya pagué · de vuelta a 140,000 el interés vuelve a 18,600', [await valor(P, '#pInt'), await editado(P, 'pInt')], ['18,600', False])
    o.eq(f'{et} · sin errores de consola', P.errs, [])
    await P.cerrar()
    # Armá tu plan: lo que se llena por código (tocar una deuda ya anotada; «lo de más» y el ahorro que ya traen un número) también trae la misma forma
    P = await E.nueva(estado_rico())
    await a_wizard(P, 1)
    for idx, esperado in ((0, {'wBal': '620,000', 'wApr': '36', 'wMin': '55,500', 'wDue': '15'}), (1, {'wBal': '9,200,000', 'wApr': '11.5', 'wMin': '250,000', 'wIns': '18,000'})):
        await P.ev("(i)=>{[...document.querySelectorAll('.wiz [data-action=wiz-edit]')][i].click()}", idx); await P.esperar(500)
        vistos = {}
        for k in esperado: vistos[k] = await valor(P, '#' + k)
        o.eq(f'{et} · Armá tu plan · tocar la deuda {idx + 1} de las ya anotadas: los campos', vistos, esperado)
    await P.cerrar()
    P = await E.nueva(estado_rico())
    await a_wizard(P, 2)
    o.eq(f'{et} · Armá tu plan · paso 2 · «lo de más» ya viene con coma', await valor(P, '#wBudget'), '154,500')
    await P.pg.click('.wiz [data-action=wiz-next]'); await P.esperar(450)
    o.eq(f'{et} · Armá tu plan · paso 3 · el ahorro ya viene con coma', await valor(P, '#wFund'), '20,000')
    o.eq(f'{et} · sin errores de consola', P.errs, [])
    await P.cerrar()


PEGADOS = (   # (lo que se pega, el número que la app tiene que leer, cómo se ve el campo o None si no se exige)
    ('520000', 520000, '520,000'), ('₡1,500,000', 1500000, '1,500,000'), ('1.234,56', 1234.56, '1,234.56'), ('1.5000', 1.5, None),
    (' 2 500 ', 2500, '2,500'), ('12,5', 12.5, '12.5'), ('520.000', 520000, '520,000'), ('1,234,567.89', 1234567.89, '1,234,567.89'),
    # (crítica) lo que pegan WhatsApp y Android trae caracteres invisibles (U+200E, U+202A/202C, espacio duro): v7.51 V750-3 exige que sigan sin dividir entre mil, y con M el campo no los muestra
    ('\u200e₡950.000\u200e', 950000, '950,000'), ('\u202a150.000\u202c', 150000, '150,000'), ('1\u00a0234\u00a0567', 1234567, '1,234,567'),
)


@caso('m-08', '6l M («Lo pegado, dictado o sugerido se lee entero, como hoy (num())») · un texto que entra de un golpe se lee completo con num() (así «1.5000» es 1.5 y no 15,000) y el campo lo muestra con la coma de miles; en la bienvenida y en una hoja')
async def m_08(E, o):
    for donde, abrir_campo in DONDE:
        P, sel = await abrir_campo(E)
        for pegado, n, vista in PEGADOS:
            v = await insertar(P, sel, pegado)
            o.eq(f'{donde} · pegar «{ascii(pegado)[1:-1]}» · la app lee', await numero(P, sel[1:]), n)
            if vista is not None: o.eq(f'{donde} · pegar «{ascii(pegado)[1:-1]}» · el campo se ve', v, vista)
        # (crítica) pegado de verdad (Ctrl+V con el portapapeles): el evento es `insertFromPaste` y no trae `data`; el de `insert_text` sí. Solo Chromium: WebKit de Playwright no da permisos de portapapeles
        if E.motor == 'chromium':
            try: await P.ctx.grant_permissions(['clipboard-read', 'clipboard-write'])
            except Exception: pass
            for pegado, n, vista in (('520000', 520000, '520,000'), ('520.000', 520000, '520,000'), ('₡1,500,000', 1500000, '1,500,000'), ('1.5000', 1.5, None), ('\u200e₡950.000\u200e', 950000, '950,000')):
                await P.ev("(v)=>navigator.clipboard.writeText(v)", pegado)
                await vaciar(P, sel)
                await P.pg.keyboard.press('Control+V'); v, _ = await sosiego(P, sel, 80)
                o.eq(f'{donde} · Ctrl+V «{ascii(pegado)[1:-1]}» · la app lee', await numero(P, sel[1:]), n)
                if vista is not None: o.eq(f'{donde} · Ctrl+V «{ascii(pegado)[1:-1]}» · el campo se ve', v, vista)
        await P.cerrar()


async def adelante(P, ms=450):
    await P.pg.click('[data-action=onb-next]'); await P.pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await P.esperar(ms)


@caso('m-09', '6l M · lo que se guarda es el número, no el texto con comas: la bienvenida, una deuda nueva con decimales, «Ya pagué» con Deshacer exacto y Armá tu plan, todo escrito tecla por tecla, guardan 400000, 1234567.5, 140000, 200000… exactos, y los campos se ven con su coma en cada paso')
async def m_10(E, o):
    # (a) bienvenida
    P = await en_paso_onb(E, 2)
    vistos = await teclear(P, '#onbIn', '400000'); o.eq('bienvenida · deuda · se ve', vistos[-1], '400,000')
    await adelante(P)
    vistos = await teclear(P, '#onbIn', '40000'); o.eq('bienvenida · pago · se ve', vistos[-1], '40,000')
    await adelante(P)
    vistos = await teclear(P, '#onbIn', '1450000'); o.eq('bienvenida · salario · se ve', vistos[-1], '1,450,000')
    await P.pg.select_option('#onbDay', '15')   # v7.114 · spec 6bo.8 a: lo que te llega pide el día de pago
    await adelante(P, 600)
    await P.pg.click('[data-action=onb-h-skip]'); await P.esperar(600)   # v7.66 · spec 6o.3 (U6): la pregunta de horas; «No sé» = 40 h (173 al mes)
    esperado_h = await P.ev("()=>hrs(400000/(1450000/173))")
    o.eq('bienvenida · las horas del final salen del número y no del texto', await P.ev("()=>hrs(+document.getElementById('revealNum').dataset.roll)"), esperado_h)
    await P.pg.evaluate(V8_ENTRAR); await P.esperar(400); await fin_recorrido(P)
    o.eq('bienvenida · lo guardado', await P.ev("()=>({b:S.debts[0].balance,m:S.debts[0].min,pay:S.budget,sal:S.salary})"), {'b': 400000, 'm': 40000, 'pay': 40000, 'sal': 1450000})
    o.eq('bienvenida · sin errores de consola', P.errs, [])
    await P.cerrar()
    # (b) deuda nueva con decimales
    P = await E.nueva(estado_rico())
    await abrir(P, "()=>shDebt('')")
    await P.pg.fill('#dName', 'Tarjeta nueva')
    v1 = await teclear(P, '#dBal', '1234567.5'); v2 = await teclear(P, '#dApr', '36.5'); v3 = await teclear(P, '#dMin', '55000.25'); await teclear(P, '#dDue', '17')
    o.eq('deuda nueva · se ve', [v1[-1], v2[-1], v3[-1]], ['1,234,567.5', '36.5', '55,000.25'])
    await P.pg.click('[data-action=debt-save]'); await P.esperar(500)
    o.eq('deuda nueva · lo guardado', await P.ev("()=>{const d=S.debts.find(x=>x.name==='Tarjeta nueva');return d?[d.balance,d.apr,d.min,d.due]:null}"), [1234567.5, 36.5, 55000.25, 17])
    # (c) Ya pagué con Deshacer exacto
    antes = await P.ev("()=>S.debts.find(x=>x.id==='t1').balance")
    await abrir(P, "()=>{shPay('t1',0);document.querySelectorAll('#sheet details').forEach(x=>x.open=true)}")
    v1 = await teclear(P, '#pTotal', '140000'); v2 = await teclear(P, '#pInt', '18600')
    o.eq('Ya pagué · se ve', [v1[-1], v2[-1]], ['140,000', '18,600'])
    await P.pg.click('[data-action=pay-confirm]'); await P.esperar(700)
    # v7.70.2, spec 6t.4 B: con menos de lo que el plan le pone este mes, la app pregunta «¿Pagaste todo…?»; «No, me falta pagar» guarda el pago como antes
    if await P.ev("()=>!!document.querySelector('#sheet [data-action=pay-all][data-v=\"0\"]')"):
        await P.pg.click('#sheet [data-action=pay-all][data-v="0"]'); await P.esperar(700)
    o.eq('Ya pagué · el saldo baja lo que dicen los números', await P.ev("()=>S.debts.find(x=>x.id==='t1').balance"), antes - 121400)
    await P.ev("()=>{tab='progress';render()}"); await P.esperar(400)
    # v7.111 · spec 6cb: «Deshacer el último pago» va al final de la hoja «Historial de pagos», que abre la fila de Progreso; la misma confirmación
    await P.pg.click('#view [data-action=pays]'); await P.esperar(500)
    await P.pg.click('#sheet.open [data-action=undo-pay]'); await P.esperar(300); await P.pg.click('#confirmYes'); await P.esperar(500)
    o.eq('Ya pagué · Deshacer deja el saldo exacto', await P.ev("()=>S.debts.find(x=>x.id==='t1').balance"), antes)
    o.eq('hojas · sin errores de consola', P.errs, [])
    await P.cerrar()
    # (d) Armá tu plan escrito tecla por tecla
    P = await E.nueva(estado([], planDone=False, payday=24, budget=0))
    await P.ir('debts')
    await P.pg.click('#view [data-action=wiz-open]'); await P.esperar(500)
    if await P.ev("()=>wiz&&wiz.step===0"): await P.pg.click('.wiz [data-action=wiz-next]'); await P.esperar(450)
    await P.pg.click('#wType [data-v=card]'); await P.esperar(150)
    await P.pg.fill('#wName', 'Tarjeta')
    v = [(await teclear(P, '#wBal', '200000'))[-1], (await teclear(P, '#wApr', '36'))[-1], (await teclear(P, '#wMin', '15000'))[-1], (await teclear(P, '#wDue', '10'))[-1]]
    o.eq('Armá tu plan · paso 1 · se ve', v, ['200,000', '36', '15,000', '10'])
    await P.pg.click('.wiz [data-action=wiz-next]'); await P.esperar(450)
    o.eq('Armá tu plan · llegó al paso 2', await P.ev("()=>wiz.step"), 2)
    v = (await teclear(P, '#wBudget', '20000'))[-1]; o.eq('Armá tu plan · paso 2 · se ve', v, '20,000')
    await P.pg.click('.wiz [data-action=wiz-next]'); await P.esperar(450)
    o.eq('Armá tu plan · llegó al paso 3', await P.ev("()=>wiz.step"), 3)
    v = (await teclear(P, '#wFund', '10000'))[-1]; o.eq('Armá tu plan · paso 3 · se ve', v, '10,000')
    for _ in range(3):
        if await P.ev("()=>wiz.step") == 5: break
        if await P.pg.locator('.wiz [data-action=wiz-choose]').count(): await P.pg.click('.wiz [data-action=wiz-choose]')
        else: await P.pg.click('.wiz [data-action=wiz-next]')
        await P.esperar(450)
    o.eq('Armá tu plan · llegó al paso 5', await P.ev("()=>wiz.step"), 5)
    tx = await P.texto('.wiz')
    o.tiene('Armá tu plan · el paso 5 suma los números (₡15,000 + ₡20,000)', tx, '₡35,000')
    await terminar_wiz(P)
    o.eq('Armá tu plan · lo guardado', await P.ev("()=>{const d=S.debts.find(x=>x.name==='Tarjeta');return d?{b:d.balance,a:d.apr,m:d.min,due:d.due,budget:S.budget,fund:S.fund.monthly}:null}"),
         {'b': 200000, 'a': 36, 'm': 15000, 'due': 10, 'budget': 35000, 'fund': 10000})
    o.eq('Armá tu plan · sin errores de consola', P.errs, [])
    await P.cerrar()


async def terminar_wiz(P):
    await P.pg.click('.wiz [data-action=wiz-finish]'); await P.esperar(1000); await fin_recorrido(P)


async def fin_recorrido(P):
    sk = P.pg.locator('#tourSkip')
    if await sk.count() and await sk.first.is_visible():
        await sk.first.click(); await P.esperar(400)


@caso('m-10', '6l M («solo en lo que se escribe a mano, no en datos guardados ni archivos») · saldos con céntimos guardados (100000.75, 20000.5, pago de 1234.5), un archivo restaurado y Deshacer quedan EXACTOS; el campo los muestra con coma («100,000.75») y abrir y guardar sin tocar no cambia nada')
async def m_11(E, o):
    ds = [deuda('t1', 'Tarjeta', 'card', 100000.75, 20000.5, 15, apr=36)]
    pagos = [pago('x1', 't1', '2026-09-20', 1234.5, 12.25)]
    P = await E.nueva(estado(ds, pagos, budget=30000.5, fund={'balance': 100.75, 'monthly': 500.5}))
    quiero = "()=>{const d=S.debts[0],p=S.payments[0];return [d.balance,d.min,d.apr,p.total,p.interest,S.fund.balance,S.fund.monthly,S.budget]}"
    exacto = [100000.75, 20000.5, 36, 1234.5, 12.25, 100.75, 500.5, 30000.5]
    for tab in ('debts', 'savings', 'progress', 'today'):
        await P.ir(tab)
    o.eq('guardado · después de recorrer las cuatro pestañas', await P.ev(quiero), exacto)
    await P.ir('debts')
    tx = await P.texto('#totalCard')
    o.tiene('las pantallas siguen sin decimales (6l M 2): «Debés en total» redondea', tx, '₡100,001')
    o.no_tiene('las pantallas siguen sin decimales (6l M 2): sin «.75»', tx, '.75')
    await abrir(P, "()=>shDebt('t1')")
    o.eq('hoja de la deuda · el saldo y el pago con céntimos se ven con su coma', [await valor(P, '#dBal'), await valor(P, '#dMin')], ['100,000.75', '20,000.5'])
    o.eq('hoja de la deuda · edited() falso', [await editado(P, 'dBal'), await editado(P, 'dMin')], [False, False])
    await P.pg.click('[data-action=debt-save]'); await P.esperar(400)
    o.eq('hoja de la deuda · guardar sin tocar deja todo exacto', await P.ev(quiero), exacto)
    await abrir(P, "()=>shSetField('fund')")
    o.eq('Ajustes · el ahorro al mes con céntimos se ve con su coma', await valor(P, '#sFund'), '500.5')
    await P.pg.click('[data-action=set-save]'); await P.esperar(400)
    o.eq('Ajustes · guardar sin tocar deja todo exacto', await P.ev(quiero), exacto)
    await P.cerrar_hojas()
    # archivo restaurado
    d = await P.ev("()=>{const d=JSON.parse(JSON.stringify(S));d.salary=2000000;return d}")
    f = tempfile.NamedTemporaryFile('w', suffix='.json', delete=False); json.dump(d, f); f.close()
    await P.ev("()=>shSettings()"); await P.esperar(300)
    await P.pg.set_input_files('#restoreFile', f.name); await P.esperar(500)
    if await P.pg.is_visible('#confirmYes'): await P.pg.click('#confirmYes'); await P.esperar(500)
    os.unlink(f.name)
    o.eq('archivo restaurado · se aplicó (control)', await P.ev("()=>S.salary"), 2000000)
    o.eq('archivo restaurado · los céntimos quedan exactos', await P.ev(quiero), exacto)
    await P.cerrar_hojas()
    await abrir(P, "()=>shDebt('t1')")
    o.eq('archivo restaurado · la hoja de la deuda trae la misma forma', [await valor(P, '#dBal'), await valor(P, '#dMin')], ['100,000.75', '20,000.5'])
    # Deshacer exacto con decimales escritos a mano
    await P.cerrar_hojas()
    await abrir(P, "()=>{shPay('t1',0);document.querySelectorAll('#sheet details').forEach(x=>x.open=true)}")
    await teclear(P, '#pTotal', '1234.5'); await teclear(P, '#pInt', '0')
    await P.pg.click('[data-action=pay-confirm]'); await P.esperar(700)
    o.eq('Ya pagué con céntimos · el saldo baja exacto', await P.ev("()=>S.debts[0].balance"), 100000.75 - 1234.5)
    await P.ev("()=>{tab='progress';render()}"); await P.esperar(400)
    # v7.111 · spec 6cb: «Deshacer el último pago» va al final de la hoja «Historial de pagos», que abre la fila de Progreso; la misma confirmación
    await P.pg.click('#view [data-action=pays]'); await P.esperar(500)
    await P.pg.click('#sheet.open [data-action=undo-pay]'); await P.esperar(300); await P.pg.click('#confirmYes'); await P.esperar(500)
    o.eq('Deshacer deja el saldo exacto', await P.ev("()=>S.debts[0].balance"), 100000.75)
    await P.pg.reload(); await lista(P.pg); await P.esperar(200)
    o.eq('recargar deja todo exacto', await P.ev(quiero), exacto)
    await abrir(P, "()=>shDebt('t1')")
    await teclear(P, '#dMin', '21000.5')
    o.eq('cambiar solo el pago · se ve con su coma y solo ese campo cuenta como cambiado', [await valor(P, '#dMin'), await editado(P, 'dMin'), await editado(P, 'dBal')], ['21,000.5', True, False])
    await P.pg.click('[data-action=debt-save]'); await P.esperar(400)
    o.eq('cambiar solo el pago · el saldo con céntimos no se toca', await P.ev("()=>{const d=S.debts[0];return [d.balance,d.min]}"), [100000.75, 21000.5])
    o.eq('sin errores de consola', P.errs, [])
    await P.cerrar()


@caso('m-11', '6l M, riesgos de construirlo («una prueba que escriba número por número, a 320 px y de noche») · en inglés, a 320 px y de noche, los campos de monto siguen poniendo la coma, los que M deja fuera no, y un número largo («123456789012») no abre desborde horizontal ni saca el campo de la pantalla')
async def m_12(E, o):
    et = 'en/320/dark'
    P = await E.nueva(estado_rico(), lang='en', W=320, tema='dark')
    solo = {'Ya pagué · total', 'Deuda · saldo', 'Deuda nueva · pago', 'Ajustes · salario', 'Cuánto pago al mes', 'Deuda · tasa (%)', 'Deuda · día de pago', 'Ajustes · horas'}
    await barrido_hojas(P, o, et, solo)
    await abrir(P, "()=>shDebt('')")
    ancho0 = await ancho_pagina(P)   # la base ya desborda unos px en WebKit: se compara contra eso
    for sel in ('#dBal', '#dMin'):
        await teclear(P, sel, '123456789012')
        o.eq(f'{et} · {sel} · número largo con coma', await valor(P, sel), '123,456,789,012')
        o.si(f'{et} · {sel} · el campo sigue dentro de la pantalla', await P.ev("(q)=>{const r=document.querySelector(q).getBoundingClientRect();return r.left>=0&&r.right<=innerWidth}", sel))
    o.si(f'{et} · hoja de deuda · el ancho de la página no crece con un número largo', await ancho_pagina(P) <= ancho0 + 1, [ancho0, await ancho_pagina(P)])
    # (crítica) un número de 25 dígitos (v7.50/V750-4: «1e+21» y NaN salieron de formatear con Number): el campo no corrompe lo escrito (no «e+», no NaN, no cifras cambiadas por redondeo de coma flotante;
    # si la app recorta a un máximo de dígitos, lo que queda es el comienzo de lo escrito) y num() sigue dando un número finito
    largo = '1234567890123456789012345'
    v = (await teclear(P, '#dBal', largo))[-1]
    cifras = re.sub(r'\D', '', v or '')
    o.si(f'{et} · 25 dígitos · sin «e+», NaN ni Infinity (visto «{v}»)', not re.search(r'e\+|NaN|Infinity', v or '', re.I), v)
    o.si(f'{et} · 25 dígitos · las cifras que quedan son el comienzo de lo escrito, sin redondeo (visto «{v}»)', len(cifras) >= 12 and largo.startswith(cifras), v)
    n = await numero(P, 'dBal')
    o.si(f'{et} · 25 dígitos · num() da un número finito (visto {n!r})', isinstance(n, (int, float)) and n == n and n not in (float('inf'),) and n >= 1e11, n)
    await P.cerrar_hojas()
    await abrir_aguinaldo(P)
    ancho0 = await ancho_pagina(P)
    await barrido_monto(P, o, et, 'Lo que te llega al mes · aguinaldo', '#sAgui')
    await teclear(P, '#sAgui', '123456789012')
    o.si(f'{et} · Lo que te llega al mes · el ancho de la página no crece con un número largo', await ancho_pagina(P) <= ancho0 + 1, [ancho0, await ancho_pagina(P)])
    o.eq(f'{et} · sin errores de consola', P.errs, [])
    await P.cerrar()


@caso('m-12', '6l M («El valor que trae el campo ... tiene la misma forma») · (crítica) cuando la app vuelve a dibujar un campo ya escrito el campo conserva la coma: salir del aguinaldo (guarda y redibuja), Siguiente y Atrás en Armá tu plan, y cambiar el tema o el idioma en el armado y en la bienvenida («1,234,567», «84,500», «12,000», «520,000»)')
async def m_13(E, o):
    et = 'es/390/light'
    # (a) Tu plata · aguinaldo: al salir del campo (change) la app guarda y vuelve a dibujar la pestaña con el monto que guardó
    P = await E.nueva(estado_rico())
    await abrir_aguinaldo(P)
    await teclear(P, '#sAgui', '1234567')
    # v7.66 · 6o.2 b: ya no se guarda al salir del campo; «Guardar» guarda y vuelve a las cajitas, y «Cambiar» vuelve a dibujar el campo con lo guardado
    await P.pg.click('#sheet [data-action=ing-save]'); await P.esperar(500); await P.pg.click('#sheet [data-action=ing-edit]'); await P.esperar(450)
    o.eq(f'{et} · aguinaldo · «Guardar» guarda y al volver a «Cambiar» el campo se dibuja otra vez: sigue «1,234,567»', [await valor(P, '#sAgui'), await P.ev("()=>S.aguinaldo")], ['1,234,567', 1234567])
    await P.cerrar()
    # (b) Armá tu plan: escribir, Siguiente, Atrás; escribir en el 3 y volver; el tema en medio
    P = await E.nueva(estado_rico())
    await a_wizard(P, 2)
    await teclear(P, '#wBudget', '84500')
    await P.pg.click('.wiz [data-action=wiz-next]'); await P.esperar(450)
    o.eq(f'{et} · Armá tu plan · Siguiente llega al paso 3', await P.ev("()=>wiz.step"), 3)
    await teclear(P, '#wFund', '12000')
    await P.pg.click('.wiz [data-action=wiz-back]'); await P.esperar(450)
    o.eq(f'{et} · Armá tu plan · “Atrás” al paso 2: el campo conserva la coma', [await P.ev("()=>wiz.step"), await valor(P, '#wBudget')], [2, '84,500'])
    await P.pg.click('.wiz [data-action=wiz-next]'); await P.esperar(450)
    o.eq(f'{et} · Armá tu plan · de vuelta en el paso 3: el campo conserva la coma', [await P.ev("()=>wiz.step"), await valor(P, '#wFund')], [3, '12,000'])
    await teclear(P, '#wFund', '13000')
    o.eq(f'{et} · Armá tu plan · hay un botón de tema a la mano (si no, esta comprobación no mide nada)', await P.pg.locator('[data-action=theme]').count() >= 1, True)
    tema0 = await P.ev("()=>S.theme")
    await P.pg.click('[data-action=theme]'); await P.esperar(700)
    o.eq(f'{et} · Armá tu plan · cambió el tema y el campo conserva la coma, en el mismo paso', [await P.ev("()=>S.theme") != tema0, await P.ev("()=>wiz.step"), await valor(P, '#wFund')], [True, 3, '13,000'])
    o.eq(f'{et} · Armá tu plan · sin errores de consola', P.errs, [])
    await P.cerrar()
    # (c) bienvenida: idioma y tema con el monto ya escrito
    P = await en_paso_onb(E, 2)
    await teclear(P, '#onbIn', '520000')
    o.eq(f'{et} · bienvenida · hay botón de idioma y de tema (si no, esta comprobación no mide nada)', [await P.pg.locator('#langPill').count(), await P.pg.locator('[data-action=theme]').count() >= 1], [1, True])
    await P.pg.click('#langPill'); await P.esperar(700)
    o.eq(f'{et} · bienvenida · cambió el idioma y el campo conserva la coma, en el mismo paso', [await P.ev("()=>S.lang"), await P.ev("()=>onbStep"), await valor(P, '#onbIn')], ['en', 2, '520,000'])
    await P.pg.click('[data-action=theme]'); await P.esperar(700)
    o.eq(f'{et} · bienvenida · cambió el tema y el campo conserva la coma, en el mismo paso', [await P.ev("()=>onbStep"), await valor(P, '#onbIn'), await P.ev("()=>onbData.debt")], [2, '520,000', 520000])
    o.eq(f'{et} · bienvenida · sin errores de consola', P.errs, [])
    await P.cerrar()


# ================================================================= «Decidido en el cierre de v7.59» (Wilmer, 8 oct) · A
def tiene_ci(texto, trozo): return trozo.lower() in (texto or '').lower()


CUO2 = [deuda('c1', 'Celular', 'cuotas', 360000, 40000, 5), deuda('c2', 'Zapatos', 'cuotas', 90000, 30000, 20)]
CUO1 = [deuda('c1', 'Celular', 'cuotas', 360000, 40000, 5)]
TARJ_CUO = [deuda('t1', 'Tarjeta', 'card', 60000, 15000, 15, apr=36), CUO2[0]]
TARJ_SOLA = [deuda('t1', 'Tarjeta', 'card', 60000, 15000, 15, apr=36)]
PREST0_CUO = [deuda('l0', 'Prestamo', 'loan', 100000, 10000, 10, apr=0)] + CUO2
# (crítica) dos casos del borde de «solo compras a cuotas»: una tarjeta ya pagada (saldo 0) no es una deuda que quede (6l S 8: «si solo quedan compras a cuotas»), y «Faltan de anotar»
# (la deuda de la bienvenida, onb:true) sí lo es y recibe lo de más aunque haya cuotas (regla 2 de v7.59): con ella la frase de siempre se queda
PAGADA = deuda('t0', 'Tarjeta vieja', 'card', 0, 15000, 15, apr=36)
ONB = deuda('o1', 'Faltan de anotar', 'loan', 500000, 30000, 15, apr=20, onb=True)
PAGADA_CUO2 = [PAGADA] + CUO2
ONB_CUO2 = [ONB] + CUO2
# v7.61 (spec cierre de v7.60, punto 9): «Cuál va primero», sus botones, el ahorro y «¿Por qué este orden?» solo salen si los dos órdenes dan un plan distinto (meses o intereses, redondeados a colones). Con UNA sola deuda con intereses (tarjeta + cuota,
# Faltan de anotar + cuotas) no salen. Este es el control de que SÍ salen: una tarjeta barata y chica, un préstamo caro y grande y una cuota (con ₡100,000 al mes: bola de nieve ₡68,456 de intereses, avalancha ₡66,555; modelo independiente fechaquieta_ref)
TARJ2_CUO = [deuda('t2', 'Tarjeta', 'card', 60000, 15000, 15, apr=10), deuda('l2', 'Prestamo', 'loan', 400000, 20000, 10, apr=36), CUO2[0]]

# la frase de Deudas (#planCard) con plata de más: (deudas, pago al mes) -> lo que dice en cada idioma y lo que NO puede decir
A_FRASES = {
    'es': {
        'dos cuotas': (CUO2, 100000, 'Pagás ₡100,000 al mes: ₡30,000 más que tus pagos.', ['Eso de más va a una sola deuda a la vez', 'baja tu deuda más rápido']),
        'una cuota': (CUO1, 100000, 'Pagás ₡100,000 al mes: ₡60,000 más que tu cuota.', ['Eso de más baja tu deuda más rápido', 'va a una sola deuda a la vez']),
        'tarjeta pagada + dos cuotas': (PAGADA_CUO2, 100000, 'Pagás ₡100,000 al mes: ₡30,000 más que tus pagos.', ['Eso de más va a una sola deuda a la vez', 'baja tu deuda más rápido']),
    },
    'en': {
        'dos cuotas': (CUO2, 100000, 'You pay ₡100,000 a month: ₡30,000 more than your payments.', ['goes to one debt at a time', 'pays your debt down faster']),
        'una cuota': (CUO1, 100000, 'You pay ₡100,000 a month: ₡60,000 more than your installment.', ['pays your debt down faster', 'goes to one debt at a time']),
        'tarjeta pagada + dos cuotas': (PAGADA_CUO2, 100000, 'You pay ₡100,000 a month: ₡30,000 more than your payments.', ['goes to one debt at a time', 'pays your debt down faster']),
    },
}
# controles: con alguna deuda que sí recibe lo de más la frase de siempre se queda (A solo cambia el caso «solo compras a cuotas»)
A_CONTROLES = {
    'es': {
        'tarjeta + cuota': (TARJ_CUO, 100000, 'Pagás ₡100,000 al mes: ₡45,000 más que tus pagos. Eso de más va a una sola deuda a la vez.'),
        'préstamo al 0 % + dos cuotas': (PREST0_CUO, 200000, 'Pagás ₡200,000 al mes: ₡120,000 más que tus pagos. Eso de más va a una sola deuda a la vez.'),
        'una tarjeta': (TARJ_SOLA, 100000, 'Pagás ₡100,000 al mes: ₡85,000 más que tu mínimo. Eso de más baja tu deuda más rápido.'),
        'Faltan de anotar + dos cuotas': (ONB_CUO2, 200000, 'Eso de más va a una sola deuda a la vez.'),
    },
    'en': {
        'tarjeta + cuota': (TARJ_CUO, 100000, 'You pay ₡100,000 a month: ₡45,000 more than your payments. What you add on top goes to one debt at a time.'),
        'préstamo al 0 % + dos cuotas': (PREST0_CUO, 200000, 'You pay ₡200,000 a month: ₡120,000 more than your payments. What you add on top goes to one debt at a time.'),
        'una tarjeta': (TARJ_SOLA, 100000, 'You pay ₡100,000 a month: ₡85,000 more than your minimum payment. What you add on top pays your debt down faster.'),
        'Faltan de anotar + dos cuotas': (ONB_CUO2, 200000, 'What you add on top goes to one debt at a time.'),
    },
}


# v8 (spec 6v8.1 fila 31): con «El camino a casa» el párrafo «Pagás…» queda en la página con .rc-fuera (escondido a propósito); se lee su textContent
PAGAS_V8_JS = r"""()=>{const L=s=>(s||'').replace(/\s+/g,' ').trim(),c=document.querySelector('#planCard'),p=document.querySelector('#planHead>p.body'),r=document.querySelector('#view .rc-ruta');
return {vis:c?L(c.innerText):'',fuera:(r&&p&&p.classList.contains('rc-fuera'))?L(p.textContent):null}}"""


async def texto_pagas(P):
    """v8 (spec 6v8.1 fila 31): (texto donde buscar «Pagás…», texto donde no puede estar lo prohibido). Sin camino (v7.114) los dos son el innerText de #planCard, como antes."""
    r = await P.ev(PAGAS_V8_JS)
    vis, fuera = limpio(r['vis']), r['fuera']
    if fuera is None: return vis, vis
    fuera = limpio(fuera); return fuera, vis + ' ' + fuera


# v8 (spec 6v8.1 fila 31): «Lo de más va a X.» queda en #planOrder dentro de span.rc-fuera.rc-va-a; se lee el textContent y, con camino, la parada resaltada .rc-va
ORDEN_V8_JS = r"""(q)=>{const L=s=>(s||'').replace(/\s+/g,' ').trim(),e=document.querySelector(q),r=document.querySelector('#view .rc-ruta');
return {txt:e?L(e.textContent):'',va:r?[...r.querySelectorAll('.rc-va')].map(x=>L((x.querySelector('.rc-nombre')||x.querySelector('.name')||x).textContent)):null}}"""


async def orden_v8(P, o, rot, va, sel='#planOrder'):
    """v8 (spec 6v8.1 fila 31): el texto entero de #planOrder (textContent) y, si hay camino, que la parada resaltada nombre la misma deuda que «Lo de más va a {va}» (sin lo de más: ninguna resaltada)."""
    r = await P.ev(ORDEN_V8_JS, sel)
    if r['va'] is not None:
        o.eq(f'{rot} · el camino resalta la misma deuda (.rc-va)', sorted(r['va']), sorted([va] if va else []))
    return limpio(r['txt'])


@caso('a-01', 'Decidido 8 oct (A) · Deudas con SOLO compras a cuotas y plata de más: la frase de Tu plan dice solo lo cierto («Pagás ₡100,000 al mes: ₡30,000 más que tus pagos.») y ya no «Eso de más va a una sola deuda a la vez» ni «baja tu deuda más rápido»; con una deuda que sí recibe lo de más la frase de siempre se queda')
async def a_01(E, o):
    for lang in ('es', 'en'):
        for W in (390, 320):
            for nombre, (ds, presu, frase, prohibidas) in A_FRASES[lang].items():
                P = await E.nueva(estado(ds, budget=presu), lang=lang, W=W)
                await P.ir('debts'); tx, tx_todo = await texto_pagas(P)   # v8 (spec 6v8.1 fila 31): con camino, el textContent del «Pagás…» escondido; lo prohibido, en lo visible y en él
                o.tiene(f'{lang}/{W} · {nombre} · la parte cierta', tx, frase)
                for p in prohibidas: o.no_tiene(f'{lang}/{W} · {nombre} · lo que ya no es cierto', tx_todo, p)
                await P.cerrar()
            for nombre, (ds, presu, frase) in A_CONTROLES[lang].items():
                P = await E.nueva(estado(ds, budget=presu), lang=lang, W=W)
                await P.ir('debts')
                o.tiene(f'{lang}/{W} · control · {nombre} · la frase de siempre', (await texto_pagas(P))[0], frase)   # v8 (spec 6v8.1 fila 31): con camino, el textContent del «Pagás…» escondido
                await P.cerrar()


@caso('a-02', 'Decidido 8 oct (A) · Deudas con SOLO compras a cuotas y plata de más: se esconde «Cuál va primero» con sus dos botones (La más pequeña / La más cara primero); con una tarjeta y cuotas se queda')
async def a_02(E, o):
    rotulo = {'es': ('cuál va primero', 'La más pequeña primero'), 'en': ('which goes first', 'Smallest first')}
    for lang in ('es', 'en'):
        for W in (390, 320):
            for nombre, (ds, presu) in (('dos cuotas', (CUO2, 100000)), ('una cuota', (CUO1, 100000)), ('tarjeta pagada + dos cuotas', (PAGADA_CUO2, 100000))):
                P = await E.nueva(estado(ds, budget=presu), lang=lang, W=W)
                await P.ir('debts'); tx = await P.texto('#planCard')
                o.si(f'{lang}/{W} · {nombre} · no sale «{rotulo[lang][0]}»', not tiene_ci(tx, rotulo[lang][0]), tx[:200])
                o.eq(f'{lang}/{W} · {nombre} · no salen los botones de orden', await P.ev("()=>[...document.querySelectorAll('#planCard [data-action=method]')].filter(b=>b.offsetParent!==null).length"), 0)
                o.si(f'{lang}/{W} · {nombre} · no sale «{rotulo[lang][1]}»', not tiene_ci(tx, rotulo[lang][1]), tx[:200])
                o.si(f'{lang}/{W} · {nombre} · la tarjeta sigue entera (control: cambiar mi pago)', await P.pg.locator('#planCard [data-action=budget], #view .rc-acciones [data-action=budget]').count() == 1)
                await P.cerrar()
            # v7.61 (spec cierre de v7.60, punto 9): con UNA sola deuda con intereses (tarjeta + cuota, Faltan de anotar + cuotas) los dos órdenes dan el mismo plan: antes los controles pedían «Cuál va primero» y los dos botones; ahora no salen.
            # El control de que SÍ salen (dos deudas con intereses y una cuota, planes distintos) es el tercero
            for nombre, ds, presu, sale in (('tarjeta + cuota', TARJ_CUO, 100000, False), ('Faltan de anotar + dos cuotas', ONB_CUO2, 200000, False), ('dos con intereses + cuota (planes distintos)', TARJ2_CUO, 100000, True)):
                P = await E.nueva(estado(ds, budget=presu), lang=lang, W=W)
                await P.ir('debts'); tx = await P.texto('#planCard')
                o.si(f'{lang}/{W} · control · {nombre} · {"sigue" if sale else "no sale"} «{rotulo[lang][0]}»', tiene_ci(tx, rotulo[lang][0]) == sale, tx[:200])
                o.eq(f'{lang}/{W} · control · {nombre} · {"siguen" if sale else "no salen"} los dos botones de orden', await P.ev("()=>[...document.querySelectorAll('#planCard [data-action=method]')].filter(b=>b.offsetParent!==null).length"), 2 if sale else 0)
                await P.cerrar()


@caso('a-02b', 'Decidido 8 oct (A, versión recomendada en CIERRE.md: «se esconde “Cuál va primero” y “¿Por qué este orden?”») · con solo compras a cuotas y plata de más tampoco sale la puerta «¿Por qué este orden?»; lo cierto («Tus compras a cuotas no cobran intereses: se terminan solas, con su cuota.») se queda')
async def a_02b(E, o):
    T9 = {'es': 'Tus compras a cuotas no cobran intereses: se terminan solas, con su cuota.', 'en': 'Your installment purchases charge no interest: they end on their own, with their installment.'}
    for lang in ('es', 'en'):
        P = await E.nueva(estado(CUO2, budget=100000), lang=lang)
        await P.ir('debts')
        o.eq(f'{lang} · dos cuotas · no sale la puerta de “por qué este orden”', await P.ev("()=>[...document.querySelectorAll('#planCard [data-action=method-info]')].filter(b=>b.offsetParent!==null).length"), 0)
        o.tiene(f'{lang} · dos cuotas · lo cierto se queda (T9)', await P.texto('#planCard'), T9[lang])
        await P.cerrar()
        # v7.61 (spec cierre de v7.60, punto 9): con UNA sola deuda con intereses (tarjeta + cuota) la puerta ya no sale; con dos deudas con intereses que dan planes distintos, sí
        P = await E.nueva(estado(TARJ_CUO, budget=100000), lang=lang)
        await P.ir('debts')
        o.eq(f'{lang} · control · tarjeta + cuota · una sola con intereses: la puerta no sale', await P.ev("()=>[...document.querySelectorAll('#planCard [data-action=method-info]')].filter(b=>b.offsetParent!==null).length"), 0)
        await P.cerrar()
        P = await E.nueva(estado(TARJ2_CUO, budget=100000), lang=lang)
        await P.ir('debts')
        o.eq(f'{lang} · control · dos con intereses + cuota (planes distintos) · la puerta sigue', await P.ev("()=>[...document.querySelectorAll('#planCard [data-action=method-info]')].filter(b=>b.offsetParent!==null).length"), 1)
        await P.cerrar()


PREGUNTA_WIZ = {'es': '¿Cuánto más podés pagar', 'en': 'How much more can you pay'}


async def recorrer_wizard(P, o, et, lang, hasta=5):
    """Abre «Revisar mi plan paso a paso» en Deudas y avanza paso a paso hasta el 5. Devuelve, por paso visto, (paso, hay #wBudget, texto)."""
    await P.ir('debts')
    await P.pg.click('#planCard [data-action=wiz-open], #view .rc-acciones [data-action=wiz-open]'); await P.esperar(500)
    vistos = []
    for _ in range(9):
        st = await P.ev("()=>wiz?wiz.step:null")
        tx = await P.texto('.wiz')
        vistos.append((st, await P.ev("()=>[...document.querySelectorAll('#wBudget')].filter(b=>b.offsetParent!==null).length"), tx))
        if st == hasta: break
        if await P.pg.locator('.wiz [data-action=wiz-choose]').count(): await P.pg.click('.wiz [data-action=wiz-choose]')
        else: await P.pg.click('.wiz [data-action=wiz-next]')
        await P.esperar(450)
    return vistos


HAY_PREGUNTA = "()=>[...document.querySelectorAll('#wBudget')].filter(b=>b.offsetParent!==null).length"


async def sin_pregunta(P, lang, tx):
    """True si la pantalla de Armá tu plan no pregunta cuánto más se puede pagar (ni el texto ni el campo #wBudget)."""
    return (not tiene_ci(tx, PREGUNTA_WIZ[lang])) and await P.ev(HAY_PREGUNTA) == 0


@caso('a-03', 'Decidido 8 oct (A) · Armá tu plan (desde Deudas) con SOLO compras a cuotas (y plata de más): no pregunta «¿Cuánto más podés pagar cada mes?» ni va hacia delante ni hacia atrás; llega al paso 5; vale con una cuota y con una tarjeta ya pagada. Con una tarjeta, o con «Faltan de anotar», y cuotas sí pregunta (controles)')
async def a_03(E, o):
    for lang in ('es', 'en'):
        for W in (390, 320):
            et = f'{lang}/{W}'
            for nombre, ds in (('solo cuotas', CUO2), ('una cuota', CUO1), ('tarjeta pagada + cuotas', PAGADA_CUO2)):
                if W == 320 and nombre != 'solo cuotas': continue
                P = await E.nueva(estado(ds, budget=100000), lang=lang, W=W)
                vistos = await recorrer_wizard(P, o, et, lang)
                o.eq(f'{et} · {nombre} · llegó al paso 5', vistos[-1][0], 5)
                o.eq(f'{et} · {nombre} · en ningún paso hubo campo de “lo de más” (#wBudget)', [v[0] for v in vistos if v[1]], [])
                o.eq(f'{et} · {nombre} · en ningún paso se pregunta “{PREGUNTA_WIZ[lang]}”', [v[0] for v in vistos if tiene_ci(v[2], PREGUNTA_WIZ[lang])], [])
                # hacia atrás: desde el paso 5 el “Atrás” no cae en la pregunta
                await P.pg.click('.wiz [data-action=wiz-back]'); await P.esperar(450)
                for _ in range(6):
                    tx = await P.texto('.wiz')
                    o.si(f'{et} · {nombre} · hacia atrás no sale la pregunta', await sin_pregunta(P, lang, tx), tx[:160])
                    if await P.ev("()=>wiz.step") <= 1: break
                    await P.pg.click('.wiz [data-action=wiz-back]'); await P.esperar(450)
                await P.cerrar()
            # (crítica) el «Cambiar» del paso 5 que existe de verdad es `wiz-more5` (junto a «Lo de más»); `wiz-to-pay`, que la versión anterior de esta prueba buscaba, no lo pinta ninguna plantilla de la base
            # y la rama quedaba vacía. El spec no dice si esa fila se queda con solo cuotas; lo que sí dice es que no se pregunta “¿Cuánto más podés pagar?”: tocarlo no puede llevar al paso 2 ni mostrarla
            P = await E.nueva(estado(CUO2, budget=100000), lang=lang, W=W)
            await recorrer_wizard(P, o, et, lang)
            n = await P.pg.locator('.wiz [data-action=wiz-more5]').count()
            if n:
                await P.pg.click('.wiz [data-action=wiz-more5]'); await P.esperar(450)
                tx = await P.texto('.wiz')
                o.eq(f'{et} · solo cuotas · tocar el “Cambiar” de “Lo de más” del paso 5 no lleva al paso 2', await P.ev("()=>wiz.step"), 5)
                o.si(f'{et} · solo cuotas · tocar el “Cambiar” de “Lo de más” no muestra la pregunta', await sin_pregunta(P, lang, tx), tx[:160])
            else:
                o.si(f'{et} · solo cuotas · el paso 5 no ofrece “Cambiar” lo de más (el spec no lo pide ni lo prohíbe)', True)
            await P.cerrar()
            # controles: con una tarjeta (o con “Faltan de anotar”) y una compra a cuotas sí pregunta, en el paso 2 y en ningún otro
            for nombre, ds, presu in (('tarjeta + cuota', TARJ_CUO, 100000), ('Faltan de anotar + dos cuotas', ONB_CUO2, 200000)):
                P = await E.nueva(estado(ds, budget=presu), lang=lang, W=W)
                vistos = await recorrer_wizard(P, o, et, lang)
                o.eq(f'{et} · control · {nombre} · sí hay campo de “lo de más”', [v[0] for v in vistos if v[1]], [2])
                o.eq(f'{et} · control · {nombre} · la pregunta sale en el paso 2', [v[0] for v in vistos if tiene_ci(v[2], PREGUNTA_WIZ[lang])], [2])
                await P.cerrar()


async def wiz_desde_cero(P, tipo, campos):
    """Armá tu plan de una persona nueva (nada guardado, plan sin hacer): abre, elige el tipo y escribe los campos del paso 1. Devuelve los números de paso que va viendo hasta salir del 1."""
    await P.ir('debts')
    await P.pg.click('#view [data-action=wiz-open]'); await P.esperar(500)
    if await P.ev("()=>wiz&&wiz.step===0"): await P.pg.click('.wiz [data-action=wiz-next]'); await P.esperar(450)
    await P.pg.click(f'#wType [data-v={tipo}]'); await P.esperar(250)
    await P.pg.fill('#wName', 'Mi deuda')
    for id_, v in campos: await teclear(P, '#' + id_, v)
    await P.pg.click('.wiz [data-action=wiz-next]'); await P.esperar(500)


@caso('a-03b', 'Decidido 8 oct (A) · Armá tu plan de una persona nueva (nada guardado): si lo único que anotó es una compra a cuotas, el paso 2 no pregunta «¿Cuánto más podés pagar?» (va del 1 al 3, y “Atrás” del 3 vuelve al 1) y el plan se puede terminar; con una tarjeta sí pregunta')
async def a_03b(E, o):
    for lang in ('es', 'en'):
        et = f'{lang}/390'
        P = await E.nueva(estado([], planDone=False, payday=24, budget=0), lang=lang)
        await wiz_desde_cero(P, 'cuotas', (('wMin', '40000'), ('wLeft', '9'), ('wDue', '5')))
        tx = await P.texto('.wiz')
        o.eq(f'{et} · nueva · solo una cuota · del paso 1 se pasa al 3', await P.ev("()=>wiz.step"), 3)
        o.si(f'{et} · nueva · solo una cuota · no pregunta “{PREGUNTA_WIZ[lang]}”', await sin_pregunta(P, lang, tx), tx[:160])
        await P.pg.click('.wiz [data-action=wiz-back]'); await P.esperar(450)
        o.eq(f'{et} · nueva · solo una cuota · “Atrás” del paso 3 vuelve al 1', await P.ev("()=>wiz.step"), 1)
        await P.pg.click('.wiz [data-action=wiz-next]'); await P.esperar(450)
        for _ in range(3):
            if await P.ev("()=>wiz.step") == 5: break
            if await P.pg.locator('.wiz [data-action=wiz-choose]').count(): await P.pg.click('.wiz [data-action=wiz-choose]')
            else: await P.pg.click('.wiz [data-action=wiz-next]')
            await P.esperar(450)
        o.eq(f'{et} · nueva · solo una cuota · llega al paso 5', await P.ev("()=>wiz.step"), 5)
        await terminar_wiz(P)
        o.eq(f'{et} · nueva · solo una cuota · se guardó la compra a cuotas y el plan quedó hecho', await P.ev("()=>({n:S.debts.length,t:S.debts[0]&&S.debts[0].type,done:S.planDone})"), {'n': 1, 't': 'cuotas', 'done': True})
        o.eq(f'{et} · nueva · solo una cuota · sin errores de consola', P.errs, [])
        await P.cerrar()
        # control: con una tarjeta el paso 2 sí pregunta
        P = await E.nueva(estado([], planDone=False, payday=24, budget=0), lang=lang)
        await wiz_desde_cero(P, 'card', (('wBal', '200000'), ('wApr', '36'), ('wMin', '15000'), ('wDue', '10')))
        tx = await P.texto('.wiz')
        o.eq(f'{et} · control · nueva · una tarjeta · el paso 1 va al 2', await P.ev("()=>wiz.step"), 2)
        o.si(f'{et} · control · nueva · una tarjeta · pregunta “{PREGUNTA_WIZ[lang]}”', not await sin_pregunta(P, lang, tx), tx[:160])
        await P.cerrar()


# ================================================================= «Decidido en el cierre de v7.59» · C
def prest0(bal, mn, **k):
    d = deuda('l0', 'Prestamo', 'loan', bal, mn, 10, apr=0); d.update(k); return d


C_FRASE = {'es': 'Primero Prestamo. Ninguna cobra intereses.', 'en': 'First Prestamo. None charge interest.'}   # cierre de v7.60 (D2, 8 oct): sin «la más pequeña» / «the smallest» (era falso si el préstamo es mayor que las cuotas); antes: «Primero Prestamo, la más pequeña. Ninguna cobra intereses.»


@caso('c-01', 'Decidido 8 oct (C, cambiada por D2 del cierre de v7.60 y por el punto 9, v7.61) · Tu plan con un préstamo al 0 % y compras a cuotas ya no dice «Primero {name}. Ninguna cobra intereses.»: dice «Lo de más va a {name}.» (si hay de más), cuándo terminás y la nota de las cuotas (préstamo chico o grande, una o dos compras, con o sin plata de más); con intereses de verdad o sin compras a cuotas igual, sin el porqué')
async def c_01(E, o):
    variantes = (('préstamo chico + 2 cuotas', [prest0(100000, 10000)] + CUO2, 200000), ('préstamo más grande que las cuotas', [prest0(900000, 30000)] + CUO2, 200000),
                 ('préstamo + 1 cuota', [prest0(100000, 10000)] + CUO1, 200000), ('préstamo + 2 cuotas, sin plata de más', [prest0(100000, 10000)] + CUO2, 80000))
    for lang in ('es', 'en'):
        for W in (390, 320):
            et = f'{lang}/{W}'
            for nombre, ds, presu in variantes:
                P = await E.nueva(estado(ds, budget=presu), lang=lang, W=W)
                await P.ir('debts')
                # v7.61 (spec cierre de v7.60, punto 9): antes «Primero Prestamo. Ninguna cobra intereses.»; ahora a quién va lo de más (si hay), cuándo terminás (modelo independiente) y la nota de las cuotas; ya no dice «Primero» ni «Ninguna cobra»
                va_ = None if presu == 80000 else 'Prestamo'
                o.eq(f'{et} · {nombre} · la frase de Tu plan', await orden_v8(P, o, f'{et} · {nombre}', va_), linea_plan(ds, presu, lang, va=va_))   # v8 (spec 6v8.1 fila 31): textContent de #planOrder y la parada resaltada
                o.no_tiene(f'{et} · {nombre} · la frase de antes ya no está', await P.texto('#planCard'), C_FRASE[lang])
                await P.cerrar()
            # el nombre es del usuario: va con esc() (regla 6 de CLAUDE.md)
            P = await E.nueva(estado([prest0(100000, 10000, name='<i>Préstamo</i> & Co')] + CUO2, budget=200000), lang=lang, W=W)
            await P.ir('debts')
            esperada = linea_plan([prest0(100000, 10000)] + CUO2, 200000, lang, va='<i>Préstamo</i> & Co')   # v7.61 (spec cierre de v7.60, punto 9): el nombre sale ahora en «Lo de más va a {name}.», con esc()
            o.eq(f'{et} · el nombre se escapa (sin HTML)', [await orden_v8(P, o, f'{et} · el nombre se escapa', '<i>Préstamo</i> & Co'), await P.ev("()=>document.querySelectorAll('#planOrder i').length")], [esperada, 0])   # v8 (spec 6v8.1 fila 31): textContent de #planOrder y la parada resaltada
            await P.cerrar()
            # controles: ninguna de estas es “un préstamo al 0 % y compras a cuotas”
            P = await E.nueva(estado(TARJ_CUO, budget=100000), lang=lang, W=W)
            await P.ir('debts'); tx = await orden_v8(P, o, f'{et} · control · tarjeta al 36 % + cuota', 'Tarjeta')   # v8 (spec 6v8.1 fila 31): textContent de #planOrder y la parada resaltada
            o.eq(f'{et} · control · tarjeta al 36 % + cuota · a quién va lo de más (antes «Primero Tarjeta, la única que cobra intereses.»)', tx, linea_plan(TARJ_CUO, 100000, lang, va='Tarjeta'))
            o.no_tiene(f'{et} · control · tarjeta al 36 % + cuota · no dice que ninguna cobra', tx, 'Ninguna cobra intereses' if lang == 'es' else 'None charge interest')
            await P.cerrar()
            P = await E.nueva(estado([deuda('l2', 'Prestamo', 'loan', 100000, 10000, 10, apr=10)] + CUO2, budget=200000), lang=lang, W=W)
            await P.ir('debts'); tx = await orden_v8(P, o, f'{et} · control · préstamo al 10 % + cuotas', 'Prestamo')   # v8 (spec 6v8.1 fila 31): textContent de #planOrder y la parada resaltada
            o.eq(f'{et} · control · préstamo al 10 % + cuotas · a quién va lo de más (antes «Primero Prestamo, la única que cobra intereses.»)', tx, linea_plan([deuda('l2', 'Prestamo', 'loan', 100000, 10000, 10, apr=10)] + CUO2, 200000, lang, va='Prestamo'))
            o.no_tiene(f'{et} · control · préstamo al 10 % + cuotas · no dice que ninguna cobra', tx, 'Ninguna cobra intereses' if lang == 'es' else 'None charge interest')
            await P.cerrar()
            P = await E.nueva(estado([prest0(100000, 10000), deuda('l1', 'Otro', 'loan', 50000, 5000, 12, apr=0)], budget=50000), lang=lang, W=W)
            await P.ir('debts'); tx = await orden_v8(P, o, f'{et} · control · dos préstamos al 0 % sin cuotas', 'Otro')   # v8 (spec 6v8.1 fila 31): textContent de #planOrder y la parada resaltada
            o.eq(f'{et} · control · dos préstamos al 0 % sin cuotas · a quién va lo de más (antes «Primero Otro, la más pequeña.»)', tx, linea_plan([prest0(100000, 10000), deuda('l1', 'Otro', 'loan', 50000, 5000, 12, apr=0)], 50000, lang, va='Otro', cuotas=False))
            o.no_tiene(f'{et} · control · dos préstamos al 0 % sin cuotas · sin la frase nueva', tx, 'Ninguna cobra intereses' if lang == 'es' else 'None charge interest')
            await P.cerrar()


# ================================================================= «Decidido en el cierre de v7.59» · `.btn` con text-align:center
async def estilos_btn(P):
    """Todos los `.btn` visibles: (texto, text-align calculado).
    v8 (corredor, 6v8.1 fila 2 y 6v8.4 «Un solo botón albaricoque por pantalla»; v8/css/01-corredor.css): los botones de cada bloque son filas de acción,
    a la izquierda y con su flecha «›» (::after). Esas filas no se cuentan; todo otro `.btn` sigue teniendo que ir centrado."""
    return await P.ev("""()=>[...document.querySelectorAll('.btn')].filter(b=>b.offsetParent!==null&&b.getBoundingClientRect().width>0&&!/\u203a/.test(getComputedStyle(b,'::after').content)).map(b=>[(b.innerText||'').replace(/\\s+/g,' ').trim().slice(0,40),getComputedStyle(b).textAlign])""")


async def desvio_lineas(P, sel):
    """Para el botón `sel`: el desvío (px) del centro de cada línea de su texto respecto del centro del botón. Lista vacía si no hay botón."""
    return await P.ev("""(q)=>{const b=document.querySelector(q);if(!b)return null;const r=document.createRange();r.selectNodeContents(b);const bb=b.getBoundingClientRect(),cb=(bb.left+bb.right)/2;
      const lineas={};for(const c of r.getClientRects()){if(c.width<1)continue;const k=Math.round(c.top/4);const L=lineas[k]||(lineas[k]={l:1e9,r:-1e9});L.l=Math.min(L.l,c.left);L.r=Math.max(L.r,c.right);}
      return Object.values(lineas).map(L=>Math.round(((L.l+L.r)/2-cb)*10)/10);}""", sel)


@caso('b-01', 'Decidido 8 oct (`.btn` lleva `text-align:center`) · todos los botones `.btn` de Hoy, Deudas, Tu plata, Progreso, las hojas y Armá tu plan tienen text-align center, y un botón cuyo texto se parte en varias líneas (incluido «Revisar mi plan paso a paso» a 320 px) deja cada línea centrada')
async def b_01(E, o):
    for lang in ('es', 'en'):
        for W in (320, 390):
            et = f'{lang}/{W}'
            P = await E.nueva(estado_rico(), lang=lang, W=W)
            malos = []
            async def barrer(nombre):
                for texto, ta in await estilos_btn(P):
                    if ta != 'center': malos.append(f'{nombre}: «{texto}» = {ta}')
            for tab in ('today', 'debts', 'savings', 'progress'):
                await P.ir(tab); await barrer(tab)
            for nombre, js in (('Ya pagué', "()=>{shPay('t1',140000);document.querySelectorAll('#sheet details').forEach(x=>x.open=true)}"), ('Deuda', "()=>shDebt('t1')"), ('Cuánto pago al mes', "()=>shBudget()"), ('¿Y si…?', "()=>shWhatIf('extra')"),
                               ('Pago extra', "()=>shExtra()"), ('Compras a cuotas', "()=>shCuotas()")):
                await P.ir('debts'); await abrir(P, js, 600); await barrer('hoja ' + nombre); await P.cerrar_hojas()
            await abrir(P, "()=>shSettings()", 700); await barrer('Ajustes'); await P.ev("()=>setClose()"); await P.esperar(500)
            await P.ir('debts')
            await P.pg.click('#planCard [data-action=wiz-open], #view .rc-acciones [data-action=wiz-open]'); await P.esperar(500)
            for _ in range(7):
                await barrer(f'Armá tu plan paso {await P.ev("()=>wiz?wiz.step:null")}')
                if await P.ev("()=>wiz.step") == 5: break
                if await P.pg.locator('.wiz [data-action=wiz-choose]').count(): await P.pg.click('.wiz [data-action=wiz-choose]')
                else: await P.pg.click('.wiz [data-action=wiz-next]')
                await P.esperar(450)
            o.eq(f'{et} · botones .btn que no tienen text-align:center', malos[:8], [])
            await P.cerrar()
            # un botón que se parte en varias líneas deja cada línea centrada (se arma uno con texto largo para no depender de cómo cae el texto de hoy)
            P = await E.nueva(estado_rico(), lang=lang, W=W)
            await P.ir('debts')
            largo = 'Revisar mi plan paso a paso, con un texto largo que se parte en varias líneas' if lang == 'es' else 'Review my plan step by step, with a long text that splits into several lines'
            await P.ev("""(t)=>{const b=document.createElement('button');b.id='btnLargo';b.className='btn soft wide';b.textContent=t;document.querySelector('#planCard').appendChild(b)}""", largo)
            d = await desvio_lineas(P, '#btnLargo')
            o.si(f'{et} · el botón de prueba sí se parte en 2 o más líneas (si no, esta comprobación no mide nada)', d is not None and len(d) >= 2, d)
            o.si(f'{et} · cada línea del botón largo queda centrada (desvíos en px: {d})', bool(d) and all(abs(x) <= 1.5 for x in d), d)
            nombre_real = 'Revisar mi plan paso a paso' if lang == 'es' else 'Review my plan step by step'
            # v8 (spec 6v8.1 fila 31): las acciones de Tu plan pasaron a section.rc-acciones, debajo de #planCard
            real = await P.ev("""(n)=>{const b=[...document.querySelectorAll('#planCard .btn, #view .rc-acciones .btn')].find(x=>x.innerText.trim()===n);if(!b)return null;b.id='btnReal';return true}""", nombre_real)
            o.eq(f'{et} · el botón «{nombre_real}» existe en Tu plan', real, True)
            # v8 (corredor): «Revisar mi plan paso a paso» es una fila de acción: a la izquierda, con su «›». Antes: cada línea centrada
            fila = await P.ev("""()=>{const b=document.getElementById('btnReal');if(!b)return null;const cs=getComputedStyle(b);return [cs.textAlign,/\u203a/.test(getComputedStyle(b,'::after').content)]}""")
            o.eq(f'{et} · «{nombre_real}» es una fila de acción (a la izquierda y con «›»)', fila, ['left', True])
            await P.cerrar()


# ================================================================= caché (regla 3 de CLAUDE.md; 6l U «Orden de construcción», fila v7.60)
@caso('s-01', 'Regla 3 · app/sw.js sube el caché a homecoming-v7.112 (spec 6bj; antes v7.110, spec 6bi; antes v7.109, spec 6bh; antes v7.107, spec 6be; antes v7.104, spec 6bd; antes v7.103, spec 6bc; antes v7.102, spec 6bb; antes v7.101, spec 6ba; antes v7.100, spec 6az; antes v7.99, spec 6ay; antes v7.98, spec 6av; antes v7.97, spec 6an.5; antes v7.96, spec 6as; antes v7.95, spec 6an; antes v7.94, spec 6al; antes v7.93, spec 6ak; antes v7.91, spec 6ai; antes v7.90, spec 6ah; antes v7.89, spec 6ac; antes v7.88, spec 6ag; v7.87, spec 6ad; v7.86, spec 6af; v7.85, spec 6ab.2; antes v7.84, spec 6aa; antes v7.83.1, spec 6z.3; y solo uno)', pantalla=False)
async def s_01(E, o):
    sw = open(os.path.join(CARPETA, 'sw.js'), encoding='utf8').read()
    nombres = re.findall(r"const CACHE='([^']+)'", sw)
    appv = re.search(r"const APP_V='([^']+)'", open(os.path.join(CARPETA, 'index.html'), encoding='utf8').read()).group(1)
    o.eq('sw.js · el nombre del caché', nombres, ['homecoming-v' + appv])   # regla 3: APP_V y la caché coinciden; los nombres v7.N y v8.N son válidos
    from cache_hoy import CACHE_HOY
    o.eq('sw.js · el nombre fijo de cache_hoy.py', nombres, [CACHE_HOY])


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
                    tr = [l.strip() for l in traceback.format_exc().splitlines() if 'v760test' in l][-2:]
                    caida += ' @ ' + ' | '.join(tr)
                    if os.environ.get('DEBUG'): traceback.print_exc()
                await E.cerrar_todo()
                est = 'EXCEPCION' if caida else ('FALLA' if o.mal else 'PASA')
                res.append((motor, id_, est, o, caida, ctl))
                print(f'{est:9} [{motor}] {id_} · {nombre[:150]}  ({o.n} comprobaciones, {time.time()-t1:.0f}s)')
                tope = int(os.environ.get('MAX', '6'))
                for m in o.mal[:tope]: print('            - ' + m)
                if len(o.mal) > tope: print(f'            … y {len(o.mal)-tope} más (MAX=100 las muestra todas)')
                if caida: print('            ! ' + caida)
                sys.stdout.flush()
        for b in nav.values(): await b.close()
    por = {}
    for m, i, e, o, c, ctl in res: por[e] = por.get(e, 0) + 1
    print(f'\nRESUMEN: {por} en {time.time()-t0:.0f}s · app: {CARPETA}')
    return 1 if (por.get('FALLA') or por.get('EXCEPCION')) else 0


if __name__ == '__main__':
    rc = asyncio.run(principal())
    assert rc == 0, 'v760test: hay casos que fallan (ver arriba)'
