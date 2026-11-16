# ttxttest.py · spec 6l T (Wilmer, 5 y 6 oct) y 6l Q «Decidido (Wilmer, 5 oct, dale a todo)»: textos y matemática (usa assert).
#   t1*  T1 opción A: «¿Cuál me conviene?» corta (why_mine, why_aval_a, why_snow_a; sin why_ex ni la regla de la semana; ≤ 30 palabras con título y botón;
#        la negrita viene del diccionario) y plan_aval coordinado con 11b (con empate arriba no dice «la que cobra más intereses»)
#   t2*  T2 compra a cuotas: wz_cuo_note en negrita con el texto nuevo; wz_type_cuo_h de 14 palabras, sin «tasa cero, minicuotas, Credix»
#   t3*  T3 tarrito de noche: el vidrio entre las monedas pasa a noche (≤ 1,3 × el vidrio claro del vacío, 8 de 8 imágenes), el contorno no queda
#        oscuro por dentro, y es solo conversión de color (el día y la forma de cada imagen de noche no cambian)
#   t6*  T6 opción A: Hoy solo con el número (sin billetera); «Ver de dónde sale ›» lleva a «Tu mes» en Tu plata con el título a la vista; se quitan
#        shUntil() y sus claves; «−» en las salidas de «Tu mes»; cuando no alcanza, el consejo corto (r_short_b) arriba en Tu plata
#   q1*  6l Q (1): lo de más NUNCA va a «Faltan de anotar» mientras haya una deuda tuya con saldo (rank/simulate), el paso 4 no la ofrece ni la sugiere
#        como primera, y mathcheck.py lo verifica
#   q1d  (v7.57) el paso 4 tampoco la sugiere cuando los mínimos del mes cierran las deudas tuyas;  t6g  claves muertas del recibo
#   q2*  6l Q (2): el error de dedo trae de vuelta «Faltan de anotar» solo si faltan ₡5,000 o más (en dólares: $10; regla que salió al escribir la prueba)
# Cada caso falla POR VALOR con 1ab6204 (salvo los controles, marcados «control», que pasan con 1ab6204 y con lo nuevo). pruebas/ttxt-LEEME.md tiene caso → cita → por qué falla.
#
# Uso:   CHROME=/ruta/chrome python ttxttest.py [carpeta-de-la-app]     (o APP=carpeta; sin nada: ../app desde este archivo)
#        SOLO=t1a python ttxttest.py      un caso (varios: SOLO=t1a,t6b; un prefijo: SOLO=t6)
#        MOTOR=webkit python ttxttest.py  lo mismo en WebKit (motor de Safari de escritorio; no es el Safari de iPhone)
#        REF=carpeta  la app de 1ab6204 para t3c (si no, se saca de git: git show 1ab6204:app/index.html)
# Convención: claves «ok_*» deben ser verdaderas; «info_*» solo se imprimen; «errores» (consola y página) deben estar vacíos.
# Cómo se prepara y cómo se lee (regla 12; escrito desde el spec 6l T/Q y las maquetas 01–14, sin el código que lo va a hacer pasar):
#  - PREPARAR: bienvenida, Deudas, «+ Agregar una deuda», Armá tu plan y las hojas con clics de verdad; cuando hace falta un estado que no se arma con un par de
#    clics, se escribe a mano en localStorage desde una página del mismo origen que no es la app (como iniciotest.py). Reloj fijo: 6 oct 2026, 10:00 (Costa Rica).
#  - LEER: la pantalla (innerText, estilos calculados, píxeles). I18N, simulate y rank solo donde el spec nombra la clave o la función.
import asyncio, atexit, functools, json, os, random, re, shutil, socket, subprocess, sys, tempfile, threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright
from _pant781 import toca_afuera  # v7.81 · spec 6v.2 d: una pantalla completa no tiene afuera; se cierra con «‹ Atrás»
V8_ENTRAR = "(async()=>{const q=s=>document.querySelector(s),s=q('#view>section.th');if(!s){q('[data-action=onb-finish]').click();return}const g=s.querySelector('[data-action=th-sig]'),f=c=>new Promise(r=>{const k=()=>c()?r():requestAnimationFrame(k);k()});g.click();g.click();await f(()=>__v8Th().prog>=1);s.querySelector('[data-action=onb-finish]').click();await f(()=>!__v8Th().saliendo&&!q('#view>section.onb-reveal'))})()"  # v8 · spec 6v8.1 fila 29: «Tus horas» en dos páginas; «Siguiente» dos veces (deja la cifra y pasa), «Entrar» y la salida hasta Hoy; sin la v8, el clic de antes

AQUI = os.path.dirname(os.path.abspath(__file__))
FUENTE = (sys.argv[1] if len(sys.argv) > 1 else os.environ.get('APP')) or os.path.join(AQUI, '..', 'app')
_CH = '/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
CHROME = os.environ.get('CHROME') or (_CH if os.path.exists(_CH) else None)
MOTOR = os.environ.get('MOTOR', 'chromium')
SOLO = os.environ.get('SOLO')
TMP = tempfile.mkdtemp(prefix='ttxttest-'); atexit.register(shutil.rmtree, TMP, True)
RELOJ = '2026-10-06T10:00:00-06:00'
FALTA = 'Faltan de anotar'
STORE_KEY = 'homecoming.v7.proto'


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


def _base(f):
    if f.startswith('http'):
        return (f.rsplit('/', 1)[0] if f.endswith('.html') else f.rstrip('/')), None
    c = os.path.dirname(os.path.abspath(f)) if f.endswith('.html') else os.path.abspath(f)
    s = servir(c)
    return f'http://127.0.0.1:{s.server_address[1]}', c


BASE, CARPETA = _base(FUENTE)
APP = BASE + '/index.html'


def carpeta_ref():
    """La app de 1ab6204 (para t3c): REF=carpeta, o git show 1ab6204:app/index.html desde este repo o /home/user/Homecoming."""
    r = os.environ.get('REF')
    if r:
        return os.path.abspath(r)
    for g in (AQUI, CARPETA or AQUI, '/home/user/Homecoming'):
        try:
            html = subprocess.run(['git', '-C', g, 'show', '1ab6204:app/index.html'], capture_output=True, check=True).stdout
        except Exception:
            continue
        d = os.path.join(TMP, 'ref'); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'wb').write(html)
        return d
    return None


# ---------- estado escrito a mano (forma de iniciotest.py / lista6l/_comun.py) ----------
def deuda(id, name, type, balance, min, due=10, apr=30, **k):
    d = {'id': id, 'onb': False, 'name': name, 'type': type, 'balance': balance, 'apr': apr, 'min': min, 'due': due, 'ins': 0}
    d.update(k); return d


def estado(debts, **k):
    e = {'lang': 'es', 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 900000, 'hours': 173,
         'essentials': 400000, 'payday': 30, 'budget': 100000, 'method': 'snowball', 'planDone': True, 'debts': list(debts),
         'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'aguinaldo': 0, 'payments': [], 'toured': True,
         'tips': {'today': True, 'debts': True, 'money': True, 'progress': True}}
    e.update(k); return e


# ---------- ayudas ----------
async def esperar(pg, ms=450):
    await pg.wait_for_timeout(ms)


def vigilar(pg, errs):
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
    pg.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' and not m.location.get('url', '').endswith('/favicon.ico') else None)


def limpio(s):
    return re.sub(r'\s+', ' ', (s or '').replace(' ', ' ').replace(' ', ' ')).strip()


def palabras(s):
    return len([w for w in re.split(r'\s+', limpio(s)) if re.search(r'\w', w)])


async def sin_consejos(pg):
    await pg.evaluate("()=>{try{S.tips={today:true,debts:true,money:true,progress:true};S.toured=true;save(true);}catch(e){}}")


async def cerrar_recorrido(pg):
    sk = pg.locator('#tourSkip')
    if await sk.count() and await sk.first.is_visible():
        await sk.first.click(); await esperar(pg, 400)


async def bienvenida(pg, debt='100000', pay='20000', sal='900000'):
    await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 350)
    if await pg.locator('#onbName').count():
        await pg.click('[data-action=onb-skip]'); await esperar(pg, 350)
    for v in (debt, pay, sal):
        await pg.fill('#onbIn', v); await pg.select_option('#onbDay', '15') if await pg.locator('#onbDay').count() else None; await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 350)
    await pg.click('[data-action=onb-h-skip]'); await esperar(pg, 350)   # v7.66 · spec 6o.3 (U6): la pregunta de horas; «No sé» = 40 h (173 al mes, como antes)
    if await pg.evaluate("onbStep===5"): await pg.click('[data-action=onb-h-skip]'); await esperar(pg, 350)   # U6 5d: con el aviso «por hora», «No sé» otra vez pasa
    await pg.evaluate(V8_ENTRAR); await esperar(pg, 500)
    await cerrar_recorrido(pg); await sin_consejos(pg)


async def ir(pg, tab):
    await pg.click(f'.tabs [data-tab={tab}]'); await esperar(pg, 550)


async def hoja_abierta(pg):
    return await pg.evaluate("()=>{const s=document.getElementById('sheet');return !!s&&s.classList.contains('open')}")


async def cerrar_hoja(pg):
    for _ in range(6):
        if not await hoja_abierta(pg):
            return
        await toca_afuera(pg, position={'x': 100, 'y': 8}); await esperar(pg, 450)


