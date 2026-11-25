# v761rev.py · revisión de la v7.61 (spec 17c, aclaración del 14 oct de noche; F2, aclaración de noche; F5 A): «lo que dice ¿Y si…? y el paso 5 = lo que dice Tu plan y lo que pasa si lo anotás».
# Escrita por quien NO construyó el arreglo (regla 12), desde el spec (17b, 17c, F2, F5 A) y desde las sondas del revisor que halló los errores. No lee el código del arreglo.
# Agregado después por quien construye (15 oct, revisión 2): los casos CEROS (una deuda pagada entera este mes; 4 de las sondas de la revisión 2 y 12 al azar) y `vivos` en objetivo():
# el modelo aparte busca el primer mes en que lo de más le llega a una deuda con saldo hoy (F6). Ver los ajustes del 15 oct en el punto 1.
# Y (15 oct, corrida completa): si este mes no hay lo de más (el pago es igual a los mínimos), objetivo() devuelve None como antes; sin eso tomaba la deuda que recibe lo que se suelta meses después (azar-06 y azar-15 fallaban con f1c8d1b).
# Cambio del 15 oct (spec 8e, ronda 2 de la revisión de la matemática): lo hizo desde el spec un agente que no construyó el arreglo (regla 12). La prueba fallaba 94 veces
# en 78 casos con la app nueva porque sus esperas eran de reglas que el spec reemplazó:
#   - (b) intereses: antes esperaba el ahorro de plan() con los saldos de hoy, antes y después de anotar. 8e.2: sale de los mismos planes que «Terminás» (la base del mes con
#     la regla B de 8e.1, corregida el 15 oct): el plan de «Terminás» sin el pago extra menos el de «Terminás» después de anotarlo. Se calcula con fechaquieta_ref.terminas
#     (h1='B', detalle=True), en `plan_terminas`. La regex ahora lee también un signo menos («₡-2,669 menos» de 8e.2 hace fallar en vez de pasar sin comparar).
#     «N meses antes» / «no cambia» sigue igual (17c: lo que baja «Terminás» de Tu plan al anotarlo).
#   - paso 5, «{name} queda en cero en {mes}» y «pasan a {next}»: antes salían de la simulación desde la base sin la regla B; 8e.1 B dice que «pasan a» y los meses que siguen
#     salen del mismo plan que «Terminás»: ahora salen de `plan_terminas`. Por la misma regla, en objetivo() los meses después del 1 (F6, `vivos`) salen de ese plan;
#     el mes 1 («Lo de más va a», «Empezás por», «Esa plata va a») sigue saliendo del mes 1 del plan desde la base, como dice 8e.1 B.
#   El resto de las comprobaciones no cambió.
# Cambio del 16 oct (spec 8e.5 H4 y 8e.6 H5): lo hizo desde el spec un agente que no construyó el arreglo (regla 12). Fallaba 10 veces en 8 casos por idioma.
#   - 8e.5: el reparto del mes 1 cobra a cada deuda el mayor entre el interés del saldo con que arranca ese reparto y el ya anotado en sus pagos normales
#     (FQ.interes_h4; también en lo que se cobra). Lo usan las partes de F5 A y las filas (base F1), «Lo de más va a», «Empezás por» y el recorrido de
#     ¿Y si…? (base con F5 A), y el plan de «Terminás» (FQ.terminas(..., h4=True)). El final del mes 1 de 8e.1 B no cambia, salvo por las filas nuevas.
#   - 8e.6: ysi_modelo() arma el recorrido de 17c y lo que hay que anotar a cada deuda; se compara con el nombre, las partes de «así, una vez por deuda»
#     y «quedan pagadas todas». Tu plan tiene que nombrar solo la deuda del modelo de F6 (antes bastaba la primera).
#   - ¿Y si…? ya no tiene que nombrar una de las de Tu plan: el spec (8e.5, caso cero-bola) dice que pueden ser distintas (ver el comentario en caso_par).
# Cambio del 16 oct (spec 8e.9 H8): lo hizo desde el spec un agente que no construyó el arreglo (regla 12). Todos los repartos del mes 1 desde la base
#   (las partes de F5 A y las filas, «Lo de más va a», «Empezás por», el recorrido de ¿Y si…? y el mes 1 del plan de «Terminás») se ORDENAN con los
#   saldos con que empezó el mes: base F1 + capital de la plata extra de este mes (FQ.saldos_para_ordenar; lo pagado de más de F5 A ya está en F1).
#   Los montos no cambian de base. Se pasa `orden1` a FQ.simular / FQ.partes_del_mes y h8=True a FQ.terminas (`orden_h8`).
# Cambio del 16 oct (17c, aclaración de la ronda 6 de la revisión, N12): lo hizo desde el spec un agente que no construyó el arreglo (regla 12). Si la deuda
#   del mes ya quedó en ₡0 hoy, el recorrido de ysi_modelo() empieza por la que nombra F6 (`nombrada_f6`, la misma cuenta que «Lo de más va a») y sigue
#   con las demás en el orden del mes. Con la versión de antes fallaba cero-y (es y en: 212 de 214); de los 50 casos de ¿Y si…?, solo cambia cero-y.
#
# Qué comprueba (cada caso en ES y EN, reloj fijo, sin errores de consola):
#   1. rev-1 / rev-1b · el caso del revisor (Tarjeta A ₡100,000 al 36 %; Préstamo B que ya pagó su mínimo de ₡10,000 este mes y queda menor que A; pago ₡60,000; bola de nieve; ¿Y si…? ₡20,000):
#        (a) «Esa plata va a {name}» es la misma que «Lo de más va a {name}» de Tu plan (y la que da el modelo aparte, fechaquieta_ref.py, desde la base del mes);
#        (b) el ahorro de intereses que dice ¿Y si…? es el del plan de «Terminás» (8e.1 B, modelo aparte) antes y después de anotar ese monto con «Anotar un pago extra»
#            (8e.2, desde el 15 oct; antes era plan() con los saldos de hoy); lo anotado se anota de verdad en una página nueva con el mismo estado, y
#            «N meses antes» / «no cambia» es lo que baja «Terminás todo en unos N meses» de Tu plan al anotarlo (17c, aclaración del 15 oct; antes era una nota y comparaba plan()).
#        Ajustes del 15 oct (quien construye, desde el spec y las notas de la primera corrida): (a) acepta cualquiera de las que nombra Tu plan («A y B»: si el plan ya deja A en
#        cero este mes, A no recibe nada); el modelo y «Empezás por» usan la base con F5 A (F6, aclaración del 15 oct).
#   2. azar-NN · 30 variantes con semilla fija (2 o 3 deudas, pagos de este mes que a veces cambian el orden de la bola de nieve y a veces no, bola de nieve y avalancha, montos que alcanzan
#        para una, varias o ninguna): la misma comprobación (a) y (b); además cada nombre y monto de «así, una vez por deuda» tiene que poder anotarse tal cual (el saldo baja justo ese monto).
#   3. p5-* · paso 5 de Armá tu plan (con el estado del caso 1 y con las variantes): «Empezás por» = «Lo de más va a» de Tu plan; la deuda de «queda en cero en {mes}» y el mes salen de un
#        cálculo propio en Python (el plan de «Terminás»: fechaquieta_ref.terminas desde la base del mes, F1/F5 A, con la regla B de 8e.1 en el mes 1; desde el 15 oct);
#        «pasan a {next}» nombra una deuda que todavía tiene saldo ese mes en ese plan, y (15 oct, H6a y punto 17) la primera que recibe lo de más en ese plan desde ese mes.
#   4. f5a-* · F5 A: pagar de más con «Ya pagué» adelanta la fecha ese mismo día. Los meses del paso 2 y del paso 5 son los de fechaquieta_ref.terminas(f5='A') y NO los de f5='B'
#        (la F5 vieja: lo pagado de más no movía la fecha). Si el modelo da lo mismo con A y con B el caso no sirve y la prueba lo dice.
#
# Uso:   CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome python v761rev.py
#        APP=/ruta/a/otro/index.html python v761rev.py     (otra versión de la app; se sirve una copia de app/ con ese index.html)
#        SOLO=rev-1,p5 python v761rev.py                    (los casos cuyo id contiene el texto; coma para varios)
#        IDIOMAS=es (o en) corre un solo idioma; sirve para correr los dos a la vez en dos procesos.
#        LISTAR=1 lista los casos.
# Imprime una línea JSON por caso y por idioma. Usa assert: corre todos, imprime las fallas en stderr y al final sale con código 1 (AssertionError).
import asyncio, os, sys, json, re, random, threading, functools, shutil, tempfile
from decimal import Decimal
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); import fechaquieta_ref as FQ
APP_DIR = os.path.normpath(os.path.join(AQUI, '..', 'app'))
APP = os.path.abspath(os.environ.get('APP') or os.path.join(APP_DIR, 'index.html'))
_tmp = None
if os.path.normpath(APP) == os.path.join(APP_DIR, 'index.html'):
    CARPETA = APP_DIR
