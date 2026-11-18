"""v7113/igual7113.py · la v7.114 muestra lo mismo que la v7.113 (8d9642f6), salvo lo aprobado en 6bn (el aguinaldo). Regresión.

Regla 12: la escribió un agente que no construyó la v7.114, desde el spec (sección 6bn: 6bn.1, 6bn.2, 6bn.3, 6bn.5, 6bn.7, 6bn.8, 6bn.9), sobre el molde
de v7113/igual7112.py. Las cuentas de abajo (P_*_SPEC) se escribieron del texto del spec, no del código de la v7.114.

La referencia es `git show 8d9642f6:app/index.html` (la v7.113), servida con los archivos de app/ de esa versión. Las dos páginas, en el mismo navegador,
con el mismo estado, el mismo reloj y el mismo Math.random. A la referencia se le ponen, con el JS del spec, los cambios de 6bn, y después se exige
igualdad total con la página nueva. Lo que se parchea en la referencia:
  · 6bn.1, 6bn.5, 6bn.7 (aguiParts): ahorro = redondeo(mín(máx(0, cents(3 × lo básico − ahorro)), redondeo(A / 2))); resto = A − ahorro; tope = redondeo(resto × 7 / 10)
    con enteros (⌊(resto × 7 + 5) / 10⌋); deuda = mín(redondeo(saldo), tope, wiNeed(deuda)); «Para vos» = resto − deuda. La deuda es la de siempre (extraTarget() || targetDebt()).
  · 6bn.2 (wiNeed): con su fila de este mes, un resto menor que ₡1 cuenta 0.
  · 6bn.3 (el paso «Tu aguinaldo»): tocarlo ya no pone el año de hoy a un monto de otro año.
  · 6bn.8 b (Wilmer «q», 11 nov 14:30:34Z; reemplaza a 6bn.8, «va primero»): del 1 nov al 20 dic el paso del aguinaldo va después de los pasos urgentes («no cubre» y
    «Armá tu plan») y antes de los demás; Hoy pinta el primer paso y, si ese no es el del aguinaldo y el del aguinaldo está en la lista, también el del aguinaldo debajo.
  · 6bn.9 («Lo que sobra»): la referencia no lo tiene. De la página nueva se quita el control (`.ing-pick`) antes de comparar el texto, y se comprueba aparte contra
    la cuenta del spec (sobra = tope − deuda; falta = redondeo(máx(0, cents(3 × lo básico − ahorro))) − ahorro sugerido; sale si las dos son > 0; el monto del rótulo
    es mín(sobra, falta); dos botones de 44 px o más, «Para vos» marcado). Tocar «A tu ahorro» mueve exactamente mín(sobra, falta) de «Para vos» al ahorro, guarda
    S.aguiSobra = 'fund' y no toca nada más; tocar «Para vos» lo deshace. S.aguiSobra no está en SH_KEYS.
  · el diccionario: una clave nueva por idioma, ing_sug_left («Podés ahorrar» / «You can save»; antes «Lo que sobra» / «The rest»); nada más.
  · APP_V y el caché de sw.js: solo esa palabra (la nueva puede ser 7.113, 7.114 o 7.115).
  · v7.115 (12 nov): además, la clave `paid_on_m` con el texto del spec 6bt.1; nada más.
  · v7.116 (14 nov): APP_V 7.116 y caché homecoming-v7.116 (regla 3, commit 09759673), y lo de v7116/permitido7116.py, cada permiso con su sección del spec:
    parches de la referencia de 6bx.2, 6bz.2, 6bu.8, 6bw.4, 6bu.9, 6bu.17, 6bu.21 a 6bu.23, 6bv.2 y 6bx.4; `achWait` en lo guardado (6bx.5 c); las claves de 6bu.11, 6cc.3
    y 6bw.4 con el texto del spec. Por 6bx.4, en la bienvenida Ajustes no abre: el control cuenta «nada» (bienvenida_ajustes_nada) y Contanos no se alcanza
    desde ahí (contanos_6bx4). IGUAL116_SIN=parche deja uno fuera (la prueba tiene que fallar).
    · spec 6bu.9 con 116-Q56, 116-Q57 y 116-Q58 (16 nov, permitido7116 F): el renglón «Con ese monto pagás todas tus deudas de una vez.» del paso 2 ya no se
      compara con la referencia (que sigue con la regla de 116-Q12): se quita de las dos y se comprueba en la pantalla de la nueva, como bu_todo t16: sale si
      y solo si el campo se cambió, hay algo que pagar (con ₡0 no queda todo en cero, 116-Q58) y con S.budget = piso(mínimos + lo de más) Tu plan dice
      «Terminás todo este mes.» y cada fila no quitada de #splitCard queda en cero, está pagada o no tiene saldo. aviso_p2 cuenta cada caso.
Todo lo demás se compara (como en igual7112): plan(), simulate(), planEndQ(), minVsPlan(), monthParts(), monthPayments(), freeCash(), leftNow(), savSug(),
savNext(); Hoy, Deudas, Tu plata, Progreso y Ajustes enteros; las hojas, ¿Y si…?, el pago extra, el CSV y el .ics; todo localStorage al cargar, después de abrir las
hojas, después de «Ya pagué» y de un pago extra, y después de tocar el paso «Tu aguinaldo» (con «Atrás»).
Estados: fijos (los de igual7112, más los de 6bn: el ejemplo de 6bn.9, el empate de 6bn.1, los dos de 6bn.5, la tabla de tasas de 6bn.2, el monto de otro año de 6bn.3,
el paso de noviembre y diciembre) y IGUAL7113_N (150) al azar con semilla fija (IGUAL7113_SEMILLA, 7114), con aguinaldo y fechas de octubre a diciembre. Las cifras del spec se
exigen exactas en los fijos (ESP). Cualquier otra diferencia, aunque sea ₡1 o una letra, hace fallar la prueba.
Control: contra la referencia SIN los parches de 6bn, algo tiene que dar distinto en cada punto (el tope, las cuentas a céntimos, wiNeed, el orden del paso, el toque del
paso); si no, ese punto no se estaría probando. Falla con c9643d7c (tiene 6bn.1, .2, .3 y .5, pero no el tope de 6bn.7, el orden de 6bn.8 ni «Lo que sobra» de 6bn.9).

v7.114 entera (puesta al día el 11 nov, con la integración): la app trae además lo aprobado en 6bq, 6bp, 6bo y 6n.8 c. Cada permiso está en
v7114/permitido7114.py con su sección del spec, y se comprueba exacto:
  · la referencia lleva además los parches de spec 6bq.5b 1 (M1: «Tus deudas» solo en lista, sin carrusel ni «Ver todas en lista»), spec 6bq.5b 2 (M2: Hoy con 2
    cajitas) y spec 6bq.2 (L: sin deudas no hay «Tu próximo pago»). Lo de 6bq.5b 3 a 6 (el sol, la caja del consejo, los dibujos) no es texto: no se parchea.
  · de la página nueva se leen aparte y se quitan «¿Te pagan el 30?» (spec 6bo.8 b: solo con el PRO, el 30 y sin contestar; en Hoy y en Tu plata) y la tarjeta
    «¿Ya pagaste?» (spec 6bo.1, 6bo.2, 6bo.9; el monto de cada fila del mes de hoy es el de «Pagos de este mes», 6bo.4 regla 1).
  · en lo guardado y en los números, el campo `color` de cada deuda (spec 6bp.1 reglas 1 y 5, 6bp.4 punto 1: entero de 0 a 11); en la hoja de cada deuda, la fila
    «Color» (spec 6bp.1 regla 6); `dh_zero` con el espacio que no parte (spec 6n.8 c); el día de pago en el borrador de la bienvenida (spec 6bo.8 a punto 5).
  · el diccionario: solo las claves de permitido7114.TEXTOS con el texto del spec (dcol_* 6bp.2 y 6bp.4; yp_* y pd30_q 6bo; ing_sug_left 6bn.9; dh_zero 6n.8 c).
    `save_fail` en inglés NO se permite: el spec 6bq.1 dice «el inglés va con foto para su sí». La prueba falla por esa clave hasta que Wilmer la apruebe.
  · control: contra la referencia SIN los parches de 6bq (uno de cada IGUAL7113_CTRL6BQ estados), Deudas y Hoy tienen que dar distinto.

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python v7113/igual7113.py                                   (../app contra la v7.113)
  APP=/ruta/a/app python v7113/igual7113.py                   (otra carpeta o index.html)
  IGUAL7113_N=40 python v7113/igual7113.py                    (menos estados al azar)
JSON de resumen al final y assert. Solo Chromium; no comprobado en iPhone ni en WebKit.
"""
import asyncio, copy, functools, json, os, random, re, shutil, socket, subprocess, sys, tempfile, threading
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v7114'))
import permitido7114 as P  # noqa: E402  (lo aprobado en 6bq, 6bp, 6bo y 6n.8 c, con su sección del spec)
sys.path.insert(0, os.path.join(AQUI, '..', 'v7116'))
import permitido7116 as Q  # noqa: E402  (lo aprobado en la v7.116, con su sección del spec)
REPO = os.path.abspath(os.path.join(AQUI, '..', '..'))
_h = os.environ.get('IGUAL7113_HTML') or os.environ.get('APP') or os.path.join(REPO, 'app', 'index.html')
HTML = os.path.join(_h, 'index.html') if os.path.isdir(_h) else os.path.abspath(_h)
REF = '8d9642f6'   # la v7.113
_CH = '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
CHROME = os.environ.get('CHROME') or (_CH if os.path.exists(_CH) else None)
KEY = 'homecoming.v7.proto'
SEMILLA = int(os.environ.get('IGUAL7113_SEMILLA', '7114'))
N = int(os.environ.get('IGUAL7113_N', '150'))
ACC = int(os.environ.get('IGUAL7113_ACC', '8'))
CTRL6BQ = int(os.environ.get('IGUAL7113_CTRL6BQ', '8'))   # el control contra la referencia sin los parches de 6bq: uno de cada CTRL6BQ
CTRL = int(os.environ.get('IGUAL7113_CTRL', '2'))   # el control contra la referencia sin parches se corre en todos los fijos y en uno de cada CTRL
DIAS = ['2026-11-06', '2026-12-05', '2026-11-13', '2026-12-21', '2026-10-28', '2026-11-20', '2026-12-20', '2026-11-01', '2026-10-16', '2026-12-31']
ERRS, TMP = [], []
APP_V_REF = '7.113'
VERSIONES_NUEVAS = ('7.113', '7.114', '7.115', '7.116')   # 7.116: regla 3 de CLAUDE.md (commit 09759673)
# Puesta al día (12 nov) · v7.115: regla 3 de CLAUDE.md (APP_V 7.115 y caché homecoming-v7.115, commit ec800975) y spec 6bt.1 (V-1): la única clave nueva del
# diccionario es `paid_on_m`, con el texto del spec en los dos idiomas. Nada más se permite: una fila pagada que diga el mes («pagado el 15 nov.») sigue haciendo
# fallar la prueba si un estado la muestra. FALLAS=archivo guarda todos los estados distintos (la salida trae solo 12).
P.TEXTOS = dict(P.TEXTOS, paid_on_m=('pagado el {day} {month}', 'paid on {month} {day}', '6bt.1'))
P.TEXTOS = dict(P.TEXTOS, **Q.TEXTOS)   # v7.116 · spec 6bu.11, 6cc.3 (116-Q53) y 6bw.4: las claves nuevas o cambiadas, con el texto del spec

