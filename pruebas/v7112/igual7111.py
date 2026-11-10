"""v7112/igual7111.py · la v7.112 muestra lo mismo que la v7.111 (2a312312), salvo lo aprobado en 6bk y U4. Regresión.

Regla 12: la escribió un agente que no construyó la v7.112, desde el spec (6bk.1 a 6bk.5 y la nota U4 «Lo que U4 no decide y se construye así»),
sobre el molde de v7104igual.py y v7107igual.py.

La referencia es `git show 2a312312:app/index.html`, servida con los archivos de app/ de esa versión (su sw.js, su guia.html y su encuesta.html).
Las dos páginas, en el mismo navegador, con el mismo estado, el mismo reloj y el mismo Math.random. Lo único que puede ser distinto, y cada
cosa se comprueba exacta:
  · U4: la fila «Contanos» (data-action="fb-sheet") en Ajustes, una sola, de última en .set-rows, justo debajo de «Más ›», con fb_door y
    fb_door_sub; en Ajustes a pantalla completa y en la hoja de Ajustes de la bienvenida. Se saca antes de leer Ajustes; nada más se saca.
    Su hoja (en los fijos): título fb_h, el cuadro <textarea maxlength="1000"> y la línea «Homecoming 7.112 · 390 × 844 · día|noche».
    APP_V='7.112' e igual al caché; la v7.111 no tiene APP_V, ni shFb, ni la fila. app/sw.js: solo el caché, homecoming-v7.111 → v7.112.
  · 6bk.3: en la hoja «¿Querés ahorrar? Acá te ayudo», #cahWhy. Sale si y solo si la regla de 6bz.7 (calculada aquí, desde el spec) no da
    monto con lo básico > 0: «done» (f ≥ 3e − 0,005) con cah_done; «no» (S < U) con un botón (data-action=tab, data-tab=savings,
    data-scroll=mnTop) con cah_no y cah_no_go; «ok» (m ≥ S) con cah_ok y {amt} = money(m). Los textos se comparan con los del spec. Va
    justo después de la fila 1. Se saca y lo demás de la hoja tiene que ser igual letra por letra. En los «no» (hasta 8) se toca el botón:
    queda Tu plata, sin hoja, con #mnTop.
  · 6bk.4: el CSV de pagos. El de la v7.111 se lee, a su columna «Capital» se le aplica Math.round(x × 100) / 100 (redondeado al céntimo) y
    el resultado tiene que ser, letra por letra, el CSV de la v7.112.
  · 6bk.5: en la referencia, cents() se cambia por la regla del spec («un monto de 10^15 o más no se redondea al céntimo; abajo de eso, nada
    cambia»): x ≥ 1e15 → x, si no, la expresión de la v7.111 tal cual. Así los estados con montos enormes también tienen que dar lo mismo.
    Control: en los fijos enormes, la v7.111 sin ese cambio sí da distinto en algo (si no, la permisión no se estaría probando).
  · 6bk.1 (el PRO viaja con el respaldo): solo con el respaldo prendido. Aquí no hay respaldo (se revisa que window.HC_RESPALDO no esté y que
    no haya clave de respaldo en localStorage), así que no se permite ninguna diferencia.
  · el diccionario: solo se agregan las 13 fb_* de la tabla de U4 (sin fb_wa_note, que no se publica) y cah_ok, cah_no, cah_no_go y cah_done
    de 6bk.3, con el texto del spec en ES y EN; ninguna se quita ni cambia.
Todo lo demás se compara:
  números   plan() y simulate() con el otro camino, planEndQ(), minVsPlan(), monthParts(), monthPayments(), freeCash(), leftNow(), proQuin(),
            bgState().G, savSug(), savNext()
  texto     Hoy, Deudas, Tu plata, Progreso y Ajustes enteros; 22 hojas sin argumentos (shMonth, shPerDay, shQuin, shPays, shFundLog, shTotal,
            shAlbum, shInt, shMore, …), la de cada deuda (shDebt) y su historial (shHist), cada gasto del año (shYearlyView), shFund add y use,
            ¿Y si…? (tres, con monto), el pago extra con su aviso; el CSV (6bk.4) y el .ics de recordatorios
  guardado  todo localStorage (todas las claves) al cargar, después de abrir las hojas, y después de «Ya pagué» › Anotar y de un pago extra
            (todos los fijos y uno de cada IGUAL7111_ACC al azar)
Estados: fijos (los 12 de v7107igual, 7 ejemplos de la app en ES y EN, ahorro done/ok/no, bienvenida sin terminar, noche, 4 enormes alrededor
de 10^15) y IGUAL7111_N (300) al azar con semilla fija (IGUAL7111_SEMILLA, 7112); días 1, 15, 28 y 31 de octubre y 6, 7 y 13 de noviembre.
Cualquier otra diferencia, aunque sea ₡1 o una letra, hace fallar la prueba: imprime el estado, qué cambió y la pantalla (el texto entero de
la primera pantalla u hoja distinta).

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python v7112/igual7111.py                                   (../app contra la v7.111)
  APP=/carpeta/de/la/app python v7112/igual7111.py            (otra versión; o IGUAL7111_HTML=/ruta/index.html)
JSON de resumen al final y assert. Solo Chromium; no comprobado en iPhone ni en WebKit.
"""
import asyncio, functools, json, os, random, shutil, socket, subprocess, tempfile, threading
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(AQUI, '..', '..'))
NUEVA = '86723f82'   # la v7.112 subida (v7.113 · como v7104igual y v7107igual: sin APP ni IGUAL7111_HTML compara la versión para la que se escribió)
def _nueva():
    d = tempfile.mkdtemp(prefix='igual7111_')
    for f in ('index.html', 'sw.js'):
        open(os.path.join(d, f), 'wb').write(subprocess.run(['git', '-C', REPO, 'show', f'{NUEVA}:app/{f}'], capture_output=True, check=True).stdout)
    return os.path.join(d, 'index.html')
