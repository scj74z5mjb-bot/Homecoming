"""_v790.py · lo que comparte arreglos.py (prueba independiente de la v7.90, spec «## 6ah, v7.90»). No es una prueba.

Regla 12: la escribió un agente que NO construye la v7.90, solo desde el texto de 6ah (y de lo que 6ah cita: «Gestos», 6e8 «Volver a donde estabas»,
P8 b, 6q.2 R2 y R11, 6u.2 B1, nota a7 de la v7.50), sin leer el código que 6ah arregla. De la app se usa solo lo que ya existía en la v7.89 para LLEGAR
(el estado en localStorage, S, save(), render(), tab, shBgGroup, shBgSplit, shHand, shEss, shDebt, shPay, wizOpen, closeSheet, isDark, I18N, y los
ids y data-action de las hojas) y para LEER (el valor de los campos, S, localStorage, el texto de la hoja, #sheet y su posición).
Los gestos son toques de verdad: Chromium con hasTouch e isMobile, y CDP Input.dispatchTouchEvent (uno o dos dedos).
"""
import asyncio, json, os, re, shutil, subprocess, sys, tempfile, traceback, atexit

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v780'))
sys.path.insert(0, os.path.join(AQUI, '..', 'lista6l'))
from _comun import APP, BASE, FUENTE, KEY_POR_DEFECTO, esperar, vigilar, cerrar_recorrido, servir, deuda  # noqa: E402,F401
from _v780 import est_base, grp_de, gasto, MAQUETA_A, RELOJ, IDS, LETRA, async_playwright  # noqa: E402,F401

_CH = '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
CHROME = os.environ.get('CHROME') or (_CH if os.path.exists(_CH) else None)
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
# V790_INIT=archivo.js[,otro.js]: un guion que se pone antes de cargar cada página. Solo para probar la prueba (la maqueta de mutantes.sh);
# la prueba de verdad corre sin él.
EXTRA_INIT = [open(p, encoding='utf-8').read() for p in os.environ.get('V790_INIT', '').split(',') if p]
ANCHOS = [(440, 956), (320, 568)]
NOMBRE_ES = {'casa': 'Casa', 'comida': 'Comida', 'pasajes': 'Pasajes o gasolina', 'familia': 'Familia y salud', 'gustos': 'Gustitos'}
CLAVE_NOMBRE = {'casa': 'g_casa', 'comida': 'pf_g_com', 'pasajes': 'pf_g_pas', 'familia': 'g_familia', 'gustos': 'pf_g_gus'}


# ---------------------------------------------------------------- la v7.89 congelada (para «queda como hoy» de D2)
# Es app/ de proto/v790 @ 637de9cf, igual a la del último commit de la app de la v7.89 (7e6aba4d). V789=<carpeta> para usar otra.
V789_COMMIT = '7e6aba4d'
_V789 = {}


def v789():
    if 'p' in _V789:
        return _V789['p']
    p = os.environ.get('V789')
    if p:
        _V789['p'] = os.path.abspath(p) if os.path.isfile(os.path.join(p, 'index.html')) else None
        return _V789['p']
    repo = os.path.abspath(os.path.join(AQUI, '..', '..'))
    tmp = tempfile.mkdtemp(prefix='v790-v789-')
    try:
        a = subprocess.run(['git', '-C', repo, 'archive', V789_COMMIT, 'app'], capture_output=True, check=True).stdout
        subprocess.run(['tar', '-x', '-C', tmp], input=a, check=True)
        _V789['p'] = os.path.join(tmp, 'app') if os.path.isfile(os.path.join(tmp, 'app', 'index.html')) else None
    except Exception:
        _V789['p'] = None
    if _V789['p'] is None:
        shutil.rmtree(tmp, True)
    else:
        atexit.register(shutil.rmtree, tmp, True)
    return _V789['p']


_SRV = {}


def base_de(carpeta):
    if carpeta is None:
        return BASE
    if carpeta not in _SRV:
        _SRV[carpeta] = servir(os.path.abspath(carpeta))
    return f'http://127.0.0.1:{_SRV[carpeta].server_address[1]}'


# ---------------------------------------------------------------- estados
def est(lang='es', gastos=(), **k):
    """Salario ₡1,150,000, lo básico ₡800,000 repartido como la maqueta A de 6u.6 (Casa 300,000…), PRO prendido, día de pago 24, una tarjeta."""
    e = est_base(grp=grp_de(MAQUETA_A), gastos=list(gastos), lang=lang)
    e['debts'] = [deuda('d1', 'Tarjeta BAC', 'card', 300000, 25000, 15)]
    e['budget'] = 50000
    e.update(k)
    return e


