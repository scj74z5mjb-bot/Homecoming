"""k023b_color · v7.114 · spec 6t.1, nota «Color de las filas con ✓ (K023b, Wil 11 nov 22:13:28Z, «2 y 4»; opción 4)».

Regla del spec (no del CSS de la app): en las filas con ✓ de «Tu mes» (deudas y ahorro, a medias o completas, también la fila «Pagadas este mes ✓»),
el monto y la flecha «›» van en el color normal del texto (--text). El nombre sigue en verde, la línea chica («Pagado ✓», «Apartado ✓») sigue gris
y el «−» se queda. Solo color: no cambia ninguna cifra.

Qué comprueba, en cada fila con ✓ (#payOrder .row-btn.ok), a 440×956 y 320×568, de día y de noche:
  1. color calculado de .amt y de .chev == --text de ese tema (leído con una sonda `color:var(--text)` dentro de la tarjeta);
  2. el nombre en verde: == --green de ese tema Y == el color que tenía el nombre en la versión anterior (el verde «que usa la app hoy»);
  3. la línea chica en gris: == --muted de ese tema Y == la de la versión anterior; y su texto termina en «✓»;
  4. el texto del monto empieza con «−» (U+2212);
  5. las cifras no cambian: el texto de cada fila de «Tu mes» (nombre, línea chica, monto, si lleva ✓) y «Lo que te queda» son iguales a los de la versión
     anterior, y además a los montos escritos a mano aquí desde el estado (ESPERA);
  6. nada más cambia de color: en las filas SIN ✓ y en la del total, nombre, línea chica, monto y flecha tienen el color de la versión anterior;
  7. controles para que 1 pueda fallar: --text ≠ --green en los dos temas, --text de día ≠ --text de noche, y hay al menos las filas con ✓ que el caso espera.

Casos (cada uno se corre con la app nueva y con la anterior):
  usuario_todo   · tocando la app: Tu plata → «Tus deudas» → Tarjeta B → «Ya pagué» → ₡20,000 de ₡45,000 → «Sí, era todo». La app guarda el pago con all:1.
                   Filas con ✓: «Tus deudas · Pagado ✓ −₡20,000» y «Ahorro de emergencia · Apartado ✓ −₡10,000» (el ahorro a medias viene en el estado).
  usuario_medias · igual, pero se contesta «No, me falta pagar»: el pago queda SIN all:1. «Pagado ✓ −₡20,000» y «Por pagar −₡80,000».
  usuario_lleno  · tocando la app se anotan enteras las tres deudas (₡30,000, ₡45,000 y ₡25,000); el ahorro del mes ya está apartado entero en el estado.
                   Filas con ✓ completas: «Tus deudas · Pagadas este mes ✓ −₡100,000» y «Ahorro de emergencia · Apartado ✓ −₡20,000».
  sembrado       · el estado de la foto de K023b escrito en localStorage (pago de ₡20,000 con all:1): tiene que dar las mismas filas que usuario_todo.
Reloj fijo: 28 oct 2026, 10:00 en Costa Rica.

Uso (desde pruebas/):  python v7114/k023b_color.py [carpeta app]      APP=…  ANTERIOR=…  SOLO=caso  CHROME=…
  ANTERIOR: carpeta app/ de la versión anterior. Sin ANTERIOR, se saca de git (commit ba19d6f7, el de antes de K023b) a una carpeta temporal.
Usa assert; imprime un JSON por caso. Con la app anterior como APP tiene que FALLAR (monto y flecha en verde); también con una app que pinte solo el monto.
Correr con la letra del contenedor y con FONTCONFIG_FILE=$PWD/letra-angosta.conf. No comprobado en iPhone (Safari): lo último lo mira Wilmer.
"""
import asyncio, functools, json, os, random, subprocess, sys, tempfile, threading, traceback
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..'))
APP = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.environ.get('APP', os.path.join(RAIZ, 'app')))
COMMIT_ANTERIOR = 'ba19d6f7'
CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
KEY = 'homecoming.v7.proto'
RELOJ = '2026-10-28T10:00:00-06:00'
ANCHOS = [(440, 956), (320, 568)]
TEMAS = [('light', 'dia'), ('dark', 'noche')]
MENOS = '−'


