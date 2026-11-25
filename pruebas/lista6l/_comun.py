# lista6l/_comun.py · lo que comparten las pruebas de la lista aprobada (spec 6l S, v7.56). No es una prueba.
# Estilo de qtest.py / iniciotest.py: Playwright, un JSON por caso, claves «ok_*» que deben ser verdaderas, «info_*» solo se imprimen,
# «errores» (consola y página) deben estar vacíos; assert al final.
#
# Uso de cada caso:  CHROME=/ruta/chrome python lista6l/l01.py [carpeta-de-la-app | URL]   (o APP=carpeta; sin nada: ../../app desde este archivo)
# La carpeta se sirve con http.server en un puerto al azar entre 20000 y 60000 (service workers bloqueados: ninguna caché confunde versiones).
#
# Cómo se prepara y cómo se lee (regla 12: estas pruebas se escribieron desde el spec 6l S, sin leer el código que las va a hacer pasar):
#  - PREPARAR: la bienvenida, Deudas, «+ Agregar una deuda», Armá tu plan, Ajustes y las hojas se tocan con clics de verdad. Cuando un caso
#    necesita un estado que no se arma con un par de clics (todo pagado este mes, solo compras a cuotas, días 31), el estado va escrito a mano
#    aquí (estado()), con la forma que guarda la app (se toma de iniciotest.py), y se pone en localStorage desde una página del mismo origen
#    que no es la app. S.tips/save(true) solo para que los consejos del recorrido no tapen el clic siguiente (como wiztest.py).
#  - LEER: la pantalla (innerText del DOM). S y localStorage solo de apoyo («info_*» o para ubicar una fila).
import asyncio, atexit, datetime, functools, json, os, random, re, shutil, socket, sys, tempfile, threading, traceback
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from _pant781 import toca_afuera  # v7.81 · spec 6v.2 d: una pantalla completa no tiene afuera; se cierra con «‹ Atrás»
V8_ENTRAR = "(async()=>{const q=s=>document.querySelector(s),s=q('#view>section.th');if(!s){q('[data-action=onb-finish]').click();return}const g=s.querySelector('[data-action=th-sig]'),f=c=>new Promise(r=>{const k=()=>c()?r():requestAnimationFrame(k);k()});g.click();g.click();await f(()=>__v8Th().prog>=1);s.querySelector('[data-action=onb-finish]').click();await f(()=>!__v8Th().saliendo&&!q('#view>section.onb-reveal'))})()"  # v8 · spec 6v8.1 fila 29: «Tus horas» en dos páginas; «Siguiente» dos veces (deja la cifra y pasa), «Entrar» y la salida hasta Hoy; sin la v8, el clic de antes

AQUI = os.path.dirname(os.path.abspath(__file__))
FUENTE = (sys.argv[1] if len(sys.argv) > 1 else os.environ.get('APP')) or os.path.join(AQUI, '..', '..', 'app')
_CH = '/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
CHROME = os.environ.get('CHROME') or (_CH if os.path.exists(_CH) else None)
TMP = tempfile.mkdtemp(prefix='lista6l-'); atexit.register(shutil.rmtree, TMP, True)
KEY_POR_DEFECTO = 'homecoming.v7.proto'


def _puerto():
    for _ in range(200):
        p = random.randint(20000, 60000)
        with socket.socket() as s:
            try:
                s.bind(('127.0.0.1', p)); return p
            except OSError:
                continue
    raise RuntimeError('sin puerto libre entre 20000 y 60000')


