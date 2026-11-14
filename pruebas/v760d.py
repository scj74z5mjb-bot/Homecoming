# v760d.py · cierre de la segunda tanda de v7.60 (12 oct): lo que encontraron el adversario, el revisor de entrega y el revisor de pantallas y no necesita decisión de Wilmer.
# Un id por hallazgo:
#   x1 · H10  un dato guardado con 3 decimales («99.999», de un archivo o un respaldo) se leía ×1000 al abrir y guardar sin tocar (regla 8 de M)
#   x2 · H8   teclear dentro de los céntimos de un dato metía el número y perdía el último céntimo (regla 3 de M: un tercer número después del punto no entra)
#   x3 · H9   seleccionar todo y teclear «.505» sobre un campo con céntimos dejaba «0.50» (regla 3: si se escribe todo de nuevo, vuelve P8 b)
#   x4 · H6a  paso 5 de Armá tu plan: «Ahí los {min} que le pagabas pasan a {next}» nombra la deuda que el motor de verdad le da esa plata
#   x5 · H6b  «Faltan de anotar» con compras a cuotas: el paso 5 dice que el plan empieza por la deuda que recibe lo de más según el motor, como Deudas
#   x6 · pantalla: paso 5 con solo compras a cuotas, el recibo a 20 px de «Así arrancás» (D1 se llevó el espacio con la frase escondida)
#   x8 · margenestest.py y botonestest.py llegan de verdad al paso 5 de Armá tu plan
# Cada caso falla con b4fff4e (la punta de la tanda) por un valor, no por una excepción. Usa assert: sale con código 1 si algo falla.
# Escrita por quien arregla (cierre); los casos salen de los guiones del adversario (adv/g: dec3.py, rtw.py, r3x.py, misc2.py, sweep.py) y del informe del revisor de pantallas.
# No comprobado en iPhone, Safari ni en un teclado real (el WebKit de Playwright en Linux no es Safari).
#
# Uso:  CHROME=/ruta/chromium python v760d.py [carpeta-de-la-app]    (sin argumento: ../app)
#       SOLO=x2-01 python v760d.py      (los casos cuyo id contiene el texto; coma para varios)
#       MOTORES=chromium,webkit         (por defecto los dos; los casos de pantalla y de motor corren solo en chromium)
# Reloj fijo: sábado 3 de octubre de 2026, 10:00 (-06:00). Puertos al azar entre 20000 y 60000. Un navegador a la vez.
from mesesref import fin_estado
import asyncio, functools, json, os, random, re, socket, subprocess, sys, threading, traceback
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
_arg = sys.argv[1] if len(sys.argv) > 1 else os.environ.get('APP')
CARPETA = os.path.abspath(_arg) if _arg else os.path.join(AQUI, '..', 'app')
if CARPETA.endswith('.html'): CARPETA = os.path.dirname(CARPETA)
CHROME = os.environ.get('CHROME') or ('/opt/pw-browsers/chromium-1194/chrome-linux/chrome' if os.path.exists('/opt/pw-browsers/chromium-1194/chrome-linux/chrome') else None)
RELOJ = '2026-10-03T10:00:00-06:00'
KEY = re.search(r"const KEY='([^']+)'", open(os.path.join(CARPETA, 'index.html'), encoding='utf8').read()).group(1)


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
BASE = f'http://127.0.0.1:{_SRV.server_address[1]}'
LISTA_JS = "()=>{try{return typeof S!=='undefined'&&!!S&&typeof render==='function'&&typeof num==='function'}catch(e){return false}}"


def deuda(id, name, type, balance, min, due, apr=None, **k):
    d = {'id': id, 'onb': False, 'name': name, 'type': type, 'balance': balance, 'apr': (0 if type == 'cuotas' else 30) if apr is None else apr, 'min': min, 'due': due, 'ins': 0}
    d.update(k); return d


def estado(debts, payments=(), **k):
    e = {'lang': 'es', 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 900000, 'hours': 173, 'essentials': 400000,
         'payday': 30, 'budget': 100000, 'method': 'snowball', 'planDone': True, 'debts': list(debts), 'fund': {'balance': 0, 'monthly': 0}, 'yearly': [],
         'aguinaldo': 0, 'payments': list(payments), 'toured': True, 'tips': {'today': True, 'debts': True, 'money': True, 'progress': True}}
    e.update(k); return e


def limpio(t):
    return re.sub(r'\s+', ' ', (t or '').replace(' ', ' ').replace(' ', ' ')).strip()


class Obs:
    """Junta lo que no cuadra (nada lanza a mitad del caso): al final, un solo assert con todo."""
    def __init__(s): s.mal = []; s.datos = {}
    def eq(s, rotulo, obtenido, esperado):
        s.datos[rotulo] = obtenido
        if obtenido != esperado: s.mal.append(f'{rotulo}: obtuve {obtenido!r}, esperaba {esperado!r}')
    def si(s, rotulo, cond, dato=None):
        s.datos[rotulo] = dato if dato is not None else bool(cond)
        if not cond: s.mal.append(rotulo + (f' (visto: {dato!r})' if dato is not None else ''))
    def fin(s):
        assert not s.mal, ' | '.join(s.mal)
        return s.datos


