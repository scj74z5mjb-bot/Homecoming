# tui/_tui.py · lo que comparten las pruebas de la interfaz de 6l T (T4 Ajustes, T5 recorrido, T8 errores de los videos). No es una prueba.
# Estilo de qtest.py y lista6l/_comun.py: Playwright, un JSON por caso, claves «ok_*» que deben ser verdaderas, «info_*» solo se imprimen,
# «errores*» (consola y página) deben estar vacíos; assert al final.
#
# Uso de cada caso:  CHROME=/ruta/chrome python tui/u01.py [carpeta-de-la-app | URL]   (o APP=carpeta; sin nada: ../../app desde este archivo)
#                    MOTOR=chromium|webkit|ambos   (por defecto, lo que diga el caso: los del candado y el recorrido corren en los dos)
# La carpeta se sirve con http.server en un puerto al azar entre 20000 y 60000, verificado libre (service workers bloqueados).
#
# Regla 12: estas pruebas se escribieron desde el spec (6l T4, T5, T8 y 6l S 6–7) y las maquetas aprobadas (docs/investigacion/2026-10-05/propuestas),
# por un agente que no construye. PREPARAR: estado escrito a mano en localStorage (forma de iniciotest.py) y clics de verdad. LEER: la pantalla
# (DOM, estilos calculados, rectángulos). Lo que todavía no existe se busca por su texto o por su papel, y si no está la clave ok_* queda en false
# (nunca una excepción por un selector que falta).
import asyncio, atexit, functools, json, os, random, re, shutil, socket, sys, tempfile, threading, traceback
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from _pant781 import toca_afuera  # v7.81 · spec 6v.2 d: una pantalla completa no tiene afuera; se cierra con «‹ Atrás»

AQUI = os.path.dirname(os.path.abspath(__file__))
FUENTE = (sys.argv[1] if len(sys.argv) > 1 else os.environ.get('APP')) or os.path.join(AQUI, '..', '..', 'app')
_CH = '/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
CHROME = os.environ.get('CHROME') or (_CH if os.path.exists(_CH) else None)
KEY_POR_DEFECTO = 'homecoming.v7.proto'
RELOJ = '2026-10-06T10:00:00-06:00'   # martes 6 de octubre de 2026, 10 a. m. en Costa Rica


def _puerto():
    for _ in range(200):
        p = random.randint(20000, 60000)
        with socket.socket() as s:
            try:
                s.bind(('127.0.0.1', p)); return p
            except OSError:
                continue
    raise RuntimeError('sin puerto libre entre 20000 y 60000')