async def hoja_txt(pg):
    return limpio(await pg.evaluate("()=>{const e=document.getElementById('sheetBody')||document.getElementById('sheet');return e?e.innerText:''}"))


async def inyectar(pg, est):
    await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [STORE_KEY, json.dumps(est)])
    await pg.goto(APP); await esperar(pg, 900)
    await sin_consejos(pg)


async def agregar_deuda(pg, name, bal, minimo, apr='30', due='10', tipo='card'):
    await ir(pg, 'debts')
    await pg.click('#view [data-action=edit]'); await esperar(pg, 500)
    await pg.click(f'#dType [data-v={tipo}]')
    await pg.fill('#dName', name); await pg.fill('#dBal', bal); await pg.fill('#dApr', apr); await pg.fill('#dMin', minimo); await (pg.select_option('#dDue', due) if await pg.evaluate("document.getElementById('dDue').tagName") == 'SELECT' else pg.fill('#dDue', due))   # v8 · 6v8.23: lista; en una versión vieja, campo
    await pg.click('[data-action=debt-save]'); await esperar(pg, 650)


async def deudas_S(pg):
    return sorted([[d['name'], d['balance'], d['min']] for d in await pg.evaluate("S.debts")])


async def corregir_saldo(pg, did, saldo):
    """Toca la fila de la deuda en Deudas, «Cambiar», escribe el saldo y «Guardar». Devuelve el aviso que salió ('' si ninguno)."""
    await ir(pg, 'debts')
    await pg.click(f'#view [data-action=dhist][data-id="{did}"]'); await esperar(pg, 500)
    await pg.click('#sheet [data-action=edit]'); await esperar(pg, 500)
    await pg.fill('#dBal', saldo); await pg.click('[data-action=debt-save]'); await esperar(pg, 250)
    aviso = await pg.evaluate("(()=>{const e=document.getElementById('toast');return e&&e.classList.contains('on')?e.textContent:''})()")
    await esperar(pg, 500); await cerrar_hoja(pg)
    return aviso


async def tocar_texto(pg, raiz, texto):
    """Toca el botón (o enlace) dentro de raiz cuyo texto empieza con texto. Devuelve False si no hay."""
    h = await pg.evaluate_handle("""([r,t])=>{const R=document.querySelector(r)||document;return [...R.querySelectorAll('button,a,[role=button]')].find(b=>b.offsetParent!==null&&b.innerText.replace(/\\s+/g,' ').trim().startsWith(t))||null}""", [raiz, texto])
    el = h.as_element()
    if not el:
        return False
    await el.click(); await esperar(pg, 600); return True


# ===================== T1 · «¿Cuál me conviene?» opción A =====================
# v7.101 · spec 6ba.7 (Wilmer, 5 nov 07:02:39Z): «Tu plan empieza por {name}.» sale de la hoja «¿Cuál me conviene?» cuando hay dos o más deudas vivas: en su lugar, el rótulo gris «Empezás por» (wz5_k_start) y el nombre de la deuda grande en negrita (#whyHero .mx-name, 700), con las dos explicaciones debajo. `mine` queda solo para el diccionario (why_mine sigue existiendo en t1d); `start` es el rótulo nuevo
T1_ES = {'start': 'Empezás por', 'mine': 'Tu plan empieza por {name}.', 'aval': 'Primero la que cobra más intereses: casi siempre pagás menos.',
         'snow': 'Primero la más pequeña: la ves en cero antes.', 'aval_b': 'Primero la que cobra más intereses:', 'snow_b': 'Primero la más pequeña:',
         'h': '¿Cuál me conviene?', 'door': '¿Por qué este orden?'}
T1_EN = {'start': 'You start with', 'mine': 'Your plan starts with {name}.', 'aval': 'Highest interest first: you usually pay less.',
         'snow': 'Smallest first: you see it at zero sooner.', 'aval_b': 'Highest interest first:', 'snow_b': 'Smallest first:',
         'h': 'Which one is better for me?', 'door': None}
DOS = [deuda('a1', 'Tarjeta', 'card', 80000, 10000, apr=36), deuda('b1', 'Préstamo', 'loan', 600000, 30000, apr=12)]
# v7.61 (spec cierre de v7.60, punto 9): «¿Por qué este orden?» en Deudas solo sale si los dos órdenes dan un plan distinto. Con DOS (la más pequeña es también la más cara) la puerta no sale;
# DOS_DIF cambia las tasas (Tarjeta al 12 %, Préstamo al 36 %): bola de nieve y avalancha dan 14 meses los dos pero ₡158,993 y ₡152,970 de intereses (modelo independiente fechaquieta_ref)
DOS_DIF = [deuda('a1', 'Tarjeta', 'card', 80000, 10000, apr=12), deuda('b1', 'Préstamo', 'loan', 600000, 30000, apr=36)]


async def abrir_why(pg):
    """En Deudas › Tu plan, la puerta que abre la hoja «¿Cuál me conviene?» (data-action=method-info; si no está, por el texto de la puerta)."""
    await ir(pg, 'debts')
    b = pg.locator('#view [data-action=method-info]')
    if await b.count():
        await b.first.scroll_into_view_if_needed(); await b.first.click(); await esperar(pg, 600); return True
    return await tocar_texto(pg, '#view', '¿Por qué') or await tocar_texto(pg, '#view', '¿Cuál')


async def lee_why(pg):
    return await pg.evaluate("""()=>{const B=document.getElementById('sheetBody')||document.getElementById('sheet');
      const ps=[...B.querySelectorAll('p')].filter(p=>p.offsetParent!==null).map(p=>p.innerText.replace(/\\s+/g,' ').trim()).filter(Boolean);
      const st=[...B.querySelectorAll('strong,b')].map(s=>s.innerText.replace(/\\s+/g,' ').trim());
      const h=(B.querySelector('h3,h2')||{}).innerText||'',btn=[...B.querySelectorAll('button')].filter(b=>b.offsetParent!==null).map(b=>b.innerText.trim());
      const nm=B.querySelector('#whyHero .mx-name');   /* v7.101 · 6ba.7: el nombre grande de «Empezás por» */
      return {ps,st,h:h.trim(),btn,todo:B.innerText,nombre:nm?nm.innerText.trim():null,peso:nm?+getComputedStyle(nm).fontWeight:null}}""")


async def t1_hoja(nueva, lang, T):
    ctx, pg, errs = await nueva(); R = {}
    await inyectar(pg, estado(DOS_DIF, lang=lang, budget=60000, method='snowball'))   # v7.61 (spec cierre de v7.60, punto 9): con DOS la puerta de Deudas ya no sale; DOS_DIF sí
    R['ok_abre'] = await abrir_why(pg)
    w = await lee_why(pg); R['info_parrafos'] = w['ps']; R['info_negritas'] = w['st']
    # v7.101 · 6ba.7: antes «Tu plan empieza por Tarjeta.» (con negrita); ahora el rótulo «Empezás por» y el nombre grande en negrita (700) arriba de las dos explicaciones, en ese orden
    R['ok_tres_lineas_en_orden'] = w['ps'][:3] == [T['start'], T['aval'], T['snow']] and w['nombre'] == 'Tarjeta'
    R['ok_negrita_del_diccionario'] = w['st'][:2] == [T['aval_b'], T['snow_b']] and (w['peso'] or 0) >= 700
    R['ok_sin_ejemplo_why_ex'] = not re.search(r'₡\s?90,000|1,000|\b36\s?%', w['todo'])
    R['ok_sin_regla_semana'] = not re.search(r'semana de trabajo|week of work', w['todo'])
    total = palabras(w['h']) + sum(palabras(p) for p in w['ps']) + palabras(w['nombre'] or '') + sum(palabras(b) for b in w['btn'])   # v7.101: el nombre grande ya no está en un párrafo; se cuenta aparte
    R['info_palabras'] = total
    R['ok_hasta_30_palabras'] = total <= 30
    R['errores'] = errs; await ctx.close(); return R


async def t1a(nueva):
    """T1 A (ES): Deudas con Tarjeta ₡80,000 al 36 % y Préstamo ₡600,000 al 12 %, bola de nieve. La hoja dice, en este orden y con la negrita de la maqueta 01:
       «Tu plan empieza por Tarjeta.» · «Primero la que cobra más intereses: casi siempre pagás menos.» · «Primero la más pequeña: la ves en cero antes.»;
       sin el ejemplo de why_ex ni la regla de la semana; ≤ 30 palabras contando título y botón."""
    return await t1_hoja(nueva, 'es', T1_ES)


async def t1b(nueva):
    """T1 A (EN): lo mismo en inglés con los textos de la tabla de para-wilmer.md."""
    return await t1_hoja(nueva, 'en', T1_EN)


async def t1c(nueva):
    """T1 A: con una sola deuda viva no hay why_mine; la hoja queda con las dos líneas (A y B de la opción A)."""
    ctx, pg, errs = await nueva(); R = {}
    await inyectar(pg, estado([DOS[0]], budget=20000))
    abre = await abrir_why(pg)
    if not abre:   # con una deuda la puerta puede no estar; se abre la misma hoja con la función que la arma (solo para preparar)
        abre = await pg.evaluate("()=>typeof shWhy==='function'?(shWhy(),true):false"); await esperar(pg, 500)
    R['info_abre_con_puerta'] = abre
    w = await lee_why(pg); R['info_parrafos'] = w['ps']
    R['ok_dos_lineas'] = w['ps'] == [T1_ES['aval'], T1_ES['snow']]
    R['errores'] = errs; await ctx.close(); return R