class P:
    def __init__(s, pg, errs, ctx): s.pg = pg; s.errs = errs; s.ctx = ctx
    async def ev(s, js, arg=None): return await s.pg.evaluate(js, arg)
    async def esp(s, ms=450): await s.pg.wait_for_timeout(ms)
    async def ir(s, tab): await s.pg.click(f'.tabs [data-tab={tab}]'); await s.esp(500)
    async def txt(s, sel): return limpio(await s.ev("(q)=>{const e=document.querySelector(q);return e?e.innerText:''}", sel))
    async def cerrar(s):
        try: await s.ctx.close()
        except Exception: pass


# los errores de consola de todo el caso (no solo los de abrir la página) y los contextos abiertos, para cerrarlos aunque el caso se caiga a la mitad
CASO_ERRS = [[]]
CTXS = []


async def abrir(b, est, lang='es', W=390, H=844, tema='light'):
    est = json.loads(json.dumps(est)); est['lang'] = lang; est['theme'] = tema
    ctx = await b.new_context(viewport={'width': W, 'height': H}, locale='es-CR' if lang == 'es' else 'en-US', timezone_id='America/Costa_Rica', service_workers='block', reduced_motion='reduce')
    CTXS.append(ctx)
    ctx.set_default_timeout(15000); ctx.set_default_navigation_timeout(60000)
    pg = await ctx.new_page(); errs = CASO_ERRS[0]
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
    pg.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' and 'Failed to load resource' not in m.text else None)
    await pg.clock.install(time=RELOJ)
    await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(est)])
    await pg.goto(BASE + '/index.html')
    try: await pg.wait_for_function(LISTA_JS, timeout=30000)
    except Exception: pass
    await pg.wait_for_timeout(900)
    p = P(pg, errs, ctx)
    await p.ev("()=>{try{S.tips={today:true,debts:true,money:true,progress:true};S.toured=true;save(true);}catch(e){}}")
    sk = pg.locator('#tourSkip')
    if await sk.count() and await sk.first.is_visible():
        await sk.first.click(); await p.esp(400)
    return p


async def tocar_y_soltar(p, raiz):
    """«Abrir y cerrar un campo»: foco y blur en cada campo visible de la hoja o del paso, sin teclear (como un toque y otro toque afuera)."""
    ids = await p.ev("(q)=>[...document.querySelectorAll(q+' input')].filter(e=>e.offsetParent&&e.id&&e.type!=='checkbox'&&e.type!=='date').map(e=>e.id)", raiz)
    for i in ids:
        await p.ev("(i)=>document.getElementById(i).focus()", i); await p.esp(40)
        await p.ev("(i)=>document.getElementById(i).blur()", i); await p.esp(40)
    return ids


async def falta_pagar(p):
    """v7.70 · spec 6t.4 B: si el pago deja la deuda pendiente este mes, la hoja pregunta «¿Pagaste todo lo de {nombre} este mes?» y «el pago
    todavía no se guardó». Se toca «No, me falta pagar» (lo de antes: el pago se guarda como se escribió). Devuelve si salió la pregunta."""
    no = p.pg.locator('#sheet.open [data-action=pay-all][data-v="0"]')
    if await no.count():
        await no.first.click(); await p.esp(700)
        return True
    return False


async def wiz_editar(p, i):
    """Deudas → Revisar mi plan → paso 1 → «Cambiar» la deuda i."""
    await p.ir('debts')
    await p.pg.click('#planCard [data-action=wiz-open], #view .rc-acciones [data-action=wiz-open]'); await p.esp(600)
    await p.pg.click('.wiz [data-action=wiz-next]'); await p.esp(500)
    await p.pg.click(f'.wiz [data-action=wiz-edit][data-i="{i}"]'); await p.esp(500)


CASOS = []


def caso(id, solo_chromium=False):
    def d(fn): CASOS.append((id, solo_chromium, fn)); return fn
    return d