def anterior():
    """La carpeta app/ de la versión anterior: ANTERIOR=…, o app/ del commit de antes de K023b sacada de git."""
    a = os.environ.get('ANTERIOR')
    if a:
        assert os.path.isfile(os.path.join(a, 'index.html')), 'ANTERIOR no tiene index.html: ' + a
        return os.path.abspath(a)
    d = tempfile.mkdtemp(prefix='k023b-anterior-')
    tar = subprocess.run(['git', '-C', RAIZ, 'archive', COMMIT_ANTERIOR, 'app'], capture_output=True)
    assert tar.returncode == 0, 'no hay versión anterior: pasá ANTERIOR=carpeta (git: ' + tar.stderr.decode()[:200] + ')'
    subprocess.run(['tar', '-x', '-C', d], input=tar.stdout, check=True)
    return os.path.join(d, 'app')


def servir(carpeta):
    class Hd(SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    for _ in range(50):
        try:
            srv = ThreadingHTTPServer(('127.0.0.1', random.randint(20000, 60000)), functools.partial(Hd, directory=carpeta)); break
        except OSError:
            continue
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f'http://127.0.0.1:{srv.server_address[1]}'


# ---------------------------------------------------------------- el estado (el de la foto de K023b; pruebas/v7702/t11 caso a)
def d(id_, name, tipo, bal, mn, due):
    return {'id': id_, 'onb': False, 'name': name, 'type': tipo, 'balance': bal, 'apr': 0, 'min': mn, 'due': due, 'ins': 0}


def EST(pagos=(), apartado=10000):
    """Salario ₡900,000, lo básico ₡400,000, ₡100,000 al mes a tres deudas sin interés (bola de nieve: a Tarjeta A ₡30,000, a Tarjeta B ₡45,000,
    a Préstamo C ₡25,000); ahorro ₡20,000 al mes con `apartado` ya apartado el 10 de octubre; Marchamo ₡210,000 en diciembre (₡17,500 al mes)."""
    return {'lang': 'es', 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': 'Ana', 'nameAsked': True, 'salary': 900000, 'hours': 173,
            'essentials': 400000, 'payday': 30, 'budget': 100000, 'method': 'snowball', 'planDone': True, 'swHint': True,
            'debts': [d('x', 'Tarjeta A', 'card', 30000, 5000, 10), d('y', 'Tarjeta B', 'card', 180000, 10000, 20), d('z', 'Préstamo C', 'loan', 500000, 25000, 25)],
            'fund': {'balance': 150000 + apartado, 'monthly': 20000,
                     'log': [{'id': 'f1', 'date': '2026-09-10', 'amount': 150000}, {'id': 'f2', 'date': '2026-10-10', 'amount': apartado}]},
            'yearly': [{'id': 'y1', 'name': 'Marchamo', 'amount': 210000, 'month': 12}], 'aguinaldo': 0, 'payments': list(pagos),
            'toured': True, 'tips': {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}}


PAGO_TODO = {'id': 'm0', 'debt': 'y', 'date': '2026-10-28', 'total': 20000, 'interest': 0, 'ins': 0, 'all': 1}

# Las filas de «Tu mes», a mano desde el estado: (nombre, línea chica, monto, lleva ✓) y «Lo que te queda».
#   lo que te queda = 900,000 − 400,000 − deudas − 20,000 − 17,500
F_INC, F_ESS, F_YR = ('Te llega al mes', '', '₡900,000', False), ('Lo básico', '', '−₡400,000', False), ('Gastos del año', '', '−₡17,500', False)
F_AH_MEDIAS = [('Ahorro de emergencia', 'Apartado ✓', '−₡10,000', True), ('Ahorro de emergencia', 'Por apartar', '−₡10,000', False)]
ESPERA = {
    # «Sí, era todo»: de los ₡45,000 de Tarjeta B se pagaron ₡20,000 y los otros ₡25,000 ya no cuentan: deudas = 75,000 (20,000 pagado + 55,000 por pagar)
    'todo': dict(filas=[F_INC, F_ESS, ('Tus deudas', 'Pagado ✓', '−₡20,000', True), ('Tus deudas', 'Por pagar', '−₡55,000', False)] + F_AH_MEDIAS + [F_YR],
                 queda='₡387,500', con_ok=2),
    # «No, me falta pagar»: deudas = 100,000 (20,000 pagado + 80,000 por pagar)
    'medias': dict(filas=[F_INC, F_ESS, ('Tus deudas', 'Pagado ✓', '−₡20,000', True), ('Tus deudas', 'Por pagar', '−₡80,000', False)] + F_AH_MEDIAS + [F_YR],
                   queda='₡362,500', con_ok=2),
    # todo pagado y todo apartado: una fila por renglón, las dos con ✓
    'lleno': dict(filas=[F_INC, F_ESS, ('Tus deudas', 'Pagadas ✓', '−₡100,000', True), ('Ahorro de emergencia', 'Apartado ✓', '−₡20,000', True), F_YR],
                  queda='₡362,500', con_ok=2),   # v7.116 · 6bw.4 (opción 13): la fila de deudas dice «Pagadas ✓»
}

# ---------------------------------------------------------------- leer la pantalla
LEER = r"""()=>{
  const N=s=>String(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
  const col=e=>e?getComputedStyle(e).color:null;
  const card=document.getElementById('payOrder');
  const sonda=v=>{const s=document.createElement('span');s.style.color='var('+v+')';card.appendChild(s);const c=getComputedStyle(s).color;s.remove();return c};
  const vis=e=>{const r=e.getBoundingClientRect(),q=getComputedStyle(e);return r.width>0&&r.height>0&&q.visibility!=='hidden'&&q.display!=='none'};
  const fila=r=>{const n=r.querySelector('.name'),s=r.querySelector('.name small'),a=r.querySelector('.amt'),c=r.querySelector('.chev');
    return {ok:r.classList.contains('ok'),nombre:N([...n.childNodes].filter(x=>x.nodeType===3).map(x=>x.textContent).join('')),chica:s?N(s.textContent):'',
      monto:N(a.textContent),flecha:c?N(c.textContent):null,flecha_visible:c?vis(c):false,
      c_nombre:col(n),c_chica:col(s),c_monto:col(a.querySelector('.nw')||a),c_monto_caja:col(a),c_flecha:col(c)}};
  const tot=document.getElementById('mnTot');
  return {filas:[...card.querySelectorAll('.row-btn')].map(fila),
    total:tot?{nombre:N(tot.querySelector('.name').textContent),monto:N(tot.querySelector('.amt').textContent),c_nombre:col(tot.querySelector('.name')),c_monto:col(tot.querySelector('.amt'))}:null,
    tokens:{text:sonda('--text'),green:sonda('--green'),muted:sonda('--muted')},
    tema:(r=>r.classList.contains('light')||r.getAttribute('data-theme')==='light'?'light':'dark')(document.documentElement),   /* la noche es el :root sin marca */ancho:innerWidth,desborda:document.documentElement.scrollWidth>innerWidth+0.5}}"""


async def abrir(b, base, est, tema, W, H):
    ctx = await b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2, is_mobile=True, has_touch=True, locale='es-CR',
                              timezone_id='America/Costa_Rica', service_workers='block', reduced_motion='reduce', color_scheme=tema)
    ctx.set_default_timeout(10000)
    pg = await ctx.new_page(); errs = []

    def con(m):
        u = m.location.get('url', '')
        if m.type == 'error' and not u.endswith('/favicon.ico') and not ('status of 404' in m.text and ('/api/sync' in u or u.endswith('.ico'))):
            errs.append('console: ' + m.text + ' ' + u)
    pg.on('console', con); pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
    await pg.clock.set_fixed_time(RELOJ)
    await pg.goto(base + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(dict(est, theme=tema))])
    await pg.goto(base + '/index.html')
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await pg.wait_for_timeout(600)
    return ctx, pg, errs