else:  # otra versión: copia de app/ (imágenes, manifiesto) con el index.html pedido
    _tmp = tempfile.mkdtemp(prefix='v761rev-'); CARPETA = os.path.join(_tmp, 'app'); shutil.copytree(APP_DIR, CARPETA); shutil.copyfile(APP, os.path.join(CARPETA, 'index.html'))
KEY = re.search(r"const KEY='([^']+)'", open(os.path.join(CARPETA, 'index.html'), encoding='utf8').read()).group(1)

class H(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
while True:
    port = random.randint(20000, 60000)
    try: srv = ThreadingHTTPServer(('127.0.0.1', port), functools.partial(H, directory=CARPETA)); break
    except OSError: continue
threading.Thread(target=srv.serve_forever, daemon=True).start(); BASE = f'http://127.0.0.1:{port}'

HOY = '2026-10-14'
NOTAS = []  # observaciones que no hacen fallar la prueba (el spec no las fija)
MES = {'es': 'enero febrero marzo abril mayo junio julio agosto setiembre octubre noviembre diciembre'.split(), 'en': 'January February March April May June July August September October November December'.split()}
ABR = {'es': 'ene. feb. mar. abr. may. jun. jul. ago. set. oct. nov. dic.'.split(), 'en': 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()}
def en_cal(r, lang):
    """v7.113 · spec 6bl.3 (opción A): «este mes» / «en 1 mes» / «en N meses» con N = meses del plan − 1 (los meses de calendario hasta la fecha)."""
    n = FQ.n_calendario(r)
    return ('este mes' if n == 0 else 'en 1 mes' if n == 1 else f'en {n} meses') if lang == 'es' else ('this month' if n == 0 else 'in 1 month' if n == 1 else f'in {n} months')


def fecha(ym, lang, corta):  # ym = 'AAAA-MM'
    y, m = map(int, ym.split('-'))
    return f"{ABR[lang][m-1]} {y}" if corta else (f"{MES[lang][m-1]} de {y}" if lang == 'es' else f"{MES[lang][m-1]} {y}")

# ---------- datos ----------
def deuda(id, name, type, bal, mn, apr): return {'id': id, 'onb': False, 'name': name, 'type': type, 'balance': bal, 'apr': apr, 'min': mn, 'due': 15, 'ins': 0}
def estado(debts, pays, bud, met, lang):
    return {'lang': lang, 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 900000, 'hours': 173, 'essentials': 400000, 'payday': 30, 'budget': bud, 'method': met,
            'planDone': True, 'debts': debts, 'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'aguinaldo': 0, 'payments': pays, 'toured': True, 'tips': {'today': True, 'debts': True, 'money': True, 'progress': True}}
def redondea(x): return int(x + 0.5)
def armar(base, pagos, bud, met='snowball', fijo=None):
    """base: las deudas el 1.º del mes (dicts de deuda()); pagos: [(id, total, extra)] de este mes.
    Saldo de hoy = base − capital (interés del mes = saldo × tasa ÷ 1200, como «Ya pagó»); fijo = {id: (interés, saldo de hoy)} para fijar a mano lo que el revisor tenía."""
    hoy = [dict(d) for d in base]; ps = []
    for k, (id, tot, extra) in enumerate(pagos):
        d = next(x for x in hoy if x['id'] == id); b = next(x for x in base if x['id'] == id)
        it = 0 if extra else redondea(b['balance'] * d['apr'] / 1200)
        if fijo and id in fijo: it = fijo[id][0]
        d['balance'] = max(0, d['balance'] - max(0, tot - it)); ps.append({'id': f'p{k}', 'debt': id, 'date': '2026-10-05', 'total': tot, 'interest': it, 'ins': 0, 'extra': extra})
    if fijo:
        for id, (it, saldo) in fijo.items(): next(x for x in hoy if x['id'] == id)['balance'] = saldo
    return dict(hoy=hoy, ps=ps, bud=bud, met=met)

# Caso 1, tal como lo dejó el revisor (c8.json, «flip tasas distintas»): B pagó su mínimo, hoy debe ₡97,100 (con ₡1,050 de interés anotado el día 1 debía ₡106,050); con el spec: «va a Tarjeta A», ₡4,702
A1 = deuda('a', 'Tarjeta A', 'card', 100000, 10000, 36)
B1 = deuda('b', 'Préstamo B', 'loan', 106050, 10000, 12)
REV1 = armar([A1, B1], [('b', 10000, False)], 60000, fijo={'b': (1050, 97100)})
# Caso 1b, con las cuentas redondas del encargo (B debía ₡105,000 el día 1, interés del mes ₡1,050 al 12 %, pagó ₡10,000 y hoy debe ₡96,050)
B1b = deuda('b', 'Préstamo B', 'loan', 105000, 10000, 12)
REV1B = armar([A1, B1b], [('b', 10000, False)], 60000)

# ---------- 30 variantes con semilla fija ----------
NOMBRES = ['Tarjeta Roja', 'Banco Azul', 'Moto Verde']
def objetivo(debts, bud, met, vivos=None, sig=None, int1=None, orden1=None):
    """la deuda que el modelo aparte manda lo de más: el primer mes en que lo de más le llega a alguna de `vivos` (las que tienen saldo hoy; spec F6, revisión 2 del 15 oct).
    None si no hay lo de más o ese mes se reparte a dos. Sin `vivos`, el mes 1, como antes.
    `sig` (15 oct, 8e.1 B): el plan de «Terminás» (plan_terminas); el mes 1 sale de la base, como antes, y los meses que siguen salen de `sig`
    `int1` (16 oct, 8e.5 H4): el interés del mes 1 de cada deuda en este reparto (FQ.interes_h4 con la base que se pasa); None, como antes
    `orden1` (16 oct, 8e.9 H8): los saldos para ordenar el mes 1 (orden_h8); None, como antes"""
    r = FQ.simular([FQ.deuda(d['id'], d['balance'], d['apr'], d['min']) for d in debts if d['balance'] > 0], bud, met, int1=int1, orden1=orden1)
    if not r['ok'] or not r['pagos']: return None
    meses = r['pagos'][:1] + ((sig['pagos'][1:] if sig['ok'] else []) if sig is not None else r['pagos'][1:])
    for m, pm in enumerate(meses if vivos is not None else r['pagos'][:1]):
        ex = {d['id']: pm.get(d['id'], Decimal(0)) - FQ.dec(d['min']) for d in debts if d['balance'] > 0}
        todos = [k for k, v in ex.items() if v > 1]
        if m == 0 and not todos: return None   # sin lo de más este mes no hay a quién mandarlo: lo que se suelta después (bola de nieve) no es «lo de más» (antes de esto, con lo de más en 0 se tomaba la siguiente del plan)
        pos = [k for k in todos if vivos is None or k in vivos]
        if pos: return pos[0] if len(pos) == 1 else None
    return None
def variantes():
    rng = random.Random(761); out = []; flips = noflips = 0; intentos = 0
    while len(out) < 30 and intentos < 5000:
        intentos += 1
        n = rng.choice([2, 2, 3]); met = rng.choice(['snowball', 'snowball', 'avalanche'])
        base = []
        for k in range(n):
            bal = rng.randrange(40, 400) * 1000; apr = rng.choice([12, 18, 24, 30, 36]); mn = max(5000, round(bal * 0.05 / 1000) * 1000)
            base.append(deuda('d%d' % k, NOMBRES[k], rng.choice(['card', 'loan']), bal, mn, apr))
        pagos = []
        for d in base:
            modo = rng.choice(['nada', 'nada', 'minimo', 'minimo', 'mas'])
            if modo == 'minimo': pagos.append((d['id'], d['min'], False))
            elif modo == 'mas': pagos.append((d['id'], min(d['balance'] + redondea(d['balance'] * d['apr'] / 1200) - 1000, d['min'] + rng.choice([10, 20, 40, 80]) * 1000), False))
        bud = sum(d['min'] for d in base) + rng.choice([0, 15000, 45000, 100000]); monto = rng.choice([3000, 15000, 45000, 120000, 400000, 2000000])
        est = armar(base, pagos, bud, met)
        if sum(1 for d in est['hoy'] if d['balance'] > 0) < 2: continue
        b1 = objetivo(base, bud, met); b2 = objetivo([d for d in est['hoy']], bud, met)
        flip = b1 is not None and b2 is not None and b1 != b2
        if flip and flips >= 12: continue
        if not flip and noflips >= 18: continue
        flips += flip; noflips += (not flip)
        out.append(dict(id='azar-%02d' % (len(out) + 1), est=est, monto=monto, flip=flip, base=base))
    return out
VARIANTES = variantes()

# ---------- cálculo propio (Python) del plan desde la base del mes ----------
def orden_h8(est):
    """16 oct (8e.9, H8): los saldos con que empezó el mes, para ordenar todos los repartos del mes 1 (base F1 + capital de la plata extra de este mes)"""
    hoy = [FQ.deuda(d['id'], d['balance'], d['apr'], d['min']) for d in est['hoy']]
    pg = [FQ.pago_normal(x['debt'], x['date'], x['total'], x['interest'], 0, x['extra']) for x in est['ps']]
    return FQ.saldos_para_ordenar(hoy, pg, HOY)

def plan_desde_base(est, bud=None, f5='A'):  # f5=None: la base de F1 sin ajustar
    """la base del mes (F1) con F5 A ya aplicada, y la simulación (fechaquieta_ref), para los pasos 2 y 5.
    16 oct (8e.5, H4): la parte de F5 A sale del reparto con la base F1 y la simulación, de la base con F5 A, cada una con el interés
    del mes 1 de FQ.interes_h4 (el mayor entre el de su base y el ya anotado). `plan_desde_base(...)[4]` es ese interés para la base con F5 A."""
    hoy = [FQ.deuda(d['id'], d['balance'], d['apr'], d['min']) for d in est['hoy']]
    pg = [FQ.pago_normal(x['debt'], x['date'], x['total'], x['interest'], 0, x['extra']) for x in est['ps']]
    base = FQ.base_del_mes(hoy, pg, HOY); bud = est['bud'] if bud is None else bud
    o1 = FQ.saldos_para_ordenar(hoy, pg, HOY, base) if f5 == 'A' else None   # 16 oct (8e.9, H8): el orden de los repartos del mes 1
    if f5 == 'A':
        partes, _ = FQ.partes_del_mes(base, bud, est['met'], int1=FQ.interes_h4(base, pg, HOY), orden1=o1)
        if partes is not None:
            pagado = {}
            for p in pg:
                if not p.get('extra'): pagado[p['debt']] = pagado.get(p['debt'], Decimal(0)) + FQ.dec(p['total'])
            nueva = []
            for d, h in zip(base, hoy):
                e = dict(d)
                if d['id'] in pagado:
                    sobra = FQ.a_colones(pagado[d['id']]) - partes.get(d['id'], Decimal(0))
                    if sobra > 0: e['balance'] = max(FQ.dec(h['balance']), FQ.dec(d['balance']) - sobra)
                nueva.append(e)
            base = nueva
    i4 = FQ.interes_h4(base, pg, HOY) if f5 == 'A' else None
    return base, FQ.simular(base, bud, est['met'], int1=i4, orden1=o1), hoy, pg, i4

def plan_terminas(est, partes=()):
    """15 oct (8e.1 B y 8e.2): el plan de «Terminás» del modelo aparte (fechaquieta_ref.terminas, h1='B', detalle=True). `partes` = [(id, monto)]:
    el estado como queda después de anotar cada parte con «Anotar un pago extra» hoy (17c: los saldos de hoy bajan justo ese monto; el pago al mes y el orden no cambian)"""
    hoy = [FQ.deuda(d['id'], d['balance'], d['apr'], d['min']) for d in est['hoy']]
    pg = [FQ.pago_normal(x['debt'], x['date'], x['total'], x['interest'], 0, x['extra']) for x in est['ps']]
    for id, v in partes:
        d = next(x for x in hoy if x['id'] == id); d['balance'] = max(Decimal(0), d['balance'] - FQ.dec(v))
        pg.append(FQ.pago_normal(id, HOY, v, 0, 0, True))
    return FQ.terminas(hoy, pg, HOY, est['bud'], est['met'], h1='B', detalle=True, h4=True, h8=True)[0]   # h4: 8e.5 en el reparto del mes 1; h8: 8e.9, su orden (la plata de ¿Y si…? anotada cuenta como plata extra)

def nombrada_f6(est):
    """la deuda que nombra «Lo de más va a» de Tu plan según el modelo aparte (F6; la misma cuenta que `esp` en caso_par): objetivo() con la base
    del mes con F5 A, solo las que tienen saldo hoy, el plan de «Terminás» para los meses que siguen, el interés de 8e.5 y el orden de 8e.9. None si no hay una sola."""
    b, _r, _h, _p, i4 = plan_desde_base(est, f5='A')
    return objetivo(b, est['bud'], est['met'], vivos={d['id'] for d in est['hoy'] if d['balance'] > 0}, sig=plan_terminas(est), int1=i4, orden1=orden_h8(est))

def ysi_modelo(est, monto):
    """16 oct (spec 17c, 8e.5 y 8e.6 H5), escrito desde el spec por quien no construyó el arreglo: adónde manda ¿Y si…? «Pongo un pago extra» y
    cuánto anotar a cada deuda. Recorrido (17c): las deudas con saldo hoy en el orden en que el mes 1 reparte lo de más (el de «Lo de más va a»,
    F6: la base con F5 A y el interés del mes 1 de 8e.5). Una que el plan ya deja en cero este mes no recibe nada y se pasa a la siguiente.
    Lo que necesita cada una (8e.6): saldo de hoy + interés que falta (el de su base F1 redondeado a colones − el ya anotado, sin bajar de 0)
    + póliza que falta (8e.4) − lo que falta de su fila (8e.5: la parte de la base F1 con el interés de H4, menos lo pagado), hacia arriba a
    colones y sin bajar de 0; con su pago del mes completo, el saldo de hoy. Lo que necesita 0 es la que el plan ya deja en cero.
    Devuelve (partes [(id, monto)], todas: bool, necesita {id: monto}, orden [ids])."""
    hoy = [FQ.deuda(d['id'], d['balance'], d['apr'], d['min']) for d in est['hoy']]
    pg = [FQ.pago_normal(x['debt'], x['date'], x['total'], x['interest'], 0, x['extra']) for x in est['ps']]
    f1 = FQ.base_del_mes(hoy, pg, HOY); b1 = {d['id']: d['balance'] for d in f1}
    partes, _ = FQ.partes_del_mes(f1, est['bud'], est['met'], int1=FQ.interes_h4(f1, pg, HOY), orden1=FQ.saldos_para_ordenar(hoy, pg, HOY, f1))   # 8e.9: el orden de las filas
    _b, rs, _h, _p, _i = plan_desde_base(est)
    if partes is None or not rs['orden']: return None
    nec = {}
    for d in hoy:
        if d['balance'] <= 0: continue
        regs = [x for x in pg if x['debt'] == d['id'] and not x.get('extra') and x['date'][:7] == HOY[:7]]
        pagado = FQ.a_colones(sum((FQ.dec(x['total']) for x in regs), Decimal(0))); parte = partes.get(d['id'], Decimal(0))
        falta = max(Decimal(0), parte - pagado)
        if regs and falta == 0: nec[d['id']] = FQ.techo(d['balance']); continue   # 8e.6: «con su pago del mes completo, el saldo de hoy, como hoy»
        anotado = sum((FQ.dec(x.get('interest', 0)) for x in regs), Decimal(0))
        i_falta = max(Decimal(0), FQ.a_colones(FQ.interes_mes(b1[d['id']], d['apr'])) - anotado)
        nec[d['id']] = max(Decimal(0), FQ.techo(d['balance'] + i_falta + FQ.poliza_que_falta(d, pg, HOY) - falta))
    orden = [i for i in rs['orden'][0] if i in nec]
    # 16 oct (17c, aclaración de la ronda 6 de la revisión, N12), desde el spec por quien no construyó el arreglo: si la deuda del mes (la primera del
    # orden del mes 1) ya quedó en ₡0 hoy, «Esa plata va a» nombra la siguiente del mismo plan (F6) y el recorrido empieza por esa y sigue con las
    # demás en el orden del mes. Antes seguía el orden del mes sin más: en cero-y mandaba ₡500 a Banco Azul y ₡500 a Moto Verde; la app y Tu plan
    # nombran Moto Verde y le mandan los ₡1,000. Si F6 no nombra una sola (objetivo() da None), el recorrido sigue como antes.
    hoy_bal = {d['id']: d['balance'] for d in hoy}
    if rs['orden'][0] and hoy_bal.get(rs['orden'][0][0], Decimal(0)) <= 0:
        nom = nombrada_f6(est)
        if nom in orden: orden = [nom] + [i for i in orden if i != nom]
    resto = Decimal(monto); out = []
    for i in orden:
        if resto <= 0: break
        if nec[i] <= 0: continue
        x = min(resto, nec[i]); out.append((i, int(x))); resto -= x
    return out, resto > 0, {i: int(v) for i, v in nec.items()}, orden

# ---------- página ----------
def num(s): return int(re.sub(r'\D', '', s) or 0) * (-1 if s.strip().startswith('-') else 1)
async def pagina(b, est, lang):
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica')
    pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
    pg.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' and 'Failed to load resource' not in m.text else None)
    await pg.clock.install(time=HOY + 'T10:00:00-06:00')
    await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(estado(est['hoy'], est['ps'], est['bud'], est['met'], lang))])
    await pg.goto(BASE + '/index.html'); await pg.wait_for_timeout(700); pg.errs = errs; return pg

