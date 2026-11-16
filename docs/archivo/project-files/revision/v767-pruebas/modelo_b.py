# Prueba del revisor, borrador v7.67 «¿Ya pagaste?», versión 3 (506a829). 20 oct. Python puro: no lee el JS ni la app.
# Modelo escrito desde el texto del borrador (N1, N2, Y5) y del spec (6l R: el período va del último día de pago, incluido, al siguiente;
# un día que no existe en el mes pasa al último día).
# Mira cuatro cosas:
#  1. E5c otra vez, con mi código: pares período–deuda con 0 o 2 vencimientos.
#  2. Una persona que abre la app todos los días (o cada 5 días) y contesta cada vez que sale la tarjeta, y que cambia el día de pago
#     una vez (cualquier día de pago viejo y nuevo, cualquier día del cambio de oct 2026 a mar 2027). Con la regla B (marca = la fecha
#     del próximo día de pago; sale si la marca es anterior al próximo de hoy; ventana [max(último, marca), próximo)): ¿las ventanas
#     contestadas quedan una detrás de la otra, sin hueco ni encima? Con la regla A (marca = el mes que empieza): ¿algún mes sale dos veces
#     o ninguna? A con «la marca no es el mes» (N2, condición 1, tal como está escrita) y con «el mes es posterior a la marca».
#  3. Con la regla B: ¿cuántas ventanas contestadas traen vencimientos del mes ANTERIOR al día en que se contesta?
#     (N3 solo dice de dónde salen las filas del mes de hoy y del siguiente.)
#  4. Los casos fijos y las mutaciones de K1 y K2, cada uno con lo que tiene que dar.
import datetime as dt, calendar, json, sys
D = dt.date
def mk(y, m, dia):
    while m < 1: y -= 1; m += 12
    while m > 12: y += 1; m -= 12
    return D(y, m, min(dia, calendar.monthrange(y, m)[1]))
def periodo(P, d):
    last = mk(d.year, d.month, P)
    if last > d: last = mk(d.year, d.month - 1, P)
    return last, mk(last.year, last.month + 1, P)
def mes_que_empieza(P, d):
    last, nxt = periodo(P, d)
    unos = [x for x in (last + dt.timedelta(k) for k in range((nxt - last).days)) if x.day == 1]
    assert len(unos) == 1, (P, d)
    return unos[0].strftime('%Y-%m')
def vencen(Dd, a, b):  # fechas de vencimiento de una deuda del día Dd en [a, b)
    return [x for x in (mk(a.year, a.month + k, Dd) for k in (-1, 0, 1, 2)) if a <= x < b]

out = {}
# 1 · E5c
vistos, n, raros = set(), 0, {0: [], 2: []}
d = D(2026, 1, 1)
while d <= D(2028, 12, 31):
    for P in range(1, 32):
        last, nxt = periodo(P, d)
        if (P, last) in vistos: continue
        vistos.add((P, last))
        for Dd in range(1, 32):
            n += 1; c = vencen(Dd, last, nxt)
            if len(c) != 1: raros.setdefault(len(c), []).append([P, Dd, str(last), str(nxt)])
    d += dt.timedelta(1)
out['1_E5c'] = {'pares': n, 'con_0': len(raros[0]), 'con_2': len(raros[2]), 'otros': [k for k in raros if k not in (0, 2)],
                'dias_de_pago_raros': sorted({r[0] for r in raros[0] + raros[2]}), 'deudas_raras': sorted({r[1] for r in raros[0] + raros[2]})}

# 2 y 3 · la persona con un cambio de día de pago
T0, T1 = D(2026, 9, 1), D(2027, 6, 30)
dias = [T0 + dt.timedelta(k) for k in range((T1 - T0).days + 1)]
PER = {(P, x): periodo(P, x) for P in range(1, 32) for x in dias}
MQE = {(P, x): mes_que_empieza(P, x) for P in range(1, 32) for x in dias}
def corrida(Pv, Pn, c, cada, regla):
    marca = None; vent = []; meses = []; prev_mes = 0
    for i, x in enumerate(dias):
        if i % cada: continue
        P = Pv if x < c else Pn
        last, nxt = PER[(P, x)]
        if regla == 'B':
            if marca is None or marca < nxt:
                a = last if marca is None else max(last, marca)
                vent.append((a, nxt, x))
                if vent[:-1] and a < D(x.year, x.month, 1): prev_mes += 1   # sin contar la primera ventana (la persona empieza a mitad de un período)
                marca = nxt
        else:
            m = MQE[(P, x)]
            if marca is None or (m != marca if regla == 'A_distinto' else m > marca):
                meses.append(m); marca = m
    return vent, meses, prev_mes
