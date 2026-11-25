# iniciotest.py · «La deuda del inicio se cuenta dos veces» (spec 6l, sección K) (usa assert).
# spec 6l N (Wilmer, 3 oct): «Todas mis deudas» YA NO se quita al anotar la primera deuda propia (K-1 a, K-2 a): se queda con la diferencia
# como «Lo que falta anotar» (su pago al mes baja en la misma proporción que su saldo) y se va sola cuando lo anotado la alcanza.
# Los casos c1, c2, c2b, c3, c8, c9, k2, k3, k4, k7 y k9 se actualizaron a eso (cada cambio lleva el comentario «6l N»); los demás no cambiaron.
# Los casos nuevos de K-1/K-2 están en ntest.py.
# Los casos c1–c11 se escribieron SOLO desde el spec y desde lo que se ve en pantalla (sin leer el diff ni los comentarios del código nuevo).
# Los casos k1–k5 salieron de la revisión adversarial del 2 oct (un hallazgo cada uno; cada uno falla con 87795a1 y pasa con e65c630):
#   k1  «+ Agregar una deuda» y «Guardar» sin escribir nada no quita «Todas mis deudas» ni regala logros (con y sin un «Ya pagué» antes)
#   k2  datos de la versión vieja con «Todas mis deudas» renombrada (onb:true) y otra deuda: no se borra al abrir ni al restaurar
#   k3  respaldo con dos teléfonos: B le pone nombre sin internet, A agrega una deuda; al juntar, la deuda de B no se pierde
#   k4  una deuda propia ya pagada (saldo 0) no hace quitar la de la bienvenida ni regala logros al abrir
#   k5  pasar «Todas mis deudas» a compra a cuotas en su hoja la hace propia
# Los casos k6–k9 salieron de la segunda revisión (scripts k_tipo, k_cero, k_banner, k2_nombres; cada uno falla con e65c630 y pasa con dd1a291):
#   k6  cambiarle solo el tipo (Tarjeta/Préstamo) a «Todas mis deudas» no la hace propia: dos deudas de 50 000 suman 100 000
#   k7  la de la bienvenida se quita en el momento cuando una propia pasa de ₡0 a tener saldo (guardar vacía y editar; tarjeta pagada; Deshacer el pago)
#   k8  la tarjeta «Armá tu plan» de Deudas: «un solo total» solo si «Todas mis deudas» es la única con saldo (ES y EN)
#   k9  datos que llegan (localStorage o archivo) con onb:true y el nombre en minúsculas, con espacios o con U+200E: se quita
#
# Uso:   CHROME=/ruta/chrome python iniciotest.py [carpeta-de-la-app | URL]      (o variable APP; sin nada: ../app de este repo)
#        SOLO=c4 python iniciotest.py ...       corre un solo caso (SOLO=k3, etc.)
# La carpeta se sirve con http.server en un puerto libre (service workers bloqueados: no hay caché que confunda las versiones).
# k3 levanta ../servidor/local.mjs con node (la misma lógica de la bóveda, en memoria), como synctest.py.
#
# Cómo se prepara cada caso (todo lo demás son clics de verdad):
#  - Bienvenida, Deudas, «+ Agregar una deuda», «Ya pagué», Ajustes > Más > Restaurar (selector de archivos real), «Borrar todo»
#    y Armá tu plan de punta a punta se hacen tocando botones.
#  - Funciones internas, solo para PREPARAR (nunca para el resultado): S.tips=... y save(true) para que los consejos de cada
#    pestaña no tapen el clic siguiente (igual que wiztest.py); escribir en localStorage un estado «como lo guardaba la versión
#    vieja» (c2, c2b, k2, k4): ese estado está escrito a mano en este archivo (forma tomada de una corrida real de 2267834), no se
#    genera con el código que se prueba; y en k3 abrir la hoja del respaldo (shSettings();shSync()) y apagar el temporizador
#    del respaldo (syncSoon=function(){}) para que el orden en que se juntan los teléfonos sea el que el caso dice.
#  - Para LEER se usan la pantalla (DOM) y, de apoyo, S, S.earned y localStorage.
#
# Convención de resultados: claves «ok_*» deben ser verdaderas (si no, la prueba falla); claves «info_*» solo se imprimen
# (comportamiento que el spec no fija); «errores» son errores de consola/página y deben estar vacíos.
import asyncio, atexit, datetime, functools, json, os, re, shutil, sys, tempfile, threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright
from _pant781 import toca_afuera  # v7.81 · spec 6v.2 d: una pantalla completa no tiene afuera; se cierra con «‹ Atrás»
V8_ENTRAR = "(async()=>{const q=s=>document.querySelector(s),s=q('#view>section.th');if(!s){q('[data-action=onb-finish]').click();return}const g=s.querySelector('[data-action=th-sig]'),f=c=>new Promise(r=>{const k=()=>c()?r():requestAnimationFrame(k);k()});g.click();g.click();await f(()=>__v8Th().prog>=1);s.querySelector('[data-action=onb-finish]').click();await f(()=>!__v8Th().saliendo&&!q('#view>section.onb-reveal'))})()"  # v8 · spec 6v8.1 fila 29: «Tus horas» en dos páginas; «Siguiente» dos veces (deja la cifra y pasa), «Entrar» y la salida hasta Hoy; sin la v8, el clic de antes

AQUI = os.path.dirname(os.path.abspath(__file__))
FUENTE = (sys.argv[1] if len(sys.argv) > 1 else os.environ.get('APP')) or os.path.join(AQUI, '..', 'app')   # sin argumento ni APP: la app de este repo
CHROME = os.environ.get('CHROME') or ('/opt/pw-browsers/chromium-1194/chrome-linux/chrome' if os.path.exists('/opt/pw-browsers/chromium-1194/chrome-linux/chrome') else None)
SOLO = os.environ.get('SOLO')
REST = 'Faltan de anotar'    # 6l N: I18N.es.ob_rest_name (6l P: antes «Lo que falta anotar»)
REST_EN = 'Still to write down'
KEY = 'homecoming.v7.proto'   # clave de localStorage que usa la app (se verifica contra la app en cada caso)
HOY = datetime.date.today().isoformat()
TMP = tempfile.mkdtemp(prefix='iniciotest-')      # archivos de respaldo que la prueba arma (carpeta temporal del sistema); se borran al salir
atexit.register(shutil.rmtree, TMP, True)


def servir(carpeta):
    class H(SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    srv = ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=carpeta))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


if FUENTE.startswith('http'):
    APP = FUENTE
    BASE = FUENTE.rsplit('/', 1)[0] if FUENTE.endswith('.html') else FUENTE.rstrip('/')
    SRV = None
else:
    carpeta = os.path.dirname(os.path.abspath(FUENTE)) if FUENTE.endswith('.html') else os.path.abspath(FUENTE)
    SRV = servir(carpeta)
    BASE = f'http://127.0.0.1:{SRV.server_address[1]}'
    APP = BASE + '/index.html'


# ---------- fixtures escritos a mano: el estado como lo guardaba la versión vieja ----------
WELCOME = lambda **k: dict({'id': 'onbX', 'name': 'Todas mis deudas', 'type': 'loan', 'onb': True, 'balance': 100000, 'apr': 20,
                            'aprAssumed': True, 'min': 50000, 'due': 15, 'ins': 0}, **k)
PROPIA = lambda **k: dict({'id': 'mia1', 'onb': False, 'name': 'Tarjeta BAC', 'type': 'card', 'balance': 50000, 'apr': 30, 'min': 10000,
                           'due': 5, 'ins': 0}, **k)


def estado_viejo(debts, payments=(), budget=60000, lang='es', planDone=False):
    return {'lang': lang, 'theme': 'auto', 'cur': '₡', 'onboarded': True, 'name': '', 'salary': 900000, 'hours': 173, 'essentials': 0,
            'payday': 30, 'budget': budget, 'method': 'snowball', 'planDone': planDone, 'debts': list(debts),
            'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'aguinaldo': 0, 'payments': list(payments), 'toured': True,
            'tips': {'debts': True, 'money': True, 'progress': True}}


def pago_a_bienvenida():   # 20 000 anotados a «Todas mis deudas» (saldo 100 000 → 80 000)
    return {'id': 'pp1', 'debt': 'onbX', 'date': HOY, 'total': 20000, 'interest': 0, 'ins': 0}


# ---------- ayudas ----------
async def esperar(pg, ms=450):
    await pg.wait_for_timeout(ms)


def vigilar(pg, errs):
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
    pg.on('console', lambda m: errs.append('console: ' + m.text + ' ' + m.location.get('url', '')) if m.type == 'error' and not m.location.get('url', '').endswith('/favicon.ico') else None)   # el favicon de la página de inyección (no es la app) no cuenta


async def bienvenida(pg, debt='100000', pay='50000', sal='900000'):
    await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 350)
    if await pg.locator('#onbName').count():   # spec 6l N (3 oct): vuelve la pantalla del nombre; se salta con «Saltar» (la versión sin ella sigue pasando)
        await pg.click('[data-action=onb-skip]'); await esperar(pg, 350)
    for v in (debt, pay, sal):
        await pg.fill('#onbIn', v); await pg.select_option('#onbDay', '15') if await pg.locator('#onbDay').count() else None; await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 350)
    await pg.click('[data-action=onb-h-skip]'); await esperar(pg, 350)   # v7.66 · spec 6o.3 (U6): la pregunta de horas; «No sé» = 40 h (173 al mes, como antes)
    if await pg.evaluate("onbStep===5"): await pg.click('[data-action=onb-h-skip]'); await esperar(pg, 350)   # U6 5d: con el aviso «por hora», «No sé» otra vez pasa
    await pg.evaluate(V8_ENTRAR); await esperar(pg, 500)
    sk = pg.locator('#tourSkip')
    if await sk.count() and await sk.first.is_visible():
        await sk.first.click(); await esperar(pg, 400)
    await pg.evaluate("S.tips={debts:true,money:true,progress:true};save(true)")   # preparar: sin consejos que tapen (como wiztest.py)


async def ir(pg, tab):
    await pg.click(f'.tabs [data-tab={tab}]'); await esperar(pg, 500)


async def agregar_deuda(pg, name, bal, minimo, apr='30', due='10', tipo='card'):
    await ir(pg, 'debts')
    await pg.click('#view [data-action=edit]'); await esperar(pg, 500)
    await pg.click(f'#dType [data-v={tipo}]')
    await pg.fill('#dName', name); await pg.fill('#dBal', bal); await pg.fill('#dApr', apr); await pg.fill('#dMin', minimo); await (pg.select_option('#dDue', due) if await pg.evaluate("document.getElementById('dDue').tagName") == 'SELECT' else pg.fill('#dDue', due))   # v8 · 6v8.23: lista; en una versión vieja, campo
    await pg.click('[data-action=debt-save]'); await esperar(pg, 650)


