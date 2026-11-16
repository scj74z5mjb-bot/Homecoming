# Casos fijos del revisor · v7.70 PRO construido · 21 oct 2026. Los números esperados salen del spec 6q.3 (N2, N5, N6, N9, N10) y de C2, C3,
# C5 y C7 del borrador v6, nunca de la pantalla. Cada caso además pasa por la misma comparación con modelo70.py que r70_cuenta.py.
# Uso: APP_HTML=/ruta/app/index.html CHROME=/ruta/chrome python3 -I r70_fijos.py      (sale 0 si todo calza, 1 si no)
import os, sys, json, copy
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ)
sys.argv = [sys.argv[0], '0']
src = open(os.path.join(AQ, 'r70_cuenta.py'), encoding='utf-8').read(); src = src[:src.index('\nmain()')]
R = {'__file__': os.path.join(AQ, 'r70_cuenta.py'), '__name__': 'fijos'}; exec(compile(src, 'r70_cuenta.py', 'exec'), R)
from playwright.sync_api import sync_playwright

def base(**kw):
    s = {'cur': '₡', 'lang': 'es', 'salary': 1050000, 'essentials': 400000, 'debts': [], 'budget': 0, 'method': 'snowball', 'payday': 30, 'payments': [],
         'fund': {'balance': 0, 'monthly': 0, 'log': []}, 'yearly': [], 'pro': {'on': True, 'g': [], 'q': {'on': False, 'a': 0}}, '_hoy': '2026-10-20', '_hora': '10:00'}
    for k, v in kw.items(): s[k] = v
    return s
def gasto(i, d, a, k='gus'): return {'id': f'f{i}', 'd': d, 'a': a, 'k': k, 'g': 'b' if k in ('com', 'pas', 'rec') else 'q', 'm': '', 'src': 'mano'}
def quin(s, a, gs=()): s = copy.deepcopy(s); s['pro']['q'] = {'on': True, 'a': a}; s['pro']['g'] = list(gs); return s

C = []   # (nombre, estado, {lo que se espera}); claves: box=(k, n), per, r, d, q=(c1, c2), ph=texto o None, tline, essline, bars=set, sinbox
# N2 · los ejemplos del spec
N2 = base(pro={'on': True, 'g': [gasto(1, '2026-10-18', 35000)], 'q': {'on': False, 'a': 0}})
C.append(('N2 · 20 oct, día de pago 30', N2, {'d': 10, 'r': 615000, 'per': 61500, 'box': ('week', 430000)}))
C.append(('N2 · 25 oct: Hasta el 30', dict(N2, _hoy='2026-10-25'), {'d': 5, 'box': ('until', 615000), 'eb': 'Hasta el 30'}))
C.append(('N2 · d 20, r 2,859 → ₡0', base(salary=402859, _hoy='2026-10-10'), {'d': 20, 'box': ('week', 0), 'num': '₡0'}))
C.append(('N2 · d 20, r 2,860 → ₡1,000', base(salary=402860, _hoy='2026-10-10'), {'d': 20, 'box': ('week', 1000)}))
C.append(('N2 · por día 999 → ₡6,000', base(salary=419980, _hoy='2026-10-10'), {'per': 999, 'box': ('week', 6000)}))
C.append(('N2 · por día 1,000 → ₡7,000', base(salary=420000, _hoy='2026-10-10'), {'per': 1000, 'box': ('week', 7000)}))
# C3 · los bordes de d
for hoy, d, k in (('2026-10-29', 1, 'until'), ('2026-10-24', 6, 'until'), ('2026-10-23', 7, 'week'), ('2026-10-22', 8, 'week'), ('2026-09-30', 30, 'week'), ('2026-10-30', 31, 'week')):
    C.append((f'C3 · d = {d} ({hoy})', dict(N2, _hoy=hoy, pro={'on': True, 'g': [], 'q': {'on': False, 'a': 0}}), {'d': d, 'boxk': k}))