res = {'B_cada_1': None, 'B': {'corridas': 0, 'con_hueco': 0, 'encimadas': 0, 'ej_hueco': [], 'ej_encima': [], 'ventanas_con_mes_anterior': 0, 'ej_mes_anterior': []},
       'A_distinto': {'corridas': 0, 'con_repetido': 0, 'con_saltado': 0, 'ej_repetido': []},
       'A_posterior': {'corridas': 0, 'con_repetido': 0, 'con_saltado': 0, 'ej_repetido': []}}
res['B1'] = {k: (0 if not isinstance(v, list) else []) for k, v in res['B'].items()}; del res['B_cada_1']
res['B5'] = res.pop('B')
res['B'] = res['B5']
cambios = [D(2026, 10, 1) + dt.timedelta(k) for k in range(0, 182, 2)]   # cada dos días, oct 2026 a mar 2027
for cada in (1, 5):
    for Pv in range(1, 32):
        for Pn in range(1, 32):
            if Pn == Pv: continue
            for c in cambios:
                v, _, pm = corrida(Pv, Pn, c, cada, 'B'); r = res['B' if cada == 5 else 'B1']; r['corridas'] += 1
                r['ventanas_con_mes_anterior'] += pm
                if pm and len(r['ej_mes_anterior']) < 3:
                    w = next(w for w in v if w[0] < D(w[2].year, w[2].month, 1))
                    r['ej_mes_anterior'].append({'cada': cada, 'dia_viejo': Pv, 'dia_nuevo': Pn, 'cambio': str(c), 'contesta': str(w[2]), 'ventana': [str(w[0]), str(w[1])]})
                h = [(v[k - 1], v[k]) for k in range(1, len(v)) if v[k][0] > v[k - 1][1]]
                e = [(v[k - 1], v[k]) for k in range(1, len(v)) if v[k][0] < v[k - 1][1]]
                if h:
                    r['con_hueco'] += 1
                    if len(r['ej_hueco']) < 3: r['ej_hueco'].append([cada, Pv, Pn, str(c), [str(z) for z in h[0][0]], [str(z) for z in h[0][1]]])
                if e:
                    r['encimadas'] += 1
                    if len(r['ej_encima']) < 3: r['ej_encima'].append([cada, Pv, Pn, str(c), [str(z) for z in e[0][0]], [str(z) for z in e[0][1]]])
                if cada == 1:
                    for reg in ('A_distinto', 'A_posterior'):
                        _, ms, _ = corrida(Pv, Pn, c, cada, reg); r = res[reg]; r['corridas'] += 1
                        rep = len(ms) != len(set(ms)); sal = any((int(b[:4]) * 12 + int(b[5:])) - (int(a[:4]) * 12 + int(a[5:])) > 1 for a, b in zip(ms, ms[1:]))
                        r['con_repetido'] += rep; r['con_saltado'] += sal
                        if rep and len(r['ej_repetido']) < 3: r['ej_repetido'].append({'dia_viejo': Pv, 'dia_nuevo': Pn, 'cambio': str(c), 'meses': [m for m in ms if '2026-09' <= m <= '2027-02']})
del res['B']
out['2_3_cambio_de_dia'] = res   # B1: abre la app todos los días; B5: cada 5 días; A: todos los días

# 4 · casos fijos y mutaciones de K1 y K2
def ok(nombre, valor, espera): return {'caso': nombre, 'da': valor, 'espera': espera, 'bien': valor == espera}
K = []
# K1
K.append(ok('día 30, 30 oct: mes que empieza', mes_que_empieza(30, D(2026, 10, 30)), '2026-11'))
K.append(ok('mutación «el mes de hoy», día 30, 30 oct (tiene que dar distinto de 2026-11)', D(2026, 10, 30).strftime('%Y-%m') != '2026-11', True))
K.append(ok('día 1, 1 nov: mes que empieza', mes_que_empieza(1, D(2026, 11, 1)), '2026-11'))
K.append(ok('mutación «el mes siguiente al de hoy», día 1, 1 nov (da 2026-12)', mk(2026, 12, 1).strftime('%Y-%m'), '2026-12'))
K.append(ok('mutación «el mes de paydays().next», día 1, 1 nov', periodo(1, D(2026, 11, 1))[1].strftime('%Y-%m'), '2026-12'))
K.append(ok('mutación «el mes de next», ¿falla también con día 30 el 30 oct? (no: da lo mismo)', periodo(30, D(2026, 10, 30))[1].strftime('%Y-%m') == mes_que_empieza(30, D(2026, 10, 30)), True))
K.append(ok('caso fijo UTC: día 30, 29 oct 23:55 CR → mes que empieza', mes_que_empieza(30, D(2026, 10, 29)), '2026-10'))
K.append(ok('mutación «fecha en UTC» (= 30 oct)', mes_que_empieza(30, D(2026, 10, 30)), '2026-11'))
# K2 (regla A, marca = mes)
def sale_A(marca, P, hoy, cmp='distinto'):
    m = mes_que_empieza(P, hoy); return m != marca if cmp == 'distinto' else m > marca
