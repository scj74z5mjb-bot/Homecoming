"""onb_k2a · v7.114 · spec 6l K-2 a, «Cambia en la v7.114» (Wil, 11 nov): pagarle a «Faltan de anotar» no le baja el pago al mes.

La regla, copiada del spec (no de la app):
  L    = o0 − p0        p0: lo que le habías pagado cuando se anotó la primera deuda tuya (se guarda en la deuda junto con o0 y m0;
                        en datos de antes sin p0, lo pagado con pre:1, 6l S)
  pago = min(saldo, redondeo(m0 × (L − anotado − pagado a quitadas) ÷ L))        o0: el total de la bienvenida; m0: su pago de la bienvenida
  redondeo: a colones enteros en ₡, a centavos en $.
  Tres detalles (Revisión, 12 nov, f8): (1) el tope min(saldo, …) usa el saldo con que empezó el mes (saldo + lo pagado a ella este mes);
  (2) en datos de antes que traen o0 sin p0, p0 se fija UNA vez con lo pagado con pre:1; (3) si lo pagado a ella baja de p0 (Deshacer), p0 baja con él.
La falla que arregla (adversario de la v7.114): bienvenida ₡850,000 y ₡60,000; se anotan Visa ₡300,000 y Carro ₡500,000 con ₡20,000 de más.
«Faltan de anotar» pide ₡3,529. Al pagarle, su pago bajaba a ₡3,350 y la diferencia pasaba a Visa ese mismo mes (₡35,000 → ₡35,179): las
filas sumaban ₡78,708 con un pago del mes de ₡78,529.

Casos (SOLO=a_colones corre uno; SOLO=a_colones,b_dolares varios):
  a_colones  · TOQUES REALES de punta a punta: bienvenida, Armá tu plan (Visa el 20, Carro el 25), y el 15 «Ya pagué» de «Faltan de anotar» desde Hoy.
               Antes y después del pago: su pago ₡3,529 (lo guardado y la fila de Deudas), la fila de Visa ₡35,000 y la de Carro ₡40,000;
               Σ filas de «Cuánto va a cada deuda este mes» (Deudas) = ₡78,529; «Tus deudas» de Tu plata (Pagado + Por pagar) = ₡78,529;
               la hoja «Pagos de este mes» (Por pagar + Pagaste) = ₡78,529. El 1 dic: las mismas tres filas y la misma suma.
               FALLA con la v7.114 de antes (3,350 / 35,179 / 78,708).
  a_dolares  · lo mismo en dólares: el estado como lo deja Armá tu plan se pone a mano (bienvenida $1,700 y $120; Visa $600, Carro $1,000, $40 de más;
               pago $7.06) y el pago se anota con toques. Su pago no cambia, ninguna fila de otra deuda cambia y las filas suman lo mismo antes y
               después (la pantalla sube cada fila al dólar entero: su fila dice $8 y eso es lo que se paga). FALLA con la v7.114 de antes ($7.06 → $6.64).
  b_colones  · pagar ANTES de armar el plan, con toques reales: bienvenida, el 15 oct «Ya pagué» de «Todas mis deudas» (₡60,000), el 11 nov Armá tu
               plan con ₡800,000. El pago queda guardado con pre:1 por el camino de la app y es el p0; faltan ₡4,167 y su pago es el de antes:
               60,000 × 4,167 ÷ 804,167 = ₡311. Pasa con la v7.114 de antes (no debe cambiar); FALLA si p0 no se guarda o no se mira (₡3,529).
  b_dolares  · lo mismo en dólares con el estado a mano: la deuda de la bienvenida ($1,700, $120) con un pago pre:1 de $120 ($28.33 de interés)
               y dos deudas tuyas por $1,600; al abrir la app (ahí se anota p0 = $91.67) faltan $8.33 y su pago es 120 × 8.33 ÷ 1,608.33 = $0.62.
  c_sin_armar · SIN armar el plan, con toques reales: bienvenida, «+ Agregar una deuda» dos veces en Deudas (Visa y Carro) y el 15 «Ya pagué» de
               «Faltan de anotar» desde Hoy. Ese pago queda con pre:1 (la app todavía pide armar el plan), pero es de DESPUÉS de anotar la primera
               deuda tuya: su pago sigue en ₡3,529, las filas de Visa y Carro no cambian y las filas suman el pago del mes, antes y después.
               FALLA con la v7.114 de antes y con 98e321b6 (la regla con pre:1): ₡3,529 → ₡3,350 y las filas suman ₡179 de más.
  d_datos_viejos · estados a mano, «Faltan de anotar» con o0 y m0 ya guardados (₡850,000 y ₡60,000), Visa ₡300,000 y Carro ₡450,000 anotadas, y tres
               pagos a ella: uno con pre:1 (₡30,000 a capital) y dos sin pre (₡10,000 a capital cada uno). Faltan ₡50,000.
               sin_p0 · datos de antes: L = 850,000 − 30,000 (lo de pre:1) → 60,000 × 70,000 ÷ 820,000 = ₡5,122. Falla con la v7.114 de antes (₡3,750).
               con_p0 · los mismos pagos pero ninguno con pre y p0 = 30,000 guardado: también ₡5,122. Falla con 98e321b6 (₡7,059) y con la de antes.
               Después, en con_p0, «Ya pagué» de su fila con toques: su pago no cambia.

  e_cola     · «la cola» (detalle 1), estado a mano y el pago con toques: a «Faltan de anotar» le quedan ₡5,000 (menos de dos pagos de ₡3,529).
               (v7.116, spec 6bu.8: después del pago su fila de Deudas dice lo que se cobra, ₡1,554 + interés del mes = ₡1,580, y no ₡3,529;
               su pago guardado sigue en ₡3,529. Con la v7.115 la fila dice ₡3,529 y falla)
               Al pagarle su fila le quedan ₡1,554, pero su pago del mes sigue en ₡3,529 (tope: los ₡5,000 con que empezó el mes), Visa sigue en
               ₡35,000 y las filas suman ₡78,529. FALLA con 5cb675c4 (su pago ₡1,554, Visa ₡36,975, filas ₡80,504).
  f_deshacer · detalle 3, toques reales: como b_colones (pagar ₡60,000 antes, Armá tu plan con ₡800,000: ₡4,167 y ₡311) y después Progreso ›
               «Historial de pagos» › «Deshacer el último pago» › «Sí». Queda como si no lo hubieras pagado: faltan ₡50,000 y pide ₡3,529.
               FALLA con 5cb675c4 (p0 se queda en ₡45,833 y pide ₡311).
  g_o0_sin_p0 · detalle 2, estado a mano SIN plan armado: o0 y m0 guardados, sin p0, un pago con pre:1 (₡30,000 a capital), ₡750,000 anotados:
               faltan ₡70,000 y pide ₡5,122. «Ya pagué» de su fila con toques (ese pago también queda con pre:1): su pago sigue en ₡5,122 y la fila
               de Visa no cambia. FALLA con 5cb675c4 (el pago nuevo entra en la cuenta de pre:1 y su pago baja).

Los números esperados salen de la cuenta de arriba, hecha aquí; de la app solo se lee lo que guardó y lo que dice la pantalla.
Reloj fijo (Costa Rica, 10:00). 390 × 844, español. No comprobado: iPhone/Safari (solo Chromium), inglés.
Usa assert; imprime un JSON por caso. App: primer argumento (carpeta o index.html) o APP=. Chromium: CHROME=.
"""
import asyncio, functools, json, math, os, random, re, sys, threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright
V8_ENTRAR = "(async()=>{const q=s=>document.querySelector(s),s=q('#view>section.th');if(!s){q('[data-action=onb-finish]').click();return}const g=s.querySelector('[data-action=th-sig]'),f=c=>new Promise(r=>{const k=()=>c()?r():requestAnimationFrame(k);k()});g.click();g.click();await f(()=>__v8Th().prog>=1);s.querySelector('[data-action=onb-finish]').click();await f(()=>!__v8Th().saliendo&&!q('#view>section.onb-reveal'))})()"  # v8 · spec 6v8.1 fila 29: «Tus horas» en dos páginas; «Siguiente» dos veces (deja la cifra y pasa), «Entrar» y la salida hasta Hoy; sin la v8, el clic de antes