# ---------------------------------------------------------------- lo que dice el spec de 6bn (se escribe aquí desde el texto, no se copia del código)
# aguiParts de la referencia: 6bn.1 (enteros), 6bn.5 (cents antes de redondear), 6bn.7 (el tope «lo que falta» = wiNeed). igCalc() además da lo de 6bn.9.
G_VIEJO_INICIO = "function aguiParts(){"
G_SPEC = (
    "function igCalc(){if(!aguiOk())return null;const pl={};monthPayments().forEach(x=>{pl[x.d.id]=x;});"
    "const A=Math.round(S.aguinaldo),falta3=Math.max(0,cents(S.essentials*3-S.fund.balance)),toFund=Math.round(Math.min(falta3,Math.round(A/2))),rest=A-toFund,"
    "tg=extraTarget()||targetDebt(),tope=Math.floor((rest*7+5)/10),toDebt=tg?Math.min(Math.round(tg.balance),tope,wiNeed(tg,pl)):0,"
    "sobra=tope-toDebt,faltaAh=Math.round(falta3)-toFund,pasa=Math.min(sobra,faltaAh);"
    "return {A,toFund,rest,tg,tope,toDebt,you:rest-toDebt,sobra,faltaAh,pick:sobra>0&&faltaAh>0,pasa,"
    "topeMuerde:!!tg&&toDebt<Math.min(Math.round(tg.balance),tope)};}"
    "function aguiParts(){const c=igCalc();return c?{A:c.A,toFund:c.toFund,toDebt:c.toDebt,you:c.you,tg:c.tg}:null;} /* igual7113: 6bn.1, .5 y .7 desde el spec */")
# 6bn.2: con su fila de este mes, un resto menor que 1 cuenta 0
W_VIEJO = "return x&&x.paid?Math.ceil(d.balance):Math.max(0,Math.ceil(cents(d.balance+int+ins-(x?x.amount:0))-.005));}"
W_SPEC = ("if(x&&x.paid)return Math.ceil(d.balance);const rr=cents(d.balance+int+ins-(x?x.amount:0));if(x&&rr<1)return 0;return Math.max(0,Math.ceil(rr-.005));}"
          " /* igual7113: 6bn.2 desde el spec */")
# spec 6bn.8 b (reemplaza a 6bn.8, que decía «va primero» y era L.unshift): el paso del aguinaldo va después de los urgentes (under y plan, que la lista ya trae al
# principio y en ese orden) y antes de los demás; y Hoy pinta el primer paso y, si ese no es el del aguinaldo, también el del aguinaldo debajo (01 y 02)
S_VIEJO = "L.push({k:'agui',"
S_SPEC = "L.splice(L.filter(s=>s.k==='under'||s.k==='plan').length,0,{k:'agui',"
H_VIEJO = "const L=stepsList().slice(0,1);if(!L.length)return '';"
H_SPEC = ("const L0=stepsList(),L=L0.slice(0,1);if(L.length&&L[0].k!=='agui'){const g=L0.find(s=>s.k==='agui');if(g)L.push(g);}if(!L.length)return '';"
          " /* igual7113: 6bn.8 b desde el spec */")
# 6bn.3: tocar el paso no cuenta el monto de otro año como de este año
T_VIEJO = "if(S.aguinaldo>0){S.aguiYear=today().getFullYear();save();render(true);}"
T_SPEC = "/* igual7113: 6bn.3, el toque no guarda el año */"
NUEVAS = {'es': {'ing_sug_left': 'Podés ahorrar'}, 'en': {'ing_sug_left': 'You can save'}}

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
    """Copia app/ de la v7.113 en dest: lo que es igual en HEAD se enlaza, lo distinto (index.html, sw.js) se escribe"""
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
    d = tempfile.mkdtemp(prefix='igual7113-'); TMP.append(d)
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


def gasto(i, d, a, k='comida', m='', src='mano'):
    return {'id': i, 'd': d, 'a': a, 'k': k, 'g': 'q' if k == 'otros' else 'b', 'm': m, 'src': src}


def base(debts, pays, budget, lang='es', **k):
    e = {'lang': lang, 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': 'Ana', 'nameAsked': True, 'salary': 900000, 'hours': 173,
         'essentials': 400000, 'payday': 30, 'budget': budget, 'method': 'snowball', 'planDone': True, 'debts': debts,
         'fund': {'balance': 80000, 'monthly': 50000}, 'yearly': [], 'payments': pays, 'toured': True,
         'tips': {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True},
         'pro': {'on': False, 'g': [], 'q': {'on': False, 'a': 0}}}
    e.update(k); return e


# 6bl.2: lo que dice el spec para cada caso: (camino, {deuda: «% pagado»})
CAMINO_ESP = {}
MESES_ESP = {}   # 6bl.3: lo que dice el spec para los planes de un solo caso: (idioma, N)



# ---------------------------------------------------------------- los estados de 6bn (las cifras de ESP salen del texto del spec)
ESP = {}   # nombre -> {'toFund','toDebt','you','tg'}  (tg: nombre de la deuda de «A {name}», None: no sale esa fila)