async def cerrar_hoja(pg):
    """Cierra las hojas como una persona: tocando lo oscuro de arriba (una hoja puede volver a la de atrás, por eso el ciclo)."""
    for _ in range(6):
        if not await pg.evaluate("document.getElementById('sheet').classList.contains('open')"):
            break
        await toca_afuera(pg, position={'x': 195, 'y': 8}); await esperar(pg, 450)
    if await pg.evaluate("typeof setScr!=='undefined'&&!!setScr&&!document.getElementById('sheet').classList.contains('open')"):
        await pg.click('[data-action=set-close]'); await esperar(pg, 450)   # spec 6l T4d: Ajustes es una pantalla; antes cerrar las hojas también cerraba Ajustes


async def estado(pg):
    return await pg.evaluate("""()=>({S:JSON.parse(JSON.stringify(S)),LS:JSON.parse(localStorage.getItem(KEY)||'null'),KEY:KEY})""")


def nombres(e):
    return sorted(d['name'] for d in e['debts'])


def nombres_guardados(e):
    """Los nombres de lo guardado (localStorage) como se ven: la de la bienvenida se guarda como «Lo que falta anotar» para que la versión anterior la reconozca
       y en pantalla es «Faltan de anotar» (revisión de v7.55, k22-08). Exige ese nombre de antes en lo guardado."""
    if any(d.get('onb') is True and d['name'] == REST for d in e['debts']):
        return ['«Faltan de anotar» guardada con el nombre nuevo']
    return sorted(REST if d.get('onb') is True and d['name'] == 'Lo que falta anotar' else d['name'] for d in e['debts'])


async def nombres_ui(pg):
    # v7.114 · spec 6bq.5b 1 (M1): «Tus deudas» es solo la lista: una fila por deuda (.row-btn .name), también las compras a cuotas solas. Ya no hay carrusel (.dcar-card);
    # si lo hubiera (como en la v7.113), sus nombres no se leen y la comparación con lo guardado falla
    await ir(pg, 'debts')
    return sorted(await pg.evaluate("""[...document.querySelectorAll('#view .row-btn[data-action=dhist] .name')].map(e=>e.childNodes[0].textContent.trim())"""))


async def total_ui(pg):
    await ir(pg, 'debts')
    t = await pg.evaluate("(()=>{const e=document.querySelector('#totalCard .big');return e?e.textContent:null})()")
    return int(re.sub(r'\D', '', t)) if t and re.sub(r'\D', '', t) else None


async def cuenta_ui(pg):   # la línea «En 2 deudas.» de la tarjeta «Debés en total»
    await ir(pg, 'debts')
    return await pg.evaluate("(()=>{const e=document.querySelector('#totalCard .money');return e?e.textContent.trim():null})()")


async def abrir_historial(pg):
    """v7.111 · spec 6cb (7) y 6cb.2: el historial ya no es una tarjeta de Progreso: es la fila «Historial de pagos ›» (con cuántos pagos hay a la
       derecha), que abre la hoja de todos los pagos; sin pagos la fila no sale. Devuelve el número de la fila (None si no hay fila)."""
    await ir(pg, 'progress')
    fila = pg.locator('#view [data-action=pays]')
    if not await fila.count():
        return None
    n = await pg.evaluate("(document.querySelector('#view [data-action=pays] .val')||{}).textContent||''")
    await fila.first.click(); await esperar(pg, 600)
    return n


async def historial_ui(pg):
    """Los pagos como se ven en la hoja «Historial de pagos» ([nombre, monto]). Sin fila (sin pagos) es []. Si el número de la fila de Progreso
       no es cuántos pagos lista la hoja, se agrega ['cuenta de la fila', n] para que ninguna comparación pase."""
    n = await abrir_historial(pg)
    if n is None:
        return []
    filas = await pg.evaluate("""[...document.querySelectorAll('#sheet.open #paysList [data-action=dhist][data-p]')].map(e=>[e.querySelector('.name').childNodes[0].textContent.trim(),
      +e.querySelector('.amt').childNodes[0].textContent.replace(/\\D/g,'')])""")
    await cerrar_hoja(pg)
    if n.strip() != str(len(filas)):
        filas.append(['cuenta de la fila', n])
    return filas


async def plan_ui(pg):   # el monto grande de «Tu plan» en Deudas = lo que se paga al mes
    await ir(pg, 'debts')
    t = await pg.evaluate("(document.querySelector('#planHead .big')||{}).textContent||''")
    return int(re.sub(r'\D', '', t)) if re.sub(r'\D', '', t) else None


async def hay_armar_plan(pg):
    r = {}
    for tab in ('today', 'debts'):
        await ir(pg, tab)
        r[tab] = await pg.locator('#view [data-action=wiz-open]').count() > 0
    return r


async def terminar_wiz(pg):
    """Armá tu plan hasta el final con clics: finish > choose > next (sin tocar lo que el paso 2 trae de fábrica)."""
    for _ in range(10):
        if await pg.locator('[data-action=wiz-finish]').count():
            await pg.click('[data-action=wiz-finish]'); await esperar(pg, 800)
            if await pg.locator('#sheet.open #q54Save').count():
                await pg.click('#q54Save'); await esperar(pg, 450)
            return True
        for sel in ('.wiz [data-action=wiz-choose]', '.wiz [data-action=wiz-next]'):
            if await pg.locator(sel).count():
                await pg.click(sel); await esperar(pg, 450); break
        else:
            return False
    return False


async def inyectar(pg, est):
    """Escribe el estado viejo en localStorage desde una página del mismo origen que NO es la app (así la app no lo pisa), y abre la app."""
    await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(est)])
    await pg.goto(APP); await esperar(pg, 800)


async def restaurar(pg, ruta, aceptar=True):
    await pg.click('header [data-action=settings]'); await esperar(pg, 450)
    await pg.evaluate("(()=>{const b=document.querySelector('#view .aj-grupo[data-g=datos] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla datos (fila 45, 6v8.40)');b.click()})()"); await esperar(pg, 450)
    async with pg.expect_file_chooser() as fc:
        await pg.click('#sheet.open [data-action=restore]')
    ch = await fc.value
    await ch.set_files(ruta); await esperar(pg, 600)
    await pg.click('#confirmYes' if aceptar else '#confirmNo'); await esperar(pg, 900)
    await cerrar_hoja(pg)


# ---------- casos ----------
async def c1(nueva):
    """(1) bienvenida 100 000 → «+ Agregar una deuda» dos veces con 50 000 → «Todas mis deudas» ya no está y el total es 100 000, no 200 000."""
    # v7.114 · spec 6bn.8 b (reemplaza a 6bn.8): del 1 nov al 20 dic «Armá tu plan» sigue primero en Hoy y el paso «Tu aguinaldo» sale debajo (dos pasos, 01 y 02).
    # El caso corre con reloj fijo fuera de esas fechas (6 oct), donde Hoy pinta un solo paso, para comprobar que la tarjeta «Armá tu plan» sigue en Hoy y en Deudas; 6bn.8 b tiene su prueba aparte (v7114/agui_q.py).
    ctx, pg, errs = await nueva(reloj='2026-10-06T10:00:00-06:00'); R = {}
    await bienvenida(pg, '100000', '50000', '900000')
    R['antes'] = nombres((await estado(pg))['S'])
    await agregar_deuda(pg, 'Tarjeta A', '50000', '10000', '30', '5', 'card')
    R['tras_1ra_ui'] = await nombres_ui(pg)
    # 6l N: antes «se quita al guardar la primera deuda propia»; ahora se queda con la diferencia (100 000 − 50 000), con su pago a la mitad (50 000 → 25 000)
    R['ok_tras_1ra_sin_todas'] = 'Todas mis deudas' not in R['tras_1ra_ui'] and R['tras_1ra_ui'] == sorted([REST, 'Tarjeta A'])
    e1 = await estado(pg); r1 = [d for d in e1['S']['debts'] if d['name'] == REST]
    R['ok_tras_1ra_resta_50000_pago_25000'] = len(r1) == 1 and r1[0]['balance'] == 50000 and r1[0]['min'] == 25000
    R['total_tras_1ra'] = await total_ui(pg)
    R['ok_total_tras_1ra_100000'] = R['total_tras_1ra'] == 100000                       # el total no baja mientras anotás
    await agregar_deuda(pg, 'Préstamo B', '50000', '10000', '20', '20', 'loan')
    R['tras_2da_ui'] = await nombres_ui(pg)
    R['ok_nombres'] = R['tras_2da_ui'] == ['Préstamo B', 'Tarjeta A']      # 6l N: con la 2.ª, lo anotado alcanza y «Lo que falta anotar» se va sola
    R['total_ui'] = await total_ui(pg)
    R['ok_total_100000'] = R['total_ui'] == 100000
    R['cuenta_ui'] = await cuenta_ui(pg)
    R['ok_en_2_deudas'] = R['cuenta_ui'] == 'En 2 deudas.'
    e = await estado(pg)
    R['ok_suma_S_100000'] = round(sum(d['balance'] for d in e['S']['debts'])) == 100000
    R['ok_persistido_igual'] = e['LS'] is not None and nombres_guardados(e['LS']) == nombres(e['S'])
    R['ok_key_correcta'] = e['KEY'] == KEY
    # lo que no cambia: el plan sigue sin armar y el camino no cambia
    R['planDone'] = e['S']['planDone']; R['method'] = e['S']['method']
    R['ok_plan_sin_armar'] = e['S']['planDone'] is False and e['S']['method'] == 'snowball'
    R['tarjeta_armar_plan'] = await hay_armar_plan(pg)
    R['ok_tarjeta_armar_plan_sigue'] = all(R['tarjeta_armar_plan'].values())
    await ir(pg, 'debts')
    R['info_texto_tarjeta_armar_plan'] = await pg.evaluate("(document.getElementById('wizBanner')||{}).innerText||null")
    # las horas de Hoy: 100 000 ÷ (900 000 ÷ 173) = 19 h, no 38 h
    await ir(pg, 'today'); await esperar(pg, 2300)
    hc = await pg.evaluate("(document.getElementById('hoursCard')||{}).innerText||''")
    R['hoy_horas_texto'] = re.sub(r'\s+', ' ', hc)[:90]
    R['ok_hoy_19_horas'] = bool(re.search(r'\b19 h\b', hc)) and not re.search(r'\b38 h\b', hc)
    # recargar no la trae de vuelta
    await pg.reload(); await esperar(pg, 800)
    R['ok_recarga_nombres'] = await nombres_ui(pg) == ['Préstamo B', 'Tarjeta A']
    R['ok_recarga_total'] = await total_ui(pg) == 100000
    # Armá tu plan después de todo eso sigue funcionando y deja lo mismo
    await ir(pg, 'debts'); await pg.click('#view [data-action=wiz-open]'); await esperar(pg, 500)
    R['wiz_termino'] = await terminar_wiz(pg)
    e = await estado(pg)
    R['ok_wiz_final'] = R['wiz_termino'] and nombres(e['S']) == ['Préstamo B', 'Tarjeta A'] and e['S']['planDone'] is True and round(sum(d['balance'] for d in e['S']['debts'])) == 100000
    R['errores'] = errs; await ctx.close(); return R