class _H(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def servir(carpeta):
    for _ in range(20):
        try:
            srv = ThreadingHTTPServer(('127.0.0.1', _puerto()), functools.partial(_H, directory=carpeta)); break
        except OSError:
            continue   # el puerto se ocupó entre la prueba y el uso: otro
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def _carpeta(f):
    return os.path.dirname(os.path.abspath(f)) if f.endswith('.html') else os.path.abspath(f)


if FUENTE.startswith('http'):
    APP = FUENTE
    BASE = FUENTE.rsplit('/', 1)[0] if FUENTE.endswith('.html') else FUENTE.rstrip('/')
else:
    _SRV = servir(_carpeta(FUENTE))
    BASE = f'http://127.0.0.1:{_SRV.server_address[1]}'
    APP = BASE + '/index.html'


def html_app():
    if FUENTE.startswith('http'):
        return None
    return open(os.path.join(_carpeta(FUENTE), 'index.html'), encoding='utf-8').read()


def interruptor(nombre):
    """¿La app trae «const NOMBRE=true»? (spec 6l S: los interruptores van junto a SW_DEDO)."""
    h = html_app()
    return bool(h) and re.search(r'\bconst\s+' + nombre + r'\s*=\s*true\b', h) is not None


def app_con(nombre, valor=False):
    """Copia de la app con «const NOMBRE=valor». Devuelve (APP, BASE) de la copia, o None si la app no tiene el interruptor."""
    h = html_app()
    if not h:
        return None
    pat = re.compile(r'\bconst\s+' + nombre + r'\s*=\s*true\b')
    if not pat.search(h):
        return None
    src = _carpeta(FUENTE)
    d = tempfile.mkdtemp(prefix='tui-' + nombre + '-'); atexit.register(shutil.rmtree, d, True)
    for x in os.listdir(src):
        p = os.path.join(src, x)
        if os.path.isfile(p) and x != 'index.html':
            shutil.copy(p, d)
        elif os.path.isdir(p):
            os.symlink(p, os.path.join(d, x))
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(pat.sub('const %s=%s' % (nombre, 'true' if valor else 'false'), h, 1))
    s = servir(d)
    b = f'http://127.0.0.1:{s.server_address[1]}'
    return b + '/index.html', b


# ---------- estado escrito a mano (forma de iniciotest.py / lista6l) ----------
def deuda(id, name, type, balance, min, due, apr=None, **k):
    d = {'id': id, 'onb': False, 'name': name, 'type': type, 'balance': balance, 'apr': (0 if type == 'cuotas' else 30) if apr is None else apr,
         'min': min, 'due': due, 'ins': 0}
    d.update(k); return d


def estado(debts, payments=(), **k):
    e = {'lang': 'es', 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': 'Ana', 'nameAsked': True, 'salary': 1450000, 'hours': 173,
         'essentials': 800000, 'payday': 24, 'budget': 160000, 'method': 'snowball', 'planDone': True, 'debts': list(debts),
         'fund': {'balance': 0, 'monthly': 60000}, 'yearly': [], 'aguinaldo': 0, 'payments': list(payments), 'toured': True,
         'tips': {'today': True, 'debts': True, 'money': True, 'progress': True}, 'earned': []}
    e.update(k); return e


def pago(id, debt, date, total, interest=0):
    return {'id': id, 'debt': debt, 'date': date, 'total': total, 'interest': interest, 'ins': 0}


def tres_deudas():
    """Tres deudas con pago en octubre después del 6 (la lista del mes trae 3 pagos)."""
    return [deuda('d1', 'Tarjeta BAC', 'card', 900000, 140000, 15, apr=34),
            deuda('d2', 'Préstamo coope', 'loan', 2500000, 90000, 20, apr=22),
            deuda('d3', 'Tarjeta Promerica', 'card', 400000, 30000, 28, apr=38)]


# ---------- ayudas ----------
async def esperar(pg, ms=450):
    await pg.wait_for_timeout(ms)


def vigilar(pg, errs):
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
    pg.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' and not m.location.get('url', '').endswith('/favicon.ico') else None)


def limpio(s):
    return re.sub(r'\s+', ' ', (s or '').replace(' ', ' ').replace(' ', ' ')).strip()


async def la_key(pg):
    try:
        k = await pg.evaluate("()=>typeof KEY==='string'?KEY:null")
    except Exception:
        k = None
    return k or KEY_POR_DEFECTO


async def inyectar(pg, est, base=None, app=None):
    """Escribe el estado desde una página del mismo origen que NO es la app y abre la app."""
    base = base or BASE; app = app or APP
    key = await la_key(pg)
    await pg.goto(base + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [key, json.dumps(est)])
    await pg.goto(app); await esperar(pg, 1000)


async def ir(pg, tab):
    await pg.click(f'.tabs [data-tab={tab}]'); await esperar(pg, 550)


async def hoja_abierta(pg):
    return await pg.evaluate("()=>{const s=document.getElementById('sheet');return !!s&&s.classList.contains('open')}")


async def confirm_abierta(pg):
    return await pg.evaluate("()=>{const s=document.getElementById('confirm');return !!s&&s.classList.contains('open')}")


async def recorrido_abierto(pg):
    return await pg.evaluate("()=>{const t=document.getElementById('tour');return !!t&&!t.hidden&&t.getBoundingClientRect().height>0}")


async def cerrar_hoja(pg):
    for _ in range(6):
        if not await hoja_abierta(pg):
            return
        await toca_afuera(pg, position={'x': 100, 'y': 8}, force=True); await esperar(pg, 500)


# El candado (T4c): «fija el body (position:fixed; top:-Y)». Se lee del estilo calculado del body, sin suponer cómo lo pone el código.
CANDADO_JS = """()=>{const b=document.body,cs=getComputedStyle(b),h=getComputedStyle(document.documentElement);
  const sh=document.getElementById('sheet');return {pos:cs.position,top:parseFloat(cs.top)||0,topRaw:cs.top,scrollY:Math.round(scrollY),htmlOverflow:h.overflowY,bodyOverflow:cs.overflowY,full:!!(sh&&sh.classList.contains('open')&&sh.classList.contains('full'))}}"""


async def candado(pg):
    return await pg.evaluate(CANDADO_JS)


def fijo_en(c, y, tol=2, pantalla=False):
    """El body está fijo y su top es −y (con tolerancia).
    v7.83.1 · spec 6z.6: con una pantalla completa abierta (#sheet.full) el candado no fija el body: la página se queda en y, sin scroll
    (overflow:hidden en html). Solo en ese caso se acepta esa forma; las hojas de abajo siguen con el body fijo. pantalla=True: la escena
    empezó con una pantalla completa y la hoja de abajo se abrió desde ella (el candado sigue en esa forma hasta soltarse)."""
    if c and (c.get('full') or pantalla) and c['pos'] != 'fixed':
        return c['htmlOverflow'] == 'hidden' and abs(c['scrollY'] - y) <= tol
    return bool(c) and c['pos'] == 'fixed' and abs(c['top'] + y) <= tol


def suelto_en(c, y, tol=2):
    # v7.83.1 · 6z.6: suelto también es sin overflow:hidden en html (el candado de pantalla completa no queda puesto)
    return bool(c) and c['pos'] != 'fixed' and c.get('htmlOverflow') != 'hidden' and abs(c['scrollY'] - y) <= tol


async def rect(pg, sel):
    return await pg.evaluate("(s)=>{const e=document.querySelector(s);if(!e)return null;const r=e.getBoundingClientRect();return {top:r.top,bottom:r.bottom,left:r.left,right:r.right,w:r.width,h:r.height}}", sel)


# Colores: un token CSS resuelto a rgb() en el mismo lugar donde se usa (los tokens cambian de noche).
COLOR_TOKEN_JS = """(tok)=>{const d=document.createElement('span');d.style.color='var('+tok+')';document.body.appendChild(d);const c=getComputedStyle(d).color;d.remove();return c}"""


async def token(pg, tok):
    return await pg.evaluate(COLOR_TOKEN_JS, tok)


async def boton_por_texto(pg, patron, dentro='body', visible=True):
    """El primer botón (o role=button) cuyo texto, limpio y sin «‹»/«›», calza con el patrón (regex de JS, sin lookbehind).
    Lo marca con data-tui="1" y devuelve su texto, o None."""
    return await pg.evaluate("""([p,c,vis])=>{document.querySelectorAll('[data-tui]').forEach(e=>e.removeAttribute('data-tui'));const re=new RegExp(p);
      const box=document.querySelector(c)||document.body;
      const L=[...box.querySelectorAll('button,[role=button],a[href]')].filter(b=>{if(b.closest('#confirm')&&!(document.getElementById('confirm')||{}).classList?.contains('open'))return false;
        const t=b.innerText.replace(/[\\u2039\\u203a]/g,'').replace(/\\s+/g,' ').trim();if(!re.test(t))return false;
        if(!vis)return true;const r=b.getBoundingClientRect(),cs=getComputedStyle(b);return r.width>0&&r.height>0&&cs.visibility!=='hidden'&&+cs.opacity>0.05});
      const b=L[0];if(!b)return null;b.setAttribute('data-tui','1');return b.innerText.replace(/\\s+/g,' ').trim()}""", [patron, dentro, visible])


async def tocar_texto(pg, patron, dentro='body'):
    t = await boton_por_texto(pg, patron, dentro)
    if t is None:
        return False
    await pg.click('[data-tui="1"]'); await esperar(pg, 550)
    return True


async def limpiar(pg):
    """Cierra lo que haya quedado abierto (confirmación, hojas) para que el paso siguiente no falle por un clic tapado."""
    if await confirm_abierta(pg):
        await pg.evaluate("()=>{try{answer(false)}catch(e){}}"); await esperar(pg, 300)
    await cerrar_hoja(pg)


async def ajustes_abrir(pg):
    await limpiar(pg)
    await pg.click('header [data-action=settings]'); await esperar(pg, 650)


async def fila_ajuste(pg, rotulo):
    """La fila de Ajustes cuyo texto empieza con el rótulo, dondequiera que esté (hoja o pantalla). {texto, rot, val} o None."""
    return await pg.evaluate("""(r)=>{const b=[...document.querySelectorAll('button,[role=button]')].find(x=>!x.closest('#confirm')&&x.getClientRects().length&&x.innerText.replace(/\\s+/g,' ').trim().startsWith(r));
      if(!b)return null;b.setAttribute('data-tui-f','1');const v=b.querySelector('.val');return {texto:b.innerText.replace(/[\\u203a]/g,'').replace(/\\s+/g,' ').trim(),val:v?v.innerText.trim():null}}""", rotulo)


async def tocar_fila_ajuste(pg, rotulo):
    f = await fila_ajuste(pg, rotulo)
    if not f:   # v8 · spec 6v8.1 fila 24: Ajustes va en grupos y solo «Tus números» entra abierto; si la fila está en un grupo cerrado, se toca su rótulo, como una persona
        cab = await pg.evaluate("""(r)=>{const b=[...document.querySelectorAll('#view .aj-cuerpo[hidden] button')].find(x=>x.textContent.replace(/\\s+/g,' ').trim().startsWith(r));
          return b?'#'+b.closest('.aj-cuerpo').id.replace('ajCuerpo-','ajCab-'):null}""", rotulo)
        if cab:
            await pg.click(cab); await esperar(pg, 200)
            f = await fila_ajuste(pg, rotulo)
    if not f:
        return False
    await pg.click('[data-tui-f="1"]'); await pg.evaluate("()=>document.querySelectorAll('[data-tui-f]').forEach(e=>e.removeAttribute('data-tui-f'))"); await esperar(pg, 600)
    return True


# ---------- dedo: toques de verdad (Chromium, CDP) y sintéticos (WebKit) ----------
async def cdp(pg):
    try:
        return await pg.context.new_cdp_session(pg)
    except Exception:
        return None


async def dedo_arrastre(pg, x, y0, y1, pasos=12, cs=None):
    """Un dedo que arrastra de (x,y0) a (x,y1). En Chromium, con eventos táctiles de verdad (CDP); si no hay CDP (WebKit), con la rueda:
    el mismo desplazamiento pedido (WebKit de Playwright no tiene dedo de verdad). Devuelve 'dedo' o 'rueda'."""
    cs = cs or await cdp(pg)
    if cs:
        await cs.send('Input.dispatchTouchEvent', {'type': 'touchStart', 'touchPoints': [{'x': x, 'y': y0}]})
        for i in range(1, pasos + 1):
            await cs.send('Input.dispatchTouchEvent', {'type': 'touchMove', 'touchPoints': [{'x': x, 'y': y0 + (y1 - y0) * i / pasos}]})
            await pg.wait_for_timeout(16)
        await cs.send('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': []})
        await esperar(pg, 700)
        return 'dedo'
    await pg.mouse.move(x, y0)
    await pg.mouse.wheel(0, y0 - y1); await esperar(pg, 700)
    return 'rueda'