def agui_fijos():
    F = []
    TA = lambda: deuda('t', 'Tarjeta', 'card', 150000, 30000, 20, 36)
    sin = {'balance': 0, 'monthly': 0}

    def e(nm, st, dia, esp=None, con=True):
        F.append((nm, st, dia, con)); ESP[nm] = esp
    # 6bn.9, ejemplo del spec (5 dic): lo básico ₡300,000, ahorro 0, aguinaldo ₡600,000; a la Tarjeta le faltan ₡94,500 (150,000 + 4,500 de interés − 60,000)
    #   «Para vos»: ahorro ₡300,000, Tarjeta ₡94,500, para vos ₡205,500
    for lg in ('es', 'en'):
        e('agui_ejemplo_' + lg, base([TA()], [], 60000, lang=lg, essentials=300000, fund=dict(sin), aguinaldo=600000, aguiYear=2026), '2026-12-05',
          {'toFund': 300000, 'toDebt': 94500, 'you': 205500, 'tg': 'Tarjeta'})
    # 6bn.7: el plan del mes termina la deuda (le faltan ₡0): no sale «A …», todo el 70 % queda en «Para vos»
    e('agui_plan_termina', base([deuda('t', 'Chica', 'card', 50000, 10000, 20, 0)], [], 60000, essentials=300000, fund=dict(sin), aguinaldo=600000, aguiYear=2026), '2026-12-05',
      {'toFund': 300000, 'toDebt': 0, 'you': 300000, 'tg': None})
    e('agui_saldo_menor', base([deuda('t', 'Chica', 'card', 20000, 10000, 20, 0)], [], 10000, essentials=300000, fund=dict(sin), aguinaldo=600000, aguiYear=2026), '2026-12-05',
      {'toFund': 300000, 'toDebt': 10000, 'you': 290000, 'tg': 'Chica'})
    # sin deudas: sale todo el 70 % en «Para vos»
    e('agui_sin_deudas', base([], [], 0, essentials=300000, fund=dict(sin), aguinaldo=600000, aguiYear=2026), '2026-12-05',
      {'toFund': 300000, 'toDebt': 0, 'you': 300000, 'tg': None})
    e('agui_ahorro_lleno', base([TA()], [], 60000, essentials=300000, fund={'balance': 900000, 'monthly': 0}, aguinaldo=600000, aguiYear=2026), '2026-12-05',
      {'toFund': 0, 'toDebt': 94500, 'you': 505500, 'tg': 'Tarjeta'})
    e('agui_sin_basico', base([TA()], [], 60000, essentials=0, fund=dict(sin), aguinaldo=600000, aguiYear=2026), '2026-12-05',
      {'toFund': 0, 'toDebt': 94500, 'you': 505500, 'tg': 'Tarjeta'})
    # J1: el ahorro cerca de su tope (lo básico 300,000, ahorro 570,000): al ahorro le faltan ₡330,000 pero con «Para vos» van ₡300,000; sobra ₡115,500 y caben ₡30,000
    e('agui_ahorro_casi_lleno', base([TA()], [], 60000, essentials=300000, fund={'balance': 570000, 'monthly': 0}, aguinaldo=600000, aguiYear=2026), '2026-12-05',
      {'toFund': 300000, 'toDebt': 94500, 'you': 205500, 'tg': 'Tarjeta'})
    e('agui_dolares', base([deuda('t', 'Card', 'card', 1500, 60, 20, 36)], [], 600, lang='en', cur='$', salary=2500, essentials=800, fund=dict(sin), aguinaldo=3000, aguiYear=2026),
      '2026-12-05', {'toFund': 1500, 'toDebt': 945, 'you': 555, 'tg': 'Card'}, False)
    # 6bn.1: resto 45 (45 × 0,7 se guardaba como 31.4999…): deuda 32
    e('agui_empate_medio', base([deuda('t', 'Tarjeta', 'card', 1000000, 20000, 20, 0)], [], 20000, essentials=0, fund=dict(sin), aguinaldo=45, aguiYear=2026), '2026-12-05',
      {'toFund': 0, 'toDebt': 32, 'you': 13, 'tg': 'Tarjeta'}, False)
    e('agui_empate_medio_85', base([deuda('t', 'Tarjeta', 'card', 1000000, 20000, 20, 0)], [], 20000, essentials=0, fund=dict(sin), aguinaldo=85, aguiYear=2026), '2026-12-05',
      {'toFund': 0, 'toDebt': 60, 'you': 25, 'tg': 'Tarjeta'}, False)   # 85 × 7 ÷ 10 = 59,5 → 60
    # 6bn.5: lo básico ₡95,624.45, ahorro ₡127,554.85, aguinaldo ₡400,000 → ahorro ₡159,319, para vos ₡72,204 (la v7.113 daba ₡159,318 y ₡72,205)
    e('agui_ahorro_medio_crc', base([deuda('t', 'Tarjeta', 'card', 2000000, 20000, 20, 30)], [], 20000, essentials=95624.45, fund={'balance': 127554.85, 'monthly': 0},
                                    aguinaldo=400000, aguiYear=2026), '2026-12-05', {'toFund': 159319, 'toDebt': 168477, 'you': 72204, 'tg': 'Tarjeta'})
    # y en dólares (lo básico $1,527.80, ahorro $2,069.90, aguinaldo $6,000): ahorro $2,514 y «A {name}» $2,440 (antes $2,513 y $2,441)
    e('agui_ahorro_medio_usd', base([deuda('t', 'Card', 'card', 5000, 100, 20, 30)], [], 100, lang='en', cur='$', salary=5000, essentials=1527.80,
                                    fund={'balance': 2069.90, 'monthly': 0}, aguinaldo=6000, aguiYear=2026), '2026-12-05', {'toFund': 2514, 'toDebt': 2440, 'you': 1046, 'tg': 'Card'})
    # 6bn.2: Grande ₡14,449,122.95 (mínimo ₡781,087.46) y Chica ₡99,928.03 (mínimo ₡6,798.80), pago al mes ₡1,733,349.77, diciembre, sin pagos, bola de nieve:
    #   con la tasa de Chica en 0, 20, 25, 30, 36, 36.5, 40, 42.52 y 49 %, «A …» dice siempre «A Grande»
    for apr in (0, 20, 25, 30, 36, 36.5, 40, 42.52, 49):
        e('agui_6bn2_chica_%s' % str(apr).replace('.', '_'),
          base([deuda('g', 'Grande', 'loan', 14449122.95, 781087.46, 5, 18), deuda('c', 'Chica', 'card', 99928.03, 6798.80, 10, apr)], [], 1733349.77, essentials=100000,
               fund=dict(sin), aguinaldo=400000, aguiYear=2026), '2026-12-05', {'toFund': 200000, 'toDebt': None, 'you': None, 'tg': 'Grande'})
    # 6bn.3: monto de otro año (aguiYear 2025) en noviembre y diciembre: el paso sale; tocarlo y «Atrás» no lo cuenta como de este año
    t1 = TA()
    for dia in ('2026-11-07', '2026-12-05'):
        e('agui_otro_anio_' + dia[-5:], base([t1], [], 60000, essentials=300000, fund=dict(sin), aguinaldo=500000, aguiYear=2025), dia)
        e('agui_sin_monto_' + dia[-5:], base([t1], [], 60000, essentials=300000, fund=dict(sin)), dia)
        e('agui_sin_monto_en_' + dia[-5:], base([t1], [], 60000, lang='en', essentials=300000, fund=dict(sin)), dia)
        e('agui_otro_anio_sin_year_' + dia[-5:], base([t1], [], 60000, essentials=300000, fund=dict(sin), aguinaldo=500000), dia)
    e('agui_pasado_el_20', base([t1], [], 60000, essentials=300000, fund=dict(sin)), '2026-12-21')
    e('agui_20_dic', base([t1], [], 60000, essentials=300000, fund=dict(sin)), '2026-12-20')
    e('agui_1_nov', base([t1], [], 60000, essentials=300000, fund=dict(sin)), '2026-11-01')
    e('agui_31_oct', base([t1], [], 60000, essentials=300000, fund=dict(sin)), '2026-10-31')
    # 6bn.8 b: noviembre con varios pasos pendientes (sin ahorro, sin gastos básicos, sin plan): «Armá tu plan» arriba y el aguinaldo debajo
    e('agui_varios_pasos', base([t1], [], 60000, essentials=0, fund=dict(sin), planDone=False), '2026-11-07')
    e('agui_varios_pasos_en', base([deuda('t', 'Card', 'card', 5000, 100, 20, 30)], [], 100, lang='en', cur='$', essentials=0, fund=dict(sin), planDone=False), '2026-12-02')
    return F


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
        ('ahorro_done', base([t1], [], 40000, fund={'balance': 1200000, 'monthly': 50000}), '2026-11-07', False),
        ('ahorro_ok', base([t1], [], 40000, fund={'balance': 80000, 'monthly': 100000}), '2026-11-07', False),
        ('ahorro_no', base([t1], [], 40000, salary=300000, fund={'balance': 0, 'monthly': 0}), '2026-11-07', False),
        ('ahorro_no_en', base([t1], [], 40000, lang='en', salary=300000, fund={'balance': 0, 'monthly': 0}), '2026-11-07', False),
        ('ahorro_sin_basico', base([t1], [], 40000, essentials=0), '2026-11-07', False),
        ('noche_dolares', base([deuda('t', 'Card', 'card', 3000.5, 120.25, 20, 30)], [pago('k1', 't', '2026-11-02', 120.25, interest=60.1)], 300,
                               lang='en', theme='dark', cur='$', salary=2500, essentials=1200, fund={'balance': 100, 'monthly': 50}), '2026-11-07', True),
        ('bienvenida', base([], [], 0, onboarded=False, planDone=False, toured=False, name='', nameAsked=False, fund={'balance': 0, 'monthly': 0}), '2026-11-07', False),
        ('enorme_min_1e21', base([deuda('e', 'Enorme', 'card', 1e22, 1e21, 10, 30)], [], 1e21), T, False),
        ('enorme_saldo_2e15', base([deuda('e', 'Enorme', 'loan', 2e15 + .5, 5e12 + .25, 10, 12), t1], [pago('k1', 'e', '2026-10-10', 5e12 + .25)], 5e12 + 15000.25), T, True),
        ('enorme_salario', base([t1], [], 40000, salary=1e16, essentials=3e15, fund={'balance': 1e15, 'monthly': 2e15}), T, False),
        ('casi_1e15', base([deuda('e', 'Casi', 'loan', 999999999999999.5, 1e12 + .5, 10, 12)], [pago('k1', 'e', '2026-10-10', 1e12 + .5)], 1e12 + .5), T, True),
    ]
    # 6bl.4: gastos anotados (la hoja de cada uno)
    G3 = [gasto('ga1', '2026-11-03', 18750, 'comida', 'Súper'), gasto('ga2', '2026-11-05', 4200, 'pasajes', 'Uber'), gasto('ga3', '2026-11-06', 1500, 'otros')]
    F += [
        ('gastos_basicos', base([t1], [], 40000, pro={'on': True, 'g': G3, 'q': {'on': False, 'a': 0}}), '2026-11-07', False),
        ('gastos_noche_en', base([t1], [], 40000, lang='en', theme='dark', pro={'on': True, 'g': [gasto('gb1', '2026-11-04', 99999999, 'casa', 'Maxi <b>Pali</b> & "más"'),
                                                                                              gasto('gb2', '2026-11-05', 1, 'gustos', 'x' * 60),
                                                                                              gasto('gb3', '2026-11-06', 250000, 'familia')], 'q': {'on': False, 'a': 0}}),
         '2026-11-07', False),
        ('gastos_largos', base([t1], [], 40000, pro={'on': True, 'g': [gasto('gc1', '2026-10-28', 2500000, 'casa', 'Alquiler del apartamento de la montaña'),
                                                                    gasto('gc2', '2026-10-02', 800, 'comida', 'Café')], 'q': {'on': True, 'a': 400000}}), '2026-10-28', False),
    ]
    # 6bl.1: la cajita de la quincena, del 16 al fin de mes (y del 1 al 15, que no cambia)
    t5 = deuda('t5', 'Tarjeta', 'card', 2000000, 120000, 5, 30)     # vence del 1 al 15
    t20 = deuda('t20', 'Tarjeta', 'card', 2000000, 120000, 20, 30)  # vence del 16 al fin
    gq = [gasto('gq1', '2026-10-17', 30000, 'otros'), gasto('gq2', '2026-10-20', 12000, 'comida', 'Súper')]
    for dia in ('2026-10-16', '2026-10-20', '2026-10-31'):
        F.append((f'quin_1sobra_2corta_{dia[-2:]}', base([t20], [], 120000, essentials=400000, fund={'balance': 0, 'monthly': 400000},
                                                       pro={'on': True, 'g': [], 'q': {'on': True, 'a': 400000}}), dia, False))
        F.append((f'quin_ambas_cortas_{dia[-2:]}', base([t5, t20], [], 240000, essentials=400000, fund={'balance': 0, 'monthly': 600000},
                                                      pro={'on': True, 'g': gq, 'q': {'on': True, 'a': 250000}}), dia, False))
        F.append((f'quin_1corta_2sobra_{dia[-2:]}', base([t5], [], 120000, essentials=400000, fund={'balance': 0, 'monthly': 0},
                                                       pro={'on': True, 'g': gq, 'q': {'on': True, 'a': 300000}}), dia, False))
        F.append((f'quin_ambas_sobran_{dia[-2:]}', base([t20], [], 120000, essentials=400000, fund={'balance': 0, 'monthly': 20000},
                                                      pro={'on': True, 'g': gq, 'q': {'on': True, 'a': 450000}}), dia, False))
    F.append(('quin_en_1sobra_2corta_20', base([t20], [], 120000, lang='en', fund={'balance': 0, 'monthly': 400000},
                                             pro={'on': True, 'g': gq, 'q': {'on': True, 'a': 400000}}), '2026-10-20', False))
    for dia in ('2026-10-01', '2026-10-10', '2026-10-15'):
        F.append((f'quin_h1_{dia[-2:]}', base([t5, t20], [], 240000, fund={'balance': 0, 'monthly': 600000},
                                            pro={'on': True, 'g': gq[:1] if dia == '2026-10-15' else [], 'q': {'on': True, 'a': 250000}}), dia, False))
    # 6bl.2: el porcentaje del camino y el de cada deuda (el spec lo da exacto para estos seis casos)
    D = '2026-11-07'
    cam = [('w1_300mil_de_301mil', deuda('d1', 'Tarjeta', 'card', 1000, 1000, 10, 0), 300000, 99, 99),
           ('w2_medio_por_ciento', deuda('d1', 'Tarjeta', 'card', 99500, 1000, 10, 0), 500, 0, 0),
           ('w3_queda_0004', deuda('d1', 'Tarjeta', 'card', 0.004, 1000, 10, 0), 1000, 100, 100),
           ('w4_queda_0006', deuda('d1', 'Tarjeta', 'card', 0.006, 1000, 10, 0), 1000, 99, 99),
           ('w5_366_por_ciento', deuda('d1', 'Tarjeta', 'card', 5000000, 100000, 10, 36), 190000, 3, 3),
           ('w6_290_de_1000', deuda('d1', 'Tarjeta', 'card', 710, 100, 10, 0), 290, 29, 29)]
    for nm, d, pagado, esp_c, esp_d in cam:
        F.append((nm, base([d], [pago('k1', 'd1', '2026-11-03', pagado)], d['min'] + 190000 if nm.startswith('w5') else d['min'], fund={'balance': 0, 'monthly': 0}), D, True))
        CAMINO_ESP[nm] = (esp_c, {'d1': esp_d})
    # 6bl.3: planes que terminan este mes, el mes que viene, en 12, en 13 y en 21 meses (una tarjeta sin interés, solo el mínimo), con el pago de este mes
    # anotado y sin anotar. Terminás = mes de hoy + (meses - 1); N esperado = meses - 1 (el pago de este mes no mueve la fecha)
    for lg in ('es', 'en'):
        for meses in (1, 2, 12, 13, 21):
            d = deuda('d1', 'Tarjeta', 'card', 10000 * meses - (2000 if meses == 1 else 0), 10000, 10, 0)
            F.append((f'meses_{meses}_sin_anotar_{lg}', base([d], [], 10000, lang=lg, fund={'balance': 0, 'monthly': 0}), D, False))
            MESES_ESP[f'meses_{meses}_sin_anotar_{lg}'] = (lg, meses - 1)
            if meses > 1:
                d2 = dict(d, balance=d['balance'] - 10000)
                F.append((f'meses_{meses}_anotado_{lg}', base([d2], [pago('k1', 'd1', '2026-11-03', 10000)], 10000, lang=lg, fund={'balance': 0, 'monthly': 0}), D, False))
                MESES_ESP[f'meses_{meses}_anotado_{lg}'] = (lg, meses - 1)
    F.append(('meses_tres_deudas_snowball', base([deuda('a', 'A', 'card', 30000, 5000, 5, 24), deuda('b', 'B', 'loan', 400000, 20000, 12, 18), deuda('c', 'C', 'card', 90000, 8000, 20, 40)],
                                                [], 33000 + 10000, fund={'balance': 0, 'monthly': 0}), D, False))
    F.append(('meses_tres_deudas_aval_en', base([deuda('a', 'A', 'card', 30000, 5000, 5, 24), deuda('b', 'B', 'loan', 400000, 20000, 12, 18), deuda('c', 'C', 'card', 90000, 8000, 20, 40)],
                                               [pago('k1', 'a', '2026-11-03', 5000)], 33000 + 10000, lang='en', method='avalanche', fund={'balance': 0, 'monthly': 0}), D, False))
    CAMINO_ESP['w7_dos_deudas_una_pagada'] = (None, None)
    F.append(('w7_dos_deudas_una_pagada', base([deuda('d1', 'A', 'card', 0, 1000, 10, 0), deuda('d2', 'B', 'card', 5000, 1000, 12, 0)],
                                              [pago('k1', 'd1', '2026-11-03', 5000), pago('k2', 'd2', '2026-11-04', 5000)], 2000, fund={'balance': 0, 'monthly': 0}), D, False))
    F += agui_fijos()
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
    ess = rng.choice([0, 200000, 400000.5 if con else 400000, 95624.45 if con else 95624, 300000])
    gs = []
    if rng.random() < .6:
        for j in range(rng.randint(1, 4)):
            mes = ym if rng.random() < .8 else pm_
            gs.append(gasto(f'g{j+1}', f'{mes}-{rng.randint(1, 28):02d}', rng.choice([1500, 7800, 25000, 120000, 450000]), rng.choice(['casa', 'comida', 'pasajes', 'familia', 'gustos', 'otros']),
                            rng.choice(['', 'Súper', 'Maxi <b>Pali</b>', 'Uber & más'])))
    agui = {}
    if rng.random() < .75:
        agui['aguinaldo'] = rng.choice([45, 85, 165, 600000, 400000, 1000000, 250000.5 if con else 250000, 1300000, 90000, 325, 645, 2270446.61 if con else 2270446])
        r = rng.random()
        if r < .75: agui['aguiYear'] = 2026
        elif r < .9: agui['aguiYear'] = 2025
    if rng.random() < .3:
        agui['planDone'] = rng.random() < .6
    return base(debts, pays, budget, rng.choice(['es', 'en']), salary=rng.choice([450000, 900000, 652317.48 if con else 652317]),
                essentials=ess, payday=rng.choice([15, 30, 1, 28]),
                method=rng.choice(['snowball', 'avalanche']),
                fund={'balance': rng.choice([0, 80000, 1300000, ess * 3, round(ess * 3 - rng.randint(1, 900000) - .5, 2) if con else ess * 3 - 1000, 127554.85 if con else 127554, 570000]), 'monthly': rng.choice([0, 50000, 12500, 100000])},
                yearly=[{'id': 'y1', 'name': 'Marchamo', 'amount': 210000, 'month': 12}] if rng.random() < .3 else [],
                theme=rng.choice(['light', 'light', 'light', 'dark']),
                pro={'on': pro_on, 'g': gs, 'q': {'on': rng.random() < .6, 'a': rng.choice([300000, 400000, 450000])}}, **agui)