# ================================================================= x1 · H10 · un dato con 3 decimales no cambia al abrir y guardar sin tocar (regla 8 de M)
@caso('x1-01')
async def x1_01(b, errs_out):
    """«Ya pagué» sin tocar nada: (a) tarjeta en dólares con el pago 99.999 (el guion dec3.py del adversario: antes se anotaba 99,999 y el saldo quedaba en 0);
    (b) préstamo con póliza 1.125 (antes se anotaba una póliza de 1,125). Con cada campo tocado y soltado antes de anotar."""
    o = Obs()
    tj = deuda('c', 'Raro3', 'card', 5000.5, 99.999, 12, apr=3)
    pr = deuda('l', 'Carro', 'loan', 3000, 150, 10, apr=6, ins=1.125)
    p = await abrir(b, estado([tj, pr], budget=300, cur='$'))
    await p.ev("()=>shPay('c','99.999')"); await p.esp(500)
    o.eq('a · el campo dice', await p.ev("()=>document.getElementById('pTotal').value"), '99.999')
    await tocar_y_soltar(p, '#sheet')
    await p.pg.click('#sheet [data-action=pay-confirm]'); await p.esp(700)
    r = await p.ev("()=>{const x=S.payments.find(q=>q.debt==='c');return x?{total:x.total,ins:x.ins,cap:+(x.total-x.interest-x.ins).toFixed(3),saldo:S.debts.find(d=>d.id==='c').balance}:null}")
    o.si('a · se anotó un pago', r is not None, r)
    if r:
        o.eq('a · total anotado', r['total'], 99.999)
        o.si('a · el saldo bajó solo lo que se pagó', abs(r['saldo'] - round(5000.5 - r['cap'], 2)) < 0.006 and r['saldo'] > 4800, r)
    await p.ev("()=>shPay('l',150)"); await p.esp(500)
    o.eq('b · la póliza dice', await p.ev("()=>document.getElementById('pIns').value"), '1.125')
    await tocar_y_soltar(p, '#sheet')
    await p.pg.click('#sheet [data-action=pay-confirm]'); await p.esp(700)
    # 6t.4 B: $150 de $200 que le tocan deja a Carro pendiente: sale «¿Pagaste todo?» y se contesta «No, me falta pagar»
    o.si('b · pregunta «¿Pagaste todo?» (6t.4 B)', await falta_pagar(p))
    r = await p.ev("()=>{const x=S.payments.find(q=>q.debt==='l');return x?{total:x.total,ins:x.ins}:null}")
    o.si('b · se anotó un pago', r is not None, r)
    if r: o.eq('b · póliza anotada', r['ins'], 1.125)
    # control: lo que sí se escribe se anota (el dato de antes no se queda pegado)
    await p.ev("()=>shPay('c','99.999')"); await p.esp(500)
    await p.ev("()=>{const e=document.getElementById('pTotal');e.focus();e.select()}")
    await p.pg.keyboard.type('80'); await p.esp(150)
    await p.pg.click('#sheet [data-action=pay-confirm]'); await p.esp(700)
    o.eq('control · lo escrito se anota', await p.ev("()=>S.payments.filter(q=>q.debt==='c').map(q=>q.total).sort((a,b)=>b-a)"), [99.999, 80])
    await p.cerrar()
    return o.fin()


WIZ3 = [deuda('a', 'Raro3', 'card', 1234.567, 99.999, 12, apr=30.125),
        deuda('b', 'Carro', 'loan', 20000, 300.5, 10, apr=9.375, ins=12.345),
        deuda('c', 'Cuota', 'cuotas', 250, 99.999, 5),
        deuda('d', 'Normal', 'card', 4876.32, 150.75, 15, apr=22.5)]


@caso('x1-02')
async def x1_02(b, errs_out):
    """Armá tu plan: «Cambiar» cada deuda, tocar y soltar cada campo y «Guardar cambios» sin escribir: el saldo, la tasa, el pago y la póliza quedan iguales
    (antes: 99.999 → 99,999; 30.125 → 30.13; 12.345 → 12,345; la cuota de 99.999 recalculaba el saldo). Guion de partida: rtw.py del adversario."""
    o = Obs()
    for i, d0 in enumerate(WIZ3):
        p = await abrir(b, estado(WIZ3, budget=5000, cur='$'))
        await wiz_editar(p, i)
        antes = await p.ev("(i)=>{const d=wiz.debts[i];return {balance:d.balance,apr:d.apr,min:d.min,ins:d.ins||0}}", i)
        await tocar_y_soltar(p, '.wiz')
        await p.pg.click('.wiz [data-action=wiz-add]'); await p.esp(500)
        despues = await p.ev("(i)=>{const d=wiz.debts[i];return {balance:d.balance,apr:d.apr,min:d.min,ins:d.ins||0}}", i)
        o.eq(f'{d0["name"]} · guardar sin tocar', despues, antes)
        await p.cerrar()
    # cambiar el tema a mitad de la edición redibuja los campos (los valores vuelven con su dato) y guardar sigue sin cambiar nada
    p = await abrir(b, estado(WIZ3, budget=5000, cur='$'))
    await wiz_editar(p, 0)
    await p.pg.click('.brand-bar [data-action=theme]'); await p.esp(500)
    await p.pg.click('.wiz [data-action=wiz-add]'); await p.esp(500)
    o.eq('Raro3 · cambiar el tema y guardar sin tocar', await p.ev("()=>{const d=wiz.debts[0];return {balance:d.balance,apr:d.apr,min:d.min}}"), {'balance': 1234.567, 'apr': 30.125, 'min': 99.999})
    await p.cerrar()
    # control: lo que sí se escribe se guarda (el dato de antes no se queda pegado)
    p = await abrir(b, estado(WIZ3, budget=5000, cur='$'))
    await wiz_editar(p, 0)
    for sel, txt in (('#wMin', '120'), ('#wApr', '25'), ('#wBal', '1500')):
        await p.ev("(q)=>{const e=document.querySelector(q);e.focus();e.select()}", sel)
        await p.pg.keyboard.type(txt); await p.esp(120)
    await p.pg.click('.wiz [data-action=wiz-add]'); await p.esp(500)
    o.eq('Raro3 · control: lo escrito se guarda', await p.ev("()=>{const d=wiz.debts[0];return {balance:d.balance,apr:d.apr,min:d.min}}"), {'balance': 1500, 'apr': 25, 'min': 120})
    await p.cerrar()
    return o.fin()


