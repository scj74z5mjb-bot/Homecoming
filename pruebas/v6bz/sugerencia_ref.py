"""v6bz/sugerencia_ref.py · referencia independiente de la regla 6bz.5 («la app sugiere cuánto apartar»).

Regla del proyecto (13 oct): esta referencia la escribe otro modelo SOLO desde el texto de «### 6bz.5» del spec,
sin ver pruebas/v6bz/sugerencia_regla.py ni el código de la app. Lo único que se miró de la app vieja (v7.105)
es cómo se definen los datos de entrada que el texto nombra: savNext (escalones e×12÷52, e, 2e, 3e; margen 0,005;
F = ceil(escalón − f); mes de llegada = día 1 del mes de hoy + n meses), monthParts (D ya viene redondeado a enteros)
y el formato de mes.

Aritmética: fractions.Fraction para todo. Los números que entran (int, float, str, Decimal) se convierten con
Fraction(str(x)), es decir, se toma el decimal que la persona escribió, no el binario que guarda un float.
Así el redondeo (⌈ ⌉, ⌊ ⌋ y los bordes ± 0,005) no depende de flotantes. Ver sugerencia_compara.py para
cuánto cambia eso frente a una cuenta con flotantes (nada en 20,000 casos al azar; solo podría cambiar justo
en un borde a medio céntimo, donde el float de 3e − 0,005 no es exactamente ese decimal).

Entradas (todas existen ya en la app):
  e   lo básico al mes (S.essentials)
  f   el ahorro hoy (S.fund.balance)
  m   el ahorro al mes (S.fund.monthly)
  D   lo que te queda al mes sin apartar nada: inc − ess − yr − debt de monthParts({budget:S.budget, fund:0}).
      Puede ser negativo. El texto no manda redondearlo otra vez: se usa tal cual llega.
  cur S.cur: '₡' (colones, U = 1,000) o '$' (dólares, U = 1).
  hoy_anio, hoy_mes  el mes de hoy (hoy_mes 1–12).

Salida: dict con
  caso  'sin_basico' | 'tres_meses' | 'no_alcanza' | 'ya_aparta' | 'sugiere'
  y, cuando hay cuenta (todo menos sin_basico y tres_meses): meta ('goal_w'|'goal_1'|'goal_2'|'goal_3'),
  F, B, T, S (enteros, en la moneda; S es múltiplo de U), y si caso == 'sugiere': n (meses) y mes ('AAAA-MM').
"""
from fractions import Fraction
from decimal import Decimal
import math

MARGEN = Fraction(5, 1000)          # 0,005 · el margen de 6q.9 b
MESES_PARA_LLEGAR = 6               # [C2]
PARTE_DEL_SOBRANTE = Fraction(1, 2) # [C3] la mitad de D


def _fr(x):
    """Fraction exacta del decimal que representa x (no del binario de un float)."""
    if isinstance(x, Fraction):
        return x
    if isinstance(x, bool):
        return Fraction(int(x))
    if isinstance(x, int):
        return Fraction(x)
    if isinstance(x, Decimal):
        return Fraction(x)
    if isinstance(x, float):
        if x != x or x in (float('inf'), float('-inf')):
            raise ValueError('entrada no finita: %r' % (x,))
        return Fraction(repr(x))
    return Fraction(str(x).strip().replace(',', ''))


def unidad(cur):
    """[C1] U: ₡1,000 en colones; $1 en dólares."""
    return Fraction(1000) if str(cur) == '₡' else Fraction(1)


def escalon(e, f):
    """El siguiente escalón de savNext: el primero con f < escalón − 0,005.
    Devuelve (clave, monto) o None si ya están los tres meses."""
    pasos = [(e * 12 / 52, 'goal_w'), (e, 'goal_1'), (e * 2, 'goal_2'), (e * 3, 'goal_3')]
    for monto, clave in pasos:
        if f < monto - MARGEN:
            return clave, monto
    return None