# ---------------------------------------------------------------- lo que se lee en la página
SEMBRAR = "(()=>{let s=7114;Math.random=()=>{s=(s*1103515245+12345)%2147483648;return s/2147483648;};})()"

CARGAR = r"""([key,json,demo])=>{try{closeSheet(true)}catch(e){};try{if(typeof setScr!=='undefined')setScr=null}catch(e){};
 localStorage.clear();localStorage.setItem(key,json);load();
 if(demo){S.lang=demo[1];loadDemo(demo[0]);save(true);}
 tab='today';render(true);
 return JSON.stringify(Object.keys(localStorage).sort().map(k=>[k,localStorage.getItem(k)]));}"""

LS = "()=>JSON.stringify(Object.keys(localStorage).sort().map(k=>[k,localStorage.getItem(k)]))"

LEER = r"""([wiAmt,xAmt])=>{
 const N=s=>(s||'').replace(/[   ]/g,' ').replace(/[ \t]+/g,' ').replace(/\n+/g,'\n').trim();
 const J=R=>JSON.stringify(R===undefined?null:R,(k,v)=>v===Infinity?'Inf':v===-Infinity?'-Inf':(typeof v==='number'&&isNaN(v))?'NaN':typeof v==='function'?'fn':v);
 const cerrar=()=>{try{closeSheet(true)}catch(e){}};
 const fuera=()=>{cerrar();try{if(setScr)setClose()}catch(e){};setScr=null;};
 const PK=[];
 const hoja=()=>{const s=document.getElementById('sheet');if(!(s&&sheetOpen()))return '(sin hoja)';
  const pk=s.querySelector('.ing-pick');   /* 6bn.9: el control se lee aparte y se quita; lo demás se compara con la referencia */
  if(pk){const bs=[...pk.querySelectorAll('button')],tx=e=>e?N(e.textContent):null;
   PK.push({label:tx(pk.querySelector('.ing-pl span')),amt:tx(pk.querySelector('.ing-pl strong')),
    btn:bs.map(b=>[N(b.textContent),b.getAttribute('aria-pressed'),b.classList.contains('on'),Math.round(b.getBoundingClientRect().height*10)/10,b.getAttribute('data-v')]),
    rows:[...s.querySelectorAll('#ingSug .ing-r')].map(r=>N(r.querySelector('strong').textContent))});pk.remove();}
  return N(s.innerText);};
 const ok=f=>{try{return J(f())}catch(e){return 'error:'+e.message}};
 const LSd=()=>JSON.stringify(Object.keys(localStorage).sort().map(k=>[k,localStorage.getItem(k)]));
 const mp=monthPayments();const P=plan();
 const out={M:J(monthParts()),sim:J(P),simO:ok(()=>simulate(S.debts,S.budget,S.method==='snowball'?'avalanche':'snowball')),
   pq:ok(()=>planEndQ(S.debts,S.budget,S.method,P,mp)),mvp:ok(()=>minVsPlan()),
   mp:J(mp.map(x=>({id:x.d.id,gone:!!x.d.gone,due:x.d.due,amount:x.amount,paid:x.paid?x.paid.id:null,paidTotal:x.paidTotal,part:x.part,target:x.target,clears:x.clears,plan:x.plan,all:!!x.all,rest:x.rest,fin:!!x.fin}))),
   free:ok(()=>freeCash()),left:ok(()=>leftNow()),quin:ok(()=>typeof proQuin==='function'?proQuin():null),G:ok(()=>bgState().G),
   sug:ok(()=>savSug()),nxt:ok(()=>savNext()),tabs:{},hojas:{},
   respaldo:{bandera:typeof window.HC_RESPALDO,SY:(()=>{try{return !!SY}catch(e){return 'x'}})()},
   appv:typeof APP_V==='undefined'?null:APP_V,dark:isDark(),
   camino:ok(()=>({way:wayPct(),debts:S.debts.map(d=>[d.id,debtPaidPct(d)])}))};
 for(const tb of ['today','debts','savings','progress']){fuera();tab=tb;render(true);const v=document.getElementById('view');out.tabs[tb]=N(v?v.innerText:'');}
 tab='savings';render(true);out.pfQuin=(e=>e?N(e.innerText):null)(document.getElementById('pfQuin'));
 /* Ajustes: a pantalla completa (o la hoja, en la bienvenida) */
 fuera();tab='today';render(true);shSettings();
 {const pant=!!setScr,cont=pant?document.getElementById('view'):document.getElementById('sheet');out.ajModo=pant?'pantalla':(sheetOpen()?'hoja':'nada');
  out.tabs.ajustes=cont?N(cont.innerText):'';}
 fuera();
 const SH=['shMonth','shPerDay','shQuin','shPays','shFundLog','shTotal','shAlbum','shInt','shMore','shCurrency','shBudget','shEss','shCuotas',
   'shSavNext','shWay','shWhy','shYrList','shIng','shPro','shInst','shCal','shName','shAhorrar'];
 for(const f of SH){fuera();tab='today';render(true);if(typeof window[f]!=='function'){out.hojas[f]='(no hay)';continue;}
   try{window[f]();out.hojas[f]=hoja();}catch(e){out.hojas[f]='error:'+e.message;}}
 for(const d of S.debts.slice()){for(const f of ['shDebt','shHist']){fuera();try{window[f](d.id);out.hojas[f+'_'+d.id]=hoja();}catch(e){out.hojas[f+'_'+d.id]='error:'+e.message;}}}
 for(const y of (S.yearly||[]).slice()){fuera();try{shYearlyView(y.id);out.hojas['yr_'+y.id]=hoja();}catch(e){out.hojas['yr_'+y.id]='error:'+e.message;}}
 for(const k of ['add','use']){fuera();try{shFund(k);out.hojas['fund_'+k]=hoja();}catch(e){out.hojas['fund_'+k]='error:'+e.message;}}
 /* la hoja de cada gasto anotado (sin cambio en 6bn) */
 out.gastos={};
 for(const x of proList().slice(0,5)){fuera();tab='today';render(true);try{shGasto(x.id);out.gastos[x.id]=hoja();}catch(e){out.gastos[x.id]='error:'+e.message;}}
 fuera();
 /* 6bl.3: los pasos 2, 4 y 5 de Armá tu plan (el paso 2 con lo de más que se escribe; 4 y 5 con tres montos de lo de más y los dos caminos) */
 out.wiz={};
 {const rd=()=>{const v=document.getElementById('view');return N(v?v.innerText:'');};
  const abrir=()=>{fuera();try{localStorage.removeItem(KEY+'.wizPausa')}catch(e){};tab='today';render(true);wiz=null;wizOpen();return !!wiz;};
  try{
   for(const val of ['','0','5000','80000','4000000']){try{if(!abrir()){out.wiz['p2_'+val]='(no abre)';continue;}wiz.step=2;render(true);const f=document.getElementById('wBudget');
     if(f){f.value=val;wizBudgetPreview();}out.wiz['p2_'+val]=rd();}catch(e){out.wiz['p2_'+val]='error:'+e.message;}}
   for(const x of [0,30000,600000])for(const st of [4,5])for(const mth of ['snowball','avalanche']){const key='p'+st+'_'+x+'_'+mth;
     try{if(!abrir()){out.wiz[key]='(no abre)';continue;}wiz.more=x;wiz.budget=wizMins()+x;wiz.step=st;wiz.method=mth;render(true);out.wiz[key]=rd();}catch(e){out.wiz[key]='error:'+e.message;}}
  }finally{wiz=null;try{localStorage.removeItem(KEY+'.wizPausa')}catch(e){};fuera();tab='today';render(true);}}
 fuera();
 for(const k of ['extra','raise','surprise']){fuera();shWhatIf(k);const f=document.getElementById('wAmt');
   if(f){f.value=k==='raise'?'10':String(wiAmt);f.dispatchEvent(new Event('input',{bubbles:true}));}
   out.hojas['wi_'+k]=hoja();}
 fuera();
 if(S.debts.some(d=>d.balance>.005)){shExtra();const f=document.getElementById('xAmt');
   if(f){const tot=S.debts.reduce((a,d)=>a+Math.max(0,d.balance),0),d=S.debts.find(x=>x.id===document.getElementById('xDebt').value),b=d?d.balance:0;
     f.value=(b+(tot-b)*xAmt[0]+xAmt[1]).toFixed(2);f.dispatchEvent(new Event('input',{bubbles:true}));}
   const xp=document.getElementById('xPrev');out.xprev=xp?N(xp.innerText):null;out.hojas.extra=hoja();}
 fuera();
 {let s='';try{s=csv();}catch(e){s='error:'+e.message;}out.csv=s;}
 out.ics=ok(()=>remindersICS());
 out.lsHojas=LSd();
 /* 6bn: las partes del aguinaldo (la página nueva y la referencia parcheada deben dar lo mismo); igCalc() solo existe en la referencia parcheada: la cuenta del spec */
 fuera();tab='today';render(true);
 out.agui=ok(()=>{const p=aguiParts();return p?{A:p.A,toFund:p.toFund,toDebt:p.toDebt,you:p.you,tg:p.tg?p.tg.id:null,name:p.tg?p.tg.name:null}:null;});
 out.igSpec=ok(()=>{if(typeof igCalc!=='function')return 'noref';const c=igCalc();if(!c)return 'sin';
   const d=c.tg&&c.toDebt>0?[N(money(c.toDebt))]:[];
   return {A:c.A,toFund:c.toFund,toDebt:c.toDebt,you:c.you,sobra:c.sobra,faltaAh:c.faltaAh,pick:c.pick,pasa:c.pasa,topeMuerde:c.topeMuerde,moneyMin:N(money(c.pasa)),
     rowsBase:[N(money(c.toFund)),...d,N(money(c.you))],rowsFund:[N(money(c.toFund+c.pasa)),...d,N(money(c.you-c.pasa))]};});
 out.tx=ok(()=>({h:N(t('ing_sug_h')),left:(I18N[S.lang]||{}).ing_sug_left?N(t('ing_sug_left')):null,you:N(t('ing_sug_you')),fund:N(t('ing_sug_fund'))}));
 out.lang=S.lang;out.shkeys=ok(()=>SH_KEYS.includes('aguiSobra'));out.pk=PK;
 fuera();tab='today';render(true);
 return out;}"""