async def t1d(nueva):
    """T1: el diccionario (spec nombra las claves): why_ex se quita en ES y EN; why_aval_a y why_snow_a existen y llevan la negrita adentro (<strong>);
       los textos sin etiquetas son los aprobados."""
    ctx, pg, errs = await nueva(); R = {}
    d = await pg.evaluate("""()=>{const o={};for(const l of ['es','en'])for(const k of ['why_ex','why_aval_a','why_snow_a','why_mine'])o[l+'.'+k]=I18N[l][k]===undefined?null:I18N[l][k];return o}""")
    R['info_claves'] = d
    sin = lambda s: re.sub(r'<[^>]+>', '', s or '')
    R['ok_sin_why_ex'] = d['es.why_ex'] is None and d['en.why_ex'] is None
    R['ok_why_aval_a'] = sin(d['es.why_aval_a']) == T1_ES['aval'] and sin(d['en.why_aval_a']) == T1_EN['aval'] and '<strong>' in (d['es.why_aval_a'] or '') and '<strong>' in (d['en.why_aval_a'] or '')
    R['ok_why_snow_a'] = sin(d['es.why_snow_a']) == T1_ES['snow'] and sin(d['en.why_snow_a']) == T1_EN['snow'] and '<strong>' in (d['es.why_snow_a'] or '') and '<strong>' in (d['en.why_snow_a'] or '')
    R['ok_why_mine'] = sin(d['es.why_mine']) == T1_ES['mine'] and sin(d['en.why_mine']) == T1_EN['mine']
    R['errores'] = errs; await ctx.close(); return R


async def plan_orden(pg):
    await ir(pg, 'debts')
    return limpio(await pg.evaluate("(document.getElementById('planOrder')||{}).innerText||''"))


async def plan_va(pg):
    """spec 6v8.1 fila 31: «Lo de más va a X.» sale de #planOrder (queda escondida en span.rc-fuera.rc-va-a) y lo dice la parada resaltada del camino
       (.rc-va, la de moreTo()). None si no hay camino (la app de antes); si no, los nombres visibles de las paradas resaltadas."""
    return await pg.evaluate("""()=>{if(!document.querySelector('#view .rc-ruta'))return null;
      return [...document.querySelectorAll('#view .rc-ruta .rc-va .rc-nombre')].filter(e=>e.getClientRects().length&&getComputedStyle(e).visibility!=='hidden')
        .map(e=>e.innerText.replace(/\\s+/g,' ').trim())}""")


async def t1e(nueva):
    """T1 (plan_aval con 11b): avalancha con empate arriba (Ahorro ₡100,000 y Banco ₡500,000, las dos al 30 %; Tienda ₡50,000 al 10 %): los órdenes
       difieren, y Tu plan NO dice «la que cobra más intereses» (no es cierto que sea una sola). Sigue diciendo por cuál empieza."""
    ctx, pg, errs = await nueva(); R = {}
    ds = [deuda('x1', 'Ahorro', 'card', 100000, 5000, apr=30), deuda('x2', 'Banco', 'card', 500000, 20000, apr=30), deuda('x3', 'Tienda', 'card', 50000, 5000, apr=10)]
    await inyectar(pg, estado(ds, budget=60000, method='avalanche'))
    R['info_ordenes'] = await pg.evaluate("[rank(S.debts,'snowball').join(),rank(S.debts,'avalanche').join()]")
    R['ok_ordenes_distintos'] = R['info_ordenes'][0] != R['info_ordenes'][1]
    R['orden'] = await plan_orden(pg)
    R['ok_no_dice_cobra_mas_intereses'] = 'cobra más intereses' not in R['orden'] and 'la más cara' not in R['orden']
    R['info_va'] = va = await plan_va(pg)   # spec 6v8.1 fila 31: con el camino, la que recibe lo de más la nombra la parada resaltada
    R['ok_nombra_la_primera'] = ('Ahorro' in R['orden']) if va is None else (va == ['Ahorro'] and 'Lo de más va a' not in R['orden'])
    # crítica: caer en plan_snow dice «Primero Ahorro, la más pequeña», que es falso (Tienda, ₡50,000, es más pequeña). Regla 10: nada falso en su lugar.
    R['ok_no_dice_la_mas_pequena'] = 'la más pequeña' not in R['orden']
    R['errores'] = errs; await ctx.close(); return R


async def t1g(nueva):
    """T1 A desde el paso 4 de Armá tu plan (la misma hoja, data-action=method-info; agregado por la crítica): las tres líneas en orden, sin why_ex
       ni la regla de la semana. why_mine nombra la que el paso 4 tiene elegida (Tarjeta, la más pequeña y la más cara de DOS)."""
    ctx, pg, errs = await nueva(); R = {}
    await inyectar(pg, estado(DOS, budget=60000, method='snowball'))
    await ir(pg, 'debts'); await pg.click('#view [data-action=wiz-open]'); await esperar(pg, 500)
    for _ in range(6):
        if await pg.locator('.wiz [data-action=method-info]').count():
            break
        await pg.click('.wiz [data-action=wiz-next]'); await esperar(pg, 450)
    b = pg.locator('.wiz [data-action=method-info]')
    R['ok_abre_desde_paso4'] = bool(await b.count())
    if R['ok_abre_desde_paso4']:
        await b.first.scroll_into_view_if_needed(); await b.first.click(); await esperar(pg, 600)
    w = await lee_why(pg); R['info_parrafos'] = w['ps']
    R['ok_tres_lineas_en_orden'] = w['ps'][:3] == [T1_ES['start'], T1_ES['aval'], T1_ES['snow']] and len(w['ps']) == 3 and w['nombre'] == 'Tarjeta'   # v7.101 · 6ba.7: el rótulo y el nombre grande, en lugar de la frase «Tu plan empieza por Tarjeta."
    R['ok_sin_ejemplo_ni_regla'] = not re.search(r'₡\s?90,000|semana de trabajo', w['todo'])
    R['errores'] = errs; await ctx.close(); return R


async def t1h(nueva):
    """(crítica 2) T1 A: why_mine dice por cuál empieza TU plan, con el camino elegido. Con órdenes distintos (Ahorro y Banco al 30 %, Tienda ₡50,000 al 10 %):
       en bola de nieve «Tu plan empieza por Tienda.», en avalancha «Tu plan empieza por Ahorro.» (la primera de rank con S.method). Va primera (maqueta 01)."""
    ctx, pg, errs = await nueva(); R = {}
    ds = [deuda('x1', 'Ahorro', 'card', 100000, 5000, apr=30), deuda('x2', 'Banco', 'card', 500000, 20000, apr=30), deuda('x3', 'Tienda', 'card', 50000, 5000, apr=10)]
    for m, nombre in (('snowball', 'Tienda'), ('avalanche', 'Ahorro')):
        await inyectar(pg, estado(ds, budget=60000, method=m))
        R['info_primera_' + m] = await pg.evaluate(f"S.debts[rank(S.debts,'{m}')[0]].name")
        await abrir_why(pg)
        w = await lee_why(pg); R['info_parrafos_' + m] = w['ps']
        R['ok_why_mine_' + m] = bool(w['ps']) and w['ps'][0] == T1_ES['start'] and w['nombre'] == nombre   # v7.101 · 6ba.7: «Empezás por» y el nombre grande de la que empieza con el camino elegido (antes la frase «Tu plan empieza por {nombre}.»)
        await cerrar_hoja(pg)
    R['errores'] = errs; await ctx.close(); return R


async def t1f(nueva):
    """T1 control (pasa con 1ab6204): avalancha sin empate (Tarjeta 36 %, Préstamo 12 %): Tu plan sí dice que es la que cobra más intereses.
       v7.61 (spec cierre de v7.60, punto 9): Tu plan ya no explica el porqué («la más cara», «cobra más intereses», «Primero…»): dice solo a quién va lo de más y cuándo terminás (13 meses, modelo independiente fechaquieta_ref)."""
    ctx, pg, errs = await nueva(); R = {}
    await inyectar(pg, estado(DOS, budget=60000, method='avalanche'))
    R['orden'] = await plan_orden(pg)
    R['info_va'] = va = await plan_va(pg)   # spec 6v8.1 fila 31: «Lo de más va a Tarjeta.» sale; la parada resaltada es Tarjeta y #planOrder dice solo «Terminás…»
    R['ok_dice_cobra_mas_intereses'] = (R['orden'] == 'Lo de más va a Tarjeta. Terminás todo en unos 12 meses.' if va is None else (va == ['Tarjeta'] and R['orden'] == 'Terminás todo en unos 12 meses.')) and 'cobra más intereses' not in R['orden'] and 'Primero' not in R['orden']   # v7.113 (spec 6bl.3): los meses son de calendario, N = m − 1 + sh; el mismo plan de 13 meses decía 13 en la v7.112 y ahora 12. v7.61 (spec cierre de v7.60, punto 9): antes «Tarjeta» y «cobra más intereses» tenían que estar
    R['errores'] = errs; await ctx.close(); return R


# ===================== T2 · compra a cuotas =====================
# v7.65 · spec 6n.9, anexo A n.º 51 y 55 (LENGUAJE 19): los textos reducidos de la maqueta
T2 = {'es': ('Pagás lo mismo cada mes hasta que se acaba. Con intereses, es Préstamo.', 'Anotala solo si no viene en el pago de tu tarjeta.'),
      'en': ("You pay the same each month until it ends. With interest, it's a Loan.", "Add it only if it's not in your card payment.")}