PLAN = "()=>{const P=plan();return {ok:P.ok,months:P.months,interest:P.interest,bal:S.debts.map(d=>[d.id,Math.round(d.balance*100)/100])}}"
async def leer_tuplan(pg, lang):
    await pg.click('#nav [data-tab=debts]'); await pg.wait_for_timeout(450)
    # v8 (spec 6v8.1 fila 31): «Lo de más va a X.» queda escondida en #planOrder (.rc-va-a) y X es la parada resaltada (.rc-va) del camino:
    # se lee la frase escondida y se exige que las paradas resaltadas sean las mismas deudas; si no, los nombres no calzan y la prueba falla
    t = await pg.evaluate("()=>{const pc=document.querySelector('#planCard');let t=pc.innerText;const va=pc.querySelector('#planOrder .rc-va-a');if(va)t=va.textContent+' '+t;return t.replace(/\\s+/g,' ').trim()}")
    rc = await pg.evaluate("()=>document.querySelector('#view .rc-ruta')?[...document.querySelectorAll('#view .rc-ruta .rc-va .rc-nombre')].map(e=>e.textContent.replace(/\\s+/g,' ').trim()):null")
    cand = re.findall(r'Lo de más va a (.+?)\. ' if lang == 'es' else r'What you add on top goes to (.+?)\. ', t + ' ')
    cand = [x for x in cand if x not in ('one debt at a time', 'una sola deuda a la vez')]  # en inglés la frase de arriba («...goes to one debt at a time.») empieza igual
    va = re.match(r'(.*)', cand[-1]) if cand else None
    # v7.113 · spec 6bl.3 (opción A): N de calendario; con 0 y 1 la frase no lleva número: «Terminás todo este mes.» / «Terminás todo en 1 mes.»
    n = re.search(r'Terminás todo (?:en unos (\d+) meses|(este mes)|en (1) mes)' if lang == 'es' else r'Everything is paid (?:in about (\d+) months|(this month)|in (1) month)', t)
    nombres = re.split(r' y | and |, ', va.group(1)) if va else []
    if rc is not None and sorted(rc) != sorted(nombres): nombres = ['(el camino resalta ' + ', '.join(rc) + ')']  # v8 fila 31: la parada resaltada tiene que ser la que nombra la frase
    _ = None  # Tu plan puede nombrar dos: «Lo de más va a A y B» (la primera se paga este mes y lo que sobra pasa a la segunda)
    return dict(txt=t, va_a=va.group(1) if va else None, nombres=nombres, n=(int(n.group(1) or n.group(3) or 0) if n else None))