async def rueda(pg, x, y, dy):
    await pg.mouse.move(x, y); await pg.mouse.wheel(0, dy); await esperar(pg, 600)


# ---------- muestreo cuadro a cuadro (recorrido) ----------
MUESTREO_INI = """(cfg)=>{window.__tuiM=[];window.__tuiOn=true;const t0=performance.now();window.__tuiClk=null;
  if(!window.__tuiClkL){window.__tuiClkL=1;['pointerdown','touchstart','click'].forEach(ev=>window.addEventListener(ev,()=>{if(window.__tuiOn&&window.__tuiClk==null)window.__tuiClk=Math.round(performance.now()-window.__tuiT0);},true));}window.__tuiT0=t0;
  const op=e=>{if(!e)return null;if(e.hidden)return 0;let o=1;for(let x=e;x&&x!==document.documentElement;x=x.parentElement){const s=getComputedStyle(x);if(s.display==='none'||s.visibility==='hidden')return 0;o*=+s.opacity;}return Math.round(o*1000)/1000;};
  const vis=e=>{if(!e||e.hidden)return 0;const r=e.getBoundingClientRect();if(!(r.width>0&&r.height>0))return 0;return op(e);};
  const f=()=>{if(!window.__tuiOn)return;const q=s=>document.querySelector(s);const tg=cfg.objetivo?q(cfg.objetivo):null,ref=cfg.ref?q(cfg.ref):null;
    const edges=[...document.querySelectorAll('#tourLayer .tour-e,#tourLayer .tour-c')];const marco=edges.length?Math.max(...edges.map(vis)):vis(q('#tourHole'));
    const capa=vis(q('#tourLayer')),hole=q('#tourHole'),hr=hole&&!hole.hidden?hole.getBoundingClientRect():null,tr=q('#tour');
    window.__tuiM.push({t:Math.round(performance.now()-t0),obj:tg?Math.round(tg.getBoundingClientRect().top*10)/10:null,ref:ref?Math.round(ref.getBoundingClientRect().top*10)/10:null,
      marco,capa,tarjeta:vis(tr),hole:hr?[Math.round(hr.top),Math.round(hr.bottom),Math.round(hr.left),Math.round(hr.right)]:null,
      pos:getComputedStyle(document.body).position,sy:Math.round(scrollY),ti:typeof tourI!=='undefined'?tourI:null});
    requestAnimationFrame(f);};requestAnimationFrame(f);}"""


