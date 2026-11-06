# -*- coding: utf-8 -*-
"""sug7_ref.py — referencia independiente de la regla 6bz.7 (la app sugiere cuánto apartar).

Escrita solo desde el texto de docs/HOMECOMING-v7-SPEC.md, sección «6bz.7», más las
convenciones de `savNext` que cita (6q.9 b: margen de medio céntimo; punto 14: una semana
= lo básico × 12 ÷ 52). Sin ver app/index.html ni las referencias viejas de 6bz.5.

Firma (la usa otra prueba):
    sugerencia(e, f, m, D, cur='₡', hoy=(2026, 11)) -> dict
        'caso': 'sin_basico' | 'tres_meses' | 'no_alcanza' | 'ya_aparta' | 'sugiere'
        'B', 'T', 'S' (enteros) cuando la regla llega al paso 4 (no_alcanza, ya_aparta, sugiere)
        y, con 'sugiere': 'linea' ('cah_sug0' si m == 0, 'cah_sug1' si m > 0),
        'escalon' ('cah_llw' | 'cah_ll1' | 'cah_ll2' | 'cah_ll3'), 'F', 'n',
        'fecha' ('AAAA-MM', o None si n > 12).

La aritmética oficial es la de la app: flotantes de Python (los double de JavaScript),
math.ceil y math.floor. `sugerencia_exacta` hace la misma cuenta con fractions.Fraction;
solo sirve para contar bordes.

Correr `python3 pruebas/v6bz/sug7_ref.py`: comprueba con assert la tabla «Casos fijos» de
6bz.7, después 20,000 entradas al azar (semilla fija) y reporta conteos por caso y cuántas
difieren entre flotante y exacto. Sale con 0 si todo pasa.
"""
import math
import random
import sys
from fractions import Fraction

MARGEN = 0.005          # 6q.9 b: medio céntimo
MARGEN_EXACTO = Fraction(1, 200)


def _unidad(cur):
    # 6bz.7 regla 3: ₡1,000 en colones y 1 en cualquier otra moneda
    return 1000 if cur == '₡' else 1