async def leer_ysi(pg, monto):
    await pg.click('#planCard [data-action=whatif], #view .rc-acciones [data-action=whatif]'); await pg.wait_for_timeout(450)
    await pg.fill('#wAmt', str(monto)); await pg.wait_for_timeout(300)
    return await pg.evaluate("()=>({txt:document.querySelector('#wRes').innerText.replace(/\\s+/g,' ').trim(), how:(document.querySelector('#wRes .hint:not(.wi-same)')||{innerText:''}).innerText.replace(/\\s+/g,' ').trim(), caj:[...document.querySelectorAll('#wRes .cajita')].map(c=>[(c.querySelector('.eyebrow')||{textContent:''}).textContent.trim(),(c.querySelector('.num')||{textContent:''}).textContent.trim()])})")   # v7.65 · 6n.11 (T5): los números van en cajitas; la instrucción es la .hint que no es «no cambia»
async def anotar(pg, id, monto):
    await pg.click('#nav [data-tab=today]'); await pg.wait_for_timeout(450)
    await pg.evaluate("document.querySelector('#extraCard [data-action=extra]').click()"); await pg.wait_for_timeout(450)
    await pg.select_option('#xDebt', id); await pg.fill('#xAmt', str(int(monto))); await pg.wait_for_timeout(150)
  # 6v8.78 (P210): la pregunta «¿De dónde salió?» sale siempre; sin contestar no guarda. «De otro lado» es lo que hacía antes
    if await pg.locator('#xFromSeg [data-v=otro]').is_visible(): await pg.click('#xFromSeg [data-v=otro]'); await pg.wait_for_timeout(200)
    await pg.click('[data-action=extra-confirm]'); await pg.wait_for_timeout(900)

def de_cajitas(caj, txt, todas):
    """v7.65 · 6n.11 (T5): «Terminás antes» → los meses; «Menos intereses» → lo que baja, «Más intereses» → lo que sube (se lee con signo menos, como 8e.8);
    sin cajita de intereses (da ₡0) y con algo que decir de los meses, el ahorro es 0 (antes la frase decía «₡0 menos»)"""
    d = {e: n for e, n in (caj or [])}
    m = next((d[k] for k in ('Terminás antes', 'You finish sooner') if k in d), None)
    antes = int(re.match(r'\d+', m).group()) if m else None
    igual = ('El mes en que terminás todo no cambia' in txt) or ('The month you finish everything stays the same' in txt)
    i = next((num(d[k]) for k in ('Menos intereses', 'Less interest') if k in d), None)
    if i is None: i = next((-num(d[k]) for k in ('Más intereses', 'More interest') if k in d), None)
    if i is None and not todas and (antes is not None or igual): i = 0
    return antes, igual, i