@caso('x1-03')
async def x1_03(b, errs_out):
    """Las otras hojas que se llenan con un dato y lo vuelven a leer al guardar: (a) «Lo básico» (eEss) con 400.125; (b) la hoja de una compra a cuotas con cuota 99.999
    y saldo 250 (la app creía que la cuota cambió y rehacía el saldo); (c) Armá tu plan paso 3 con un ahorro al mes de 50.125 (wFund)."""
    o = Obs()
    cu = deuda('c', 'Cuota', 'cuotas', 250, 99.999, 5)
    tj = deuda('t', 'Tarjeta', 'card', 3000, 120, 15, apr=24)
    p = await abrir(b, estado([cu, tj], budget=500, cur='$', essentials=400.125, fund={'balance': 0, 'monthly': 50.125}))
    await p.ev("()=>shEss()"); await p.esp(600)
    o.eq('a · el campo dice', await p.ev("()=>document.getElementById('eEss').value"), '400.125')
    await tocar_y_soltar(p, '#sheet')
    await p.pg.click('#sheet [data-action=ess-save]'); await p.esp(500)
    o.eq('a · lo básico guardado', await p.ev("()=>S.essentials"), 400.125)
    await p.ev("()=>shDebt('c')"); await p.esp(600)
    await tocar_y_soltar(p, '#sheet')
    await p.pg.click('#sheet [data-action=debt-save]'); await p.esp(500)
    o.eq('b · la compra a cuotas después de guardar', await p.ev("()=>{const d=S.debts.find(x=>x.id==='c');return {balance:d.balance,min:d.min}}"), {'balance': 250, 'min': 99.999})
    await p.ir('debts')
    await p.pg.click('#planCard [data-action=wiz-open], #view .rc-acciones [data-action=wiz-open]'); await p.esp(600)
    for _ in range(3):
        await p.pg.click('.wiz [data-action=wiz-next]'); await p.esp(500)
    o.eq('c · paso', await p.ev("()=>wiz.step"), 3)
    o.eq('c · el campo dice', await p.ev("()=>document.getElementById('wFund').value"), '50.125')
    await tocar_y_soltar(p, '.wiz')
    await p.pg.click('.wiz [data-action=wiz-next]'); await p.esp(500)
    o.eq('c · ahorro al mes en el plan', await p.ev("()=>wiz.fund"), 50.125)
    await p.cerrar()
    return o.fin()


# ================================================================= ayudas para escribir (las de v760b.py)
LEE_CAMPO = "(q)=>{const e=document.querySelector(q);return e?[e.value,e.selectionStart]:null}"


async def sosiego(p, sel, ms=40, tope=12):
    """Espera a que el campo se asiente: valor y cursor iguales en dos lecturas seguidas."""
    await p.esp(ms)
    antes = await p.ev(LEE_CAMPO, sel)
    for _ in range(tope):
        await p.esp(30)
        ahora = await p.ev(LEE_CAMPO, sel)
        if ahora == antes: return ahora
        antes = ahora
    return antes


async def reponer(p, sel, v):
    """Como wizFill o la hoja al abrir: deja el campo con `v` sin foco y sin eventos; el foco que sigue es un toque nuevo (focusin con ese valor)."""
    await p.ev("([q,v])=>{const e=document.querySelector(q);e.blur();e.value=v}", [sel, v])


async def cursor_en(p, sel, pos):
    await p.ev("([q,n])=>{const e=document.querySelector(q);e.focus();e.setSelectionRange(n,n)}", [sel, pos])


async def teclear_aqui(p, sel, texto):
    """Tecla por tecla desde donde está el cursor; devuelve [valor, cursor] después de cada tecla."""
    vistos = []
    for ch in texto:
        await p.pg.keyboard.type(ch); vistos.append(await sosiego(p, sel))
    return vistos


async def campo_con_centimos(b, donde, cur):
    """Abre un campo de saldo que ya trae céntimos: en Armá tu plan (wBal, lo llena wizFill) o en la hoja de la deuda (dBal)."""
    bal = 4876.32 if cur == '$' else 100000.75
    est = estado([deuda('t1', 'Tarjeta', 'card', bal, 150.75 if cur == '$' else 20000.25, 15, apr=24)], budget=300 if cur == '$' else 30000, cur=cur)
    p = await abrir(b, est)
    if donde == 'wiz':
        await wiz_editar(p, 0); return p, '#wBal'
    await p.ev("()=>shDebt('t1')"); await p.esp(600)
    return p, '#dBal'