C.append(('C3 · d = 7 a las 15:00', dict(N2, _hoy='2026-10-23', _hora='15:00', pro={'on': True, 'g': [], 'q': {'on': False, 'a': 0}}), {'d': 7, 'boxk': 'week'}))
C.append(('C3 · d = 8 a las 23:55', dict(N2, _hoy='2026-10-22', _hora='23:55', pro={'on': True, 'g': [], 'q': {'on': False, 'a': 0}}), {'d': 8, 'boxk': 'week'}))
C.append(('C3 · G = free (r = 0)', base(pro={'on': True, 'g': [gasto(1, '2026-10-18', 650000)], 'q': {'on': False, 'a': 0}}), {'box': ('week', 0), 'tline': 'Gastaste ₡650,000'}))
C.append(('C3 · G > free', base(pro={'on': True, 'g': [gasto(1, '2026-10-18', 650001)], 'q': {'on': False, 'a': 0}}), {'box': ('short', 1), 'tline': 'No alcanza por ₡1'}))
C.append(('C3 · free = 0 con gastos: sin cajita, sin barra ni línea del total', base(salary=400000, pro={'on': True, 'g': [gasto(1, '2026-10-18', 5000)], 'q': {'on': False, 'a': 0}}), {'sinbox': True, 'tline': None, 'sintot': True}))
C.append(('C3 · free < 0', base(salary=300000), {'sinbox': True, 'sintot': True}))
C.append(('C3 · ess = 0: nada del PRO', base(essentials=0), {'sinbox': True, 'nobars': True}))
C.append(('C3 · en dólares, st = 1', base(cur='$', salary=1050, essentials=400, pro={'on': True, 'g': [gasto(1, '2026-10-18', 35)], 'q': {'on': False, 'a': 0}}), {'d': 10, 'per': 61, 'box': ('week', 427)}))
# C2 · el período y lo básico
gb = [gasto(1, '2026-09-29', 1000), gasto(2, '2026-09-30', 2000), gasto(3, '2026-10-20', 4000), gasto(4, '2026-10-21', 8000)]
C.append(('C2 · Gustitos en L − 1, L, hoy y mañana', base(pro={'on': True, 'g': gb, 'q': {'on': False, 'a': 0}}), {'r': 650000 - 6000, 'tline': 'Gastaste ₡6,000'}))
gc = [dict(x, k='com', g='b') for x in gb]
C.append(('C2 · Comida en L − 1, L, hoy y mañana (B < ess)', base(pro={'on': True, 'g': gc, 'q': {'on': False, 'a': 0}}), {'r': 650000, 'essline': 'Gastaste ₡6,000', 'tline': None}))
C.append(('C2 · B = ess', base(pro={'on': True, 'g': [gasto(1, '2026-10-01', 400000, 'rec')], 'q': {'on': False, 'a': 0}}), {'r': 650000, 'tline': None}))
C.append(('C2 · B > ess por 1', base(pro={'on': True, 'g': [gasto(1, '2026-10-01', 400001, 'rec')], 'q': {'on': False, 'a': 0}}), {'r': 649999, 'tline': 'Gastaste ₡1'}))
C.append(('C2 · día de pago 31 en noviembre', base(payday=31, _hoy='2026-11-30', pro={'on': True, 'g': [gasto(1, '2026-11-29', 1000), gasto(2, '2026-11-30', 2000)], 'q': {'on': False, 'a': 0}}), {'d': 31, 'r': 650000 - 2000}))
C.append(('C2 · día de pago 31 en febrero', base(payday=31, _hoy='2027-02-28', pro={'on': True, 'g': [gasto(1, '2027-02-27', 1000), gasto(2, '2027-02-28', 2000)], 'q': {'on': False, 'a': 0}}), {'d': 31, 'r': 650000 - 2000}))
C.append(('C2 · hoy es el día de pago', base(_hoy='2026-10-30', pro={'on': True, 'g': [gasto(1, '2026-10-29', 1000), gasto(2, '2026-10-30', 2000)], 'q': {'on': False, 'a': 0}}), {'d': 31, 'r': 650000 - 2000}))
# N9 y N10 · las frases
P = base(salary=1000000, fund={'balance': 0, 'monthly': 200000, 'log': []})
C.append(('N9 · el 20 sin gastos: Pasá ₡100,000', quin(P, 700000), {'q': (500000, -100000), 'ph': 'Pasá ₡100,000 de la otra quincena.'}))
C.append(('N9 · el 10 con ₡450,000: ₡50,000 y sin frase', quin(dict(P, _hoy='2026-10-10'), 700000, [gasto(1, '2026-10-05', 450000)]), {'q': (50000, -100000), 'ph': None}))
C.append(('N10 · el 10 con ₡520,000: no alcanza por ₡20,000', quin(dict(P, _hoy='2026-10-10'), 700000, [gasto(1, '2026-10-05', 520000)]), {'q': (-20000, -100000), 'ph': 'Esta quincena no alcanza por ₡20,000.'}))
P3 = base(salary=800000)
C.append(('P3 caso 1 · −₡50,000 y Pasá ₡50,000', quin(dict(P3, _hoy='2026-10-10'), 300000, [gasto(1, '2026-10-05', 150000)]), {'q': (-50000, 300000), 'ph': 'Pasá ₡50,000 de la otra quincena.'}))
P3b = base(salary=650000)
C.append(('P3 caso 2 · sin gastos: Pasá ₡50,000 (plan)', quin(dict(P3b, _hoy='2026-10-10'), 150000), {'q': (-50000, 300000), 'ph': 'Pasá ₡50,000 de la otra quincena.'}))
C.append(('P3 caso 2 · ₡2,500: −₡52,500 y Pasá ₡52,500', quin(dict(P3b, _hoy='2026-10-10'), 150000, [gasto(1, '2026-10-05', 2500)]), {'q': (-52500, 300000), 'ph': 'Pasá ₡52,500 de la otra quincena.'}))
C.append(('C7 · lo básico ₡400,001, el 20, Comida ₡200,001 desde el 16: Gh = 0', quin(base(salary=1000001, essentials=400001), 600000, [gasto(1, '2026-10-17', 200001, 'com')]), {'Gh': 0}))
C.append(('C7 · el 16 con un gasto del 15', quin(dict(P, _hoy='2026-10-16'), 700000, [gasto(1, '2026-10-15', 30000)]), {'Gh': 0, 'q': (500000, -100000)}))
C.append(('C7 · el 15 con un gasto del 15', quin(dict(P, _hoy='2026-10-15'), 700000, [gasto(1, '2026-10-15', 30000)]), {'Gh': 30000, 'q': (470000, -100000)}))
C.append(('C7 · I < L (día de pago 25, hoy 28): cuenta desde el 16', quin(dict(P, payday=25, _hoy='2026-10-28'), 700000, [gasto(1, '2026-10-17', 10000), gasto(2, '2026-10-26', 20000)]), {'Gh': 30000}))
# N6 · M29 y sus controles (la Tarjeta de ₡1,000,000, mínimo ₡20,000, vence el 20; pago al mes ₡50,000; hoy el 10)
T = {'id': 'tj', 'name': 'Tarjeta', 'type': 'card', 'balance': 1000000, 'apr': 0, 'min': 20000, 'due': 20, 'ins': 0}
Q6 = base(salary=1000000, budget=50000, debts=[T], _hoy='2026-10-10')
qp = {'id': 'g1', 'debt': 'quitada', 'date': '2026-10-05', 'total': 300000, 'interest': 0, 'ins': 0, 'name': 'Préstamo Chico'}
C.append(('N6 · deuda quitada ₡300,000 el 5 con la Tarjeta: ₡50,000 / ₡500,000', quin(dict(Q6, payments=[qp]), 300000), {'q': (50000, 500000)}))
C.append(('N6 · pago de la bienvenida ₡60,000 el 3: ₡50,000 / ₡500,000', quin(dict(Q6, payments=[{'id': 'pre1', 'debt': 'onb1', 'date': '2026-10-03', 'total': 60000, 'interest': 0, 'ins': 0, 'pre': 1, 'name': 'Mi deuda'}]), 300000), {'q': (50000, 500000)}))
C.append(('N6 · sin la Tarjeta: −₡200,000 / ₡500,000', quin(dict(Q6, debts=[], payments=[qp]), 300000), {'q': (-200000, 500000)}))
C.append(('N6 · vence el 15 pesa en la primera', quin(dict(Q6, debts=[dict(T, due=15)]), 300000), {'q': (50000, 500000)}))
C.append(('N6 · vence el 16 pesa en la segunda', quin(dict(Q6, debts=[dict(T, due=16)]), 300000), {'q': (100000, 450000)}))
C.append(('N6 · vence el 31 en noviembre (mes de 30)', quin(dict(Q6, debts=[dict(T, due=31)], _hoy='2026-11-10'), 300000), {'q': (100000, 450000)}))
C.append(('N6 · lo básico y los gastos del año impares', quin(base(salary=1000001, essentials=400001, yearly=[{'id': 'y', 'name': 'Marchamo', 'amount': 12012, 'month': 3}]), 300000), {'q': (300000 - 200000 - 500, 700001 - 200001 - 501)}))
C.append(('N6 · a = inc − 1', quin(base(salary=1000000), 999999), {'q': (799999, -199999), 'ph': 'Pasá ₡199,999 de la otra quincena.'}))

