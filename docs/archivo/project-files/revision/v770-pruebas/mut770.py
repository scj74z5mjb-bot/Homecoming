# Prueba del revisor, v7.70 PRO. 20 oct. Con modelo770.py (escrito desde pro-reglas §3 y el borrador, sin el JS del PRO).
# 1) Los números del borrador (N2, K4, N9, P3, R10b, M29). 2) Cada mutación M1–M30 con los casos que el borrador pone en C1–C6:
#    cuáles la atrapan y cuáles no. 3) M17 y Math.ceil en todos los minutos de varios días. Uso: python3 mut770.py
import sys, os, datetime as dt, itertools, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import modelo770 as M
D = dt.date; T = dt.datetime
fallas = []
def ok(cond, msg):
    print(('  ok  ' if cond else '  MAL ') + msg)
    if not cond: fallas.append(msg)

print('== 1. Números del borrador ==')
ok(M.semana(650000, 1, 35000, 10) == ('week', 430000, 61500, 10), 'N2: free 650,000, G 35,000, d 10 → semana 430,000 (por día 61,500)')
ok(M.semana(650000, 1, 35000, 5) == ('until', 615000), 'N2: d 5 → «Hasta el 30 · unos ₡615,000»')
L, N = M.periodo(D(2026, 10, 20), 30); ok(M.dias_que_faltan(T(2026, 10, 20, 9), 30) == 10 and M.dias_que_faltan(T(2026, 10, 25, 9), 30) == 5, 'N2: 20 oct → d 10; 25 oct → d 5')
ok(M.semana(5000, 1, 0, 20) == ('week', 1000, 250, 20), 'K4: r 5,000 y d 20 dan ₡1,000, no ₡0 (pro-reglas l. 158 está mal)')
ok(all(M.semana(5000, 1, 0, d)[1] > 0 for d in range(1, 32)), 'K4: con r 5,000 ningún d de 1 a 31 da ₡0')
ok(M.semana(2859, 1, 0, 20)[1] == 0 and M.semana(2860, 1, 0, 20)[1] == 1000, 'N2/C3: r 2,859 → ₡0; 2,860 → ₡1,000 (d 20)')
ok(max(r for r in range(1, 20000) if M.semana(r, 1, 0, 20)[1] == 0) == 2859, 'K4: con d 20, el último r que da ₡0 es 2,859')
ok(sorted({(7 * pd) for pd in range(990, 1010)} & {6999, 7000}) == [7000], 'C3: «7 × por día = 6,999» no existe (7 × por día es múltiplo de 7: 6,993 y 7,000)')
ok(M.semana(999 * 20, 1, 0, 20)[1] == 6000 and M.semana(1000 * 20, 1, 0, 20)[1] == 7000, 'C3: por día 999 → ₡6,000; 1,000 → ₡7,000 (el borde del millar)')
# período el día de pago
ok(M.dias_que_faltan(T(2026, 10, 30, 9), 30) == 31 and M.dias_que_faltan(T(2026, 10, 29, 9), 30) == 1, 'N2: el día de pago d = período (31); el día antes d = 1')
# N9 y P3
q1, q2, *_ = M.quincenas(1000000, 700000, 400000, 0, 200000, 0, [])
ok((q1, q2) == (500000, -100000), 'N9: el plan de la pregunta N2 da 500,000 y −100,000')
for lec in 'AB':
    ok(M.frases(q1, q2, 2, 0, lec) == (100000, None), f'C7 ({lec}): el 20 sin gastos, «Pasá ₡100,000» y sin «no alcanza»')
    ok(M.frases(q1, q2, 1, 450000, lec) == (None, None), f'N9 ({lec}): el 10 con ₡450,000, ni «Pasá…» ni «no alcanza»')
    ok(M.frases(q1, q2, 1, 520000, lec) == (None, 20000), f'N9 ({lec}): el 10 con ₡520,000, sin «Pasá…» y «no alcanza por ₡20,000»')
