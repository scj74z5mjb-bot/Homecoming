# Prueba del revisor, v7.70 PRO, borrador v4 (38b771e). 20 oct.
# Los casos fijos que la v4 copió de las notas 9 a 13 de la revisión de la v3, corridos con mi modelo (modelo770.py, de pro-reglas §3),
# con la letra de la v4: ¿cada caso trae el dato que su mutación toca, y la mutación cambia algo que se ve?
# Uso: python3 casos_fijos_v4.py /ruta/a/la/carpeta/de/modelo770.py
import sys, datetime as dt
sys.path.insert(0, sys.argv[1] if len(sys.argv) > 1 else '.')
import modelo770 as m
fallas = []
def ver(nombre, bien, mal, debe_cambiar=True):
    ok = (bien != mal) == debe_cambiar
    if not ok: fallas.append(nombre)
    print(('  ok  ' if ok else 'FALLA ') + f'{nombre}: bien {bien} · mutada {mal}' + ('' if debe_cambiar else ' (se espera igual)'))

print('C1 · M7 (tope 10¹³ en vez de 10¹²)')
for txt, cambia in (('Compra por ₡1,000,000,000,000 en X', True), ('Compra por ₡5,000,000,000,000 en X', True),
                    ('Compra por ₡10,000,000,000,000 en X', False), ('Compra por ₡999,999,999,999 en X', False)):
    ver('M7 ' + txt, m.leer_monto(txt), m.leer_monto(txt, mut='M7'), cambia)

print('C2 · M9, M10 y M12 con el gasto del borde (día de pago 15, hoy 20 oct, L = 15 oct; lo que te queda ₡650,000; lo básico ₡400,000)')
hoy = dt.date(2026, 10, 20); L, N = m.periodo(hoy, 15); d = m.dias_que_faltan(dt.datetime(2026, 10, 20, 9, 0), 15)
for k, nombre in (('gus', 'Gustitos'), ('com', 'Comida')):
    for dia, mut in ((L - dt.timedelta(days=1), 'M9'), (L, 'M12'), (hoy + dt.timedelta(days=1), 'M10')):
        gs = [m.gasto(dia, 7000, k)]
        B0, Q0, G0 = m.lo_gastado(gs, L, hoy, 400000); B1, Q1, G1 = m.lo_gastado(gs, L, hoy, 400000, mut=mut)
        caj0, caj1 = m.semana(650000, 400000, G0, d), m.semana(650000, 400000, G1, d)
        lin0, lin1 = (('Gastaste', B0) if B0 > 0 else None), (('Gastaste', B1) if B1 > 0 else None)
        ver(f'{mut} {nombre} el {dia.day}: la cajita', caj0, caj1, k == 'gus')
        ver(f'{mut} {nombre} el {dia.day}: «Gastaste {{B}}»', lin0, lin1, k == 'com')

print('C3 · M17 a las 15:00: d = 7 siempre se ve; con d ≥ 8 depende de r')
for dia, r_, cambia in ((23, 615000, True), (10, 615000, True), (10, 20000, False)):
    ahora = dt.datetime(2026, 10, dia, 15, 0); d0 = m.dias_que_faltan(ahora, 30); d1 = m.dias_que_faltan(ahora, 30, mut='M17')
    s0, s1 = m.semana(r_, 400000, 0, d0), m.semana(r_, 400000, 0, d1)
    ver(f'M17 el {dia} (d {d0} → {d1}), r ₡{r_:,}, la cajita', s0[:2], s1[:2], cambia)
    ver(f'M17 el {dia} (d {d0} → {d1}), r ₡{r_:,}, la hoja (por día y días)', s0[2:], s1[2:], len(s0) > 2 or len(s1) > 2)