# ================================================================= x2 · H8 · dentro de los céntimos de un dato, un tercer número no entra (regla 3 de M)
@caso('x2-01')
async def x2_01(b, errs_out):
    """Un campo que ya trae céntimos (Armá tu plan y la hoja de la deuda, $ y ₡): teclear un número justo después del punto o entre los dos céntimos deja el campo
    igual y el cursor donde estaba (antes: «4,876.32» → «4,876.53» o «4,876.35», «100,000.75» → «100,000.57»: entraba el número y se perdía el último céntimo).
    Controles: en la parte entera sí entra; Borrar un céntimo y escribir otro sí entra; con un solo céntimo («12.3») el segundo sí entra; un dato con tres decimales («99.999») no cambia."""
    o = Obs()
    for donde in ('wiz', 'hoja'):
        for cur in ('$', '₡'):
            p, sb = await campo_con_centimos(b, donde, cur)
            txt = '4,876.32' if cur == '$' else '100,000.75'
            po = txt.index('.')
            et = f'{donde}/{cur}'
            o.eq(f'{et} · el campo trae', (await sosiego(p, sb))[0], txt)
            await cursor_en(p, sb, po + 1)
            o.eq(f'{et} · después del punto + 5', (await teclear_aqui(p, sb, '5'))[-1], [txt, po + 1])
            await reponer(p, sb, txt); await cursor_en(p, sb, po + 2)
            o.eq(f'{et} · entre los céntimos + 4', (await teclear_aqui(p, sb, '4'))[-1], [txt, po + 2])
            await reponer(p, sb, txt); await cursor_en(p, sb, len(txt))
            o.eq(f'{et} · al final + 5 (ya pasaba)', (await teclear_aqui(p, sb, '5'))[-1][0], txt)
            await reponer(p, sb, txt); await cursor_en(p, sb, 1)
            o.eq(f'{et} · control: en la parte entera + 7', (await teclear_aqui(p, sb, '7'))[-1][0], '47,876.32' if cur == '$' else '1,700,000.75')
            await reponer(p, sb, txt); await cursor_en(p, sb, len(txt))
            await p.pg.keyboard.press('Backspace'); await sosiego(p, sb)
            o.eq(f'{et} · control: Borrar, 9, 1', [x[0] for x in await teclear_aqui(p, sb, '91')], [txt[:-1] + '9', txt[:-1] + '9'])
            await reponer(p, sb, '12.3'); await cursor_en(p, sb, 3)
            o.eq(f'{et} · control: «12.3» después del punto + 5', (await teclear_aqui(p, sb, '5'))[-1][0], '12.53')
            await reponer(p, sb, '99.999'); await cursor_en(p, sb, 6)
            o.eq(f'{et} · «99.999» al final + 5', (await teclear_aqui(p, sb, '5'))[-1][0], '99.999')
            await reponer(p, sb, '99.999'); await cursor_en(p, sb, 3)
            o.eq(f'{et} · «99.999» después del punto + 5', (await teclear_aqui(p, sb, '5'))[-1][0], '99.999')
            await p.cerrar()
    return o.fin()


# ================================================================= x3 · H9 · seleccionar todo y escribir de nuevo devuelve P8 b (regla 3 de M)
async def todo_y_teclear(p, sel, texto, como='select'):
    """Selecciona todo (select() como un triple toque, o Ctrl+A) y teclea; devuelve el valor después de cada tecla."""
    await p.ev("(q)=>{const e=document.querySelector(q);e.focus();e.select()}", sel)
    if como == 'ctrl':
        await p.ev("(q)=>{const e=document.querySelector(q);e.setSelectionRange(0,0)}", sel)
        await p.pg.keyboard.press('ControlOrMeta+a')
    return [x[0] for x in await teclear_aqui(p, sel, texto)]


@caso('x3-01')
async def x3_01(b, errs_out):
    """«.505» tecleado en un campo vacío da lo que da P8 b («0,505»: tres números después del punto son miles). Seleccionar todo en un campo que trae céntimos
    (Armá tu plan y la hoja de la deuda) y teclear «.505» tiene que dar lo mismo (antes: «0.50», porque el candado de los céntimos seguía puesto).
    Controles: seleccionar todo y teclear «1,500» o «1500.5» como siempre; Borrar todo y teclear «.505» como en un campo vacío."""
    o = Obs()
    # P8 b en un campo vacío: la hoja de una deuda nueva y Armá tu plan con «+ Agregar»
    p = await abrir(b, estado([deuda('t1', 'Tarjeta', 'card', 4876.32, 150.75, 15, apr=24)], budget=300, cur='$'))
    await p.ev("()=>shDebt('')"); await p.esp(600)
    await cursor_en(p, '#dBal', 0)
    vacio = [x[0] for x in await teclear_aqui(p, '#dBal', '.505')]
    o.eq('P8 b · campo vacío (hoja) + «.505»', vacio, ['0.', '0.5', '0.50', '0,505'])
    await p.cerrar()
    for donde in ('wiz', 'hoja'):
        for cur in ('$', '₡'):
            p, sb = await campo_con_centimos(b, donde, cur)
            txt = '4,876.32' if cur == '$' else '100,000.75'
            et = f'{donde}/{cur}'
            o.eq(f'{et} · todo seleccionado + «.505»', await todo_y_teclear(p, sb, '.505'), vacio)
            await reponer(p, sb, txt)
            o.eq(f'{et} · Ctrl+A + «.505»', (await todo_y_teclear(p, sb, '.505', 'ctrl'))[-1], vacio[-1])
            await reponer(p, sb, txt)
            o.eq(f'{et} · control: todo + «1,500»', (await todo_y_teclear(p, sb, '1,500'))[-1], '1,500')
            await reponer(p, sb, txt)
            o.eq(f'{et} · control: todo + «1500.5»', (await todo_y_teclear(p, sb, '1500.5'))[-1], '1,500.5')
            await reponer(p, sb, txt); await cursor_en(p, sb, len(txt))
            o.eq(f'{et} · control: «.505» al final no entra (H8)', (await teclear_aqui(p, sb, '.505'))[-1][0], txt)
            await reponer(p, sb, txt)
            await p.ev("(q)=>{const e=document.querySelector(q);e.focus();e.select()}", sb)
            await p.pg.keyboard.press('Backspace'); await sosiego(p, sb)
            o.eq(f'{et} · control: Borrar todo y «.505»', [x[0] for x in await teclear_aqui(p, sb, '.505')], vacio)
            await p.cerrar()
    return o.fin()