def _mes_mas(hoy, n):
    """Día 1 del mes de hoy más n meses -> 'AAAA-MM'."""
    y, mo = hoy
    t = (y * 12 + (mo - 1)) + n
    return '%04d-%02d' % (t // 12, t % 12 + 1)


ESCALONES = ('cah_llw', 'cah_ll1', 'cah_ll2', 'cah_ll3')


def sugerencia(e, f, m, D, cur='₡', hoy=(2026, 11)):
    """La regla de 6bz.7 con la aritmética de la app (flotantes, Math.ceil, Math.floor)."""
    e = float(e); f = float(f); m = float(m); D = float(D)
    # 1. Sin lo básico
    if not (e > 0):
        return {'caso': 'sin_basico'}
    # 2. Con los tres meses (margen de 6q.9 b)
    if f >= 3 * e - MARGEN:
        return {'caso': 'tres_meses'}
    # 3. Unidad
    U = float(_unidad(cur))
    # 4. B = ⌈e ÷ 6 ÷ U⌉ × U  (de izquierda a derecha, como se lee)
    B = math.ceil(e / 6 / U) * U
    # 5. T = ⌊máx(0, D) × 0,5 ÷ U⌋ × U
    T = math.floor(max(0.0, D) * 0.5 / U) * U
    # 6.
    S = min(B, T)
    out = {'B': int(B), 'T': int(T), 'S': int(S)}
    # 7. Si S < U, no sale línea ni botón
    if S < U:
        out['caso'] = 'no_alcanza'
        return out
    # 8. Nunca sugiere bajar
    if m >= S:
        out['caso'] = 'ya_aparta'
        return out
    # 9. Escalón y F como savNext: semana = e × 12 ÷ 52, después e, 2e, 3e; margen 0,005
    pasos = (e * 12 / 52, e, 2 * e, 3 * e)
    escalon = None
    for valor, clave in zip(pasos, ESCALONES):
        if f < valor - MARGEN:          # «cumplido si f ≥ escalón − 0,005»
            escalon = (valor, clave)
            break
    assert escalon is not None, 'f < 3e − 0,005 y ningún escalón pendiente: imposible'
    valor, clave = escalon
    F = math.ceil(valor - f)
    n = math.ceil(F / S)
    out.update({
        'caso': 'sugiere',
        'linea': 'cah_sug0' if m == 0 else 'cah_sug1',
        'escalon': clave,
        'F': int(F),
        'n': int(n),
        'fecha': _mes_mas(hoy, n) if n <= 12 else None,
    })
    return out


def sugerencia_exacta(e, f, m, D, cur='₡', hoy=(2026, 11)):
    """La misma regla con fracciones exactas. Solo para contar bordes de flotante."""
    e = Fraction(e); f = Fraction(f); m = Fraction(m); D = Fraction(D)
    if not (e > 0):
        return {'caso': 'sin_basico'}
    if f >= 3 * e - MARGEN_EXACTO:
        return {'caso': 'tres_meses'}
    U = Fraction(_unidad(cur))
    B = math.ceil(e / 6 / U) * U
    T = math.floor(max(Fraction(0), D) / 2 / U) * U
    S = min(B, T)
    out = {'B': int(B), 'T': int(T), 'S': int(S)}
    if S < U:
        out['caso'] = 'no_alcanza'
        return out
    if m >= S:
        out['caso'] = 'ya_aparta'
        return out
    pasos = (e * 12 / 52, e, 2 * e, 3 * e)
    escalon = None
    for valor, clave in zip(pasos, ESCALONES):
        if f < valor - MARGEN_EXACTO:
            escalon = (valor, clave)
            break
    assert escalon is not None
    valor, clave = escalon
    F = math.ceil(valor - f)
    n = math.ceil(Fraction(F) / S)
    out.update({
        'caso': 'sugiere',
        'linea': 'cah_sug0' if m == 0 else 'cah_sug1',
        'escalon': clave,
        'F': int(F),
        'n': int(n),
        'fecha': _mes_mas(hoy, n) if n <= 12 else None,
    })
    return out


# ---------------------------------------------------------------------------
# Casos fijos de 6bz.7 (hoy = noviembre 2026). Se comprueba cada número y texto
# que la tabla dice; lo que la tabla no dice no se afirma.
# ---------------------------------------------------------------------------
def _casos_fijos():
    hoy = (2026, 11)

    def ver(nombre, r, **esperado):
        for k, v in esperado.items():
            assert r.get(k) == v, '%s: %s esperaba %r y dio %r (todo: %r)' % (nombre, k, v, r.get(k), r)
        print('  ok  %-42s %r' % (nombre, r))

    print('Casos fijos de 6bz.7')
    # base: nada (ya aparta ₡60,000); S = 50,000
    ver('base', sugerencia(800000, 1800000, 60000, 101292, '₡', hoy),
        caso='ya_aparta', S=50000)
    # small: «subir a ₡51,000»; una semana en ene. 2027
    ver('small', sugerencia(480000, 40000, 10000, 103333, '₡', hoy),
        caso='sugiere', S=51000, linea='cah_sug1', escalon='cah_llw', fecha='2027-01')
    # house: «subir a ₡118,000»; un mes en abr. 2027
    ver('house', sugerencia(1100000, 600000, 50000, 237083, '₡', hoy),
        caso='sugiere', S=118000, linea='cah_sug1', escalon='cah_ll1', fecha='2027-04')
    # split: «subir a ₡75,000»; una semana en ene. 2027
    ver('split', sugerencia(480000, 30000, 10000, 150000, '₡', hoy),
        caso='sugiere', S=75000, linea='cah_sug1', escalon='cah_llw', fecha='2027-01')
    # tight: nada; S = 0
    ver('tight', sugerencia(450000, 0, 0, -43000, '₡', hoy),
        caso='no_alcanza', S=0)
    # cuotas: «subir a ₡60,000»; una semana en ene. 2027
    ver('cuotas', sugerencia(430000, 20000, 10000, 120000, '₡', hoy),
        caso='sugiere', S=60000, linea='cah_sug1', escalon='cah_llw', fecha='2027-01')
    # cards: «subir a ₡56,000»; un mes en ago. 2027
    ver('cards', sugerencia(650000, 150000, 20000, 113750, '₡', hoy),
        caso='sugiere', S=56000, linea='cah_sug1', escalon='cah_ll1', fecha='2027-08')
    # small con ₡30,000 de más pagados este mes: «subir a ₡36,000»; al guardar, Hoy dice ₡37,333
    r = sugerencia(480000, 40000, 10000, 73333, '₡', hoy)
    ver('small con ₡30,000 de más', r, caso='sugiere', S=36000, linea='cah_sug1')
    assert 73333 - r['S'] == 37333, 'Hoy después de guardar: D − S'
    # sin fecha: «Te sugiero apartar ₡1,000 al mes.» sin renglón de fecha (n = 231)
    ver('sin fecha', sugerencia(1000000, 0, 0, 2000, '₡', hoy),
        caso='sugiere', S=1000, linea='cah_sug0', n=231, fecha=None)
    # small mes a mes con ₡51,000: f de 40,000 a 397,000, m = 51,000 − 1, D 103,333:
    # el mismo monto los 8 meses (hoy avanza un mes por fila).
    for k in range(8):
        f = 40000 + 51000 * k
        hoy_k = (2026 + (10 + k) // 12, (10 + k) % 12 + 1)
        ver('small mes a mes, mes %d (f=%d, hoy=%s)' % (k + 1, f, hoy_k),
            sugerencia(480000, f, 51000 - 1, 103333, '₡', hoy_k),
            caso='sugiere', S=51000)
    assert 40000 + 51000 * 7 == 397000, 'la tabla dice 40,000 → 397,000'


# ---------------------------------------------------------------------------
# Entradas al azar con bordes
# ---------------------------------------------------------------------------
def _cent(rng, lo, hi):
    """Un monto con céntimos exacto (Fraction con denominador 100)."""
    return Fraction(rng.randint(int(lo * 100), int(hi * 100)), 100)


def _entradas(n_total, semilla=6207):
    rng = random.Random(semilla)
    for _ in range(n_total):
        cur = '₡' if rng.random() < 0.7 else rng.choice(['$', '€', '£', 'MX$'])
        U = _unidad(cur)
        escala = 1000 if cur == '₡' else 1
        # e: casi siempre positivo; a veces 0 o negativo; con o sin céntimos
        p = rng.random()
        if p < 0.03:
            e = Fraction(rng.choice([0, -1, -250 * escala, 0]))
        elif p < 0.5:
            e = Fraction(rng.randint(50 * escala, 2500 * escala))
        else:
            e = _cent(rng, 50 * escala, 2500 * escala)
        pasos = (e * 12 / 52, e, 2 * e, 3 * e)
        # f: bordes en cada escalón ± 0,005, exacto en el escalón, o al azar
        p = rng.random()
        if p < 0.30:
            esc = rng.choice(pasos)
            f = esc + rng.choice([-MARGEN_EXACTO, MARGEN_EXACTO, 0, -Fraction(1, 100), Fraction(1, 100), -1, 1])
        elif p < 0.35:
            f = Fraction(0)
        elif p < 0.40:
            f = -_cent(rng, 0, max(1, 100 * escala))
        elif p < 0.7:
            f = _cent(rng, 0, max(1, float(3.5 * e)) if e > 0 else 1000 * escala)
        else:
            f = Fraction(rng.randint(0, int(max(1, 3.5 * e)) if e > 0 else 1000 * escala))
        # D: cerca de 2U, negativo, con céntimos o entero
        p = rng.random()
        if p < 0.20:
            D = 2 * U + rng.choice([0, -MARGEN_EXACTO, MARGEN_EXACTO, -Fraction(1, 100), Fraction(1, 100), -1, 1, -Fraction(1, 2), Fraction(1, 2)])
        elif p < 0.28:
            D = -_cent(rng, 0, 500 * escala)
        elif p < 0.64:
            D = _cent(rng, 0, max(1, float(1.5 * e)) if e > 0 else 500 * escala)
        else:
            D = Fraction(rng.randint(0, int(max(1, 1.5 * e)) if e > 0 else 500 * escala))
        # m: S, S ± 1, S ± 0,01, 0 o al azar (S no depende de m)
        prev = sugerencia(e, f, 0, D, cur)
        S = prev.get('S', 0)
        p = rng.random()
        if p < 0.40 and 'S' in prev:
            m = Fraction(S) + rng.choice([0, 1, -1, Fraction(1, 100), -Fraction(1, 100), 0])
            if m < 0:
                m = Fraction(0)
        elif p < 0.60:
            m = Fraction(0)
        elif p < 0.8:
            m = _cent(rng, 0, max(1, float(e / 4)) if e > 0 else 100 * escala)
        else:
            m = Fraction(rng.randint(0, int(max(1, e / 4)) if e > 0 else 100 * escala))
        hoy = (rng.randint(2026, 2028), rng.randint(1, 12))
        yield e, f, m, D, cur, hoy


def _al_azar(n_total=20000, semilla=6207):
    print('\nEntradas al azar: %d (semilla %d)' % (n_total, semilla))
    casos = {}
    por_moneda = {}
    difieren = 0
    campos = {}
    ejemplos = []
    bordes_f = bordes_D = bordes_m = 0
    for e, f, m, D, cur, hoy in _entradas(n_total, semilla):
        r = sugerencia(e, f, m, D, cur, hoy)
        x = sugerencia_exacta(e, f, m, D, cur, hoy)
        casos[r['caso']] = casos.get(r['caso'], 0) + 1
        por_moneda.setdefault(cur, {}).setdefault(r['caso'], 0)
        por_moneda[cur][r['caso']] += 1
        if r != x:
            difieren += 1
            for k in set(r) | set(x):
                if r.get(k) != x.get(k):
                    campos[k] = campos.get(k, 0) + 1
            if len(ejemplos) < 6:
                ejemplos.append((e, f, m, D, cur, hoy, r, x))
        # Comprobaciones de forma del resultado (invariantes de la regla)
        if r['caso'] == 'sugiere':
            assert r['S'] >= _unidad(cur) and float(m) < r['S']
            assert r['F'] >= 1 and r['n'] >= 1
            assert (r['fecha'] is None) == (r['n'] > 12)
            assert r['linea'] == ('cah_sug0' if float(m) == 0 else 'cah_sug1')
            assert r['S'] == min(r['B'], r['T'])
            assert r['S'] % _unidad(cur) == 0
        elif r['caso'] == 'no_alcanza':
            assert r['S'] < _unidad(cur) and r['T'] == 0
        elif r['caso'] == 'ya_aparta':
            assert float(m) >= r['S'] >= _unidad(cur)
    print('Por caso:')
    for k in ('sin_basico', 'tres_meses', 'no_alcanza', 'ya_aparta', 'sugiere'):
        print('  %-11s %6d' % (k, casos.get(k, 0)))
    print('Por moneda:')
    for cur in sorted(por_moneda):
        print('  %-4s %r' % (cur, por_moneda[cur]))
    print('Difieren entre flotante y exacto: %d de %d' % (difieren, n_total))
    if campos:
        print('  campos que difieren:', campos)
    for e, f, m, D, cur, hoy, r, x in ejemplos:
        print('  ej: e=%s f=%s m=%s D=%s %s hoy=%s\n      flot=%r\n      exac=%r' % (e, f, m, D, cur, hoy, r, x))
    return casos, difieren


if __name__ == '__main__':
    _casos_fijos()
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    _al_azar(n)
    print('\nOK')
    sys.exit(0)