def gastos_casa():
    """Casa: ₡50,000 (25 oct), ₡20,000 (26 oct) y ₡9,000 (27 oct) → te quedan ₡221,000 de ₡300,000 (reloj 28 oct, período desde el 24)."""
    return [gasto(1, '2026-10-25', 50000, 'casa'), gasto(2, '2026-10-26', 20000, 'casa'), gasto(3, '2026-10-27', 9000, 'casa')]


# ---------------------------------------------------------------- abrir páginas
async def abrir(b, W=440, H=956, est_=None, tema='light', tema_app=None, lang=None, carpeta=None, portapapeles=False, reloj=RELOJ):
    """Página nueva: teléfono con tema `tema` (prefers-color-scheme), la app con S.theme = `tema_app` (por defecto el mismo), idioma, reloj fijo,
    reducir movimiento (las hojas no se animan: lo que se mide es dónde quedan), toques de verdad."""
    lang = lang or (est_ or {}).get('lang', 'es')
    o = dict(viewport={'width': W, 'height': H}, device_scale_factor=2, is_mobile=True, has_touch=True,
             locale='en-US' if lang == 'en' else 'es-CR', timezone_id='America/Costa_Rica', service_workers='block',
             reduced_motion='reduce', color_scheme=tema)
    ctx = await b.new_context(**o)
    ctx.set_default_timeout(10000); ctx.set_default_navigation_timeout(60000)
    if portapapeles:
        await ctx.grant_permissions(['clipboard-read', 'clipboard-write'])
    for x in EXTRA_INIT:
        await ctx.add_init_script(x)
    pg = await ctx.new_page(); errs = []; vigilar(pg, errs)
    await pg.clock.set_fixed_time(reloj)
    base = base_de(carpeta)
    if est_ is not None:
        e = dict(est_); e['theme'] = tema_app or tema; e['lang'] = lang
        await pg.goto(base + '/manifest.webmanifest')
        await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY_POR_DEFECTO, json.dumps(e, ensure_ascii=False)])
    await pg.goto(base + '/index.html')
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await esperar(pg, 500)
    await cerrar_recorrido(pg)
    return ctx, pg, errs


async def tu_plata(pg):
    await pg.click('.tabs [data-tab=savings]'); await esperar(pg, 500)


async def js(pg, codigo, espera=700):
    """Abre una hoja con su función de entrada (lo que hace el botón que la abre)."""
    await pg.evaluate(codigo); await esperar(pg, espera)


HOJA_JS = """()=>{const s=document.getElementById('sheet'),r=s.getBoundingClientRect(),b=document.getElementById('sheetBody');
  const h=b&&b.querySelector('h3,h2');return {abierta:s.classList.contains('open'),full:s.classList.contains('full'),top:r.top,st:s.scrollTop,
  titulo:h?h.innerText.replace(/\\s+/g,' ').trim():'',texto:b?b.innerText.replace(/\\s+/g,' ').trim().slice(0,400):'',
  foco:document.activeElement?(document.activeElement.id||document.activeElement.getAttribute('data-action')||document.activeElement.tagName):null,
  winY:scrollY,vv:window.visualViewport?visualViewport.offsetTop:0}}"""


async def hoja(pg):
    return await pg.evaluate(HOJA_JS)


async def valor(pg, sel):
    return await pg.evaluate("(s)=>{const e=document.querySelector(s);return e?e.value:null}", sel)


def cifra(v):
    """El valor de un campo de monto como número: «350,000» → 350000; «12,500.00» → 12500.0; None si no se lee."""
    if v is None:
        return None
    s = str(v).replace(',', '').replace(' ', '').replace('\u00a0', '').replace('\u202f', '')
    try:
        return float(s)
    except ValueError:
        return None


async def pegar(pg, sel, texto):
    """Pegar de verdad: el texto en el portapapeles y Ctrl+V en el campo vacío (Chromium: evento paste e input insertFromPaste)."""
    await pg.fill(sel, '')
    await pg.click(sel)
    await pg.evaluate("(s)=>navigator.clipboard.writeText(s)", texto)
    await pg.keyboard.press('Control+V'); await esperar(pg, 150)
    return await valor(pg, sel)


async def diccionario(pg):
    return await pg.evaluate("()=>JSON.parse(JSON.stringify({es:I18N.es,en:I18N.en}))")