AQUI = os.path.dirname(os.path.abspath(__file__))
_arg = sys.argv[1] if len(sys.argv) > 1 else os.environ.get('APP')
APP = os.path.abspath(_arg or os.path.join(AQUI, '..', '..', 'app'))
if APP.endswith('.html'): APP = os.path.dirname(APP)
_CH = '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
CHROME = os.environ.get('CHROME') or (_CH if os.path.exists(_CH) else None)
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
KEY = 'homecoming.v7.proto'
FALTAN = 'Faltan de anotar'
LISTA = 'Cuánto va a cada deuda este mes'


# ------------------------------------------------------------------ la regla, desde el spec
def cents(x): return math.floor(x * 100 + .5 + 1e-9) / 100
def redondeo(x, cur): return math.floor(x + .5 + 1e-9) if cur == '₡' else cents(x)
def capital(p): return max(0, p['total'] - p.get('interest', 0) - p.get('ins', 0))


def pago_k2a(o0, m0, anotado, pagos_a_ella, cur, quitadas=0, p0=None, este_mes=0):
    """(saldo, pago) de «Faltan de anotar» según K-2 a (v7.114). p0: lo que le habías pagado al anotar la primera deuda tuya; None = datos de antes
    (lo pagado con pre:1). este_mes: el capital de lo pagado a ella este mes (el tope es el saldo con que empezó el mes)."""
    pagado = sum(capital(p) for p in pagos_a_ella)
    saldo = cents(o0 - pagado - anotado - quitadas)
    p0 = min(p0 if p0 is not None else sum(capital(p) for p in pagos_a_ella if p.get('pre')), pagado)      # detalle 3: p0 nunca es más que lo pagado
    L = o0 - p0
    return saldo, min(cents(saldo + este_mes), redondeo(m0 * max(0, L - anotado - quitadas) / L, cur))


