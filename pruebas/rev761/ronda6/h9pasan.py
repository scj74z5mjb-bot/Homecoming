# Prueba de regresión de la ronda 6 de la revisión de la matemática (16 oct): H9 (§4) y el monto de «{min} pasan a {next}» del paso 5 (§5).
# Informe: /mnt/project-files/revision/v762-revision-ronda6-2026-10-16.md. Spec: 17c (aclaración H9 de la ronda 6), 8e.9 y la línea «Armá tu plan» («pasan a», decidido el 16 oct).
# Los cuatro estados son los de las sondas del revisor (salidas/sondas/tail1, tail2, pasan26 y sobre1 .json), copiados aquí. Se leen las pantallas, no las funciones:
#   H9 (tail1, tail2): ¿Y si…? «Esa plata va a X» y la deuda marcada en «Me cayó plata extra» tienen que ser la última que Tu plan nombra en «Lo de más va a»
#       (17c: la que el plan ya deja en cero este mes no recibe nada y la plata va a la siguiente del mes 1 del motor).
#   pasan (pasan26, sobre1): «{name} queda en cero en {mes} · ₡X pasan a {next}» del paso 5: X es lo que esa deuda recibía en el plan de «Terminás» (planPay), no solo su cuota.
# Controles (lo que el informe dice que ya estaba bien, para que la prueba no pase porque una pantalla no se dibujó): lo que nombra Tu plan, «Empezás por» y la deuda
# y el mes de la cajita del paso 5, las filas de «Cuánto va a cada deuda» y que las cuatro pantallas se hayan leído.
# Hoy fijo: 14 oct 2026, 10:00 hora de Costa Rica. Solo en español. Una línea JSON por caso y al final un assert.
# Uso (desde pruebas/): CHROME=... python rev761/ronda6/h9pasan.py /ruta/a/app     (o APP=/ruta/a/app; la carpeta app, no index.html)
import os, sys, json, re, shutil, tempfile, functools, threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.sync_api import sync_playwright

APP = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.environ['APP'])
if APP.endswith('.html'): APP = os.path.dirname(APP)
HOY = '2026-10-14'
KEY = re.search(r"const KEY='([^']+)'", open(os.path.join(APP, 'index.html'), encoding='utf8').read()).group(1)

def deuda(i, nombre, tipo, saldo, apr, minimo): return dict(id='d%d' % i, onb=False, name=nombre, type=tipo, balance=saldo, apr=apr, min=minimo, due=15, ins=0)
def pago(i, d, fecha, total, interes=0, extra=False): return dict(id='p%d' % i, debt=d, date=fecha, total=total, interest=interes, ins=0, extra=extra)

CASOS = [
    # H9, causa nueva (8e.9): Moto Verde empezó el mes con ₡160,000 por ₡70,000 de plata extra del 8; el mes 1 del motor deja a Banco Azul de segunda
    dict(id='tail1', monto=10000, budget=48000, method='snowball',
         debts=[deuda(0, 'Tarjeta Roja', 'card', 15000, 24, 5000), deuda(1, 'Banco Azul', 'card', 100000, 24, 5000), deuda(2, 'Moto Verde', 'card', 90000, 24, 8000)],
         payments=[pago(0, 'd2', '2026-10-08', 70000, extra=True)],
         esperado=dict(tuplan=['Tarjeta Roja', 'Banco Azul'], ysi='Banco Azul', marca='Banco Azul', empieza='Tarjeta Roja',
                       cajita=dict(nombre='Tarjeta Roja', mes='octubre de 2026', monto=35000, sig='Banco Azul'),
                       filas={'Tarjeta Roja': 15300, 'Banco Azul': 24700, 'Moto Verde': 8000})),
    # H9, causa vieja: sin pagos; Banco Azul (36 %) y Moto Verde (12 %) cambian de lugar con el interés y el mínimo del mes; Moto Verde queda con ₡92,010 < ₡100,000
    dict(id='tail2', monto=10000, budget=48000, method='snowball',
         debts=[deuda(0, 'Tarjeta Roja', 'card', 15000, 24, 5000), deuda(1, 'Banco Azul', 'card', 100000, 36, 3000), deuda(2, 'Moto Verde', 'card', 101000, 12, 10000)],
         payments=[],
         esperado=dict(tuplan=['Tarjeta Roja', 'Moto Verde'], ysi='Moto Verde', marca='Moto Verde', empieza='Tarjeta Roja',
                       cajita=dict(nombre='Tarjeta Roja', mes='octubre de 2026', monto=35000, sig='Moto Verde'),
                       filas={'Tarjeta Roja': 15300, 'Banco Azul': 3000, 'Moto Verde': 29700})),
    # pasan, de menos: la deuda de este mes (Tarjeta Roja) ya quedó en ₡0; Banco Azul recibe ₡182,000 (205,000 − 23,000) en noviembre y cae en diciembre; el informe: «₡8,000» debe ser «₡182,000»
    dict(id='pasan26', monto=1000, budget=205000, method='avalanche',
         debts=[deuda(0, 'Tarjeta Roja', 'card', 0.0, 36, 24000), deuda(1, 'Banco Azul', 'loan', 268000, 24, 8000), deuda(2, 'Moto Verde', 'loan', 458000, 0, 23000)],
         payments=[pago(0, 'd0', '2026-10-05', 492340, interes=14340.0), pago(1, 'd1', '2026-09-20', 8000)],
         esperado=dict(tuplan=['Banco Azul'], ysi='Banco Azul', marca='Banco Azul', empieza='Banco Azul',
                       cajita=dict(nombre='Banco Azul', mes='diciembre de 2026', monto=182000, sig='Moto Verde'),
                       filas={'Tarjeta Roja': 492340, 'Banco Azul': 8000, 'Moto Verde': 23000})),
    # pasan, 8e.9: Banco Azul pagó de más el 5 y la deuda de este mes pasó a ser Tarjeta Roja; en noviembre le tocan ₡25,000 (40,000 − 5,000 − 10,000); el informe: «₡5,000» debe ser «₡25,000»
    dict(id='sobre1', monto=1000, budget=40000, method='snowball',
         debts=[deuda(0, 'Tarjeta Roja', 'card', 50000, 24, 5000), deuda(1, 'Banco Azul', 'card', 21600, 24, 5000), deuda(2, 'Moto Verde', 'card', 200000, 24, 10000)],
         payments=[pago(0, 'd1', '2026-10-05', 60000, interes=1600)],
         esperado=dict(cajita=dict(nombre='Banco Azul', mes='noviembre de 2026', monto=25000, sig='Tarjeta Roja'),
                       filas={'Tarjeta Roja': 25000, 'Banco Azul': 60000, 'Moto Verde': 10000})),
]

