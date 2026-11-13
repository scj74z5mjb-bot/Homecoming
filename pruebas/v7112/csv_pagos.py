"""v7112/csv_pagos.py · punto 7 del pedido de App (7 nov; Revisión del inventario K063, sección 1b y sección 3 punto 11): el CSV que baja
«Exportar pagos (CSV)» (Ajustes › Más) no tenía una prueba en verde que mirara sus montos y sus fechas (cuotastest solo busca un nombre y
un número sueltos; v751/r6-09 compara las horas con hoursFloor() de la misma app).

Lo que dice el spec (y nada más):
  · R6-09 (nota v7.51): «las horas del CSV salen enteras de payHours(), suman igual que la app y sin salario la celda va vacía».
  · 6bh.3 b (Wilmer, 6 nov 15:52:51Z): «el redondeo va con lo pagado de capital en todo lo que se ve (el historial, …, las horas, …, el
    CSV): ₡5,073 de capital, ₡0 de intereses». La cajita y el aviso de «Ya pagué» muestran las horas de esa fila: «el historial reparte las
    horas enteras por fecha».
  · Regla 6 / spec §116: en el CSV el nombre va sin escapar (texto plano).
  · Las horas de un monto: monto ÷ (salario ÷ horas al mes) (qué es Homecoming; 173 por defecto).
  · El spec NO dice el formato de los números del CSV (con o sin céntimos, punto decimal), ni el de la fecha, ni el orden de las filas.
    Aquí se exige solo lo que es dato: cada fila es un pago anotado (su fecha, su deuda, su total, sus intereses y su póliza, tal como se
    guardaron), Capital = total − intereses − póliza (el redondeo `red` cuenta como capital, 6bh.3 b), y las horas enteras repartidas por
    fecha: las de una fila = piso(capital acumulado hasta ella ÷ la hora) − piso(capital acumulado hasta la anterior ÷ la hora), que suman
    piso(capital total ÷ la hora). El orden por fecha sale de «reparte por fecha»; se exige porque sin él el reparto no es el de la app.
    Los números se comparan como números (a ₡0.000001); cómo se escriben se anota en info_formato.
  · 6bk.4 (7 nov, por el hallazgo de esta misma prueba): «“Capital” se escribe redondeado al céntimo. El valor no cambia (…); solo se
    quita el ruido. Las otras columnas no cambian.» y la prueba «exige como mucho dos decimales en “Capital” y que la suma de Capital +
    Intereses + Póliza dé el Total al céntimo». Eso se exige en cada fila (`_capital_dos_decimales`, `_suma_al_centimo`, leyendo el
    texto de cada celda como número decimal exacto, sin coma flotante).
Lo esperado sale de cuentas hechas aquí (Fraction, céntimos), con los pagos que esta prueba escribe; nada sale de funciones de la app.
El archivo se lee como baja: Ajustes › «Más» › «Exportar pagos (CSV)».

Casos (SOLO=id,id):
  colones  ES, día, 390: 6 pagos desordenados en el arreglo (sep y oct 2026; dos el mismo día), uno con póliza, uno con céntimos en el
           total y los intereses, una última cuota con red ₡0.62, un pago extra y uno de una deuda ya quitada (nombre del pago).
           Salario ₡900,000 y 173 h: la hora es ₡5,202.31…
  horas    EN, noche, 320: salario ₡650,000 y 260 h al mes (60 h por semana): la hora es ₡2,500; tres pagos que dejan restos para que el
           reparto por fecha se vea (por fecha ₡1,400, ₡3,700, ₡2,400 de capital → 0, 2, 1 h; en el orden del arreglo darían 0, 1, 2)
  sin_salario  ES, 390: salario 0: la columna de horas va vacía en cada fila (R6-09)
  control  las cuentas propias: 6bh.3 b (₡5,073 de capital con red ₡0.62) y el reparto del caso horas.

Prueba de que puede fallar (copias de app/index.html con UN cambio, APP=copia; 7 nov 2026, v7.112 5bbf58c0, Chromium 1243):
  | mutante (en csv() o payHours())                                          | falla                                              |
  | `p.total` → `p.total+1`                                                  | colones/sin_salario/horas: el total de cada fila   |
  | `capOf(p)` → `principalOf(p)` (el redondeo red fuera del capital)         | colones y sin_salario, fila 3 (la última cuota)    |
  | sin `.sort(…)` (las filas en el orden del arreglo)                        | colones fila 1: fecha, deuda y montos              |
  | `(PH[p.id]||0)` → `(PH[p.id]||0)+1`                                       | las horas de cada fila                             |
  | `p.date` → `p.date.slice(0,7)` (solo año y mes)                           | la fecha de cada fila                              |
  | `S.debts.find(x=>x.id===p.debt)` → `S.debts[0]` (el nombre de otra deuda) | colones filas 2, 3 y 6                             |
  | en payHours, `Math.floor(c/h+1e-9)` → `Math.round(c/h)`                   | colones filas 1, 2, 4; horas filas 1 y 2           |
  | (6bk.4) la app de antes de c58002ac (5bbf58c0): Capital sin redondear       | colones y sin_salario, fila 6:                  |
  |                                                                              | «36339.130000000005» (_capital_dos_decimales)    |
  | (6bk.4) `Math.round(capOf(p)*100)/100` → `Math.round(capOf(p))` (al colón)   | colones y sin_salario, filas 2, 5 y 6           |
  |                                                                              | (_suma_al_centimo y _capital)                    |
Con la v7.112 de c58002ac pasa.

Uso (desde pruebas/):  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python v7112/csv_pagos.py            APP=/ruta/copia/index.html python v7112/csv_pagos.py            SOLO=horas
"""
import asyncio, os, re, sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _k063cifras import (deuda, estado, c, ok, correr)  # noqa: E402