async def lee_cuotas(pg, ids):
    """Los textos de ayuda visibles del formulario y si la nota se ve en negrita (peso calculado ≥ 600 en el texto mismo)."""
    return await pg.evaluate("""(ids)=>{const out={};for(const id of ids){const e=document.getElementById(id);if(!e||e.offsetParent===null){out[id]=null;continue;}
        const s=e.querySelector('strong,b')||e;const w=+getComputedStyle(s).fontWeight||0;out[id]={txt:e.innerText.replace(/\\s+/g,' ').trim(),bold:w>=600,
        boldTodo:(s===e)||s.innerText.replace(/\\s+/g,' ').trim()===e.innerText.replace(/\\s+/g,' ').trim()};}return out}""", ids)


async def t2_wiz(nueva, lang):
    ctx, pg, errs = await nueva(); R = {}
    await inyectar(pg, estado(DOS, lang=lang))
    await ir(pg, 'debts'); await pg.click('#view [data-action=wiz-open]'); await esperar(pg, 500)
    await pg.click('.wiz [data-action=wiz-next]'); await esperar(pg, 500)
    await pg.click('#wType [data-v=cuotas]'); await esperar(pg, 300)
    L = await lee_cuotas(pg, ['wTypeH', 'wCuoNote']); R['info'] = L
    ayuda, nota = T2[lang]
    R['ok_ayuda_14_palabras'] = bool(L['wTypeH']) and L['wTypeH']['txt'] == ayuda and (lang != 'es' or palabras(ayuda) == 13)   # v7.65 · spec 6n.9, anexo A n.º 55: la reducida tiene 13 (antes 14)
    R['ok_sin_marcas'] = bool(L['wTypeH']) and not re.search(r'tasa cero|minicuotas|Credix|zero-interest|mini-installments', L['wTypeH']['txt'], re.I)
    R['ok_nota_texto'] = bool(L['wCuoNote']) and L['wCuoNote']['txt'] == nota
    R['ok_nota_negrita_entera'] = bool(L['wCuoNote']) and L['wCuoNote']['bold'] and L['wCuoNote']['boldTodo']
    # control dentro del caso: con Tarjeta vuelve la ayuda general y la nota se esconde
    await pg.click('#wType [data-v=card]'); await esperar(pg, 300)
    L2 = await lee_cuotas(pg, ['wTypeH', 'wCuoNote'])
    R['ok_control_tarjeta_sin_nota'] = L2['wCuoNote'] is None and bool(L2['wTypeH']) and L2['wTypeH']['txt'] != ayuda
    R['errores'] = errs; await ctx.close(); return R


async def t2a(nueva):
    """T2 (ES) Armá tu plan, paso 1, tipo «Compra a cuotas»: ayuda «Pagás lo mismo cada mes hasta que se acaba. Si cobra intereses, es Préstamo.» (14 palabras)
       y la nota en negrita «Anotala acá solo si no viene en el pago de tu tarjeta.»"""
    return await t2_wiz(nueva, 'es')


async def t2b(nueva):
    """T2 (EN) lo mismo en inglés."""
    return await t2_wiz(nueva, 'en')


async def t2c(nueva):
    """T2 en la hoja de Deudas «+ Agregar una deuda» con «Compra a cuotas»: las mismas dos líneas (la ayuda y la nota en negrita)."""
    ctx, pg, errs = await nueva(); R = {}
    await inyectar(pg, estado(DOS))
    await ir(pg, 'debts'); await pg.click('#view [data-action=edit]'); await esperar(pg, 500)
    await pg.click('#dType [data-v=cuotas]'); await esperar(pg, 300)
    hints = await pg.evaluate("""()=>[...document.querySelectorAll('#sheetBody .hint, #sheetBody p')].filter(e=>e.offsetParent!==null).map(e=>{const s=e.querySelector('strong,b')||e;
        return {txt:e.innerText.replace(/\\s+/g,' ').trim(),bold:(+getComputedStyle(s).fontWeight||0)>=600&&s.innerText.trim()===e.innerText.trim()}})""")
    R['info'] = hints
    ayuda, nota = T2['es']
    R['ok_ayuda'] = any(h['txt'] == ayuda for h in hints)
    R['ok_nota_negrita'] = any(h['txt'] == nota and h['bold'] for h in hints)
    # (crítica 2) control dentro del caso, como en t2a/t2b: con Tarjeta la nota de cuotas no se ve
    await pg.click('#dType [data-v=card]'); await esperar(pg, 300)
    vis = await pg.evaluate("()=>document.getElementById('sheetBody').innerText.replace(/\\s+/g,' ')")
    R['ok_control_tarjeta_sin_nota'] = nota not in vis
    R['errores'] = errs; await ctx.close(); return R


# ===================== T3 · tarrito de noche =====================
MIDE = """async(src)=>{const im=new Image();im.src=src;await im.decode();const c=document.createElement('canvas');c.width=im.naturalWidth;c.height=im.naturalHeight;
  const x=c.getContext('2d');x.drawImage(im,0,0);const W=c.width,H=c.height,d=x.getImageData(0,0,W,H).data;let claro=0;const A=new Uint8Array(W*H),ink=new Uint8Array(W*H),cr=new Uint8Array(W*H);
  for(let i=0,p=0;i<d.length;i+=4,p++){const r=d[i],g=d[i+1],b=d[i+2],a=d[i+3];A[p]=a>=200?1:0;if(a<200)continue;if(b>r+10&&r+g+b>500)claro++;if(r+g+b<180)ink[p]=1;if(r+g+b>540&&b<=r+10)cr[p]=1;}
  /* el contorno: en cada renglón, desde el primer píxel opaco de cada lado, cuántos píxeles de tinta (r+g+b<180) hay en los 12 de adentro */
  let filas=0,borde=0,crema=0,y0=-1,y1=-1;for(let y=0;y<H;y++){let any=0;for(let x2=0;x2<W;x2++)if(A[y*W+x2]){any=1;break;}if(any){if(y0<0)y0=y;y1=y;}}
  for(let y=Math.round(y0+(y1-y0)*.35);y<=Math.round(y0+(y1-y0)*.85);y++){let L=-1,Rr=-1;for(let x2=0;x2<W;x2++)if(A[y*W+x2]){L=x2;break;}for(let x2=W-1;x2>=0;x2--)if(A[y*W+x2]){Rr=x2;break;}
    if(L<0)continue;filas++;for(let k=0;k<12;k++){if(ink[y*W+L+k])borde++;if(ink[y*W+Rr-k])borde++;if(cr[y*W+L+k])crema++;if(cr[y*W+Rr-k])crema++;}}
  return {w:W,h:H,claro,borde,crema,filas}}"""
JARS = ['jarE'] + [f'jarL{i}' for i in range(1, 8)] + ['jarF']


async def mide_jarras(pg, tema):
    out = {}
    for k in JARS:
        src = await pg.evaluate(f"(()=>{{try{{return WEBP['{k}']['{tema}']||null}}catch(e){{return null}}}})()")
        out[k] = await pg.evaluate(f"(s)=>({MIDE})(s)", src) if src else None
    return out


async def vacio_1ab6204(nueva):
    """(crítica 2) El vacío de noche de 1ab6204 (jarE.night), que T3 no cambia (no tiene monedas; el prototipo noche2 lo deja igual: 995 de vidrio claro).
       Antes la referencia era el jarE de la app que se prueba: una conversión que oscurece todo el frasco, o que deja la noche igual al día, movía también la
       referencia y pasaba t3a y t3b (comprobado con dos mutantes en critica-txt2/)."""
    ref = carpeta_ref()
    if not ref:
        return None
    s = servir(ref)
    ctx, pg, _ = await nueva()
    try:
        await pg.goto(f'http://127.0.0.1:{s.server_address[1]}/index.html'); await esperar(pg, 700)
        src = await pg.evaluate("(()=>{try{return WEBP.jarE.night}catch(e){return null}})()")
        return await pg.evaluate(f"(s)=>({MIDE})(s)", src) if src else None
    finally:
        await ctx.close(); s.shutdown()


async def t3a(nueva):
    """T3: de noche, ningún nivel del tarrito (jarL1–jarL7) ni el lleno (jarF) tiene más vidrio claro (b > r + 10 y r + g + b > 500) que 1,3 × el vacío (jarE).
       Con 1ab6204 fallan las 8 (el vidrio entre las monedas se queda de día)."""
    V = await vacio_1ab6204(nueva); R = {'ok_hay_referencia': V is not None}
    ctx, pg, errs = await nueva()
    M = await mide_jarras(pg, 'night')
    ref = V['claro'] if V else None
    R['info_vacio_1ab6204'] = ref
    R['info_claro'] = {k: (v['claro'] if v else None) for k, v in M.items()}
    malos = [k for k in JARS[1:] if not M.get(k) or ref is None or M[k]['claro'] > 1.3 * ref]
    R['info_pasan'] = 8 - len(malos)
    R['ok_vidrio_de_noche_8_de_8'] = ref is not None and not malos
    R['ok_vacio_sigue_de_noche'] = ref is not None and bool(M.get('jarE')) and M['jarE']['claro'] <= 1.3 * ref   # (crítica 2) el vacío no se vuelve de día
    R['errores'] = errs; await ctx.close(); return R