# ------------------------------------------------------------------ ayudas para llegar y leer
class H(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


def servir(carpeta):
    for _ in range(50):
        try:
            srv = ThreadingHTTPServer(('127.0.0.1', random.randint(20000, 60000)), functools.partial(H, directory=carpeta)); break
        except OSError: continue
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f'http://127.0.0.1:{srv.server_address[1]}'


def reloj(iso): return f'{iso}T10:00:00-06:00'
def num(s): return float(s.replace(',', ''))
PLATA = re.compile(r'[₡$]\s?([\d,]+(?:\.\d+)?)')
TEXTO = "()=>{const n=s=>String(s==null?'':s).replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim();const sh=document.getElementById('sheet');return n((sh&&sh.classList.contains('open')?sh:document.getElementById('view')).innerText)}"
GUARDADO = "(k)=>JSON.parse(localStorage.getItem(k))"


async def abrir(b, base, iso, est=None):
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, locale='es-CR', timezone_id='America/Costa_Rica', service_workers='block', reduced_motion='reduce', has_touch=True)
    pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)[:200]))
    pg.on('console', lambda m: errs.append('console: ' + m.text[:200]) if m.type == 'error' and 'favicon' not in m.location.get('url', '') and '/api/sync' not in m.location.get('url', '') else None)
    await pg.clock.install(time=reloj(iso))
    await pg.goto(base + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();if(v)localStorage.setItem(k,v)}", [KEY, json.dumps(est) if est is not None else None])
    await pg.goto(base + '/index.html'); await pg.wait_for_timeout(1000)
    return ctx, pg, errs


async def mover(pg, iso):
    await pg.clock.set_fixed_time(reloj(iso)); await pg.reload(); await pg.wait_for_timeout(1000); await sin_recorrido(pg)


async def sin_recorrido(pg):
    for _ in range(8):
        b = pg.locator('#tour [data-action=tour-next]:visible')
        if not await b.count(): break
        await b.first.click(); await pg.wait_for_timeout(450)


async def toque(pg, accion, ms=650, nth=0):
    donde = await pg.evaluate("()=>{const sh=document.getElementById('sheet');return sh&&sh.classList.contains('open')?'#sheet ':''}")
    await pg.locator(f'{donde}[data-action="{accion}"]:visible').nth(nth).click(timeout=8000); await pg.wait_for_timeout(ms)


async def pestana(pg, t):
    await sin_recorrido(pg); await pg.locator(f'.tabs [data-tab="{t}"]').click(); await pg.wait_for_timeout(900); await sin_recorrido(pg)
    return await pg.evaluate(TEXTO)


async def bienvenida(pg, debo='850000', pago='60000', salario='700000', dia='15'):
    await toque(pg, 'onb-next'); await pg.fill('#onbName', 'Ana'); await toque(pg, 'onb-next')
    await pg.fill('#onbIn', debo); await toque(pg, 'onb-next')
    await pg.fill('#onbIn', pago); await toque(pg, 'onb-next')
    await pg.fill('#onbIn', salario); await pg.select_option('#onbDay', dia); await toque(pg, 'onb-next')
    await toque(pg, 'onb-hw', nth=1); await toque(pg, 'onb-next'); await pg.evaluate(V8_ENTRAR); await pg.wait_for_timeout(1500); await sin_recorrido(pg)


async def armar_plan(pg, de_mas='20000'):
    """Armá tu plan con toques: Visa (tarjeta, ₡300,000, 36 %, ₡15,000, el 20) y Carro (préstamo, ₡500,000, 18 %, ₡40,000, el 25)."""
    await toque(pg, 'wiz-open', ms=900); await toque(pg, 'wiz-next')
    for nombre, saldo, tasa, mn, dia, tipo, ultimo in (('Visa', '300000', '36', '15000', '20', 0, False), ('Carro', '500000', '18', '40000', '25', 1, True)):
        await toque(pg, 'wiz-type', ms=300, nth=tipo)
        await pg.fill('#wName', nombre); await pg.fill('#wBal', saldo); await pg.fill('#wApr', tasa); await pg.fill('#wMin', mn); await pg.select_option('#wDue', dia)
        await toque(pg, 'wiz-next' if ultimo else 'wiz-add', ms=700)
    await pg.fill('#wBudget', de_mas); await toque(pg, 'wiz-next'); await pg.fill('#wFund', '0'); await toque(pg, 'wiz-next')
    await toque(pg, 'wiz-choose', ms=900); await toque(pg, 'wiz-finish', ms=1500); await sin_recorrido(pg)


def filas_deudas(txt):
    """Lo que va a cada deuda este mes, en Deudas: {nombre: monto}.
    v8 · spec 6v8.1 fila 31 («El camino a casa»): la lista «Cuánto va a cada deuda este mes» se volvió el camino; cada parada dice
    «{nombre} Este mes {monto}». Si una parada falta, su nombre no está y las comparaciones de abajo fallan."""
    out = {}
    for n in (FALTAN, 'Visa', 'Carro'):
        m = re.search(re.escape(n) + r' Este mes [₡$]\s?([\d,]+(?:\.\d+)?)', txt)
        if m: out[n] = num(m.group(1))
    return out or None


def tus_deudas_tu_plata(txt):
    """Tu plata › «Tu mes» › «Tus deudas»: la suma de sus renglones (Pagado ✓ y Por pagar)."""
    i = txt.find('Tus deudas'); j = txt.find('Ahorro de emergencia', i)
    if i < 0 or j < 0: return None
    return round(sum(num(x) for x in PLATA.findall(txt[i:j])), 2)


async def hoja_del_mes(pg):
    """Hoy › «Ver los N pagos del mes»: Por pagar + Pagaste."""
    await pestana(pg, 'today'); await toque(pg, 'month', ms=900); t = await pg.evaluate(TEXTO)
    a = re.search(r'Por pagar [₡$]\s?([\d,.]+)', t); b = re.search(r'Pagaste [₡$]\s?([\d,.]+)', t)
    await pg.go_back(); await pg.wait_for_timeout(700)
    return round(num(a.group(1)) + num(b.group(1)), 2) if a and b else None


