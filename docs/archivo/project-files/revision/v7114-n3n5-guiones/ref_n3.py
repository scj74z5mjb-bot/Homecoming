"""ref_n3.py · Revisión (matemática), 12 nov. Referencia para N3, N4 y N5 (spec 6bs), escrita desde el texto del spec, SIN leer el código de la app
ni pruebas/v7114/ref_6bs.py. Dos modelos:

  spec(...)   · 6bs.0 a 6bs.3 y 6bs.9 tal como están escritos (N, N₉ y «termina en», meses del calendario, montos del archivo, avisos de la suscripción).
  verdad(...) · lo que se le debe a la tienda mes por mes, armado desde cero: el mes de hoy debe mín(c − p0, saldo) (0 si está cerrado), el siguiente
                mín(c − p1, lo que queda) (0 si está cerrado) y después c por mes hasta que se acabe el saldo (la última, lo que sobre).
Donde los dos no coinciden, el spec y la verdad se separan: se informa aparte (no es culpa del código).

c = lo que cobra la tienda (cents(d.min)); p0, p1 = lo pagado (pagos normales) con el mes de hoy y con el siguiente, al céntimo; done0 = la fila de hoy cuenta
como pagada (monthDone); B = saldo de hoy; bA = balAdv (saldo + lo adelantado al mes siguiente). Meses como k = 0 (hoy), 1 (el siguiente), 2…"""
import math

EPS = .005


import os
SPEC_B1 = os.environ.get('REF_SPEC', '195bcb70') != '431beb2e'


def r2(x):
    return round(x + 1e-9, 2) if x >= 0 else -round(-x + 1e-9, 2)


def ceil9(x):
    return math.ceil(x - 1e-9)


def colones(x):
    """money(ceil(x − 0.005)) sin el símbolo: colones hacia arriba."""
    return math.ceil(x - .005)


def ym_add(ym, k):
    y, m = int(ym[:4]), int(ym[5:7])
    t = y * 12 + m - 1 + k
    return f'{t // 12}-{t % 12 + 1:02d}'


def _n(c, minv, bal, meses):
    """N = a + ⌈(saldo − F) ÷ c⌉ (6bs.1). meses = [(p, cerrado)] en orden. Sin mes a medias: ⌈saldo ÷ cuota⌉ como antes."""
    f, a, rest = [], 0, r2(bal)
    for i, (p, cerrado) in enumerate(meses):
        x = 0
        if p > 0 and not cerrado:
            # 6bs.0 con 195bcb70 (B1): a M1 le toca como máximo lo que queda del saldo después de lo que debe M0: f(M0), o mín(c, saldo) si M0 no
            # tiene pagos y no está cerrado. Con REF_SPEC=431beb2e, el texto de antes (solo después de f(M0)).
            debe0 = r2(min(c, rest)) if (i == 1 and SPEC_B1 and not (meses[0][0] > 0) and not meses[0][1]) else 0
            x = r2(min(c - p, rest - debe0))
            if x > EPS:
                a += 1
                rest = r2(rest - x)
            else:
                x = 0
        f.append(x)
    if not a:
        return max(0, ceil9(bal / minv)), 0, 0.0, f
    return a + (ceil9(rest / c) if rest > EPS else 0), a, r2(sum(f)), f


