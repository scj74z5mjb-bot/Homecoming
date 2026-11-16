# Prueba del revisor · v7.65.1 · B1: cuántos «lo básico» con céntimos dejan fundMonths() < N cuando el ahorro ya es N × lo básico.
# Misma aritmética que la app (IEEE 754 doble, como JavaScript). Solo cuenta.
import math, random, sys
EPS = 2.220446049250313e-16
def cents(n): return math.floor((n + EPS) * 100 + 0.5) / 100
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 7651)
M = 200000
for nombre, lo, hi in [('₡ 1,000 a 999,999.99', 100000, 99999999), ('$ 10 a 9,999.99', 1000, 999999)]:
    cuenta = {('a_la_vez', N): 0 for N in (1, 2, 3)}; cuenta.update({('agregue', N): 0 for N in (1, 2, 3)}); con_cent = 0
    for _ in range(M):
        c = random.randint(lo, hi)
        if c % 100 == 0: continue
        con_cent += 1; e = c / 100
        f = 0.0
        for N in (1, 2, 3):
            f = cents(f + e)                      # «Agregué» lo básico N veces
            g = cents(N * e)                      # el ahorro escrito de una vez
            for k, x in (('agregue', f), ('a_la_vez', g)):
                if x / e < N and x >= N * e - .005: cuenta[(k, N)] += 1
    print(nombre, f'(muestras con céntimos: {con_cent})')
    for k in sorted(cuenta): print('  ', k, cuenta[k], f'{100*cuenta[k]/con_cent:.2f} %')