async def su_pago_en_pantalla(pg, o):
    """v8 (fila 31): Deudas › la parada de «Faltan de anotar» › su hoja: el match de «Pago al mes {monto}», o None."""
    if not o: return None
    await pg.locator(f'#view [data-action=dhist][data-id="{o["id"]}"]:visible').first.click(timeout=8000); await pg.wait_for_timeout(700)
    m = re.search(r'Pago al mes [₡$]\s?([\d,]+(?:\.\d+)?)', await pg.evaluate(TEXTO))
    await pg.go_back(); await pg.wait_for_timeout(700)
    return m


async def leer(pg):
    S = await pg.evaluate(GUARDADO, KEY)
    o = next((d for d in S['debts'] if d.get('onb')), None)
    td = await pestana(pg, 'debts')
    # v8 · spec 6v8.1 fila 31: la fila «Faltan de anotar ₡X al mes» de «Tus deudas» ya no está en Deudas (el camino muestra lo de este mes).
    # Su pago al mes se lee donde la v8 lo muestra: su hoja («Sus datos» › «Pago al mes»), abierta con un toque en su parada.
    m = await su_pago_en_pantalla(pg, o)
    return {'guardado': [o['balance'], o['min']] if o else None, 'fila_tus_deudas': num(m.group(1)) if m else None, 'filas': filas_deudas(td),
            'tu_plata': tus_deudas_tu_plata(await pestana(pg, 'savings')), 'hoja_mes': await hoja_del_mes(pg), 'pago_del_mes': S['budget'],
            'pagos': [[p['debt'] == (o or {}).get('id'), p['total'], p.get('interest', 0), p.get('pre', 0)] for p in S['payments']]}


async def ya_pague_faltan(pg):
    """Hoy › «Ya pagué» (la que toca es «Faltan de anotar», el 15) › «Guardar», con toques. Devuelve el título de la hoja."""
    await pestana(pg, 'today'); await toque(pg, 'pay', ms=800); t = await pg.evaluate(TEXTO)
    await toque(pg, 'pay-confirm', ms=4500)
    return t[:40]


def revisar_a(R, antes, despues, dic, pago, filas, total, tol, fila_despues=None):
    """Lo mismo para ₡ y $: su pago no cambia, las filas de las otras no cambian, y todo suma el pago del mes.
    fila_despues (v7.116, spec 6bu.8): lo que dice su fila de Deudas después del pago, si no es su pago (la cola: dueMin, lo que se cobra)."""
    igual = lambda a, b: a is not None and b is not None and abs(a - b) <= tol
    R['ok_antes_su_pago'] = igual(antes['guardado'][1], pago) and igual(antes['fila_tus_deudas'], pago)
    R['ok_despues_su_pago_no_cambia'] = igual(despues['guardado'][1], pago) and igual(despues['fila_tus_deudas'], pago if fila_despues is None else fila_despues)
    R['ok_despues_bajo_su_saldo'] = despues['guardado'][0] < antes['guardado'][0] - tol     # control: el pago sí se anotó
    R['ok_antes_filas'] = antes['filas'] is not None and all(igual(antes['filas'].get(k), v) for k, v in filas.items())
    R['ok_despues_filas_iguales'] = despues['filas'] is not None and all(igual(despues['filas'].get(k), v) for k, v in filas.items())
    for cuando, V in (('antes', antes), ('despues', despues)):
        R[f'ok_{cuando}_deudas_suma_pago_del_mes'] = V['filas'] is not None and igual(sum(V['filas'].values()), total)
        R[f'ok_{cuando}_tu_plata_suma_pago_del_mes'] = igual(V['tu_plata'], total)
        R[f'ok_{cuando}_hoja_mes_suma_pago_del_mes'] = igual(V['hoja_mes'], total)
        R[f'ok_{cuando}_pago_del_mes_guardado'] = igual(V['pago_del_mes'], total)
    if dic is not None:
        R['ok_1dic_su_pago'] = igual(dic['guardado'][1], pago) and igual(dic['fila_tus_deudas'], pago)
        R['ok_1dic_filas_iguales'] = dic['filas'] is not None and all(igual(dic['filas'].get(k), v) for k, v in filas.items())
        R['ok_1dic_deudas_suma_pago_del_mes'] = dic['filas'] is not None and igual(sum(dic['filas'].values()), total)


# ------------------------------------------------------------------ estados a mano (dólares)
def estado(debts, payments=(), **k):
    e = {'lang': 'es', 'theme': 'light', 'cur': '$', 'onboarded': True, 'name': 'Ana', 'nameAsked': True, 'salary': 2000, 'hours': 173, 'essentials': 0, 'payday': 15, 'diaOk': True,
         'budget': 0, 'method': 'snowball', 'planDone': True, 'debts': list(debts), 'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'aguinaldo': 0, 'payments': list(payments),
         'toured': True, 'tips': {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}}
    e.update(k); return e


def tuya(i, nombre, tipo, saldo, tasa, mn, dia):
    return {'id': i, 'onb': False, 'name': nombre, 'type': tipo, 'balance': saldo, 'apr': tasa, 'aprUnknown': False, 'min': mn, 'due': dia, 'ins': 0, 'b0': saldo}