c1 = M.quincenas(1000000, 300000, 400000, 0, 200000, 0, [])[:2]
ok(c1 == (100000, 300000), 'P3 caso 1: el plan 100,000 y 300,000')
ok(M.frases(*c1, 1, 150000, 'A') == (None, 50000) and M.frases(*c1, 1, 150000, 'B') == (50000, 50000), 'P3 fotos 1 y 2: A solo «no alcanza ₡50,000»; B además «Pasá ₡50,000»')
c2 = M.quincenas(1000000, 300000, 400000, 150000, 0, 0, [{'due': 10, 'parte': 150000}])[:2]
ok(c2 == (-50000, 500000), 'P3 caso 2: el plan −50,000 y 500,000')
ok(M.frases(*c2, 1, 0, 'A') == (50000, None) == M.frases(*c2, 1, 0, 'B'), 'P3 foto 3: sin gastos, «Pasá ₡50,000» con A y con B')
ok(M.frases(*c2, 1, 2500, 'A') == (None, None) and M.frases(*c2, 1, 2500, 'B') == (52500, None), 'P3 fotos 4 y 5: con ₡2,500, A nada; B «Pasá ₡52,500»')
ok(M.frases(*c2, 1, 0, 'A2') == (None, None), 'P3: la letra sin el marco «ya anotaste» (A2) deja el caso 2 sin frase también sin gastos')
# mismas dos cajitas, distinta frase con A (la frase de A no sale solo de lo que se ve)
cx = M.quincenas(1000000, 300000, 400000, 100000, 0, 0, [{'due': 10, 'parte': 100000}])[:2]
ok(cx == (0, 500000) and (cx[0] - 50000, cx[1]) == (c2[0], c2[1]), 'P3: otro plan (q1 0, q2 500,000) con ₡50,000 de Gustitos deja las mismas dos cajitas que el caso 2 sin gastos')
ok(M.frases(*cx, 1, 50000, 'A') == (None, 50000) and M.frases(*c2, 1, 0, 'A') == (50000, None), '   con A: −₡50,000 / ₡500,000 da «no alcanza» en uno y «Pasá ₡50,000» en el otro')
ok(M.frases(*cx, 1, 50000, 'B')[0] == M.frases(*c2, 1, 0, 'B')[0] == 50000, '   con B: «Pasá ₡50,000» en los dos (la frase sale de las dos cajitas)')
# R10b ejemplos 1–3 (pro-reglas l. 228–242)
g = [M.gasto(D(2026, 10, 2), 20000, 'gus'), M.gasto(D(2026, 10, 5), 380000, 'com'), M.gasto(D(2026, 10, 17), 60000, 'com'), M.gasto(D(2026, 10, 18), 15000, 'gus')]
L, N = M.periodo(D(2026, 10, 20), 30); B, Q, G = M.lo_gastado(g, L, D(2026, 10, 20), 800000)
_, _, Gh = M.lo_gastado(g, D(2026, 10, 16), D(2026, 10, 20), 400000)
q1, q2, *_ = M.quincenas(1450000, 700000, 800000, 0, 0, 0, [])
ok((B, Q, G, 650000 - G, Gh, q1, q2 - Gh) == (440000, 35000, 35000, 615000, 15000, 300000, 335000), 'R10b ej. 1: B 440,000, G 35,000, Te queda hoy 615,000, Gh 15,000, cajitas 300,000 y 335,000')
_, _, Gh2 = M.lo_gastado([M.gasto(D(2026, 10, 3), 450000, 'com')], D(2026, 10, 1), D(2026, 10, 10), 400000)
ok(Gh2 == 50000, 'R10b ej. 2: Gh 50,000')
ok(M.lo_gastado([M.gasto(D(2026, 10, 18), 200001, 'com')], D(2026, 10, 16), D(2026, 10, 20), 400001 - 400001 // 2)[2] == 0, 'C7: lo básico ₡400,001, Comida ₡200,001 desde el 16 → Gh 0 (con e1 daría 1)')
ok(M.lo_gastado([M.gasto(D(2026, 10, 18), 200001, 'com')], D(2026, 10, 16), D(2026, 10, 20), 400001 // 2)[2] == 1, '   M40 (eh = e1) da Gh 1')

print('\n== 2. Mutaciones M1–M30 con los casos de C1–C6 ==')
def informe(m, casos, f_ok, f_mut, nota=''):
    atrapan = [c for c in casos if f_ok(c) != f_mut(c)]
    print(f'{m}: la atrapan {len(atrapan)} de {len(casos)} casos' + (f' · {nota}' if nota else ''))
    for c in atrapan[:3]: print('     ', repr(c)[:120], '→', f_ok(c), 'vs', f_mut(c))
    if not atrapan: fallas.append(m + ' no falla con los casos de C'); print('      NINGÚN CASO LA ATRAPA')
    return atrapan
# C1
TABLA = [('Compra por ₡3 200 en SODA', 3200), ('CRC 12 500,00 en X', 12500), ('3 200 colones en X', 3200), ('6450 colón en X', 6450),
         ('Pagó ₡6.450.', 6450), ('¢4.500 en X', 4500), ('₡6,450.00', 6450), ('₡6.450,00', 6450), ('CRC 12500', 12500), ('₡6,45', 6),
         ('₡1,500 en A, saldo ₡90,000', 1500), ('Compra aprobada el 05/10/2026 CRC 6,450.00 en SODA X', 6450), ('Tarjeta 4321 ₡6,450 en X', 6450),
         ('Compra 6,450.00 CRC 05/10/2026 SODA X', 6450), ('Compra 6,450.00 CRC 14:32 en X', 6450),
         ('Compra en AUTOMERCADO PASEO COLON 2 por CRC 6,450.00', 6450), ('Pagó 3 200 colones, saldo ₡90,000', 3200),
         ('₡0', None), ('Compra en SODA X', None), ('$12.50', None), ('₡1,000,000,000,000', None),
         ('₡6,50', 7), ('₡ 6 450', 6450), ('colones 3 200', 3200), ('Pagó en colones.', None)]
for txt, esp in TABLA: ok(M.leer_monto(txt) == esp, f'C1: «{txt}» → {esp}')
casos1 = [(t, '₡') for t, _ in TABLA] + [('Compra por ₡6,450.00 en X', c) for c in ('₡', '$', '€', '£', 'MX$')]
for m in ('M1', 'M2', 'M3', 'M4', 'M5', 'M6', 'M7'):
    informe(m, casos1, lambda c: M.leer_monto(*c), lambda c, m=m: M.leer_monto(*c, mut=m))
print('M8: sin esc() el comercio «<img src=x onerror=…>» entra como etiqueta: la prueba tiene que leer que no hay <img> en la hoja (no se puede ver en un modelo de números)')
# C2: período y lo gastado. Hoy 20 oct, día de pago 30 → L = 30 set.
hoy = D(2026, 10, 20); L, N = M.periodo(hoy, 30)
def vista(gs, ess=400000, free=600000, d=10):
    B, Q, G = M.lo_gastado(gs, L, hoy, ess)
    return (M.semana(free, ess, G, d), ('Gastaste', B) if B > 0 else None, G)
for grupo in ('gus', 'com'):
    casos2 = [[M.gasto(L - dt.timedelta(1), 30000, grupo)], [M.gasto(L, 30000, grupo)], [M.gasto(hoy, 30000, grupo)], [M.gasto(hoy + dt.timedelta(1), 30000, grupo)],
              [M.gasto(hoy, 300000, 'com')], [M.gasto(hoy, 400000, 'com')], [M.gasto(hoy, 450000, 'com')]]
    for m in ('M9', 'M10', 'M11', 'M12'):
        def fm(gs, m=m):
            B, Q, G = M.lo_gastado(gs, L, hoy, 400000, mut=m); return (M.semana(600000, 400000, G, 10), ('Gastaste', B) if B > 0 else None, G)
        informe(f'{m} (bordes en {grupo})', casos2, vista, fm)
        if grupo == 'com':
            only_cajita = [c for c in casos2 if vista(c)[0] != fm(c)[0]]
            print(f'      … mirando solo la cajita «Por semana»: {len(only_cajita)} de {len(casos2)}')
# C3: «Por semana». free 650,000, G 35,000, día de pago 30.
def dia(n): return T(2026, 10, 30, 9) - dt.timedelta(days=n) if n <= 30 else T(2026, 10, 30, 9)
casos3 = []
for fecha in [T(2026, 10, 29, 9), T(2026, 10, 24, 9), T(2026, 10, 23, 9), T(2026, 10, 22, 9), T(2026, 10, 2, 9), T(2026, 10, 30, 9)]:   # d 1, 6, 7, 8, 28, 31
    casos3.append(dict(ahora=fecha, free=650000, G=35000, st=1000))
casos3 += [dict(ahora=T(2026, 10, 20, 9), free=650000, G=650000, st=1000), dict(ahora=T(2026, 10, 20, 9), free=650000, G=700000, st=1000),
           dict(ahora=T(2026, 10, 10, 9), free=2859, G=0, st=1000), dict(ahora=T(2026, 10, 10, 9), free=2860, G=0, st=1000),
           dict(ahora=T(2026, 10, 10, 9), free=20000, G=0, st=1000), dict(ahora=T(2026, 10, 10, 9), free=19980, G=0, st=1000),
           dict(ahora=T(2026, 10, 20, 9), free=-5000, G=0, st=1000), dict(ahora=T(2026, 10, 20, 9), free=650, G=35, st=1)]
casos3_15 = [dict(c, ahora=c['ahora'].replace(hour=15)) for c in casos3]
def r7(c, mut=None):
    d = M.dias_que_faltan(c['ahora'], 30, mut='M17' if mut == 'M17' else None)
    if mut == 'M13': d = M.largo_periodo(c['ahora'].date(), 30)
    return M.semana(c['free'], 1, c['G'], d, c['st'], mut=mut if mut != 'M17' else None)
for m in ('M13', 'M14', 'M14b', 'M15', 'M16', 'M18'):
    informe(m, casos3, r7, lambda c, m=m: r7(c, m))
a9 = [c for c in casos3 if r7(c) != r7(c, 'M17')]
ok(not a9, 'M17 a las 9:00: ningún caso la ve (esperado: antes de las 12 no puede fallar)')
a15 = informe('M17 (los mismos a las 15:00)', casos3_15, r7, lambda c: r7(c, 'M17'))
print('      a las 15:00 la atrapan solo los d =', sorted({M.dias_que_faltan(c['ahora'], 30) for c in a15}),
      '· no la atrapan d =', sorted({M.dias_que_faltan(c['ahora'], 30) for c in casos3_15 if c not in a15}))
# C4: la semana. Semana del lunes 26 oct al domingo 1 nov; día de pago 30 (viernes).
g4 = [M.gasto(D(2026, 10, 25), 7000, 'gus'), M.gasto(D(2026, 10, 26), 10000, 'com'), M.gasto(D(2026, 10, 29), 20000, 'gus'),
      M.gasto(D(2026, 10, 31), 3000, ''), M.gasto(D(2026, 11, 1), 5000, 'com'), M.gasto(D(2026, 11, 2), 9000, 'gus')]
casos4 = [(D(2026, 10, 26), g4), (D(2026, 11, 1), g4), (D(2026, 11, 2), g4)]  # lunes, domingo, lunes con el gasto del domingo
for m in ('M19', 'M20', 'M21', 'M22'):
    informe(m, casos4, lambda c: M.esta_semana(c[1], c[0], M.periodo(c[0], 30)[0]), lambda c, m=m: M.esta_semana(c[1], c[0], M.periodo(c[0], 30)[0], mut=m))
# C5: barras
fil_medias = [{'paidTotal': 0, 'part': 10000, 'paid': False}, {'paidTotal': 0, 'part': 0, 'paid': False}]
casos5 = [dict(free=500000, debt=100000, filas=fil_medias, fm=50000, ent=[(D(2026, 10, 5), 20000)], desde=D(2026, 9, 30), B=0, G=0, mes=D(2026, 10, 1)),
          dict(free=500000, debt=100000, filas=[], fm=50000, ent=[(D(2026, 9, 30), 20000), (D(2026, 10, 5), 10000)], desde=D(2026, 9, 30), B=0, G=0, mes=D(2026, 10, 1)),
          dict(free=500000, debt=100000, filas=[], fm=50000, ent=[(D(2026, 10, 10), 20000)], desde=D(2026, 10, 15), B=0, G=0, mes=D(2026, 10, 1)),
          dict(free=-10000, debt=100000, filas=[], fm=0, ent=[], desde=D(2026, 9, 30), B=0, G=5000, mes=D(2026, 10, 1)),
          dict(free=0, debt=100000, filas=[], fm=0, ent=[], desde=D(2026, 9, 30), B=0, G=0, mes=D(2026, 10, 1))]
def b5(c, mut=None):
    desde = c['mes'] if mut == 'M24' else c['desde']
    return M.barras(c['free'], 400000, c['debt'], c['filas'], c['fm'], c['ent'], desde, c['B'], c['G'], mut=mut)
for m in ('M23', 'M24', 'M25'):
    at = informe(m, casos5, b5, lambda c, m=m: b5(c, m))
print('      M24: el caso que la atrapa tiene una entrada entre el 1 y L (día de pago 15) o justo en L cuando L es del mes anterior; «antes y después de L» solo no alcanza')
print('      M25: los casos que la atrapan tienen free ≤ 0; C5 no los lista (están en C3)')
# C6: quincena. Filas de la app (sonda_k5.py sobre la v7.64), con la parte del plan según T10 A.
def filas(*xs): return [{'due': d, 'parte': p} for d, p in xs]
casos6 = {
 'a = 1': dict(inc=1000000, a=1, ess=400000, debt=0, fund=0, yr=0, f=[], fx=[]),
 'a = inc − 1': dict(inc=1000000, a=999999, ess=400000, debt=0, fund=0, yr=0, f=[], fx=[]),
 'vencen 15, 16 y 31 (mes de 30)': dict(inc=1000000, a=500000, ess=400000, debt=90000, fund=0, yr=0, f=filas((15, 30000), (16, 30000), (30, 30000)), fx=filas((15, 30000), (16, 30000), (30, 30000))),
 'a medias, A vence el 10 (sonda 5)': dict(inc=1000000, a=500000, ess=400000, debt=100000, fund=0, yr=0, f=filas((10, 80000), (25, 20000)), fx=filas((10, 70000), (25, 20000))),
 'de más, A vence el 10 (sonda 3)': dict(inc=1000000, a=500000, ess=400000, debt=100000, fund=0, yr=0, f=filas((10, 80000), (25, 20000)), fx=filas((10, 120000), (25, 20000))),
 'sin deudas con saldo': dict(inc=1000000, a=500000, ess=400000, debt=0, fund=0, yr=0, f=[], fx=[]),
 'lo básico impar': dict(inc=1000000, a=500000, ess=400001, debt=0, fund=0, yr=0, f=[], fx=[]),
 'gastos del año impares': dict(inc=1000000, a=500000, ess=400000, debt=0, fund=0, yr=12345, f=[], fx=[]),
 'quitada ₡300,000 el 5 con la Tarjeta (m29)': dict(inc=1000000, a=300000, ess=400000, debt=50000, fund=0, yr=0, f=filas((5, 300000), (20, 20000)), fx=filas((5, 300000), (20, 20000))),
 'la misma sin la Tarjeta (control)': dict(inc=1000000, a=300000, ess=400000, debt=300000, fund=0, yr=0, f=filas((5, 300000)), fx=filas((5, 300000))),
 'cubierta por la bienvenida (sonda 1)': dict(inc=1000000, a=300000, ess=400000, debt=50000, fund=0, yr=0, f=filas((3, 60000)), fx=filas((3, 60000))),
}
def q6(c, mut=None):
    f = c['fx'] if mut == 'M26' else c['f']
    return M.quincenas(c['inc'], c['a'], c['ess'], c['debt'], c['fund'], c['yr'], f, mut=None if mut == 'M26' else mut)[:2]
for nombre, c in casos6.items():
    q = q6(c); ok(sum(q) == c['inc'] - c['ess'] - c['debt'] - c['fund'] - c['yr'], f'C6 invariante q1 + q2 = free: {nombre} → {q}')
for m in ('M26', 'M27', 'M28', 'M29', 'M30'):
    at = informe(m, list(casos6.values()), q6, lambda c, m=m: q6(c, m))
    print('      casos que la atrapan:', [k for k, v in casos6.items() if v in at])
print('      M27: ningún caso fijo de C6 tiene ahorro al mes; la atrapan el plan de N2 en C7 (ahorro ₡200,000) y los 500 al azar')
c = dict(casos6['vencen 15, 16 y 31 (mes de 30)'], fund=200000)
ok(q6(c) != q6(c, 'M27'), 'M27 con el caso de C6 más ahorro ₡200,000 sí falla')

print('\n== 3. M17 y Math.ceil, minuto a minuto ==')
dif17 = dif_ceil = n = 0; horas17 = set(); dvis = {}
for dia0 in range(1, 32):
    base = T(2026, 10, 1) + dt.timedelta(days=dia0 - 1)
    for minuto in range(0, 24 * 60):
        ahora = base + dt.timedelta(minutes=minuto); n += 1
        d0 = M.dias_que_faltan(ahora, 30); d17 = M.dias_que_faltan(ahora, 30, 'M17'); dc = M.dias_que_faltan(ahora, 30, 'ceil')
        if dc != d0: dif_ceil += 1
        if d17 != d0:
            dif17 += 1; horas17.add(ahora.hour)
            vis = M.semana(650000, 1, 35000, d0) != M.semana(650000, 1, 35000, d17)
            dvis.setdefault(d0, set()).add(vis)
print(f'  {n} minutos (1 al 31 oct, día de pago 30). Math.ceil desde la hora: {dif_ceil} diferencias. Math.round desde la hora: {dif17}, todas a partir de las {min(horas17)}:01')
print('  M17 se ve en la cajita (free 650,000, G 35,000) según d:', {d: sorted(v) for d, v in sorted(dvis.items())})
ok(dif_ceil == 0, 'Math.ceil sin la medianoche nunca cambia d')
ok(M.dias_que_faltan(T(2026, 10, 20, 12, 0), 30, 'M17') == 10 and M.dias_que_faltan(T(2026, 10, 20, 12, 1), 30, 'M17') == 9, 'M17: a las 12:00 en punto d sigue; a las 12:01 baja uno')
ok(M.dias_que_faltan(T(2026, 10, 29, 15), 30, 'M17') == 1, 'M17: el día antes del pago, máx(1, …) lo tapa')
# ¿con 2 ≤ d ≤ 6 se ve en algún lado del PRO?
vis26 = [(d, M.semana(r, 1, 0, d) != M.semana(r, 1, 0, d - 1)) for d in range(2, 7) for r in (1000, 50000, 615000)]
ok(not any(v for _, v in vis26), 'M17 con 2 ≤ d ≤ 6: la cajita y la hoja dicen lo mismo con d y con d − 1 (la rama «Hasta el» no usa d)')

print('\n== 4. Invariantes al azar (semilla 770) ==')
rng = random.Random(770); malos = dict(sem=0, hasta=0, mil=0, suma=0, borde0=0); n4 = 200000
for _ in range(n4):
    free = rng.choice([rng.randint(-50000, 3000), rng.randint(1, 2000000)]); G = rng.choice([0, rng.randint(0, 2000000), max(0, free + rng.randint(-5, 5))])
    d = rng.randint(1, 31); w = M.semana(free, 1, G, d)
    if w and w[0] == 'week' and w[1] * d > 7 * (free - G): malos['sem'] += 1
    if w and w[0] == 'until' and w[1] > free - G: malos['hasta'] += 1
    if w and w[0] in ('week', 'until') and w[1] % 1000: malos['mil'] += 1
    linea = M.barras(free, 400000, 0, [], 0, [], None, 0, G).get('total')
    caja_short = bool(w and w[0] == 'short'); linea_short = bool(linea and linea[1][0] == 'No alcanza por')
    if caja_short != linea_short: malos['borde0'] += 1
    inc = rng.randint(0, 3000000); a = rng.randint(1, max(1, inc)); ess = rng.randint(0, inc); debt = rng.randint(0, 500000); fund = rng.randint(0, 300000); yr = rng.randint(0, 100000)
    fil = [{'due': rng.randint(1, 31), 'parte': rng.randint(0, 300000)} for _ in range(rng.randint(0, 4))]
    q = M.quincenas(inc, a, ess, debt, fund, yr, fil)
    if q[0] + q[1] != inc - ess - debt - fund - yr: malos['suma'] += 1
print(f'  {n4} casos:', malos)
ok(not any(v for k, v in malos.items()), 'semana × d ≤ 7r, «Hasta el» ≤ r, múltiplos de 1000, q1 + q2 = free, y «No alcanza por» de la línea ⇔ el de la cajita (con free > 0 en las dos)')
# el borde free = 0 si la línea del total sale con free ≥ 0 (como dice K16)
w0 = M.semana(0, 1, 5000, 10); print('  free = 0 y G = 5,000: cajita', w0, '· línea si sale con free ≥ 0: «No alcanza por ₡5,000» → el invariante de C5 se rompe')

print('\nFALLAS:', len(fallas)); [print('  -', f) for f in fallas]