CARPETA = tempfile.mkdtemp(prefix='h9pasan-'); shutil.copytree(APP, CARPETA, dirs_exist_ok=True)
class H(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=CARPETA)); threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = 'http://127.0.0.1:%d' % srv.server_address[1]

# llega al paso 5 de Armá tu plan (en el 4 elige el camino del plan)
JS_PASO = "n=>{closeSheet(true);wiz=null;wizOpen();for(let k=0;k<12&&wiz&&wiz.step<n;k++){const s=wiz.step;if(s===4){const c=document.querySelector('.wiz [data-action=wiz-choose][data-m='+S.method+']')||document.querySelector('.wiz [data-action=wiz-choose]');if(c)c.click();}else wizNext();if(!wiz||wiz.step===s)break;}return wiz&&wiz.step}"
TXT = "s=>{const e=document.querySelector(s);return e?e.innerText.replace(/\\s+/g,' ').trim():null}"

def estado(c):
    return {'lang': 'es', 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 900000, 'hours': 173, 'essentials': 400000, 'payday': 30,
            'budget': c['budget'], 'method': c['method'], 'planDone': True, 'debts': c['debts'], 'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'aguinaldo': 0, 'payments': c['payments'],
            'toured': True, 'tips': {'today': True, 'debts': True, 'money': True, 'progress': True}}

def leer(b, c):
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica'); pg = ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.clock.install(time=HOY + 'T10:00:00-06:00'); pg.goto(BASE + '/manifest.webmanifest')
    pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(estado(c))]); pg.goto(BASE + '/index.html'); pg.wait_for_timeout(500)
    pg.click('#nav [data-tab=today]'); pg.wait_for_timeout(250); marca = None
    if pg.query_selector('#view [data-action=extra]'):   # «Me cayó plata extra»: la deuda que viene marcada
        pg.evaluate("document.querySelector('#view [data-action=extra]').click()"); pg.wait_for_timeout(250)
        marca = pg.evaluate("()=>{const s=document.querySelector('#xDebt');return s&&s.selectedOptions[0]?s.selectedOptions[0].textContent.trim():null}"); pg.evaluate("()=>closeSheet(true)")
    pg.click('#nav [data-tab=debts]'); pg.wait_for_timeout(350)
    tuplan = pg.evaluate(TXT, '#planCard'); ysi = None
    if pg.query_selector('#planCard [data-action=whatif], #view .rc-acciones [data-action=whatif]'):
        pg.click('#planCard [data-action=whatif], #view .rc-acciones [data-action=whatif]'); pg.wait_for_timeout(350); pg.fill('#wAmt', str(c['monto'])); pg.wait_for_timeout(250); ysi = pg.evaluate(TXT, '#wRes')
    paso = pg.evaluate(JS_PASO, 5); pg.wait_for_timeout(300)
    cajita = pg.evaluate(TXT, '.wz-zero'); empieza = pg.evaluate(TXT, '.wz-starts .wz-v')
    filas = pg.evaluate("()=>monthPayments().map(x=>[x.d.name,x.amount])")
    ctx.close(); return dict(marca=marca, tuplan=tuplan or '', ysi=ysi, paso=paso, cajita=cajita, empieza=empieza, filas=filas, errs=errs)