# ---------------------------------------------------------------- dedos (CDP)
class Dedos:
    def __init__(self, pg):
        self.pg = pg; self.s = None

    async def _s(self):
        if not self.s:
            self.s = await self.pg.context.new_cdp_session(self.pg)
        return self.s

    async def mandar(self, tipo, puntos):
        s = await self._s()
        await s.send('Input.dispatchTouchEvent', {'type': tipo, 'touchPoints': [{'x': x, 'y': y, 'id': i} for i, (x, y) in puntos]})

    async def gesto(self, caminos, pasos=12, pausa=0.016, leer=None, soltar=True):
        """caminos: [(id, x0, y0, x1, y1)]; todos los dedos bajan juntos, se mueven en `pasos` y se sueltan. leer(): se llama con los dedos abajo
        a la mitad y al final del movimiento; devuelve la lista de lo leído."""
        lecturas = []
        await self.mandar('touchStart', [(i, (x0, y0)) for i, x0, y0, _, _ in caminos])
        for k in range(1, pasos + 1):
            pts = [(i, (x0 + (x1 - x0) * k / pasos, y0 + (y1 - y0) * k / pasos)) for i, x0, y0, x1, y1 in caminos]
            await self.mandar('touchMove', pts)
            await asyncio.sleep(pausa)
            if leer and k in (pasos // 2, pasos):
                lecturas.append(await leer())
        if soltar:
            await self.mandar('touchEnd', [])
        return lecturas


# ---------------------------------------------------------------- restaurar un archivo (Ajustes › Más › Restaurar)
async def restaurar(pg, datos):
    f = tempfile.NamedTemporaryFile('w', suffix='.json', delete=False, encoding='utf-8'); json.dump(datos, f, ensure_ascii=False); f.close()
    await pg.click('header [data-action=settings]'); await esperar(pg, 550)
    await pg.set_input_files('#restoreFile', f.name); await esperar(pg, 700)
    c = False
    if await pg.locator('#confirmYes').count() and await pg.is_visible('#confirmYes'):
        await pg.click('#confirmYes'); await esperar(pg, 800); c = True
    os.unlink(f.name)
    await cerrar_recorrido(pg)
    return c


# ---------------------------------------------------------------- resultado
def ok(R, k, cond, info=None):
    R['ok_' + k] = bool(cond)
    if info is not None and not cond:
        R['info_' + k] = info
    return bool(cond)


def resultado(R):
    malos = [k for k, v in R.items() if k.startswith('ok_') and not v]
    if 'excepcion' in R:
        malos.append('excepcion')
    if any(v for k, v in R.items() if k.startswith('errores')):
        malos.append('errores de consola')
    return malos


def es_control(k):
    return k.startswith('ok_control')


async def correr(casos, quien):
    """Corre los casos (SOLO=b1,d3 elige). Cada caso imprime un JSON con sus ok_*; los ok_control_* tienen que pasar en la v7.89 y en la v7.90,
    los demás ok_* son el arreglo (fallan con la v7.89). Al final: assert sin casos que fallen."""
    fallan = []
    resumen = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for nombre, fn in casos:
            if SOLO and nombre not in SOLO:
                continue
            t0 = asyncio.get_event_loop().time()
            try:
                R = await fn(b)
            except Exception as ex:
                R = {'excepcion': (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:400],
                     'traza': [l.strip() for l in traceback.format_exc().splitlines() if 'v790' in l][-4:]}
            malos = resultado(R)
            ctl = [k for k in malos if es_control(k)]
            arr = [k for k in malos if not es_control(k)]
            R['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos[:30]) + (f' (y {len(malos) - 30} más)' if len(malos) > 30 else '')
            R['_controles'] = 'pasan' if not ctl else 'FALLAN: ' + ', '.join(ctl)
            R['_comprobaciones'] = sum(1 for k in R if k.startswith('ok_'))
            R['_segundos'] = round(asyncio.get_event_loop().time() - t0, 1)
            print(json.dumps({'caso': nombre, 'app': FUENTE, 'letra': LETRA, **R}, ensure_ascii=False, default=str))
            sys.stdout.flush()
            resumen[nombre] = {'arreglo': 'pasa' if not arr else 'falla', 'controles': 'pasan' if not ctl else 'fallan',
                               'errores_consola': 'errores de consola' in malos, 'excepcion': 'excepcion' in R}
            if malos:
                fallan.append(nombre)
        await b.close()
    print(json.dumps({'resumen': quien, 'casos': resumen, 'fallan': fallan}, ensure_ascii=False)); sys.stdout.flush()
    assert not fallan, quien + ' falla: ' + ', '.join(fallan)