async def c1en(nueva):
    """(1, en inglés) lo mismo con la app en inglés: la deuda de la bienvenida se llama distinto y aun así se quita."""
    ctx, pg, errs = await nueva(); R = {}
    await pg.click('#langPill'); await esperar(pg, 400)
    R['idioma'] = await pg.evaluate("S.lang")
    await bienvenida(pg, '100000', '50000', '900000')
    nombre_en = await pg.evaluate("I18N.en.ob_debt_name")
    R['nombre_bienvenida_en'] = nombre_en
    R['ok_la_bienvenida_estaba'] = nombres((await estado(pg))['S']) == [nombre_en]
    await agregar_deuda(pg, 'Card A', '50000', '10000', '30', '5', 'card')
    R['ok_tras_1ra_en'] = await nombres_ui(pg) == sorted([REST_EN, 'Card A'])             # 6l N: en inglés la diferencia se llama «Still to write down»
    await agregar_deuda(pg, 'Loan B', '50000', '10000', '20', '20', 'loan')
    R['nombres_ui'] = await nombres_ui(pg)
    R['ok_nombres'] = R['nombres_ui'] == ['Card A', 'Loan B']
    R['total_ui'] = await total_ui(pg)
    R['ok_total_100000'] = R['total_ui'] == 100000
    R['errores'] = errs; await ctx.close(); return R


async def c2(nueva):
    """(2) datos guardados por la versión vieja con «Todas mis deudas» (onb:true) y una deuda propia → al abrir la app queda solo la propia."""
    ctx, pg, errs = await nueva(); R = {}
    est = estado_viejo([WELCOME(balance=80000), PROPIA()], payments=[pago_a_bienvenida()], budget=60000)
    await inyectar(pg, est)
    e = await estado(pg)
    R['ok_key_correcta'] = e['KEY'] == KEY
    R['S_nombres'] = nombres(e['S'])
    # 6l N: la de la bienvenida (80 000, pago 50 000) se queda con la diferencia 80 000 − 50 000 = 30 000 y su pago baja en la misma proporción (50 000 × 3/8 = 18 750)
    R['ok_S_solo_la_propia'] = R['S_nombres'] == sorted([REST, 'Tarjeta BAC'])
    R['ok_resta_30000_pago_18750'] = [[d['balance'], d['min']] for d in e['S']['debts'] if d['name'] == REST] == [[30000, 18750]]
    R['ui_nombres'] = await nombres_ui(pg)
    R['ok_ui_solo_la_propia'] = R['ui_nombres'] == sorted([REST, 'Tarjeta BAC'])
    R['total_ui'] = await total_ui(pg)
    R['ok_total_lo_anotado_50000'] = R['total_ui'] == 80000                            # 6l N: el total no baja (era 80 000): 50 000 anotados + 30 000 que faltan
    # el pago anotado a «Todas mis deudas» no se pierde: sigue en el historial (la deuda sigue viva, con su nombre de ahora)
    R['historial'] = await historial_ui(pg)
    R['ok_pago_sigue_con_su_nombre'] = R['historial'] == [[REST, 20000]]
    R['ok_un_solo_pago'] = len(e['S']['payments']) == 1
    R['info_guardado_ya_limpio'] = None if e['LS'] is None else nombres(e['LS'])       # el spec no dice si se guarda al abrir
    R['info_budget'] = e['S']['budget']
    R['ok_plan_sin_armar'] = e['S']['planDone'] is False
    await pg.reload(); await esperar(pg, 800)
    R['ok_recarga_igual'] = await nombres_ui(pg) == sorted([REST, 'Tarjeta BAC']) and await total_ui(pg) == 80000
    R['ok_recarga_pago_igual'] = await historial_ui(pg) == [[REST, 20000]]
    R['errores'] = errs; await ctx.close(); return R


async def c2b(nueva):
    """(2, variantes) datos viejos más raros. ok_*: la propia sin marca onb no se toca y la de la bienvenida con marca se quita.
       info_*: la de la bienvenida SIN marca onb (datos de antes de la marca) y la tasa editada: el spec no lo fija."""
    ctx, pg, errs = await nueva(); R = {}
    # propia sin la llave onb (otra forma de lo viejo)
    propia = PROPIA(); propia.pop('onb')
    await inyectar(pg, estado_viejo([WELCOME(), propia], budget=60000))
    R['ok_propia_sin_marca'] = (await nombres_ui(pg)) == sorted([REST, 'Tarjeta BAC'])    # 6l N: la propia sin marca no se toca; la de la bienvenida (100 000) queda con 50 000
    # dos propias + la de la bienvenida → quedan las dos propias
    await inyectar(pg, estado_viejo([WELCOME(), PROPIA(), PROPIA(id='mia2', name='Préstamo X', type='loan')], budget=60000))
    R['ok_dos_propias'] = (await nombres_ui(pg)) == ['Préstamo X', 'Tarjeta BAC']      # 6l N: 50 000 + 50 000 alcanzan los 100 000 y la de la bienvenida se va
    R['ok_dos_propias_total'] = (await total_ui(pg)) == 100000
    # la de la bienvenida sin la llave onb (planDone:false, nombre de siempre)
    w = WELCOME(); w.pop('onb'); w.pop('aprAssumed')
    await inyectar(pg, estado_viejo([w, PROPIA()], budget=60000))
    R['info_bienvenida_sin_marca'] = await nombres_ui(pg)
    # la de la bienvenida con marca, pero el plan ya terminado (planDone:true): no debería existir; ¿qué hace?
    await inyectar(pg, estado_viejo([WELCOME(), PROPIA()], budget=60000, planDone=True))
    R['info_planDone_true_con_marca'] = await nombres_ui(pg)
    R['errores'] = errs; await ctx.close(); return R


async def c3(nueva):
    """(3) restaurar un archivo de respaldo con las dos → queda solo la propia (Ajustes > Más > Restaurar, selector de archivos real)."""
    ctx, pg, errs = await nueva(); R = {}
    await bienvenida(pg, '100000', '50000', '900000')       # la app ya en uso: Ajustes no está durante la bienvenida
    ruta = os.path.join(TMP, 'respaldo-viejo.json')
    with open(ruta, 'w', encoding='utf-8') as f:
        json.dump(estado_viejo([WELCOME(balance=80000), PROPIA()], payments=[pago_a_bienvenida()], budget=60000), f, ensure_ascii=False, indent=2)
    await restaurar(pg, ruta, aceptar=False)                  # «No»: no se toca nada
    e = await estado(pg)
    R['ok_cancelar_no_cambia_nada'] = nombres(e['S']) == ['Todas mis deudas'] and e['S']['debts'][0]['balance'] == 100000 and e['S']['payments'] == []
    await restaurar(pg, ruta)
    e = await estado(pg)
    R['S_nombres'] = nombres(e['S'])
    R['ok_S_solo_la_propia'] = R['S_nombres'] == sorted([REST, 'Tarjeta BAC'])          # 6l N: lo mismo que c2 (80 000 − 50 000 = 30 000 que faltan)
    R['ui_nombres'] = await nombres_ui(pg)
    R['ok_ui_solo_la_propia'] = R['ui_nombres'] == sorted([REST, 'Tarjeta BAC'])
    R['ok_total_50000'] = await total_ui(pg) == 80000
    R['ok_pago_sigue_con_su_nombre'] = await historial_ui(pg) == [[REST, 20000]]
    R['ok_persistido'] = e['LS'] is not None and nombres_guardados(e['LS']) == sorted([REST, 'Tarjeta BAC'])
    await pg.reload(); await esperar(pg, 800)
    R['ok_recarga_igual'] = await nombres_ui(pg) == sorted([REST, 'Tarjeta BAC'])
    R['errores'] = errs; await ctx.close(); return R


async def c4(nueva):
    """(4) un pago anotado a «Todas mis deudas» antes de quitarla sigue en el historial con ese nombre."""
    ctx, pg, errs = await nueva(); R = {}
    await bienvenida(pg, '100000', '50000', '900000')
    await ir(pg, 'today')
    await pg.click('#view [data-action=pay]'); await esperar(pg, 500)
    await pg.evaluate("document.querySelectorAll('#sheet details').forEach(x=>x.open=true)"); await pg.fill('#pInt', '0')   # v7.59 (U2): «Intereses incluidos» trae el interés del mes (₡1,667 al 20 %); aquí los ₡50,000 van enteros a capital
    await pg.click('[data-action=pay-confirm]'); await esperar(pg, 1500)
    await cerrar_hoja(pg)
    R['historial_antes'] = await historial_ui(pg)
    R['ok_pago_anotado'] = R['historial_antes'] == [['Todas mis deudas', 50000]]
    # v7.64 (spec 6m.1 g / L32 12b): «Horas a casa» ya no está en Hoy (la caja de Hoy dice las horas que debés); el número de horas a casa vive en Progreso (#jarHero)
    await ir(pg, 'progress'); await esperar(pg, 2300)
    antes = await pg.evaluate("(document.querySelector('#jarHero')||{}).innerText||''")
    ha_antes = re.search(r'(\d+) h\s*horas a casa', antes, re.I)  # v8 (6v8.4): los rótulos van en mayúsculas
    await agregar_deuda(pg, 'Tarjeta A', '50000', '10000', '30', '5', 'card')
    e = await estado(pg)
    R['S_nombres'] = nombres(e['S'])
    R['ok_ya_no_esta_todas'] = 'Todas mis deudas' not in R['S_nombres'] and await nombres_ui(pg) == ['Tarjeta A']
    R['ok_el_pago_no_se_perdio'] = len(e['S']['payments']) == 1 and e['S']['payments'][0]['total'] == 50000
    R['info_nombre_guardado_en_el_pago'] = e['S']['payments'][0].get('name') if e['S']['payments'] else None
    R['historial_despues'] = await historial_ui(pg)
    R['ok_historial_con_su_nombre'] = R['historial_despues'] == [['Todas mis deudas', 50000]]
    # al tocar la fila abre la hoja de esa deuda quitada con el nombre y el pago
    # v7.111 · spec 6cb: la fila del pago está en la hoja «Historial de pagos» (la abre la fila de Progreso); al tocarla abre la hoja de esa deuda quitada
    await abrir_historial(pg)
    await pg.click('#sheet.open #paysList [data-action=dhist][data-p]'); await esperar(pg, 600)
    hoja = await pg.evaluate("document.getElementById('sheet').innerText")
    R['hoja_texto'] = re.sub(r'\s+', ' ', hoja)[:160]
    R['ok_hoja_con_nombre_y_pago'] = 'Todas mis deudas' in hoja and '50,000' in hoja
    await cerrar_hoja(pg)
    R['ok_total_50000'] = await total_ui(pg) == 50000                                # lo anotado: 50 000
    await ir(pg, 'progress'); await esperar(pg, 2300)
    despues = await pg.evaluate("(document.querySelector('#jarHero')||{}).innerText||''")
    ha_despues = re.search(r'(\d+) h\s*horas a casa', despues, re.I)
    R['horas_a_casa'] = [ha_antes and ha_antes.group(1), ha_despues and ha_despues.group(1)]
    R['ok_horas_a_casa_no_cambian'] = bool(ha_antes) and bool(ha_despues) and ha_antes.group(1) == ha_despues.group(1) and int(ha_antes.group(1)) > 0
    R['errores'] = errs; await ctx.close(); return R