LEER = P.enganchar(LEER)   # v7.114 · spec 6bo.8 b y 6bo.9: las dos tarjetas nuevas se leen aparte y se quitan antes de comparar
LEER = Q.enganchar_p2(LEER)   # v7.116 · spec 6bu.9 (116-Q56, Q57, Q58): los mínimos y si el campo del paso 2 se cambió (permitido7116, F)



CONTANOS = r"""()=>{try{closeSheet(true)}catch(e){};setScr=null;tab='today';render(true);shSettings();
 const b=document.querySelector('[data-action="fb-sheet"]');if(!b)return null;b.click();
 const h=document.querySelector('#sheet h3'),l=document.getElementById('fbLine');
 const r={h3:h?h.textContent.trim():null,linea:l?l.textContent:null,ta:!!document.querySelector('#sheet textarea#fbTxt[maxlength="1000"]'),
   w:innerWidth,h:innerHeight,dark:isDark(),txt:(document.getElementById('sheet')||{innerText:''}).innerText};
 try{closeSheet(true)}catch(e){};try{if(setScr)setClose()}catch(e){};setScr=null;tab='today';render(true);return r;}"""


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
        out.append(await pg.evaluate("()=>{" + P.JS_QUITAR + "const v=document.getElementById('view');return v?v.innerText:''}"))   # sin las tarjetas de 6bo
    # 6bn.3: tocar el paso «Tu aguinaldo» (si está a la vista en Hoy), mirar y «Atrás»: lo guardado y lo que se ve
    if await pg.evaluate("()=>{try{closeSheet(true)}catch(e){};setScr=null;tab='today';render(true);return !!document.querySelector('[data-action=\"agui-step\"]')}"):
        await pg.locator('[data-action="agui-step"]').first.click(); await pg.wait_for_timeout(450)
        out.append(await pg.evaluate(LS))
        out.append(await pg.evaluate("""()=>{const s=document.getElementById('sheet');if(!(s&&sheetOpen()))return '(sin hoja)';s.querySelectorAll('.ing-pick').forEach(e=>e.remove());
          const f=document.getElementById('sAgui');return {texto:s.innerText.replace(/\\s+/g,' ').trim(),campo:f?f.value:null,foco:document.activeElement?document.activeElement.id:null}}"""))
        await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await pg.wait_for_timeout(300)
        out.append(await pg.evaluate(LS))
        out.append(await pg.evaluate("()=>{setScr=null;tab='today';render(true);" + P.JS_QUITAR + "const v=document.getElementById('view');return v?v.innerText:''}"))
    out.append({'ctx6': await pg.evaluate(P.JS_CTX6)})   # v7.114 · spec 6bs: las compras a cuotas como quedaron guardadas (para permitir_6bs_acciones)
    return out