# ------------------------------------------------------------------ casos
async def a_colones(b, base):
    R = {}; O0, M0, ANOT, MAS = 850000, 60000, 800000, 20000
    _, PAGO = pago_k2a(O0, M0, ANOT, [], '₡'); TOTAL = PAGO + 15000 + 40000 + MAS
    R['esperado'] = {'su_pago': PAGO, 'pago_del_mes': TOTAL}; assert (PAGO, TOTAL) == (3529, 78529)
    FILAS = {FALTAN: PAGO, 'Visa': 15000 + MAS, 'Carro': 40000}
    ctx, pg, errs = await abrir(b, base, '2026-11-11')
    await bienvenida(pg); await armar_plan(pg, str(MAS)); await mover(pg, '2026-11-15')
    R['antes'] = antes = await leer(pg)
    R['hoja'] = await ya_pague_faltan(pg); R['ok_la_hoja_es_de_faltan'] = FALTAN in R['hoja']
    R['despues'] = despues = await leer(pg)
    R['ok_pago_sin_pre'] = despues['pagos'] == [[True, PAGO, despues['pagos'][0][2], 0]] if despues['pagos'] else False   # después de armar el plan no lleva pre
    await mover(pg, '2026-12-01'); R['dic'] = dic = await leer(pg)
    revisar_a(R, antes, despues, dic, PAGO, FILAS, TOTAL, .5)
    R['errores'] = errs; R['ok_consola'] = not errs; await ctx.close(); return R


async def a_dolares(b, base):
    R = {}; O0, M0, MAS = 1700, 120, 40
    saldo, PAGO = pago_k2a(O0, M0, 1600, [], '$'); TOTAL = cents(PAGO + 30 + 80 + MAS)
    R['esperado'] = {'su_saldo': saldo, 'su_pago': PAGO, 'pago_del_mes': TOTAL}; assert (saldo, PAGO, TOTAL) == (100, 7.06, 157.06)
    est = estado([{'id': 'onb1', 'name': FALTAN, 'type': 'loan', 'onb': True, 'balance': saldo, 'apr': 20, 'aprAssumed': True, 'min': PAGO, 'due': 15, 'ins': 0, 'o0': O0, 'm0': M0},
                  tuya('v', 'Visa', 'card', 600, 36, 30, 20), tuya('c', 'Carro', 'loan', 1000, 18, 80, 25)], budget=TOTAL)
    ctx, pg, errs = await abrir(b, base, '2026-11-15', est)
    R['antes'] = antes = await leer(pg)
    R['hoja'] = await ya_pague_faltan(pg); R['ok_la_hoja_es_de_faltan'] = FALTAN in R['hoja']
    R['despues'] = despues = await leer(pg)
    # en dólares las filas se comparan con las de ANTES del pago (cómo redondea cada fila es otra regla, 6bh.3): ninguna cambia y suman lo mismo
    # y la pantalla sube cada fila al dólar entero (su fila dice $8 con un pago guardado de $7.06), así que su pago se revisa en lo guardado al centavo
    filas = dict(antes['filas'] or {})
    revisar_a(R, antes, despues, None, PAGO, filas, TOTAL, .011)
    R['ok_antes_su_pago'] = abs(antes['guardado'][1] - PAGO) <= .006
    R['ok_despues_su_pago_no_cambia'] = abs(despues['guardado'][1] - PAGO) <= .006
    R['ok_despues_su_fila_dice_lo_mismo'] = antes['fila_tus_deudas'] is not None and antes['fila_tus_deudas'] == despues['fila_tus_deudas']
    for k in [k for k in R if k.startswith('ok_') and '_suma_' in k and ('deudas' in k or 'tu_plata' in k or 'hoja_mes' in k)]: del R[k]   # las pantallas redondean cada fila; abajo va la suma contra la de antes
    R['ok_deudas_suma_igual_que_antes'] = despues['filas'] is not None and abs(sum(despues['filas'].values()) - sum(filas.values())) <= .011
    R['ok_tu_plata_suma_igual_que_antes'] = None not in (antes['tu_plata'], despues['tu_plata']) and abs(despues['tu_plata'] - antes['tu_plata']) <= .011
    R['ok_hoja_mes_suma_igual_que_antes'] = None not in (antes['hoja_mes'], despues['hoja_mes']) and abs(despues['hoja_mes'] - antes['hoja_mes']) <= .011
    R['errores'] = errs; R['ok_consola'] = not errs; await ctx.close(); return R


async def b_colones(b, base):
    R = {}; O0, M0, ANOT = 850000, 60000, 800000
    ctx, pg, errs = await abrir(b, base, '2026-10-15')
    await bienvenida(pg)
    await pestana(pg, 'today'); await toque(pg, 'pay', ms=800); R['hoja'] = (await pg.evaluate(TEXTO))[:40]; await toque(pg, 'pay-confirm', ms=4500)
    S = await pg.evaluate(GUARDADO, KEY); R['pagos_guardados'] = [[p['total'], p.get('interest', 0), p.get('pre', 0)] for p in S['payments']]
    R['ok_un_pago_de_60000_con_pre_1'] = len(S['payments']) == 1 and S['payments'][0]['total'] == M0 and S['payments'][0].get('pre') == 1
    await mover(pg, '2026-11-11'); await armar_plan(pg, '0')
    saldo, PAGO = pago_k2a(O0, M0, ANOT, S['payments'], '₡', p0=sum(capital(p) for p in S['payments']))   # p0: lo pagado (con lo que la app guardó de ese pago) cuando se anota la primera deuda tuya
    R['esperado'] = {'su_saldo': saldo, 'su_pago': PAGO}; R['ok_esperado_es_el_del_spec_4167_y_311'] = (saldo, PAGO) == (4167, 311)
    S = await pg.evaluate(GUARDADO, KEY); o = next((d for d in S['debts'] if d.get('onb')), None)
    R['guardado'] = [o['balance'], o['min']] if o else None
    R['ok_faltan_4167_pago_311'] = bool(o) and abs(o['balance'] - saldo) < .5 and abs(o['min'] - PAGO) < .5
    await pestana(pg, 'debts'); m = await su_pago_en_pantalla(pg, o); R['fila_tus_deudas'] = m.group(1) if m else None   # v8 fila 31: en su hoja, «Pago al mes»
    R['ok_la_fila_dice_311'] = bool(m) and num(m.group(1)) == PAGO
    R['errores'] = errs; R['ok_consola'] = not errs; await ctx.close(); return R