async def editar_bienvenida(pg, nombre=None, saldo=None, tasa=None, guardar=True):
    await ir(pg, 'debts')
    await pg.click('#view [data-action=dhist]'); await esperar(pg, 500)
    await pg.click('#sheet [data-action=edit]'); await esperar(pg, 500)
    if nombre is not None: await pg.fill('#dName', nombre)
    if saldo is not None: await pg.fill('#dBal', saldo)
    if tasa is not None: await pg.fill('#dApr', tasa)
    if guardar:
        await pg.click('[data-action=debt-save]'); await esperar(pg, 650)
    await cerrar_hoja(pg)      # al guardar, la app vuelve a la hoja de la deuda; y sin guardar también hay hojas abiertas


async def c5(nueva):
    """(5) a «Todas mis deudas» le cambiás el nombre o el saldo en su hoja y después agregás otra deuda → NO se quita (ni al agregar ni al recargar)."""
    R = {}
    for clave, kw, esperado in (('nombre', {'nombre': 'Mi hipoteca'}, ['Mi hipoteca', 'Tarjeta A']),
                                ('saldo', {'saldo': '90000'}, ['Tarjeta A', 'Todas mis deudas'])):
        ctx, pg, errs = await nueva()
        await bienvenida(pg, '100000', '50000', '900000')
        await editar_bienvenida(pg, **kw)
        e = await estado(pg); d = e['S']['debts'][0]
        R[f'{clave}_editada'] = [d['name'], d['balance']]
        R[f'ok_{clave}_edicion_aplicada'] = (d['name'] == 'Mi hipoteca') if clave == 'nombre' else (d['balance'] == 90000)
        await agregar_deuda(pg, 'Tarjeta A', '50000', '10000', '30', '5', 'card')
        R[f'{clave}_ui'] = await nombres_ui(pg)
        R[f'ok_{clave}_no_se_quita'] = R[f'{clave}_ui'] == sorted(esperado)
        R[f'{clave}_total'] = await total_ui(pg)
        R[f'ok_{clave}_total'] = R[f'{clave}_total'] == (150000 if clave == 'nombre' else 140000)
        await pg.reload(); await esperar(pg, 800)
        R[f'ok_{clave}_recarga_no_se_quita'] = await nombres_ui(pg) == sorted(esperado)
        R[f'errores_{clave}'] = errs; await ctx.close()
    R['errores'] = []
    return R


async def c5b(nueva):
    """(5, bordes que el spec no fija: solo informan) guardar sin cambiar nada; cambiar solo la tasa (lo que la propia app le pide al usuario)."""
    R = {}
    for clave, kw in (('sin_cambios', {}), ('solo_tasa', {'tasa': '24'})):
        ctx, pg, errs = await nueva()
        await bienvenida(pg, '100000', '50000', '900000')
        await editar_bienvenida(pg, **kw)
        await agregar_deuda(pg, 'Tarjeta A', '50000', '10000', '30', '5', 'card')
        R[f'info_{clave}_nombres'] = await nombres_ui(pg)
        R[f'info_{clave}_total'] = await total_ui(pg)
        R[f'errores_{clave}'] = errs; await ctx.close()
    R['errores'] = []
    return R


async def c6(nueva):
    """(6) si solo existe la de la bienvenida (sin deudas propias), no se quita; y si la deuda nueva no se puede guardar, tampoco."""
    ctx, pg, errs = await nueva(); R = {}
    await bienvenida(pg, '100000', '50000', '900000')
    R['ok_sola_al_inicio'] = await nombres_ui(pg) == ['Todas mis deudas']
    await pg.reload(); await esperar(pg, 800)
    R['ok_sola_tras_recargar'] = await nombres_ui(pg) == ['Todas mis deudas'] and await total_ui(pg) == 100000
    # una deuda nueva que NO se puede guardar: compra a cuotas vacía (la hoja avisa y no guarda)
    await ir(pg, 'debts')
    await pg.click('#view [data-action=edit]'); await esperar(pg, 500)
    await pg.click('#dType [data-v=cuotas]'); await esperar(pg, 200)
    await pg.click('[data-action=debt-save]'); await esperar(pg, 500)
    R['error_visible'] = await pg.evaluate("(()=>{const e=document.getElementById('dErr');return !!e&&e.textContent.trim()!==''&&getComputedStyle(e).display!=='none'})()")
    e = await estado(pg)
    R['ok_cuotas_vacia_no_guarda_ni_quita'] = R['error_visible'] and nombres(e['S']) == ['Todas mis deudas'] and e['S']['debts'][0].get('onb') is True
    await cerrar_hoja(pg)
    # otra que tampoco se puede guardar: un saldo de 307 dígitos (finito, pero desborda al pasar a céntimos; con 400 dígitos num() da 0 y sí se guarda)
    await ir(pg, 'debts')
    await pg.click('#view [data-action=edit]'); await esperar(pg, 500)
    await pg.click('#dType [data-v=loan]')
    await pg.fill('#dName', 'Desborde'); await pg.fill('#dBal', '9' * 307); await pg.fill('#dApr', '20'); await pg.fill('#dMin', '10000'); await pg.select_option('#dDue', '10')
    await pg.click('[data-action=debt-save]'); await esperar(pg, 650)
    e = await estado(pg)
    guardada = any(d['name'] == 'Desborde' for d in e['S']['debts'])
    R['ok_precondicion_el_desborde_no_se_guarda'] = not guardada                      # si esto falla, el caso no prueba lo que dice
    # v7.116 · 6bu.4 y 6bu.3 (dBal, tope de saldos ₡5,000,000,000, aviso en dErr): antes no se guardaba en silencio (6bk.5); ahora dice `num_big`
    R['ok_desborde_dice_num_big'] = await pg.evaluate("(()=>{const e=document.getElementById('dErr');return !!e&&e.textContent.trim()})()") == 'Ese monto es demasiado grande. Revisalo.'
    R['ok_desborde_no_quita_la_de_la_bienvenida'] = nombres(e['S']) == ['Todas mis deudas'] and e['S']['debts'][0].get('onb') is True
    await cerrar_hoja(pg)
    R['ok_sola_al_final'] = await nombres_ui(pg) == ['Todas mis deudas']
    # restaurar un archivo que solo trae la de la bienvenida: se queda
    ruta = os.path.join(TMP, 'respaldo-solo-bienvenida.json')
    with open(ruta, 'w', encoding='utf-8') as f:
        json.dump(estado_viejo([WELCOME()], budget=50000), f, ensure_ascii=False)
    await restaurar(pg, ruta)
    R['ok_restaurar_sola_se_queda'] = await nombres_ui(pg) == ['Todas mis deudas'] and await total_ui(pg) == 100000
    # abrir la app con datos guardados que solo traen la de la bienvenida (como lo guardaba la versión vieja)
    await inyectar(pg, estado_viejo([WELCOME()], budget=50000))
    R['ok_abrir_sola_se_queda'] = await nombres_ui(pg) == ['Todas mis deudas']
    R['errores'] = errs; await ctx.close(); return R


async def c7(nueva):
    """(7) dos copias abiertas a la vez que comparten localStorage: en B se abre Armá tu plan y se anota una deuda; en A se vuelve a hacer
       la bienvenida (Ajustes > Más > Borrar todo); en B se anota otra, B se recarga y termina Armá tu plan → no debe quedar «Todas mis deudas»."""
    ctx, A, errsA = await nueva(); R = {}
    await bienvenida(A, '100000', '50000', '900000')
    B = await ctx.new_page(); errsB = []; vigilar(B, errsB); B.set_default_timeout(10000)
    await B.goto(APP); await esperar(B, 800)
    R['B_ve_la_bienvenida_de_A'] = await nombres_ui(B)
    await ir(B, 'debts'); await B.click('#view [data-action=wiz-open]'); await esperar(B, 500)
    await B.click('.wiz [data-action=wiz-next]'); await esperar(B, 400)                       # del paso 0 al paso 1 (deudas)
    async def anotar(pg, name, bal, minimo, apr, due):
        await pg.fill('#wName', name); await pg.fill('#wBal', bal); await pg.fill('#wApr', apr); await pg.fill('#wMin', minimo); await pg.select_option('#wDue', due)
        await pg.click('[data-action=wiz-add]'); await esperar(pg, 450)
    await anotar(B, 'Tarjeta A', '50000', '10000', '30', '5')
    R['B_deudas_en_el_asistente_1'] = await B.evaluate("wiz?wiz.debts.map(d=>d.name):null")
    # A: «Borrar todo» y la bienvenida otra vez
    await A.click('header [data-action=settings]'); await esperar(A, 450)
    await A.evaluate("(()=>{const b=document.querySelector('#view .aj-grupo[data-g=datos] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla datos (fila 45, 6v8.40)');b.click()})()"); await esperar(A, 450)
    await A.click('#sheet.open [data-action=reset]'); await esperar(A, 450)
    await A.click('#confirmYes'); await esperar(A, 800)
    await bienvenida(A, '100000', '50000', '900000')
    R['A_tras_empezar_de_nuevo'] = nombres((await estado(A))['S'])
    R['ok_A_empezo_de_nuevo'] = R['A_tras_empezar_de_nuevo'] == ['Todas mis deudas']
    # B: anota otra y se recarga
    await anotar(B, 'Préstamo B', '50000', '10000', '20', '20')
    R['B_deudas_en_el_asistente_2'] = await B.evaluate("wiz?wiz.debts.map(d=>d.name):null")
    await B.reload(); await esperar(B, 900)
    R['info_B_asistente_restaurado'] = await B.evaluate("typeof wiz!=='undefined'&&wiz!==null")
    R['info_B_deudas_del_asistente_tras_recargar'] = await B.evaluate("typeof wiz!=='undefined'&&wiz?wiz.debts.map(d=>d.name):null")
    R['info_B_S_tras_recargar'] = nombres((await estado(B))['S'])
    if not R['info_B_asistente_restaurado']:       # si la app no devuelve el borrador, se abre de nuevo y se anotan las dos
        await ir(B, 'debts'); await B.click('#view [data-action=wiz-open]'); await esperar(B, 500)
        await B.click('.wiz [data-action=wiz-next]'); await esperar(B, 400)
        await anotar(B, 'Tarjeta A', '50000', '10000', '30', '5'); await anotar(B, 'Préstamo B', '50000', '10000', '20', '20')
    R['wiz_termino'] = await terminar_wiz(B)
    e = await estado(B)
    R['B_S_nombres_final'] = nombres(e['S'])
    R['ok_B_sin_todas_mis_deudas'] = R['wiz_termino'] and 'Todas mis deudas' not in R['B_S_nombres_final'] and not any(d.get('onb') for d in e['S']['debts'])
    R['ok_B_nombres'] = R['B_S_nombres_final'] == ['Préstamo B', 'Tarjeta A']
    R['B_total'] = await total_ui(B)
    R['ok_B_total_100000'] = R['B_total'] == 100000
    R['ok_B_persistido'] = e['LS'] is not None and nombres(e['LS']) == ['Préstamo B', 'Tarjeta A']
    R['ok_B_plan_hecho'] = e['S']['planDone'] is True
    # recargar la copia B otra vez: sigue igual
    await B.reload(); await esperar(B, 800)
    R['ok_B_recarga_igual'] = await nombres_ui(B) == ['Préstamo B', 'Tarjeta A'] and await total_ui(B) == 100000
    R['errores'] = errsA + errsB
    await ctx.close(); return R