def primera_dif(a, b):
    if a == b: return None
    a, b = str(a), str(b); i = 0
    while i < min(len(a), len(b)) and a[i] == b[i]: i += 1
    return {'nueva': a[max(0, i - 60):i + 80], 'v7113': b[max(0, i - 60):i + 80]}



def revisar_diccionario(dn, dv):
    malo = {}
    for lg in ('es', 'en'):
        a, b = dn.get(lg, {}), dv.get(lg, {})
        mas, menos = sorted(set(a) - set(b)), sorted(set(b) - set(a))
        cambia = sorted(k for k in set(a) & set(b) if a[k] != b[k])
        if mas or menos or cambia:
            malo[lg] = {'nuevas': mas, 'quitadas': menos, 'cambiadas': cambia}
    return malo



def revisar_sw(vnuevo):
    d = os.path.dirname(HTML)
    nuevo = open(os.path.join(d, 'sw.js'), encoding='utf-8').read() if os.path.exists(os.path.join(d, 'sw.js')) \
        else open(os.path.join(REPO, 'app', 'sw.js'), encoding='utf-8').read()
    viejo = git('show', REF + ':app/sw.js').decode()
    return vnuevo in VERSIONES_NUEVAS and (nuevo == viejo or (viejo.count('homecoming-v' + APP_V_REF) == 1 and nuevo == viejo.replace('homecoming-v' + APP_V_REF, f'homecoming-v{vnuevo}')))


def revisar_app_cambios():
    """En la carpeta que se prueba cambian index.html y, si se subió el caché, sw.js; nada más (6bn no toca ni los stickers ni las otras páginas)"""
    ref = {}
    for ln in git('ls-tree', '-r', REF, 'app/').decode().splitlines():
        meta, nombre = ln.split('\t', 1); ref[nombre[len('app/'):]] = meta.split()[2]
    d = os.path.dirname(HTML); aqui = {}
    for raiz, _, fs in os.walk(d):
        for f in fs:
            p = os.path.join(raiz, f)
            aqui[os.path.relpath(p, d)] = subprocess.run(['git', 'hash-object', p], capture_output=True, check=True, text=True).stdout.strip()
    cambia = sorted(k for k in set(ref) | set(aqui) if ref.get(k) != aqui.get(k))
    return cambia, cambia in (['index.html'], ['index.html', 'sw.js'])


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



POST = {'w3_queda_0004': .004, 'w4_queda_0006': .006}   # load() redondea los saldos al céntimo: estos dos se ponen después de cargar


async def cargar_leer(pg, st, dia, wiAmt, xAmt, F0, nom=None):
    ls0 = await cargar(pg, st, dia, F0)
    if nom in POST:
        # v7.116 · spec 6bx.5 c (116-Q32): la app nueva guarda S 300 ms después de mostrar un logro (achShow); el saldo
        # puesto solo en memoria se guardaba entonces en la nueva y no en la de referencia. Se guarda en las dos aquí.
        await pg.evaluate("(v)=>{S.debts[0].balance=v;save(true);tab='today';render(true);}", POST[nom])
    await pg.evaluate(SEMBRAR)
    return {'ls0': ls0, **(await pg.evaluate(LEER, [wiAmt, xAmt]))}



def comparar(a, b):
    """dif de todo (la nueva contra la referencia parcheada); el control .ing-pick de 6bn.9 ya viene quitado del texto de las hojas"""
    dif, pant = {}, None
    for c in ('ls0', 'M', 'sim', 'simO', 'pq', 'mvp', 'mp', 'free', 'left', 'quin', 'G', 'sug', 'nxt', 'pfQuin', 'ics', 'lsHojas', 'xprev', 'ajModo', 'dark', 'csv', 'camino', 'agui'):
        x = primera_dif(a.get(c), b.get(c))
        if x: dif[c] = x
    for grupo in ('tabs', 'hojas', 'wiz', 'gastos'):
        for t in sorted(set(a[grupo]) | set(b[grupo])):
            x = primera_dif(a[grupo].get(t), b[grupo].get(t))
            if x:
                dif[grupo[:-1] + '_' + t] = x
                if pant is None: pant = {'que': t, 'nueva': str(a[grupo].get(t) or '')[:2500], 'v7113': str(b[grupo].get(t) or '')[:2500]}
    return dif, pant


def revisar_pick(a, b, R):
    """6bn.9 en la página nueva contra la cuenta del spec (la de la referencia parcheada: igCalc)"""
    sp = json.loads(b['igSpec']); pk = a['pk']; tx = json.loads(a['tx'])
    vis = isinstance(b['hojas'].get('shIng'), str) and tx['h'] in b['hojas']['shIng']
    mal = []
    if a['shkeys'] != 'false': mal.append({'SH_KEYS_trae_aguiSobra': a['shkeys']})
    if tx['left'] != NUEVAS[a['lang']]['ing_sug_left']: mal.append({'texto_rotulo': [tx['left'], NUEVAS[a['lang']]['ing_sug_left']]})
    if not (isinstance(sp, dict) and sp['pick'] and vis):
        if pk: mal.append({'sale_sin_deber': pk[0], 'spec': sp})
        elif vis: R['pick_ausente_ok'] += 1
        return mal
    if not pk: return mal + [{'falta_el_control': sp}]
    p = pk[0]; R['pick_visto'] += 1
    if any(x != p for x in pk): mal.append({'cambia_entre_hojas': pk})
    if p['label'] != tx['left']: mal.append({'rotulo': [p['label'], tx['left']]})
    if p['amt'] != sp['moneyMin']: mal.append({'monto_del_rotulo': [p['amt'], sp['moneyMin'], 'sobra', sp['sobra'], 'falta', sp['faltaAh']]})
    if [x[0] for x in p['btn']] != [tx['you'], tx['fund']]: mal.append({'botones': p['btn']})
    if [x[1] for x in p['btn']] != ['true', 'false'] or [x[2] for x in p['btn']] != [True, False]: mal.append({'marcado': p['btn']})
    if [x[4] for x in p['btn']] != ['you', 'fund']: mal.append({'data_v': p['btn']})
    if any(x[3] < 44 for x in p['btn']): mal.append({'alto_menor_a_44': p['btn']})
    if p['rows'] != sp['rowsBase']: mal.append({'filas': [p['rows'], sp['rowsBase']]})
    if sp['sobra'] > sp['faltaAh']: R['pick_falta_menor_que_sobra'] += 1
    if sp['sobra'] < sp['faltaAh']: R['pick_sobra_menor_que_falta'] += 1
    return mal


async def toque_sobra(pg, b, R):
    """6bn.9: «A tu ahorro» mueve exactamente mín(sobra, falta) de «Para vos» al ahorro, guarda aguiSobra y nada más; «Para vos» lo deshace; la hoja sigue abierta"""
    sp = json.loads(b['igSpec'])
    if not (isinstance(sp, dict) and sp['pick']): return []
    JS_ROWS = "()=>{const s=document.getElementById('sheet');return s&&sheetOpen()?[...s.querySelectorAll('#ingSug .ing-r strong')].map(e=>e.textContent.replace(/\\s+/g,' ').trim()):null}"
    JS_SEL = "()=>{const s=document.getElementById('sheet');return s&&sheetOpen()?[...s.querySelectorAll('.ing-pick button')].map(b=>b.getAttribute('aria-pressed')):null}"
    JS_LS = "(k)=>{const j=JSON.parse(localStorage.getItem(k)||'{}');return JSON.stringify({sobra:j.aguiSobra===undefined?null:j.aguiSobra,claves:Object.keys(j).sort()})}"
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){};setScr=null;tab='today';render(true);shIng()}"); await pg.wait_for_timeout(250)
    mal = []
    if not await pg.locator('.ing-pick').count(): return [{'sin_control': sp}]
    ls0 = json.loads(await pg.evaluate(JS_LS, KEY))
    r0 = await pg.evaluate(JS_ROWS)
    await pg.locator('.ing-pick button[data-v="fund"]').click(); await pg.wait_for_timeout(250)
    r1, s1, l1 = await pg.evaluate(JS_ROWS), await pg.evaluate(JS_SEL), json.loads(await pg.evaluate(JS_LS, KEY))
    if r0 != sp['rowsBase']: mal.append({'filas_antes': [r0, sp['rowsBase']]})
    if r1 != sp['rowsFund']: mal.append({'filas_con_A_tu_ahorro': [r1, sp['rowsFund']], 'pasa': sp['pasa']})
    if s1 != ['false', 'true']: mal.append({'marcado_despues': s1})
    if l1['sobra'] != 'fund': mal.append({'guardado': l1})
    if sorted(set(l1['claves']) - set(ls0['claves'])) != ['aguiSobra'] or sorted(set(ls0['claves']) - set(l1['claves'])): mal.append({'claves': [ls0['claves'], l1['claves']]})
    # recargar sin perder la elección (el estado guardado trae 'fund')
    await pg.evaluate("()=>{load();tab='today';render(true);shIng()}"); await pg.wait_for_timeout(250)
    r1b, s1b = await pg.evaluate(JS_ROWS), await pg.evaluate(JS_SEL)
    if r1b != sp['rowsFund'] or s1b != ['false', 'true']: mal.append({'despues_de_recargar': [r1b, s1b]})
    await pg.locator('.ing-pick button[data-v="you"]').click(); await pg.wait_for_timeout(250)
    r2, s2, l2 = await pg.evaluate(JS_ROWS), await pg.evaluate(JS_SEL), json.loads(await pg.evaluate(JS_LS, KEY))
    if r2 != sp['rowsBase'] or s2 != ['true', 'false']: mal.append({'al_volver_a_para_vos': [r2, s2]})
    if l2['sobra'] is not None or l2['claves'] != ls0['claves']: mal.append({'guardado_al_volver': l2})
    if not mal: R['toque_sobra_ok'] += 1
    return mal