def analizar(txt, how, nombres, caj=()):
    """del texto de ¿Y si…?: meses antes / no cambia / intereses / todas pagadas; las partes de «así, una vez por deuda» (id, monto) en orden; y el primero que nombra el texto"""
    todas = ('Quedan pagadas todas tus deudas' in txt) or ('All your debts get paid off' in txt)   # v7.65 · 6n.11: wi_all / wi_c_all_fund
    antes, igual, interes = de_cajitas(caj, txt, todas)
    partes = []
    for id, nm in nombres.items():
        mm = re.search(r'₡([\d.,]+) (?:a|to) ' + re.escape(nm) + r'(?![\wáéíóúñ])', how)
        if mm: partes.append((mm.start(), id, num(mm.group(1))))
    partes.sort()
    pos = [(txt.find(nm), id) for id, nm in nombres.items() if txt.find(nm) >= 0]
    primero = min(pos)[1] if pos else None
    return dict(antes=antes, igual=igual, interes=interes, todas=todas, partes=[(a, b) for _, a, b in partes], primero=primero,
                sin_plan=('el plan no termina' in txt) or ('never finishes' in txt) or ('Primero hay que cubrir' in txt) or ('First your payments' in txt))

async def caso_par(b, c, lang):
    """¿Y si…? en una página; en otra con el mismo estado, anotar lo que dice con «Anotar un pago extra»; y los dos contra Tu plan y contra el modelo aparte"""
    est = c['est']; nombres = {d['id']: d['name'] for d in est['hoy']}
    pg = await pagina(b, est, lang)
    antes = await pg.evaluate(PLAN); tp0 = await leer_tuplan(pg, lang)
    r = await leer_ysi(pg, c['monto']); a = analizar(r['txt'], r['how'], nombres, r['caj']); errs1 = list(pg.errs); await pg.context.close()
    out = dict(caso=c['id'], lang=lang, monto=c['monto'], flip=c.get('flip'), texto=r['txt'], tuplan_va_a=tp0['va_a'], tuplan_n=tp0['n'], dice_antes=a['antes'], dice_igual=a['igual'], dice_interes=a['interes'], primero=a['primero'], partes=a['partes'])
    fallas = []; notas = []  # notas: lo que se ve pero el spec no fija; no hacen fallar
    def ok(cond, msg):
        if not cond: fallas.append(msg)
    if a['sin_plan']:
        out.update(omitido='la hoja dice que el plan no termina o que no alcanza'); out['ok'] = True; out['fallas'] = []; print(json.dumps(out, ensure_ascii=False)); return []
    ok(a['antes'] is not None or a['igual'] or a['todas'], f'el texto no dice ni «antes» ni «no cambia» ni «todas pagadas»: {r["txt"]}')
    # (a) el nombre
    # spec 17c: «Esa plata va a {name}» es la primera del recorrido, el de Tu plan (la base del mes con F5 A, F6); si Tu plan nombra dos («A y B») y el plan ya deja A en cero este mes, A no recibe nada y va a B (17c, aclaración del 15 oct): basta con que sea una de las que nombra Tu plan. Se probó exigir la última (revisión 2, 15 oct) y no vale: una deuda que ya recibió su pago este mes todavía necesita su saldo de hoy (regla de v7.29) y ¿Y si…? la nombra primero (azar-13 y azar-14). Límite: aquí (a) no ve si nombra una que el plan ya deja en cero; (b) sí mide el ahorro de anotarlo ahí
    # 16 oct (8e.5, consecuencia escrita en el spec, caso cero-bola): ¿Y si…? y «Lo de más va a» son preguntas distintas y pueden nombrar deudas distintas.
    # Antes se exigía que ¿Y si…? nombrara una de las de Tu plan y la misma que el modelo de F6; el spec (17c) solo pide que ¿Y si…? se salte las que el plan
    # ya deja en cero este mes. Ahora: si nombra otra, todas las que nombra Tu plan tienen que quedar en cero este mes (modelo aparte, 8e.6), y el nombre y
    # las partes se comparan con el modelo de ¿Y si…? (ysi_modelo: recorrido de 17c, monto de 8e.6).
    ym = ysi_modelo(est, c['monto']); id_de = {v: k for k, v in nombres.items()}
    if ym: out.update(modelo_ysi_partes=[(nombres[i], v) for i, v in ym[0]], modelo_ysi_todas=ym[1], modelo_necesita={nombres[i]: v for i, v in ym[2].items()})
    en_cero = lambda nm: ym is not None and nm in id_de and ym[2].get(id_de[nm], 0) == 0
    if a['primero'] is not None and tp0['nombres'] and nombres[a['primero']] not in tp0['nombres']:
        ok(all(en_cero(nm) for nm in tp0['nombres']), f'(a) ¿Y si…? manda la plata a «{nombres[a["primero"]]}», Tu plan dice «Lo de más va a {tp0["va_a"]}» y según el modelo aparte (8e.6) el plan no deja en cero este mes a todas las que nombra Tu plan')
    if a['partes'] and tp0['nombres'] and nombres[a['partes'][0][0]] not in tp0['nombres']:
        ok(all(en_cero(nm) for nm in tp0['nombres']), f'(a) la primera parte de «así, una vez por deuda» es {nombres[a["partes"][0][0]]}, Tu plan dice «Lo de más va a {tp0["va_a"]}» y no todas las de Tu plan quedan en cero este mes (modelo aparte)')
    esp = nombrada_f6(est)   # orden1: 8e.9 (H8)  # solo las que tienen saldo hoy; el modelo aparte, con la base del mes y F5 A (F6, aclaración del 15 oct) y el interés de 8e.5
    out['modelo_va_a'] = nombres.get(esp)
    if esp is not None and tp0['nombres']: ok(tp0['nombres'] == [nombres[esp]], f'(a) el modelo aparte manda lo de más a «{nombres[esp]}» (solo a ella) y Tu plan dice «{tp0["va_a"]}»')  # 16 oct: la lista entera, no solo la primera (8e.5, cero-bola: antes «Préstamo Chico y Tarjeta Media», ahora «Préstamo Chico»)
    if ym and ym[0] and a['primero'] is not None: ok(a['primero'] == ym[0][0][0], f'(a) ¿Y si…? dice «{nombres[a["primero"]]}» y el modelo aparte (17c: la primera del recorrido que el plan no deja en cero este mes) dice «{nombres[ym[0][0][0]]}»')
    if ym and a['partes']: ok(a['partes'] == ym[0], f'(8e.6) «así, una vez por deuda» dice {[(nombres[i], v) for i, v in a["partes"]]} y el modelo aparte {[(nombres[i], v) for i, v in ym[0]]} (necesita: { {nombres[i]: v for i, v in ym[2].items()} })')
    if ym: ok(a['todas'] == ym[1], f'(8e.6) la hoja {"dice" if a["todas"] else "no dice"} que quedan pagadas todas y con el modelo aparte ₡{c["monto"]} {"alcanza" if ym[1] else "no alcanza"} (necesita: { {nombres[i]: v for i, v in ym[2].items()} })')
    # lo que se anota: las partes que dice la hoja; si no dice adónde, todo a la que nombra, hasta su saldo
    partes = a['partes'] or ([(a['primero'], min(c['monto'], next(d['balance'] for d in est['hoy'] if d['id'] == a['primero'])))] if a['primero'] else [])
    if a['partes'] and not a['todas']: ok(sum(v for _, v in a['partes']) == c['monto'], f'las partes {a["partes"]} no suman el monto {c["monto"]}')
    pg2 = await pagina(b, est, lang)
    for id, v in partes: await anotar(pg2, id, v)
    despues = await pg2.evaluate(PLAN); tp1 = await leer_tuplan(pg2, lang); errs2 = list(pg2.errs); await pg2.context.close()
    out.update(meses_hoy=antes['months'], meses_anotado=despues['months'], interes_hoy=round(antes['interest']), interes_anotado=round(despues['interest']), tuplan_n_anotado=tp1['n'], anotado=partes)
    # cada parte se anota tal cual: el saldo baja justo ese monto (se anota una vez por deuda)
    for id, v in partes:
        s0 = next(d['balance'] for d in est['hoy'] if d['id'] == id); s1 = next(x[1] for x in despues['bal'] if x[0] == id)
        ok(abs((s0 - s1) - v) < .01, f'anotar ₡{v} a {nombres[id]}: el saldo pasó de {s0} a {s1}, no bajó ₡{v}')
    # (b) lo dicho contra lo anotado
    if a['todas']: ok(despues['months'] <= 1, f'la hoja dice que quedan pagadas todas; anotado el plan sigue en {despues["months"]} meses')
    elif a['antes'] is not None:
        # 17c (aclaración del 15 oct): «N antes» es lo que baja «Terminás todo en unos {m}» de Tu plan al anotarlo (la fecha quieta), no plan() con los saldos de hoy
        ok(tp0['n'] is not None and tp1['n'] is not None and tp0['n'] - a['antes'] == tp1['n'], f'(b) Tu plan decía «unos {tp0["n"]} meses», la hoja «{a["antes"]} antes» y anotado Tu plan dice «unos {tp1["n"]}»')
    elif a['igual']:
        ok(tp0['n'] is not None and tp1['n'] is not None and tp0['n'] == tp1['n'], f'(b) la hoja dice «no cambia»; Tu plan pasa de «unos {tp0["n"]}» a «unos {tp1["n"]}» al anotar')
    # 8e.2 (15 oct): el ahorro sale de los planes de «Terminás» (8e.1 B), sin el pago extra y con él (modelo aparte); antes se comparaba con plan() de la app (saldos de hoy)
    t0 = plan_terminas(est); t1 = plan_terminas(est, partes)
    if t0['ok'] and t1['ok']:
        quiero_i = int(FQ.a_colones(t0['interes_total'] - t1['interes_total']))
        out.update(modelo_interes=[float(t0['interes_total']), float(t1['interes_total'])], quiero_interes=quiero_i, modelo_n=[t0['meses'], t1['meses']])
        if a['interes'] is not None: ok(quiero_i == a['interes'], f'(b) intereses (8e.2): la hoja dice ₡{a["interes"]} menos; el plan de «Terminás» (8e.1 B, modelo aparte) da {t0["interes_total"]:.2f}→{t1["interes_total"]:.2f} (₡{quiero_i} menos)')
        if tp0['n'] is not None and tp1['n'] is not None and (t0['meses'], t1['meses']) != (tp0['n'], tp1['n']):
            notas.append(f'el modelo aparte da {t0["meses"]}→{t1["meses"]} meses y Tu plan dice {tp0["n"]}→{tp1["n"]} (la comparación de intereses usa el modelo)')
    elif a['interes'] is not None: notas.append('el modelo aparte no termina el plan (short/never) y la hoja dice un ahorro: no se compara')
    ok(not errs1 and not errs2, f'errores de consola: {errs1 + errs2}')
    out['ok'] = not fallas; out['fallas'] = fallas; out['notas'] = notas; NOTAS.extend((c['id'] + '/' + lang, n) for n in notas); print(json.dumps(out, ensure_ascii=False)); return fallas

