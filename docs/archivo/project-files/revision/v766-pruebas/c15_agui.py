# Prueba del revisor, v7.66, C15 (la sugerencia del aguinaldo en filas). 19 oct. Sin navegador: aritmética exacta (Fraction) con modelo766.py.
# Compara tres órdenes de redondeo:
#   hoy: la cuenta de aguiPlanText (index.html:2042) con cada fila en money();
#   C15: «Para vos» = aguinaldo redondeado − las otras dos filas ya redondeadas (las otras dos, como hoy);
#   primero: se redondean el aguinaldo y el ahorro antes de calcular la meta; «Para vos» es lo que queda.
# Cuenta: filas que no suman el aguinaldo, «Para vos» menor que 0, y en cuántos casos cambia cada fila entre órdenes.
# Uso: python3 c15_agui.py
import sys, os, random
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import modelo766 as M

def fila(ag, f, ess, saldo):
    h = M.agui_hoy(ag, f, ess, saldo); c = M.agui_c15(ag, f, ess, saldo); p = M.agui_redondeo_primero(ag, f, ess, saldo)
    return h, c, p

def contar(casos, nombre, ejemplos=4):
    k = dict(casos=0, hoy_no_suma=0, hoy_vos_neg=0, c15_vos_neg=0, primero_vos_neg=0, primero_no_suma=0, c15_vos_distinto_de_hoy=0,
             primero_fondo_distinto=0, primero_meta_distinta=0, primero_vos_distinto_de_c15=0)
    ej = {}
    for ag, f, ess, saldo in casos:
        h, c, p = fila(ag, f, ess, saldo); k['casos'] += 1
        if h['fondo'] + h['meta'] + h['vos'] != h['ag']: k['hoy_no_suma'] += 1; ej.setdefault('hoy_no_suma', []).append((ag, f, ess, saldo, h))
        if h['vos'] < 0: k['hoy_vos_neg'] += 1
        if c['vos'] < 0: k['c15_vos_neg'] += 1; ej.setdefault('c15_vos_neg', []).append((ag, f, ess, saldo, c))
        if p['vos'] < 0: k['primero_vos_neg'] += 1
        if p['fondo'] + p['meta'] + p['vos'] != p['ag']: k['primero_no_suma'] += 1
        if c['vos'] != h['vos']: k['c15_vos_distinto_de_hoy'] += 1
        if p['fondo'] != h['fondo']: k['primero_fondo_distinto'] += 1; ej.setdefault('primero_fondo_distinto', []).append((ag, f, ess, saldo, h, p))
        if p['meta'] != h['meta']: k['primero_meta_distinta'] += 1; ej.setdefault('primero_meta_distinta', []).append((ag, f, ess, saldo, h, p))
        if p['vos'] != c['vos']: k['primero_vos_distinto_de_c15'] += 1
    print(nombre, k)
    for t, l in ej.items():
        for e in l[:ejemplos]: print('   ', t, [str(x) if not isinstance(x, dict) else {a: str(b) for a, b in x.items() if a != 'vos_crudo'} for x in e])
    return k

# 1. el ejemplo del borrador
h, c, p = fila(100000, 0, 800000, '10000.50')
print('ejemplo del borrador: hoy', {a: str(b) for a, b in h.items()}, 'suma', h['fondo'] + h['meta'] + h['vos'], '| C15', c['vos'], '| primero', p)

# 2. aguinaldos chicos con céntimos (lo que se puede escribir en el campo): 0,01 a 40,00
chicos = []
for ag100 in range(1, 4001):
    ag = Fr(ag100, 100)
    for falta in ('0', '0.25', '0.5', '0.75', '1', '1.5', '2', '5', '100', '10000000'):     # lo que falta para la meta del ahorro (goal − f)
        for saldo in (None, '0.5', '1', '1.5', '3', '10000.50', '99999999'):
            fa = Fr(falta)
            if fa <= 3: chicos.append((ag, 3 - fa, Fr(1), saldo))      # lo básico 1 (meta 3) y el ahorro en 3 − falta
            else: chicos.append((ag, Fr(0), fa / 3, saldo))            # sin ahorro y lo básico en falta ÷ 3
kc = contar(chicos, 'chicos (0,01 a 40)')
mx = max((a for a, f, e, s in chicos if M.agui_c15(a, f, e, s)['vos'] < 0), default=None)
print('   el aguinaldo más grande con «Para vos» < 0 en C15:', mx)

# 3. al azar, montos de verdad (₡10,000 a ₡3,000,000), con céntimos en el aguinaldo, el ahorro, lo básico o el saldo
rng = random.Random(766); azar = []
for _ in range(300000):
    ag = Fr(rng.randint(10000, 3000000)) + (Fr(rng.randint(0, 99), 100) if rng.random() < .4 else 0)
    ess = Fr(rng.randint(0, 1500000)) + (Fr(rng.randint(0, 99), 100) if rng.random() < .3 else 0)
    f = Fr(rng.randint(0, 5000000)) + (Fr(rng.randint(0, 99), 100) if rng.random() < .3 else 0)
    if rng.random() < .3: f = max(Fr(0), 3 * ess - Fr(rng.randint(0, 200000)) - (Fr(rng.choice([0, 25, 50, 75]), 100)))   # el ahorro casi lleno
    saldo = None if rng.random() < .15 else (str(rng.randint(1, 4000000) + rng.choice([0, 0, 0.5, 0.25, 0.75])))
    azar.append((ag, f, ess, saldo))
ka = contar(azar, 'azar (₡10,000 a ₡3,000,000)')

# 4. montos enteros (sin céntimos en ningún lado): ¿suma siempre hoy?
ent = [(Fr(rng.randint(1, 3000000)), Fr(rng.randint(0, 5000000)), Fr(rng.randint(0, 1500000)), None if rng.random() < .15 else str(rng.randint(1, 4000000))) for _ in range(200000)]
ke = contar(ent, 'enteros')