def spec(minv, B, p0, p1, done0, bA, past):
    c = r2(minv)
    cerr0 = p0 >= c - EPS or done0
    cerr1 = p1 >= c - EPS
    N, a, F, f = _n(c, minv, B, [(p0, cerr0), (p1, cerr1)])
    N9, _, _, _ = _n(c, minv, bA, [(p0, cerr0)])
    fin = (1 if cerr0 else 0) + max(0, N9 - 1)          # meses desde hoy (cuoEnd: max(0, left − 1))
    # meses que se avisan (6bs.1 punto 5): N pagos, uno por mes, desde M0 (o M1 si M0 está cerrado); el mes cerrado se salta
    meses, k, n = [], (1 if cerr0 else 0), N
    while n > 0:
        if k == 1 and cerr1:
            k += 1
            continue
        meses.append(k)
        n -= 1
        k += 1
    # montos del archivo (6bs.3): a medias, lo que falta; los enteros, la cuota; el último entero, saldo − F − c × (los enteros de antes)
    medias = {0: f[0], 1: f[1]}
    enteros = [k for k in meses if not (k in medias and medias[k] > EPS)]
    monto = {}
    full = colones(c)
    for k in meses:
        if k in medias and medias[k] > EPS:
            monto[k] = colones(medias[k])
        else:
            monto[k] = full
    if enteros:
        ult = r2(B - F - c * (len(enteros) - 1))
        if colones(ult) != full:
            monto[enteros[-1]] = colones(ult)
    # 6l B5: el día de este mes ya pasó y M0 no está cerrado: ese pago no se avisa
    avisos = [k for k in meses if not (past and not cerr0 and k == 0)]
    # suscripción (6bs.9): dos avisos si M0 se avisa y el siguiente que se avisa no es M1
    sub_dos = len(avisos) > 1 and avisos[0] == 0 and avisos[1] != 1
    return {'c': c, 'N': N, 'a': a, 'F': F, 'f': f, 'N9': N9, 'fin': fin, 'cerr0': cerr0, 'cerr1': cerr1, 'meses': meses, 'avisos': avisos,
            'montos': {k: monto[k] for k in avisos}, 'sub_dos': sub_dos, 'full': full}


def verdad(minv, B, p0, p1, done0):
    c = r2(minv)
    cerr0 = p0 >= c - EPS or done0
    cerr1 = p1 >= c - EPS
    rest = r2(B)
    owes = []
    o0 = 0 if cerr0 else r2(min(c - p0, rest))
    rest = r2(rest - o0)
    o1 = 0 if cerr1 else r2(min(c - p1, rest))
    rest = r2(rest - o1)
    owes = [o0, o1]
    while rest > EPS:
        x = r2(min(c, rest))
        owes.append(x)
        rest = r2(rest - x)
    meses = [k for k, o in enumerate(owes) if o > EPS]
    return {'N': len(meses), 'meses': meses, 'montos': {k: colones(owes[k]) for k in meses}, 'owes': owes}


def ending_spec(B, S, clears=False, reg0=False):
    """6bs.1 punto 6: «Última cuota este mes»."""
    if B <= EPS:
        return reg0
    if S['cerr0']:
        return False
    return S['N'] == 1 or clears


if __name__ == '__main__':
    # los ejemplos de 6bs.5, a mano
    T = spec(20000, 80000, 20000, 15000, True, 95000, False)
    assert T['N'] == 5 and T['fin'] == 5 and T['avisos'] == [1, 2, 3, 4, 5] and T['montos'] == {1: 5000, 2: 20000, 3: 20000, 4: 20000, 5: 15000}, T
    T = spec(20000, 80000, 15000, 0, False, 80000, False)    # N3 sin adelanto, 11 nov, día 20
    assert T['N'] == 5 and T['fin'] == 4 and T['montos'] == {0: 5000, 1: 20000, 2: 20000, 3: 20000, 4: 15000}, T
    T = spec(20000, 90000, 20000, 10000, True, 100000, False)  # control N5
    assert T['N'] == 5 and T['montos'] == {1: 10000, 2: 20000, 3: 20000, 4: 20000, 5: 20000}, T
    T = spec(33333.33, 133333.32, 33333.33, 0, False, 133333.32, False)   # N4, 6 dic
    assert T['N'] == 4 and T['fin'] == 4 and T['avisos'] == [1, 2, 3, 4], T
    T = spec(20000, 105000 - 20000, 20000, 0, True, 85000, False)
    V = verdad(20000, 80000, 20000, 15000, True)
    assert V['meses'] == [1, 2, 3, 4, 5], V
    # el caso donde el spec y la verdad se separan: M0 sin pagar, M1 adelantado a medias, cerca del final
    T = spec(20000, 25000, 0, 10000, False, 35000, False); V = verdad(20000, 25000, 0, 10000, False)
    print('divergencia', T['N'], T['montos'], V['N'], V['montos'])
    print('ok')