async def t3b(nueva):
    """T3: de noche, el contorno del vidrio queda crema en todo el frasco: junto a la pared (12 px de adentro, del 35 % al 85 % del alto) la tinta oscura
       por renglón no pasa de 3 × la del vacío + 2 (las monedas pegadas a la pared pueden dejar su trazo, 6l T3 «percentil 25»)."""
    V = await vacio_1ab6204(nueva); R = {'ok_hay_referencia': V is not None}
    ctx, pg, errs = await nueva()
    M = await mide_jarras(pg, 'night')
    por = {k: round(v['borde'] / max(1, v['filas']), 2) for k, v in M.items() if v}
    crema = {k: round(v['crema'] / max(1, v['filas']), 2) for k, v in M.items() if v}
    R['info_tinta_por_renglon'] = por; R['info_crema_por_renglon'] = crema
    # (crítica 2) los topes salen del vacío de 1ab6204 (tinta 0,18 y crema 7,26 por renglón), no del de la app que se prueba
    tope = 3 * (V['borde'] / max(1, V['filas'])) + 2 if V else None
    piso = .75 * (V['crema'] / max(1, V['filas'])) if V else None
    R['info_tope_tinta'] = tope and round(tope, 2); R['info_piso_crema'] = piso and round(piso, 2)
    R['ok_contorno_crema'] = V is not None and len(por) == 9 and all(por[k] <= tope for k in JARS)
    R['ok_hay_crema_junto_a_la_pared'] = V is not None and len(crema) == 9 and all(crema[k] >= piso for k in JARS)
    R['errores'] = errs; await ctx.close(); return R


COMPARA = """async([a,b])=>{const px=async(src)=>{const im=new Image();im.src=src;await im.decode();const c=document.createElement('canvas');c.width=im.naturalWidth;c.height=im.naturalHeight;
  const x=c.getContext('2d');x.drawImage(im,0,0);return {w:c.width,h:c.height,d:x.getImageData(0,0,c.width,c.height).data}};const A=await px(a),B=await px(b);
  if(A.w!==B.w||A.h!==B.h)return {mismo_tamano:false};let op=0,dif=0;for(let i=3;i<A.d.length;i+=4){const oa=A.d[i]>=200,ob=B.d[i]>=200;if(oa||ob)op++;if(oa!==ob)dif++;}
  return {mismo_tamano:true,opacos:op,distintos:dif}}"""


async def t3c(nueva):
    """T3 control (solo conversión de color, regla 8): las imágenes de día del tarrito son idénticas a las de 1ab6204, y cada una de noche tiene el mismo tamaño
       y la misma forma: los píxeles opacos (alfa ≥ 200) difieren en ≤ 0,5 % (margen para la recompresión). Pasa con 1ab6204; falla si alguien redibuja o recorta."""
    R = {}
    ref = carpeta_ref(); R['ok_hay_referencia'] = ref is not None
    if not ref:
        return R
    s = servir(ref); url = f'http://127.0.0.1:{s.server_address[1]}/index.html'
    ctx, pg, errs = await nueva()
    lee = "(ks)=>ks.map(k=>{try{return [WEBP[k].day,WEBP[k].night]}catch(e){return [null,null]}})"
    nuevo = await pg.evaluate(lee, JARS)
    R['errores'] = list(errs)          # los de la app que se prueba; la copia de 1ab6204 se sirve sin íconos ni manifiesto (sus 404 no cuentan)
    await pg.goto(url); await esperar(pg, 700)
    viejo = await pg.evaluate(lee, JARS)
    R['ok_dia_identico'] = all(n[0] and n[0] == v[0] for n, v in zip(nuevo, viejo))
    forma = {}
    for k, n, v in zip(JARS, nuevo, viejo):
        forma[k] = await pg.evaluate(f"(p)=>({COMPARA})(p)", [n[1], v[1]]) if n[1] and v[1] else None
    R['info_forma_noche'] = forma
    R['ok_noche_misma_forma'] = all(f and f['mismo_tamano'] and f['distintos'] <= .005 * f['opacos'] for f in forma.values())
    await ctx.close(); s.shutdown(); return R


# ===================== T6 · recibo repetido, opción A =====================
def est_plata(short=False):
    ds = [deuda('c1', 'Tarjeta BAC', 'card', 2000000, 100000, apr=30)]
    return estado(ds, salary=1450000, essentials=950000 if short else 800000, payday=24, budget=520000,
                  fund={'balance': 0, 'monthly': 60000}, yearly=[{'id': 'y1', 'name': 'Marchamo', 'amount': 210000, 'month': 12},
                                                              {'id': 'y2', 'name': 'Riteve', 'amount': 14500, 'month': 3}])


async def tarjeta_hasta(pg):
    """v7.64 · spec 6m.1 f 2 y g (8f 2): la tarjeta de Hoy «Hasta que te paguen» es ahora la cajita #untilCard, de rótulo siempre «Hasta tu día de pago» (eb_until), que es ella misma el botón
    (6m.2 a: data-action=until). Devuelve su texto, el arte visible que traiga (la billetera no) y si es el botón."""
    await ir(pg, 'today')
    return await pg.evaluate("""()=>{const c=document.getElementById('untilCard');if(!c)return null;const e=c.querySelector('.eyebrow');
      if(!e||!/hasta tu día de pago|until payday/i.test(e.innerText))return null;
      return {txt:c.innerText.replace(/\\s+/g,' ').trim(),puerta:c.tagName==='BUTTON'&&c.dataset.action==='until',
        arte:[...c.querySelectorAll('.card-art,.fr-art,img,svg:not(.chev)')].filter(x=>x.getClientRects().length&&getComputedStyle(x).visibility!=='hidden').length}}""")


async def tu_mes_vista(pg):
    return await pg.evaluate("""()=>{const p=document.getElementById('payOrder');const tab=(document.querySelector('.tabs [aria-selected=true],.tabs .on,.tabs [aria-current]')||{}).dataset||{};
      if(!p)return {tab:tab.tab||null,hay:false};const e=p.querySelector('.eyebrow')||p,r=e.getBoundingClientRect(),hd=document.querySelector('header'),hb=hd?Math.max(0,hd.getBoundingClientRect().bottom):0;
      return {tab:tab.tab||null,hay:true,top:Math.round(r.top),bottom:Math.round(r.bottom),hb:Math.round(hb),vh:innerHeight,scroll:Math.round(scrollY),titulo:e.innerText.trim()}}""")


async def t6_ir(nueva, short):
    ctx, pg, errs = await nueva(H=700); R = {}
    await inyectar(pg, est_plata(short))
    c = await tarjeta_hasta(pg); R['info_tarjeta'] = c
    R['ok_sin_billetera'] = bool(c) and c['arte'] == 0
    # v7.64 · 6m.1 f 2: el rótulo no cambia cuando no alcanza («Hasta tu día de pago») y el número es lo que te queda («Te quedan» ya no se dice) o «No alcanza por {monto}» (r_h_short)
    # v8 (reskin): el rótulo de la cajita va en mayúsculas por CSS («HASTA TU DÍA DE PAGO»); innerText lo devuelve así. Se compara sin mayúsculas; el número se exige igual
    R['ok_con_el_numero'] = bool(c) and bool(re.search(r'No alcanza por ₡[\d,]+' if short else r'Hasta tu día de pago ₡[\d,]+', c['txt'], re.I))
    # v7.64 · 6m.1 g: «Ver de dónde sale ›» se fue; la cajita entera es el botón y lleva a «Tu mes» en Tu plata, como la puerta de antes
    R['ok_sin_enlace_ver_de_donde_sale'] = 'Ver de dónde sale' not in await pg.evaluate("document.getElementById('view').innerText")
    R['ok_toca'] = bool(c) and c['puerta']
    if R['ok_toca']:
        await pg.click('#untilCard')
    await esperar(pg, 1200)
    R['ok_sin_hoja'] = not await hoja_abierta(pg)
    v = await tu_mes_vista(pg); R['info_vista'] = v
    R['ok_en_tu_plata'] = v.get('tab') == 'savings' and v.get('hay')
    R['ok_titulo_tu_mes_a_la_vista'] = bool(v.get('hay')) and v['titulo'] in ('Tu mes', 'TU MES') and v['top'] >= v['hb'] - 1 and v['top'] <= v['hb'] + v['vh'] / 3 and v['bottom'] <= v['vh']
    return ctx, pg, errs, R


async def t6a(nueva):
    """T6 A (alcanza): Hoy tiene la cajita «Hasta tu día de pago» (v7.64, 6m.1 f 2; antes la tarjeta «Hasta que te paguen») con el número y sin la billetera; tocarla (antes «Ver de dónde sale ›»)
       no abre el recibo: lleva a Tu plata y baja a «Tu mes» (#payOrder): su título queda a la vista, bajo el encabezado y en el tercio de arriba (pantalla de 390 × 700)."""
    ctx, pg, errs, R = await t6_ir(nueva, False)
    R['errores'] = errs; await ctx.close(); return R


R_SHORT_B = {'es': 'Podés bajar el ahorro o lo de más, o revisar lo básico. Si ni así alcanza, hablá con quien te prestó antes de atrasarte.',
             'en': 'You can lower your savings or what you add on top, or review your essentials. If it still falls short, talk to whoever lent you the money before you fall behind.'}