def servir(carpeta):
    class H(SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    for _ in range(20):
        try:
            srv = ThreadingHTTPServer(('127.0.0.1', _puerto()), functools.partial(H, directory=carpeta)); break
        except OSError:
            continue
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


if FUENTE.startswith('http'):
    APP = FUENTE
    BASE = FUENTE.rsplit('/', 1)[0] if FUENTE.endswith('.html') else FUENTE.rstrip('/')
else:
    _carpeta = os.path.dirname(os.path.abspath(FUENTE)) if FUENTE.endswith('.html') else os.path.abspath(FUENTE)
    _SRV = servir(_carpeta)
    BASE = f'http://127.0.0.1:{_SRV.server_address[1]}'
    APP = BASE + '/index.html'


# ---------- estado escrito a mano (forma de iniciotest.py: estado_viejo, WELCOME, PROPIA) ----------
def deuda(id, name, type, balance, min, due, apr=None, **k):
    d = {'id': id, 'onb': False, 'name': name, 'type': type, 'balance': balance, 'apr': (0 if type == 'cuotas' else 30) if apr is None else apr,
         'min': min, 'due': due, 'ins': 0}
    d.update(k); return d


def estado(debts, payments=(), **k):
    e = {'lang': 'es', 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 900000, 'hours': 173,
         'essentials': 400000, 'payday': 30, 'budget': 100000, 'method': 'snowball', 'planDone': True, 'debts': list(debts),
         'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'aguinaldo': 0, 'payments': list(payments), 'toured': True,
         'tips': {'today': True, 'debts': True, 'money': True, 'progress': True}}
    e.update(k); return e


def pago(id, debt, date, total, interest=0):
    return {'id': id, 'debt': debt, 'date': date, 'total': total, 'interest': interest, 'ins': 0}


# ---------- ayudas ----------
async def esperar(pg, ms=450):
    await pg.wait_for_timeout(ms)


def vigilar(pg, errs):
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
    pg.on('console', lambda m: errs.append('console: ' + m.text + ' ' + m.location.get('url', '')) if m.type == 'error' and not m.location.get('url', '').endswith('/favicon.ico') else None)


def limpio(s):
    """El texto como se lee: espacios duros como espacios, sin dobles espacios."""
    return re.sub(r'\s+', ' ', (s or '').replace(' ', ' ').replace(' ', ' ')).strip()


async def txt(pg, sel):
    """innerText de lo primero que calza con sel ('' si no hay nada)."""
    return limpio(await pg.evaluate("(s)=>{const e=document.querySelector(s);return e?e.innerText:''}", sel))


async def sin_consejos(pg):
    """Preparar: que los consejos del recorrido no tapen los clics (como wiztest.py)."""
    await pg.evaluate("()=>{try{S.tips={today:true,debts:true,money:true,progress:true};S.toured=true;save(true);}catch(e){}}")


async def cerrar_recorrido(pg):
    sk = pg.locator('#tourSkip')
    if await sk.count() and await sk.first.is_visible():
        await sk.first.click(); await esperar(pg, 400)


async def bienvenida(pg, debt='100000', pay='50000', sal='900000', ingles=False):
    """La bienvenida con clics: (English) → Empezar → (nombre: Saltar) → deuda → pago → lo que te llega → Entrar."""
    if ingles:
        pill = pg.locator('#langPill')
        if await pill.count():
            await pill.click(); await esperar(pg, 400)
    await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 350)
    if await pg.locator('#onbName').count():
        await pg.click('[data-action=onb-skip]'); await esperar(pg, 350)
    for v in (debt, pay, sal):
        await pg.fill('#onbIn', v); await pg.select_option('#onbDay', '15') if await pg.locator('#onbDay').count() else None; await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 350)
    await pg.click('[data-action=onb-h-skip]'); await esperar(pg, 350)   # v7.66 · spec 6o.3 (U6): la pregunta de horas; «No sé» = 40 h (173 al mes, como antes)
    if await pg.evaluate("onbStep===5"): await pg.click('[data-action=onb-h-skip]'); await esperar(pg, 350)   # U6 5d: con el aviso «por hora», «No sé» otra vez pasa
    await pg.evaluate(V8_ENTRAR); await esperar(pg, 500)
    await cerrar_recorrido(pg)
    await sin_consejos(pg)


async def ir(pg, tab):
    await pg.click(f'.tabs [data-tab={tab}]'); await esperar(pg, 500)


async def hoja_abierta(pg):
    return await pg.evaluate("()=>{const s=document.getElementById('sheet');return !!s&&s.classList.contains('open')}")


async def cerrar_hoja(pg):
    """Cierra las hojas como una persona: tocando lo oscuro de arriba (una hoja puede volver a la de atrás)."""
    for _ in range(6):
        if not await hoja_abierta(pg):
            break
        await toca_afuera(pg, position={'x': 100, 'y': 8}); await esperar(pg, 450)
    if await pg.evaluate("typeof setScr!=='undefined'&&!!setScr&&!document.getElementById('sheet').classList.contains('open')"):
        await pg.click('[data-action=set-close]'); await esperar(pg, 450)   # spec 6l T4d: Ajustes es una pantalla; antes cerrar las hojas también cerraba Ajustes


async def hoja(pg):
    return limpio(await pg.evaluate("()=>{const e=document.getElementById('sheetBody')||document.getElementById('sheet');return e?e.innerText:''}"))


async def la_key(pg):
    try:
        k = await pg.evaluate("()=>typeof KEY==='string'?KEY:null")
    except Exception:
        k = None
    return k or KEY_POR_DEFECTO


async def inyectar(pg, est):
    """Escribe el estado en localStorage desde una página del mismo origen que NO es la app (así la app no lo pisa) y abre la app."""
    key = await la_key(pg)
    await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [key, json.dumps(est)])
    await pg.goto(APP); await esperar(pg, 900)
    await cerrar_recorrido(pg)


