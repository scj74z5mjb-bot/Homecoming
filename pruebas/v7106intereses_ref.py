"""v7106intereses_ref.py · referencia aparte de la matemática de spec 6bf (v7.106, propuesta): P111 «Cuánto pagaste en intereses este año»
y P113 «Cuánto te ahorrás con tu plan frente a pagar solo el mínimo».

Regla 12: la escribió un agente que NO va a construir la v7.106, solo desde el texto de 6bf.1, 6bf.2 y 6bd.3 (fitRound). No lee el código de
la app (simulate, dueMin, fitRound). Del motor reusa `pruebas/mathcheck.py` (ya es una reimplementación aparte): cents, rank, rank_x, due_min
y sim, que se toman de ese archivo sin correr sus pruebas. La parte «solo el mínimo» está escrita aquí, aparte de sim.

Qué calcula (spec 6bf después de la Revisión xhigh del 6 nov, commit 1f756c84; ver «Cambios» abajo):
  year_interest(payments, debts, today)  6bf.1 · pagos con fecha de este año (del 1 de enero a hoy), deudas quitadas incluidas (con el `name`
        del pago). Cada pago aporta lo que se ve en su fila del historial: round(total − pólizas) − round(capital), con capital =
        max(0, total − intereses − pólizas) y round = la mitad hacia arriba (B3). El total y cada fila son sumas de esos enteros (sin fitRound).
        Filas: deudas con más de ₡0. Sin pagos este año: `sin_pagos_este_anio`; con pagos pero ₡0, no (A2).
  plan_vs_minimum(debts, budget, method) 6bf.2 · intereses de tu plan (sim, con lo que pasa de una deuda a otra) y de «solo el mínimo»
        (cada deuda sola paga cada mes su `min` de hoy tal cual, con céntimos, como el motor en tu plan (A1); nada pasa a otra; lo que sobra
        el último mes se pierde; tope 1200 meses; si el saldo no baja en un mes, no termina). Cada uno se redondea una vez; el ahorro es la
        resta de los dos números mostrados. `frase_mismo`: ahorro ₡0, tu plan dura más de un mes y tiene intereses después de este mes
        (B2 y B2-bis, spec 74f25e06).
        Los dos salen de los saldos que se le pasan: para la base del mes (B1), quien llama pasa los saldos con que empezó el mes.

Cambios del 6 nov (Revisión xhigh, /mnt/project-files/revision/v7106-revision-xhigh-2026-11-06.md): B3 (el año como el historial; antes
suma en céntimos y fitRound), A1 (`min` con céntimos; antes due_min hacia arriba, y la propiedad «mínimo ≥ plan» fallaba con un mínimo como
₡25,000.01 y una deuda al 0 % de turno, caso que el generador nunca armaba: ahora lo arma), A2, B2, y la fila de ₡0 de la compra a cuotas
(C2/C4: ya no sale). Los casos nuevos: minimo_centimos (A1), tres_pagos_centimos (B3), solo_cuotas (B2).

Casos: los datos de ejemplo (sample() de la app, volcados con el reloj fijo en 2026-11-06 12:00 de Costa Rica; VOLCAR=1 vuelve a volcarlos
de la app y comprueba que no cambiaron), ocho casos hechos a mano y 400 al azar (semilla fija) para las propiedades.

Comprobaciones (assert, pueden fallar):
  · en todo caso con número: intereses de solo el mínimo ≥ los de tu plan (redondeados y exactos);
  · las filas por deuda suman el total que se muestra;
  · «solo el mínimo» de varias deudas = la suma de cada deuda sola (nada pasa de una a otra);
  · con dos deudas y el pago igual a la suma de los mínimos, el ahorro es mayor que 0 (en tu plan lo de la que termina pasa a la otra);
  · los números de los casos hechos a mano que se sacaron a mano (ver ESPERADO).
  MUTANTE=rollover rompe a propósito la regla «no pasa» (lo que pagaba una deuda que terminó pasa a la siguiente): tienen que fallar
  la independencia y el caso «dos deudas, pago = mínimos».

Uso (desde pruebas/):
  python v7106intereses_ref.py                         escribe OUT (por defecto /mnt/project-files/app/intereses-muestra/numeros.json)
  OUT=/otra/ruta.json python v7106intereses_ref.py
  MUTANTE=rollover python v7106intereses_ref.py        tiene que terminar en AssertionError
  VOLCAR=1 CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v7106intereses_ref.py   compara el ejemplo con sample() de la app
No compara contra la app (eso lo hace la prueba de la v7.106 cuando exista).
"""
import ast, json, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get('OUT', '/mnt/project-files/app/intereses-muestra/numeros.json')
MUTANTE = os.environ.get('MUTANTE', '')
HOY = '2026-11-06'