JS_PASO = "n=>{closeSheet(true);wiz=null;wizOpen();for(let k=0;k<12&&wiz&&wiz.step<n;k++){const s=wiz.step;if(s===4){const c=document.querySelector('.wiz [data-action=wiz-choose][data-m='+S.method+']')||document.querySelector('.wiz [data-action=wiz-choose]');if(c)c.click();}else wizNext();if(!wiz||wiz.step===s)break;}return wiz&&wiz.step}"
async def caso_paso5(b, c, lang):
    est = c['est']; nombres = {d['id']: d['name'] for d in est['hoy']}; id_de = {v: k for k, v in nombres.items()}
    pg = await pagina(b, est, lang); tp = await leer_tuplan(pg, lang)
    st = await pg.evaluate(JS_PASO, 5); await pg.wait_for_timeout(400)
    v = await pg.evaluate("()=>{const q=s=>{const e=document.querySelector(s);return e?e.textContent.replace(/\\s+/g,' ').trim():null};return {start:q('.wz-starts .wz-v'),zero:q('.wz-zero .wz-k'),moves:q('.wz-zero .wz-moves'),end:(c=>c&&c.querySelector('.wz-v').textContent.trim())(document.querySelectorAll('.wz-top .wz-stat')[1]),endh:(c=>c&&c.querySelector('.wz-h').textContent.trim())(document.querySelectorAll('.wz-top .wz-stat')[1])}}")
    errs = list(pg.errs); await pg.context.close()
    base, _rs_base, hoy, pgs, i4 = plan_desde_base(est)
    rs = plan_terminas(est)  # 15 oct (8e.1 B): «queda en cero» y «pasan a» salen del plan de «Terminás», no de la simulación desde la base sin la regla B
    out = dict(caso=c['id'], lang=lang, paso=st, tuplan_va_a=tp['va_a'], empezas_por=v['start'], zero=v['zero'], moves=v['moves'], terminas=[v['end'], v['endh']]); fallas = []
    def ok(cond, msg):
        if not cond: fallas.append(msg)
    ok(st == 5, f'no se llegó al paso 5 (paso {st})')
    # «Empezás por» = Tu plan
    f1 = plan_desde_base(est, f5=None)[0]; sobrepago = any(x['balance'] != y['balance'] for x, y in zip(f1, base))  # F5 A movió alguna base: pagaste de más en «Ya pagué»
    out['f5a_activa'] = sobrepago; notas = []
    if tp['nombres']:
        ok(v['start'] == tp['nombres'][0], f'«Empezás por» dice «{v["start"]}» y Tu plan dice «Lo de más va a {tp["va_a"]}»' + (' (con F5 A activa: F6 usa la misma base, aclaración del 15 oct)' if sobrepago else ''))
    esp5 = objetivo(base, est['bud'], est['met'], vivos={d['id'] for d in est['hoy'] if d['balance'] > 0}, sig=rs, int1=i4, orden1=orden_h8(est))   # orden1: 8e.9 (H8); out['modelo_empezas_por'] = nombres.get(esp5)  # int1: 8e.5 (H4), «Empezás por» con la base con F5 A
    if esp5 is not None: ok(v['start'] == nombres[esp5], f'«Empezás por» dice «{v["start"]}» y el plan desde la base (modelo aparte) manda lo de más a «{nombres[esp5]}»')
    # la primera en quedar en cero, calculada aparte (el plan de «Terminás» con la regla B de 8e.1, desde el 15 oct; solo deudas con saldo hoy; si dos caen en el mismo mes, no se fija el nombre)
    prim = None
    if rs['ok']:
        for k, sal in enumerate(rs['saldos']):
            z = [d['id'] for d in est['hoy'] if d['balance'] > .005 and sal.get(d['id'], 0) == 0]
            if z: prim = (z, k); break
    out['modelo_primera'] = prim and ([nombres[i] for i in prim[0]], prim[1])
    if v['zero'] and prim and len(prim[0]) == 1:
        nm = nombres[prim[0][0]]; k = prim[1]; ym = '%04d-%02d' % (2026 + (9 + k) // 12, (9 + k) % 12 + 1)
        quiero = f"{nm} queda en cero en {fecha(ym, lang, False)}" if lang == 'es' else f"{nm} reaches zero in {fecha(ym, lang, False)}"
        out['quiero_zero'] = quiero; ok(v['zero'] == quiero, f'«queda en cero»: la app dice «{v["zero"]}» y el plan de «Terminás» (8e.1 B) da «{quiero}»')
        # «pasan a {next}»: una deuda con saldo todavía ese mes en ese plan
        if v['moves']:
            mm = re.search(r'(?:pasan a|move to) (.+)$', v['moves']); sig = mm.group(1) if mm else None
            out['pasan_a'] = sig
            ok(sig in id_de, f'«pasan a» nombra «{sig}», que no es una deuda del estado')
            if sig in id_de:
                ok(id_de[sig] != prim[0][0], f'«pasan a» nombra la misma que queda en cero: {sig}')
                ok(rs['saldos'][k].get(id_de[sig], Decimal(0)) > 0, f'«pasan a {sig}» pero en el plan de «Terminás» (8e.1 B) {sig} ya no tiene saldo ese mes (saldos al final del mes {k + 1}: { {nombres[i]: float(s) for i, s in rs["saldos"][k].items()} })')
                # 15 oct (8e.1 B con H6a y punto 17): {next} es la primera deuda que recibe lo de más en ese mismo plan desde el mes en que {name} queda en cero y que termina después de ella
                def fin_de(i):
                    for j, sal in enumerate(rs['saldos']):
                        if sal.get(i, Decimal(0)) == 0: return j
                    return len(rs['saldos'])
                quiero_sig = next((i for hit in rs['hits'][k:] for i in hit if i != prim[0][0] and fin_de(i) > k), None)
                out['quiero_pasan_a'] = nombres.get(quiero_sig)
                if quiero_sig is not None: ok(sig == nombres[quiero_sig], f'«pasan a {sig}» y en el plan de «Terminás» (8e.1 B) lo de más pasa a «{nombres[quiero_sig]}» desde el mes {k + 1}')
    elif v['zero'] and prim and len(prim[0]) > 1: out['nota'] = 'dos deudas caen el mismo mes: no se fija el nombre'
    # el mes y los meses de «Terminás» (F2), con el modelo aparte
    r = FQ.terminas([FQ.deuda(d['id'], d['balance'], d['apr'], d['min']) for d in est['hoy']], [FQ.pago_normal(x['debt'], x['date'], x['total'], x['interest'], 0, x['extra']) for x in est['ps']], HOY, est['bud'], est['met'], h4=True, h8=True)   # h4: 8e.5; h8: 8e.9
    if r['ok'] and r['N']:
        qv, qh = fecha(r['fin'], lang, True), en_cal(r, lang)   # v7.113 · spec 6bl.3: N de calendario (meses del plan − 1); «este mes» y «en 1 mes» con 0 y 1
        out['quiero_terminas'] = [qv, qh]; ok([v['end'], v['endh']] == [qv, qh], f'«Terminás»: la app dice {v["end"]} {v["endh"]} y el modelo da {qv} {qh}')
    ok(not errs, f'errores de consola: {errs}')
    out['ok'] = not fallas; out['fallas'] = fallas; out['notas'] = notas; NOTAS.extend((c['id'] + '/' + lang, n) for n in notas); print(json.dumps(out, ensure_ascii=False)); return fallas

# ---------- F5 A ----------
def _caso(nombre, base, pagos, bud=100000, met='snowball'): return dict(id='f5a-' + nombre, est=armar(base, pagos, bud, met))
TAR = deuda('t', 'Tarjeta', 'card', 200000, 20000, 36); PRE = deuda('u', 'Préstamo', 'loan', 900000, 40000, 24)
TAR3 = deuda('t', 'Tarjeta', 'card', 300000, 15000, 36)
F5A = [
    _caso('tarjeta-entera', [TAR3, PRE], [('t', 309000, False)]),                  # ejemplo del spec: ₡300,000 + ₡9,000 de interés cuando el plan pedía ₡60,000
    _caso('tarjeta-entera-minimos', [TAR3, PRE], [('t', 309000, False)], bud=55000),  # con solo los mínimos (paso 2 con ₡0 de más)
    _caso('tarjeta-pagada-de-mas', [TAR, PRE], [('t', 150000, False)]),
    _caso('tarjeta-pagada-de-mas-avalancha', [TAR, PRE], [('t', 130000, False)], met='avalanche'),
    _caso('prestamo-pagado-de-mas', [TAR, PRE], [('u', 400000, False)]),
]
F5A_CONTROL = [_caso('control-menos-de-su-parte', [TAR, PRE], [('t', 30000, False)]), _caso('control-justo-su-parte', [TAR, PRE], [('t', int(FQ.a_colones(plan_desde_base(armar([TAR, PRE], [], 100000))[1]['pagos'][0]['t'])), False)])]  # paga exactamente su parte (y menos de su parte): la fecha no se mueve en el paso 5

async def caso_f5a(b, c, lang, control=False):
    est = c['est']; pg = await pagina(b, est, lang)
    hoy = [FQ.deuda(d['id'], d['balance'], d['apr'], d['min']) for d in est['hoy']]; pgs = [FQ.pago_normal(x['debt'], x['date'], x['total'], x['interest'], 0, x['extra']) for x in est['ps']]
    A5 = FQ.terminas(hoy, pgs, HOY, est['bud'], est['met'], f5='A', h4=True, h8=True); B5 = FQ.terminas(hoy, pgs, HOY, est['bud'], est['met'], f5='B')
    st = await pg.evaluate(JS_PASO, 5); await pg.wait_for_timeout(400)
    v = await pg.evaluate("()=>{const c=document.querySelectorAll('.wz-top .wz-stat')[1];return {v:c&&c.querySelector('.wz-v').textContent.trim(),h:c&&c.querySelector('.wz-h').textContent.trim()}}")
    st2 = await pg.evaluate(JS_PASO, 2); await pg.fill('#wBudget', '0'); await pg.wait_for_timeout(300)
    t2 = await pg.evaluate("()=>document.getElementById('wBudgetR').textContent.trim()"); mins = await pg.evaluate("()=>wizMins(wizAll())")
    A2 = FQ.terminas(hoy, pgs, HOY, mins, est['met'], f5='A', h4=True, h8=True); B2 = FQ.terminas(hoy, pgs, HOY, mins, est['met'], f5='B')
    errs = list(pg.errs); await pg.context.close()
    f5 = lambda r, l: (fecha(r['fin'], l, True), en_cal(r, l))   # v7.113 · spec 6bl.3: meses de calendario
    f2 = lambda r, l: f"{en_cal(r, l)} ({fecha(r['fin'], l, False)})"
    out = dict(caso=c['id'], lang=lang, paso5=[v['v'], v['h']], A5=[A5['N'], A5['fin']], B5=[B5['N'], B5['fin']], paso2=t2, A2=[A2['N'], A2['fin']], B2=[B2['N'], B2['fin']], mins=mins); fallas = []
    def ok(cond, msg):
        if not cond: fallas.append(msg)
    ok(st == 5 and st2 == 2, f'no se llegó a los pasos 5 y 2 ({st}, {st2})')
    ok(list(f5(A5, lang)) == [v['v'], v['h']], f'paso 5: la app dice {v["v"]} {v["h"]} y F5 A (fechaquieta_ref) da {f5(A5, lang)}')
    hay2 = A2['fin'] is not None  # con una deuda pagada entera hoy, el paso 2 cuenta los mínimos de las que quedan y el modelo desde la base no alcanza: solo se mira el paso 5
    out['paso2_comprobado'] = hay2
    if hay2: ok(f2(A2, lang) in t2, f'paso 2 con ₡0 de más: la app dice «{t2}» y F5 A da «{f2(A2, lang)}»')
    if control:  # pagar su parte (la del pago al mes de ₡100,000 del paso 5) o menos no mueve la fecha: A = B. Solo el paso 5: el paso 2 usa otro pago al mes (los mínimos) y su parte es menor
        ok((A5['N'], A5['fin']) == (B5['N'], B5['fin']), 'el control no sirve: en el paso 5 el modelo da distinto con A y con B')
    else:  # el caso tiene que distinguir la F5 A de la vieja, si no no sirve
        ok((A5['N'], A5['fin']) != (B5['N'], B5['fin']) or (hay2 and (A2['N'], A2['fin']) != (B2['N'], B2['fin'])), f'el caso no sirve: F5 A y la F5 vieja dan lo mismo (paso 5 {A5["N"]}, paso 2 {A2["N"]})')
        ok(list(f5(B5, lang)) != [v['v'], v['h']] or (A5['N'], A5['fin']) == (B5['N'], B5['fin']), f'paso 5: la app dice lo de la F5 vieja ({f5(B5, lang)})')
        if hay2: ok(f2(B2, lang) not in t2 or (A2['N'], A2['fin']) == (B2['N'], B2['fin']), f'paso 2: la app dice lo de la F5 vieja («{f2(B2, lang)}»)')
    ok(not errs, f'errores de consola: {errs}')
    out['ok'] = not fallas; out['fallas'] = fallas; print(json.dumps(out, ensure_ascii=False)); return fallas

# Revisión 2 (15 oct): una deuda que quedó en cero hoy con «Ya pagué». La meta de la base es esa deuda; Tu plan, ¿Y si…? y el paso 5 tienen que nombrar la siguiente del mismo plan.
# Los cuatro casos de las sondas de la revisión 2 (X e Y con los saldos de hoy que dejó el revisor) y 12 variantes al azar con al menos una deuda pagada entera este mes.
CA = deuda('a', 'Tarjeta Alta', 'card', 50000, 5000, 36); CB = deuda('b', 'Tarjeta Media', 'card', 300000, 15000, 30); CC = deuda('c', 'Préstamo Chico', 'loan', 20000, 10000, 12)
CERO_AVA = armar([CA, CB, CC], [('a', 51500, False)], 50000, 'avalanche'); CERO_BOLA = armar([CA, CB, CC], [('a', 51500, False)], 50000, 'snowball')
RX = armar([deuda('d0', 'Tarjeta Roja', 'card', 246000, 12000, 24), deuda('d1', 'Banco Azul', 'loan', 212000, 11000, 24), deuda('d2', 'Moto Verde', 'loan', 129000, 6000, 24)], [('d0', 42000, False), ('d2', 131580, False)], 89000, 'snowball')
RY = armar([deuda('d0', 'Tarjeta Roja', 'card', 62000, 3000, 30), deuda('d1', 'Banco Azul', 'card', 75000, 4000, 24), deuda('d2', 'Moto Verde', 'card', 176000, 9000, 18)], [('d0', 63550, False), ('d1', 76000, False), ('d2', 9000, False)], 21000, 'snowball')
def variantes_cero():
    rng = random.Random(762); out = []; intentos = 0
    while len(out) < 12 and intentos < 5000:
        intentos += 1
        n = rng.choice([2, 3, 3]); met = rng.choice(['snowball', 'avalanche'])
        base = []
        for k in range(n):
            bal = rng.randrange(20, 300) * 1000; apr = rng.choice([12, 18, 24, 30, 36]); mn = max(5000, round(bal * 0.05 / 1000) * 1000)
            base.append(deuda('d%d' % k, NOMBRES[k], rng.choice(['card', 'loan']), bal, mn, apr))
        entera = rng.randrange(n); pagos = []
        for k, d in enumerate(base):
            if k == entera: pagos.append((d['id'], d['balance'] + redondea(d['balance'] * d['apr'] / 1200), False))
            elif rng.random() < .4: pagos.append((d['id'], d['min'], False))
        bud = sum(d['min'] for d in base) + rng.choice([0, 10000, 40000]); monto = rng.choice([1000, 15000, 60000, 300000])
        est = armar(base, pagos, bud, met)
        if sum(1 for d in est['hoy'] if d['balance'] > 0) < 2: continue
        out.append(dict(id='cero-%02d' % (len(out) + 1), est=est, monto=monto, base=base))
    return out
CEROS = [dict(id='cero-ava', est=CERO_AVA, monto=10000), dict(id='cero-bola', est=CERO_BOLA, monto=10000), dict(id='cero-x', est=RX, monto=1000), dict(id='cero-y', est=RY, monto=1000)] + variantes_cero()
# 16 oct (8e.9, H8), agregado desde el spec por quien no construyó el arreglo: el ejemplo del spec (ysi_azar.py, semilla 41, caso 97). Bola de nieve, ₡152,001 al mes;
# Tarjeta Roja ₡181,000 al 12 % (el spec no da su mínimo: ₡9,000) y Banco Azul ₡268,000 al 30 % (cuota ₡27,000). Se pagan las dos (₡125,001 y ₡27,000) y después
# ₡100,000 de plata extra a Banco Azul. Con la regla la deuda del mes sigue siendo Tarjeta Roja; sin ella, Banco Azul. Control: la plata extra a la deuda del mes (Tarjeta Roja).
H8V = deuda('v', 'Tarjeta Roja', 'card', 181000, 9000, 12); H8B = deuda('b', 'Banco Azul', 'loan', 268000, 27000, 30)
H8 = [dict(id='h8-ejemplo', est=armar([H8V, H8B], [('v', 125001, False), ('b', 27000, False), ('b', 100000, True)], 152001), monto=20000),
      dict(id='h8-control', est=armar([H8V, H8B], [('v', 125001, False), ('b', 27000, False), ('v', 30000, True)], 152001), monto=20000)]
CASOS_PAR = [dict(id='rev-1', est=REV1, monto=20000), dict(id='rev-1b', est=REV1B, monto=20000)] + VARIANTES + CEROS + H8
CASOS_P5 = [dict(id='p5-rev-1', est=REV1), dict(id='p5-rev-1b', est=REV1B)] + [dict(id='p5-' + c['id'], est=c['est']) for c in VARIANTES + CEROS + H8]

async def main():
    solo = [s for s in os.environ.get('SOLO', '').split(',') if s]
    quiere = lambda id: not solo or any(s in id for s in solo)
    if os.environ.get('LISTAR'):
        for c in CASOS_PAR: print(c['id'], '· ¿Y si…? ₡%d, pago ₡%d, %s, cambia el orden: %s' % (c['monto'], c['est']['bud'], c['est']['met'], c.get('flip')))
        for c in CASOS_P5: print(c['id'])
        for c in F5A + F5A_CONTROL: print(c['id'])
        return
    todas = []; n = 0
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        for lang in [l for l in os.environ.get('IDIOMAS', 'es,en').split(',') if l]:
            for c in CASOS_PAR:
                if quiere(c['id']): n += 1; todas += [(c['id'] + '/' + lang, f) for f in await caso_par(b, c, lang)]
            for c in CASOS_P5:
                if quiere(c['id']): n += 1; todas += [(c['id'] + '/' + lang, f) for f in await caso_paso5(b, c, lang)]
            for c in F5A:
                if quiere(c['id']): n += 1; todas += [(c['id'] + '/' + lang, f) for f in await caso_f5a(b, c, lang)]
            for c in F5A_CONTROL:
                if quiere(c['id']): n += 1; todas += [(c['id'] + '/' + lang, f) for f in await caso_f5a(b, c, lang, control=True)]
        await b.close()
    if _tmp: shutil.rmtree(_tmp, ignore_errors=True)
    malos = sorted(set(k for k, _ in todas))
    for k, f in todas: print('FALLA', k, '·', f, file=sys.stderr)
    for k, t in NOTAS: print('NOTA', k, '·', t, file=sys.stderr)
    print(f'RESUMEN {n - len(malos)} pasan, {len(malos)} fallan de {n} casos/idioma, {len(NOTAS)} notas · {os.path.relpath(APP)}')
    assert not todas, f'{len(todas)} fallas en {len(malos)} casos/idioma (ver arriba)'
    print('TODO PASA', os.path.relpath(APP))
asyncio.run(main())