def analizar(c, r):
    """lo que dicen las pantallas, en datos"""
    ms = [m.group(1) for m in re.finditer(r'Lo de más va a (.+?)\. ', r['tuplan'] + ' ') if m.group(1) != 'una sola deuda a la vez']
    va = re.split(r' y |, ', ms[-1]) if ms else None
    # Puesta al día (12 nov) · spec 6n (v7.65), T3 y T5: `wi_goes` «Va a {name}.» es la primera línea de ¿Y si…? (antes «Esa plata va a {name}.»).
    # Lo que se mide (H9: la misma deuda que la última de Tu plan y la marcada en «Me cayó plata extra») no cambia. Igual que rev761/sueltos.py (51374e09).
    y = re.match(r'Va a (.+?)\.', r['ysi'] or '')
    k = re.match(r'(.+?) queda en cero en (.+?) ₡([\d,]+) pasan a (.+)$', r['cajita'] or '')
    return dict(tuplan=va, ysi=y.group(1) if y else None, marca=r['marca'], empieza=r['empieza'], paso=r['paso'],
                cajita=dict(nombre=k.group(1), mes=k.group(2), monto=int(k.group(3).replace(',', '')), sig=k.group(4)) if k else None,
                filas={n: int(round(m)) for n, m in r['filas']})

fallas = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ['CHROME'])
    for c in CASOS:
        r = leer(b, c); a = analizar(c, r); e = c['esperado']; f = []
        # controles: lo que ya estaba bien con la versión anterior (si esto falla, la prueba no midió nada)
        if r['errs']: f.append('[control] errores de página: %s' % r['errs'])
        if a['paso'] != 5: f.append('[control] no llegó al paso 5 (%s)' % a['paso'])
        if 'tuplan' in e and a['tuplan'] != e['tuplan']: f.append('[control] Tu plan «Lo de más va a» dice %s y debía decir %s' % (a['tuplan'], e['tuplan']))
        if 'empieza' in e and a['empieza'] != e['empieza']: f.append('[control] «Empezás por» dice %s y debía decir %s' % (a['empieza'], e['empieza']))
        if a['filas'] != e['filas']: f.append('[control] «Cuánto va a cada deuda» dice %s y debía decir %s' % (a['filas'], e['filas']))
        if not a['cajita']: f.append('[control] no se leyó la cajita del paso 5: %r' % r['cajita'])
        else:
            for campo in ('nombre', 'mes', 'sig'):
                if a['cajita'][campo] != e['cajita'][campo]: f.append('[control] cajita del paso 5: %s es %r y debía ser %r' % (campo, a['cajita'][campo], e['cajita'][campo]))
        if r['marca'] is None: f.append('[control] «Me cayó plata extra» no abrió o no marcó ninguna deuda')
        if not r['ysi'] or not a['ysi']: f.append('[control] no se leyó «Va a» en ¿Y si…?: %r' % r['ysi'])
        # lo que se arregla
        if 'tuplan' in e:   # H9: ¿Y si…? y «Me cayó plata extra» = la última que nombra Tu plan (y la esperada del informe)
            if a['ysi'] != e['ysi']: f.append('[H9] ¿Y si…? dice «Va a %s» y debía decir %s' % (a['ysi'], e['ysi']))
            if a['marca'] != e['marca']: f.append('[H9] «Me cayó plata extra» marca %s y debía marcar %s' % (a['marca'], e['marca']))
            if a['tuplan'] and a['ysi'] != a['tuplan'][-1]: f.append('[H9] ¿Y si…? nombra %s y Tu plan nombra al final %s' % (a['ysi'], a['tuplan'][-1]))
            if a['tuplan'] and a['marca'] != a['tuplan'][-1]: f.append('[H9] «Me cayó plata extra» marca %s y Tu plan nombra al final %s' % (a['marca'], a['tuplan'][-1]))
        if a['cajita'] and a['cajita']['monto'] != e['cajita']['monto']:
            f.append('[pasan] «₡%s pasan a %s» y debía ser «₡%s»' % ('{:,}'.format(a['cajita']['monto']), a['cajita']['sig'], '{:,}'.format(e['cajita']['monto'])))
        print(json.dumps(dict(caso=c['id'], tuplan=a['tuplan'], ysi=a['ysi'], marca=a['marca'], empieza=a['empieza'], cajita=a['cajita'], filas=a['filas'], fallas=f), ensure_ascii=False), flush=True)
        if f: fallas.append((c['id'], f))
    b.close()
print(json.dumps(dict(app=APP, casos=len(CASOS), con_fallas=[i for i, _ in fallas]), ensure_ascii=False))
assert not fallas, 'fallan %d de %d casos: %s' % (len(fallas), len(CASOS), '; '.join('%s: %s' % (i, ' | '.join(f)) for i, f in fallas))
print('OK: ¿Y si…?, «Me cayó plata extra» y «pasan a» dicen lo del plan en los %d casos' % len(CASOS))
