"""v6bz/sugerencia_compara.py · compara la regla del autor (sugerencia_regla.sugerir) con la referencia
independiente (sugerencia_ref.ref) en 20,000 entradas al azar (semilla fija) más las 7 filas de la tabla de 6bz.5.

Se importa sugerir; no se lee. Se compara: caso; y cuando hay cuenta, F, B, T, S, meta, n y el mes de llegada.
Imprime cuántas difieren y las primeras 10, y termina con assert.

También mide cuánto cambia la aritmética exacta (Fraction) frente a una cuenta con flotantes (ref_float), para
decir si el redondeo depende de los floats en las entradas que de verdad entran a la app.

Correr: cd pruebas/v6bz && python3 sugerencia_compara.py
"""
import math
import random
import sys
from fractions import Fraction

from sugerencia_ref import ref, TABLA, mes_mas, _fr, MARGEN
from sugerencia_regla import sugerir

SEMILLA = 60205
N = 20000
HOY = (2026, 11)


# --- la misma regla con flotantes, para medir si Fraction cambia algo -----------------------------------
def ref_float(e, f, m, D, cur='₡', hoy_anio=2026, hoy_mes=11):
    e, f, m, D = float(e), float(f), float(m), float(D)
    U = 1000.0 if cur == '₡' else 1.0
    if e <= 0:
        return {'caso': 'sin_basico'}
    if f >= 3 * e - .005:
        return {'caso': 'tres_meses'}
    pasos = [(e * 12 / 52, 'goal_w'), (e, 'goal_1'), (e * 2, 'goal_2'), (e * 3, 'goal_3')]
    clave, monto = next((c, p) for p, c in pasos if f < p - .005)
    F = math.ceil(monto - f)
    B = math.ceil(F / 6 / U) * U
    T = math.floor(max(0.0, D) * 0.5 / U) * U
    S = min(B, T)
    out = {'meta': clave, 'F': int(F), 'B': int(B), 'T': int(T), 'S': int(S)}
    if S < U:
        out['caso'] = 'no_alcanza'; return out
    if m >= S:
        out['caso'] = 'ya_aparta'; return out
    n = math.ceil(F / S)
    out.update({'caso': 'sugiere', 'n': int(n), 'mes': mes_mas(hoy_anio, hoy_mes, int(n))})
    return out


# --- generador de entradas --------------------------------------------------------------------------------
def q(x, paso):
    """x al múltiplo de `paso` más cercano (0.01 para céntimos, 1 enteros, 1000 miles)."""
    return round(round(x / paso) * paso, 2)


def entrada(rng):
    cur = '$' if rng.random() < 0.25 else '₡'
    esc = 1 / 500 if cur == '$' else 1  # dólares: montos ~500 veces más chicos
    tipo = rng.random()
    cents = rng.random() < 0.3
    paso = 0.01 if cents else (1 if (cur == '$' or rng.random() < 0.5) else 1000)

    # lo básico
    if tipo < 0.03:
        e = 0
    elif tipo < 0.05:
        e = q(rng.uniform(0.01, 50) * esc, 0.01)                 # lo básico ridículo (dato raro)
    else:
        e = q(rng.uniform(50000, 3000000) * esc, paso)
    if rng.random() < 0.01:
        e = -q(rng.uniform(1, 100000) * esc, paso)                # negativo: dato malo

    # ahorro hoy: alrededor de los escalones, en los bordes, o cualquier cosa
    escalones = [e * 12 / 52, e, 2 * e, 3 * e]
    r = rng.random()
    if e > 0 and r < 0.25:
        k = rng.choice(escalones)
        d = rng.choice([-0.01, -0.005, -0.004, 0, 0.004, 0.005, 0.01, -1, 1])
        f = max(0, round(k + d, 3))                                # justo en un escalón ± 0,005
    elif e > 0 and r < 0.35:
        f = q(rng.uniform(0, 3.2 * e), paso)
    elif r < 0.42:
        f = q(rng.uniform(3 * max(e, 0), 6 * max(e, 1)), paso)    # f > 3e
    elif r < 0.5:
        f = 0
    else:
        f = q(rng.uniform(0, 2000000 * esc), paso)

    # lo que te queda sin apartar: negativo, chico, cualquiera
    r = rng.random()
    if r < 0.1:
        D = -q(rng.uniform(0, 300000 * esc), paso)
    elif r < 0.2:
        D = q(rng.uniform(0, 2500 * esc), paso)                  # chico: T queda en 0 o 1
    elif r < 0.25:
        D = 0
    else:
        D = q(rng.uniform(0, 600000 * esc), paso)

    # ahorro al mes: 0, igual a S, cerca de S, o cualquiera
    r = rng.random()
    if r < 0.25:
        m = 0
    elif r < 0.45:
        pre = ref(e, f, 0, D, cur, *HOY)
        S = pre.get('S', 0)
        m = max(0, S + rng.choice([0, 0, -1, 1, -0.01, 0.01, -1000, 1000]))
    else:
        m = q(rng.uniform(0, 200000 * esc), paso)
    return (e, f, m, D, cur)


