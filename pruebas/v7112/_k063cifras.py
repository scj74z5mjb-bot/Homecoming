"""v7112/_k063cifras.py · lo que comparten ics_monto.py, por_que_paso4.py y reparto_dos.py (las tres cifras de la sección 3 de la
Revisión del inventario K063: puntos 1, 9 y 10). No es una prueba.

Regla 12: lo esperado sale del spec y de cuentas escritas aquí (en céntimos enteros). De la app solo se usa lo que hace falta para
LLEGAR (el estado en localStorage, shMonth, wizOpen/wizNext, los botones) y para LEER (el DOM, el archivo que baja y las frases de I18N,
que son texto con {huecos}, no números). Ninguna cifra esperada sale de una función de la app.

App: APP=carpeta-de-la-app o APP=ruta/index.html (sin nada, ../../app). Solo se cambia index.html: el resto de la carpeta app/ es el de este
árbol (así un mutante es una copia de index.html y nada más).
"""
import asyncio, atexit, functools, json, os, random, re, shutil, socket, sys, tempfile, threading, traceback
from fractions import Fraction
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(AQUI, '..', '..'))
_h = os.environ.get('APP') or os.path.join(REPO, 'app')
HTML = os.path.join(_h, 'index.html') if os.path.isdir(_h) else os.path.abspath(_h)
_CH = '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
CHROME = os.environ.get('CHROME') or (_CH if os.path.exists(_CH) else None)
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
RELOJ = '2026-10-28T10:00:00-06:00'      # miércoles 28 oct 2026, 10:00 en Costa Rica
KEY = 'homecoming.v7.proto'
LETRA = os.environ.get('FONTCONFIG_FILE', 'la del contenedor')
ERRS = []


# ---------------------------------------------------------------- servir la app (index.html elegido; el resto de app/ de este árbol)
def _puerto():
    for _ in range(200):
        p = random.randint(20000, 60000)
        with socket.socket() as s:
            try:
                s.bind(('127.0.0.1', p)); return p
            except OSError:
                continue
    raise RuntimeError('sin puerto libre')


def servir(html=None):
    html = html or HTML
    d = tempfile.mkdtemp(prefix='v7112k-'); atexit.register(shutil.rmtree, d, True)
    app = os.path.join(REPO, 'app')
    for n in os.listdir(app):
        if n != 'index.html':
            os.symlink(os.path.join(app, n), os.path.join(d, n))
    shutil.copyfile(html, os.path.join(d, 'index.html'))

    class H(SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    srv = ThreadingHTTPServer(('127.0.0.1', _puerto()), functools.partial(H, directory=d))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f'http://127.0.0.1:{srv.server_address[1]}'


# ---------------------------------------------------------------- cuentas (céntimos enteros)
def c(x):
    """monto escrito (con céntimos) → céntimos enteros."""
    return int(round(Fraction(str(x)) * 100))


def unidades(cent):
    """Math.round(cent/100) de JS: las mitades suben (spec 6l T6: todo monto se muestra con money())."""
    q, r = divmod(cent, 100)
    return q + (1 if r >= 50 else 0)


def money(cent, cur='₡'):
    """money() del spec: el símbolo, unidades enteras (mitades hacia arriba), «,» de miles. cent en céntimos."""
    n = unidades(cent)
    return ('-' if n < 0 else '') + cur + f'{abs(n):,}'


def hacia_arriba(cent):
    """colones (o dólares) enteros hacia arriba: ceil(cent/100)."""
    return -(-cent // 100)


# ---------------------------------------------------------------- estado
def deuda(id, name, balance, mn, due, type='card', apr=0, ins=0, **k):
    d = {'id': id, 'onb': False, 'name': name, 'type': type, 'balance': balance, 'apr': apr, 'min': mn, 'due': due, 'ins': ins}
    d.update(k); return d


def estado(debts, budget, lang='es', tema='light', cur='₡', method='snowball', salary=900000, hours=173, essentials=400000, payday=30):
    return {'lang': lang, 'theme': tema, 'cur': cur, 'onboarded': True, 'name': 'Ana', 'nameAsked': True, 'salary': salary, 'hours': hours,
            'essentials': essentials, 'payday': payday, 'budget': budget, 'method': method, 'planDone': True,
            'debts': [dict(d) for d in debts], 'fund': {'balance': 0, 'monthly': 0},
            'yearly': [], 'aguinaldo': 0, 'aguiYear': 2026, 'payments': [], 'toured': True,
            'tips': {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}}


def norm(s):
    return re.sub(r'\s+', ' ', (s or '').replace(' ', ' ').replace(' ', ' ').replace(' ', ' ')).strip()


def ok(R, k, cond, info=None):
    R['ok_' + k] = bool(cond)
    if not cond and info is not None:
        R['info_' + k] = info


def llenar(plantilla, **v):
    """una frase del diccionario con sus {huecos} (texto, no números)."""
    s = plantilla
    for k, x in v.items():
        s = s.replace('{' + k + '}', str(x))
    return s


def sin_tags(s):
    return norm(re.sub(r'<[^>]+>', '', s))


# ---------------------------------------------------------------- páginas
class Nav:
    def __init__(self, b, base):
        self.b, self.base, self.ctxs = b, base, []

    async def abrir(self, e, W=390, H=844, caso='', downloads=False):
        lang, tema = e['lang'], e['theme']
        ctx = await self.b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2, is_mobile=True, has_touch=True,
                                       locale='en-US' if lang == 'en' else 'es-CR', timezone_id='America/Costa_Rica', service_workers='block',
                                       reduced_motion='reduce', color_scheme=tema, accept_downloads=downloads)
        ctx.set_default_timeout(15000); ctx.set_default_navigation_timeout(90000)
        self.ctxs.append(ctx)
        pg = await ctx.new_page(); et = f'{caso} {W} {lang} {tema}'
        pg.on('pageerror', lambda x: ERRS.append((et, 'pageerror: ' + str(x)[:200])))
        pg.on('console', lambda m: ERRS.append((et, 'console: ' + m.text[:200])) if m.type == 'error' and not (m.location or {}).get('url', '').endswith('/favicon.ico') else None)
        await pg.clock.set_fixed_time(RELOJ)
        await pg.goto(self.base + '/manifest.webmanifest')
        await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(e, ensure_ascii=False)])
        await pg.goto(self.base + '/index.html')
        await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
        await pg.wait_for_timeout(400)
        sk = pg.locator('#tourSkip')
        if await sk.count() and await sk.first.is_visible():
            await sk.first.click(); await pg.wait_for_timeout(300)
        return pg

    async def cerrar(self):
        for ctx in self.ctxs:
            await ctx.close()
        self.ctxs = []