async def t6b(nueva):
    """T6 A (no alcanza, lo básico ₡950,000): lo mismo que t6a, y arriba en Tu plata (la primera tarjeta, «No alcanza por») va el consejo corto aprobado (maqueta 14);
       en inglés dice «what you add on top», sin «extra» (6l F)."""
    ctx, pg, errs, R = await t6_ir(nueva, True)
    # «arriba en Tu plata»: la tarjeta del número («No alcanza por»), antes de «Tu mes» (#payOrder)
    top = await pg.evaluate("""(()=>{const P=document.getElementById('payOrder'),cs=[...document.querySelectorAll('#view .card')].filter(c=>c!==P&&(!P||(c.compareDocumentPosition(P)&Node.DOCUMENT_POSITION_FOLLOWING)));
      const c=cs.find(c=>{const e=c.querySelector('.eyebrow');return e&&/no alcanza por/i.test(e.innerText)});return c?c.innerText.replace(/\\s+/g,' ').trim():''})()""")
    R['info_arriba'] = top
    R['ok_consejo_arriba'] = R_SHORT_B['es'] in top
    en = await pg.evaluate("I18N.en.r_short_b||''")
    R['ok_en'] = en == R_SHORT_B['en'] and 'extra' not in en.lower()
    R['errores'] = errs; await ctx.close(); return R


async def t6c(nueva):
    """T6 control (alcanza): arriba en Tu plata NO va el consejo de cuando no alcanza. Pasa con 1ab6204."""
    ctx, pg, errs = await nueva(); R = {}
    await inyectar(pg, est_plata(False)); await ir(pg, 'savings')
    txt = limpio(await pg.evaluate("document.getElementById('view').innerText"))
    R['ok_sin_consejo'] = 'Si ni así alcanza' not in txt
    R['errores'] = errs; await ctx.close(); return R


SOLO_SHUNTIL = ['r_h_left', 'r_lead', 'r_ess', 'brk_debts', 'brk_fund', 'r_yearly', 'r_left', 'brk_short', 'r_day', 'r_honest', 'r_honest_short']


async def t6d(nueva):
    """T6: se quitan shUntil() y sus claves (las que en 1ab6204 solo usa shUntil: r_h_left, r_lead, r_ess, brk_debts, brk_fund, r_yearly, r_left, brk_short,
       r_day, r_honest, r_honest_short), en ES y EN. r_short_b no: pasa a Tu plata."""
    ctx, pg, errs = await nueva(); R = {}
    R['ok_sin_shUntil'] = await pg.evaluate("typeof shUntil==='undefined'")
    quedan = await pg.evaluate("(ks)=>ks.filter(k=>k in I18N.es||k in I18N.en)", SOLO_SHUNTIL)
    R['info_quedan'] = quedan
    # crítica: «sus claves» = las que quedarían muertas. Si una se reusa en lo nuevo (por ejemplo r_left en Tu plata), se acepta: tiene que aparecer
    # entre comillas en el código (el diccionario las escribe sin comillas: r_left:"…"), en ES y EN a la vez (paridad).
    src = await pg.evaluate("fetch(location.href,{cache:'no-store'}).then(r=>r.text())")
    src = re.sub(r'\nfunction shUntil\(.*?(?=\nfunction )', '\n', src, flags=re.S)   # lo que use shUntil no cuenta (con shUntil todavía adentro, t6d falla igual)
    usadas = [k for k in quedan if re.search(r"['\"`]" + k + r"['\"`]", src)]
    R['info_reusadas'] = usadas
    R['ok_sin_sus_claves'] = [k for k in quedan if k not in usadas] == []
    R['ok_r_short_b_sigue'] = await pg.evaluate("'r_short_b' in I18N.es && 'r_short_b' in I18N.en")
    R['errores'] = errs; await ctx.close(); return R


async def filas_tu_mes(pg):
    await ir(pg, 'savings')
    return await pg.evaluate("""()=>{const p=document.getElementById('payOrder');if(!p)return null;return [...p.querySelectorAll('.row-btn,.mn-tot')].map(b=>{
      const n=b.querySelector('.name'),a=b.querySelector('.amt');return [(n&&n.childNodes[0]?n.childNodes[0].textContent:'').trim(),(a?a.innerText:'').replace(/\\s+/g,' ').trim()]})}""")


async def t6e(nueva):
    """T6: «Tu mes» lleva «−» en las salidas (Lo básico, Tus deudas, Ahorro, Gastos del año; maqueta 13) y no en «Te llega al mes» ni en el total."""
    ctx, pg, errs = await nueva(); R = {}
    await inyectar(pg, est_plata(False))
    F = await filas_tu_mes(pg); R['info_filas'] = F
    if not F:
        R['ok_hay_tu_mes'] = False; R['errores'] = errs; await ctx.close(); return R
    entra, total, salidas = F[0], F[-1], F[1:-1]
    R['ok_llega_sin_signo'] = entra[1].startswith('₡')
    R['ok_total_sin_signo'] = total[1].startswith('₡')
    R['ok_salidas_con_menos'] = len(salidas) == 4 and all(s[1].startswith('−₡') for s in salidas)
    R['errores'] = errs; await ctx.close(); return R


async def t6f(nueva):
    """T6 control: el número de Hoy («Te quedan ₡X») es el total de «Tu mes» («Lo que te queda»). Pasa con 1ab6204."""
    ctx, pg, errs = await nueva(); R = {}
    await inyectar(pg, est_plata(False))
    c = await tarjeta_hasta(pg)
    F = await filas_tu_mes(pg)
    n = lambda s: int(re.sub(r'\D', '', s)) if s and re.sub(r'\D', '', s) else None
    R['info'] = [c and c['txt'], F and F[-1]]
    m = re.search(r'₡[\d,]+', c['txt'] if c else '')
    R['ok_mismo_numero'] = bool(m and F) and n(m.group(0)) == n(F[-1][1])
    R['errores'] = errs; await ctx.close(); return R


# ===================== 6l Q (1) · lo de más nunca a «Faltan de anotar» =====================
async def t6g(nueva):
    """6l T6, hallazgo del adversario de textos (v7.57): al quitar el recibo quedaron en el diccionario las claves until_body, until_gap y mn_see, sin uso,
       en español y en inglés. Ahora no están, y cada clave que se pregunta existe en los dos idiomas (paridad)."""
    ctx, pg, errs = await nueva(); R = {}
    R['info_quedan'] = await pg.evaluate("()=>['until_body','until_gap','mn_see'].filter(k=>k in I18N.es||k in I18N.en)")
    R['ok_sin_claves_muertas'] = R['info_quedan'] == []
    R['ok_control_la_puerta_de_hoy_usa_until_open'] = await pg.evaluate("()=>I18N.es.until_open==='Ver de dónde sale'&&I18N.en.until_open&&!!I18N.es.mn_month&&!!I18N.en.mn_month")
    R['errores'] = errs; await ctx.close(); return R


def escenarios(n=160, semilla=757):
    rnd = random.Random(semilla); out = []
    for k in range(n):
        own = []
        for j in range(rnd.randint(1, 3)):
            b = rnd.choice([20000, 50000, 120000, 300000, 900000]) * rnd.choice([1, 1.5, 2])
            ty = rnd.choice(['card', 'loan', 'loan', 'cuotas'])
            apr = 0 if ty == 'cuotas' else rnd.choice([0, 8, 12, 20, 30, 36.48, 45])
            own.append(deuda(f'm{j}', f'D{j}', ty, b, max(2000, round(b * rnd.choice([.03, .05, .1]))), apr=apr))
        ob = rnd.choice([10000, 40000, 150000, 700000])
        onb = deuda('onbX', FALTA, 'loan', ob, max(1000, round(ob * .05)), apr=rnd.choice([20, 36.48, 50]), onb=True)
        ds = own + [onb] if rnd.random() < .5 else [onb] + own
        mins = sum(d['min'] for d in ds)
        out.append([ds, mins + rnd.choice([1000, 15000, 60000, 250000])])
    return out


async def q1a(nueva):
    """6l Q (1) en el motor: en 160 escenarios al azar (una «Faltan de anotar» con onb:true, de 1 a 3 deudas tuyas, tarjetas, préstamos y compras a cuotas,
       las dos formas): rank() nunca la pone primera mientras haya una deuda tuya con saldo; si alguna deuda tuya sigue con saldo después del mes 1, en ese mes ella recibe solo su pago (alloc ≤ su pago);
       y en ningún mes le llega plata de más (opts.hits) antes del mes en que la última deuda tuya queda en cero."""
    ctx, pg, errs = await nueva(); R = {}
    res = await pg.evaluate("""(cs)=>cs.map(([d,b])=>['snowball','avalanche'].map(m=>{const k=d.findIndex(x=>x.onb),r=rank(d,m),h=[],T=simulate(d,b,m,{trace:true}),Z=simulate(d,b,m,{hits:h});
        const own=d.filter(x=>!x.onb&&x.type!=='cuotas').map(x=>Z.payoff[x.id]||Infinity),last=Math.max(...own); /* v7.59 (6l S 8, P2 b): las compras a cuotas no reciben lo de más, así que no lo frenan: solo cuentan tus deudas que sí lo reciben */let antes=-1;h.forEach((l,j)=>{if(antes<0&&l.includes(k)&&j+1<last)antes=j+1;});
        let despues=0;h.forEach((l,j)=>{if(l.includes(k)&&j+1>=last)despues++;});
        return {primera:r[0]===k,a1:T.alloc?T.alloc[k]:null,min:d[k].min,antes,despues,vivas1:own.some(p=>p>1),ok:T.ok}}))""", escenarios())
    pri = sum(1 for r in res for x in r if x['primera'])
    a1 = sum(1 for r in res for x in r if x['vivas1'] and x['a1'] is not None and x['a1'] > x['min'] + .01)
    ant = sum(1 for r in res for x in r if x['antes'] > 0)
    R['info_casos'] = len(res) * 2
    R['info_rank_primera'] = pri; R['info_mes1_mas_que_su_pago'] = a1; R['info_lo_de_mas_antes_de_tiempo'] = ant
    R['info_meses_con_lo_de_mas_cuando_ya_no_hay_tuyas'] = sum(x['despues'] for r in res for x in r)   # el spec no dice adónde va entonces: no se exige
    R['ok_rank_nunca_primera'] = pri == 0
    R['ok_mes1_solo_su_pago'] = a1 == 0
    R['ok_hits_nunca_antes'] = ant == 0
    R['errores'] = errs; await ctx.close(); return R