DEBTS = [deuda('t1', 'Tarjeta BAC', 250000, 15000, 12, apr=30), deuda('p1', 'Préstamo carro', 1800000, 67089.25, 20, type='loan', apr=18, ins=4500),
         deuda('q1', 'Refri a cuotas', 0, 5072.38, 3, type='cuotas')]


def pago(id, debt, date, total, interest=0, ins=0, **k):
    p = {'id': id, 'debt': debt, 'date': date, 'total': total, 'interest': interest, 'ins': ins}
    p.update(k); return p


PAGOS = [pago('a6', 'p1', '2026-10-20', 67089.25, 26250.12, 4500),
         pago('a1', 't1', '2026-09-12', 15000, 6250),
         pago('a3', 'q1', '2026-10-03', 5073, 0, 0, red=0.62),
         pago('a2', 'x9', '2026-09-28', 40000.10, 1234.56, 0, name='Tarjeta vieja'),
         pago('a5', 't1', '2026-10-12', 30000, 0, 0, extra=True),
         pago('a4', 't1', '2026-10-12', 15000, 5900.35)]

HORAS_DEBTS = [deuda('h1', 'Visa', 400000, 20000, 10, apr=24)]
HORAS_PAGOS = [pago('b3', 'h1', '2026-10-10', 2400), pago('b1', 'h1', '2026-08-10', 1400), pago('b2', 'h1', '2026-09-10', 3700)]


def filas(texto):
    """el CSV como lo escribe la app: campos entre comillas, «""» dentro; separador coma o punto y coma (el spec no lo fija)."""
    out = []
    for ln in texto.replace('\r\n', '\n').lstrip('﻿').split('\n'):
        if ln.strip():
            out.append([x[1:-1].replace('""', '"') for x in re.findall(r'"(?:[^"]|"")*"', ln)])
    return out