async def b_dolares(b, base):
    R = {}; O0, M0 = 1700, 120
    antes = [{'id': 'p1', 'debt': 'onb1', 'date': '2026-10-15', 'total': 120, 'interest': 28.33, 'ins': 0, 'pre': 1}]
    saldo, PAGO = pago_k2a(O0, M0, 1600, antes, '$', p0=sum(capital(p) for p in antes)); R['esperado'] = {'su_saldo': saldo, 'su_pago': PAGO}; assert (saldo, PAGO) == (8.33, .62)
    est = estado([{'id': 'onb1', 'name': 'Todas mis deudas', 'type': 'loan', 'onb': True, 'balance': cents(O0 - 91.67), 'apr': 20, 'aprAssumed': True, 'min': M0, 'due': 15, 'ins': 0},
                  tuya('v', 'Visa', 'card', 600, 36, 30, 20), tuya('c', 'Carro', 'loan', 1000, 18, 80, 25)], antes, budget=230)
    ctx, pg, errs = await abrir(b, base, '2026-11-11', est)
    S = await pg.evaluate(GUARDADO, KEY); o = next((d for d in S['debts'] if d.get('onb')), None)
    R['guardado'] = [o['name'], o['balance'], o['min'], o.get('o0'), o.get('m0')] if o else None
    R['ok_faltan_8_33_pago_0_62'] = bool(o) and abs(o['balance'] - saldo) < .006 and abs(o['min'] - PAGO) < .006
    R['errores'] = errs; R['ok_consola'] = not errs; await ctx.close(); return R


async def c_sin_armar(b, base):
    R = {}; O0, M0, ANOT = 850000, 60000, 800000
    _, PAGO = pago_k2a(O0, M0, ANOT, [], '₡', p0=0); R['esperado'] = {'su_pago': PAGO}; assert PAGO == 3529
    ctx, pg, errs = await abrir(b, base, '2026-11-11'); await bienvenida(pg)
    for nombre, saldo, tasa, mn, dia, tipo in (('Visa', '300000', '36', '15000', '20', 'card'), ('Carro', '500000', '18', '40000', '25', 'loan')):
        await pestana(pg, 'debts'); await pg.locator('#view [data-action="edit"]:visible').last.click(); await pg.wait_for_timeout(800)     # «+ Agregar una deuda»
        await pg.locator(f'#dType [data-v={tipo}]').click(); await pg.fill('#dName', nombre); await pg.fill('#dBal', saldo); await pg.fill('#dApr', tasa); await pg.fill('#dMin', mn); await pg.select_option('#dDue', dia)
        await toque(pg, 'debt-save', ms=1000)
    await mover(pg, '2026-11-15')
    S = await pg.evaluate(GUARDADO, KEY); R['ok_plan_sin_armar'] = S.get('planDone') is not True
    R['antes'] = antes = await leer(pg)
    R['hoja'] = await ya_pague_faltan(pg); R['ok_la_hoja_es_de_faltan'] = FALTAN in R['hoja']
    R['despues'] = despues = await leer(pg)
    R['ok_el_pago_quedo_con_pre_1'] = len(despues['pagos']) == 1 and despues['pagos'][0][0] is True and despues['pagos'][0][3] == 1   # control: es el camino que fallaba
    # el pago del mes sin armar el plan lo pone la app (6l S); aquí solo importa que nada se mueva: se compara con lo de antes del pago
    filas = dict(antes['filas'] or {}); TOTAL = antes['pago_del_mes']
    R['ok_antes_fila_de_faltan'] = filas.get(FALTAN) == PAGO and set(filas) == {FALTAN, 'Visa', 'Carro'}
    revisar_a(R, antes, despues, None, PAGO, filas, TOTAL, .5)
    R['errores'] = errs; R['ok_consola'] = not errs; await ctx.close(); return R