_h = os.environ.get('IGUAL7111_HTML') or os.environ.get('APP') or _nueva()
HTML = os.path.join(_h, 'index.html') if os.path.isdir(_h) else os.path.abspath(_h)
REF = '2a312312'   # la v7.111
_CH = '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
CHROME = os.environ.get('CHROME') or (_CH if os.path.exists(_CH) else None)
KEY = 'homecoming.v7.proto'
SEMILLA = int(os.environ.get('IGUAL7111_SEMILLA', '7112'))
N = int(os.environ.get('IGUAL7111_N', '300'))
ACC = int(os.environ.get('IGUAL7111_ACC', '10'))
DIAS = ['2026-10-28', '2026-10-01', '2026-10-31', '2026-10-15', '2026-11-06', '2026-11-07', '2026-11-13']
ERRS, TMP = [], []

# ---------------------------------------------------------------- lo que dice el spec (se copia de ahí, no del código)
CENTS_VIEJO = 'const cents=n=>Math.round((Number(n)+Number.EPSILON)*100)/100;'
CENTS_SPEC = 'const cents=n=>{const x=Number(n);return Math.abs(x)>=1e15?x:Math.round((Number(n)+Number.EPSILON)*100)/100;}; /* igual7111: 6bk.5 desde el spec */'
FB = {  # U4, tabla «Textos» (fb_wa_note no se publica: nota «Lo que U4 no decide…»)
    'es': {'fb_door': 'Contanos', 'fb_door_sub': '¿Algo no se entiende? Escribinos.', 'fb_h': 'Contanos',
           'fb_q': '¿Qué no entendiste o qué te costó? ¿En qué pantalla fue?', 'fb_hint': 'Con tus palabras. No hace falta poner montos.',
           'fb_auto': 'Con tu mensaje va esta línea:', 'fb_auto_off': 'Quitar esta línea', 'fb_wa': 'Abrir WhatsApp', 'fb_copy': 'Copiar',
           'fb_copied': 'Copiado. Pegalo donde querás.', 'fb_empty': 'Escribí algo primero.', 'fb_day': 'día', 'fb_night': 'noche'},
    'en': {'fb_door': 'Tell us', 'fb_door_sub': 'Something unclear? Write to us.', 'fb_h': 'Tell us',
           'fb_q': "What didn't make sense, or what was hard? On which screen?", 'fb_hint': 'In your own words. No need to include amounts.',
           'fb_auto': 'This line goes with your message:', 'fb_auto_off': 'Remove this line', 'fb_wa': 'Open WhatsApp', 'fb_copy': 'Copy',
           'fb_copied': 'Copied. Paste it wherever you like.', 'fb_empty': 'Write something first.', 'fb_day': 'day', 'fb_night': 'night'}}
CAHT = {  # 6bk.3, «Textos nuevos (ES / EN)»
    'es': {'cah_ok': 'Vas bien: ya apartás {amt} al mes', 'cah_no': 'Este mes no alcanza para apartar', 'cah_no_go': 'Mirá Tu plata',
           'cah_done': 'Ya tenés tres meses de lo básico'},
    'en': {'cah_ok': "You're on track: you set aside {amt} a month", 'cah_no': 'Nothing left to set aside this month', 'cah_no_go': 'See Money',
           'cah_done': 'You already have three months of your essentials'}}
APP_V = '7.112'


def git(*a):
    return subprocess.run(['git', '-C', REPO, *a], capture_output=True, check=True).stdout


def arbol(ref, ruta):
    """{nombre: (tipo, hash)} de un directorio en un commit"""
    out = {}
    for ln in git('ls-tree', ref, ruta.rstrip('/') + '/').decode().splitlines():
        meta, nombre = ln.split('\t', 1)
        _, tipo, h = meta.split()
        out[os.path.basename(nombre)] = (tipo, h)
    return out


def armar_ref(dest, ruta='app'):
    """Copia app/ de la v7.111 en dest: lo que es igual en HEAD se enlaza, lo distinto (index.html, sw.js, guia.html, encuesta.html) se escribe"""
    viejo, nuevo = arbol(REF, ruta), arbol('HEAD', ruta)
    os.makedirs(dest, exist_ok=True)
    for n, (tp, h) in viejo.items():
        src = os.path.join(REPO, ruta, n)
        if nuevo.get(n) == (tp, h) and os.path.exists(src):
            os.symlink(src, os.path.join(dest, n))
        elif tp == 'tree':
            armar_ref(os.path.join(dest, n), ruta + '/' + n)
        else:
            open(os.path.join(dest, n), 'wb').write(git('show', f'{REF}:{ruta}/{n}'))


