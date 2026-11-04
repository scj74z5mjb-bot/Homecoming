# v760c.py · arreglo de D3 del constructor (cierre de v7.60, 8 oct): «0» con el número que lo reemplaza
# Lo vio campostest.py (a2, independiente) al correr la suite después de D3: con el «0» de «Intereses incluidos»/del total seleccionado y un texto que entra de un golpe y TERMINA en 0
# («100000» con Playwright fill, un teclado que compone, el autocompletar), amtEdit comparaba el texto de antes («0») con el de ahora («100000»), veía el último 0 igual en los dos y
# decidía que no se había quitado nada y que «10000» entraba antes del 0: el 0 «se iba» y el pago quedaba en ₡10,000 en vez de ₡100,000. D3 solo vale si el 0 sigue ahí, es decir, si NO estaba seleccionado.
# Cada caso falla con ab78764/5c3b6a3 (D3 sin el arreglo) por un valor, no por una excepción. Usa assert: sale con código 1 si algo falla.
# Escrita por quien construye (regla 12: el que la vio fallar primero fue campostest a2, que no escribió quien construye). No comprobado en un teclado real de Android ni en Safari del iPhone.
#
# Uso:  CHROME=/ruta/chromium python v760c.py [carpeta-de-la-app]    (sin argumento: ../app)
#       SOLO=ime python v760c.py        (los casos cuyo id contiene el texto; coma para varios)
#       MOTORES=chromium,webkit         (por defecto los dos; los casos de composición corren solo en chromium: usan CDP)
# Reloj fijo: sábado 3 de octubre de 2026, 10:00 (-06:00). Puertos al azar entre 20000 y 60000.
import asyncio, functools, json, os, random, re, socket, sys, threading, traceback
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


def estado():
    return {'lang': 'es', 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 900000, 'hours': 173, 'essentials': 400000,
            'payday': 30, 'budget': 100000, 'method': 'snowball', 'planDone': True, 'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'aguinaldo': 0, 'payments': [],
            'toured': True, 'tips': {'today': True, 'debts': True, 'money': True, 'pro': True, 'progress': True, 'progress2': True},
            'debts': [{'id': 'd1', 'onb': False, 'name': 'Tarjeta', 'type': 'card', 'balance': 500000, 'apr': 30, 'min': 20000, 'due': 15, 'ins': 0}]}


async def abrir(browser):
    ctx = await browser.new_context(viewport={'width': 390, 'height': 844}, locale='es-CR', timezone_id='America/Costa_Rica', service_workers='block', reduced_motion='reduce')
    ctx.set_default_timeout(15000); ctx.set_default_navigation_timeout(60000)
    pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
    pg.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' and 'Failed to load resource' not in m.text else None)
    await pg.clock.install(time=RELOJ)
    await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(estado())])
    await pg.goto(BASE + '/index.html')
    try: await pg.wait_for_function(LISTA_JS, timeout=30000)
    except Exception: pass
    await pg.wait_for_timeout(900)
    return ctx, pg, errs


async def cero(pg, sel=None):
    """Abre la hoja del ahorro («Lo del ahorro»), deja el campo con «0» y con el foco (el valor se pone antes de enfocar, como cuando la hoja lo trae), y devuelve un lector.
    sel: None = el cursor al final; 'todo' = el 0 seleccionado; 'inicio' = el cursor antes del 0."""
    await pg.evaluate("()=>shFund('add')"); await pg.wait_for_timeout(500)
    await pg.evaluate("""([s])=>{const e=document.getElementById('fAmt');e.blur();e.value='0';e.focus();
      if(s==='todo')e.setSelectionRange(0,1);else if(s==='inicio')e.setSelectionRange(0,0);else e.setSelectionRange(1,1);}""", [sel])


async def leer(pg):
    return await pg.evaluate("()=>{const e=document.getElementById('fAmt');return {v:e.value,c:e.selectionStart,n:num('fAmt')}}")


async def componer(cdp, pg, textos, confirmar):
    """Un teclado que compone: cada paso reemplaza el texto en composición; al final lo confirma."""
    for t in textos:
        await cdp.send('Input.imeSetComposition', {'text': t, 'selectionStart': len(t), 'selectionEnd': len(t)}); await pg.wait_for_timeout(50)
    if confirmar is not None:
        await cdp.send('Input.insertText', {'text': confirmar}); await pg.wait_for_timeout(80)


CASOS = []


def caso(id, solo_chromium=False):
    def d(fn): CASOS.append((id, solo_chromium, fn)); return fn
    return d


@caso('sel-01')
async def sel_01(b, errs_out):
    """Con el «0» seleccionado, un texto que entra de un golpe y termina en 0 lo reemplaza entero: «100000» → «100,000», «5000» → «5,000», «50» → «50», «10» → «10», «5» → «5»
    (antes del arreglo: «10,000», «500», «5», «1» … porque el último 0 se tomaba por el 0 de antes). «00» de un golpe sobre el 0 seleccionado queda «00» (no se quitan ceros de la
    izquierda salvo el caso de D3: el 0 que sigue ahí); tecleado número por número da «0». No es parte de lo decidido y no se prueba."""
    ctx, pg, errs = await abrir(b); errs_out.extend(errs)
    obt = {}
    for texto, esperado in (('100000', '100,000'), ('5000', '5,000'), ('50', '50'), ('10', '10'), ('5', '5'), ('2500', '2,500')):
        await cero(pg, 'todo'); await pg.keyboard.insert_text(texto); obt['todo+' + texto] = (await leer(pg))['v']
    await ctx.close()
    malos = {k: v for k, v in obt.items() if v != {'100000': '100,000', '5000': '5,000', '50': '50', '10': '10', '5': '5', '2500': '2,500'}[k.split('+')[1]]}
    assert not malos, f'con el 0 seleccionado: {malos}'
    return obt


