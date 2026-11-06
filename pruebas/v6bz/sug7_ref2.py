#!/usr/bin/env python3
"""sug7_ref2.py — referencia independiente de la regla 6bz.7 («la app sugiere cuánto apartar»).

Escrita SOLO desde el texto del spec (docs/HOMECOMING-v7-SPEC.md, sección 6bz.7 entera:
datos, corrección de la Revisión, lo decidido después, la regla, los textos y los casos
fijos; y 6q.9 b para el margen de medio céntimo). Sin ver app/index.html ni ninguno de los
otros archivos de pruebas/v6bz/.

Función que usan otras pruebas:

    sugerencia2(e_crudo, f, m_crudo, hoy_queda, cur='₡', hoy=(2026, 11)) -> dict

  e_crudo   = S.essentials sin redondear (lo básico al mes).
  f         = S.fund.balance (el ahorro de hoy).
  m_crudo   = S.fund.monthly sin redondear (el ahorro al mes).
  hoy_queda = el número de «Lo que te queda» que se ve en Hoy (leftNow(): ya resta lo
              anotado en «Otros» y lo que te pasaste de lo básico).
  cur       = '₡' o cualquier otra moneda.
  hoy       = (año, mes) de hoy.

  Devuelve {'caso': ...} con 'caso' en
    'sin_basico'  (regla 1: e ≤ 0),
    'tres_meses'  (regla 2: f ≥ 3e − 0,005),
    'no_alcanza'  (regla 7: S < U),
    'ya_aparta'   (regla 8: m ≥ S),
    'sugiere'     (regla 9).
  Cuando hay cuenta (los tres últimos) trae 'D', 'B', 'T', 'S'. Cuando sugiere, además
  'linea' ('cah_sug0' | 'cah_sug1'), 'escalon' ('cah_llw' | 'cah_ll1' | 'cah_ll2' | 'cah_ll3'),
  'F', 'n', 'fecha' ('AAAA-MM' o None si n > 12) y 'hoy_despues' (lo que Hoy debe mostrar
  después de guardar S como ahorro al mes: D − S).

Lectura del spec, punto por punto (lo que supuse va marcado con [SUPUESTO]):

  * m  = round(m_crudo), ē = round(e_crudo): «los redondeados que se ven en pantalla»
    (sección «Datos» y la corrección). round = Math.round de JavaScript: el medio sube
    (floor(x + 0,5)).
  * D  = leftNow() + m = hoy_queda + m (la corrección: «el número de «Lo que te queda» en
    Hoy más lo que ya apartás»). Con el m REDONDEADO [SUPUESTO: el texto dice «D = leftNow()
    + m» después de definir m como el redondeado].
  * e  = S.essentials crudo para las reglas 1 y 2 y para los escalones y F («como hace
    savNext»).
  * U  = 1000 en colones, 1 en cualquier otra moneda (regla 3).
  * B  = ⌈ē ÷ 6 ÷ U⌉ × U (regla 4). T = ⌊máx(0, D) × 0,5 ÷ U⌋ × U (regla 5). S = mín(B, T).
  * Orden de las reglas: 1, 2, luego la cuenta, 7, 8, 9. [SUPUESTO: el orden del texto.]
  * Escalones de savNext: una semana = e × 12 ÷ 52, después e, 2e, 3e. El siguiente escalón
    es el primero que NO está cumplido; «cumplido» = f ≥ escalón − 0,005 (6q.9 b lo dice
    para N meses; 6bz.7 regla 9 dice «margen 0,005» sin excluir la semana [SUPUESTO: el
    margen vale también para la semana]). F = Math.ceil(escalón − f). n = ⌈F ÷ S⌉.
  * Fecha: el día 1 del mes de hoy más n meses; aquí se devuelve 'AAAA-MM' (el formato
    corto de la app lo pone la pantalla, no esta referencia). Sin fecha si n > 12.
  * Renglón 1: cah_sug0 con m = 0, cah_sug1 con m > 0 (m redondeado [SUPUESTO]).
  * hoy_despues = hoy_queda − (S − m) = D − S: guardar S como ahorro al mes cambia la
    parte del ahorro de m a S, y Hoy baja esa diferencia.
  * Flotantes, Math.ceil y Math.floor, «como savNext» (la cuenta de la app, no exacta).

Al correrlo (`python3 pruebas/v6bz/sug7_ref2.py`): assert de todas las filas de «Casos
fijos» de 6bz.7, de los casos del párrafo de la corrección, y 20,000 entradas al azar con
bordes comprobando los invariantes del spec. Imprime JSON. Sale con código 0 solo si todo
pasa.
"""
import json
import math
import random
import sys
from fractions import Fraction