async def q1b(nueva):
    """6l Q (1) en pantalla: bienvenida ₡100,000 (pago ₡20,000) y en Armá tu plan una Tarjeta ₡80,000 al 10 %: «Faltan de anotar» queda en ₡20,000 al 20 %,
       la más pequeña y la más cara. El paso 4 no la ofrece ni la sugiere como primera (no aparece su nombre en el paso 4) y, al terminar, Tu plan empieza por Tarjeta."""
    ctx, pg, errs = await nueva(); R = {}
    await bienvenida(pg, '100000', '20000', '900000')
    await ir(pg, 'debts'); await pg.click('#view [data-action=wiz-open]'); await esperar(pg, 500)
    await pg.click('.wiz [data-action=wiz-next]'); await esperar(pg, 450)
    await pg.click('#wType [data-v=card]')
    await pg.fill('#wName', 'Tarjeta'); await pg.fill('#wBal', '80000'); await pg.fill('#wApr', '10'); await pg.fill('#wMin', '5000'); await pg.select_option('#wDue', '10')
    await pg.click('.wiz [data-action=wiz-next]'); await esperar(pg, 450)
    await pg.fill('#wBudget', '10000'); await pg.click('.wiz [data-action=wiz-next]'); await esperar(pg, 450)   # paso 2 → 3
    if await pg.locator('#wFund').count():
        await pg.click('.wiz [data-action=wiz-next]'); await esperar(pg, 450)                                     # paso 3 → 4
    p4 = limpio(await pg.evaluate("document.getElementById('view').innerText"))
    R['info_paso4'] = p4[:600]
    hay4 = 'CÓMO PAGAR' in p4.upper()   # el rótulo del paso 4; con una sola deuda tuya el constructor puede saltarlo (spec: no dice)
    R['info_hay_paso4'] = hay4
    R['info_paso4_la_nombra'] = FALTA in p4
    # crítica: el spec dice «no la ofrece ni la sugiere como primera», no «no la nombra». Si la nombra, tiene que ser después de Tarjeta y en ningún botón.
    botones = await pg.evaluate("[...document.querySelectorAll('.wiz button,.wiz [role=button]')].filter(b=>b.offsetParent!==null).map(b=>b.innerText)")
    iF, iT = p4.find(FALTA), p4.find('Tarjeta')
    R['ok_paso4_no_la_ofrece'] = (not hay4) or (iF < 0 or 0 <= iT < iF) and not any(FALTA in x for x in botones)
    R['ok_paso4_sugiere_tarjeta'] = (not hay4) or 0 <= iT and (iF < 0 or iT < iF)
    R['info_paso4_dice_la_mas_pequena'] = hay4 and 'la más pequeña' in p4   # falso: «Faltan de anotar» (₡20,000) es más pequeña; texto nuevo = decisión de Wilmer
    if hay4 and await pg.locator('.wiz [data-action=method-info]').count():
        await pg.click('.wiz [data-action=method-info]'); await esperar(pg, 600)
        w = await lee_why(pg); R['info_hoja_why'] = w['ps']
        R['ok_hoja_why_no_empieza_por_faltan'] = not any(FALTA in x for x in w['ps'][:1])
        await cerrar_hoja(pg)
    for _ in range(6):
        if await pg.locator('[data-action=wiz-finish]').count():
            await pg.click('[data-action=wiz-finish]'); await esperar(pg, 800); break
        for sel in ('.wiz [data-action=wiz-choose]', '.wiz [data-action=wiz-next]'):
            if await pg.locator(sel).count():
                await pg.click(sel); await esperar(pg, 450); break
    await cerrar_recorrido(pg); await sin_consejos(pg)
    R['info_deudas'] = await deudas_S(pg)
    R['ok_sigue_faltan'] = any(x[0] == FALTA for x in R['info_deudas'])
    for m in ('snowball', 'avalanche'):
        await pg.evaluate(f"S.method='{m}';save(true);render()"); await esperar(pg, 400)
        o = await plan_orden(pg); R['info_orden_' + m] = o
        va = await plan_va(pg); R['info_va_' + m] = va   # spec 6v8.1 fila 31: con el camino, lo dice la parada resaltada (la de moreTo())
        R['ok_tu_plan_empieza_por_tarjeta_' + m] = (o.startswith('Primero Tarjeta') or ('Tarjeta' in o and FALTA not in o)) if va is None else (va == ['Tarjeta'] and FALTA not in o)
        R['info_tu_plan_dice_la_mas_pequena_' + m] = 'Tarjeta, la más pequeña' in o   # falso con «Faltan de anotar» en ₡20,000: decisión de Wilmer
    R['errores'] = errs; await ctx.close(); return R


async def q1c(nueva):
    """6l Q (1): mathcheck.py (junto a la app, ../pruebas/mathcheck.py) cambia en el mismo commit: su rank() conoce a «Faltan de anotar» (onb) y
       la corrida pasa. No usa el navegador; con 1ab6204 su rank no la menciona."""
    R = {}
    mc = os.path.join(CARPETA or '', '..', 'pruebas', 'mathcheck.py') if CARPETA else None
    R['ok_hay_mathcheck'] = bool(mc and os.path.exists(mc))
    if not R['ok_hay_mathcheck']:
        return R
    src = open(mc, encoding='utf-8').read()
    m = re.search(r'\ndef rank\(.*?(?=\ndef )', src, re.S)
    R['info_rank_conoce_onb'] = bool(m and re.search(r"onb", m.group(0)))
    R['ok_mathcheck_habla_de_onb'] = 'onb' in src   # sin escenarios con «Faltan de anotar», mathcheck no verifica 6l Q (1)
    env = dict(os.environ, CHROME=CHROME or '')
    p = subprocess.run([sys.executable, os.path.basename(mc)], cwd=os.path.dirname(mc), capture_output=True, text=True, env=env, timeout=900)
    R['info_salida'] = (p.stdout or '')[-600:] + (p.stderr or '')[-400:]
    R['ok_mathcheck_pasa'] = p.returncode == 0
    # crítica: una prueba tiene que poder fallar (regla 12). El mathcheck nuevo, corrido contra el motor de 1ab6204, tiene que fallar.
    ref = carpeta_ref()
    if ref:
        d = os.path.join(TMP, 'mcviejo'); os.makedirs(os.path.join(d, 'pruebas'), exist_ok=True); os.makedirs(os.path.join(d, 'app'), exist_ok=True)
        shutil.copy(mc, os.path.join(d, 'pruebas', 'mathcheck.py')); shutil.copy(os.path.join(ref, 'index.html'), os.path.join(d, 'app', 'index.html'))
        q = subprocess.run([sys.executable, 'mathcheck.py'], cwd=os.path.join(d, 'pruebas'), capture_output=True, text=True, env=env, timeout=900)
        R['info_contra_1ab6204'] = (q.stdout or '')[-300:] + (q.stderr or '')[-300:]
        R['ok_mathcheck_atrapa_el_motor_viejo'] = q.returncode != 0
    else:
        R['ok_hay_referencia'] = False
    return R