def revisar_esp(nom, a, R):
    esp = ESP.get(nom)
    if esp is None: return []
    g = json.loads(a['agui']); mal = []
    if g is None: return [{'sin_sugerencia': esp}]
    for k in ('toFund', 'toDebt', 'you'):
        if esp[k] is not None and g[k] != esp[k]: mal.append({k: [g[k], esp[k]]})
    if esp['tg'] and (esp['toDebt'] is None or esp['toDebt'] > 0) and g['name'] != esp['tg']: mal.append({'deuda': [g['name'], esp['tg']]})
    if esp['toDebt'] == 0 and g['toDebt'] != 0: mal.append({'toDebt': g['toDebt']})
    if not mal: R['esp_ok'] += 1
    return mal


async def main():
    nuevo = open(HTML, 'rb').read()
    viejo_crudo = git('show', REF + ':app/index.html')
    vs = viejo_crudo.decode('utf-8')
    i = vs.index(G_VIEJO_INICIO); assert vs.count(G_VIEJO_INICIO) == 1; j = vs.index('\n', i)
    assert vs.count(W_VIEJO) == 1 and vs.count(S_VIEJO) == 1 and vs.count(T_VIEJO) == 1 and vs.count(H_VIEJO) == 1, 'la v7.113 no tiene esto como se esperaba (una sola vez)'
    pv = vs[:i] + G_SPEC + vs[j:]
    pv = pv.replace(W_VIEJO, W_SPEC).replace(S_VIEJO, S_SPEC).replace(H_VIEJO, H_SPEC).replace(T_VIEJO, T_SPEC)   # S y H: spec 6bn.8 b
    pv_sin6bu9 = Q.parchear(pv, sin=Q.sin_env() | {'6bu9_todo'})   # v7.116 · spec 6bu.9 (116-Q56, Q57, Q58): lo que se ve sin el aviso (permitido7116, F)
    pv = Q.parchear(pv); vs = Q.parchear(vs)   # v7.116 · spec 6bx.2, 6bz.2, 6bu.8, 6bw.4, 6bu.9, 6bu.17, 6bu.21 a 6bu.23, 6bv.2 y 6bx.4 (v7116/permitido7116.py), también en los controles
    viejo = P.parchear_ref(pv).encode('utf-8')   # v7.114 · spec 6bq.5b 1 y 2, 6bq.2
    viejo_crudo = P.parchear_ref(vs).encode('utf-8')   # el control de 6bn: sin los parches de 6bn, con los de 6bq (si no, Hoy daría distinto siempre)
    viejo_sin6bq = pv.encode('utf-8')   # el control de 6bq: con los parches de 6bn, sin los de 6bq
    CU = P.cuenta_nueva()
    CQ = Q.cuenta_nueva()   # v7.116 · spec 6bx.5 c: achWait
    CP = Q.cuenta_p2()   # v7.116 · spec 6bu.9 con 116-Q56, Q57 y Q58: el aviso del paso 2
    rng = random.Random(SEMILLA)
    F = fijos(); nf = len(F)
    casos = list(F)
    for i in range(N):
        dia = DIAS[i % len(DIAS)]; con = (i % 4) != 3
        casos.append((f'azar{i}', azar(rng, dia, con), dia, con, False))
    F0 = F[0][1]
    if os.environ.get('SOLO'):   # depurar: solo los casos cuyo nombre empieza así (los controles pueden fallar)
        casos = [c for c in casos if c[0].startswith(tuple(os.environ['SOLO'].split(',')))]; nf = len([c for c in casos if not c[0].startswith('azar')])
    R = {'resumen': 'igual7113', 'html': HTML, 'ref': REF, 'semilla': SEMILLA, 'casos': 0, 'acciones': 0, 'hojas_leidas': 0,
         'contanos_hoja': 0, 'contanos_6bx4': 0, 'noche': 0, 'bienvenida_ajustes_nada': 0, 'pick_visto': 0, 'pick_ausente_ok': 0, 'pick_falta_menor_que_sobra': 0, 'pick_sobra_menor_que_falta': 0,
         'toque_sobra_ok': 0, 'esp_ok': 0, 'esp_n': len([1 for v in ESP.values() if v]), 'con_aguinaldo': 0, 'topes_que_muerden': 0, 'pasos_vistos_primero': 0,
         'control_6bq_n': 0, 'control_6bq_deudas': 0, 'control_6bq_hoy': 0, 'control_6bq2': 0, 'control_n': 0, 'control_agui': 0, 'control_tope': 0, 'control_orden': 0, 'control_wineed': 0, 'control_toque': 0, 'toque_paso_n': 0, 'fallan': []}
    pantalla = None
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CHROME)
        pgs = [await abrir(br, nuevo, False, 'nueva', F0), await abrir(br, viejo, True, 'v7.113 (parcheada)', F0)]
        pg_cruda = await abrir(br, viejo_crudo, True, 'v7.113 cruda', F0)
        pg_sin6bq = await abrir(br, viejo_sin6bq, True, 'v7.113 sin 6bq', F0)
        pg_sin6bu9 = await abrir(br, P.parchear_ref(pv_sin6bu9).encode('utf-8'), True, 'v7.113 sin 6bu9_todo', F0)   # permitido7116, F
        pg_medir = await abrir(br, nuevo, False, 'nueva (medir el aviso del paso 2)', F0)   # permitido7116, F: aparte, para no tocar la historia de la que se compara
        dic = [json.loads(await pg.evaluate("()=>JSON.stringify({es:I18N.es,en:I18N.en})")) for pg in pgs]
        R['diccionario'] = revisar_diccionario(*dic)   # lo que cambió (para leerlo)
        R['diccionario_malo'] = P.revisar_diccionario(*dic)   # v7.114: solo las claves de permitido7114.TEXTOS, con el texto del spec; save_fail en inglés no
        R['ok_diccionario'] = R['diccionario_malo'] == {} and all(dic[0][lg][k] == v for lg in ('es', 'en') for k, v in NUEVAS[lg].items())
        vnuevo = await pgs[0].evaluate("()=>typeof APP_V==='undefined'?null:APP_V")
        R['app_v'] = vnuevo
        R['sw_solo_cache'] = revisar_sw(vnuevo)
        R['app_cambios'], R['ok_app_cambios'] = revisar_app_cambios()
        for k, (nom, st, dia, con, enorme) in enumerate(casos):
            R['casos'] += 1
            wiAmt = [300000, 150000.5 if con else 150000, 1000][k % 3]
            xAmt = [(k * 37 % 100) / 100, ([0, .5, .3, .7, .01] if con else [0, 1, 2, 7, 13])[k % 5]]
            a = await cargar_leer(pgs[0], st, dia, wiAmt, xAmt, F0, nom)
            b = await cargar_leer(pgs[1], st, dia, wiAmt, xAmt, F0, nom)
            R['hojas_leidas'] += len(a['hojas'])
            Q.normaliza(a, CQ)   # v7.116 · spec 6bx.5 c: achWait se quita de lo guardado de la nueva y se revisa
            P.normaliza(a, CU); P.normaliza_ref(b)   # v7.114 · spec 6bp.1, 6n.8 c, 6bo.8 a: lo permitido se quita de la nueva y se cuenta
            a6, b6 = copy.deepcopy(a), copy.deepcopy(b)
            c9 = P.normaliza_ref(await cargar_leer(pg_sin6bu9, st, dia, wiAmt, xAmt, F0, nom)) if Q.p2_ref_si_nueva_no(a, b) else None
            Q.quitar_aviso_p2(a6, b6, c9, CP)   # v7.116 · spec 6bu.9 (116-Q56, Q57, Q58): el renglón wz_budget_all se revisa aparte, abajo
            m6 = P.permitir_6bs(a6, b6, CU)   # v7.114 · spec 6bs (N3, N4 y N5): las compras a cuotas de las tres clases se comprueban contra el spec y se tapan en copias
            dif, pant = comparar(a6, b6)
            if m6: dif['cuotas_6bs'] = m6
            mn = P.revisar_nuevo(a, CU)   # v7.114 · spec 6bo.8 b y 6bo.9: las tarjetas que se quitaron, contra el spec
            if mn: dif['tarjetas_6bo'] = mn
            if a['respaldo'] != {'bandera': 'undefined', 'SY': False} or b['respaldo'] != {'bandera': 'undefined', 'SY': False}:
                dif['respaldo_prendido'] = {'nueva': a['respaldo'], 'v7113': b['respaldo']}
            if a['appv'] != vnuevo or b['appv'] != APP_V_REF:
                dif['appv'] = [a['appv'], b['appv']]
            mp_ = revisar_pick(a, b, R)
            if mp_: dif['pick_6bn9'] = mp_
            me = revisar_esp(nom, a, R)
            if me: dif['cifras_del_spec'] = me
            sp = json.loads(b['igSpec'])
            if isinstance(sp, dict):
                R['con_aguinaldo'] += 1
                if sp['topeMuerde']: R['topes_que_muerden'] += 1
            if re.match(r"\d{4}-(11|12)-", dia) and dia <= '2026-12-20' and 'Tu aguinaldo' in a['tabs']['today'] + b['tabs']['today'] and a['lang'] == 'es':
                R['pasos_vistos_primero'] += 1
            if nom == 'bienvenida' and a['ajModo'] == 'nada' and b['ajModo'] == 'nada': R['bienvenida_ajustes_nada'] += 1   # v7.116 · spec 6bx.4: en la bienvenida, Ajustes no abre
            if a['dark']: R['noche'] += 1
            # el control: la referencia SIN los parches de 6bn
            if k < nf or k % CTRL == 0:
                R['control_n'] += 1
                c = P.normaliza_ref(await cargar_leer(pg_cruda, st, dia, wiAmt, xAmt, F0, nom))
                dc, _ = comparar(a, c)
                if 'agui' in dc: R['control_agui'] += 1
                if isinstance(sp, dict) and sp['topeMuerde'] and 'agui' in dc: R['control_tope'] += 1
                if 'tab_today' in dc: R['control_orden'] += 1
                if any(x.startswith('hoja_wi_') or x == 'hoja_extra' or x == 'xprev' for x in dc): R['control_wineed'] += 1
            # el control de 6bq: la referencia SIN los parches de 6bq.5b 1, 6bq.5b 2 y 6bq.2 tiene que dar distinto en Deudas (con deudas) y en Hoy
            if k % CTRL6BQ == 0 or nom == 'sin_deudas_ni_pagos':
                R['control_6bq_n'] += 1
                c = P.normaliza_ref(await cargar_leer(pg_sin6bq, st, dia, wiAmt, xAmt, F0, nom))
                dc, _ = comparar(a, c)
                if 'tab_debts' in dc: R['control_6bq_deudas'] += 1
                if 'tab_today' in dc: R['control_6bq_hoy'] += 1
                if nom == 'sin_deudas_ni_pagos' and 'tab_today' in dc and 'Tu próximo pago' in dc['tab_today']['v7113']: R['control_6bq2'] += 1
            # Contanos: la hoja es la misma, con la versión
            if k < nf:
                ha = await pgs[0].evaluate(CONTANOS); hb = await pgs[1].evaluate(CONTANOS)
                if ha and hb and ha['linea'] == hb['linea'].replace(APP_V_REF, vnuevo) and ha['linea'].startswith(f'Homecoming {vnuevo} · 390 × 844 · ') \
                        and ha['txt'] == hb['txt'].replace(APP_V_REF, vnuevo) and ha['h3'] == hb['h3'] and ha['ta'] and hb['ta'] and ha['dark'] == hb['dark']:
                    R['contanos_hoja'] += 1
                elif ha is None and hb is None and nom == 'bienvenida': R['contanos_6bx4'] += 1   # v7.116 · spec 6bx.4: sin Ajustes en la bienvenida, Contanos no se alcanza
                else: dif['contanos_hoja'] = {'nueva': ha, 'v7113': hb}
            # guardado después de tocar
            if k < nf or k % ACC == 0:
                R['acciones'] += 1
                A = []
                ch = [k % 2, (k * 53 % 100) / 100, ([0, .5, .3, .7, .01] if con else [0, 1, 3])[k % (5 if con else 3)]]
                for pg in pgs:
                    await pg.evaluate(SEMBRAR)
                    A.append(await acciones(pg, ch))
                A[0] = P.normaliza_acciones(Q.normaliza_acciones(A[0], CQ), CU); A[1] = P.normaliza_acciones_ref(A[1])   # v7.114 · lo permitido (permitido7114, C); v7.116 · 6bx.5 c
                m6a = P.permitir_6bs_acciones(A[0], A[1], CU)   # v7.114 · spec 6bs.1 punto 6: la tarjeta de Hoy después de tocar
                if m6a: dif['cuotas_6bs_despues_de_tocar'] = m6a
                if A[0] != A[1]:
                    dif['despues_de_tocar'] = primera_dif(A[0], A[1])
                if any(isinstance(x, dict) and 'campo' in x for x in A[1]): R['toque_paso_n'] += 1
                if nom.startswith('agui_otro_anio') and any(isinstance(x, dict) and 'campo' in x for x in A[1]):
                    await pg_cruda.evaluate(SEMBRAR)
                    await cargar_leer(pg_cruda, st, dia, wiAmt, xAmt, F0, nom)
                    Ac = await acciones(pg_cruda, ch)
                    if Ac != A[1]: R['control_toque'] += 1
            if k < nf or k % 3 == 0:
                await cargar(pgs[0], st, dia, F0)   # el estado de antes de tocar «Ya pagué» y el pago extra
                if k < nf: await pgs[0].evaluate("(v)=>{if(v){S.debts[0].balance=v;}}", POST.get(nom))
                mt = await toque_sobra(pgs[0], b, R)
                if mt: dif['toque_sobra_6bn9'] = mt
            # v7.116 · spec 6bu.9 con 116-Q56, 116-Q57 y 116-Q58 (permitido7116, F): el aviso del paso 2 contra la regla, medida en la pantalla de la nueva
            await cargar(pg_medir, st, dia, F0)
            if nom in POST: await pg_medir.evaluate("(v)=>{S.debts[0].balance=v;}", POST[nom])
            mp2 = Q.revisar_p2(a, b, await Q.medir_p2(pg_medir, a), CP, nom)
            if mp2: dif['aviso_p2_6bu9'] = mp2
            if dif:
                R['fallan'].append({'caso': nom, 'dia': dia, 'centimos': con, 'que': dif, 'estado': st if len(R['fallan']) < 3 else None})
                if pantalla is None and pant: pantalla = {'caso': nom, **pant}
        await br.close()
    for d in TMP: shutil.rmtree(d, True)
    R['errores_consola'] = ERRS[:10]
    R['permitido_v7114'] = {k: (v[:5] if isinstance(v, list) else v) for k, v in CU.items()}
    # los permisos de la v7.114 se usaron de verdad y bien: colores enteros de 0 a 11 y ninguno raro, la fila «Color» solo en la hoja de la deuda,
    # las dos tarjetas de 6bo vistas, el espacio que no parte visto, y la referencia sin los parches de 6bq da distinto
    R['ok_permitido_v7114'] = (CU['color_bien'] > 0 and CU['color_raro'] == 0 and CU['filas_color'] > 0 and not CU['fila_en_otro_lado'] and CU['pd30'] > 0
                               and CU['yp'] > 0 and CU['yp_filas_mes'] > 0 and CU['cero_nbsp'] > 0 and R['control_6bq_deudas'] > 0 and R['control_6bq_hoy'] > 0
                               and R['control_6bq2'] > 0)
    R['permitido_v7116'] = {'achWait': {k: (v[:5] if isinstance(v, list) else v) for k, v in CQ.items()}, 'parches_fuera': sorted(Q.sin_env())}
    R['ok_permitido_v7116'] = Q.ok_cuenta(CQ)   # v7.116 · spec 6bx.5 c: achWait visto con algo adentro y nunca raro
    R['aviso_p2'] = {k: (v if not isinstance(v, list) else len(v)) for k, v in CP.items()}   # v7.116 · spec 6bu.9 (116-Q56, Q57, Q58)
    R['aviso_p2_distintos_primeros'] = CP['p2_distintos_de_la_ref'][:3]
    R['ok_aviso_p2'] = Q.ok_p2(CP)   # nunca contra la regla, y visto saliendo y no saliendo
    R['ok_todo_igual'] = not R['fallan']
    R['ok_sin_errores'] = not ERRS
    R['ok_sw'] = R['sw_solo_cache']
    nq = lambda x: R[x] > 0
    nb = len([1 for c in casos[:nf] if c[0] == 'bienvenida'])
    R['ok_controles'] = (R['contanos_hoja'] == nf - nb and R['contanos_6bx4'] == nb and R['bienvenida_ajustes_nada'] == nb and R['esp_ok'] == R['esp_n'] and all(nq(x) for x in (
        'acciones', 'noche', 'pick_visto', 'pick_ausente_ok', 'pick_falta_menor_que_sobra', 'pick_sobra_menor_que_falta', 'toque_sobra_ok',
        'topes_que_muerden', 'pasos_vistos_primero', 'toque_paso_n', 'control_agui', 'control_tope', 'control_orden', 'control_wineed', 'control_toque')) and R['ok_app_cambios'])
    if os.environ.get('FALLAS'):   # todos los estados distintos, para leerlos uno por uno
        json.dump({'fallan': R['fallan'], 'errores': ERRS, 'aviso_p2_distintos': CP['p2_distintos_de_la_ref']}, open(os.environ['FALLAS'], 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=str)
    R['fallan_n'] = len(R['fallan']); R['fallan'] = R['fallan'][:12]
    R['pantalla_del_primero'] = pantalla
    R['pasa'] = R['ok_todo_igual'] and R['ok_sin_errores'] and R['ok_diccionario'] and R['ok_sw'] and R['ok_controles'] and R['ok_permitido_v7114'] and R['ok_permitido_v7116'] and R['ok_aviso_p2']
    print(json.dumps(R, ensure_ascii=False, indent=1))
    assert R['pasa'], 'igual7113 falla: %d estados distintos de la v7.113 parcheada (el primero: %s); diccionario %s; sw %s; controles %s; permitido v7.114 %s; errores %d' % (
        R['fallan_n'], R['fallan'][0]['caso'] if R['fallan'] else '-', 'bien' if R['ok_diccionario'] else 'MAL: ' + json.dumps(R['diccionario_malo'], ensure_ascii=False),
        'bien' if R['ok_sw'] else 'MAL', 'bien' if R['ok_controles'] else 'MAL', 'bien' if R['ok_permitido_v7114'] else 'MAL', len(ERRS))


if __name__ == '__main__':
    asyncio.run(main())