K.append(ok('contestó 24 set con día 24, abre 3 oct: sale', sale_A(mes_que_empieza(24, D(2026, 9, 24)), 24, D(2026, 10, 3)), False))
K.append(ok('mutación «mes del calendario»: marca 2026-09, el 3 oct el mes de hoy es 2026-10 → sale', '2026-09' != '2026-10', True))
K.append(ok('contestó 30 oct día 30; 2 nov día 15: sale', sale_A('2026-11', 15, D(2026, 11, 2)), False))
K.append(ok('mutación «marca = último día de pago»: 2026-10-30 contra 2026-10-15 → sale', str(D(2026, 10, 30)) != str(periodo(15, D(2026, 11, 2))[0]), True))
K.append(ok('contestó 30 oct día 30; 2 nov día 5: sale', sale_A('2026-11', 5, D(2026, 11, 2)), False))
K.append(ok('contestó 30 oct día 30; 31 oct pone día 1: sale (con «no es»)', sale_A('2026-11', 1, D(2026, 10, 31)), False))
K.append(ok('lo mismo con «es posterior a la marca»', sale_A('2026-11', 1, D(2026, 10, 31), 'posterior'), False))
K.append(ok('contestó 15 oct día 15; 20 oct pone día 1: sale (con «no es»)', sale_A('2026-11', 1, D(2026, 10, 20)), False))
# K2 con la regla B (marca = fecha)
def sale_B(marca, P, hoy): return marca < periodo(P, hoy)[1]
K.append(ok('B: contestó 30 oct día 30 (marca 30 nov); 2 nov día 15: sale', sale_B(D(2026, 11, 30), 15, D(2026, 11, 2)), False))
K.append(ok('B: lo mismo, el 15 nov: sale, ventana', [sale_B(D(2026, 11, 30), 15, D(2026, 11, 15)), str(max(periodo(15, D(2026, 11, 15))[0], D(2026, 11, 30))), str(periodo(15, D(2026, 11, 15))[1])], [True, '2026-11-30', '2026-12-15']))
K.append(ok('B: contestó 30 oct, cambia ese mismo día a 15: sale', sale_B(D(2026, 11, 30), 15, D(2026, 10, 30)), False))
K.append(ok('B: día 15, 15 oct: vencimientos de una deuda del 20 y una del 10', [[str(x) for x in vencen(20, *periodo(15, D(2026, 10, 15)))], [str(x) for x in vencen(10, *periodo(15, D(2026, 10, 15)))]], [['2026-10-20'], ['2026-11-10']]))
K.append(ok('B: día 30 y deuda del 30, el 30 oct', [str(x) for x in vencen(30, *periodo(30, D(2026, 10, 30)))], ['2026-10-30']))
K.append(ok('B: día 31 y deuda del 31, el 30 nov (mes de 30)', [str(x) for x in vencen(31, *periodo(31, D(2026, 11, 30)))], ['2026-11-30']))
K.append(ok('B: día 31 y deuda del 31, el 31 oct', [str(x) for x in vencen(31, *periodo(31, D(2026, 10, 31)))], ['2026-10-31']))
K.append(ok('B: día 30 y deuda del 28, el 30 ene 2027 y el 28 feb 2027', [[str(x) for x in vencen(28, *periodo(30, D(2027, 1, 30)))], [str(x) for x in vencen(28, *periodo(30, D(2027, 2, 28)))]], [[], ['2027-02-28', '2027-03-28']]))
K.append(ok('B: día 15, primera apertura del período el 3 nov: ventana y vencimientos de la deuda del 20 y la del 10',
            [[str(x) for x in periodo(15, D(2026, 11, 3))], [str(x) for x in vencen(20, *periodo(15, D(2026, 11, 3)))], [str(x) for x in vencen(10, *periodo(15, D(2026, 11, 3)))]],
            [['2026-10-15', '2026-11-15'], ['2026-10-20'], ['2026-11-10']]))
out['4_K1_K2'] = K
out['4_fallas'] = [k['caso'] for k in K if not k['bien']]
print(json.dumps(out, ensure_ascii=False, indent=1))