def servir(html_bytes, ref):
    d = tempfile.mkdtemp(prefix='igual7111-'); TMP.append(d)
    if ref:
        armar_ref(d)
    else:
        app = os.path.join(REPO, 'app')
        for n in os.listdir(app):
            if n != 'index.html':
                os.symlink(os.path.join(app, n), os.path.join(d, n))
    p = os.path.join(d, 'index.html')
    if os.path.islink(p): os.unlink(p)
    open(p, 'wb').write(html_bytes)

    class H(SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    s = socket.socket(); s.bind(('127.0.0.1', 0)); port = s.getsockname()[1]; s.close()
    srv = ThreadingHTTPServer(('127.0.0.1', port), functools.partial(H, directory=d))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f'http://127.0.0.1:{port}'


# ---------------------------------------------------------------- estados
def deuda(i, nm, tp, b, mn, due, apr=0, **k):
    d = {'id': i, 'onb': False, 'name': nm, 'type': tp, 'balance': b, 'apr': 0 if tp == 'cuotas' else apr, 'min': mn, 'due': due, 'ins': 0}
    d.update(k); return d


def pago(i, debt, date, total, **k):
    p = {'id': i, 'debt': debt, 'date': date, 'total': total, 'interest': 0, 'ins': 0}
    p.update(k); return p


def base(debts, pays, budget, lang='es', **k):
    e = {'lang': lang, 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': 'Ana', 'nameAsked': True, 'salary': 900000, 'hours': 173,
         'essentials': 400000, 'payday': 30, 'budget': budget, 'method': 'snowball', 'planDone': True, 'debts': debts,
         'fund': {'balance': 80000, 'monthly': 50000}, 'yearly': [], 'payments': pays, 'toured': True,
         'tips': {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True},
         'pro': {'on': False, 'g': [], 'q': {'on': False, 'a': 0}}}
    e.update(k); return e


def fijos():
    """(nombre, estado, día, con céntimos, enorme). Un estado que es texto es un ejemplo de la app: 'demo:<k>:<lang>'."""
    c2 = lambda a, b: [deuda('d2', 'Celular', 'cuotas', 1000, a, 5, n=10), deuda('d3', 'Tele', 'cuotas', 2000, b, 10, n=10)]
    T = '2026-10-28'
    pro_q = {'on': True, 'g': [], 'q': {'on': True, 'a': 400000}}
    t1 = deuda('t', 'Tarjeta', 'card', 300000, 15000, 20, 30)
    F = [
        ('spec_a_medias', base(c2(100.50, 200.50), [pago('k1', 'd2', '2026-10-05', 100.50), pago('k2', 'd3', '2026-10-06', 50.50)], 301, pro=pro_q), T, True),
        ('spec_todo_pagado', base(c2(100.50, 200.50), [pago('k1', 'd2', '2026-10-05', 100.50), pago('k2', 'd3', '2026-10-06', 50.50),
                                                       pago('k3', 'd3', '2026-10-20', 150)], 301), T, True),
        ('dos_cuotas_pagadas', base(c2(100.50, 200.50), [pago('k1', 'd2', '2026-10-05', 100.50), pago('k2', 'd3', '2026-10-06', 200.50)], 301, lang='en'), T, True),
        ('tres_cuotas_049', base([deuda(i, i.upper(), 'cuotas', 9000, 1000.49, 5 + k, n=9) for k, i in enumerate('abc')],
                                 [pago('k' + i, i, '2026-10-0' + str(5 + k), 1000.49) for k, i in enumerate('abc')], 3002), T, True),
        ('cuota_19732_32', base([deuda('d1', 'Tarjeta', 'card', 128.15, 109, 12, 30), deuda('d2', 'Cuota', 'cuotas', 276, 19732.32, 14, n=3)],
                                [pago('k1', 'd2', '2026-10-14', 19732.32), pago('k2', 'd1', '2026-10-12', 2493.15)], 19842), T, True),
        ('csv_ruido', base([deuda('d1', 'Préstamo', 'loan', 900000, 67089.25, 3, 24, ins=4500)],
                           [pago('k1', 'd1', '2026-10-03', 67089.25, interest=26250.12, ins=4500)], 67089.25 + 4500), T, True),
        ('sin_centimos_a_medias', base(c2(100, 200), [pago('k1', 'd2', '2026-10-05', 100), pago('k2', 'd3', '2026-10-06', 50)], 300, pro=pro_q), T, False),
        ('sin_centimos_todo', base(c2(100, 200), [pago('k1', 'd2', '2026-10-05', 100), pago('k2', 'd3', '2026-10-06', 200)], 300), T, False),
        ('hipoteca_23', base([deuda('h', 'Hipoteca', 'loan', 30000000, 260000, 1, 8.5, ins=15000)], [], 275000), T, False),
        ('no_baja', base([deuda('t', 'Tarjeta', 'card', 2000000, 5000, 10, 51.51)], [], 5000), T, False),
        ('sin_deudas_ni_pagos', base([], [], 0, fund={'balance': 0, 'monthly': 0}), T, False),
        ('solo_pagos_de_quitada', base([], [pago('k1', 'dx', '2026-10-05', 25000, interest=4000, name='Tarjeta vieja')], 0), T, False),
        ('dia_tip37', base([t1], [pago('k1', 't', '2026-11-03', 15000, interest=7500)], 40000, fund={'balance': 0, 'monthly': 0}), '2026-11-13', False),
        # 6bk.3: los tres motivos, con números propios
        ('ahorro_done', base([t1], [], 40000, fund={'balance': 1200000, 'monthly': 50000}), '2026-11-07', False),
        ('ahorro_ok', base([t1], [], 40000, fund={'balance': 80000, 'monthly': 100000}), '2026-11-07', False),
        ('ahorro_no', base([t1], [], 40000, salary=300000, fund={'balance': 0, 'monthly': 0}), '2026-11-07', False),
        ('ahorro_no_en', base([t1], [], 40000, lang='en', salary=300000, fund={'balance': 0, 'monthly': 0}), '2026-11-07', False),
        ('ahorro_sin_basico', base([t1], [], 40000, essentials=0), '2026-11-07', False),
        ('noche_dolares', base([deuda('t', 'Card', 'card', 3000.5, 120.25, 20, 30)], [pago('k1', 't', '2026-11-02', 120.25, interest=60.1)], 300,
                               lang='en', theme='dark', cur='$', salary=2500, essentials=1200, fund={'balance': 100, 'monthly': 50}), '2026-11-07', True),
        ('bienvenida', base([], [], 0, onboarded=False, planDone=False, toured=False, name='', nameAsked=False, fund={'balance': 0, 'monthly': 0}), '2026-11-07', False),
        # 6bk.5: montos de 10^15 o más, y uno justo abajo
        ('enorme_min_1e21', base([deuda('e', 'Enorme', 'card', 1e22, 1e21, 10, 30)], [], 1e21), T, False),
        ('enorme_saldo_2e15', base([deuda('e', 'Enorme', 'loan', 2e15 + .5, 5e12 + .25, 10, 12), t1], [pago('k1', 'e', '2026-10-10', 5e12 + .25)], 5e12 + 15000.25), T, True),
        ('enorme_salario', base([t1], [], 40000, salary=1e16, essentials=3e15, fund={'balance': 1e15, 'monthly': 2e15}), T, False),
        ('casi_1e15', base([deuda('e', 'Casi', 'loan', 999999999999999.5, 1e12 + .5, 10, 12)], [pago('k1', 'e', '2026-10-10', 1e12 + .5)], 1e12 + .5), T, True),
    ]
    out = [(n, s, d, c, n.startswith('enorme')) for n, s, d, c in F]
    for k in ('base', 'cards', 'small', 'house', 'tight', 'split', 'cuotas'):
        for lg in ('es', 'en'):
            out.append((f'ejemplo_{k}_{lg}', f'demo:{k}:{lg}', '2026-11-07', True, False))
    return out


def cen(rng, hi, p, con):
    v = rng.randint(0, hi)
    if con and rng.random() < p:
        v += rng.choice([.5, .4, .6, .49, .51, .05, .95, .3, .7, .15, .25, .75, .01, .99]) if rng.random() < .7 else rng.randint(1, 99) / 100
    return round(v, 2)


def azar(rng, dia, con):
    ym = dia[:7]; y, m, dd = int(dia[:4]), int(dia[5:7]), int(dia[8:10])
    pm_ = f'{y}-{m-1:02d}' if m > 1 else f'{y-1}-12'
    debts = []
    for i in range(rng.randint(1, 4)):
        tp = rng.choice(['card', 'loan', 'cuotas', 'cuotas', 'card'])
        bal = cen(rng, rng.choice([800, 5000, 60000, 400000]), .7, con)
        if rng.random() < .08: bal = 0
        if con and rng.random() < .05: bal = round(rng.randint(0, 99) / 100, 2)
        mn = max(1, cen(rng, rng.choice([300, 3000, 25000]), .7, con))
        d = deuda(f'd{i+1}', f'Deuda {i+1}', tp, bal, mn, rng.randint(1, 28), rng.choice([0, 18, 30, 42, 51.51]))
        if tp == 'loan' and rng.random() < .5: d['ins'] = cen(rng, 3000, .7, con)
        if tp == 'cuotas': d['n'] = rng.randint(1, 24)
        debts.append(d)
    ids = [d['id'] for d in debts]
    mins = sum(d['min'] + d['ins'] for d in debts)
    budget = round(mins + rng.choice([0, 0, rng.randint(0, 2000), rng.randint(0, 50000)]) + (rng.choice([0, .5, .4, .6]) if con and rng.random() < .3 else 0), 2)
    if rng.random() < .1: budget = round(mins * rng.random(), 2 if con else 0)
    pays = []
    for j in range(rng.randint(0, 7)):
        k = rng.random(); debt = rng.choice(ids)
        p = pago(f'p{j+1}', debt, f'{ym}-{rng.randint(1, dd):02d}', cen(rng, rng.choice([200, 3000, 30000]), .8, con))
        if rng.random() < .3: p['interest'] = round(p['total'] * rng.random() * .4, 2 if con else 0)
        if rng.random() < .15: p['ins'] = round(p['total'] * rng.random() * .1, 2 if con else 0)
        if k < .1: p['extra'] = True
        elif k < .2: p['debt'] = 'dx'; p['name'] = 'Tarjeta vieja'
        elif k < .27: p['date'] = f'{pm_}-{rng.randint(1, 28):02d}'
        elif k < .31 and dd < 28: p['date'] = f'{ym}-{rng.randint(dd + 1, 28):02d}'
        elif k < .40: p['all'] = 1
        elif k < .44:
            p['debt'] = 'onb0'; p['pre'] = True
            if rng.random() < .5: p['to'] = rng.choice(ids)
        elif k < .60: p['total'] = next(d['min'] for d in debts if d['id'] == debt)
        if con and rng.random() < .08: p['total'] = round(rng.randint(1, 49) / 100, 2)
        pays.append(p)
    pro_on = rng.random() < .35
    ess = rng.choice([0, 200000, 400000.5 if con else 400000])
    return base(debts, pays, budget, rng.choice(['es', 'en']), salary=rng.choice([450000, 900000, 652317.48 if con else 652317]),
                essentials=ess, payday=rng.choice([15, 30, 1, 28]),
                method=rng.choice(['snowball', 'avalanche']),
                fund={'balance': rng.choice([0, 80000, 1300000, ess * 3]), 'monthly': rng.choice([0, 50000, 12500, 100000])},
                yearly=[{'id': 'y1', 'name': 'Marchamo', 'amount': 210000, 'month': 12}] if rng.random() < .3 else [],
                theme=rng.choice(['light', 'light', 'light', 'dark']),
                pro={'on': pro_on, 'g': [], 'q': {'on': pro_on and rng.random() < .6, 'a': rng.choice([300000, 400000, 450000])}})


# ---------------------------------------------------------------- lo que se lee en la página
SEMBRAR = "(()=>{let s=7112;Math.random=()=>{s=(s*1103515245+12345)%2147483648;return s/2147483648;};})()"

CARGAR = r"""([key,json,demo])=>{try{closeSheet(true)}catch(e){};try{if(typeof setScr!=='undefined')setScr=null}catch(e){};
 localStorage.clear();localStorage.setItem(key,json);load();
 if(demo){S.lang=demo[1];loadDemo(demo[0]);save(true);}
 tab='today';render(true);
 return JSON.stringify(Object.keys(localStorage).sort().map(k=>[k,localStorage.getItem(k)]));}"""

LS = "()=>JSON.stringify(Object.keys(localStorage).sort().map(k=>[k,localStorage.getItem(k)]))"

LEER = r"""([wiAmt,xAmt,nueva])=>{
 const N=s=>(s||'').replace(/[   ]/g,' ').replace(/[ \t]+/g,' ').replace(/\n+/g,'\n').trim();
 const J=R=>JSON.stringify(R===undefined?null:R,(k,v)=>v===Infinity?'Inf':v===-Infinity?'-Inf':(typeof v==='number'&&isNaN(v))?'NaN':typeof v==='function'?'fn':v);
 const cerrar=()=>{try{closeSheet(true)}catch(e){}};
 const fuera=()=>{cerrar();try{if(setScr)setClose()}catch(e){};setScr=null;};
 const hoja=()=>{const s=document.getElementById('sheet');return s&&sheetOpen()?N(s.innerText):'(sin hoja)';};
 const ok=f=>{try{return J(f())}catch(e){return 'error:'+e.message}};
 const LSd=()=>JSON.stringify(Object.keys(localStorage).sort().map(k=>[k,localStorage.getItem(k)]));
 const mp=monthPayments();const P=plan();
 const out={M:J(monthParts()),sim:J(P),simO:ok(()=>simulate(S.debts,S.budget,S.method==='snowball'?'avalanche':'snowball')),
   pq:ok(()=>planEndQ(S.debts,S.budget,S.method,P,mp)),mvp:ok(()=>minVsPlan()),
   mp:J(mp.map(x=>({id:x.d.id,gone:!!x.d.gone,due:x.d.due,amount:x.amount,paid:x.paid?x.paid.id:null,paidTotal:x.paidTotal,part:x.part,target:x.target,clears:x.clears,plan:x.plan,all:!!x.all,rest:x.rest,fin:!!x.fin}))),
   free:ok(()=>freeCash()),left:ok(()=>leftNow()),quin:ok(()=>typeof proQuin==='function'?proQuin():null),G:ok(()=>bgState().G),
   sug:ok(()=>savSug()),nxt:ok(()=>savNext()),tabs:{},hojas:{},
   respaldo:{bandera:typeof window.HC_RESPALDO,SY:(()=>{try{return !!SY}catch(e){return 'x'}})()},
   appv:typeof APP_V==='undefined'?null:APP_V,shFb:typeof window.shFb,dark:isDark()};
 for(const tb of ['today','debts','savings','progress']){fuera();tab=tb;render(true);const v=document.getElementById('view');out.tabs[tb]=N(v?v.innerText:'');}
 tab='savings';render(true);out.pfQuin=(e=>e?N(e.innerText):null)(document.getElementById('pfQuin'));
 /* Ajustes: a pantalla completa (o la hoja, en la bienvenida). U4: la fila «Contanos» se revisa y se saca; nada más se saca */
 fuera();tab='today';render(true);shSettings();
 {const pant=!!setScr,cont=pant?document.getElementById('view'):document.getElementById('sheet');out.ajModo=pant?'pantalla':(sheetOpen()?'hoja':'nada');
  const fbs=cont?[...cont.querySelectorAll('[data-action="fb-sheet"]')]:[],rows=cont?cont.querySelector('.set-rows'):null,e=fbs[0];
  out.fb={n:fbs.length,enDoc:document.querySelectorAll('[data-action="fb-sheet"]').length,ultimo:!!(e&&rows&&rows.lastElementChild===e),
    trasMas:!!(e&&e.previousElementSibling&&e.previousElementSibling.dataset.action==='more'),
    texto:e?e.innerText.replace(/[\s›]+/g,''):null};
  if(nueva)fbs.forEach(x=>x.remove());
  out.tabs.ajustes=cont?N(cont.innerText):'';}
 fuera();
 /* las hojas */
 const SH=['shMonth','shPerDay','shQuin','shPays','shFundLog','shTotal','shAlbum','shInt','shMore','shCurrency','shBudget','shEss','shCuotas',
   'shSavNext','shWay','shWhy','shYrList','shIng','shPro','shInst','shCal','shName'];
 for(const f of SH){fuera();tab='today';render(true);if(typeof window[f]!=='function'){out.hojas[f]='(no hay)';continue;}
   try{window[f]();out.hojas[f]=hoja();}catch(e){out.hojas[f]='error:'+e.message;}}
 for(const d of S.debts.slice()){for(const f of ['shDebt','shHist']){fuera();try{window[f](d.id);out.hojas[f+'_'+d.id]=hoja();}catch(e){out.hojas[f+'_'+d.id]='error:'+e.message;}}}
 for(const y of (S.yearly||[]).slice()){fuera();try{shYearlyView(y.id);out.hojas['yr_'+y.id]=hoja();}catch(e){out.hojas['yr_'+y.id]='error:'+e.message;}}
 for(const k of ['add','use']){fuera();try{shFund(k);out.hojas['fund_'+k]=hoja();}catch(e){out.hojas['fund_'+k]='error:'+e.message;}}
 /* 6bk.3: la hoja de ahorro; #cahWhy se revisa y se saca */
 fuera();
 {let w=null;try{shAhorrar();const why=document.getElementById('cahWhy'),rws=document.getElementById('cahRows');
   if(why){const b=why.querySelector('button');w={n:document.querySelectorAll('#cahWhy').length,tras1:!!(rws&&why.parentElement===rws&&why.previousElementSibling===rws.firstElementChild),
     p:!!why.querySelector('p.cah-why'),texto:N(why.innerText),boton:b?{action:b.dataset.action||null,tab:b.dataset.tab||null,scroll:b.dataset.scroll||null}:null};
     if(nueva)why.remove();}
   out.hojas.shAhorrar=hoja();}catch(e){out.hojas.shAhorrar='error:'+e.message;}
  out.cahWhy=w;}
 {const e=S.essentials,f=S.fund.balance,p=monthParts(),m=p.fund>0?p.fund:0;let r;
  if(!(e>0))r='sin_basico';else if(f>=3*e-.005)r='done';else{const U=(S.cur||'₡')==='₡'?1000:1,D=leftNow()+m,B=Math.ceil(p.ess/6/U)*U,
    T=Math.floor(Math.max(0,D)*.5/U)*U,Sg=Math.min(B,T);r=Sg<U?'no':m>=Sg?'ok':'sugiere';}
  out.motivo=r;out.mAmt=money(m);}
 for(const k of ['extra','raise','surprise']){fuera();shWhatIf(k);const f=document.getElementById('wAmt');
   if(f){f.value=k==='raise'?'10':String(wiAmt);f.dispatchEvent(new Event('input',{bubbles:true}));}
   out.hojas['wi_'+k]=hoja();}
 fuera();
 if(S.debts.some(d=>d.balance>.005)){shExtra();const f=document.getElementById('xAmt');
   if(f){const tot=S.debts.reduce((a,d)=>a+Math.max(0,d.balance),0),d=S.debts.find(x=>x.id===document.getElementById('xDebt').value),b=d?d.balance:0;
     f.value=(b+(tot-b)*xAmt[0]+xAmt[1]).toFixed(2);f.dispatchEvent(new Event('input',{bubbles:true}));}
   const xp=document.getElementById('xPrev');out.xprev=xp?N(xp.innerText):null;out.hojas.extra=hoja();}
 fuera();
 /* 6bk.4: el CSV, en filas; la columna Capital también redondeada al céntimo (Math.round(x*100)/100) para la referencia */
 {let s='';try{s=csv();}catch(e){s='error:'+e.message;}out.csv=s;
  const R=[];let row=[],fl='',q=false;for(let i=0;i<s.length;i++){const c=s[i];if(q){if(c==='"'){if(s[i+1]==='"'){fl+='"';i++;}else q=false;}else fl+=c;}
    else if(c==='"')q=true;else if(c===','){row.push(fl);fl='';}else if(c==='\n'){row.push(fl);R.push(row);row=[];fl='';}else fl+=c;}
  row.push(fl);R.push(row);out.csvFilas=R;out.csvCap=R.map((r,i)=>i&&r.length>5?String(Math.round(Number(r[5])*100)/100):null);}
 out.ics=ok(()=>remindersICS());
 out.lsHojas=LSd();
 fuera();tab='today';render(true);
 return out;}"""

CONTANOS = r"""()=>{try{closeSheet(true)}catch(e){};setScr=null;tab='today';render(true);shSettings();
 const b=document.querySelector('[data-action="fb-sheet"]');if(!b)return null;b.click();
 const h=document.querySelector('#sheet h3'),l=document.getElementById('fbLine');
 const r={h3:h?h.textContent.trim():null,linea:l?l.textContent:null,ta:!!document.querySelector('#sheet textarea#fbTxt[maxlength="1000"]'),
   w:innerWidth,h:innerHeight,dark:isDark()};
 try{closeSheet(true)}catch(e){};try{if(setScr)setClose()}catch(e){};setScr=null;tab='today';render(true);return r;}"""

TOCAR_NO = r"""async()=>{try{closeSheet(true)}catch(e){};setScr=null;tab='today';render(true);shAhorrar();const b=document.querySelector('#cahWhy button');
 if(!b)return {boton:false};b.click();await new Promise(r=>setTimeout(r,700));
 return {boton:true,tab,hoja:sheetOpen(),mnTop:!!document.getElementById('mnTop')};}"""


async def acciones(pg, ch):
    out = []
    if await pg.evaluate("()=>monthPayments().length>0"):
        await pg.evaluate("()=>{try{closeSheet(true)}catch(e){};setScr=null;shMonth()}"); await pg.wait_for_timeout(120)
        if await pg.locator('#mpPay').count():
            await pg.click('#mpPay'); await pg.wait_for_timeout(150)
            b = pg.locator('[data-action="pay-confirm"]')
            if await b.count():
                await b.first.click(); await pg.wait_for_timeout(200)
                pa = pg.locator('[data-action="pay-all"]')
                if await pa.count():
                    await pa.nth(ch[0]).click(); await pg.wait_for_timeout(150)
        await pg.wait_for_timeout(1300)   # los logros se anotan después (setTimeout)
        out.append(await pg.evaluate(LS))
    if await pg.evaluate("()=>S.debts.some(d=>d.balance>.005)"):
        await pg.evaluate("()=>{try{closeSheet(true)}catch(e){};setScr=null;shExtra()}"); await pg.wait_for_timeout(150)
        tot = await pg.evaluate("()=>S.debts.reduce((a,d)=>a+Math.max(0,d.balance),0)")
        bal = await pg.evaluate("()=>{const d=S.debts.find(x=>x.id===document.getElementById('xDebt').value);return d?d.balance:0}")
        await pg.fill('#xAmt', f'{round(bal + (tot - bal) * ch[1] + ch[2], 2):.2f}'); await pg.wait_for_timeout(120)
        bt = pg.locator('#xBtn')
        if await bt.count() and await bt.is_enabled():
            await bt.click()
        await pg.wait_for_timeout(1300)
        out.append(await pg.evaluate(LS))
        out.append(await pg.evaluate("()=>{const v=document.getElementById('view');return v?v.innerText:''}"))
    return out


def primera_dif(a, b):
    if a == b: return None
    a, b = str(a), str(b); i = 0
    while i < min(len(a), len(b)) and a[i] == b[i]: i += 1
    return {'nueva': a[max(0, i - 60):i + 80], 'v7111': b[max(0, i - 60):i + 80]}


def csv_q(rows):
    return '\n'.join(','.join('"' + v.replace('"', '""') + '"' for v in r) for r in rows)


def csv_esperado(b):
    """El CSV de la v7.111 con «Capital» al céntimo (6bk.4); lo demás, igual"""
    if b['csv'].startswith('error:'): return b['csv']
    filas = [list(r) for r in b['csvFilas']]
    for i, r in enumerate(filas):
        if i and len(r) > 5 and b['csvCap'][i] is not None: r[5] = b['csvCap'][i]
    return csv_q(filas)


def revisar_cah(a, b, lang):
    """6bk.3, exacto: lo que dice la regla del spec contra lo que muestra la v7.112; la v7.111 no tiene #cahWhy"""
    mal = []
    w, r = a['cahWhy'], a['motivo']
    if b['cahWhy'] is not None: mal.append('la v7.111 tiene #cahWhy')
    T = CAHT.get(lang, CAHT['es'])
    if r in ('sugiere', 'sin_basico'):
        if w is not None: mal.append(f'#cahWhy con motivo {r}')
        return mal
    if w is None: return mal + [f'falta #cahWhy (motivo {r})']
    if w['n'] != 1: mal.append('#cahWhy repetido')
    if not w['tras1']: mal.append('#cahWhy no va justo después de la fila 1')
    if r == 'done':
        if not (w['p'] and w['boton'] is None and w['texto'] == T['cah_done']): mal.append({'done': w, 'espera': T['cah_done']})
    elif r == 'ok':
        esp = T['cah_ok'].replace('{amt}', a['mAmt'])
        if not (w['p'] and w['boton'] is None and w['texto'] == esp): mal.append({'ok': w, 'espera': esp})
    elif r == 'no':
        esp = (T['cah_no'] + T['cah_no_go'] + '›').replace(' ', '')
        got = ''.join(w['texto'].split())
        if not (w['boton'] == {'action': 'tab', 'tab': 'savings', 'scroll': 'mnTop'} and got == esp and not w['p']):
            mal.append({'no': w, 'espera': esp})
    return mal


def revisar_diccionario(dn, dv):
    malo = {}
    for lg in ('es', 'en'):
        a, b = dn.get(lg, {}), dv.get(lg, {})
        esperadas = dict(FB[lg], **CAHT[lg])
        mas, menos = set(a) - set(b), set(b) - set(a)
        cambia = sorted(k for k in set(a) & set(b) if a[k] != b[k])
        texto_mal = {k: {'app': a.get(k), 'spec': v} for k, v in esperadas.items() if a.get(k) != v}
        if mas != set(esperadas) or menos or cambia or texto_mal:
            malo[lg] = {'agregadas_de_mas': sorted(mas - set(esperadas)), 'faltan': sorted(set(esperadas) - mas), 'quitadas': sorted(menos),
                        'cambiadas': cambia, 'texto_distinto_del_spec': texto_mal}
    return malo


def revisar_sw():
    nuevo = open(os.path.join(os.path.dirname(HTML), 'sw.js'), encoding='utf-8').read() if os.path.exists(os.path.join(os.path.dirname(HTML), 'sw.js')) \
        else open(os.path.join(REPO, 'app', 'sw.js'), encoding='utf-8').read()
    viejo = git('show', REF + ':app/sw.js').decode()
    return f"const CACHE='homecoming-v{APP_V}';" in nuevo and viejo.count('homecoming-v7.111') == 1 and nuevo == viejo.replace('homecoming-v7.111', f'homecoming-v{APP_V}')


async def abrir(br, h, ref, nm, primero):
    b = servir(h, ref)
    ctx = await br.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica',
                               reduced_motion='reduce', locale='es-CR')
    await ctx.add_init_script(SEMBRAR)
    pg = await ctx.new_page()
    pg.on('pageerror', lambda e, nm=nm: ERRS.append((nm, 'pageerror: ' + str(e)[:200])))
    pg.on('console', lambda m, nm=nm: ERRS.append((nm, 'console: ' + m.text[:200])) if m.type == 'error' and 'favicon' not in (m.location or {}).get('url', '') and '404' not in m.text else None)
    await pg.clock.set_fixed_time(DIAS[0] + 'T10:00:00-06:00')
    await pg.goto(b + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>localStorage.setItem(k,v)", [KEY, json.dumps(primero)])
    await pg.goto(b + '/index.html')
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await pg.wait_for_timeout(800)
    return pg


async def cargar(pg, st, dia, F0):
    await pg.clock.set_fixed_time(dia + 'T10:00:00-06:00')
    await pg.evaluate(SEMBRAR)
    if isinstance(st, str):
        _, k, lg = st.split(':')
        return await pg.evaluate(CARGAR, [KEY, json.dumps(F0, ensure_ascii=False), [k, lg]])
    return await pg.evaluate(CARGAR, [KEY, json.dumps(st, ensure_ascii=False), None])


async def cargar_leer(pg, st, dia, wiAmt, xAmt, nueva, F0):
    ls0 = await cargar(pg, st, dia, F0)
    await pg.evaluate(SEMBRAR)
    return {'ls0': ls0, **(await pg.evaluate(LEER, [wiAmt, xAmt, nueva]))}


def comparar(a, b):
    """dif de todo lo que no está en la lista de 6bk y U4"""
    dif, pant = {}, None
    for c in ('ls0', 'M', 'sim', 'simO', 'pq', 'mvp', 'mp', 'free', 'left', 'quin', 'G', 'sug', 'nxt', 'pfQuin', 'ics', 'lsHojas', 'xprev', 'ajModo', 'dark'):
        x = primera_dif(a.get(c), b.get(c))
        if x: dif[c] = x
    for grupo in ('tabs', 'hojas'):
        for t in sorted(set(a[grupo]) | set(b[grupo])):
            x = primera_dif(a[grupo].get(t), b[grupo].get(t))
            if x:
                dif[grupo[:-1] + '_' + t] = x
                if pant is None: pant = {'que': t, 'nueva': (a[grupo].get(t) or '')[:2500], 'v7111': (b[grupo].get(t) or '')[:2500]}
    esp = csv_esperado(b)
    if a['csv'] != esp: dif['csv'] = primera_dif(a['csv'], esp)
    return dif, pant


async def main():
    nuevo = open(HTML, 'rb').read()
    viejo_crudo = git('show', REF + ':app/index.html')
    vs = viejo_crudo.decode('utf-8')
    assert vs.count(CENTS_VIEJO) == 1, 'la v7.111 no tiene cents() como se esperaba'
    viejo = vs.replace(CENTS_VIEJO, CENTS_SPEC).encode('utf-8')
    rng = random.Random(SEMILLA)
    F = fijos(); nf = len(F)
    casos = list(F)
    for i in range(N):
        dia = DIAS[i % len(DIAS)]; con = (i % 4) != 3
        casos.append((f'azar{i}', azar(rng, dia, con), dia, con, False))
    F0 = F[0][1]
    R = {'resumen': 'igual7111', 'html': HTML, 'ref': REF, 'semilla': SEMILLA, 'casos': 0, 'acciones': 0, 'hojas_leidas': 0,
         'contanos_visto': 0, 'contanos_hoja': 0, 'cah': {'done': 0, 'ok': 0, 'no': 0, 'sugiere': 0, 'sin_basico': 0}, 'cah_no_tocado': 0,
         'csv_ruido_quitado': 0, 'enormes': 0, 'enormes_distintos_sin_6bk5': 0, 'quincena_vista': 0, 'noche': 0, 'bienvenida_ajustes_hoja': 0,
         'fallan': []}
    pantalla = None
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CHROME)
        pgs = [await abrir(br, nuevo, False, 'nueva', F0), await abrir(br, viejo, True, 'v7.111', F0)]
        pg_cruda = await abrir(br, viejo_crudo, True, 'v7.111 sin 6bk.5', F0)
        dic = [json.loads(await pg.evaluate("()=>JSON.stringify({es:I18N.es,en:I18N.en})")) for pg in pgs]
        R['diccionario_malo'] = revisar_diccionario(*dic)
        R['sw_solo_cache'] = revisar_sw()
        for k, (nom, st, dia, con, enorme) in enumerate(casos):
            R['casos'] += 1
            wiAmt = [300000, 150000.5 if con else 150000, 1000][k % 3]
            xAmt = [(k * 37 % 100) / 100, ([0, .5, .3, .7, .01] if con else [0, 1, 2, 7, 13])[k % 5]]
            a = await cargar_leer(pgs[0], st, dia, wiAmt, xAmt, True, F0)
            b = await cargar_leer(pgs[1], st, dia, wiAmt, xAmt, False, F0)
            R['hojas_leidas'] += len(a['hojas'])
            lang = await pgs[0].evaluate("()=>S.lang")
            dif, pant = comparar(a, b)
            # 6bk.1: sin respaldo
            if a['respaldo'] != {'bandera': 'undefined', 'SY': False} or b['respaldo'] != {'bandera': 'undefined', 'SY': False}:
                dif['respaldo_prendido'] = {'nueva': a['respaldo'], 'v7111': b['respaldo']}
            # U4: la fila, APP_V, shFb
            fa, fb_ = a['fb'], b['fb']
            okf = fa['n'] == 1 and fa['enDoc'] == 1 and fa['ultimo'] and fa['trasMas'] and fa['texto'] == ''.join((FB[lang]['fb_door'] + FB[lang]['fb_door_sub']).split())
            okf = okf and fb_['n'] == 0 and fb_['enDoc'] == 0 and a['appv'] == APP_V and b['appv'] is None and a['shFb'] == 'function' and b['shFb'] == 'undefined'
            if okf: R['contanos_visto'] += 1
            else: dif['contanos_fila'] = {'nueva': fa, 'v7111': fb_, 'appv': [a['appv'], b['appv']], 'shFb': [a['shFb'], b['shFb']]}
            if a['ajModo'] == 'hoja': R['bienvenida_ajustes_hoja'] += 1
            # 6bk.3
            R['cah'][a['motivo']] = R['cah'].get(a['motivo'], 0) + 1
            mc = revisar_cah(a, b, lang)
            if a['motivo'] != b['motivo']: mc.append({'motivo': [a['motivo'], b['motivo']]})
            if mc: dif['ahorro_6bk3'] = mc
            # 6bk.4: contador de ruido quitado
            if a['csv'] != b['csv'] and 'csv' not in dif: R['csv_ruido_quitado'] += 1
            if a['quin'] not in ('null', None): R['quincena_vista'] += 1
            if a['dark']: R['noche'] += 1
            # 6bk.5: control con la v7.111 sin el cambio
            if enorme:
                R['enormes'] += 1
                c = await cargar_leer(pg_cruda, st, dia, wiAmt, xAmt, False, F0)
                dc, _ = comparar(a, c)
                if dc: R['enormes_distintos_sin_6bk5'] += 1
            # Contanos: la hoja (en los fijos)
            if k < nf:
                h = await pgs[0].evaluate(CONTANOS)
                esp = f"Homecoming {APP_V} · 390 × 844 · {FB[lang]['fb_night' if h and h['dark'] else 'fb_day']}" if h else None
                if h and h['h3'] == FB[lang]['fb_h'] and h['ta'] and h['linea'] == esp: R['contanos_hoja'] += 1
                else: dif['contanos_hoja'] = {'leido': h, 'espera': esp}
            # guardado después de tocar
            if k < nf or k % ACC == 0:
                R['acciones'] += 1
                A = []
                ch = [k % 2, (k * 53 % 100) / 100, ([0, .5, .3, .7, .01] if con else [0, 1, 3])[k % (5 if con else 3)]]
                for pg in pgs:
                    await pg.evaluate(SEMBRAR)
                    A.append(await acciones(pg, ch))
                if A[0] != A[1]:
                    dif['despues_de_tocar'] = primera_dif(A[0], A[1])
            # 6bk.3: el botón «no» lleva a Tu plata
            if a['motivo'] == 'no' and R['cah_no_tocado'] < 8 and a['cahWhy']:
                await cargar(pgs[0], st, dia, F0)   # el estado otra vez (los toques de arriba lo cambiaron)
                tq = await pgs[0].evaluate(TOCAR_NO)
                if tq == {'boton': True, 'tab': 'savings', 'hoja': False, 'mnTop': True}: R['cah_no_tocado'] += 1
                else: dif['ahorro_no_boton'] = tq
            if dif:
                R['fallan'].append({'caso': nom, 'dia': dia, 'centimos': con, 'que': dif, 'estado': st if len(R['fallan']) < 3 else None})
                if pantalla is None and pant: pantalla = {'caso': nom, **pant}
        await br.close()
    for d in TMP: shutil.rmtree(d, True)
    R['errores_consola'] = ERRS[:10]
    R['ok_todo_igual'] = not R['fallan']
    R['ok_sin_errores'] = not ERRS
    R['ok_diccionario'] = not R['diccionario_malo']
    R['ok_sw'] = R['sw_solo_cache']
    R['ok_controles'] = (R['contanos_visto'] == R['casos'] and R['contanos_hoja'] == nf and all(R['cah'][x] > 0 for x in ('done', 'ok', 'no', 'sugiere', 'sin_basico'))
                         and R['cah_no_tocado'] > 0 and R['csv_ruido_quitado'] > 0 and R['enormes'] > 0 and R['enormes_distintos_sin_6bk5'] > 0
                         and R['quincena_vista'] > 0 and R['acciones'] > 0 and R['noche'] > 0 and R['bienvenida_ajustes_hoja'] > 0)
    R['fallan_n'] = len(R['fallan']); R['fallan'] = R['fallan'][:12]
    R['pantalla_del_primero'] = pantalla
    R['pasa'] = R['ok_todo_igual'] and R['ok_sin_errores'] and R['ok_diccionario'] and R['ok_sw'] and R['ok_controles']
    print(json.dumps(R, ensure_ascii=False, indent=1))
    assert R['pasa'], 'igual7111 falla: %d estados distintos de la v7.111 (el primero: %s); diccionario %s; sw %s; controles %s; errores %d' % (
        R['fallan_n'], R['fallan'][0]['caso'] if R['fallan'] else '-', 'bien' if R['ok_diccionario'] else 'MAL',
        'bien' if R['ok_sw'] else 'MAL', 'bien' if R['ok_controles'] else 'MAL', len(ERRS))


if __name__ == '__main__':
    asyncio.run(main())