async def muestreo_ini(pg, objetivo=None, ref=None):
    await pg.evaluate(MUESTREO_INI, {'objetivo': objetivo, 'ref': ref})


async def muestreo_fin(pg):
    return await pg.evaluate("()=>{window.__tuiOn=false;return window.__tuiM||[]}")


async def muestreo_toque(pg):
    """Cuándo (ms desde que empezó el muestreo) llegó el primer toque o clic."""
    return await pg.evaluate("()=>window.__tuiClk")


def viaje(M, campo='obj', umbral=1.0):
    """Del muestreo: cuándo empieza y termina a moverse lo que se mide (su borde de arriba en la pantalla). Devuelve (t_ini, t_fin, distancia)."""
    xs = [m for m in M if m.get(campo) is not None]
    if len(xs) < 2:
        return None, None, 0
    ini = fin = None
    for a, b in zip(xs, xs[1:]):
        if abs(b[campo] - a[campo]) >= umbral:
            if ini is None:
                ini = a['t']
            fin = b['t']
    return ini, fin, round(xs[-1][campo] - xs[0][campo], 1)


# ---------- recorrido ----------
async def recorrido_hoy(pg):
    """Abre el recorrido de Hoy como lo abre «Ver el recorrido otra vez» (startTour('today') es lo que llama ese botón; con Ajustes en pantalla
    completa el botón puede cambiar de lugar, así que se llama la función que el spec no cambia)."""
    await pg.evaluate("()=>{try{startTour('today',0)}catch(e){}}"); await esperar(pg, 900)