# ---------------------------------------------------------------- el motor de mathcheck.py, sin correr sus pruebas
def _motor():
    src = open(os.path.join(AQUI, 'mathcheck.py'), encoding='utf-8').read()
    tree = ast.parse(src)
    keep = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in ('cents', 'rank', 'rank_x', 'due_min', 'sim')]
    ns = {'math': math}
    exec(compile(ast.Module(body=keep, type_ignores=[]), 'mathcheck.py', 'exec'), ns)
    return ns
_M = _motor()
cents, due_min, sim = _M['cents'], _M['due_min'], _M['sim']


def to_c(x):
    """Colones → céntimos enteros (medio céntimo hacia arriba, como cents()). Un monto que no es un número finito cuenta como 0."""
    try:
        x = float(x)
    except (TypeError, ValueError):
        return 0
    if not math.isfinite(x):
        return 0
    return math.floor(x * 100 + 0.5)


def show(c):
    """Céntimos → colones que se muestran (Math.round: la mitad hacia arriba)."""
    return (c + 50) // 100


# ---------------------------------------------------------------- 6bd.3 · fitRound
def fit_round(parts_c, T):
    """parts_c: partes exactas en céntimos (enteros ≥ 0); T: el total que se muestra (colones enteros).
    Cada parte muestra su parte entera; los colones que faltan para T se reparten de a uno: primero las que mostrarían ₡0 teniendo céntimos,
    después las de mayor fracción; en empate, la que va primero. (Entre las que mostrarían ₡0, este archivo también va por mayor fracción y
    después por la que va primero: el spec no dice el orden dentro de ese grupo.) Si sobran colones, se quitan de a uno desde la última."""
    r = [p // 100 for p in parts_c]
    falta = T - sum(r)
    if falta > 0:
        orden = sorted(range(len(parts_c)), key=lambda i: (0 if (r[i] == 0 and parts_c[i] % 100) else 1, -(parts_c[i] % 100), i))
        for i in orden:
            if falta <= 0:
                break
            if parts_c[i] % 100 == 0:
                continue                                  # sin céntimos no recibe colón
            r[i] += 1; falta -= 1
    i = len(r) - 1
    while falta < 0 and i >= 0:                           # no debería pasar
        if r[i] > 0:
            r[i] -= 1; falta += 1
        else:
            i -= 1
    return r


# ---------------------------------------------------------------- 6bf.1 · P111
def interes_del_pago(p):
    """Lo que se ve en la fila del historial (6bf.1, B3): round(total − pólizas) − round(capital), capital = max(0, total − intereses − pólizas)."""
    tot, it, ins = to_c(p.get('total', 0)), to_c(p.get('interest', 0)), to_c(p.get('ins', 0))
    return show(tot - ins) - show(max(0, tot - it - ins))     # show: Math.round, la mitad hacia arriba (también con negativos)


def year_interest(payments, debts, today=HOY):
    y = today[:4]
    names = {d['id']: d.get('name', d['id']) for d in debts}
    order = [d['id'] for d in debts]
    rows = {}; total = 0; futuros = 0; ins_fuera = 0; otros_anios = 0; n = 0; first = {}
    for p in payments:
        dt = str(p.get('date', ''))
        if dt[:4] != y:
            otros_anios += 1
            continue
        if dt[:10] > today:                               # «del 1 de enero a hoy»: uno de este año con fecha después de hoy no cuenta
            futuros += interes_del_pago(p)
            continue
        n += 1
        did = p.get('debt')
        if did not in names:
            names[did] = p.get('name') or did             # deuda quitada: el nombre que tenía (lo trae el pago)
        if did not in first or dt < first[did]:
            first[did] = dt
        it = interes_del_pago(p)
        rows[did] = rows.get(did, 0) + it; total += it
        ins_fuera += to_c(p.get('ins', 0))
    hoy_ids = [d['id'] for d in debts]
    quitadas = sorted([i for i in rows if i not in hoy_ids], key=lambda i: first[i])   # las quitadas por su primer pago (sort estable)
    ids = [i for i in hoy_ids + quitadas if rows.get(i, 0) > 0]
    return {'total': total, 'sin_pagos_este_anio': n == 0, 'pagos_este_anio': n,
            'filas': [{'debt': i, 'name': names[i], 'quitada': i not in hoy_ids, 'muestra': rows[i]} for i in ids],
            'polizas_fuera_c': ins_fuera, 'pagos_de_otros_anios': otros_anios, 'intereses_con_fecha_despues_de_hoy': futuros}


# ---------------------------------------------------------------- 6bf.2 · P113
def solo_minimo_una(d, pago):
    """Una deuda sola paga `pago` cada mes: interés del mes (tasa ÷ 1200 sobre el saldo, a céntimos), primero la póliza, el resto al saldo;
    lo que sobra el último mes se pierde. Devuelve (termina, meses, intereses en colones con céntimos)."""
    bal = float(d['balance']); I = 0.0
    if bal <= .005:
        return True, 0, 0.0
    for m in range(1, 1201):
        antes = bal
        it = cents(max(bal, 0) * d['apr'] / 1200); bal = cents(bal + it); I = cents(I + it)
        pot = cents(pago)
        if d.get('ins', 0) > 0:
            pot = cents(pot - cents(min(d['ins'], pot)))
        bal = cents(bal - cents(min(bal, pot)))
        if bal <= .005:
            return True, m, I
        if bal >= antes - .005:                           # con el pago fijo, si no baja este mes no baja nunca
            return False, None, I
    return False, None, I


def solo_minimo(debts):
    vivas = [d for d in debts if d['balance'] > .005]
    pagos = {d['id']: d['min'] for d in vivas}          # A1: el mínimo tal cual, con céntimos (como lo paga el motor en tu plan)
    if MUTANTE == 'rollover':                             # MAL a propósito: lo que pagaba la que terminó pasa a la siguiente
        ok, n, I, _, _, _, _ = sim(vivas, sum(pagos.values()), 'snowball')
        return {'filas': [{'debt': d['id'], 'name': d['name'], 'pago': pagos[d['id']], 'termina': ok, 'meses': n, 'intereses': I} for d in vivas],
                'termina': ok, 'meses': n, 'intereses': I}
    filas = []
    for d in vivas:
        ok, n, I = solo_minimo_una(d, pagos[d['id']])
        filas.append({'debt': d['id'], 'name': d['name'], 'pago': pagos[d['id']], 'termina': ok, 'meses': n, 'intereses': I})
    tot = sum(to_c(f['intereses']) for f in filas) / 100
    todas = all(f['termina'] for f in filas)
    return {'filas': filas, 'termina': todas, 'meses': max([f['meses'] for f in filas] or [0]) if todas else None, 'intereses': tot}


def plan_vs_minimum(debts, budget, method):
    ok, n, I, payoff, short, _, _ = sim(debts, budget, method)
    sm = solo_minimo(debts)
    # sin número que mostrar (plan corto, plan que no termina, o alguna deuda que no termina con el mínimo): intereses None
    r = {'plan': {'ok': ok, 'corto': short, 'meses': n, 'intereses_c': to_c(I) if ok else None, 'intereses': show(to_c(I)) if ok else None},
         'minimo': {'termina': sm['termina'], 'meses': sm['meses'], 'intereses_c': to_c(sm['intereses']) if sm['termina'] else None,
                    'intereses': show(to_c(sm['intereses'])) if sm['termina'] else None,
                    'no_termina': [f['name'] for f in sm['filas'] if not f['termina']],
                    'filas': [{'name': f['name'], 'pago_al_mes': f['pago'], 'meses': f['meses'], 'intereses_c': to_c(f['intereses'])} for f in sm['filas']]},
         'suma_minimos': sum(due_min(d) for d in debts)}
    if short or not ok:
        r['caso'] = 'sin_comparacion_plan'; r['ahorro'] = None
    elif not sm['termina']:
        r['caso'] = 'minimo_no_termina'; r['ahorro'] = None
    else:
        a = r['minimo']['intereses'] - r['plan']['intereses']
        r['ahorro'] = a; r['caso'] = 'mismo' if a == 0 else 'ahorro'
        # B2 y B2-bis (spec 74f25e06): la frase solo si tu plan dura más de un mes y tiene intereses después de este mes. El mes 1 del motor
        # cobra a cada deuda viva saldo × tasa ÷ 1200 a céntimos; lo que queda de los intereses de tu plan después de eso es «después de este mes»
        mes1 = sum(to_c(cents(max(d['balance'], 0) * d['apr'] / 1200)) for d in debts if d['balance'] > .005)
        r['plan']['intereses_despues_de_este_mes_c'] = r['plan']['intereses_c'] - mes1
        r['frase_mismo'] = a == 0 and (r['plan']['meses'] or 0) > 1 and r['plan']['intereses_despues_de_este_mes_c'] > 0
    if r['ahorro'] is not None and r['plan']['meses'] is not None and r['minimo']['meses'] is not None:
        r['meses_antes'] = r['minimo']['meses'] - r['plan']['meses']
    return r


# ---------------------------------------------------------------- casos
def D(id, name, type, balance, mn, apr=0, ins=0, **k):
    d = {'id': id, 'name': name, 'type': type, 'balance': balance, 'apr': 0 if type == 'cuotas' else apr, 'min': mn, 'due': 15, 'ins': ins}
    d.update(k); return d


def P(id, debt, date, total, interest=0, ins=0, **k):
    p = {'id': id, 'debt': debt, 'date': date, 'total': total, 'interest': interest, 'ins': ins}
    p.update(k); return p


# Datos de ejemplo: S=sample() de la app con el reloj en 2026-11-06 12:00 (America/Costa_Rica); S.debts, S.budget, S.method, S.payments.
EJEMPLO = {
    'debts': [{'id': 'd1', 'name': 'Tarjeta', 'type': 'card', 'balance': 620000, 'apr': 36, 'min': 55500, 'due': 5, 'ins': 0},
              {'id': 'd2', 'name': 'Préstamo del banco', 'type': 'loan', 'balance': 6400000, 'apr': 18, 'min': 165000, 'due': 15, 'ins': 0},
              {'id': 'd3', 'name': 'Carro', 'type': 'loan', 'balance': 9200000, 'apr': 11.5, 'min': 215000, 'due': 20, 'ins': 18000}],
    'budget': 520000, 'method': 'snowball',
    'payments': [{'id': 'p1', 'debt': 'd2', 'date': '2026-08-15', 'total': 165000, 'interest': 98024, 'ins': 0},
                 {'id': 'p2', 'debt': 'd3', 'date': '2026-08-20', 'total': 215000, 'interest': 89200, 'ins': 18000},
                 {'id': 'p3', 'debt': 'd1', 'date': '2026-08-05', 'total': 140000, 'interest': 25569, 'ins': 0},
                 {'id': 'p4', 'debt': 'd2', 'date': '2026-09-15', 'total': 165000, 'interest': 97020, 'ins': 0},
                 {'id': 'p6', 'debt': 'd1', 'date': '2026-09-05', 'total': 140000, 'interest': 22136, 'ins': 0}]}

CASOS = [
    ('ejemplo', 'Datos de ejemplo de la app (tres deudas, pagos de agosto y septiembre)', EJEMPLO),
    ('una_tarjeta', 'Una tarjeta; pagos de este año y uno de diciembre de 2025 que no cuenta', {
        'debts': [D('t1', 'Tarjeta BCR', 'card', 450000, 22500, 36)], 'budget': 60000, 'method': 'snowball',
        'payments': [P('a1', 't1', '2025-12-10', 30000, 14500), P('a2', 't1', '2026-01-10', 30000, 14000),
                     P('a3', 't1', '2026-06-10', 30000, 12500), P('a4', 't1', '2026-10-10', 30000, 11000)]}),
    ('prestamo_poliza', 'Préstamo con póliza y una tarjeta; las pólizas no cuentan como intereses', {
        'debts': [D('l1', 'Préstamo BN', 'loan', 3000000, 95000, 16, 12000), D('t1', 'Tarjeta', 'card', 280000, 18000, 42)],
        'budget': 150000, 'method': 'avalanche',
        'payments': [P('b1', 'l1', '2026-09-15', 95000, 40500, 12000), P('b2', 'l1', '2026-10-15', 95000, 40100, 12000),
                     P('b3', 't1', '2026-10-03', 18000, 9800)]}),
    ('cuotas', 'Compra a cuotas (sin intereses) y una tarjeta; un «Me cayó plata extra» con ₡0 de intereses', {
        'debts': [D('c1', 'Cuotas tele', 'cuotas', 180000, 30000), D('t1', 'Tarjeta', 'card', 350000, 20000, 30)],
        'budget': 70000, 'method': 'snowball',
        'payments': [P('e1', 'c1', '2026-10-01', 30000, 0), P('e2', 't1', '2026-10-05', 20000, 9000),
                     P('e3', 't1', '2026-10-20', 50000, 0, extra=True)]}),
    ('minimo_no_termina', 'Una tarjeta cuyo mínimo (₡25,000) no cubre los intereses (₡30,000): tu plan termina, solo el mínimo no', {
        'debts': [D('t1', 'Tarjeta Davivienda', 'card', 1000000, 25000, 36), D('t2', 'Tienda', 'card', 90000, 8000, 40)],
        'budget': 120000, 'method': 'avalanche',
        'payments': [P('f1', 't1', '2026-10-08', 25000, 30000)]}),
    ('mismo_que_minimo', 'Una deuda y el pago igual a su mínimo: el ahorro es ₡0; pagos solo de 2025: este año ₡0', {
        'debts': [D('l1', 'Préstamo', 'loan', 800000, 40000, 20)], 'budget': 40000, 'method': 'snowball',
        'payments': [P('g1', 'l1', '2025-11-20', 40000, 14200), P('g2', 'l1', '2025-12-20', 40000, 13900)]}),
    ('centimos_quitada', 'Céntimos en todo; pagos de una deuda quitada que cuentan; uno de 2025 y uno con fecha después de hoy que no cuentan', {
        'debts': [D('t1', 'Tarjeta', 'card', 125300.75, 12500.45, 33.33), D('l1', 'Préstamo coop', 'loan', 1500000.50, 52000.60, 14.25, 3500.25)],
        'budget': 80000.35, 'method': 'snowball',
        'payments': [P('h1', 't1', '2026-09-05', 12500.45, 700.20), P('h2', 't1', '2026-10-05', 12500.45, 700.20),
                     P('h3', 'l1', '2026-10-12', 52000.60, 2000.40, 3500.25),
                     P('h4', 'dx', '2026-02-02', 15000, 0.30, name='Tarjeta vieja'), P('h5', 'dx', '2025-11-02', 15000, 5000, name='Tarjeta vieja'),
                     P('h6', 'l1', '2026-12-12', 52000.60, 1999.60, 3500.25)]}),
    ('pago_bajo_minimos', 'El pago al mes no cubre los mínimos: no hay comparación (ya hay su aviso)', {
        'debts': [D('t1', 'Tarjeta BCR', 'card', 450000, 22500, 36)], 'budget': 20000, 'method': 'snowball', 'payments': []}),
    ('dos_deudas_minimos', 'Dos deudas y el pago igual a la suma de los mínimos: solo tu plan pasa lo de la que termina a la otra', {
        'debts': [D('t1', 'Tarjeta', 'card', 60000, 15000, 36), D('l1', 'Préstamo', 'loan', 900000, 30000, 18)],
        'budget': 45000, 'method': 'snowball', 'payments': []}),
    ('minimo_centimos', 'A1: mínimo de ₡25,000.01 y un préstamo al 0 % de turno; pago = los mínimos que muestra la app (₡26,001): ahorro ≥ 0', {
        'debts': [D('l1', 'Préstamo mamá', 'loan', 50000, 1000, 0), D('t1', 'Tarjeta', 'card', 500000, 25000.01, 45)],
        'budget': 26001, 'method': 'snowball', 'payments': []}),
    ('tres_pagos_centimos', 'B3: tres pagos de ₡1,000.50 con ₡10.50 de interés: ₡33, lo mismo que el historial (no ₡32)', {
        'debts': [D('t1', 'Tarjeta', 'card', 30000, 1000.50, 24)], 'budget': 1001, 'method': 'snowball',
        'payments': [P('k1', 't1', '2026-08-02', 1000.50, 10.50), P('k2', 't1', '2026-09-02', 1000.50, 10.50), P('k3', 't1', '2026-10-02', 1000.50, 10.50)]}),
    ('b2bis_termina_este_mes', 'B2-bis: tu plan termina este mes (tarjeta ₡8,000 al 36 % y préstamo ₡20,000 al 0 %, pago ₡60,000): sin la frase', {
        'debts': [D('t', 'Tarjeta', 'card', 8000, 10000, 36), D('a', 'Préstamo mamá', 'loan', 20000, 5000, 0)], 'budget': 60000, 'method': 'snowball', 'payments': []}),
    ('b2bis_cero_despues', 'B2-bis: intereses solo este mes y lo demás al 0 % (tarjeta ₡8,000, préstamo ₡200,000 al 0 %, pago ₡15,000): sin la frase', {
        'debts': [D('t', 'Tarjeta', 'card', 8000, 10000, 36), D('a', 'Préstamo mamá', 'loan', 200000, 5000, 0)], 'budget': 15000, 'method': 'snowball', 'payments': []}),
    ('solo_cuotas', 'B2: solo compras a cuotas: tu plan y el mínimo ₡0, sin la frase de «lo mismo»; pagos este año sin intereses: ₡0 con pagos', {
        'debts': [D('c1', 'Cuotas tele', 'cuotas', 180000, 30000), D('c2', 'Cuotas cel', 'cuotas', 60000, 10000)], 'budget': 80000, 'method': 'snowball',
        'payments': [P('j1', 'c1', '2026-10-01', 30000, 0)]}),
]

# Números sacados a mano (cuentas en el comentario), no con este archivo.
ESPERADO = {
    'ejemplo': {'anio': 331949, 'filas': [47705, 195044, 89200]},          # 25569+22136 ; 98024+97020 ; 89200
    'una_tarjeta': {'anio': 37500},                                        # 14000+12500+11000 (el de 2025 no)
    'prestamo_poliza': {'anio': 90400, 'polizas_fuera': 24000},            # 40500+40100+9800 ; 12000×2 fuera
    'centimos_quitada': {'anio': 3400, 'filas': [1400, 2000]},             # (12500−11800)×2 ; 48500−46500 ; 15000−round(14999.70)=0: sin fila
    'minimo_no_termina': {'no_termina': ['Tarjeta Davivienda']},           # 1,000,000×36/1200 = 30,000 > 25,000
    'tres_pagos_centimos': {'anio': 33, 'filas': [33]},                    # (round(1000.50)=1001 − round(990)=990) × 3
    'solo_cuotas': {'anio': 0, 'filas': [], 'ahorro': 0, 'frase_mismo': False, 'sin_pagos': False},
    'b2bis_termina_este_mes': {'ahorro': 0, 'frase_mismo': False},          # tu plan: 240 + 0, en 1 mes; solo el mínimo: 240 (el préstamo al 0 % tarda 4)
    'b2bis_cero_despues': {'ahorro': 0, 'frase_mismo': False},              # 240 este mes y después todo al 0 %
    'mismo_que_minimo': {'anio': 0, 'ahorro': 0, 'frase_mismo': True},
    'cuotas': {'anio': 9000, 'filas': [9000]},                             # la compra a cuotas no lleva fila (6bf.1)
}


def correr(debts, budget, method, payments):
    return {'anio': year_interest(payments, debts, HOY), 'comparacion': plan_vs_minimum(debts, budget, method)}


def azar(n=400, seed=7106):
    rnd = random.Random(seed); out = []
    for k in range(n):
        ds = []
        for j in range(rnd.randint(1, 5)):
            ty = rnd.choice(['card', 'loan', 'cuotas'])
            if ty == 'cuotas':
                q = rnd.randint(5, 60) * 1000 + rnd.choice([0, 0, .5]); ds.append(D(f'c{j}', f'C{j}', 'cuotas', q * rnd.randint(1, 24), q)); continue
            b = rnd.randint(20, 3000) * 1000 + rnd.choice([0, 0, .75]); apr = rnd.choice([0, 12, 18, 24, 30, 36.48, round(rnd.uniform(1, 45), 2)])
            ins = rnd.choice([0, 0, 1500, 3200.25]) if ty == 'loan' else 0
            mn = max(ins + 1000, round(b * rnd.choice([.02, .03, .05, .1]), -2) + rnd.choice([0, 0, .45, .01, .99]))
            if ty == 'card' and apr > 0 and rnd.random() < .3:              # A1: un mínimo con céntimos que apenas pasa los intereses
                mn = math.floor(b * apr / 1200) + rnd.choice([1, 100, 1000, 5000]) + .01
            if rnd.random() < .2:                                           # A1: préstamo al 0 % de turno con mínimo chico
                ds.append(D(f'z{j}', f'Z{j}', 'loan', rnd.randint(10, 200) * 1000, rnd.choice([500, 1000, 2500]), 0))
            if rnd.random() < .15:
                b = rnd.randint(2, 9) * 1000; mn = max(mn, b + ins + 500)   # debe menos que su mínimo
            ds.append(D(f'd{j}', f'D{j}', ty, b, mn, apr, ins))
        bud = sum(due_min(d) for d in ds) + rnd.choice([0, 0, 1000, 15000.5, 60000, 250000])
        out.append((ds, bud, rnd.choice(['snowball', 'avalanche'])))
    return out


def volcar():
    """Vuelve a sacar sample() de la app (solo para ver que EJEMPLO sigue igual). No calcula nada con la app."""
    import asyncio
    sys.path.insert(0, AQUI)
    import v7101test as T
    from playwright.async_api import async_playwright

    async def go():
        base = T.servir_html(os.path.join(T.REPO, 'app', 'index.html'))
        async with async_playwright() as p:
            b = await p.chromium.launch(executable_path=os.environ.get('CHROME') or None)
            ctx = await b.new_context(timezone_id='America/Costa_Rica', locale='es-CR', service_workers='block')
            pg = await ctx.new_page()
            await pg.clock.set_fixed_time('2026-11-06T12:00:00-06:00')
            await pg.goto(base + '/index.html')
            await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
            d = await pg.evaluate("()=>{const s=sample();return JSON.parse(JSON.stringify({debts:s.debts,budget:s.budget,method:s.method,payments:s.payments}))}")
            await b.close(); return d
    return asyncio.run(go())


def main():
    if os.environ.get('VOLCAR'):
        d = volcar()
        assert d == EJEMPLO, 'sample() de la app cambió: ' + json.dumps(d, ensure_ascii=False)[:600]
        print('VOLCAR: sample() igual a EJEMPLO')
    res = []; fallas = []
    for cid, desc, c in CASOS:
        r = correr(c['debts'], c['budget'], c['method'], c['payments'])
        res.append({'caso': cid, 'que_es': desc, 'hoy': HOY, 'entrada': c, 'salida': r})
        a, k = r['anio'], r['comparacion']
        if sum(f['muestra'] for f in a['filas']) != a['total']:
            fallas.append((cid, 'filas no suman el total', a))
        if k['ahorro'] is not None and not (k['minimo']['intereses'] >= k['plan']['intereses'] and k['minimo']['intereses_c'] >= k['plan']['intereses_c']):
            fallas.append((cid, 'solo el mínimo < tu plan', k['minimo']['intereses'], k['plan']['intereses']))
        e = ESPERADO.get(cid, {})
        if 'anio' in e and a['total'] != e['anio']: fallas.append((cid, 'total del año', a['total'], e['anio']))
        if 'filas' in e and [f['muestra'] for f in a['filas']] != e['filas']: fallas.append((cid, 'filas', [f['muestra'] for f in a['filas']], e['filas']))
        if 'polizas_fuera' in e and a['polizas_fuera_c'] != e['polizas_fuera'] * 100: fallas.append((cid, 'pólizas', a['polizas_fuera_c']))
        if 'ahorro' in e and k['ahorro'] != e['ahorro']: fallas.append((cid, 'ahorro', k['ahorro'], e['ahorro']))
        if 'no_termina' in e and (k['caso'] != 'minimo_no_termina' or k['minimo']['no_termina'] != e['no_termina']): fallas.append((cid, 'no termina', k['caso'], k['minimo']['no_termina']))
        if 'frase_mismo' in e and k.get('frase_mismo') != e['frase_mismo']: fallas.append((cid, 'frase_mismo', k.get('frase_mismo')))
        if 'sin_pagos' in e and a['sin_pagos_este_anio'] != e['sin_pagos']: fallas.append((cid, 'sin pagos este año', a['sin_pagos_este_anio']))
    k = {r['caso']: r['salida']['comparacion'] for r in res}
    if k['pago_bajo_minimos']['caso'] != 'sin_comparacion_plan': fallas.append(('pago_bajo_minimos', k['pago_bajo_minimos']['caso']))
    if not (k['dos_deudas_minimos']['ahorro'] or 0) > 0: fallas.append(('dos_deudas_minimos', 'con el pago = mínimos, tu plan tiene que ahorrar (lo que pasa de una a otra)', k['dos_deudas_minimos']['ahorro']))
    if k['minimo_centimos']['ahorro'] is None or k['minimo_centimos']['ahorro'] < 0: fallas.append(('minimo_centimos', 'A1: ahorro negativo o sin número', k['minimo_centimos']['ahorro']))
    # propiedades al azar
    n_ok = n_no = n_sin = 0; indep_bad = []; menor_bad = []
    for ds, bud, met in azar():
        r = plan_vs_minimum(ds, bud, met)
        if r['ahorro'] is not None:
            n_ok += 1
            if r['ahorro'] < 0 or r['minimo']['intereses_c'] < r['plan']['intereses_c']: menor_bad.append((ds, bud, met, r['ahorro']))
        elif r['caso'] == 'minimo_no_termina': n_no += 1
        else: n_sin += 1
        vivas = [d for d in ds if d['balance'] > .005]
        if len(vivas) > 1:
            junto = solo_minimo(vivas)
            sola = [solo_minimo([d]) for d in vivas]
            if junto['termina'] and (not all(s['termina'] for s in sola) or to_c(junto['intereses']) != sum(to_c(s['intereses']) for s in sola)
                                     or junto['meses'] != max(s['meses'] for s in sola)):
                indep_bad.append([d['id'] for d in vivas])
    if menor_bad: fallas.append(('azar', 'solo el mínimo < tu plan', len(menor_bad), str(menor_bad[0])[:300]))
    if indep_bad: fallas.append(('azar', 'solo el mínimo de varias ≠ suma de cada una sola', len(indep_bad)))
    resumen = {'mutante': MUTANTE or None, 'azar': {'casos': 400, 'con_ahorro': n_ok, 'minimo_no_termina': n_no, 'sin_comparacion': n_sin,
                                                   'minimo_menor_que_plan': len(menor_bad), 'independencia_mal': len(indep_bad)}, 'fallas': fallas}
    for r in res:
        a, c = r['salida']['anio'], r['salida']['comparacion']
        print(json.dumps({'caso': r['caso'], 'anio': a['total'], 'filas': [(f['name'], f['muestra']) for f in a['filas']],
                          'plan': (c['plan']['intereses'], c['plan']['meses']), 'minimo': (c['minimo']['intereses'], c['minimo']['meses']),
                          'ahorro': c['ahorro'], 'tipo': c['caso'], 'no_termina': c['minimo']['no_termina']}, ensure_ascii=False))
    print(json.dumps(resumen, ensure_ascii=False, default=str))
    if not MUTANTE and OUT:
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        with open(OUT, 'w', encoding='utf-8') as f:
            json.dump({'que_es': 'spec 6bf (v7.106): números de referencia de pruebas/v7106intereses_ref.py; montos *_c en céntimos, el resto en colones que se muestran',
                       'hoy': HOY, 'casos': res, 'resumen': resumen}, f, ensure_ascii=False, indent=1)
        print('escrito', OUT)
    assert not fallas, fallas


if __name__ == '__main__':
    main()