# ================================================================= x4 y x5 · H6 · paso 5 de Armá tu plan con compras a cuotas: lo que dice sale del motor
ROPA = deuda('c1', 'Ropa', 'cuotas', 60000, 20000, 5)
TELE = deuda('c2', 'Tele', 'cuotas', 100000, 50000, 20)
PREST0 = deuda('l0', 'Prestamo', 'loan', 500000, 25000, 10, apr=0)
TARJ = deuda('t1', 'Tarjeta', 'card', 60000, 15000, 15, apr=36)
TARJ1 = deuda('t1', 'Tarjeta', 'card', 30000, 15000, 15, apr=36)    # queda en cero en 2 meses, el mismo mes que Tele; después solo quedan compras a cuotas
ONB = deuda('o1', 'Faltan de anotar', 'loan', 500000, 30000, 15, apr=20, onb=True)


async def paso5(p):
    """Deudas → Revisar mi plan → siguiente (o el camino) hasta el paso 5 «Así arrancás»."""
    await p.ir('debts')
    await p.pg.click('#planCard [data-action=wiz-open], #view .rc-acciones [data-action=wiz-open]'); await p.esp(600)
    for _ in range(8):
        if await p.ev("()=>wiz?wiz.step:null") == 5: break
        if await p.pg.locator('.wiz [data-action=wiz-choose]').count(): await p.pg.click('.wiz [data-action=wiz-choose]')
        else: await p.pg.click('.wiz [data-action=wiz-next]')
        await p.esp(450)
    return await p.ev("()=>wiz?wiz.step:null")


# a qué deudas les da el motor lo de más, mes a mes (opts.hits), con lo que muestra el paso 5
RECIBEN_JS = "()=>{const W=wizAll(),h=[];simulate(W,wiz.budget,wiz.method,{hits:h});return [...new Set(h.flat().map(i=>W[i].name))].sort()}"
FRASE5_JS = "()=>[...document.querySelectorAll('.wiz .wz-zero')].map(e=>e.innerText.replace(/\\s+/g,' ').trim()).filter(x=>/queda en cero en|reaches zero in/.test(x))"   # v7.60.2 · la frase pasó a la cajita final .wz-zero («{name} queda en cero en {fecha}» y debajo «{min} pasan a {next}»)
STARTS_JS = "()=>{const e=document.querySelector('.wiz .wz-starts');return e&&e.offsetParent!==null?e.innerText.replace(/\\s+/g,' ').trim():null}"


@caso('x4-01', True)
async def x4_01(b, errs_out):
    """H6a: en el paso 5, «Ahí los {min} que le pagabas pasan a {next}» nombra la deuda que de verdad recibe esa plata según el motor (guion del adversario: sweep.py
    «prest0+cuotas», misc2.py). Préstamo al 0 % + Ropa + Tele, ₡145,000: el motor le da lo de más solo al préstamo y Ropa sigue con su cuota → «pasan a Prestamo»
    (antes «pasan a Ropa»). Tarjeta que queda en cero con Tele y después solo quedan compras a cuotas: el motor no le da lo de más a ninguna → solo «Tarjeta queda en cero…»
    (antes «pasan a Ropa»). Control: tarjeta + compras a cuotas, la tarjeta recibe lo de Tele → «pasan a Tarjeta», como antes. ES y EN."""
    o = Obs()
    CASOS5 = (
        ('prestamo0', [PREST0, ROPA, TELE], 145000, ['Prestamo'],
         {'es': ['Tele queda en cero en noviembre de 2026 ₡50,000 pasan a Prestamo'],
          'en': ['Tele reaches zero in November 2026 ₡50,000 move to Prestamo']}),   # v7.60.2 · antes «… en 2 meses (noviembre de 2026). Ahí los ₡50,000 que le pagabas pasan a Prestamo.»
        ('tarjeta primero', [TARJ1, ROPA, TELE], 100000, ['Tarjeta'],
         {'es': ['Tarjeta queda en cero en noviembre de 2026'], 'en': ['Tarjeta reaches zero in November 2026']}),
        ('control tarjeta', [TARJ, ROPA, TELE], 100000, ['Tarjeta'],
         {'es': ['Tele queda en cero en noviembre de 2026 ₡50,000 pasan a Tarjeta'],
          'en': ['Tele reaches zero in November 2026 ₡50,000 move to Tarjeta']}),
    )
    for nom, ds, bu, reciben, esperado in CASOS5:
        for lang in ('es', 'en'):
            p = await abrir(b, estado(ds, budget=bu), lang=lang)
            o.eq(f'{nom}/{lang} · paso', await paso5(p), 5)
            o.eq(f'{nom}/{lang} · el motor le da lo de más a', await p.ev(RECIBEN_JS), reciben)
            o.eq(f'{nom}/{lang} · frase del paso 5', await p.ev(FRASE5_JS), esperado[lang])
            await p.cerrar()
    return o.fin()