# --- comparación --------------------------------------------------------------------------------------------
def vista(r):
    """Lo que se compara, con nombres iguales en las dos (el autor dice 'llegas', la referencia 'mes')."""
    v = {'caso': r.get('caso')}
    if v['caso'] in ('no_alcanza', 'ya_aparta', 'sugiere'):
        for k in ('F', 'B', 'T'):
            v[k] = r.get(k)
        if v['caso'] != 'no_alcanza':
            v['S'] = r.get('S')
        if v['caso'] == 'sugiere':
            v['meta'] = r.get('meta')
            v['n'] = r.get('n')
            v['mes'] = r.get('llegas', r.get('mes'))
    return v


def comparar(entradas, titulo):
    difs = []
    for args in entradas:
        e, f, m, D, cur = args
        a = vista(sugerir(e, f, m, D, cur, HOY))
        b = vista(ref(e, f, m, D, cur, *HOY))
        if a != b:
            difs.append((args, a, b))
    print('%s: %d entradas, %d difieren' % (titulo, len(entradas), len(difs)))
    for args, a, b in difs[:10]:
        print('  entrada', args)
        print('    autor     ', a)
        print('    referencia', b)
    return difs


def main():
    rng = random.Random(SEMILLA)
    azar = [entrada(rng) for _ in range(N)]
    tabla = [(e, f, m, D, '₡') for (_, e, f, m, D, *_) in TABLA]

    d1 = comparar(tabla, 'tabla 6bz.5')
    d2 = comparar(azar, 'al azar (semilla %d)' % SEMILLA)

    # cuántos casos de cada tipo salieron (para saber que los bordes de verdad se tocaron)
    cuenta = {}
    for args in azar:
        c = ref(*args, *HOY)['caso']
        cuenta[c] = cuenta.get(c, 0) + 1
    print('casos al azar:', dict(sorted(cuenta.items())))

    # exacto vs flotantes
    dfl = [(args, vista(ref_float(*args, *HOY)), vista(ref(*args, *HOY)))
           for args in tabla + azar if vista(ref_float(*args, *HOY)) != vista(ref(*args, *HOY))]
    print('referencia exacta (Fraction) vs la misma regla con flotantes: %d de %d difieren' % (len(dfl), len(tabla) + len(azar)))
    for args, a, b in dfl[:10]:
        print('  entrada', args)
        print('    float   ', a)
        print('    Fraction', b)

    # El autor contra la lectura con flotantes del mismo texto (lo que hace Math.ceil en la app, 6q.9 b).
    d3 = [args for args in tabla + azar if vista(sugerir(*args, HOY)) != vista(ref_float(*args, *HOY))]
    print('regla del autor vs la regla con flotantes: %d difieren' % len(d3))

    # Las diferencias autor vs exacto que se aceptan son solo las que nacen del flotante en un borde a medio
    # céntimo: f exactamente en escalón − 0,005 (margen de 6q.9 b) o escalón − f exactamente entero con céntimos.
    def borde(args):
        e, f = _fr(args[0]), _fr(args[1])
        for k in (Fraction(12, 52), 1, 2, 3):
            p = k * e
            if (p - f).denominator == 1 or f == p - MARGEN:
                return True
        return False
    fuera = [(args, a, b) for args, a, b in d1 + d2
             if not (borde(args) and vista(sugerir(*args, HOY)) == vista(ref_float(*args, *HOY)))]
    print('diferencias autor vs exacto que NO son un borde de flotante: %d' % len(fuera))
    for args, a, b in fuera[:10]:
        print('  entrada', args, '\n    autor     ', a, '\n    referencia', b)

    assert not d1, 'la regla del autor y la referencia difieren en la tabla de 6bz.5'
    assert not d3, 'la regla del autor y la lectura con flotantes del texto difieren en %d entradas' % len(d3)
    assert not fuera, 'la regla del autor y la referencia exacta difieren fuera de los bordes de flotante en %d entradas' % len(fuera)
    print('OK: regla del autor == referencia (exacta salvo %d bordes a medio céntimo, donde == la lectura con flotantes) '
          'en la tabla y en %d entradas al azar' % (len(d2), N))


if __name__ == '__main__':
    main()