@caso('sel-02')
async def sel_02(b, errs_out):
    """Playwright fill() (selecciona todo y escribe de golpe) sobre un campo que trae «0» — lo que hizo campostest a2 con «Intereses incluidos» y el total del pago: «100000» → «100,000»"""
    ctx, pg, errs = await abrir(b); errs_out.extend(errs)
    await pg.evaluate("()=>shFund('add')"); await pg.wait_for_timeout(500)
    await pg.evaluate("()=>{const e=document.getElementById('fAmt');e.blur();e.value='0';}")
    await pg.fill('#fAmt', '100000'); a = await leer(pg)
    await ctx.close()
    assert a['v'] == '100,000' and a['n'] == 100000, a
    return a


@caso('sel-03')
async def sel_03(b, errs_out):
    """Controles de D3 que NO deben cambiar: sin selección, el 0 se va («5000» con el cursor al final, al principio) y tecleado número por número (con el 0 seleccionado o no)"""
    ctx, pg, errs = await abrir(b); errs_out.extend(errs)
    obt = {}
    await cero(pg, None); await pg.keyboard.insert_text('5000'); obt['final+5000'] = (await leer(pg))['v']
    await cero(pg, 'inicio'); await pg.keyboard.insert_text('5000'); obt['inicio+5000'] = (await leer(pg))['v']
    await cero(pg, 'inicio'); await pg.keyboard.insert_text('50'); obt['inicio+50'] = (await leer(pg))['v']
    await cero(pg, None); await pg.keyboard.insert_text('0'); obt['final+0'] = (await leer(pg))['v']
    await cero(pg, 'todo'); await pg.keyboard.type('5000'); obt['todo+tecleado 5000'] = (await leer(pg))['v']
    await cero(pg, None); await pg.keyboard.type('5000'); obt['final+tecleado 5000'] = (await leer(pg))['v']
    await cero(pg, None); await pg.keyboard.type('.5'); obt['final+.5'] = (await leer(pg))['v']
    await ctx.close()
    esperado = {'final+5000': '5,000', 'inicio+5000': '5,000', 'inicio+50': '50', 'final+0': '0', 'todo+tecleado 5000': '5,000', 'final+tecleado 5000': '5,000', 'final+.5': '0.5'}
    assert obt == esperado, obt
    return obt


@caso('ime-sel', True)
async def ime_sel(b, errs_out):
    """Un teclado que compone «5000» sobre el «0» seleccionado deja «5,000» (antes del arreglo «500»), y sin selección (cursor al final o al principio) también «5,000»"""
    ctx, pg, errs = await abrir(b); errs_out.extend(errs)
    cdp = await ctx.new_cdp_session(pg); obt = {}
    for sel in ('todo', None, 'inicio'):
        await cero(pg, sel); await componer(cdp, pg, ['5', '50', '500', '5000'], '5000'); obt[str(sel)] = (await leer(pg))['v']
    await ctx.close()
    assert obt == {'todo': '5,000', 'None': '5,000', 'inicio': '5,000'}, obt
    return obt


async def principal():
    solo = [s for s in os.environ.get('SOLO', '').split(',') if s]
    motores = [m for m in os.environ.get('MOTORES', 'chromium,webkit').split(',') if m]
    malos = []; n = 0
    async with async_playwright() as p:
        for motor in motores:
            b = await (p.webkit.launch() if motor == 'webkit' else p.chromium.launch(executable_path=CHROME, args=['--no-sandbox']))
            for id, solo_chromium, fn in CASOS:
                if solo and not any(s in id for s in solo): continue
                if solo_chromium and motor != 'chromium': continue
                errs = []
                try:
                    r = await fn(b, errs)
                    if errs: raise AssertionError('errores de consola: ' + ' | '.join(errs[:3]))
                    print(json.dumps({'caso': id, 'motor': motor, 'res': 'PASA', 'datos': r}, ensure_ascii=False)); n += 1
                except AssertionError as e:
                    print(json.dumps({'caso': id, 'motor': motor, 'res': 'FALLA', 'por': str(e)[:500]}, ensure_ascii=False)); malos.append((id, motor)); n += 1
                except Exception:
                    print(json.dumps({'caso': id, 'motor': motor, 'res': 'EXCEPCION', 'por': traceback.format_exc()[-600:]}, ensure_ascii=False)); malos.append((id, motor)); n += 1
            await b.close()
    print(f'--- {n} corridas, {len(malos)} con problema: {malos}')
    assert n > 0, 'ningún caso corrió'
    assert not malos, f'fallaron: {malos}'


asyncio.run(principal())