@caso('x5-01', True)
async def x5_01(b, errs_out):
    """H6b: «Faltan de anotar» + Ropa + Tele (₡150,000). El motor le da lo de más a «Faltan de anotar» (regla 2 de v7.59; regla 14 del cierre de v7.60: cuenta como deuda
    que recibe lo de más) y Deudas dice «Primero Faltan de anotar…»; el paso 5 decía «Tu plan empieza por Ropa», una compra a cuotas que nunca recibe lo de más. Ahora
    dice «Tu plan empieza por Faltan de anotar», con la misma clave (wz4_mine_h). Control: con una tarjeta tuya, el plan sigue empezando por la tarjeta (6l Q). ES y EN."""
    o = Obs()
    # v7.61 (spec cierre de v7.60, punto 9): Deudas ya no dice «Primero {name}…»: dice «Lo de más va a {name}.» (con dos, «A y B»), «Terminás todo en unos N meses.» (N del modelo independiente, mesesref.py) y la nota de las compras a cuotas
    for nom, ds, bu, reciben, nombre, va in (('onb+cuotas', [ONB, ROPA, TELE], 150000, ['Faltan de anotar'], 'Faltan de anotar', 'Faltan de anotar'),
                                             ('control onb+tarjeta+cuotas', [ONB, TARJ, ROPA, TELE], 170000, ['Faltan de anotar', 'Tarjeta'], 'Tarjeta', 'Tarjeta y Faltan de anotar')):
        for lang in ('es', 'en'):
            p = await abrir(b, estado(ds, budget=bu), lang=lang)
            await p.ir('debts')
            orden = limpio(await p.ev("()=>{const e=document.getElementById('planOrder');return e&&e.offsetParent!==null?e.textContent:''}"))   # v8 (spec 6v8.1 fila 31): textContent; con camino «Lo de más va a X.» queda en span.rc-fuera.rc-va-a (antes innerText)
            rc_va = await p.ev("()=>{const L=s=>(s||'').replace(/\\s+/g,' ').trim(),r=document.querySelector('#view .rc-ruta');return r?[...r.querySelectorAll('.rc-va')].map(x=>L((x.querySelector('.rc-nombre')||x.querySelector('.name')||x).textContent)):null}")
            if rc_va is not None: o.eq(f'{nom}/{lang} · el camino resalta las mismas deudas que «Lo de más va a» (.rc-va)', sorted(rc_va), sorted(va.split(' y ')))   # v8 (spec 6v8.1 fila 31): lo visible de «Lo de más va a»
            va_l = va if lang == 'es' else va.replace(' y ', ' and ')
            esperado = (f'Lo de más va a {va_l}. ' if lang == 'es' else f'What you add on top goes to {va_l}. ') + fin_estado(await p.ev("()=>JSON.parse(JSON.stringify(S))"), lang) + (' Tus compras a cuotas no cobran intereses: se terminan solas, con su cuota.' if lang == 'es' else ' Your installment purchases charge no interest: they end on their own, with their installment.')
            o.eq(f'{nom}/{lang} · Deudas dice a quién va lo de más ({va_l}), cuándo terminás y la nota de las cuotas (antes: «Primero {nombre}…»)', orden, esperado)
            o.si(f'{nom}/{lang} · Deudas ya no dice «Primero»', not re.search(r'\bPrimero\b|\bFirst\b', orden), orden)
            o.eq(f'{nom}/{lang} · paso', await paso5(p), 5)
            o.eq(f'{nom}/{lang} · el motor le da lo de más a', await p.ev(RECIBEN_JS), reciben)
            # v7.60.2 · la frase «Tu plan empieza por {name}» es la cajita «Empezás por» / «You start with» ({name}); con la deuda de la bienvenida lleva debajo su línea
            nota = (' Lo que debés y todavía no anotaste' if lang == 'es' else " What you owe and haven't written down yet") if nombre == 'Faltan de anotar' else ''
            o.eq(f'{nom}/{lang} · encabezado del paso 5', await p.ev(STARTS_JS), ('Empezás por ' if lang == 'es' else 'You start with ') + nombre + nota)
            await p.cerrar()
    return o.fin()


# ================================================================= x6 · pantalla · paso 5 con solo compras a cuotas: el recibo a 20 px del título
CEL = deuda('c3', 'Celular', 'cuotas', 360000, 40000, 5)
GAP5_JS = """()=>{const h=document.querySelector('.wiz h1.onb-q'),top=document.querySelector('.wiz .wz-top'),s=document.querySelector('.wiz .wz-starts'),w=document.getElementById('wSum'),rc=w&&w.closest('.wz-card');const r=e=>e.getBoundingClientRect(),q=x=>Math.round(x*10)/10;
 return {titulo_cajas:h&&top?q(r(top).top-r(h).bottom):null,cajas_siguiente:top&&(s||rc)?q(r(s||rc).top-r(top).bottom):null,empieza_recibo:s&&rc?q(r(rc).top-r(s).bottom):null,hay_empieza:!!s,ancho:document.documentElement.scrollWidth}}"""


