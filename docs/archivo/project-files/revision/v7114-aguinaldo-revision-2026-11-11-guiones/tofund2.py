"""G1: redondeo de «A tu ahorro» = Math.round(3 × lo básico − ahorro) con montos en céntimos (colones).
Compara la cuenta de la app (doble de JS) con la cuenta exacta (fracciones, mitad hacia arriba, como pide C15),
y la misma cuenta con el arreglo propuesto Math.round(cents(...)). Python usa el mismo doble IEEE que JS."""
import math, random
from fractions import Fraction as F
EPS = 2.220446049250313e-16
def jsround(x):
    r = math.floor(x); return r + 1 if x - r >= 0.5 else r
def cents(n):
    return n if abs(n) >= 1e15 else jsround((n + EPS) * 100) / 100
random.seed(1)
N = 2000000; pos = 0; emp = 0; mal_hoy = 0; mal_fix = 0; mal_fix_emp = 0; ej = []
for it in range(N):
    e = random.randint(1, 50000000) / 100      # lo básico ₡0.01 .. ₡500,000
    f = random.randint(0, 150000000) / 100     # ahorro ₡0 .. ₡1,500,000
    x = e * 3 - f
    ex = F(round(e * 100)) * 3 / 100 - F(round(f * 100)) / 100
    if ex <= 0: continue
    pos += 1
    ok = math.floor(ex + F(1, 2))
    hoy = jsround(x); fix = jsround(cents(x))
    if ex.denominator == 2: emp += 1
    if hoy != ok:
        mal_hoy += 1
        if len(ej) < 5: ej.append((e, f, repr(x), str(ex), hoy, ok))
    if fix != ok:
        mal_fix += 1
print(f'casos con 3×básico − ahorro > 0: {pos:,}')
print(f'de esos, empates exactos en ,5: {emp:,}')
print(f'hoy (Math.round del doble) distinto de la cuenta exacta: {mal_hoy:,} de {pos:,}')
print(f'con el arreglo Math.round(cents(...)): {mal_fix:,} de {pos:,}')
print('ejemplos (básico, ahorro, doble JS, exacto, app, exacto redondeado):')
for t in ej: print('  ', t)
