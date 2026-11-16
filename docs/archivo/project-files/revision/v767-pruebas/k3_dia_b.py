# Prueba del revisor, v7.67 borrador 3: ¿con la regla B alguna fila tiene un día distinto del que daría dueThisMonth (el día de la deuda en el mes de hoy)?
# Modelo propio, Python puro. Revisa el día en que sale la tarjeta (el día de pago) y la primera apertura 1 a 10 días después.
import datetime as dt, calendar, json
def mk(y, m, d):
    while m < 1: y -= 1; m += 12
    while m > 12: y += 1; m -= 12
    return dt.date(y, m, min(d, calendar.monthrange(y, m)[1]))
def periodo(P, d):
    last = mk(d.year, d.month, P)
    if last > d: last = mk(d.year, d.month - 1, P)
    return last, mk(last.year, last.month + 1, P)
dif = []; n = 0
for P in range(1, 32):
    for k in range(37):
        last, nxt = periodo(P, mk(2026 + k // 12, 1 + k % 12, P))
        for espera in range(0, 11):
            hoy = last + dt.timedelta(espera)
            if hoy >= nxt: break
            for D in range(1, 32):
                for x in (mk(last.year, last.month + j, D) for j in (-1, 0, 1, 2)):
                    if last <= x < nxt:
                        n += 1
                        if x.day != min(D, calendar.monthrange(hoy.year, hoy.month)[1]): dif.append([P, D, str(hoy), str(x)])
ant=[r for r in dif if r[3][:7]<r[2][:7]]; sig=[r for r in dif if r[3][:7]>r[2][:7]]
print(json.dumps({'filas': n, 'con_dia_distinto': len(dif), 'de_un_mes_anterior': len(ant), 'del_mes_siguiente': len(sig), 'ejemplos_siguiente': sig[:6]}, ensure_ascii=False))