async def d_datos_viejos(b, base):
    R = {}; O0, M0 = 850000, 60000
    def armar(con_p0):
        ps = [{'id': 'p1', 'debt': 'onb1', 'date': '2026-08-15', 'total': 40000, 'interest': 10000, 'ins': 0, **({} if con_p0 else {'pre': 1})},
              {'id': 'p2', 'debt': 'onb1', 'date': '2026-09-15', 'total': 12000, 'interest': 2000, 'ins': 0}, {'id': 'p3', 'debt': 'onb1', 'date': '2026-10-15', 'total': 12000, 'interest': 2000, 'ins': 0}]
        o = {'id': 'onb1', 'name': FALTAN, 'type': 'loan', 'onb': True, 'balance': 50000, 'apr': 20, 'aprAssumed': True, 'min': 3750, 'due': 15, 'ins': 0, 'o0': O0, 'm0': M0, **({'p0': 30000} if con_p0 else {})}
        return estado([o, tuya('v', 'Visa', 'card', 300000, 36, 15000, 20), tuya('c', 'Carro', 'loan', 450000, 18, 40000, 25)], ps, cur='₡', salary=700000, budget=80000), ps
    for nombre, con_p0 in (('sin_p0', False), ('con_p0', True)):
        est, ps = armar(con_p0); saldo, PAGO = pago_k2a(O0, M0, 750000, ps, '₡', p0=30000 if con_p0 else None); assert (saldo, PAGO) == (50000, 5122)
        ctx, pg, errs = await abrir(b, base, '2026-11-15', est)
        S = await pg.evaluate(GUARDADO, KEY) or est; o = next((d for d in S['debts'] if d.get('onb')), None)
        V = await leer(pg); R[nombre] = {'esperado': [saldo, PAGO], 'guardado': V['guardado'], 'fila_tus_deudas': V['fila_tus_deudas']}
        R[f'ok_{nombre}_faltan_50000_pago_5122'] = V['guardado'] is not None and abs(V['guardado'][0] - saldo) < .5 and abs(V['guardado'][1] - PAGO) < .5 and V['fila_tus_deudas'] == PAGO
        if con_p0:
            R['con_p0']['hoja'] = await ya_pague_faltan(pg); D = await leer(pg); R['con_p0']['despues'] = D['guardado']
            R['ok_con_p0_tras_pagarle_su_pago_no_cambia'] = D['guardado'] is not None and D['guardado'][0] < saldo - .5 and abs(D['guardado'][1] - PAGO) < .5 and D['fila_tus_deudas'] == PAGO
        R[f'errores_{nombre}'] = errs; R[f'ok_consola_{nombre}'] = not errs; await ctx.close()
    return R


async def deshacer(pg):
    """Progreso › «Historial de pagos» › «Deshacer el último pago» › «Sí», con toques."""
    await pestana(pg, 'progress'); await toque(pg, 'pays', ms=900); await toque(pg, 'undo-pay', ms=600)
    await pg.locator('#confirmYes:visible').click(timeout=8000); await pg.wait_for_timeout(1200)


async def e_cola(b, base):
    R = {}; O0, M0, MAS = 850000, 60000, 20000
    antes_ps = [{'id': 'p1', 'debt': 'onb1', 'date': '2026-10-15', 'total': 45833, 'interest': 833, 'ins': 0}]       # ₡45,000 a capital el mes pasado, ya con las deudas anotadas
    saldo, PAGO = pago_k2a(O0, M0, 800000, antes_ps, '₡', p0=0); TOTAL = PAGO + 15000 + 40000 + MAS; assert (saldo, PAGO, TOTAL) == (5000, 3529, 78529)
    R['esperado'] = {'su_saldo': saldo, 'su_pago': PAGO, 'pago_del_mes': TOTAL}
    est = estado([{'id': 'onb1', 'name': FALTAN, 'type': 'loan', 'onb': True, 'balance': saldo, 'apr': 20, 'aprAssumed': True, 'min': PAGO, 'due': 15, 'ins': 0, 'o0': O0, 'm0': M0, 'p0': 0},
                  tuya('v', 'Visa', 'card', 300000, 36, 15000, 20), tuya('c', 'Carro', 'loan', 500000, 18, 40000, 25)], antes_ps, cur='₡', salary=700000, budget=TOTAL)
    ctx, pg, errs = await abrir(b, base, '2026-11-15', est)
    R['antes'] = antes = await leer(pg)
    R['hoja'] = await ya_pague_faltan(pg); R['ok_la_hoja_es_de_faltan'] = FALTAN in R['hoja']
    R['despues'] = despues = await leer(pg)
    pagado = [p for p in despues['pagos'] if p[1] == PAGO]; cap = PAGO - pagado[0][2] if pagado else None
    R['ok_le_queda_menos_que_su_pago'] = despues['guardado'] is not None and 0 < despues['guardado'][0] < PAGO     # control: es la cola
    if cap is not None:
        s2, p2 = pago_k2a(O0, M0, 800000, antes_ps + [{'total': PAGO, 'interest': pagado[0][2]}], '₡', p0=0, este_mes=cap)
        R['esperado_despues'] = {'su_saldo': s2, 'su_pago': p2}; R['ok_esperado_despues_3529'] = p2 == PAGO and abs(despues['guardado'][0] - s2) < .5
    # v7.116 · spec 6bu.8 (b2-13, 116-Q16): la fila de «Faltan de anotar» en Deudas dice dueMin, lo que se cobra este mes con el saldo de ahora
    # (saldo + interés del mes, cents, hacia arriba al colón), cuando el mínimo pasa de eso; apenas se anota el pago. Su pago guardado no cambia.
    s_d = despues['guardado'][0] if despues['guardado'] else None
    fila_d = None if s_d is None else min(PAGO, math.ceil(cents(s_d + cents(s_d * 20 / 1200)) - .005))
    R['esperado_fila_despues_6bu8'] = fila_d
    revisar_a(R, antes, despues, None, PAGO, {FALTAN: PAGO, 'Visa': 15000 + MAS, 'Carro': 40000}, TOTAL, .5, fila_despues=fila_d)
    R['errores'] = errs; R['ok_consola'] = not errs; await ctx.close(); return R