# Agregados después de correr los mutantes (M17, M18b y M52 se le escapaban a App; M18b y M52 también a estos casos)
C.append(('N2 · 20 oct a las 15:00: d sigue en 10', dict(N2, _hora='15:00'), {'d': 10, 'per': 61500, 'box': ('week', 430000)}))
C.append(('N2 · Hasta el 30 con r ₡614,600 → ₡614,000 (hacia abajo)', base(_hoy='2026-10-25', pro={'on': True, 'g': [gasto(1, '2026-10-18', 35400)], 'q': {'on': False, 'a': 0}}), {'box': ('until', 614000), 'r': 614600}))
C.append(('N5 · sin deudas con saldo y sin filas este mes: la barra de deudas llena', base(payday=25, _hoy='2026-11-03', debts=[{'id': 'd0', 'name': 'Tarjeta', 'type': 'card', 'balance': 0, 'apr': 24, 'min': 20000, 'due': 28, 'ins': 0}],
          payments=[{'id': 'p0', 'debt': 'd0', 'date': '2026-10-28', 'total': 50000, 'interest': 0, 'ins': 0}]), {'bar2': 100.0}))

def revisar(nombre, st, esp, A, M, E, dif):
    D = A['dom']; f = []
    def ok(c, msg):
        if not c: f.append(msg)
    b = A['box']
    if 'd' in esp: ok(A['d'] == esp['d'], f"d {A['d']} ≠ {esp['d']}")
    if 'box' in esp: ok(b is not None and (b['k'], b['n']) == esp['box'], f"cajita {b and (b['k'], b['n'])} ≠ {esp['box']}")
    if 'boxk' in esp: ok(b is not None and b['k'] == esp['boxk'], f"cajita {b and b['k']} ≠ {esp['boxk']}")
    if 'r' in esp: ok(b is not None and b['r'] == esp['r'], f"r {b and b['r']} ≠ {esp['r']}")
    if 'per' in esp: ok(b is not None and b.get('per') == esp['per'], f"por día {b and b.get('per')} ≠ {esp['per']}")
    if 'eb' in esp: ok((D['week'] or {}).get('eb') == esp['eb'], f"rótulo {(D['week'] or {}).get('eb')!r} ≠ {esp['eb']!r}")
    if 'num' in esp: ok((D['week'] or {}).get('num') == esp['num'], f"número {(D['week'] or {}).get('num')!r} ≠ {esp['num']!r}")
    if esp.get('sinbox'): ok(b is None and D['week'] is None, 'tiene cajita y no debería')
    if 'tline' in esp: ok(R['norm'](D['tline']) == esp['tline'], f"línea del total {D['tline']!r} ≠ {esp['tline']!r}")
    if 'essline' in esp: ok(R['norm'](D['ess']) == esp['essline'], f"línea de lo básico {D['ess']!r} ≠ {esp['essline']!r}")
    if esp.get('sintot'): ok('4' not in D['bars'], f"barra del total con free ≤ 0: {D['bars']}")
    if 'bar2' in esp: ok(D['bars'].get('2') == esp['bar2'], f"barra de deudas {D['bars'].get('2')} ≠ {esp['bar2']}")
    if esp.get('nobars'): ok(not D['bars'], f"barras sin lo básico: {D['bars']}")
    q = A['quin']
    if 'q' in esp:
        c = q and ((q['qhp'] if q['h'] == 1 else q['q1']), (q['qhp'] if q['h'] == 2 else q['q2']))
        ok(c == esp['q'], f"quincena {c} ≠ {esp['q']}")
    if 'Gh' in esp: ok(q is not None and q['Gh'] == esp['Gh'], f"Gh {q and q['Gh']} ≠ {esp['Gh']}")
    if 'ph' in esp: ok(R['norm'](D['qph']) == esp['ph'], f"frase {D['qph']!r} ≠ {esp['ph']!r}")
    return f + dif