async def I18N(pg, lang):
    return await pg.evaluate("l=>I18N[l]", lang)


async def hoja(pg, js, espera=450):
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await pg.wait_for_timeout(200)
    await pg.evaluate("()=>{%s}" % js); await pg.wait_for_timeout(espera)
    abierta = await pg.evaluate("()=>{const s=document.getElementById('sheet');return !!s&&s.classList.contains('open')}")
    if not abierta:
        raise AssertionError('la hoja no se abrió: ' + js)


# Armá tu plan hasta el paso n con los datos guardados (como k063test.JS_PASO): en el paso 4 toca el botón del orden guardado
JS_PASO = ("n=>{closeSheet(true);wiz=null;wizOpen();for(let k=0;k<12&&wiz&&wiz.step<n;k++){const s=wiz.step;if(s===4){const c=document.querySelector("
           "'.wiz [data-action=wiz-choose][data-m='+S.method+']')||document.querySelector('.wiz [data-action=wiz-choose]');if(c)c.click();}"
           "else wizNext();if(!wiz||wiz.step===s)break;}return wiz&&wiz.step}")


async def correr(CASOS, nombre_prueba, extra=None):
    if SOLO and not [n for n, _ in CASOS if n in SOLO]:
        print(json.dumps({'error': 'SOLO no nombra ningún caso', 'SOLO': SOLO, 'casos': [n for n, _ in CASOS]}, ensure_ascii=False))
        raise SystemExit(2)
    base = servir()
    malos, res = [], {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME) if CHROME else await p.chromium.launch()
        for nombre, fn in CASOS:
            if SOLO and nombre not in SOLO:
                continue
            N = Nav(b, base); R = {}
            n0 = len(ERRS)
            try:
                await fn(N, R)
            except Exception:
                R['ok_sin_excepcion'] = False; R['info_excepcion'] = traceback.format_exc()[-900:]
            finally:
                await N.cerrar()
            e = ERRS[n0:]
            R['ok_consola'] = not e
            if e:
                R['info_consola'] = e[:5]
            bad = [k for k, v in R.items() if k.startswith('ok_') and not v]
            res[nombre] = {'ok': not bad, 'malos': bad}
            print(json.dumps({'caso': nombre, **R}, ensure_ascii=False))
            if bad:
                malos.append((nombre, bad))
        await b.close()
    print(json.dumps({'resumen': res, 'html': HTML, 'letra': LETRA, 'reloj': RELOJ, **(extra or {})}, ensure_ascii=False))
    assert not malos, 'fallan: ' + json.dumps(malos, ensure_ascii=False)
    print(nombre_prueba + ': todo bien')