async def en_lista(pg):
    """v7.114 · spec 6bq.5b 1 (M1): «Tus deudas» muestra solo la lista, con las filas de siempre («₡150,000 al mes · 20% · toca pagar el 15»); se quitaron el carrusel
    y el botón «Ver todas en lista» / «Ver de a una». Va a Deudas y devuelve True si lo que hay es la lista, sin tocar nada (antes, 6m.4 c y d, había que abrirla
    con ese botón o ponerla a la fuerza con dList)."""
    await ir(pg, 'debts')
    return await pg.locator('#view #dList').count() > 0 and await sin_carrusel(pg)


async def sin_carrusel(pg):
    """v7.114 · spec 6bq.5b 1: en la pantalla no hay carrusel de deudas (#dcar, .dcar-card) ni el botón que cambiaba entre carrusel y lista (dmode)."""
    return await pg.locator('#view #dcar, #view .dcar-card, #view [data-action=dmode]').count() == 0


async def filas_deudas(pg):
    """Deudas, la lista y «Tus cuotas»: [nombre, texto chico de la fila] por cada fila de deuda (botón que abre su hoja). v7.114 (spec 6bq.5b 1): la lista es lo único
    que hay; si Deudas no abre en la lista (en_lista), no devuelve filas."""
    if not await en_lista(pg):
        return []
    # v8 (spec 6v8.1 fila 31): en «El camino a casa» cada parada lleva el nombre en span.rc-nombre y su línea chica visible es la de «Cuánto va a cada
    # deuda este mes», copiada («Este mes ₡N · …», small.rc-linea-chica); la línea vieja (con la tasa, que sale de la lista) queda con .rc-fuera.
    # Se lee la visible y, en el camino, por textContent (el «·» de K101 se esconde o no según el ancho; el texto es el mismo). Sin camino, como antes
    return await pg.evaluate("""()=>[...document.querySelectorAll('#view .row-btn')].map(b=>{const n=b.querySelector('.name');if(!n)return null;
      const rn=n.querySelector(':scope>.rc-nombre');const s=n.querySelector('small:not(.rc-fuera)');
      const nm=rn?rn.textContent.trim():[...n.childNodes].filter(x=>x.nodeType===3).map(x=>x.textContent).join('').trim();
      return [nm,s?(s.classList.contains('rc-linea-chica')?s.textContent:s.innerText).replace(/\\s+/g,' ').replace(/\\u00a0/g,' ').trim():'']}).filter(Boolean)""")


async def fila_de(pg, nombre):
    for n, s in await filas_deudas(pg):
        if n == nombre:
            return limpio(s)
    return None


async def filas_plan(pg):
    """«Cuánto va a cada deuda este mes» en Deudas: [nombre, texto chico] (las filas tocables del reparto del mes). v7.64 · spec 6m.4 g: está en su propia tarjeta, #splitCard (antes dentro de #planCard)."""
    await ir(pg, 'debts')
    return await pg.evaluate("""()=>{const c=document.getElementById('splitCard');if(!c)return [];return [...c.querySelectorAll('.wz-row')].map(b=>{const sp=b.querySelector('span');
      if(!sp)return null;const s=sp.querySelector('small');const nm=[...sp.childNodes].filter(x=>x.nodeType===3).map(x=>x.textContent).join('').trim();
      return [nm,s?s.innerText.replace(/\\s+/g,' ').replace(/\\u00a0/g,' ').trim():'']}).filter(Boolean)}""")


async def desglose_plan(pg):
    """Tu plan en Deudas: las filas del desglose (rótulo y monto), p. ej. [['Tus pagos','₡150,000'],['Lo de más','₡0'],...].
    v8 (spec 6v8.1 fila 31): con camino «Al mes, en total» sale (.rc-fuera): solo se leen las filas que quedan."""
    await ir(pg, 'debts')
    return await pg.evaluate("""()=>{const c=document.getElementById('planCard');if(!c)return [];const r=c.querySelector('.receipt,.brk');if(!r)return [];
      return [...r.children].filter(x=>!x.classList.contains('rc-fuera')).map(x=>[...x.children].map(y=>y.innerText.replace(/\\s+/g,' ').replace(/\\u00a0/g,' ').trim()).filter(Boolean)).filter(x=>x.length)}""")


async def boton_texto(pg, texto, dentro='#view'):
    """Toca el primer botón visible cuyo texto empieza con «texto» (para lo que se busca por lo que dice)."""
    loc = pg.locator(f'{dentro} button', has_text=texto)
    n = await loc.count()
    for i in range(n):
        b = loc.nth(i)
        if await b.is_visible():
            await b.click(); await esperar(pg, 500); return True
    return False


async def abrir_deuda(pg, did):
    await ir(pg, 'debts')
    await pg.click(f'#view .row-btn[data-id="{did}"], #view [data-action=dhist][data-id="{did}"]'); await esperar(pg, 550)