async def tour_paso(pg):
    return await pg.evaluate("()=>typeof tourI!=='undefined'?tourI:null")


# ---------- el corredor de un caso ----------
def motores_pedidos(por_defecto):
    m = (os.environ.get('MOTOR') or '').strip().lower()
    if m in ('chromium', 'webkit'):
        return [m]
    if m == 'ambos':
        return ['chromium', 'webkit']
    return por_defecto


def correr(nombre, fn, motores=('chromium',)):
    """Corre el caso en cada motor (fn(nueva, motor) → dict), junta las claves (las de WebKit con «_wk» al final), imprime un JSON y termina con
    assert (falla si alguna «ok_*» es falsa, hubo excepción o errores de consola)."""
    async def principal():
        TODO = {}
        async with async_playwright() as p:
            for motor in motores_pedidos(list(motores)):
                b = await (p.chromium.launch(executable_path=CHROME) if motor == 'chromium' else p.webkit.launch())

                async def nueva(W=390, H=724, reloj=RELOJ, locale='es-CR', reducir=False, init=None, tactil=True, oscuro=False, app=None, **kw):
                    """Contexto de teléfono: con dedo (has_touch, is_mobile en Chromium; WebKit de Playwright no acepta is_mobile)."""
                    opts = dict(viewport={'width': W, 'height': H}, locale=locale, service_workers='block',
                                reduced_motion='reduce' if reducir else 'no-preference', color_scheme='dark' if oscuro else 'light', **kw)
                    if tactil:
                        opts['has_touch'] = True
                        if motor == 'chromium':
                            opts['is_mobile'] = True; opts['device_scale_factor'] = 3
                    ctx = await b.new_context(**opts)
                    ctx.set_default_timeout(10000); ctx.set_default_navigation_timeout(60000)
                    if init: await ctx.add_init_script(init)
                    pg = await ctx.new_page(); errs = []; vigilar(pg, errs)
                    if reloj: await pg.clock.install(time=reloj)
                    await pg.goto(app or APP); await esperar(pg, 700)
                    return ctx, pg, errs
                try:
                    R = await fn(nueva, motor)
                except Exception as ex:
                    R = {'excepcion': (type(ex).__name__ + ': ' + str(ex).splitlines()[0] if str(ex) else type(ex).__name__)[:400],
                         'traza': [l.strip() for l in traceback.format_exc().splitlines() if 'tui' in l][-4:]}
                await b.close()
                suf = '' if motor == 'chromium' else '_wk'
                for k, v in R.items():
                    TODO[k + suf] = v
        malos = [k for k, v in TODO.items() if k.startswith('ok_') and not v]
        malos += [k for k in TODO if k.startswith('excepcion')]
        errs = [x for k, v in TODO.items() if k.startswith('errores') for x in (v or [])]
        if errs: malos.append('errores de consola')
        TODO['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos)
        print(json.dumps({'caso': nombre, 'app': FUENTE, **TODO}, ensure_ascii=False, indent=1)); sys.stdout.flush()
        assert not malos, nombre + ' falla: ' + ', '.join(malos)
    asyncio.run(principal())


# ---------- la hoja (o pantalla) de un dato de Ajustes (T4b) ----------
DATO_JS = """(tit)=>{const vis=e=>{if(!e)return false;const r=e.getBoundingClientRect(),cs=getComputedStyle(e);return r.width>1&&r.height>1&&cs.visibility!=='hidden'&&cs.display!=='none'&&+cs.opacity>0.05};
  const txt=e=>e.innerText.replace(/[\\u2039\\u203a]/g,'').replace(/\\s+/g,' ').trim();const conf=document.getElementById('confirm');
  const fuera=e=>!!e.closest('#confirm');
  const btns=[...document.querySelectorAll('button,[role=button]')].filter(b=>vis(b)&&!fuera(b));
  const g=btns.find(b=>/^(Guardar|Save)$/.test(txt(b)));
  const fld=[...document.querySelectorAll('input,select,textarea')].find(e=>vis(e)&&!fuera(e)&&!e.closest('#tour'));
  const seg=[...document.querySelectorAll('.seg')].find(e=>vis(e)&&!fuera(e));
  const ancla=g||seg||fld;let at=null;
  if(ancla){const ar=ancla.getBoundingClientRect();at=btns.filter(b=>/^(Atrás|Back)$/.test(txt(b))&&(ancla.compareDocumentPosition(b)&Node.DOCUMENT_POSITION_FOLLOWING)&&b.getBoundingClientRect().top>=ar.bottom-2)
      .sort((a,b)=>a.getBoundingClientRect().top-b.getBoundingClientRect().top)[0]||null;}
  let lab=null;if(fld){const L=fld.labels&&fld.labels.length?fld.labels[0]:null;if(L){const r=L.getBoundingClientRect(),cs=getComputedStyle(L);
      lab={texto:txt(L),w:r.width,h:r.height,clip:cs.clip,clipPath:cs.clipPath,display:cs.display,visibility:cs.visibility,ariaHidden:L.getAttribute('aria-hidden')};
      lab.aLaVista=cs.display!=='none'&&cs.visibility!=='hidden'&&r.width>2&&r.height>2&&(cs.clip==='auto'||cs.clip==='')&&(cs.clipPath==='none'||cs.clipPath==='');}}
  /* v7.66.8 · spec 6r.16 («3 A»): con la hoja abierta, las filas de Ajustes se quedan atrás, oscurecidas, y la fila tocada dice el nombre del dato
     (dicho en la pregunta: «el nombre del dato sale dos veces»). Lo de T4b es que DENTRO de la hoja el rótulo no repita el título: se cuenta solo ahí. */
  const enHoja=e=>{const s=document.getElementById('sheet');return !(s&&s.classList.contains('open'))||!!e.closest('#sheet');};
  const repetido=tit?[...document.querySelectorAll('label,p,span,div')].filter(e=>vis(e)&&!fuera(e)&&enHoja(e)&&e.children.length===0&&e.id!=='fullT'&&txt(e)===tit).length:null; /* v7.81 · spec 6v.2 b/c: en una pantalla completa el título está en #fullT (la franja de arriba); es el título, no un rótulo repetido */
  const titulo=tit?[...document.querySelectorAll('h1,h2,h3')].some(h=>vis(h)&&txt(h)===tit)||(!!document.getElementById('sheet')&&document.getElementById('sheet').classList.contains('full')&&vis(document.getElementById('fullT'))&&txt(document.getElementById('fullT'))===tit):null; /* v7.81 · spec 6v.2 b/c: en una pantalla completa (#sheet.full) el h3 va escondido y el título se lee de #fullT */
  if(at)at.setAttribute('data-tui-at','1');
  return {guardar:g?g.getBoundingClientRect().bottom:null,ancla:ancla?ancla.tagName+(ancla.id?'#'+ancla.id:''):null,campo:fld?(fld.id||fld.tagName):null,
    atras:at?{top:at.getBoundingClientRect().top,texto:txt(at),color:getComputedStyle(at).color}:null,label:lab,titulo,rotuloVisibleRepetido:repetido,
    confirm:!!conf&&conf.classList.contains('open')}}"""


async def dato(pg, titulo=None):
    return await pg.evaluate(DATO_JS, titulo)


async def tocar_atras_dato(pg):
    """Toca el «Atrás» que va debajo de «Guardar» (lo marca DATO_JS)."""
    await pg.evaluate("()=>document.querySelectorAll('[data-tui-at]').forEach(e=>e.removeAttribute('data-tui-at'))")
    d = await dato(pg)
    if not d['atras']:
        return False
    await pg.click('[data-tui-at="1"]'); await esperar(pg, 600)
    return True


async def nombre_accesible(pg, campo_id, nombre):
    """¿El campo tiene ese nombre para el lector de pantalla? (lo calcula Playwright: label, aria-label o aria-labelledby)."""
    for rol in ('textbox', 'spinbutton', 'combobox'):
        loc = pg.get_by_role(rol, name=nombre, exact=True)
        n = await loc.count()
        for i in range(n):
            if await loc.nth(i).evaluate("(e,id)=>e.id===id", campo_id):
                return True
    return False


# ---------- el círculo que «toca» «Ya pagué» (T5, paso 2) ----------
# Se busca por su forma, no por un id: un elemento (o ::before/::after de «Ya pagué» o de algo adentro) redondo, de 14 a 100 px, con el centro sobre
# el botón «Ya pagué» (#view [data-action=pay]). Devuelve lo que se ve de él: color, opacidad, transform y cuántas animaciones corren.
CIRCULO_JS = """()=>{const b=document.querySelector('#view [data-action=pay]');if(!b)return {boton:false};const br=b.getBoundingClientRect();
  const redondo=(cs,w,h)=>{if(!(w>=14&&w<=100&&Math.abs(w-h)<=3))return false;const r=cs.borderTopLeftRadius;return /%$/.test(r)?parseFloat(r)>=40:parseFloat(r)>=0.4*w;};
  const alfa=c=>{const m=c.match(/rgba?\\(([^)]+)\\)/);if(!m)return 1;const p=m[1].split(/[ ,\\/]+/).filter(Boolean);return p.length>3?parseFloat(p[3]):1;};
  const gris=c=>{const m=c.match(/rgba?\\(([^)]+)\\)/);if(!m)return false;const p=m[1].split(/[ ,\\/]+/).filter(Boolean).map(parseFloat);return Math.abs(p[0]-p[1])<=40&&Math.abs(p[1]-p[2])<=40;};
  let best=null;
  for(const e of document.querySelectorAll('body *')){if(e===b||e.contains(b))continue;const r=e.getBoundingClientRect();if(!(r.width>=14&&r.width<=100))continue;
    const cx=(r.left+r.right)/2,cy=(r.top+r.bottom)/2;if(!(cx>=br.left&&cx<=br.right&&cy>=br.top-4&&cy<=br.bottom+4))continue;const cs=getComputedStyle(e);
    if(!redondo(cs,r.width,r.height)||cs.display==='none'||cs.visibility==='hidden')continue;
    best={tipo:'elemento',id:e.id||null,cls:String(e.className||''),w:r.width,h:r.height,cx:cx-(br.left+br.right)/2,cy:cy-(br.top+br.bottom)/2,fondo:cs.backgroundColor,opacidad:+cs.opacity,
      transform:cs.transform,anim:e.getAnimations().filter(a=>a.playState==='running').length,pe:cs.pointerEvents,el:e};break;}
  if(!best){for(const e of [b,...b.querySelectorAll('*')]){for(const ps of ['::before','::after']){const cs=getComputedStyle(e,ps);if(!cs.content||cs.content==='none')continue;
      const w=parseFloat(cs.width),h=parseFloat(cs.height);if(!redondo(cs,w,h)||cs.display==='none'||cs.visibility==='hidden')continue;
      best={tipo:ps,w,h,fondo:cs.backgroundColor,opacidad:+cs.opacity,transform:cs.transform,
        anim:e.getAnimations({subtree:true}).filter(a=>a.playState==='running'&&a.effect&&a.effect.pseudoElement===ps).length,pe:cs.pointerEvents};break;}if(best)break;}}
  if(!best)return {boton:true,hay:false};const el=best.el;delete best.el;
  if(el){let o=1;for(let x=el;x&&x!==document.documentElement;x=x.parentElement)o*=+getComputedStyle(x).opacity;best.opacidadTotal=o;}
  best.translucido=alfa(best.fondo)*(best.opacidadTotal!=null?best.opacidadTotal:best.opacidad)<0.95&&alfa(best.fondo)*(best.opacidadTotal!=null?best.opacidadTotal:best.opacidad)>0.02;
  best.gris=gris(best.fondo);best.hay=true;best.boton=true;return best}"""


async def circulo(pg):
    return await pg.evaluate(CIRCULO_JS)


async def circulo_se_mueve(pg, ms=1500, cada=100):
    """¿Cambia lo que se ve del círculo (transform u opacidad) en ms milisegundos? Devuelve (cambia, muestras)."""
    xs = []
    for _ in range(ms // cada):
        c = await circulo(pg)
        xs.append((c.get('transform'), round(c.get('opacidad') or 0, 3), c.get('anim')) if c.get('hay') else None)
        await pg.wait_for_timeout(cada)
    vals = set(x[:2] for x in xs if x)
    return len(vals) > 1, xs


async def tocar(pg, sel, ms=550):
    """Toca (con el dedo) lo primero que calza con sel. Si no se puede tocar (no está, está tapado o fuera de la pantalla), lo pulsa con click() del DOM
    y lo anota; devuelve 'dedo', 'dom' o None (no existe). Así una prueba no se cae por excepción cuando la interfaz cambió: falla por el valor."""
    loc = pg.locator(sel).first
    if not await loc.count():
        return None
    try:
        await loc.tap(timeout=3000); await esperar(pg, ms); return 'dedo'
    except Exception:
        ok = await pg.evaluate("(s)=>{const e=document.querySelector(s);if(!e)return false;e.click();return true}", sel)
        await esperar(pg, ms)
        return 'dom' if ok else None