def main():
    malos = []; n = 0
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=os.environ.get('CHROME'))
        ctx = b.new_context(timezone_id='America/Costa_Rica', locale='es-CR', viewport={'width': 390, 'height': 900})
        pg = ctx.new_page(); errs = []
        pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None); pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.clock.set_fixed_time('2026-10-20T10:00:00-06:00'); pg.goto('file://' + os.path.abspath(os.environ['APP_HTML'])); pg.wait_for_timeout(300)
        for nombre, st, esp in C:
            pg.clock.set_fixed_time(f"{st['_hoy']}T{st['_hora']}:00-06:00"); n0 = len(errs)
            pg.evaluate(R['SETUP'], [st]); A = pg.evaluate(R['LEER'])
            M = R['modelo'](R['entradas'](st, A)); E = pg.evaluate(R['ESPERA'], [M, st['lang']])
            f = revisar(nombre, st, esp, A, M, E, R['comparar'](st, A, M, E))
            if len(errs) > n0: f.append(f'consola: {errs[n0:][:2]}')
            n += 1
            if f: malos.append({'caso': nombre, 'falla': f[:6]})
        b.close()
    print(json.dumps({'casos': n, 'fallan': len(malos), 'detalle': malos}, ensure_ascii=False, indent=1))
    sys.exit(1 if malos else 0)

main()
