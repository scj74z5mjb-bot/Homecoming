# -*- coding: utf-8 -*-
"""sug7_ref.py — referencia independiente de la regla 6bz.7 (la app sugiere cuánto apartar).

Escrita solo desde el texto de docs/HOMECOMING-v7-SPEC.md, sección «6bz.7» (con la
«Corrección de la Revisión», commit 915c8227), más las convenciones de `savNext` que cita
(6q.9 b: margen de medio céntimo; punto 14: una semana = lo básico × 12 ÷ 52). Sin ver
app/index.html ni las referencias viejas de 6bz.5.

Firma (la usa otra prueba):
    sugerencia(e, f, m, D, cur='₡', hoy=(2026, 11), ess=None, m_raw=None) -> dict
        e    = S.essentials crudo: decide «sin lo básico» (regla 1), los escalones y F (regla 9).
        ess  = ē, lo básico redondeado que se ve (round(S.essentials)); solo entra en B (regla 4).
               Si no viene, B usa e (las llamadas viejas con 4 argumentos siguen igual).
        m    = lo que ya apartás, YA redondeado (round(S.fund.monthly)): regla 8 y el renglón sug0/sug1.
        m_raw= el crudo, opcional; la función no lo usa (solo las comprobaciones de abajo).
        D    = leftNow() + m, ya calculado por quien llama: la función no lo cambia.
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


def js_round(x):
    """Math.round de JavaScript: el medio sube (0,5 → 1; −0,5 → 0). Python redondea al par."""
    return math.floor(float(x) + 0.5)


def sugerencia(e, f, m, D, cur='₡', hoy=(2026, 11), ess=None, m_raw=None):
    """La regla de 6bz.7 con la aritmética de la app (flotantes, Math.ceil, Math.floor)."""
    e = float(e); f = float(f); m = float(m); D = float(D)
    eB = e if ess is None else float(ess)   # ē solo para B
    # 1. Sin lo básico
    if not (e > 0):
        return {'caso': 'sin_basico'}
    # 2. Con los tres meses (margen de 6q.9 b)
    if f >= 3 * e - MARGEN:
        return {'caso': 'tres_meses'}
    # 3. Unidad
    U = float(_unidad(cur))
    # 4. B = ⌈ē ÷ 6 ÷ U⌉ × U  (de izquierda a derecha, como se lee)
    B = math.ceil(eB / 6 / U) * U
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


def sugerencia_exacta(e, f, m, D, cur='₡', hoy=(2026, 11), ess=None, m_raw=None):
    """La misma regla con fracciones exactas. Solo para contar bordes de flotante."""
    e = Fraction(e); f = Fraction(f); m = Fraction(m); D = Fraction(D)
    eB = e if ess is None else Fraction(ess)
    if not (e > 0):
        return {'caso': 'sin_basico'}
    if f >= 3 * e - MARGEN_EXACTO:
        return {'caso': 'tres_meses'}
    U = Fraction(_unidad(cur))
    B = math.ceil(eB / 6 / U) * U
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
    # Corrección de la Revisión (915c8227):
    # a) small con ₡60,000 anotados en «Otros»: Hoy ₡33,333 + m 10,000 = D 43,333 → S 21,000; Hoy después 22,333
    r = sugerencia(480000, 40000, 10000, 43333, '₡', hoy, ess=480000, m_raw=10000)
    ver('small con ₡60,000 en Otros', r, caso='sugiere', S=21000, linea='cah_sug1')
    assert 43333 - r['S'] == 22333, 'Hoy después de guardar: D − S'
    # b) m crudo 50,999.60 → m 51,000 con small: S 51,000 y m ≥ S → nada
    m_raw = 50999.60
    assert js_round(m_raw) == 51000
    ver('small con m crudo 50,999.60', sugerencia(480000, 40000, js_round(m_raw), 103333, '₡', hoy, ess=480000, m_raw=m_raw),
        caso='ya_aparta', S=51000)
    # c) lo básico en ₡480,000.40: ē = 480,000 y B no sube (80,000, no 81,000); escalón y F con el e crudo
    r = sugerencia(480000.40, 40000, 10000, 103333, '₡', hoy, ess=js_round(480000.40))
    ver('small con lo básico 480,000.40', r, caso='sugiere', B=80000, S=51000, escalon='cah_llw')
    assert r['F'] == math.ceil(480000.40 * 12 / 52 - 40000) == 70770
    assert sugerencia(480000.40, 40000, 10000, 103333, '₡', hoy)['B'] == 81000, 'sin ē, B subía ₡1,000 (lo que corrige la Revisión)'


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
        ess = js_round(e) if rng.random() < 0.85 else None   # ē; a veces sin ē (llamada vieja)
        # m crudo: S, S ± 1, S ± 0,01, S ± 0,5 (el redondeo lo decide), 0 o al azar (S no depende de m)
        prev = sugerencia(e, f, 0, D, cur, ess=ess)
        S = prev.get('S', 0)
        p = rng.random()
        if p < 0.40 and 'S' in prev:
            m = Fraction(S) + rng.choice([0, 1, -1, Fraction(1, 100), -Fraction(1, 100), Fraction(1, 2), -Fraction(1, 2), -Fraction(2, 5), 0])
            if m < 0:
                m = Fraction(0)
        elif p < 0.60:
            m = Fraction(0)
        elif p < 0.8:
            m = _cent(rng, 0, max(1, float(e / 4)) if e > 0 else 100 * escala)
        else:
            m = Fraction(rng.randint(0, int(max(1, e / 4)) if e > 0 else 100 * escala))
        hoy = (rng.randint(2026, 2028), rng.randint(1, 12))
        yield e, f, m, D, cur, hoy, ess


def _al_azar(n_total=20000, semilla=6207):
    print('\nEntradas al azar: %d (semilla %d)' % (n_total, semilla))
    casos = {}
    por_moneda = {}
    difieren = 0
    campos = {}
    ejemplos = []
    sug0_con_crudo = [0]
    for e, f, m_raw, D, cur, hoy, ess in _entradas(n_total, semilla):
        m = js_round(m_raw)                     # la app pasa el redondeado
        r = sugerencia(e, f, m, D, cur, hoy, ess=ess, m_raw=m_raw)
        x = sugerencia_exacta(e, f, m, D, cur, hoy, ess=ess, m_raw=m_raw)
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
        # Con ē: B sale del redondeado; sin ē, del crudo
        if 'B' in r:
            eB = ess if ess is not None else e
            assert r['B'] == math.ceil(float(eB) / 6 / _unidad(cur)) * _unidad(cur)
        # Comprobaciones de forma del resultado (invariantes de la regla)
        if r['caso'] == 'sugiere':
            assert r['S'] >= _unidad(cur) and float(m) < r['S']
            assert r['F'] >= 1 and r['n'] >= 1
            assert (r['fecha'] is None) == (r['n'] > 12)
            assert r['linea'] == ('cah_sug0' if m == 0 else 'cah_sug1')   # con el m redondeado
            if m == 0 and float(m_raw) > 0:
                sug0_con_crudo[0] += 1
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
    print('«apartar» (sug0) con m crudo > 0 redondeado a 0: %d' % sug0_con_crudo[0])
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