async def a_tu_plata(pg):
    """Cierra lo que haya encima (hoja, aviso de logro) como lo haría la persona y va a Tu plata."""
    for _ in range(6):
        abierta = await pg.evaluate("()=>{const s=document.getElementById('sheet');return !!s&&s.classList.contains('open')}")
        if not abierta:
            break
        await pg.evaluate("()=>closeSheet(true)"); await pg.wait_for_timeout(350)
    await pg.click('.tabs [data-tab=savings]'); await pg.wait_for_timeout(900)
    await pg.wait_for_selector('#payOrder .row-btn')


async def boton_hoja(pg, texto):
    """Toca el botón visible de la hoja (o de la confirmación) que dice exactamente `texto`."""
    h = await pg.evaluate_handle("""(t)=>{const N=s=>String(s||'').replace(/\\s+/g,' ').trim();
      return [...document.querySelectorAll('#sheet button,#confirm button')].find(b=>N(b.textContent)===t&&b.getBoundingClientRect().height>0)||null}""", texto)
    el = h.as_element()
    assert el, 'no hay botón «' + texto + '» en la hoja'
    await el.click(); await pg.wait_for_timeout(700)


async def ya_pague(pg, id_, monto=None, respuesta=None):
    """Tu plata → fila «Tus deudas» → elegir la deuda → «Ya pagué» → (monto) → «Anotar el pago» → (respuesta a «¿Pagaste todo lo de…?»)."""
    await a_tu_plata(pg)
    await pg.click('#payOrder [data-action=month]'); await pg.wait_for_timeout(700)
    await pg.click(f'#payList [data-action=mp-pick][data-id={id_}]'); await pg.wait_for_timeout(300)
    await pg.click('#mpPay'); await pg.wait_for_timeout(700)
    if monto is not None:
        await pg.fill('#pTotal', str(monto)); await pg.wait_for_timeout(300)
    await pg.click(f'#sheet [data-action=pay-confirm][data-id={id_}]'); await pg.wait_for_timeout(900)
    if respuesta:
        await boton_hoja(pg, respuesta)