async def f_deshacer(b, base):
    R = {}; O0, M0, ANOT = 850000, 60000, 800000
    ctx, pg, errs = await abrir(b, base, '2026-10-15'); await bienvenida(pg)
    await pestana(pg, 'today'); await toque(pg, 'pay', ms=800); await toque(pg, 'pay-confirm', ms=4500)
    await mover(pg, '2026-11-11'); await armar_plan(pg, '0')
    S = await pg.evaluate(GUARDADO, KEY); o = next((d for d in S['debts'] if d.get('onb')), None); R['con_el_pago'] = [o['balance'], o['min']] if o else None
    R['ok_control_con_el_pago_4167_y_311'] = bool(o) and abs(o['balance'] - 4167) < .5 and o['min'] == 311 and len(S['payments']) == 1
    await deshacer(pg)
    S = await pg.evaluate(GUARDADO, KEY); o = next((d for d in S['debts'] if d.get('onb')), None)
    saldo, PAGO = pago_k2a(O0, M0, ANOT, [], '₡', p0=45833); assert (saldo, PAGO) == (50000, 3529)        # p0 era ₡45,833; ya no hay nada pagado: p0 baja a 0
    R['sin_el_pago'] = [o['balance'], o['min']] if o else None; R['pagos_que_quedan'] = len(S['payments'])
    R['ok_el_pago_se_deshizo'] = len(S['payments']) == 0
    R['ok_sin_el_pago_50000_y_3529'] = bool(o) and abs(o['balance'] - saldo) < .5 and abs(o['min'] - PAGO) < .5
    await pestana(pg, 'debts'); m = await su_pago_en_pantalla(pg, o); R['fila_tus_deudas'] = m.group(1) if m else None   # v8 fila 31: en su hoja, «Pago al mes»
    R['ok_la_fila_dice_3529'] = bool(m) and num(m.group(1)) == PAGO
    R['errores'] = errs; R['ok_consola'] = not errs; await ctx.close(); return R


async def g_o0_sin_p0(b, base):
    R = {}; O0, M0 = 850000, 60000
    ps = [{'id': 'p1', 'debt': 'onb1', 'date': '2026-08-15', 'total': 40000, 'interest': 10000, 'ins': 0, 'pre': 1}]
    saldo, PAGO = pago_k2a(O0, M0, 750000, ps, '₡'); assert (saldo, PAGO) == (70000, 5122); R['esperado'] = {'su_saldo': saldo, 'su_pago': PAGO}
    est = estado([{'id': 'onb1', 'name': FALTAN, 'type': 'loan', 'onb': True, 'balance': saldo, 'apr': 20, 'aprAssumed': True, 'min': PAGO, 'due': 15, 'ins': 0, 'o0': O0, 'm0': M0},
                  tuya('v', 'Visa', 'card', 300000, 36, 15000, 20), tuya('c', 'Carro', 'loan', 450000, 18, 40000, 25)], ps, cur='₡', salary=700000, budget=5122 + 55000 + 10000, planDone=False)
    ctx, pg, errs = await abrir(b, base, '2026-11-15', est)
    R['antes'] = antes = await leer(pg)
    R['hoja'] = await ya_pague_faltan(pg); R['ok_la_hoja_es_de_faltan'] = FALTAN in R['hoja']
    R['despues'] = despues = await leer(pg)
    R['ok_el_pago_nuevo_quedo_con_pre_1'] = len(despues['pagos']) == 2 and despues['pagos'][-1][3] == 1      # control: sin plan armado la app lo marca
    filas = dict(antes['filas'] or {})
    R['ok_antes_su_pago_5122'] = antes['guardado'] is not None and abs(antes['guardado'][1] - PAGO) < .5 and filas.get(FALTAN) == PAGO
    revisar_a(R, antes, despues, None, PAGO, filas, antes['pago_del_mes'], .5)
    R['errores'] = errs; R['ok_consola'] = not errs; await ctx.close(); return R


CASOS = [('a_colones', a_colones), ('a_dolares', a_dolares), ('b_colones', b_colones), ('b_dolares', b_dolares), ('c_sin_armar', c_sin_armar), ('d_datos_viejos', d_datos_viejos),
         ('e_cola', e_cola), ('f_deshacer', f_deshacer), ('g_o0_sin_p0', g_o0_sin_p0)]


async def main():
    if SOLO and not [n for n, _ in CASOS if n in SOLO]:
        print(json.dumps({'error': 'SOLO no nombra ningún caso', 'casos': [n for n, _ in CASOS]}, ensure_ascii=False)); sys.exit(1)
    base = servir(APP); fallan = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        try:
            for nombre, fn in CASOS:
                if SOLO and nombre not in SOLO: continue
                R = await fn(b, base)
                malos = [k for k, v in R.items() if k.startswith('ok_') and v is not True]
                R['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos)
                if malos: fallan[nombre] = malos
                print(json.dumps({'caso': nombre, **R}, ensure_ascii=False))
        finally:
            await b.close()
    print(json.dumps({'resumen': 'onb_k2a', 'app': APP, 'fallan': fallan}, ensure_ascii=False))
    assert not fallan, 'onb_k2a falla: ' + json.dumps(fallan, ensure_ascii=False)


if __name__ == '__main__':
    asyncio.run(main())