async def tipo_elegido(pg, cont):
    """En el control de tipo (Tarjeta / Préstamo / Compra a cuotas) dentro de cont: el texto del que está elegido (aria-pressed o .on)."""
    return await pg.evaluate("""(c)=>{const box=document.querySelector(c);if(!box)return null;
      const b=[...box.querySelectorAll('button,[role=radio],option')].find(x=>x.getAttribute('aria-pressed')==='true'||x.getAttribute('aria-checked')==='true'||x.classList.contains('on')||x.selected);
      return b?b.textContent.trim():null}""", cont)


# ---------- el corredor de un caso ----------
def correr(nombre, fn):
    """Corre el caso, imprime un JSON y termina con assert (falla si alguna «ok_*» es falsa, hubo excepción o errores de consola)."""
    async def principal():
        async with async_playwright() as p:
            b = await p.chromium.launch(executable_path=CHROME)

            async def nueva(W=390, H=844, reloj=None, locale='es-CR', reducir=False, init=None, **kw):
                ctx = await b.new_context(viewport={'width': W, 'height': H}, locale=locale, service_workers='block',
                                          reduced_motion='reduce' if reducir else 'no-preference', **kw)
                ctx.set_default_timeout(10000); ctx.set_default_navigation_timeout(45000)   # la app pesa ~5 MB: abrirla con la máquina ocupada puede pasar de 10 s
                if init: await ctx.add_init_script(init)
                pg = await ctx.new_page(); errs = []; vigilar(pg, errs)
                if reloj: await pg.clock.install(time=reloj)
                await pg.goto(APP); await esperar(pg, 700)
                return ctx, pg, errs
            try:
                R = await fn(nueva)
            except Exception as ex:
                R = {'excepcion': (type(ex).__name__ + ': ' + str(ex).splitlines()[0] if str(ex) else type(ex).__name__)[:400],
                     'traza': [l.strip() for l in traceback.format_exc().splitlines() if os.path.basename(sys.argv[0]) in l or 'lista6l' in l][-3:]}
            await b.close()
        malos = [k for k, v in R.items() if k.startswith('ok_') and not v]
        if 'excepcion' in R: malos.append('excepcion')
        if R.get('inconcluso'): malos.append('inconcluso')   # el tiempo no se pudo medir (máquina muy cargada): no pasa, pero no es un valor
        errs = [x for k, v in R.items() if k.startswith('errores') for x in (v or [])]
        if errs: malos.append('errores de consola')
        R['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos)
        print(json.dumps({'caso': nombre, 'app': FUENTE, **R}, ensure_ascii=False, indent=1)); sys.stdout.flush()
        assert not malos, nombre + ' falla: ' + ', '.join(malos)
    asyncio.run(principal())


async def valor_campo(pg, rotulo, dentro='#sheet'):
    """El valor del campo cuyo rótulo empieza con «rotulo» (input o select; por su <label>), o None si no hay."""
    return await pg.evaluate("""([r,c])=>{const box=document.querySelector(c)||document;const L=[...box.querySelectorAll('label')].find(l=>l.textContent.replace(/\\s+/g,' ').trim().startsWith(r));
      if(!L)return null;let f=L.htmlFor?document.getElementById(L.htmlFor):null;if(!f)f=L.querySelector('input,select,textarea');
      if(!f){let n=L.nextElementSibling;while(n&&!f){f=n.matches('input,select,textarea')?n:n.querySelector('input,select,textarea');n=n.nextElementSibling;}}
      return f?String(f.value):null}""", [rotulo, dentro])


async def abrir_ajustes(pg):
    await pg.click('header [data-action=settings]'); await esperar(pg, 550)


async def fila_ajustes(pg, rotulo):
    """En Ajustes: el texto de la fila que empieza con «rotulo» (p. ej. «Día de pago 31»), o None."""
    return await pg.evaluate("""(r)=>{const b=[...document.querySelectorAll('#sheet button,#sheet [role=button],#view .set-scr button')].find(x=>x.innerText.replace(/\\s+/g,' ').trim().startsWith(r));
      return b?b.innerText.replace(/\\u203a/g,'').replace(/\\s+/g,' ').trim():null}""", rotulo)


async def tocar_fila_ajustes(pg, rotulo):
    ok = await pg.evaluate("""(r)=>{const b=[...document.querySelectorAll('#sheet.open button,#sheet.open [role=button],#view .set-scr button')].find(x=>x.innerText.replace(/\\s+/g,' ').trim().startsWith(r));
      if(b){b.setAttribute('data-l6l','1');return true}return false}""", rotulo)
    if ok:   # v8 · spec 6v8.1 fila 24: si la fila está en un grupo de Ajustes cerrado, se toca su rótulo primero, como una persona
        cab = await pg.evaluate("()=>{const c=document.querySelector('[data-l6l]').closest('.aj-cuerpo');return c&&c.hidden?'#'+c.id.replace('ajCuerpo-','ajCab-'):null}")
        if cab: await pg.click(cab); await esperar(pg, 200)
        await pg.click('[data-l6l="1"]'); await pg.evaluate("()=>document.querySelectorAll('[data-l6l]').forEach(e=>e.removeAttribute('data-l6l'))"); await esperar(pg, 500)
    return ok


async def tarjeta_pago(pg):
    """Hoy: la tarjeta del pago (la primera .focus-card de #view). Devuelve {todo, cuerpo}: todo su texto, y el texto sin el rótulo de arriba,
    sin el dibujo y sin botones ni puertas (lo que la tarjeta «dice»)."""
    await ir(pg, 'today')
    return await pg.evaluate("""()=>{const c=document.querySelector('#view .focus-card');if(!c)return null;const k=c.cloneNode(true);
      k.querySelectorAll('.eyebrow,.card-art,button,.door,[aria-hidden=true]').forEach(e=>e.remove());
      const n=s=>s.replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim();return {todo:n(c.innerText),cuerpo:n(k.textContent)}}""")


async def poner(pg, sel, valor):
    """Escribe en un campo; si es una lista (select, como el día del mes en v7.57), elige la opción."""
    tag = await pg.evaluate("(s)=>{const e=document.querySelector(s);return e?e.tagName:null}", sel)
    if tag == 'SELECT':
        await pg.select_option(sel, str(valor))
    else:
        await pg.fill(sel, str(valor))


async def paso_wiz(pg):
    return await pg.evaluate("()=>typeof wiz!=='undefined'&&wiz?wiz.step:null")


async def abrir_armar_plan(pg):
    """Deudas → «Armá tu plan» → paso 0 → «Empezar» (paso 1)."""
    await ir(pg, 'debts'); await pg.click('#view [data-action=wiz-open]'); await esperar(pg, 500)
    if await paso_wiz(pg) == 0:
        await pg.click('.wiz [data-action=wiz-next]'); await esperar(pg, 450)


async def anotar_wiz(pg, d, ultima=False):
    """Paso 1 de Armá tu plan: una deuda. d = {tipo: card|loan|cuotas, nombre, saldo, tasa (None = «No la sé»), minimo, dia, cuotas}.
    Termina con «Guardar y agregar otra» o, si es la última, con «Ya anoté todas»."""
    await pg.click(f'#wType [data-v={d["tipo"]}]'); await esperar(pg, 150)
    await pg.fill('#wName', d['nombre'])
    if d['tipo'] == 'cuotas':
        await pg.fill('#wMin', str(d['minimo'])); await pg.fill('#wLeft', str(d['cuotas']))
    else:
        await pg.fill('#wBal', str(d['saldo']))
        if d.get('tasa') is None:
            await pg.check('#wUnk'); await pg.click('#sheet.open [data-action=close]'); await pg.wait_for_timeout(800)
        else:
            await pg.fill('#wApr', str(d['tasa']))
        await pg.fill('#wMin', str(d['minimo']))
    await poner(pg, '#wDue', d['dia'])
    await pg.click('.wiz [data-action=wiz-next]' if ultima else '.wiz [data-action=wiz-add]'); await esperar(pg, 450)


async def wiz_hasta(pg, n):
    """Con «Siguiente» (sin tocar lo que trae cada paso) hasta el paso n de Armá tu plan."""
    for _ in range(6):
        if await paso_wiz(pg) == n:
            return True
        if not await pg.locator('.wiz [data-action=wiz-next]').count():
            return False
        await pg.click('.wiz [data-action=wiz-next]'); await esperar(pg, 450)
    return await paso_wiz(pg) == n


async def terminar_wiz(pg):
    """Desde donde esté, hasta «Empezar mi plan» (elige lo que la app sugiere)."""
    for _ in range(10):
        if await pg.locator('[data-action=wiz-finish]').count():
            await pg.click('[data-action=wiz-finish]'); await esperar(pg, 900); await cerrar_recorrido(pg); return True
        for sel in ('.wiz [data-action=wiz-choose]', '.wiz [data-action=wiz-next]'):
            if await pg.locator(sel).count():
                await pg.click(sel); await esperar(pg, 450); break
        else:
            return False
    return False


async def plan_card(pg):
    """Deudas: el texto de la tarjeta «Tu plan» y, aparte, la línea del orden (la que empieza con «Primero…») y la de los dos órdenes."""
    await ir(pg, 'debts')
    return await pg.evaluate("""()=>{const c=document.getElementById('planCard');if(!c)return null;const n=s=>(s||'').replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim();
      const ps=[...c.querySelectorAll('p')].map(p=>n(p.innerText));
      const pf=c.querySelector('#planHead>p.body.rc-fuera');
      return {todo:n(c.innerText),parrafos:ps,pagas_fuera:document.querySelector('#view .rc-ruta')&&pf?n(pf.textContent):null}}""")
    # v8 (spec 6v8.1 fila 31): pagas_fuera es el párrafo «Pagás…», que el camino quita a propósito (.rc-fuera, «Salen»); sin camino, None


# v7.61 (spec cierre de v7.60, punto 9): Tu plan (Deudas) ya no explica por qué va primero una deuda: dice «Lo de más va a {name}.» (solo con lo de más, varias deudas y no solo compras a cuotas),
# «Terminás todo en unos {n} meses.» y la nota de las compras a cuotas. «Cuál va primero», los botones de orden, el ahorro y «¿Por qué este orden?» solo salen si los dos órdenes dan un plan distinto.
# Los meses se comparan con fechaquieta_ref.py (modelo independiente, escrito solo desde el spec); el reloj de estas pruebas es el 2 de octubre de 2026.
sys.path.insert(0, os.path.join(AQUI, '..'))
import fechaquieta_ref as FQ


async def meses_ref(pg, hoy='2026-10-02'):
    S_ = await pg.evaluate("JSON.parse(JSON.stringify(S))")
    rh = [FQ.deuda(d['id'], d['balance'], d['apr'], d['min'], ins=d.get('ins', 0), cuota=d['type'] == 'cuotas') for d in S_['debts'] if d['balance'] > 0.005]
    rp = [FQ.pago_normal(q['debt'], q['date'], q['total'], q.get('interest', 0), q.get('ins', 0), bool(q.get('extra'))) for q in S_['payments']]
    return FQ.n_calendario(FQ.terminas(rh, rp, hoy, S_['budget'], S_['method']))   # v7.113 · 6bl.3: meses de calendario


async def orden_oculto(pg):
    """Deudas › Tu plan: sin «Cuál va primero», sin los botones de orden, sin la puerta «¿Por qué este orden?» y sin la línea del ahorro (los dos órdenes dan el mismo plan)."""
    await ir(pg, 'debts')
    return await pg.evaluate("""()=>{const c=document.getElementById('planCard');return !!c&&!c.querySelector('.chips.order')&&!c.querySelector('[data-action=method]')&&!c.querySelector('[data-action=method-info]')
      &&!c.innerText.includes('Cuál va primero')&&!/menos de intereses|más de intereses|cuestan casi lo mismo|dan lo mismo|los dos órdenes/.test(c.innerText)}""")


async def linea_orden(pg):
    """Deudas › Tu plan: el texto de #planOrder (lo que hace el plan)."""
    await ir(pg, 'debts')
    # v8 (spec 6v8.1 fila 31): con «El camino a casa», «Lo de más va a X.» queda en #planOrder dentro de span.rc-fuera.rc-va-a (lo dice la parada
    # resaltada, que orden_dice mira aparte): se lee el textContent entero. Sin camino, innerText como antes
    return await pg.evaluate("""()=>{const e=document.getElementById('planOrder');if(!e)return '';const rc=!!document.querySelector('#view .rc-ruta');
      return ((rc?e.textContent:e.innerText)||'').replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim()}""")


async def paradas_resaltadas(pg):
    """v8 (spec 6v8.1 fila 31): los nombres de las paradas resaltadas (.rc-va) del camino; None si no hay camino."""
    return await pg.evaluate("""()=>{const r=document.querySelector('#view .rc-ruta');if(!r)return null;
      return [...r.querySelectorAll('.rc-va')].filter(x=>x.getClientRects().length).map(x=>((x.querySelector('.rc-nombre')||x.querySelector('.name')||x).textContent||'').replace(/\\s+/g,' ').trim())}""")


async def orden_dice(pg, nombre, cuotas=False, lang='es'):
    """#planOrder dice exactamente «Lo de más va a {nombre}. Terminás todo en unos {n} meses.» (n del modelo independiente; «en 1 mes» si n es 1) y, con compras a cuotas, su nota. En inglés, las frases en inglés."""
    n = await meses_ref(pg)
    es = lang == 'es'
    # v7.113 · spec 6bl.3 (opción A): N = 0 «este mes», N = 1 «en 1 mes»
    fin = ('Terminás todo este mes.' if n == 0 else 'Terminás todo en 1 mes.' if n == 1 else f'Terminás todo en unos {n} meses.') if es else ('Everything is paid this month.' if n == 0 else 'Everything is paid in 1 month.' if n == 1 else f'Everything is paid in about {n} months.')
    nota = ' Tus compras a cuotas no cobran intereses: se terminan solas, con su cuota.' if es else ' Your installment purchases charge no interest: they end on their own, with their installment.'
    quiero = ((f'Lo de más va a {nombre}. ' if es else f'What you add on top goes to {nombre}. ') if nombre else '') + fin + (nota if cuotas else '')
    # v8 (spec 6v8.1 fila 31): con camino, «Lo de más va a {nombre}» se ve en la parada resaltada: tiene que ser esa deuda (sin nombre: ninguna)
    va = await paradas_resaltadas(pg)
    if va is not None and va != ([nombre] if nombre else []):
        return False
    return await linea_orden(pg) == quiero


async def camino(pg, m):
    """Cambia el camino. Si los botones de orden están (los dos órdenes dan un plan distinto) los toca; si no están, lo pone en el estado, porque con el mismo plan no hay botón."""
    if await pg.locator(f'#planCard [data-action=method][data-m={m}]').count():
        await pg.click(f'#planCard [data-action=method][data-m={m}]')
    else:
        await pg.evaluate(f"S.method='{m}';save();render()")
    await esperar(pg, 600)


async def abrir_deuda_por_nombre(pg, nombre):
    """Deudas: toca la fila de la lista de la deuda que se llama así (abre su hoja). v7.114 · spec 6bq.5b 1: ya no hay tarjeta de carrusel que tocar."""
    await ir(pg, 'debts')
    # v8 (spec 6v8.1 fila 31): en el camino el nombre de la parada va en span.rc-nombre
    ok = await pg.evaluate("""(nm)=>{const txt=n=>{const r=n.querySelector(':scope>.rc-nombre');return r?r.textContent.trim():[...n.childNodes].filter(y=>y.nodeType===3).map(y=>y.textContent).join('').trim()};
      const b=[...document.querySelectorAll('#view .row-btn')].find(x=>{const n=x.querySelector('.name');return n&&txt(n)===nm});
      if(b){b.setAttribute('data-l6l','1');return true}return false}""", nombre)
    if ok:
        await pg.click('#view [data-l6l="1"]'); await esperar(pg, 550)
        await pg.evaluate("()=>document.querySelectorAll('[data-l6l]').forEach(e=>e.removeAttribute('data-l6l'))")
    return ok


def visible_js(sel):
    return "(()=>{const e=document.querySelector('%s');if(!e)return false;const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&getComputedStyle(e).visibility!=='hidden'})()" % sel


async def nueva_deuda_deudas(pg):
    """Deudas → «+ Agregar una deuda» (abre la hoja de deuda nueva)."""
    await ir(pg, 'debts')
    await pg.click('#view button.add, #view [data-action=edit][data-id=""]'); await esperar(pg, 550)


async def guardar_deuda_deudas(pg, d):
    """En la hoja de deuda nueva: el tipo, los campos y «Guardar». d como en anotar_wiz."""
    await pg.click(f'#dType [data-v={d["tipo"]}]'); await esperar(pg, 150)
    await pg.fill('#dName', d['nombre'])
    if d['tipo'] == 'cuotas':
        await pg.fill('#dMin', str(d['minimo'])); await pg.fill('#dLeft', str(d['cuotas']))
    else:
        await pg.fill('#dBal', str(d['saldo'])); await pg.fill('#dApr', str(d['tasa'])); await pg.fill('#dMin', str(d['minimo']))
    await poner(pg, '#dDue', d['dia'])
    await pg.click('#sheet [data-action=debt-save]'); await esperar(pg, 700); await cerrar_hoja(pg)


async def pildora(pg):
    """«Más abajo» (o «More below»): el rectángulo [arriba, abajo, izq, der] si se ve, o None. Se busca por id y, si no, por su texto."""
    return await pg.evaluate("""()=>{let c=document.getElementById('moreCue');
      if(!c)c=[...document.querySelectorAll('button,[role=button]')].find(b=>/^(Más abajo|More below)$/.test(b.textContent.trim()));
      if(!c||c.hidden)return null;const r=c.getBoundingClientRect(),cs=getComputedStyle(c);
      if(cs.visibility==='hidden'||cs.display==='none'||+cs.opacity<0.05||r.width===0||r.height===0||r.bottom<=0||r.top>=innerHeight)return null;
      return [Math.round(r.top),Math.round(r.bottom),Math.round(r.left),Math.round(r.right)]}""")


async def esperar_pildora(pg, max_ms=4000):
    """Espera (mirando cada 100 ms) a que «Más abajo» se vea; devuelve el rectángulo o None."""
    for _ in range(max_ms // 100):
        r = await pildora(pg)
        if r: return r
        await pg.wait_for_timeout(100)
    return None


# ---------- «Más abajo» medida con el reloj de la página (D2: l21, l22, l29) ----------
# Un vigía dentro de la página mira la píldora cada 50 ms y anota [hora de la página en ms, se ve 0/1, se toca 0/1, pestaña, scrollY].
#  - «Se ve»: las mismas reglas de pildora().
#  - «Se toca»: lo que hay en el centro donde se vio por última vez es la píldora (elementFromPoint). Una píldora transparente que se
#    sigue tocando no cuenta como ida (crítica, c07).
# Las horas son las de la página (Date.now(), el mismo reloj que usan sus temporizadores; corre solo después de pg.clock.install):
# lo que tarde Python no corre las cuentas. Si a la página le faltan muestras en una ventana (máquina muy cargada), esa ventana no es
# concluyente y el caso lo intenta otra vez; si no lo logra, sale «inconcluso» (no pasa, pero no es un valor).
VIGIA_JS = r"""()=>{if(window.__vigia)return true;const V=window.__vigia={log:[],ult:null};
  const cue=()=>{let c=document.getElementById('moreCue');if(!c)c=[...document.querySelectorAll('button,[role=button]')].find(b=>/^(Más abajo|More below)$/.test(b.textContent.trim()));return c||null};
  const mira=()=>{const c=cue();let vis=0;
    if(c&&!c.hidden){const r=c.getBoundingClientRect(),cs=getComputedStyle(c);
      if(!(cs.visibility==='hidden'||cs.display==='none'||+cs.opacity<0.05||r.width===0||r.height===0||r.bottom<=0||r.top>=innerHeight)){vis=1;V.ult=[(r.left+r.right)/2,(r.top+r.bottom)/2];}}
    let toca=0;if(c&&V.ult){const e=document.elementFromPoint(V.ult[0],V.ult[1]);toca=e&&(e===c||c.contains(e))?1:0;}
    const o=document.querySelector('.tabs .on');V.log.push([Date.now(),vis,toca,o&&o.dataset?(o.dataset.tab||''):'',Math.round(scrollY)]);};
  mira();V.iv=setInterval(mira,50);return true}"""


async def vigia(pg):
    """Pone el vigía de «Más abajo» en la página (después de la última navegación)."""
    await pg.evaluate(VIGIA_JS)


async def hora_pagina(pg):
    return await pg.evaluate("()=>Date.now()")


async def esperar_hora(pg, t_ms):
    """Espera hasta que el reloj de la página llegue a t_ms."""
    for _ in range(400):
        n = await hora_pagina(pg)
        if n >= t_ms: return n
        await pg.wait_for_timeout(max(20, min(500, int(t_ms - n) + 20)))
    return await hora_pagina(pg)


async def bitacora(pg):
    return await pg.evaluate("()=>window.__vigia?window.__vigia.log:[]")


async def esperar_que_salga(pg, tab=None, desde=0, max_ms=4000):
    """Hora de la página (ms) de la primera muestra del vigía en que «Más abajo» se ve (en esa pestaña, desde esa hora), o None."""
    for _ in range(max_ms // 100 + 1):
        for t, vis, toca, tb, sy in await bitacora(pg):
            if t >= desde and vis and (tab is None or tb == tab):
                return t
        await pg.wait_for_timeout(100)
    return None


def muestras(log, a, b):
    return [x for x in log if a <= x[0] <= b]


def cubre(log, a, b, hueco=400):
    """¿El vigía miró de verdad entre a y b (sin huecos de más de «hueco» ms)? Si no, esa ventana no es concluyente."""
    ts = [x[0] for x in muestras(log, a, b)]
    if not ts or ts[0] > a + hueco or ts[-1] < b - hueco: return False
    return all(y - x <= hueco for x, y in zip(ts, ts[1:]))


def siempre(log, a, b, vis=None, toca=None):
    """Entre a y b (hora de la página) todas las muestras tienen ese «se ve» / «se toca» (y hay al menos una)."""
    m = muestras(log, a, b)
    return bool(m) and all((vis is None or x[1] == vis) and (toca is None or x[2] == toca) for x in m)


def resumen(log, desde, a, b):
    """Para leer el JSON: [segundos desde «desde», se ve, se toca] de las muestras entre a y b, solo donde algo cambia."""
    out, prev = [], None
    for x in muestras(log, a, b):
        k = (x[1], x[2])
        if k != prev: out.append([round((x[0] - desde) / 1000, 2), x[1], x[2]]); prev = k
    return out


async def con_reintentos(nueva, intento, n=3):
    """Corre intento(nueva) → (R, concluyente, claves_de_tiempo) hasta n veces y devuelve el primero concluyente.
    Si ninguno lo es: el último, con sus claves de tiempo pasadas a info_ y «inconcluso» (el caso no pasa, pero no por un valor).
    Los errores de consola de los intentos que no contaron se guardan igual (errores_intento_N)."""
    previos = {}
    for i in range(n):
        R, ok, tiempo = await intento(nueva)
        R['info_intentos'] = i + 1
        if ok:
            R.update(previos); return R
        if i < n - 1: previos.update({f'{k}_intento_{i + 1}': v for k, v in R.items() if k.startswith('errores') and v})
    R = {('info_' + k[3:] + '_sin_medir' if k in tiempo else k): v for k, v in R.items()}
    R['inconcluso'] = 'la página no alcanzó a mirar la píldora a tiempo en %d intentos (máquina muy cargada): %s' % (n, ', '.join(sorted(tiempo)))
    R.update(previos)
    return R