async def c8(nueva):
    """(8) el pago al mes de la bienvenida no cambia al quitarla, salvo que quede por debajo de la suma de mínimos (entonces sube a los mínimos); v7.58 · D8: al agregar una deuda lo de más se queda (nunca baja)."""
    ctx, pg, errs = await nueva(); R = {}
    await bienvenida(pg, '600000', '80000', '900000')
    e = await estado(pg)
    R['presupuesto_inicial'] = e['S']['budget']
    R['ok_presupuesto_inicial_80000'] = e['S']['budget'] == 80000
    await agregar_deuda(pg, 'Tarjeta A', '300000', '10000', '30', '5', 'card')           # suma de mínimos propios: 10 000 < 80 000
    e = await estado(pg)
    R['tras_1ra'] = {'nombres': nombres(e['S']), 'budget': e['S']['budget']}
    R['ok_1ra_se_quito_la_de_la_bienvenida'] = nombres(e['S']) == sorted([REST, 'Tarjeta A'])      # 6l N: se queda con 300 000 y su pago baja a la mitad (80 000 → 40 000)
    R['ok_1ra_resta_300000_pago_40000'] = [[d['balance'], d['min']] for d in e['S']['debts'] if d['name'] == REST] == [[300000, 40000]]
    R['ok_1ra_pago_se_queda_en_80000'] = e['S']['budget'] == 80000
    R['plan_ui_tras_1ra'] = await plan_ui(pg)
    R['ok_1ra_plan_ui_80000'] = R['plan_ui_tras_1ra'] == 80000
    await agregar_deuda(pg, 'Préstamo B', '300000', '80000', '20', '20', 'loan')         # suma de mínimos propios: 90 000 (v7.58 · D8: más los 30 000 de lo de más)
    e = await estado(pg)
    R['tras_2da'] = {'nombres': nombres(e['S']), 'budget': e['S']['budget']}
    R['ok_2da_lo_de_mas_se_queda_120000'] = e['S']['budget'] == 120000   # v7.58 · D8: mínimos 90 000 + los 30 000 de lo de más que dejó la 1ra (antes: sube a los mínimos, 90 000)
    R['plan_ui_tras_2da'] = await plan_ui(pg)
    R['ok_2da_plan_ui_120000'] = R['plan_ui_tras_2da'] == 120000
    await pg.reload(); await esperar(pg, 800)
    R['ok_recarga_120000'] = (await estado(pg))['S']['budget'] == 120000
    R['errores'] = errs; await ctx.close(); return R


async def c9(nueva):
    """(extra) una deuda PROPIA que el usuario llama igual que la de la bienvenida: se manda por la marca, no por el nombre."""
    ctx, pg, errs = await nueva(); R = {}
    await bienvenida(pg, '100000', '50000', '900000')
    await agregar_deuda(pg, 'Todas mis deudas', '50000', '10000', '30', '5', 'card')
    forma = lambda e: [[d['name'], d['balance'], d.get('onb')] for d in e['debts']]
    e = await estado(pg)
    R['S'] = forma(e['S'])
    # 6l N: la tuya (marca onb false) se queda aparte de «Lo que falta anotar» (marca onb true, 50 000); la marca manda, no el nombre
    R['ok_queda_solo_la_tuya'] = R['S'] == [[REST, 50000, True], ['Todas mis deudas', 50000, False]]
    R['ok_total_50000'] = await total_ui(pg) == 100000
    await pg.reload(); await esperar(pg, 800)
    R['S_tras_recargar'] = forma((await estado(pg))['S'])
    R['ok_recarga_sigue_la_tuya'] = R['S_tras_recargar'] == [[REST, 50000, True], ['Todas mis deudas', 50000, False]]
    # desde datos guardados: la de la bienvenida (onb:true, 100 000) y una tuya con el mismo nombre (onb:false, 50 000)
    await inyectar(pg, estado_viejo([WELCOME(), PROPIA(name='Todas mis deudas')]))
    R['abrir_S'] = forma((await estado(pg))['S'])
    R['ok_abrir_deja_la_tuya'] = R['abrir_S'] == [[REST, 50000, True], ['Todas mis deudas', 50000, False]]
    R['errores'] = errs; await ctx.close(); return R


async def c10(nueva):
    """(extra) la primera deuda propia es una compra a cuotas (otra rama de la hoja): también quita la de la bienvenida."""
    ctx, pg, errs = await nueva(); R = {}
    await bienvenida(pg, '100000', '50000', '900000')
    await ir(pg, 'debts')
    await pg.click('#view [data-action=edit]'); await esperar(pg, 500)
    await pg.click('#dType [data-v=cuotas]'); await esperar(pg, 200)
    await pg.fill('#dName', 'Celular'); await pg.fill('#dMin', '20000'); await pg.fill('#dLeft', '5'); await pg.select_option('#dDue', '5')
    await pg.click('[data-action=debt-save]'); await esperar(pg, 700)
    e = await estado(pg)
    R['S'] = [[d['name'], d['type'], d['balance'], d.get('onb')] for d in e['S']['debts']]
    R['ok_solo_el_celular'] = R['S'] == [['Celular', 'cuotas', 100000, False]]
    R['ok_ui'] = await nombres_ui(pg) == ['Celular']
    R['ok_total_100000'] = await total_ui(pg) == 100000
    await pg.reload(); await esperar(pg, 800)
    R['ok_recarga'] = await nombres_ui(pg) == ['Celular']
    R['errores'] = errs; await ctx.close(); return R


async def c11(nueva):
    """(extra) la app sigue funcionando después de quitarla: «Ya pagué» en Hoy va a la deuda propia, sin NaN ni errores."""
    ctx, pg, errs = await nueva(); R = {}
    await bienvenida(pg, '100000', '50000', '900000')
    await agregar_deuda(pg, 'Tarjeta A', '50000', '10000', '30', '5', 'card')
    await ir(pg, 'today')
    await pg.click('#view [data-action=pay]'); await esperar(pg, 500)
    hoja = re.sub(r'\s+', ' ', await pg.evaluate("document.getElementById('sheet').innerText"))
    R['hoja_pago'] = hoja[-110:]
    R['ok_hoja_habla_de_la_tuya'] = 'Tarjeta A' in hoja and 'Todas mis deudas' not in hoja
    await pg.click('[data-action=pay-confirm]'); await esperar(pg, 1500)
    await cerrar_hoja(pg)
    e = await estado(pg)
    own = next(d for d in e['S']['debts'] if d['name'] == 'Tarjeta A')
    R['pagos'] = [[p['debt'] == own['id'], p['total']] for p in e['S']['payments']]
    R['ok_pago_a_la_deuda_propia'] = len(e['S']['payments']) == 1 and e['S']['payments'][0]['debt'] == own['id']
    R['saldo'] = own['balance']
    R['ok_saldo_bajo_y_es_numero'] = isinstance(own['balance'], (int, float)) and 0 <= own['balance'] < 50000
    R['historial'] = await historial_ui(pg)
    R['ok_historial'] = len(R['historial']) == 1 and R['historial'][0][0] == 'Tarjeta A'
    await ir(pg, 'today'); await esperar(pg, 1500)
    R['ok_hoy_sin_nan'] = not re.search(r'NaN|undefined|Infinity', await pg.evaluate("document.getElementById('view').innerText"))
    R['errores'] = errs; await ctx.close(); return R


# ---------- casos de la revisión adversarial (k1–k5) ----------
TODO_PAGADO = 'Todo lo de este mes está pagado'      # el título de «Tu próximo pago» cuando no queda nada por pagar este mes (I18N es focus_done_t)


async def logros(pg):
    return sorted(await pg.evaluate("S.earned||[]"))


async def guardar_vacia(pg):
    """«+ Agregar una deuda» y «Guardar» sin escribir nada (un clic de verdad en cada botón)."""
    await ir(pg, 'debts')
    await pg.click('#view [data-action=edit]'); await esperar(pg, 500)
    await pg.click('[data-action=debt-save]'); await esperar(pg, 700)
    await cerrar_hoja(pg)


async def hoy_texto(pg):
    await ir(pg, 'today'); await esperar(pg, 2300)
    return re.sub(r'\s+', ' ', await pg.evaluate("document.getElementById('view').innerText"))


async def k1(nueva):
    """(k1) «+ Agregar una deuda» y «Guardar» sin escribir nada: «Todas mis deudas» sigue, el total no cambia y no se gana ningún logro.
       Dos veces: recién empezada y con un «Ya pagué» a «Todas mis deudas» antes (con el pago, la versión con el error ganaba «Llegaste a casa»)."""
    R = {}
    for clave in ('sin_pago', 'con_pago'):
        ctx, pg, errs = await nueva()
        await bienvenida(pg, '100000', '50000', '900000')
        if clave == 'con_pago':
            await ir(pg, 'today')
            await pg.click('#view [data-action=pay]'); await esperar(pg, 500)
            await pg.click('[data-action=pay-confirm]'); await esperar(pg, 1500)
            await cerrar_hoja(pg)
            R[f'{clave}_historial'] = await historial_ui(pg)
            R[f'ok_{clave}_precondicion_pago_anotado'] = len(R[f'{clave}_historial']) == 1 and R[f'{clave}_historial'][0][0] == 'Todas mis deudas'
        antes = await estado(pg)
        total0 = await total_ui(pg)
        logros0 = await logros(pg)
        hoy0 = await hoy_texto(pg)
        R[f'{clave}_antes'] = {'nombres': nombres(antes['S']), 'total': total0, 'logros': logros0}
        R[f'ok_{clave}_precondicion_solo_la_de_la_bienvenida'] = nombres(antes['S']) == ['Todas mis deudas'] and total0 and total0 > 0
        await guardar_vacia(pg)
        e = await estado(pg)
        R[f'{clave}_despues'] = {'nombres': nombres(e['S']), 'total': await total_ui(pg), 'logros': await logros(pg)}
        R[f'ok_{clave}_sigue_todas_mis_deudas'] = 'Todas mis deudas' in await nombres_ui(pg)
        R[f'ok_{clave}_total_igual'] = await total_ui(pg) == total0
        R[f'ok_{clave}_la_de_la_bienvenida_intacta'] = any(d.get('onb') is True and d['name'] == 'Todas mis deudas' and d['balance'] == antes['S']['debts'][0]['balance'] for d in e['S']['debts'])
        R[f'ok_{clave}_sin_logros_nuevos'] = R[f'{clave}_despues']['logros'] == logros0
        R[f'ok_{clave}_sin_llegaste_a_casa'] = 'debtall' not in R[f'{clave}_despues']['logros']
        hoy = await hoy_texto(pg)
        R[f'{clave}_hoy'] = hoy[:200]
        # «Todo lo de este mes está pagado» solo puede salir si ya salía antes (con un «Ya pagué» de todo el mes sí sale; recién empezada, no)
        R[f'info_{clave}_hoy_dice_todo_pagado_antes'] = TODO_PAGADO in hoy0
        R[f'ok_{clave}_hoy_igual_en_lo_de_todo_pagado'] = (TODO_PAGADO in hoy) == (TODO_PAGADO in hoy0)
        if clave == 'sin_pago':
            R['ok_sin_pago_hoy_no_dice_todo_pagado'] = TODO_PAGADO not in hoy
        R[f'info_{clave}_nombres_tras_guardar_vacia'] = nombres(e['S'])      # si la app guarda o no una «Nueva deuda» de ₡0, el spec no lo fija
        await pg.reload(); await esperar(pg, 800)
        R[f'ok_{clave}_recarga_sigue'] = 'Todas mis deudas' in await nombres_ui(pg) and await total_ui(pg) == total0
        R[f'errores_{clave}'] = errs; await ctx.close()
    R['errores'] = []
    return R


