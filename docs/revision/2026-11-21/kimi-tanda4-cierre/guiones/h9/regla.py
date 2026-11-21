"""Revisión independiente de H9 (6bu.22).

Mi regla, escrita desde la decisión de Wil (21 nov 05:53:52Z, «Partir lo que se ve»):
  D = el número entero que muestra «Más al mes».
  «Va al plan» = la mitad de D, hacia abajo (división entera).
  «Para vos» = D menos eso.
D sale de lo que muestra money(): el entero redondeado de amt (redondeo de JS: ,5 sube).
Cuentas de la regla con enteros de Python (exactos), no con floats.

Transcripción a mano de la línea de Kimi (46f1841), para comparar:
  mostrado = Math.round(amt); plan = Math.floor(mostrado/2); tuyo = mostrado - plan
con floats (doble precisión, como JS).

Uso: python3 -I regla.py [semilla] [n]
"""
import math, random, sys
from fractions import Fraction
from decimal import Decimal


def js_round(x):
    """Math.round de JS: el entero más cercano; empate hacia +inf."""
    if x != x or x in (math.inf, -math.inf):
        return x
    f = math.floor(x)
    return float(f + 1) if (x - f) >= 0.5 else float(f)


def money_num(x):
    """El número que pinta money(): (Math.round(n)||0). Devuelve int."""
    r = js_round(x)
    if r != r or r == 0:
        return 0
    return int(r)


def mia(amt):
    D = money_num(amt)                 # lo que dice «Más al mes»
    plan = D // 2                      # la mitad, hacia abajo
    vos = D - plan                     # lo que sobra
    return D, plan, vos


def kimi(amt):
    mostrado = js_round(amt)
    plan = math.floor(mostrado / 2) if mostrado == mostrado else mostrado
    tuyo = mostrado - plan
    return money_num(amt), money_num(plan), money_num(tuyo)


def wipct(s):
    """Transcripción de wiPct (igual en v7.116 y en 46f1841)."""
    import re
    x = re.sub('[\\s   ]', '', '' if s is None else str(s))
    x = re.sub('%$', '', x)
    if not re.fullmatch(r'\d+([.,]\d+)?', x):
        return None
    n = float(x.replace(',', '.', 1))
    return n if 1 <= n <= 100 else None


def amt_de(sal, pct_txt):
    p = wipct(pct_txt)
    if p is None:
        return None
    return sal * p / 100            # mismo orden que JS: (sal*p)/100


def comparar(casos):
    malos, rev = [], 0
    for etiqueta, amt in casos:
        a, b = mia(amt), kimi(amt)
        D, pl, vo = a
        rev += 1
        prob = []
        if a != b:
            prob.append(f'mia {a} != kimi {b}')
        if pl + vo != D:
            prob.append('no suma')
        if vo < pl:
            prob.append('Para vos < plan')
        if vo - pl not in (0, 1):
            prob.append('diferencia > 1')
        if prob:
            malos.append((etiqueta, amt, prob))
    return rev, malos


def main():
    semilla = int(sys.argv[1]) if len(sys.argv) > 1 else 916
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 200000
    rnd = random.Random(semilla)
    casos = []

    # 1. Bordes directos de amt
    fr = [0, 0.25, 0.4, 0.49999, 0.4999999999, 0.49999999999999994, 0.5, 0.5000000001, 0.50001, 0.6, 0.75, 0.99999]
    for k in list(range(0, 2001)) + [99999, 100000, 100001, 100003, 175812, 181250, 15001, 15002,
                                     49999999, 50000000, 2**52 - 3, 2**52 - 2, 2**52 - 1]:
        for f in fr:
            casos.append((f'k={k}+{f}', k + f))
    # potencias de 2 grandes (por encima de 2**53 todos los floats son pares)
    for e in range(50, 60):
        for d in (-3, -2, -1, 0, 1, 2, 3):
            casos.append((f'2^{e}{d:+d}', float(2**e + d)))

    # 2. Ejemplos del spec y de la decisión
    ejemplos = [('₡1,000,010 10', 1000010, '10'), ('₡1,450,000 12,125', 1450000, '12,125'),
                ('₡1,000,030 10', 1000030, '10'), ('₡1,450,000 12,5', 1450000, '12,5'),
                ('$1,010 10', 1010, '10'), ('$500 1', 500, '1'), ('₡500,050 3', 500050, '3'),
                ('₡1,450,000 100', 1450000, '100'), ('$1,000.12 10', 1000.12, '10')]
    for et, s, p in ejemplos:
        casos.append((et, amt_de(s, p)))

    # 3. Al azar: salarios en ₡ (1e4..5e7) y $ (20..1e5) con 0, 1 o 2 decimales y a veces más;
    #    porcentajes que acepta wiPct: enteros, 1 a 6 decimales, coma o punto, con «%» o espacios.
    def pct_txt():
        tipo = rnd.random()
        if tipo < 0.3:
            v = str(rnd.randint(1, 100))
        else:
            dec = rnd.choice([1, 1, 2, 2, 3, 4, 6, 9])
            ent = rnd.randint(1, 99)
            v = f'{ent}{rnd.choice([".", ","])}{rnd.randint(0, 10**dec - 1):0{dec}d}'
        if rnd.random() < 0.1:
            v += rnd.choice(['%', ' %', ' %'])
        return v
    def sal(cur):
        lo, hi = (10000, 50000000) if cur == '₡' else (20, 100000)
        base = rnd.uniform(lo, hi) if rnd.random() < .5 else math.exp(rnd.uniform(math.log(lo), math.log(hi)))
        dec = rnd.choice([0, 0, 1, 2, 2, 5])
        return round(base, dec) if dec else float(int(base))
    sin_pct = 0
    for i in range(N):
        cur = rnd.choice(['₡', '$'])
        s, p = sal(cur), pct_txt()
        a = amt_de(s, p)
        if a is None:
            sin_pct += 1
            continue
        casos.append((f'{cur}{s} {p!r}', a))

    # 4. Todos los porcentajes enteros 1..100 y del deslizador (1..30) con varios salarios fijos
    for s in (10000, 10001, 333333, 450000, 450000.5, 999999.99, 1450000, 50000000, 20, 21, 1005, 1000.12, 99999.99, 100000):
        for p in range(1, 101):
            casos.append((f'fijo {s} {p}', amt_de(s, str(p))))

    rev, malos = comparar(casos)
    print(f'casos revisados: {rev}; porcentajes que wiPct no aceptó (saltados): {sin_pct}')
    print(f'iguales (mia == kimi y suma y orden): {rev - len(malos)} de {rev}')
    for m in malos[:20]:
        print('  MAL', m)

    # 5. Ejemplos de la decisión, a la vista
    for et, s, p in ejemplos:
        a = amt_de(s, p)
        print(f'  {et:22s} amt={a!r:>22}  mia={mia(a)}  kimi={kimi(a)}')

    # 6. Cuántos casos al azar tienen amt con fracción distinta de 0 y de ,5 (los que la prueba de Kimi no cubre)
    otras = sum(1 for et, a in casos if (a - math.floor(a)) not in (0.0, 0.5))
    print(f'casos con fracción distinta de 0 y 0,5: {otras} de {rev}')


if __name__ == '__main__':
    main()