async def q1d(nueva):
    """6l Q (1), hallazgo del adversario de textos (v7.57): el paso 4 no la sugiere como primera NUNCA, tampoco cuando los mínimos de este mes dejan en cero
       todas las deudas tuyas (entonces el motor le tira lo de más a «Faltan de anotar» y el encabezado decía «Te sugiero empezar por Faltan de anotar»).
       Tres escenarios con ₡500,000 en «Faltan de anotar» y una o dos deudas tuyas chicas con mínimo mayor que el saldo, ₡300,000 de más, los dos caminos y ES/EN:
       el encabezado nombra una deuda tuya y ningún botón del paso 4 dice «Empezar por Faltan de anotar»."""
    R = {}; malos = []; vistos = []
    D = lambda i, t, b, apr, mn: dict(id='x%d' % i, name='Mia%d' % i, type=t, balance=b, apr=apr, min=mn, due=5 + i, ins=0, onb=False, b0=b)
    casos = {'una_propia_chica': [D(1, 'card', 20000, 30, 30000)],
             'una_chica_y_otra': [D(1, 'card', 20000, 30, 30000), D(2, 'loan', 900000, 18, 40000)],
             'dos_chicas': [D(1, 'card', 20000, 30, 30000), D(2, 'card', 15000, 30, 30000)]}
    for lang in ('es', 'en'):
        for nombre, own in casos.items():
            for metodo in ('snowball', 'avalanche'):
                ctx, pg, errs = await nueva()
                ob = 500000 + sum(d['balance'] for d in own)
                await pg.evaluate("l=>{S.lang=l}", lang)
                await pg.evaluate("([ob,pay])=>{onbData.debt=ob;onbData.pay=pay;onbData.sal=1200000;onbStep=6;render()}", [ob, max(5000, round(ob * .05, -3))])   # v7.66 · spec 6o.3 b: la revelación es el paso 6 (el 5 es la pregunta de horas)
                await pg.evaluate(V8_ENTRAR); await esperar(pg, 250)
                try: await pg.click('#tourSkip', timeout=1500)
                except Exception: pass
                await pg.evaluate("""([own,lang,m])=>{S.lang=lang;S.debts.forEach(d=>{if(d.onb)d.apr=36});save();wizOpen();wiz.debts=own;wiz.step=4;wiz.picked=true;wiz.pick=m;wiz.budget=wizMins(wizAll())+300000;wiz.more=300000;render();}""", [own, lang, metodo])
                await esperar(pg, 350)
                r = await pg.evaluate("""()=>({h:document.querySelector('#view h1')?.textContent||'',why:document.querySelector('.wz-why')?.textContent||'',btn:[...document.querySelectorAll('.wiz button')].filter(b=>b.offsetParent!==null).map(b=>b.innerText.trim())})""")
                vistos.append([lang, nombre, metodo, r['h']])
                falta = await pg.evaluate("l=>I18N[l].ob_rest_name", lang)
                if falta in r['h'] or not r['h'].strip(): malos.append([lang, nombre, metodo, r['h']])
                if errs: malos.append(['consola', errs])
                await ctx.close()
    R['info_encabezados'] = vistos
    R['info_malos'] = malos
    R['ok_el_paso_4_nunca_sugiere_faltan_como_primera'] = not malos
    R['errores'] = []
    return R


# ===================== 6l Q (2) · error de dedo desde ₡5,000 =====================
async def dedo(nueva, saldo_tarjeta, cur='₡'):
    """Bienvenida 100 000 (pago 20 000); agregar Tarjeta 300 000 (se va «Faltan de anotar»); corregir Tarjeta a saldo_tarjeta.
       En dólares la bienvenida se escribe a mano (cur '$') y la Tarjeta se agrega con clics igual."""
    ctx, pg, errs = await nueva(); R = {}
    if cur == '₡':
        await bienvenida(pg, '100000', '20000', '900000')
        await agregar_deuda(pg, 'Tarjeta', '300000', '15000')
    else:
        w = deuda('onbX', 'Todas mis deudas', 'loan', 1000, 200, due=15, apr=20, onb=True, aprAssumed=True, o0=1000, m0=200, b0=1000)
        await inyectar(pg, estado([w], cur='$', salary=3000, essentials=0, budget=200, planDone=False))
        await agregar_deuda(pg, 'Tarjeta', '3000', '150')
    R['info_tras_agregar'] = await deudas_S(pg)
    R['ok_se_fue'] = [x[0] for x in R['info_tras_agregar']] == ['Tarjeta']
    tid = await pg.evaluate("S.debts.find(d=>d.name==='Tarjeta').id")
    R['aviso'] = await corregir_saldo(pg, tid, saldo_tarjeta)
    R['info_despues'] = await deudas_S(pg)
    return ctx, pg, errs, R


async def q2a(nueva):
    """6l Q (2): faltan ₡4,999 (Tarjeta corregida a 95,001): «Faltan de anotar» NO vuelve y no sale aviso. Con 1ab6204 vuelve con ₡4,999."""
    ctx, pg, errs, R = await dedo(nueva, '95001')
    R['ok_no_vuelve'] = [x[0] for x in R['info_despues']] == ['Tarjeta']
    R['ok_sin_aviso'] = R['aviso'] == ''
    R['errores'] = errs; await ctx.close(); return R


async def q2b(nueva):
    """6l Q (2) borde: faltan exactamente ₡5,000 (Tarjeta a 95,000): vuelve con ₡5,000 y su pago (20 000 × 5 000 ÷ 100 000 = 1 000), con el aviso aprobado.
       Control del borde: pasa con 1ab6204 (que la trae con cualquier monto) y tiene que seguir pasando."""
    ctx, pg, errs, R = await dedo(nueva, '95000')
    R['ok_vuelve_5000'] = sorted(R['info_despues']) == sorted([[FALTA, 5000, 1000], ['Tarjeta', 95000, 15000]])
    R['ok_aviso'] = R['aviso'] == 'Volvió «Faltan de anotar»: ₡5,000.'
    R['errores'] = errs; await ctx.close(); return R


async def q2e(nueva):
    """6l Q (2), agregado por la crítica: corregir a 95,001 (faltan ₡4,999: no vuelve) y después a 94,000 (faltan ₡6,000): ahí sí vuelve, con ₡6,000
       y el aviso. Atrapa a quien borra lo guardado (onbGone) cuando falta poco. Con 1ab6204 falla: vuelve con ₡4,999 en la primera."""
    ctx, pg, errs, R = await dedo(nueva, '95001')
    R['ok_primera_no_vuelve'] = [x[0] for x in R['info_despues']] == ['Tarjeta'] and R['aviso'] == ''
    tid = await pg.evaluate("S.debts.find(d=>d.name==='Tarjeta').id")
    R['aviso2'] = await corregir_saldo(pg, tid, '94000')
    R['info_despues2'] = await deudas_S(pg)
    R['ok_segunda_vuelve_6000'] = sorted(R['info_despues2']) == sorted([[FALTA, 6000, 1200], ['Tarjeta', 94000, 15000]])
    R['ok_aviso2'] = R['aviso2'] == 'Volvió «Faltan de anotar»: ₡6,000.'
    R['errores'] = errs; await ctx.close(); return R


async def q2c(nueva):
    """6l Q (2) en dólares (equivalente fijado al escribir esta prueba: $10; ₡5,000 ÷ unos ₡500 por dólar): faltan $9.99 (Tarjeta a 990.01): no vuelve."""
    ctx, pg, errs, R = await dedo(nueva, '990.01', '$')
    R['ok_no_vuelve'] = [x[0] for x in R['info_despues']] == ['Tarjeta']
    R['ok_sin_aviso'] = R['aviso'] == ''
    R['errores'] = errs; await ctx.close(); return R


async def q2d(nueva):
    """6l Q (2) en dólares, control: faltan $10 (Tarjeta a 990): vuelve con $10. Pasa con 1ab6204."""
    ctx, pg, errs, R = await dedo(nueva, '990', '$')
    R['ok_vuelve_10'] = [x[:2] for x in R['info_despues'] if x[0] == FALTA] == [[FALTA, 10]]
    R['ok_aviso'] = R['aviso'].startswith('Volvió «Faltan de anotar»') and '$10' in R['aviso']
    R['errores'] = errs; await ctx.close(); return R


CASOS = {'t1a': t1a, 't1b': t1b, 't1c': t1c, 't1d': t1d, 't1e': t1e, 't1f': t1f, 't1g': t1g, 't1h': t1h,
         't2a': t2a, 't2b': t2b, 't2c': t2c,
         't3a': t3a, 't3b': t3b, 't3c': t3c,
         't6a': t6a, 't6b': t6b, 't6c': t6c, 't6d': t6d, 't6e': t6e, 't6f': t6f, 't6g': t6g,
         'q1a': q1a, 'q1b': q1b, 'q1c': q1c, 'q1d': q1d,
         'q2a': q2a, 'q2b': q2b, 'q2c': q2c, 'q2d': q2d, 'q2e': q2e}


def elegido(n):
    if not SOLO:
        return True
    return any(n == s or n.startswith(s) for s in SOLO.split(','))


async def main():
    resumen = {}; fallos = []
    async with async_playwright() as p:
        b = await (p.webkit.launch() if MOTOR == 'webkit' else p.chromium.launch(executable_path=CHROME))

        async def nueva(W=390, H=844, **kw):
            ctx = await b.new_context(viewport={'width': W, 'height': H}, locale='es-CR', timezone_id='America/Costa_Rica', service_workers='block', **kw)
            ctx.set_default_timeout(10000)
            pg = await ctx.new_page(); errs = []; vigilar(pg, errs)
            await pg.clock.install(time=RELOJ)
            await pg.goto(APP); await esperar(pg, 700)
            return ctx, pg, errs
        for nombre, fn in CASOS.items():
            if not elegido(nombre):
                continue
            try:
                R = await fn(nueva)
            except Exception as ex:
                R = {'excepcion': (type(ex).__name__ + ': ' + str(ex))[:1500]}
            malos = [k for k, v in R.items() if k.startswith('ok_') and not v]
            if 'excepcion' in R: malos.append('excepcion')
            if R.get('errores'): malos.append('errores de consola')
            R['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos)
            print(json.dumps({'caso': nombre, **R}, ensure_ascii=False)); sys.stdout.flush()
            resumen[nombre] = R['_resultado']
            if malos: fallos.append((nombre, malos))
        await b.close()
    print(f'\nRESUMEN ({FUENTE}, {MOTOR})')
    for k, v in resumen.items():
        print(f'  {k:5s} {v}')
    assert not fallos, 'fallan: ' + json.dumps(fallos, ensure_ascii=False)
    print('TODO PASA')


if __name__ == '__main__':
    asyncio.run(main())