async def k2(nueva):
    """(k2) datos guardados por la versión VIEJA: «Todas mis deudas» a la que le cambiaron el nombre en su hoja (la vieja dejaba onb:true)
       y otra deuda. Al abrir la app y al restaurar un archivo así, la renombrada NO se borra: es de la persona. Control: con el nombre
       de siempre (en español y en inglés) sigue quitándose."""
    R = {}
    renombrada = WELCOME(name='Tarjeta BAC')                                    # forma real de 2267834: onb:true, aprAssumed:true y otro nombre
    prestamo = PROPIA(id='mia1', name='Préstamo', type='card', balance=50000, apr=20, min=5000, due=10)
    est = estado_viejo([renombrada, prestamo], budget=60000)
    las_dos = ['Préstamo', 'Tarjeta BAC']
    # al abrir
    ctx, pg, errs = await nueva()
    await inyectar(pg, est)
    e = await estado(pg)
    R['ok_key_correcta'] = e['KEY'] == KEY
    R['abrir_S'] = nombres(e['S'])
    R['ok_abrir_S_las_dos'] = R['abrir_S'] == las_dos
    R['abrir_ui'] = await nombres_ui(pg)
    R['ok_abrir_ui_las_dos'] = R['abrir_ui'] == las_dos
    R['abrir_total'] = await total_ui(pg)
    R['ok_abrir_total_150000'] = R['abrir_total'] == 150000
    e = await estado(pg)
    R['ok_abrir_guardado_no_la_borra'] = e['LS'] is None or nombres(e['LS']) == las_dos        # si la app guarda al abrir, que no guarde sin ella
    R['info_abrir_marca_onb'] = [[d['name'], d.get('onb')] for d in e['S']['debts']]            # true o false: el spec solo pide que no se borre
    await pg.reload(); await esperar(pg, 800)
    R['ok_abrir_recarga_las_dos'] = await nombres_ui(pg) == las_dos and await total_ui(pg) == 150000
    await agregar_deuda(pg, 'Tarjeta Z', '30000', '3000', '30', '12', 'card')
    R['abrir_tras_agregar'] = await nombres_ui(pg)
    R['ok_abrir_agregar_otra_no_la_borra'] = R['abrir_tras_agregar'] == ['Préstamo', 'Tarjeta BAC', 'Tarjeta Z'] and await total_ui(pg) == 180000
    R['errores_abrir'] = errs; await ctx.close()
    # al restaurar un archivo exportado por la vieja
    ctx, pg, errs = await nueva()
    await bienvenida(pg, '100000', '50000', '900000')
    ruta = os.path.join(TMP, 'respaldo-renombrada.json')
    with open(ruta, 'w', encoding='utf-8') as f:
        json.dump(est, f, ensure_ascii=False, indent=2)
    await restaurar(pg, ruta)
    e = await estado(pg)
    R['restaurar_S'] = nombres(e['S'])
    R['ok_restaurar_S_las_dos'] = R['restaurar_S'] == las_dos
    R['ok_restaurar_ui_las_dos'] = await nombres_ui(pg) == las_dos
    R['ok_restaurar_total_150000'] = await total_ui(pg) == 150000
    R['ok_restaurar_persistido'] = e['LS'] is not None and nombres(e['LS']) == las_dos
    await pg.reload(); await esperar(pg, 800)
    R['ok_restaurar_recarga_las_dos'] = await nombres_ui(pg) == las_dos
    R['errores_restaurar'] = errs; await ctx.close()
    # control: con su nombre de siempre se quita, en español y en inglés
    ctx, pg, errs = await nueva()
    await inyectar(pg, estado_viejo([WELCOME(), prestamo], budget=60000))
    R['ok_control_es_se_quita'] = await nombres_ui(pg) == sorted([REST, 'Préstamo'])      # 6l N: con su nombre de siempre, la de la bienvenida (100 000) queda con 50 000
    nombre_en = await pg.evaluate("I18N.en.ob_debt_name")
    await inyectar(pg, estado_viejo([WELCOME(name=nombre_en), prestamo], budget=60000, lang='en'))
    R['control_en_nombre'] = nombre_en
    R['ok_control_en_se_quita'] = await nombres_ui(pg) == sorted([REST_EN, 'Préstamo'])
    R['errores_control'] = errs; await ctx.close()
    R['errores'] = []
    return R


async def k4(nueva):
    """(k4) datos de antes: «Todas mis deudas» con saldo y una deuda propia que ya está pagada (saldo 0). Al abrir NO se quita la de la bienvenida
       (no hay ninguna deuda propia con saldo), el total sigue siendo lo que se debe y no se gana ningún logro. Control: al guardar una deuda
       propia CON saldo, sí se quita. Reloj fijo (2 oct de 2026) para que las fechas de los logros no dependan del día en que se corre."""
    R = {}
    pagada = PROPIA(id='t1', name='Tarjeta', balance=0, apr=36, min=5000, due=3)
    pago = {'id': 'p1', 'debt': 't1', 'date': '2026-09-03', 'total': 20500, 'interest': 500, 'ins': 0}
    est = estado_viejo([WELCOME(), pagada], payments=[pago], budget=60000)
    est['earned'] = ['pay1', 'debt1', 's_early']          # lo que la versión vieja ya había anotado con ese pago (así abrir no tiene nada «nuevo» que ganar)
    ctx, pg, errs = await nueva(reloj='2026-10-02T10:00:00-06:00')
    await inyectar(pg, est)
    e = await estado(pg)
    R['key_correcta'] = e['KEY'] == KEY
    R['abrir_S'] = nombres(e['S'])
    R['ok_abrir_las_dos'] = R['abrir_S'] == ['Tarjeta', 'Todas mis deudas']
    R['abrir_ui'] = await nombres_ui(pg)
    R['ok_abrir_ui_las_dos'] = R['abrir_ui'] == ['Tarjeta', 'Todas mis deudas']
    R['abrir_total'] = await total_ui(pg)
    R['ok_abrir_total_100000'] = R['abrir_total'] == 100000
    R['abrir_logros'] = await logros(pg)
    R['ok_abrir_sin_logros_nuevos'] = R['abrir_logros'] == sorted(est['earned'])
    R['ok_abrir_sin_llegaste_a_casa'] = 'debtall' not in R['abrir_logros']
    hoy = await hoy_texto(pg)
    R['abrir_hoy'] = hoy[:200]
    R['ok_abrir_hoy_no_dice_todo_pagado'] = TODO_PAGADO not in hoy
    await pg.reload(); await esperar(pg, 800)
    R['ok_recarga_igual'] = await nombres_ui(pg) == ['Tarjeta', 'Todas mis deudas'] and await total_ui(pg) == 100000
    R['ok_recarga_sin_logros_nuevos'] = await logros(pg) == sorted(est['earned'])
    # control: una deuda propia con saldo sí hace que se quite la de la bienvenida
    await agregar_deuda(pg, 'Tarjeta B', '50000', '10000', '30', '5', 'card')
    R['control_tras_agregar'] = await nombres_ui(pg)
    R['ok_control_con_saldo_se_quita'] = R['control_tras_agregar'] == sorted([REST, 'Tarjeta', 'Tarjeta B']) and await total_ui(pg) == 100000   # 6l N: 50 000 anotados, 50 000 que faltan
    R['errores'] = errs; await ctx.close()
    return R


async def k5(nueva):
    """(k5) a «Todas mis deudas» le cambiás el TIPO en su hoja a «Compra a cuotas» (cuota × cuotas que faltan cambia el saldo): ya es tuya y
       no se quita cuando agregás otra deuda (ni al recargar)."""
    ctx, pg, errs = await nueva(); R = {}
    await bienvenida(pg, '100000', '50000', '900000')
    await ir(pg, 'debts')
    await pg.click('#view [data-action=dhist]'); await esperar(pg, 500)
    await pg.click('#sheet [data-action=edit]'); await esperar(pg, 500)
    await pg.click('#dType [data-v=cuotas]'); await esperar(pg, 200)
    await pg.fill('#dMin', '10000'); await pg.fill('#dLeft', '5'); await pg.select_option('#dDue', '5')
    await pg.click('[data-action=debt-save]'); await esperar(pg, 700)
    await cerrar_hoja(pg)
    e = await estado(pg)
    R['tras_pasarla_a_cuotas'] = [[d['name'], d['type'], d['balance'], d.get('onb')] for d in e['S']['debts']]
    R['ok_precondicion_es_cuotas_50000'] = len(e['S']['debts']) == 1 and e['S']['debts'][0]['type'] == 'cuotas' and e['S']['debts'][0]['balance'] == 50000 and e['S']['debts'][0]['name'] == 'Todas mis deudas'
    await agregar_deuda(pg, 'Tarjeta A', '30000', '3000', '36', '12', 'card')
    e = await estado(pg)
    R['tras_agregar'] = [[d['name'], d['type'], d['balance']] for d in e['S']['debts']]
    R['ui'] = await nombres_ui(pg)
    R['ok_sigue_la_de_cuotas'] = R['ui'] == ['Tarjeta A', 'Todas mis deudas']
    R['total'] = await total_ui(pg)
    R['ok_total_80000'] = R['total'] == 80000                        # 10 000 × 5 cuotas + 30 000, no solo 30 000
    await pg.reload(); await esperar(pg, 800)
    R['ok_recarga_sigue'] = await nombres_ui(pg) == ['Tarjeta A', 'Todas mis deudas'] and await total_ui(pg) == 80000
    R['errores'] = errs; await ctx.close(); return R


async def hoja_deuda(pg, did):
    """Toca la fila de la deuda en Deudas, y en su hoja «Cambiar» (clics de verdad)."""
    await ir(pg, 'debts')
    await pg.click(f'#view [data-action=dhist][data-id="{did}"]'); await esperar(pg, 500)
    await pg.click('#sheet [data-action=edit]'); await esperar(pg, 500)