async def pagos_guardados(pg):
    return await pg.evaluate("(k)=>JSON.parse(localStorage.getItem(k)).payments.map(p=>({debt:p.debt,total:p.total,all:p.all?1:0,date:p.date}))", KEY)


# ---------------------------------------------------------------- los casos: cada uno deja la app en Tu plata con su estado
async def c_usuario_todo(pg):
    await ya_pague(pg, 'y', 20000, 'Sí, era todo')
    return await pagos_guardados(pg), [{'debt': 'y', 'total': 20000, 'all': 1, 'date': '2026-10-28'}]


async def c_usuario_medias(pg):
    await ya_pague(pg, 'y', 20000, 'No, me falta pagar')
    return await pagos_guardados(pg), [{'debt': 'y', 'total': 20000, 'all': 0, 'date': '2026-10-28'}]


async def c_usuario_lleno(pg):
    for id_ in ('x', 'y', 'z'):
        await ya_pague(pg, id_)
    P = sorted(await pagos_guardados(pg), key=lambda p: p['debt'])
    return P, [{'debt': 'x', 'total': 30000, 'all': 0, 'date': '2026-10-28'}, {'debt': 'y', 'total': 45000, 'all': 0, 'date': '2026-10-28'},
               {'debt': 'z', 'total': 25000, 'all': 0, 'date': '2026-10-28'}]


async def c_sembrado(pg):
    return await pagos_guardados(pg), [{'debt': 'y', 'total': 20000, 'all': 1, 'date': '2026-10-28'}]


CASOS = [('usuario_todo', EST(), c_usuario_todo, 'todo'), ('usuario_medias', EST(), c_usuario_medias, 'medias'),
         ('usuario_lleno', EST(apartado=20000), c_usuario_lleno, 'lleno'), ('sembrado', EST([PAGO_TODO]), c_sembrado, 'todo')]


async def leer(b, base, est, pasos, tema, W, H):
    ctx, pg, errs = await abrir(b, base, est, tema, W, H)
    try:
        pagos, pagos_esp = await pasos(pg)
        await a_tu_plata(pg)
        await pg.evaluate("()=>{const e=document.getElementById('payOrder');window.scrollTo(0,e.getBoundingClientRect().top+scrollY-16)}")
        await pg.wait_for_timeout(2000)   # los carretes ruedan hasta 1,8 s
        L = await pg.evaluate(LEER)
        L['pagos'] = pagos; L['pagos_esp'] = pagos_esp; L['errores'] = errs
        return L
    finally:
        await ctx.close()


def cifras(L):
    return [(f['nombre'], f['chica'], f['monto'], f['ok']) for f in L['filas']] + [('total', L['total']['nombre'], L['total']['monto'])]