print('C5 · M24 (el ahorro desde el 1 del mes en vez de L), ahorro al mes ₡50,000')
for P, hoy_, entrada in ((15, dt.date(2026, 10, 20), dt.date(2026, 10, 10)), (30, dt.date(2026, 10, 10), dt.date(2026, 9, 30))):
    Lf, _ = m.periodo(hoy_, P); ent = [(entrada, 50000)]
    bien = m.barras(650000, 400000, 50000, [], 50000, ent, Lf, 0, 0)['ahorro']
    mal = m.barras(650000, 400000, 50000, [], 50000, ent, hoy_.replace(day=1), 0, 0)['ahorro']
    ver(f'M24 día de pago {P}, hoy {hoy_}, entrada {entrada}', bien, mal)

print('C5 · la línea del total de la v4 (solo con free > 0; sin «Gastaste ₡0»), M25 y M51')
def total_v4(free, G, mut=None):
    if not (free > 0 or (mut == 'M25' and free <= 0) or (mut == 'M51' and free >= 0)): return None
    if G > free: return ('No alcanza por', G - free)
    return ('Gastaste', G) if G > 0 else None
for free, G, mut, cambia in ((-10000, 5000, 'M25', True), (0, 5000, 'M51', True), (0, 0, 'M51', False), (50000, 0, None, False)):
    ver(f'{mut or "sin mutación"} free {free}, G {G}', total_v4(free, G), total_v4(free, G, mut), cambia)
print('  nunca «Gastaste ₡0»:', all(total_v4(f, 0) is None for f in (-1, 0, 1, 50000)))

print('C5 · M52 (la barra de deudas con las filas también sin deudas con saldo): 0 filas, debt ₡50,000')
ver('M52 0 filas', 100, m.barra(0, 50000))

print('C6 · M26 (x.amount de monthPayments) con las filas de la v7.64 (sonda_k5.py, estados 5 y 3)')
deb = 100000
f5_bien = [{'due': 10, 'parte': 70000 + 10000}, {'due': 25, 'parte': 20000}]; f5_m26 = [{'due': 10, 'parte': 70000}, {'due': 25, 'parte': 20000}]
ver('M26 a medias (estado 5)', m.quincenas(1000000, 300000, 400000, deb, 0, 0, f5_bien)[2], m.quincenas(1000000, 300000, 400000, deb, 0, 0, f5_m26)[2])
f3_campo = [{'due': 10, 'parte': 80000}, {'due': 25, 'parte': 20000}]; f3_m26 = [{'due': 10, 'parte': 120000}, {'due': 25, 'parte': 20000}]
ver('M26 de más (estado 3), con el campo nuevo de K5', m.quincenas(1000000, 300000, 400000, deb, 0, 0, f3_campo)[2], m.quincenas(1000000, 300000, 400000, deb, 0, 0, f3_m26)[2])
ver('M26 de más (estado 3), sin el campo (paidTotal, como m29.py)', m.quincenas(1000000, 300000, 400000, deb, 0, 0, f3_m26)[2], m.quincenas(1000000, 300000, 400000, deb, 0, 0, f3_m26)[2], False)

print('C6 · M27 y M30: vencen el 15 (₡30,000), el 16 (₡20,000) y el 31 de un mes de 30 (₡10,000)')
fil = [{'due': 15, 'parte': 30000}, {'due': 16, 'parte': 20000}, {'due': 30, 'parte': 10000}]
for fondo, cambia in ((0, False), (200000, True)):
    ver(f'M27 ahorro al mes ₡{fondo:,}', m.quincenas(1000000, 300000, 400000, 60000, fondo, 0, fil)[:2], m.quincenas(1000000, 300000, 400000, 60000, fondo, 0, fil, mut='M27')[:2], cambia)
ver('M30 la del 15', m.quincenas(1000000, 300000, 400000, 60000, 0, 0, fil)[:2], m.quincenas(1000000, 300000, 400000, 60000, 0, 0, fil, mut='M30')[:2])
print('FALLAS:', len(fallas), fallas)