async def k6(nueva):
    """(k6) a «Todas mis deudas» solo le cambiás el TIPO (Tarjeta o Préstamo) en su hoja y después anotás dos deudas de 50 000: el total es
       100 000 (la de la bienvenida se quita), no 200 000. Control: pasarla a compra a cuotas sí la hace propia (k5 lo cubre a fondo)."""
    R = {}
    for destino in ('card', 'loan'):
        ctx, pg, errs = await nueva()
        await bienvenida(pg, '100000', '50000', '900000')
        tipo0 = (await estado(pg))['S']['debts'][0]['type']
        R[f'{destino}_tipo_de_fabrica'] = tipo0
        if tipo0 == destino:     # que el cambio sea de verdad: si ya es de ese tipo, antes se pasa al otro y se guarda (eso ya es «cambiar el tipo»)
            otro = 'loan' if destino == 'card' else 'card'
            await hoja_deuda(pg, (await estado(pg))['S']['debts'][0]['id'])
            await pg.click(f'#dType [data-v={otro}]'); await pg.click('[data-action=debt-save]'); await esperar(pg, 700); await cerrar_hoja(pg)
        await hoja_deuda(pg, (await estado(pg))['S']['debts'][0]['id'])
        await pg.click(f'#dType [data-v={destino}]'); await esperar(pg, 200)
        await pg.click('[data-action=debt-save]'); await esperar(pg, 700); await cerrar_hoja(pg)
        e = await estado(pg); d = e['S']['debts'][0]
        R[f'{destino}_tras_cambiar_tipo'] = [d['name'], d['type'], d['balance']]
        R[f'ok_{destino}_precondicion'] = d['type'] == destino and d['balance'] == 100000 and len(e['S']['debts']) == 1
        await agregar_deuda(pg, 'Tarjeta A', '50000', '10000', '30', '5', 'card')
        await agregar_deuda(pg, 'Préstamo B', '50000', '10000', '20', '20', 'loan')
        R[f'{destino}_ui'] = await nombres_ui(pg)
        R[f'ok_{destino}_nombres'] = R[f'{destino}_ui'] == ['Préstamo B', 'Tarjeta A']
        R[f'{destino}_total'] = await total_ui(pg)
        R[f'ok_{destino}_total_100000'] = R[f'{destino}_total'] == 100000
        await pg.reload(); await esperar(pg, 800)
        R[f'ok_{destino}_recarga_total'] = await total_ui(pg) == 100000
        R[f'errores_{destino}'] = errs; await ctx.close()
    R['errores'] = []
    return R


async def k7(nueva):
    """(k7) la deuda de la bienvenida se quita EN EL MOMENTO (sin reabrir) cuando una deuda propia pasa de ₡0 a tener saldo:
       (A) «+ Agregar», «Guardar» vacía y después abrirla con «Cambiar» y ponerle 50 000; (B) una tarjeta pagada (0) a la que se le pone saldo;
       (C) «Deshacer» el pago que la dejó en 0."""
    R = {}
    # A
    ctx, pg, errs = await nueva()
    await bienvenida(pg, '100000', '50000', '900000')
    await guardar_vacia(pg)
    e = await estado(pg)
    R['A_tras_guardar_vacia'] = nombres(e['S'])
    nid = next((d['id'] for d in e['S']['debts'] if not d.get('onb')), None)
    R['ok_A_hay_deuda_vacia'] = nid is not None and [d['balance'] for d in e['S']['debts'] if d['id'] == nid] == [0]
    if nid:
        await hoja_deuda(pg, nid)
        await pg.fill('#dName', 'Tarjeta BAC'); await pg.fill('#dBal', '50000'); await pg.fill('#dApr', '36'); await pg.fill('#dMin', '2500')
        await pg.click('[data-action=debt-save]'); await esperar(pg, 700); await cerrar_hoja(pg)
    R['A_ui_sin_reabrir'] = await nombres_ui(pg)
    R['ok_A_se_quito_en_el_momento'] = R['A_ui_sin_reabrir'] == sorted([REST, 'Tarjeta BAC'])   # 6l N: en el momento, queda «Lo que falta anotar» con 50 000
    R['A_total'] = await total_ui(pg)
    R['ok_A_total_50000'] = R['A_total'] == 100000
    R['errores_A'] = errs; await ctx.close()
    # B
    ctx, pg, errs = await nueva()
    await inyectar(pg, estado_viejo([WELCOME(), PROPIA(id='t1', name='Tarjeta', balance=0, apr=36, min=3000, due=12)], budget=60000))
    R['B_al_abrir'] = await nombres_ui(pg)
    R['ok_B_al_abrir_las_dos'] = R['B_al_abrir'] == ['Tarjeta', 'Todas mis deudas']
    await hoja_deuda(pg, 't1')
    await pg.fill('#dBal', '30000'); await pg.click('[data-action=debt-save]'); await esperar(pg, 700); await cerrar_hoja(pg)
    R['B_ui_sin_reabrir'] = await nombres_ui(pg)
    R['ok_B_se_quito_en_el_momento'] = R['B_ui_sin_reabrir'] == sorted([REST, 'Tarjeta'])   # 6l N: 100 000 − 30 000 = 70 000 que faltan
    R['B_total'] = await total_ui(pg)
    R['ok_B_total_30000'] = R['B_total'] == 100000
    R['errores_B'] = errs; await ctx.close()
    # C
    ctx, pg, errs = await nueva()
    pago = {'id': 'p1', 'debt': 't1', 'date': HOY, 'total': 30000, 'interest': 0, 'ins': 0}
    est = estado_viejo([WELCOME(), PROPIA(id='t1', name='Tarjeta', balance=0, apr=36, min=3000, due=12)], payments=[pago], budget=60000)
    await inyectar(pg, est)
    R['C_al_abrir'] = await nombres_ui(pg)
    R['ok_C_al_abrir_las_dos'] = R['C_al_abrir'] == ['Tarjeta', 'Todas mis deudas']
    # v7.111 · spec 6cb: «Deshacer el último pago» pasó al final de la hoja «Historial de pagos» (la abre la fila de Progreso), con la misma confirmación
    await abrir_historial(pg)
    R['ok_C_hay_boton_deshacer'] = await pg.locator('#sheet.open [data-action=undo-pay]').count() > 0
    if R['ok_C_hay_boton_deshacer']:
        await pg.click('#sheet.open [data-action=undo-pay]'); await esperar(pg, 500)
        await pg.click('#confirmYes'); await esperar(pg, 900); await cerrar_hoja(pg)
    else:
        await cerrar_hoja(pg)      # sin el botón, la hoja del historial no tapa lo que sigue: el caso falla por ok_C_hay_boton_deshacer
    R['C_ui_sin_reabrir'] = await nombres_ui(pg)
    R['ok_C_se_quito_en_el_momento'] = R['C_ui_sin_reabrir'] == sorted([REST, 'Tarjeta'])   # 6l N: Deshacer le devuelve 30 000 a la tarjeta: faltan 70 000, no se cuentan 130 000
    R['C_total'] = await total_ui(pg)
    R['ok_C_total_30000'] = R['C_total'] == 100000
    R['errores_C'] = errs; await ctx.close()
    R['errores'] = []
    return R


async def banner(pg):
    await ir(pg, 'debts')
    return await pg.evaluate("(document.getElementById('wizBanner')||{}).innerText||null")


async def k8(nueva):
    """(k8) la tarjeta «Armá tu plan» de Deudas dice «Hoy tu plan usa un solo total…» solo si «Todas mis deudas» es la ÚNICA deuda con saldo;
       con una deuda propia con saldo dice «Anotá tus deudas una por una y elegí cómo pagarlas.» (ES y EN)."""
    R = {}
    UNO = {'es': 'Hoy tu plan usa un solo total.', 'en': 'Right now your plan uses one total.'}
    UNA = {'es': 'Anotá tus deudas una por una y elegí cómo pagarlas.', 'en': 'Write down your debts one by one and choose how to pay them.'}
    for lang in ('es', 'en'):
        casos = {
            'sola': [WELCOME()],
            'con_propia_en_0': [WELCOME(), PROPIA(id='t1', name='Tarjeta', balance=0, min=3000)],
            'solo_propia': [PROPIA(id='t1', name='Tarjeta')],
        }
        for clave, debts in casos.items():
            ctx, pg, errs = await nueva()
            await inyectar(pg, estado_viejo(debts, lang=lang, budget=60000))
            txt = await banner(pg)
            R[f'{lang}_{clave}'] = txt and re.sub(r'\s+', ' ', txt)
            quiere = UNO if clave in ('sola', 'con_propia_en_0') else UNA
            otro = UNA if quiere is UNO else UNO
            R[f'ok_{lang}_{clave}'] = bool(txt) and quiere[lang] in txt and otro[lang] not in txt
            R[f'errores_{lang}_{clave}'] = errs; await ctx.close()
        # de punta a punta con clics: la bienvenida sola dice «un solo total»; al anotar una deuda propia con saldo dice «una por una»
        ctx, pg, errs = await nueva()
        if lang == 'en':
            await pg.click('#langPill'); await esperar(pg, 400)
        await bienvenida(pg, '100000', '50000', '900000')
        txt = await banner(pg)
        R[f'ok_{lang}_clics_antes'] = bool(txt) and UNO[lang] in txt
        await agregar_deuda(pg, 'Tarjeta A', '50000', '10000', '30', '5', 'card')
        txt = await banner(pg)
        R[f'{lang}_clics_despues'] = txt and re.sub(r'\s+', ' ', txt)
        R[f'ok_{lang}_clics_despues'] = bool(txt) and UNA[lang] in txt and UNO[lang] not in txt
        R[f'errores_{lang}_clics'] = errs; await ctx.close()
        # la tarjeta de pagada (₡0) que recibe saldo editándola con clics: la tarjeta tiene que cambiar en el momento (sin reabrir)
        ctx, pg, errs = await nueva()
        await inyectar(pg, estado_viejo([WELCOME(), PROPIA(id='t1', name='Tarjeta', balance=0, apr=36, min=3000, due=12)], lang=lang, budget=60000))
        txt = await banner(pg)
        R[f'ok_{lang}_editar_antes'] = bool(txt) and UNO[lang] in txt
        await hoja_deuda(pg, 't1')
        await pg.fill('#dBal', '30000'); await pg.click('[data-action=debt-save]'); await esperar(pg, 700); await cerrar_hoja(pg)
        txt = await banner(pg)
        R[f'{lang}_editar_despues'] = txt and re.sub(r'\s+', ' ', txt)
        R[f'ok_{lang}_editar_despues'] = bool(txt) and UNA[lang] in txt and UNO[lang] not in txt
        R[f'errores_{lang}_editar'] = errs; await ctx.close()
    R['errores'] = []
    return R