def mes_mas(anio, mes, n):
    """Día 1 del mes (anio, mes) + n meses, como d.setDate(1); d.setMonth(d.getMonth()+n). 'AAAA-MM'."""
    idx = (anio * 12 + (mes - 1)) + n
    return '%04d-%02d' % (idx // 12, idx % 12 + 1)


def ref(e, f, m, D, cur='₡', hoy_anio=2026, hoy_mes=11):
    e, f, m, D = _fr(e), _fr(f), _fr(m), _fr(D)
    U = unidad(cur)

    # 1. Sin lo básico.
    if e <= 0:
        return {'caso': 'sin_basico'}
    # 2. Con los tres meses (margen de medio céntimo).
    if f >= 3 * e - MARGEN:
        return {'caso': 'tres_meses'}

    # Meta y lo que falta, tal cual savNext.
    clave, monto = escalon(e, f)   # con f < 3e − 0,005 siempre hay uno
    F = math.ceil(monto - f)        # entero ≥ 1

    # 4. B: lo que hace falta para llegar en 6 meses, hacia arriba a la unidad.
    B = math.ceil(Fraction(F) / MESES_PARA_LLEGAR / U) * U
    # 5. T: la mitad de lo que te queda, hacia abajo a la unidad.
    T = math.floor(max(Fraction(0), D) * PARTE_DEL_SOBRANTE / U) * U
    # 6.
    S = min(B, T)

    out = {'meta': clave, 'escalon': monto, 'F': int(F), 'B': int(B), 'T': int(T), 'S': int(S), 'U': int(U)}
    # 7. No alcanza para sugerir.
    if S < U:
        out['caso'] = 'no_alcanza'
        return out
    # 8. Ya apartás eso o más.
    if m >= S:
        out['caso'] = 'ya_aparta'
        return out
    # 9. Sugerencia y mes de llegada.
    n = math.ceil(Fraction(F) / S)
    out['caso'] = 'sugiere'
    out['n'] = int(n)
    out['mes'] = mes_mas(int(hoy_anio), int(hoy_mes), int(n))
    return out


# Las 7 filas de la tabla de 6bz.5 (hoy = noviembre 2026), con el resultado que dice el texto.
TABLA = [
    # nombre, e, f, m, D, meta, F, B, T, S, caso, n, mes
    ('base',   800000, 1800000, 60000, 101292, 'goal_3', 600000, 100000,  50000, 50000, 'ya_aparta',  None, None),
    ('small',  480000,   40000, 10000, 103333, 'goal_w',  70770,  12000,  51000, 12000, 'sugiere',    6, '2027-05'),
    ('house', 1100000,  600000, 50000, 237083, 'goal_1', 500000,  84000, 118000, 84000, 'sugiere',    6, '2027-05'),
    ('split',  480000,   30000, 10000, 150000, 'goal_w',  80770,  14000,  75000, 14000, 'sugiere',    6, '2027-05'),
    ('tight',  450000,       0,     0, -43000, 'goal_w', 103847,  18000,      0,     0, 'no_alcanza', None, None),
    ('cuotas', 430000,   20000, 10000, 120000, 'goal_w',  79231,  14000,  60000, 14000, 'sugiere',    6, '2027-05'),
    ('cards',  650000,  150000, 20000, 113750, 'goal_1', 500000,  84000,  56000, 56000, 'sugiere',    9, '2027-08'),
]


def _comprobar_tabla():
    malas = 0
    for nombre, e, f, m, D, meta, F, B, T, S, caso, n, mes in TABLA:
        r = ref(e, f, m, D, '₡', 2026, 11)
        esperado = {'meta': meta, 'F': F, 'B': B, 'T': T, 'S': S, 'caso': caso}
        if caso == 'sugiere':
            esperado.update({'n': n, 'mes': mes})
        got = {k: r.get(k) for k in esperado}
        ok = got == esperado
        malas += not ok
        print('%-7s %s  %s' % (nombre, 'ok ' if ok else 'MAL', got if not ok else ''))
        if not ok:
            print('        esperado', esperado)
    print('tabla 6bz.5: %d de %d filas coinciden' % (len(TABLA) - malas, len(TABLA)))
    assert malas == 0


if __name__ == '__main__':
    _comprobar_tabla()