@caso('x6-01', True)
async def x6_01(b, errs_out):
    """Revisor de pantallas, hallazgo 2 (v7.60): con solo compras a cuotas D1 esconde la frase «empieza por» y su espacio se iba con ella (el recibo quedaba a 4 px del título).
    v7.60.2 (paso 5 en cajitas): el título deja 16 px hasta las dos cajitas de arriba (.wz-top) con y sin la cajita «Empezás por», y entre cajitas hay 12 px; con solo cuotas
    la siguiente cajita (el recibo) queda a 12 px de las de arriba, y con una tarjeta y cuotas «Empezás por» queda a 12 px y el recibo a 12 px de «Empezás por».
    A 320, 360 y 390, de día y de noche (y en inglés a 320), con dos cuotas y con una. Sin desborde. (Los 16 y 12 px salen del CSS de v7.60.2: el spec no da medidas.)"""
    o = Obs()
    for nom, ds, bu in (('dos cuotas', [ROPA, TELE], 70000), ('dos cuotas, plata de más', [ROPA, TELE], 100000), ('una cuota', [CEL], 40000), ('control tarjeta+cuotas', [TARJ, ROPA, TELE], 100000)):
        for W, tema, lang in ((320, 'light', 'es'), (360, 'dark', 'es'), (390, 'light', 'es'), (390, 'dark', 'es'), (320, 'dark', 'en')):
            p = await abrir(b, estado(ds, budget=bu), lang=lang, W=W, tema=tema)
            o.eq(f'{nom}/{W}/{tema}/{lang} · paso', await paso5(p), 5)
            g = await p.ev(GAP5_JS)
            con = nom.startswith('control')
            o.eq(f'{nom}/{W}/{tema}/{lang} · «Empezás por» {"sí" if con else "no"} está', g['hay_empieza'], con)
            o.eq(f'{nom}/{W}/{tema}/{lang} · título → cajitas de arriba', g['titulo_cajas'], 16)
            o.eq(f'{nom}/{W}/{tema}/{lang} · cajitas de arriba → la siguiente', g['cajas_siguiente'], 12)
            if con: o.eq(f'{nom}/{W}/{tema}/{lang} · «Empezás por» → recibo', g['empieza_recibo'], 12)
            o.eq(f'{nom}/{W}/{tema}/{lang} · sin desborde', g['ancho'], W)
            await p.cerrar()
    return o.fin()


# ================================================================= x8 · margenestest.py y botonestest.py llegan de verdad a cada paso de Armá tu plan
def _vista_wiz(archivo):
    """El JS con que la prueba abre el paso N de Armá tu plan (la vista «wiz:%d»), tal como está en el archivo."""
    src = open(os.path.join(AQUI, archivo), encoding='utf8').read()
    m = re.search(r"\('wiz:%d'%(\w+),\s*\"([^\"]+)\"%\1\)", src)
    assert m, f'{archivo}: no encuentro la vista wiz:%d'
    return m.group(2)


@caso('x8-01', True)
async def x8_01(b, errs_out):
    """Revisor de pantallas, hallazgo 3: las vistas «wiz:0»…«wiz:5» de margenestest.py y botonestest.py, con sus mismos datos (sample()), tienen que dejar Armá tu plan
    en ese paso. Antes «wiz:5» era wizOpen() y cinco wizNext(): wizNext() no pasa del paso 4 sin elegir camino y «wiz:5» medía el paso 4 otra vez."""
    o = Obs()
    for archivo in ('margenestest.py', 'botonestest.py'):
        js = _vista_wiz(archivo)
        p = await abrir(b, estado([deuda('t1', 'Tarjeta', 'card', 1000, 100, 1)]))
        await p.ev("()=>{S=sample();S.onboarded=true;S.toured=true;S.tips={today:1,debts:1,savings:1,progress:1,money:1};save(true);render()}"); await p.esp(300)
        pasos = []
        for n in range(6):
            await p.ev("(js)=>{(0,eval)(js)}", js % n); await p.esp(300)
            pasos.append(await p.ev("()=>wiz?wiz.step:null"))
        o.eq(f'{archivo} · paso de cada vista wiz:0…wiz:5', pasos, [0, 1, 2, 3, 4, 5])
        await p.cerrar()
    return o.fin()


async def principal():
    solo = [s for s in os.environ.get('SOLO', '').split(',') if s]
    motores = [m for m in os.environ.get('MOTORES', 'chromium,webkit').split(',') if m]
    malos = []; n = 0
    async with async_playwright() as pw:
        for motor in motores:
            b = await (pw.webkit.launch() if motor == 'webkit' else pw.chromium.launch(executable_path=CHROME, args=['--no-sandbox']))
            for id, solo_chromium, fn in CASOS:
                if solo and not any(s in id for s in solo): continue
                if solo_chromium and motor != 'chromium': continue
                errs = []; CASO_ERRS[0] = errs; CTXS.clear()
                try:
                    r = await fn(b, errs)
                    if errs: raise AssertionError('errores de consola: ' + ' | '.join(errs[:3]))
                    print(json.dumps({'caso': id, 'motor': motor, 'res': 'PASA', 'datos': r}, ensure_ascii=False), flush=True); n += 1
                except AssertionError as e:
                    print(json.dumps({'caso': id, 'motor': motor, 'res': 'FALLA', 'por': str(e)[:900]}, ensure_ascii=False), flush=True); malos.append((id, motor)); n += 1
                except Exception:
                    print(json.dumps({'caso': id, 'motor': motor, 'res': 'EXCEPCION', 'por': traceback.format_exc()[-700:]}, ensure_ascii=False), flush=True); malos.append((id, motor)); n += 1
                finally:
                    for c in CTXS:
                        try: await c.close()
                        except Exception: pass
            await b.close()
    print(f'--- {n} corridas, {len(malos)} con problema: {malos}')
    assert n > 0, 'ningún caso corrió'
    assert not malos, f'fallaron: {malos}'


asyncio.run(principal())