async def k9(nueva):
    """(k9) datos que llegan (localStorage o archivo) con la de la bienvenida marcada onb:true y el nombre «todas mis deudas», « Todas mis deudas »
       o con U+200E al final, más una deuda propia con saldo: se quita la de la bienvenida (el total es el de la propia)."""
    R = {}
    nombres_raros = {'minusculas': 'todas mis deudas', 'espacios': ' Todas mis deudas ', 'u200e': 'Todas mis deudas‎'}
    for clave, nom in nombres_raros.items():
        est = estado_viejo([WELCOME(name=nom), PROPIA()], budget=60000)
        # (a) localStorage, como lo deja la versión vieja
        ctx, pg, errs = await nueva()
        await inyectar(pg, est)
        R[f'{clave}_ls_ui'] = await nombres_ui(pg)
        R[f'ok_{clave}_ls_solo_la_propia'] = R[f'{clave}_ls_ui'] == sorted([REST, 'Tarjeta BAC'])    # 6l N: el nombre raro se reconoce y queda la diferencia
        R[f'{clave}_ls_total'] = await total_ui(pg)
        R[f'ok_{clave}_ls_total_50000'] = R[f'{clave}_ls_total'] == 100000
        R[f'errores_{clave}_ls'] = errs; await ctx.close()
        # (b) archivo, Ajustes > Más > Restaurar
        ctx, pg, errs = await nueva()
        await bienvenida(pg, '100000', '50000', '900000')
        ruta = os.path.join(TMP, f'k9-{clave}.json')
        with open(ruta, 'w', encoding='utf-8') as f:
            json.dump(est, f, ensure_ascii=False, indent=2)
        await restaurar(pg, ruta)
        R[f'{clave}_archivo_ui'] = await nombres_ui(pg)
        R[f'ok_{clave}_archivo_solo_la_propia'] = R[f'{clave}_archivo_ui'] == sorted([REST, 'Tarjeta BAC'])
        R[f'{clave}_archivo_total'] = await total_ui(pg)
        R[f'ok_{clave}_archivo_total_50000'] = R[f'{clave}_archivo_total'] == 100000
        R[f'errores_{clave}_archivo'] = errs; await ctx.close()
    R['errores'] = []
    return R


async def sincronizar(pg):
    """Una vuelta del respaldo, esperando a que termine (la misma que dispara el temporizador de la app)."""
    await pg.evaluate("(async()=>{const w=()=>new Promise(r=>setTimeout(r,10));while(syncBusy)await w();await syncNow();while(syncBusy)await w()})()")
    await esperar(pg, 600)


async def respaldo_y_codigo(A):
    """A enciende el respaldo (clave de rescate confirmada) y pide el código para conectar otro teléfono; devuelve el código («XXXXX-XXXXX»).
       Espera a que cada paso termine de verdad: la primera subida (SY.ver: la bóveda ya existe) y el código (PBKDF2 de 600 000 vueltas). Antes eran
       esperas fijas de 1,5 y 2,5 s y, con la máquina cargada, el código no salía a tiempo: q39 falló así en la verificación de los arreglos de v7.55."""
    await A.evaluate("closeSheet(true);shSettings();shSync()"); await esperar(A, 400)
    await A.click('[data-action=sync-on]'); await esperar(A, 400)
    clave = await A.inner_text('#syncKey')
    await A.click('[data-action=sync-saved]'); await esperar(A, 400)
    await A.fill('#syConf', clave[-4:]); await A.click('[data-action=sync-confirm]')
    await A.wait_for_function("!!SY&&SY.ver!=null", timeout=60000); await esperar(A, 300)
    await A.evaluate("closeSheet(true);shSettings();shSync()"); await esperar(A, 400)
    await A.click('[data-action=sync-pair]')
    codigo = (await (await A.wait_for_selector('#syncCode', timeout=60000)).inner_text()).strip()
    await A.evaluate("closeSheet(true)")
    return codigo


async def unirse(B, codigo):
    """B se conecta desde la bienvenida con el código y espera a tener el plan de A (SY.ver), sin espera fija (antes 3,5 s)."""
    await B.click('.linkbtn'); await esperar(B, 400)
    await B.fill('#syIn', codigo); await B.click('[data-action=sync-join-go]')
    await B.wait_for_function("!!SY&&SY.ver!=null", timeout=60000); await esperar(B, 500)


def puerto_libre():
    import socket
    s = socket.socket(); s.bind(('127.0.0.1', 0)); p = s.getsockname()[1]; s.close(); return p


async def k3(nueva):
    """(k3) respaldo con dos teléfonos en el mismo plan (pareja). B le cambia el nombre a «Todas mis deudas» SIN internet (ya es suya);
       A agrega una deuda en Deudas y sube; al juntar, B sube y A baja: la deuda de B no se pierde en ninguno de los dos («lo borrado gana»
       no vale para una deuda que el otro teléfono hizo suya)."""
    import subprocess as sp
    R = {}
    local = os.path.join(AQUI, '..', 'servidor', 'local.mjs')
    puerto = puerto_libre(); api = f'http://127.0.0.1:{puerto}'
    srv = sp.Popen(['node', local, str(puerto)], stdout=sp.PIPE, text=True)
    ctxs = []
    try:
        linea = await asyncio.get_event_loop().run_in_executor(None, srv.stdout.readline)
        R['ok_servidor_listo'] = 'listo' in linea
        init = f"window.HC_RESPALDO=true;window.HC_API='{api}'"   # v7.62 · U1: respaldo encendido
        ctxA, A, errA = await nueva(init=init); ctxs.append(ctxA)
        await bienvenida(A, '100000', '50000', '900000')                           # A usa la app: la bienvenida con clics de verdad
        # A activa el respaldo y genera el código para conectar otro teléfono
        codigo = await respaldo_y_codigo(A)
        R['ok_codigo_de_10'] = len(codigo) == 11 and codigo[5] == '-'
        # B se conecta desde la bienvenida con el código
        ctxB, B, errB = await nueva(init=init); ctxs.append(ctxB)
        await unirse(B, codigo)
        await B.evaluate("S.tips={debts:true,money:true,progress:true};S.toured=true;save(true);closeSheet(true);render()"); await esperar(B, 500)
        for pg_ in (A, B):
            await pg_.evaluate("syncSoon=function(){}")       # preparar: el caso decide cuándo sube cada teléfono (igual que syncfix.py)
        R['conectados'] = {'A': await nombres_ui(A), 'B': await nombres_ui(B)}
        R['ok_precondicion_los_dos_tienen_la_misma_deuda'] = R['conectados']['A'] == ['Todas mis deudas'] == R['conectados']['B']
        # B sin internet: le pone su nombre a la deuda de la bienvenida
        await ctxB.set_offline(True)
        await editar_bienvenida(B, nombre='Tarjeta BAC')
        R['B_renombrada'] = nombres((await estado(B))['S'])
        R['ok_precondicion_B_renombro'] = R['B_renombrada'] == ['Tarjeta BAC']
        # A agrega una deuda propia (con la regla de K, la de la bienvenida sale) y sube primero
        await agregar_deuda(A, 'Préstamo', '50000', '5000', '20', '10', 'loan')
        R['A_tras_agregar'] = nombres((await estado(A))['S'])
        await sincronizar(A)
        # B vuelve a tener internet y se junta; después A baja lo de B; una vuelta más en cada uno para que se asienten
        await ctxB.set_offline(False); await esperar(B, 300)
        await sincronizar(B); await sincronizar(A); await sincronizar(B); await sincronizar(A)
        R['B_final_S'] = [[d['name'], d.get('onb'), d['balance']] for d in (await estado(B))['S']['debts']]
        R['A_final_S'] = [[d['name'], d.get('onb'), d['balance']] for d in (await estado(A))['S']['debts']]
        R['B_final_ui'] = await nombres_ui(B); R['A_final_ui'] = await nombres_ui(A)
        R['B_total'] = await total_ui(B); R['A_total'] = await total_ui(A)
        # 6l N: A dejó «Lo que falta anotar» en 50 000 (100 000 − 50 000 del Préstamo) y B le puso su nombre; al juntar, el nombre es de B y el saldo es el de A:
        # «Tarjeta BAC» 50 000 + «Préstamo» 50 000 = 100 000 (el total de la bienvenida, que no baja), no 150 000
        R['ok_B_no_pierde_su_deuda'] = R['B_final_ui'] == ['Préstamo', 'Tarjeta BAC']
        R['ok_B_total_150000'] = R['B_total'] == 100000 and sorted(R['B_final_S']) == sorted([['Tarjeta BAC', False, 50000], ['Préstamo', False, 50000]])
        R['ok_A_recibe_la_deuda_de_B'] = R['A_final_ui'] == ['Préstamo', 'Tarjeta BAC']
        R['ok_A_total_150000'] = R['A_total'] == 100000
        # las líneas «Failed to load resource» de la bóveda (el 404 del primer contacto, antes de que exista el respaldo) las escribe el navegador, no la app:
        # synctest.py y syncfix.py las dejan pasar igual; cualquier otro error de consola o de página sí cuenta
        R['errores'] = [e for e in errA + errB if not ('Failed to load resource' in e and (api in e or 'ERR_INTERNET_DISCONNECTED' in e))]
    finally:
        for c in ctxs:
            try: await c.close()
            except Exception: pass
        srv.terminate()
    return R


CASOS = {'c1': c1, 'c1en': c1en, 'c2': c2, 'c2b': c2b, 'c3': c3, 'c4': c4, 'c5': c5, 'c5b': c5b, 'c6': c6, 'c7': c7, 'c8': c8, 'c9': c9, 'c10': c10, 'c11': c11, 'k1': k1, 'k2': k2, 'k3': k3, 'k4': k4, 'k5': k5, 'k6': k6, 'k7': k7, 'k8': k8, 'k9': k9}


async def main():
    resumen = {}; fallos = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)

        async def nueva(W=390, reloj=None, init=None, **kw):
            ctx = await b.new_context(viewport={'width': W, 'height': 844}, locale='es-CR', service_workers='block', **kw)
            ctx.set_default_timeout(10000)
            if init: await ctx.add_init_script(init)          # k3: dirección de la bóveda de prueba (window.HC_API), como synctest.py
            pg = await ctx.new_page(); errs = []; vigilar(pg, errs)
            if reloj: await pg.clock.install(time=reloj)       # k4: reloj fijo (corre solo desde esa hora)
            await pg.goto(APP); await esperar(pg, 600)
            return ctx, pg, errs
        for nombre, fn in CASOS.items():
            if SOLO and SOLO != nombre:
                continue
            try:
                R = await fn(nueva)
            except Exception as ex:
                R = {'excepcion': (type(ex).__name__ + ': ' + str(ex))[:1800]}
            malos = [k for k, v in R.items() if k.startswith('ok_') and not v]
            if 'excepcion' in R: malos.append('excepcion')
            errs = [x for k, v in R.items() if k.startswith('errores') for x in v]
            if errs: malos.append('errores de consola')
            R['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos)
            print(json.dumps({'caso': nombre, **R}, ensure_ascii=False)); sys.stdout.flush()
            resumen[nombre] = R['_resultado']
            if malos: fallos.append((nombre, malos))
        await b.close()
    print('\nRESUMEN (' + FUENTE + ')')
    for k, v in resumen.items():
        print(f'  {k:6s} {v}')
    assert not fallos, 'fallan: ' + json.dumps(fallos, ensure_ascii=False)
    print('TODO PASA')


asyncio.run(main())