def modelo(pagos, debts, salary, hours):
    """las filas esperadas: [fecha, nombre, total, intereses, póliza, capital (Fraction), horas (int o None)] en orden de fecha
    (los del mismo día, en el orden en que se anotaron)."""
    nombres = {d['id']: d['name'] for d in debts}
    orden = sorted(range(len(pagos)), key=lambda i: (pagos[i]['date'], i))
    hora = Fraction(salary) / hours if salary > 0 and hours > 0 else None
    acum, prev, out = 0, 0, []
    for i in orden:
        p = pagos[i]
        cap = c(p['total']) - c(p['interest']) - c(p['ins'])           # céntimos; red va dentro (6bh.3 b)
        h = None
        if hora is not None:
            acum += cap
            f = int((Fraction(acum, 100) / hora) // 1)
            h, prev = f - prev, f
        out.append([p['date'], nombres.get(p['debt'], p.get('name', '')), Fraction(c(p['total']), 100), Fraction(c(p['interest']), 100),
                    Fraction(c(p['ins']), 100), Fraction(cap, 100), h])
    return out


def num(s):
    try:
        return Fraction(s.replace(',', '.')) if re.fullmatch(r'-?\d+([.,]\d+)?(e-?\d+)?', s.strip()) else None
    except Exception:
        return None


def cerca(a, b):
    return a is not None and b is not None and abs(a - b) <= Fraction(1, 10 ** 6)


async def bajar_csv(pg):
    """Ajustes › «Más» › «Exportar pagos (CSV)»: lo que baja el navegador."""
    await pg.click('header [data-action=settings]'); await pg.wait_for_timeout(450)
    await pg.evaluate("(()=>{if(document.querySelector('#view .aj-grupo')){document.querySelectorAll('#view .aj-cab[aria-expanded=false]').forEach(b=>b.click());return}document.querySelector('#view [data-action=more],#sheet [data-action=more]').click()})()"); await pg.wait_for_timeout(450)
    async with pg.expect_download() as dl:
        await pg.click('#sheet [data-action=csv], #view [data-action=csv]')
    d = await dl.value
    return d.suggested_filename, open(await d.path(), encoding='utf-8', newline='').read()


async def un_caso(N, R, tg, debts, pagos, lang, tema, W, salary, hours):
    e = estado(debts, 200000, lang, tema, salary=salary, hours=hours)
    e['payments'] = [dict(p) for p in pagos]
    pg = await N.abrir(e, W, caso=tg, downloads=True)
    nombre, txt = await bajar_csv(pg)
    F = filas(txt)
    ok(R, f'{tg}_archivo', nombre.endswith('.csv') and len(F) == len(pagos) + 1 and all(len(f) == 7 for f in F),
       {'nombre': nombre, 'filas': len(F), 'columnas': [len(f) for f in F], 'inicio': txt[:120]})
    M = modelo(pagos, debts, salary, hours)
    vistos = F[1:]
    R[f'info_{tg}_formato'] = [f[2:6] for f in vistos]
    for k, (m, v) in enumerate(zip(M, vistos + [[]] * (len(M) - len(vistos)))):
        v = v + [''] * (7 - len(v))
        et = f'{tg}_fila{k + 1}'
        ok(R, et + '_fecha', v[0] == m[0], {'visto': v[0], 'esperado': m[0]})
        ok(R, et + '_deuda', v[1] == m[1], {'visto': v[1], 'esperado': m[1]})
        cap = v[5].strip()
        ok(R, et + '_capital_dos_decimales', bool(re.fullmatch(r'-?\d+([.,]\d{1,2})?', cap)), {'visto': cap})
        partes = [num(v[j]) for j in (5, 3, 4, 2)]
        ok(R, et + '_suma_al_centimo', None not in partes and abs(partes[0] + partes[1] + partes[2] - partes[3]) < Fraction(1, 200),
           {'capital': v[5], 'intereses': v[3], 'poliza': v[4], 'total': v[2]})
        for j, nom in ((2, 'total'), (3, 'intereses'), (4, 'poliza'), (5, 'capital')):
            ok(R, f'{et}_{nom}', cerca(num(v[j]), m[j]), {'visto': v[j], 'esperado': str(float(m[j]))})
        if m[6] is None:
            ok(R, et + '_horas_vacia', v[6] == '', {'visto': v[6]})
        else:
            ok(R, et + '_horas', v[6] == str(m[6]), {'visto': v[6], 'esperado': m[6]})
    if M[0][6] is not None:
        tot = sum(m[6] for m in M)
        hora = Fraction(salary) / hours
        ok(R, f'{tg}_horas_suman_el_piso_del_total', tot == int((sum(m[5] for m in M) / hora) // 1), tot)


async def c_colones(N, R):
    await un_caso(N, R, 'colones', DEBTS, PAGOS, 'es', 'light', 390, 900000, 173)


async def c_horas(N, R):
    await un_caso(N, R, 'horas', HORAS_DEBTS, HORAS_PAGOS, 'en', 'dark', 320, 650000, 260)


async def c_sin_salario(N, R):
    await un_caso(N, R, 'sin_salario', DEBTS, PAGOS, 'es', 'light', 390, 0, 173)


async def c_control(N, R):
    m = modelo(PAGOS, DEBTS, 900000, 173)
    ok(R, 'control_6bh3b_capital_con_red', [x[5] for x in m if x[0] == '2026-10-03'] == [Fraction(5073)], [str(x[5]) for x in m])
    h = modelo(HORAS_PAGOS, HORAS_DEBTS, 650000, 260)
    ok(R, 'control_reparto_por_fecha', [x[0] for x in h] == ['2026-08-10', '2026-09-10', '2026-10-10'] and [x[6] for x in h] == [0, 2, 1],
       [(x[0], x[6]) for x in h])
    # en el orden del arreglo (sin ordenar por fecha) el reparto sería octubre 0, agosto 1, setiembre 2: el caso «horas» lo distingue
    acum, prev, otro = 0, 0, []
    for p in HORAS_PAGOS:
        acum += c(p['total']); f = int((Fraction(acum, 100) / 2500) // 1); otro.append(f - prev); prev = f
    ok(R, 'control_otro_orden_da_otro_reparto', otro == [0, 1, 2], otro)


CASOS = [('control', c_control), ('colones', c_colones), ('horas', c_horas), ('sin_salario', c_sin_salario)]

if __name__ == '__main__':
    asyncio.run(correr(CASOS, 'csv_pagos'))