MARGEN = 0.005          # 6q.9 b: un escalón está cumplido si f ≥ N × lo básico − 0,005
CASOS = ('sin_basico', 'tres_meses', 'no_alcanza', 'ya_aparta', 'sugiere')
ESCALONES = ('cah_llw', 'cah_ll1', 'cah_ll2', 'cah_ll3')


def js_round(x):
    """Math.round de JavaScript: el medio sube (también en negativos: round(−2,5) = −2)."""
    return math.floor(x + 0.5)


def unidad(cur):
    """Regla 3: ₡1,000 en colones y 1 en cualquier otra moneda."""
    return 1000 if cur == '₡' else 1


def escalones(e):
    """Los cuatro escalones de savNext con e crudo, en el orden en que se cumplen."""
    return (('cah_llw', e * 12 / 52), ('cah_ll1', e), ('cah_ll2', 2 * e), ('cah_ll3', 3 * e))


def siguiente_escalon(e, f):
    """El primer escalón que no está cumplido (f < escalón − 0,005). None si están los cuatro."""
    for clave, meta in escalones(e):
        if not (f >= meta - MARGEN):
            return clave, meta
    return None


def sumar_meses(hoy, n):
    y, mo = hoy
    t = (y * 12 + (mo - 1)) + n
    return '%04d-%02d' % (t // 12, t % 12 + 1)


def sugerencia2(e_crudo, f, m_crudo, hoy_queda, cur='₡', hoy=(2026, 11)):
    e = float(e_crudo)
    f = float(f)
    m = js_round(float(m_crudo))      # el que se ve en la fila 1 y en Ajustes
    e_bar = js_round(e)               # lo básico que se ve
    D = hoy_queda + m                 # «Lo que te queda» en Hoy + lo que ya apartás

    if e <= 0:                                            # regla 1
        return {'caso': 'sin_basico'}
    if f >= 3 * e - MARGEN:                               # regla 2
        return {'caso': 'tres_meses'}

    U = unidad(cur)                                       # regla 3
    B = math.ceil(e_bar / 6 / U) * U                      # regla 4
    T = math.floor(max(0, D) * 0.5 / U) * U               # regla 5
    S = min(B, T)                                         # regla 6
    r = {'D': D, 'B': B, 'T': T, 'S': S}

    if S < U:                                             # regla 7
        r['caso'] = 'no_alcanza'
        return r
    if m >= S:                                            # regla 8: nunca sugiere bajar
        r['caso'] = 'ya_aparta'
        return r

    clave, meta = siguiente_escalon(e, f)                 # regla 9 (hay uno: f < 3e − 0,005)
    F = math.ceil(meta - f)
    n = math.ceil(F / S)
    r.update({
        'caso': 'sugiere',
        'linea': 'cah_sug0' if m == 0 else 'cah_sug1',
        'escalon': clave,
        'F': F,
        'n': n,
        'fecha': sumar_meses(hoy, n) if n <= 12 else None,
        'hoy_despues': D - S,
    })
    return r


# ---------------------------------------------------------------------------------------
# Comprobaciones
# ---------------------------------------------------------------------------------------

def _casos_fijos():
    """Tabla «Casos fijos» de 6bz.7 (hoy = noviembre 2026). hoy_queda = D − m."""
    fallas = []

    def chk(nombre, cond, detalle):
        if not cond:
            fallas.append('%s: %s' % (nombre, detalle))

    def fila(nombre, e, f, m, D, S, caso, linea=None, escalon=None, fecha='?', n=None,
             hoy_despues=None, cur='₡'):
        r = sugerencia2(e, f, m, D - js_round(m), cur)
        chk(nombre, r['caso'] == caso, 'caso %r, esperaba %r (r=%s)' % (r['caso'], caso, r))
        if 'S' in r:
            chk(nombre, r['D'] == D, 'D %r, esperaba %r' % (r['D'], D))
            chk(nombre, r['S'] == S, 'S %r, esperaba %r' % (r['S'], S))
        if caso == 'sugiere':
            if linea:
                chk(nombre, r['linea'] == linea, 'linea %r, esperaba %r' % (r['linea'], linea))
            if escalon:
                chk(nombre, r['escalon'] == escalon,
                    'escalón %r, esperaba %r' % (r['escalon'], escalon))
            if fecha != '?':
                chk(nombre, r['fecha'] == fecha, 'fecha %r, esperaba %r' % (r['fecha'], fecha))
            if n is not None:
                chk(nombre, r['n'] == n, 'n %r, esperaba %r' % (r['n'], n))
            if hoy_despues is not None:
                chk(nombre, r['hoy_despues'] == hoy_despues,
                    'Hoy después %r, esperaba %r' % (r['hoy_despues'], hoy_despues))
        return r

    out = {}
    out['base'] = fila('base', 800000, 1800000, 60000, 101292, 50000, 'ya_aparta')
    out['small'] = fila('small', 480000, 40000, 10000, 103333, 51000, 'sugiere',
                        'cah_sug1', 'cah_llw', '2027-01')
    out['house'] = fila('house', 1100000, 600000, 50000, 237083, 118000, 'sugiere',
                        'cah_sug1', 'cah_ll1', '2027-04')
    out['split'] = fila('split', 480000, 30000, 10000, 150000, 75000, 'sugiere',
                        'cah_sug1', 'cah_llw', '2027-01')
    out['tight'] = fila('tight', 450000, 0, 0, -43000, 0, 'no_alcanza')
    out['cuotas'] = fila('cuotas', 430000, 20000, 10000, 120000, 60000, 'sugiere',
                         'cah_sug1', 'cah_llw', '2027-01')
    out['cards'] = fila('cards', 650000, 150000, 20000, 113750, 56000, 'sugiere',
                        'cah_sug1', 'cah_ll1', '2027-08')
    # «small con ₡30,000 de más pagados este mes»: Hoy baja a 73,333 − 10,000 = 63,333
    out['small_30k'] = fila('small+30k pagados', 480000, 40000, 10000, 73333, 36000, 'sugiere',
                            'cah_sug1', hoy_despues=37333)
    # «sin fecha»: n = 231, sin renglón de fecha
    out['sin_fecha'] = fila('sin fecha', 1000000, 0, 0, 2000, 1000, 'sugiere',
                            'cah_sug0', fecha=None, n=231)
    # «small mes a mes con ₡51,000»: f de 40,000 a 397,000 de 51,000 en 51,000, m = 51,000 − 1,
    # D = 103,333: el mismo monto los 8 meses.
    mes_a_mes = []
    for k in range(8):
        fk = 40000 + 51000 * k
        r = fila('small mes a mes (mes %d, f=%d)' % (k + 1, fk), 480000, fk, 51000 - 1, 103333,
                 51000, 'sugiere', 'cah_sug1')
        mes_a_mes.append({'f': fk, 'S': r.get('S'), 'escalon': r.get('escalon'),
                          'fecha': r.get('fecha')})
    chk('small mes a mes', mes_a_mes[-1]['f'] == 397000, 'el último f tiene que ser 397,000')
    out['small_mes_a_mes'] = mes_a_mes

    # --- Párrafo de la corrección de la Revisión (6 nov, ~14:30Z) ---
    # small con ₡60,000 anotados en «Otros»: Hoy = 103,333 − 10,000 − 60,000 = 33,333.
    # Fórmula corregida: sugiere ₡21,000 y Hoy queda en ₡22,333.
    r = sugerencia2(480000, 40000, 10000, 33333)
    chk('corrección: small + ₡60,000 anotados', r['caso'] == 'sugiere' and r['S'] == 21000,
        'S %r, esperaba 21,000 (r=%s)' % (r.get('S'), r))
    chk('corrección: small + ₡60,000 anotados', r.get('hoy_despues') == 22333,
        'Hoy después %r, esperaba 22,333' % r.get('hoy_despues'))
    out['correccion_otros_60k'] = r
    # Con la fórmula VIEJA (D = freeCash() + m = 103,333, sin restar G) sugería 51,000 y Hoy
    # quedaba en −7,667: lo reconstruyo solo para mostrar que la lectura es coherente.
    viejo_hoy = 33333 - (51000 - 10000)
    chk('corrección: fórmula vieja', viejo_hoy == -7667, 'daba %r, el spec dice −7,667' % viejo_hoy)

    # «con «50,999.60» al mes, la fila decía ₡51,000 y la sugerencia «subir a ₡51,000»»:
    # ahora m es el redondeado (51,000) y m ≥ S → no hay sugerencia.
    r = sugerencia2(480000, 40000, 50999.60, 103333 - 51000)
    chk('corrección: m = 50,999.60', r['caso'] == 'ya_aparta' and r['S'] == 51000,
        'caso %r S %r, esperaba ya_aparta con S 51,000' % (r['caso'], r.get('S')))
    out['correccion_m_50999_60'] = r
    # «con lo básico en ₡480,000.40, B subía ₡1,000»: ahora ē = 480,000 y B = 80,000.
    r = sugerencia2(480000.40, 40000, 10000, 93333)
    chk('corrección: e = 480,000.40', r.get('B') == 80000,
        'B %r, esperaba 80,000 (con e crudo daría 81,000)' % r.get('B'))
    chk('corrección: e = 480,000.40', r['caso'] == 'sugiere' and r['S'] == 51000,
        'caso %r S %r' % (r['caso'], r.get('S')))
    out['correccion_e_480000_40'] = r

    return out, fallas


def _invariantes(e, f, m_crudo, hoy_queda, cur, hoy, r):
    """Los invariantes del spec sobre un resultado. Devuelve una lista de fallas (vacía si pasa)."""
    fallas = []
    e = float(e)
    f = float(f)
    m = js_round(float(m_crudo))
    U = unidad(cur)
    D = hoy_queda + m

    def chk(cond, msg):
        if not cond:
            fallas.append(msg)

    chk(r['caso'] in CASOS, 'caso raro %r' % r['caso'])
    if e <= 0:
        chk(r['caso'] == 'sin_basico', 'e ≤ 0 y caso %r' % r['caso'])
        return fallas
    chk(r['caso'] != 'sin_basico', 'e > 0 y caso sin_basico')
    if f >= 3 * e - MARGEN:
        chk(r['caso'] == 'tres_meses', 'f ≥ 3e − 0,005 y caso %r' % r['caso'])
        return fallas
    chk(r['caso'] != 'tres_meses', 'f < 3e − 0,005 y caso tres_meses')

    B, T, S = r['B'], r['T'], r['S']
    e_bar = js_round(e)
    chk(abs(r['D'] - D) < 1e-6, 'D %r ≠ hoy_queda + m %r' % (r['D'], D))
    chk(B % U == 0 and T % U == 0 and S % U == 0, 'B, T o S no son múltiplos de U')
    chk(B >= e_bar / 6 - 1e-9 and B < e_bar / 6 + U, 'B %r no es ē ÷ 6 hacia arriba (ē=%r)' % (B, e_bar))
    chk(T <= max(0, D) * 0.5 + 1e-9 and T > max(0, D) * 0.5 - U, 'T %r no es D ÷ 2 hacia abajo (D=%r)' % (T, D))
    chk(T >= 0, 'T negativo')
    chk(S == min(B, T), 'S ≠ mín(B, T)')
    if S < U:
        chk(r['caso'] == 'no_alcanza', 'S < U y caso %r' % r['caso'])
        return fallas
    if m >= S:
        chk(r['caso'] == 'ya_aparta', 'm ≥ S y caso %r' % r['caso'])
        return fallas
    chk(r['caso'] == 'sugiere', 'S ≥ U, m < S y caso %r' % r['caso'])
    if r['caso'] != 'sugiere':
        return fallas

    # nunca sugiere bajar
    chk(S > m, 'sugiere S %r con m %r' % (S, m))
    # Hoy después = D − S y ≥ D ÷ 2
    chk(abs(r['hoy_despues'] - (D - S)) < 1e-6, 'Hoy después %r ≠ D − S %r' % (r['hoy_despues'], D - S))
    chk(abs(r['hoy_despues'] - (hoy_queda - (S - m))) < 1e-6, 'Hoy después ≠ hoy_queda − (S − m)')
    chk(r['hoy_despues'] >= D / 2 - 1e-9, 'Hoy después %r < D ÷ 2 (D=%r)' % (r['hoy_despues'], D))
    # renglón 1
    chk(r['linea'] == ('cah_sug0' if m == 0 else 'cah_sug1'), 'línea %r con m %r' % (r['linea'], m))
    # escalón: el primero no cumplido, con los anteriores cumplidos
    esc = escalones(e)
    i = ESCALONES.index(r['escalon'])
    chk(not (f >= esc[i][1] - MARGEN), 'el escalón %r ya está cumplido' % r['escalon'])
    for j in range(i):
        chk(f >= esc[j][1] - MARGEN, 'el escalón anterior %r no está cumplido' % esc[j][0])
    # F, n, fecha
    chk(r['F'] == math.ceil(esc[i][1] - f) and r['F'] >= 1, 'F %r raro' % r['F'])
    chk(r['n'] == math.ceil(r['F'] / S) and r['n'] >= 1, 'n %r raro' % r['n'])
    chk((r['fecha'] is None) == (r['n'] > 12), 'fecha %r con n %r' % (r['fecha'], r['n']))
    if r['fecha'] is not None:
        chk(r['fecha'] == sumar_meses(hoy, r['n']), 'fecha %r ≠ hoy + n' % r['fecha'])
        y, mo = hoy
        y2, mo2 = int(r['fecha'][:4]), int(r['fecha'][5:])
        chk((y2 - y) * 12 + (mo2 - mo) == r['n'], 'la fecha no está a n meses')
    return fallas


def _borde_exacto(e, f, r):
    """Cuenta si la cuenta exacta (fracciones, desde los decimales escritos) daría otro F o
    escalón que la de flotantes. Solo informa (6bz.6 H9: la cuenta es la de la app)."""
    if r['caso'] != 'sugiere':
        return False
    ef = Fraction(str(e))
    ff = Fraction(str(f))
    mg = Fraction('0.005')
    metas = (ef * 12 / 52, ef, 2 * ef, 3 * ef)
    for k, meta in enumerate(metas):
        if not (ff >= meta - mg):
            Fx = math.ceil(meta - ff)
            return ESCALONES[k] != r['escalon'] or Fx != r['F']
    return True


def _al_azar(n_total=20000, semilla=60207):
    rnd = random.Random(semilla)
    monedas = ['₡', '₡', '₡', '₡', '₡', '₡', '₡', '$', '€', 'MX$', '£']
    cuenta = {c: 0 for c in CASOS}
    cuenta_esc = {k: 0 for k in ESCALONES}
    sin_fecha = 0
    bordes_exacto = 0
    fallas = []
    ejemplos_borde = []

    def dec(x, nd):
        return float(('%%.%df' % nd) % x)

    for i in range(n_total):
        cur = rnd.choice(monedas)
        U = unidad(cur)
        esc_base = 480000 if cur == '₡' else 1200

        # lo básico: normal, con céntimos, con medios, chiquito, cero, negativo
        t = rnd.random()
        if t < 0.55:
            e = rnd.randint(1, 2500) * (1000 if cur == '₡' else 1)
        elif t < 0.75:
            e = dec(rnd.uniform(1, 5) * esc_base, 2)
        elif t < 0.85:
            e = rnd.randint(1, 3000) * (1000 if cur == '₡' else 1) + 0.5
        elif t < 0.90:
            e = dec(rnd.uniform(0, 1), 2)
        elif t < 0.95:
            e = 0
        else:
            e = -dec(rnd.uniform(0, esc_base), 2)

        # el ahorro: al azar en [0, 3,2e] o pegado a un escalón (± 0,005, exacto, ± 0,0049/0,0051)
        t = rnd.random()
        if e > 0 and t < 0.45:
            meta = rnd.choice([e * 12 / 52, e, 2 * e, 3 * e])
            delta = rnd.choice([-0.005, 0.005, 0, -0.0049, -0.0051, 0.0049, 0.0051, -1, 1,
                                -0.01, 0.01, -0.5, 0.5])
            f = meta + delta
            if rnd.random() < 0.5:
                f = dec(f, 2)
            if f < 0:
                f = 0
        else:
            f = dec(rnd.uniform(0, max(1, 3.2 * (e if e > 0 else esc_base))), rnd.choice([0, 2]))

        # el ahorro al mes: 0, con céntimos, con medios (x.5 y x.49/x.51), cerca de S
        t = rnd.random()
        if t < 0.25:
            m_c = 0
        elif t < 0.45:
            m_c = rnd.randint(0, 150) * U + rnd.choice([0.5, 0.49, 0.51, 0.4999, 0.5001])
        elif t < 0.65:
            m_c = dec(rnd.uniform(0, 150 * U), 2)
        else:
            m_c = rnd.randint(0, 150) * U

        # Hoy: negativo, cero, al azar, o D cerca de 2U
        t = rnd.random()
        m = js_round(m_c)
        if t < 0.12:
            hq = -rnd.randint(0, 300 * U)
        elif t < 0.17:
            hq = 0
        elif t < 0.40:
            delta = rnd.choice([-1, -0.01, 0, 0.01, 1, 0.5, -0.5, -U, U, U - 1, -U + 1])
            hq = 2 * U - m + delta
            if cur == '₡':
                hq = int(math.floor(hq)) if hq == math.floor(hq) else hq
        else:
            hq = rnd.randint(-50 * U, 400 * U)
        if cur != '₡' and rnd.random() < 0.3:
            hq = dec(hq + rnd.uniform(-1, 1), 2)

        hoy = (rnd.randint(2026, 2030), rnd.randint(1, 12))
        r = sugerencia2(e, f, m_c, hq, cur, hoy)
        cuenta[r['caso']] += 1
        if r['caso'] == 'sugiere':
            cuenta_esc[r['escalon']] += 1
            if r['fecha'] is None:
                sin_fecha += 1
            if _borde_exacto(e, f, r):
                bordes_exacto += 1
                if len(ejemplos_borde) < 3:
                    ejemplos_borde.append({'e': e, 'f': f, 'escalon': r['escalon'], 'F': r['F']})
        fl = _invariantes(e, f, m_c, hq, cur, hoy, r)
        if fl:
            fallas.append({'i': i, 'e': e, 'f': f, 'm_crudo': m_c, 'hoy_queda': hq, 'cur': cur,
                           'hoy': hoy, 'r': r, 'fallas': fl})
            if len(fallas) >= 20:
                break

    return {
        'entradas': n_total,
        'semilla': semilla,
        'casos': cuenta,
        'escalones': cuenta_esc,
        'sugiere_sin_fecha': sin_fecha,
        'bordes_donde_la_cuenta_exacta_difiere': bordes_exacto,
        'ejemplos_borde': ejemplos_borde,
        'fallas': fallas,
    }


if __name__ == '__main__':
    fijos, fallas_fijos = _casos_fijos()
    azar = _al_azar()
    salida = {
        'casos_fijos': {k: (v if isinstance(v, list) else {kk: vv for kk, vv in v.items()})
                        for k, v in fijos.items()},
        'casos_fijos_fallas': fallas_fijos,
        'al_azar': {k: v for k, v in azar.items() if k != 'fallas'},
        'al_azar_fallas': azar['fallas'],
        'ok': not fallas_fijos and not azar['fallas'],
    }
    print(json.dumps(salida, ensure_ascii=False, indent=1))
    assert not fallas_fijos, 'casos fijos que no dan lo de la tabla: %s' % fallas_fijos
    assert not azar['fallas'], 'invariantes rotos en %d entradas al azar' % len(azar['fallas'])
    sys.exit(0)