def revisar(clave, N, V):
    """N: lo leído en la app que se prueba · V: lo leído en la versión anterior (mismo caso, tema y ancho). Devuelve {ok_*: bool, …}."""
    E = ESPERA[clave]; T = N['tokens']; R = {}
    oks = [f for f in N['filas'] if f['ok']]
    R['filas_con_ok'] = [(f['nombre'], f['chica'], f['monto'], f['c_monto'], f['c_flecha'], f['c_nombre'], f['c_chica']) for f in oks]
    R['tokens'] = T
    # el estado al que se llegó es el que el caso dice (también en la versión anterior)
    R['ok_pagos'] = N['pagos'] == N['pagos_esp'] and V['pagos'] == V['pagos_esp']
    R['ok_hay_filas_con_ok'] = len(oks) == E['con_ok']
    # 7 · controles
    R['ok_tokens_distintos'] = len({T['text'], T['green'], T['muted']}) == 3
    R['ok_tema'] = N['tema'] == V['tema'] and T == V['tokens']
    # 1 · monto y flecha en el color normal del texto
    R['ok_monto_text'] = bool(oks) and all(f['c_monto'] == T['text'] and f['c_monto_caja'] == T['text'] for f in oks)
    R['ok_flecha_text'] = bool(oks) and all(f['flecha'] == '›' and f['flecha_visible'] and f['c_flecha'] == T['text'] for f in oks)
    # 2 · el nombre sigue en verde, el de hoy
    vo = [f for f in V['filas'] if f['ok']]
    R['ok_nombre_verde'] = bool(oks) and len(vo) == len(oks) and all(f['c_nombre'] == T['green'] == g['c_nombre'] for f, g in zip(oks, vo))
    # 3 · la línea chica sigue gris y dice el ✓
    R['ok_chica_gris'] = bool(oks) and len(vo) == len(oks) and all(f['chica'].endswith('✓') and f['c_chica'] == T['muted'] == g['c_chica'] for f, g in zip(oks, vo))
    # 4 · el «−» se queda
    R['ok_menos'] = bool(oks) and all(f['monto'].startswith(MENOS + '₡') for f in oks)
    # 5 · las cifras: iguales a la versión anterior y a las escritas a mano
    R['cifras'] = cifras(N)
    # v7.116 · 6bw.4 (opción 13): la versión anterior dice «Pagadas este mes ✓»; la v7.116 dice «Pagadas ✓». Solo ese rótulo se traduce; lo demás, igual
    R['ok_cifras_igual_anterior'] = cifras(N) == [tuple('Pagadas ✓' if x == 'Pagadas este mes ✓' else x for x in f) for f in cifras(V)]
    R['ok_cifras_a_mano'] = [(f['nombre'], f['chica'], f['monto'], f['ok']) for f in N['filas']] == E['filas'] and N['total']['monto'] == E['queda'] \
        and N['total']['nombre'] == 'Lo que te queda'
    if not R['ok_cifras_igual_anterior']:
        R['cifras_anterior'] = cifras(V)
    # 6 · nada más cambia de color
    otras = lambda L: [(f['c_nombre'], f['c_chica'], f['c_monto'], f['c_monto_caja'], f['c_flecha']) for f in L['filas'] if not f['ok']] + \
        [(L['total']['c_nombre'], L['total']['c_monto'])]
    R['ok_otras_filas_igual'] = otras(N) == otras(V)
    R['ok_sin_desborde'] = not N['desborda']
    R['errores'] = N['errores']; R['errores_anterior'] = V['errores']
    return R


async def main():
    ant = anterior()
    base_n, base_v = servir(APP), servir(ant)
    fallan = []; text_por_tema = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])
        for nombre, est, pasos, clave in CASOS:
            if SOLO and nombre not in SOLO:
                continue
            for W, H in ANCHOS:
                for tema, tn in TEMAS:
                    quien = f'{nombre}@{W}-{tn}'
                    try:
                        N = await leer(b, base_n, est, pasos, tema, W, H)
                        V = await leer(b, base_v, est, pasos, tema, W, H)
                        R = revisar(clave, N, V)
                        R['ok_data_theme'] = N['tema'] == tema and N['ancho'] == W
                        text_por_tema.setdefault(tema, set()).add(N['tokens']['text'])
                    except Exception as ex:
                        R = {'excepcion': (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:400],
                             'traza': [l.strip() for l in traceback.format_exc().splitlines() if 'k023b_color' in l][-4:]}
                    malos = [k for k, v in R.items() if k.startswith('ok_') and not v] + (['excepcion'] if 'excepcion' in R else []) + \
                        (['errores de consola'] if R.get('errores') or R.get('errores_anterior') else [])
                    R['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos)
                    print(json.dumps({'caso': quien, 'app': APP, 'anterior': ant, 'letra': os.environ.get('FONTCONFIG_FILE', 'la del contenedor'), **R},
                                     ensure_ascii=False, indent=1)); sys.stdout.flush()
                    if malos:
                        fallan.append(quien)
        await b.close()
    # 7 · --text de día y de noche son dos colores (si fueran el mismo, la prueba no vería un tema mal puesto)
    if not SOLO or len(text_por_tema) == 2:
        dos = len(text_por_tema) == 2 and all(len(v) == 1 for v in text_por_tema.values()) and text_por_tema['light'] != text_por_tema['dark']
        print(json.dumps({'caso': 'text_dia_y_noche', 'text': {k: sorted(v) for k, v in text_por_tema.items()}, '_resultado': 'PASA' if dos else 'FALLA'}, ensure_ascii=False))
        if not dos:
            fallan.append('text_dia_y_noche')
    print(json.dumps({'resumen': 'k023b_color', 'app': APP, 'fallan': fallan}, ensure_ascii=False)); sys.stdout.flush()
    assert not fallan, 'k023b_color falla: ' + ', '.join(fallan)


if __name__ == '__main__':
    asyncio.run(main())
