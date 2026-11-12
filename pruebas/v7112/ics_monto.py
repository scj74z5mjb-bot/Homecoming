"""v7112/ics_monto.py · punto 1 de la sección 3 de la Revisión del inventario K063 (7 nov): el monto de cada recordatorio del calendario
(.ics) no tenía una prueba en verde que pudiera fallar (el mutante M19, «+₡1» en `rem_desc`, vivía en journey.py).

Lo que dice el spec:
  · 6bh.6 (Wilmer, 6 nov 20:28:02Z, «hacia arriba mejor»): «donde la app muestra la cuota o el pago mínimo de una deuda (d.min), lo muestra
    en colones enteros hacia arriba: minUp(d) = ceil(d.min − 0.005). ₡5,072.38 → ₡5,073; ₡67,089.25 → ₡67,090; ₡5,072 → ₡5,072.» Entre los
    lugares nombra «el recordatorio de calendario (`rem_desc`)».
  · 6ab.2 punto 3: el monto sale solo en el archivo que baja (Android y computadora); en el calendario por suscripción del iPhone, nunca.
  · 6l T6: todo monto con money() (el símbolo de la moneda, unidades enteras, «,» de miles), también en dólares.
  · 6bs.3 punto 5 (v7.114, N5; puesta al día el 12 nov): en una compra a cuotas, si el ÚLTIMO pago (saldo − cuota × los pagos enteros de antes), en
    colones hacia arriba, dice otro monto que la cuota, lleva un aviso aparte en su mes (UID homecoming-<id>-<AAAAMM>@homecoming.app, sin RRULE) con
    `rem_desc` y ese monto: «ningún aviso del archivo dice un monto que no es». Aquí es q1: saldo ₡50,001.50 con cuota ₡12,500.50 son tres de
    ₡12,500.50 y una última de ₡12,500.00; el reloj es 28 oct y su día (el 3) ya pasó sin anotarse, así que la de octubre no se avisa (6l B5): el
    aviso de siempre dice «₡12,501» (noviembre y diciembre) y el de enero de 2027, aparte, «₡12,500». d4 ($195 con $48.75: cuatro iguales) no se parte.
    La cuenta sale de v7114/ref_6bs.py (escrita desde el spec).
Lo esperado: por cada deuda con saldo, un VEVENT con UID homecoming-<id>@homecoming.app y DESCRIPTION = la frase `rem_desc` del diccionario
(texto) con {amount} = símbolo + ceil(d.min en céntimos ÷ 100), calculado aquí. Las deudas en 0 no tienen evento; el del día de pago
(homecoming-payday) no trae monto. El archivo se lee como baja: se toca «Recordármelos en el calendario» en la hoja «Pagos de este mes» y
se guarda lo que el navegador descarga (Chromium no es iPhone: baja el archivo).

Casos (SOLO=id,id):
  colones   ES, día, 390: tarjeta ₡5,072.38, préstamo ₡67,089.25, compra a cuotas ₡12,500.50, tarjeta ₡15,000 (sin céntimos) y una
            deuda en ₡0 (sin evento)
  dolares   EN, noche, 320, en dólares: tarjeta $35.40, préstamo $210.01, tarjeta $99, compra a cuotas $48.75
  centimo   ES, noche, 440: mínimos de ₡1,000.01 (→ ₡1,001: con Math.round sería ₡1,000) y ₡2,000.99 (→ ₡2,001); dos deudas para que un
            monto cruzado entre deudas también se vea
Cada caso mira además que el archivo esté bien formado (BEGIN/END iguales) y que no haya errores de consola.

Prueba de que puede fallar (copias de app/index.html con UN cambio, APP=copia; 7 nov 2026, v7.112 240984a6, Chromium 1243):
  | mutante                                                                          | resultado                                         |
  | M19: `money(minUp(d))` → `money(minUp(d)+1)` en rem_desc                         | falla: colones, dolares y centimo (todas las filas) |
  | M19b: `money(minUp(d))` → `money(d.min)` (Math.round, sin hacia arriba)          | falla: las filas con céntimos menores de .50     |
  | M19c: `money(minUp(d))` → `money(minUp(ds[0]))` (el monto de otra deuda)         | falla: todas las filas menos la primera          |
  | M-6bs (12 nov, sobre 4809e892): el último pago corto con el monto de la cuota (`a:amt(Q.last)` → `a:full`)  | falla: colones (ok_colones_monto_q1_202701) |
  | la app de antes de 6bs (43566bf3): un solo aviso de q1, con «₡12,501» también en enero          | falla: colones (ok_colones_monto_q1_202701, ok_colones_eventos) |
Con la v7.112 sin cambio pasaba (antes de 6bs). Solo Chromium; no comprobado en iPhone (ahí va la suscripción, sin monto).

Uso (desde pruebas/):  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python v7112/ics_monto.py            APP=/ruta/copia/index.html python v7112/ics_monto.py            SOLO=dolares
"""
import asyncio, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'v7114'))
import ref_6bs  # noqa: E402  (spec 6bs: los pagos que faltan de una compra a cuotas, mes por mes)
from _k063cifras import (deuda, estado, c, money, hacia_arriba, norm, ok, llenar, I18N, hoja, correr, RELOJ)  # noqa: E402

COLONES = [deuda('t1', 'Tarjeta BAC', 300000, 5072.38, 12), deuda('p1', 'Préstamo carro', 2500000, 67089.25, 20, type='loan', apr=18),
           deuda('q1', 'Refri a cuotas', 50001.50, 12500.50, 3, type='cuotas'), deuda('t2', 'Tarjeta Davi', 150000, 15000, 25, apr=30),
           deuda('z0', 'Ya pagada', 0, 8000.40, 15)]
DOLARES = [deuda('d1', 'Visa', 900, 35.40, 5, apr=24), deuda('d2', 'Car loan', 8000, 210.01, 14, type='loan', apr=9),
           deuda('d3', 'Master', 2000, 99, 22, apr=30), deuda('d4', 'TV', 195, 48.75, 9, type='cuotas')]
CENTIMO = [deuda('m1', 'Tarjeta uno', 90000, 1000.01, 10), deuda('m2', 'Tarjeta dos', 120000, 2000.99, 18)]


def presupuesto(debts):
    """los mínimos hacia arriba (un_caso le suma 20,000, o 200 en dólares): solo hace falta que el pago alcance (spec §3)."""
    return sum(hacia_arriba(c(d['min'])) for d in debts if d['balance'] > 0)


def leer_ics(txt):
    """RFC 5545: desdoblar (CRLF + espacio), separar los VEVENT y quitar el escape de TEXT (\\n \\; \\, \\\\)."""
    t = txt.replace('\r\n ', '').replace('\r\n\t', '')
    evs = []
    for bloque in re.findall(r'BEGIN:VEVENT\r\n(.*?)END:VEVENT', t, re.S):
        props = {}
        for ln in bloque.split('\r\n'):
            if ln.startswith('BEGIN:VALARM'):
                break
            if ':' in ln:
                k, v = ln.split(':', 1)
                props.setdefault(k, v)
        d = props.get('DESCRIPTION', '')
        d = re.sub(r'\\([\\;,nN])', lambda m: '\n' if m.group(1) in 'nN' else m.group(1), d)
        evs.append({'uid': props.get('UID'), 'desc': d, 'rrule': props.get('RRULE'), 'dtstart': props.get('DTSTART')})
    bal = all(t.count('BEGIN:' + k) == t.count('END:' + k) for k in ('VCALENDAR', 'VEVENT', 'VALARM'))
    return evs, bal


async def bajar(pg):
    """«Pagos de este mes» › «Recordármelos en el calendario»: lo que baja el navegador."""
    await hoja(pg, 'shMonth()')
    bt = pg.locator('#sheetBody [data-action=reminders]')
    async with pg.expect_download() as dl:
        await bt.click()
    d = await dl.value
    p = await d.path()
    return d.suggested_filename, open(p, encoding='utf-8', newline='').read()


async def un_caso(N, R, tg, debts, lang, tema, W, cur):
    e = estado(debts, presupuesto(debts) + (200 if cur == '$' else 20000), lang, tema, cur, salary=(3000 if cur == '$' else 900000))
    pg = await N.abrir(e, W, caso=tg, downloads=True)
    I = await I18N(pg, lang)
    nombre, txt = await bajar(pg)
    evs, bal = leer_ics(txt)
    ok(R, f'{tg}_archivo', nombre.endswith('.ics') and txt.startswith('BEGIN:VCALENDAR') and bal, {'nombre': nombre, 'balanceado': bal, 'inicio': txt[:40]})
    por_uid = {x['uid']: x['desc'] for x in evs}
    vivas = [d for d in debts if d['balance'] > 0]
    aparte = 0
    y0, m0, d0 = int(RELOJ[:4]), int(RELOJ[5:7]), int(RELOJ[8:10])
    for d in vivas:
        uid = f"homecoming-{d['id']}@homecoming.app"
        esp = llenar(I['rem_desc'], amount=money(100 * hacia_arriba(c(d['min'])), cur))
        ok(R, f"{tg}_monto_{d['id']}", norm(por_uid.get(uid)) == norm(esp), {'visto': por_uid.get(uid), 'esperado': esp, 'min': d['min']})
        if d.get('type') == 'cuotas':   # spec 6bs.3 punto 5: el último pago, si dice otro monto, va aparte en su mes con su monto (aquí nadie pagó nada este mes)
            A = ref_6bs.Compra(d['min'], d['balance']).archivo(dia_pasado=d0 > d['due'])
            for k, monto, ap in A:
                if not ap:
                    continue
                aparte += 1
                ym = ref_6bs.ym_mas(f'{y0}-{m0:02d}', k).replace('-', '')
                u2 = f"homecoming-{d['id']}-{ym}@homecoming.app"
                e2 = llenar(I['rem_desc'], amount=money(100 * monto, cur))
                ev = next((x for x in evs if x['uid'] == u2), None)
                ok(R, f"{tg}_monto_{d['id']}_{ym}", ev is not None and norm(ev['desc']) == norm(e2) and ev['rrule'] is None and (ev['dtstart'] or '').startswith(ym),
                   {'visto': ev, 'esperado': e2, 'uid': u2})
            n = len([1 for _k, _m, ap in A if not ap])
            ev = next((x for x in evs if x['uid'] == uid), None)
            ok(R, f"{tg}_cuenta_{d['id']}", ev is not None and re.search(r'COUNT=(\d+)', ev['rrule'] or '') and int(re.search(r'COUNT=(\d+)', ev['rrule']).group(1)) == n,
               {'visto': ev and ev['rrule'], 'esperado_COUNT': n})
    for d in debts:
        if d['balance'] <= 0:
            ok(R, f"{tg}_sin_evento_{d['id']}", f"homecoming-{d['id']}@homecoming.app" not in por_uid, sorted(por_uid))
    pay = por_uid.get('homecoming-payday@homecoming.app')
    ok(R, f'{tg}_dia_de_pago_sin_monto', pay is not None and cur not in pay and not re.search(r'\d', pay), pay)
    ok(R, f'{tg}_eventos', len(evs) == len(vivas) + aparte + 1, [x['uid'] for x in evs])   # uno por deuda, los aparte de 6bs.3 y el del día de pago


async def c_colones(N, R):
    await un_caso(N, R, 'colones', COLONES, 'es', 'light', 390, '₡')


async def c_dolares(N, R):
    await un_caso(N, R, 'dolares', DOLARES, 'en', 'dark', 320, '$')


async def c_centimo(N, R):
    await un_caso(N, R, 'centimo', CENTIMO, 'es', 'dark', 440, '₡')


def control(R):
    """las cuentas propias dan lo que dice el spec (6bh.6): ₡5,072.38 → ₡5,073; ₡67,089.25 → ₡67,090; ₡5,072 → ₡5,072."""
    ok(R, 'control_spec', [money(100 * hacia_arriba(c(x))) for x in (5072.38, 67089.25, 5072)] == ['₡5,073', '₡67,090', '₡5,072'])


async def c_control(N, R):
    control(R)


CASOS = [('control', c_control), ('colones', c_colones), ('dolares', c_dolares), ('centimo', c_centimo)]

if __name__ == '__main__':
    asyncio.run(correr(CASOS, 'ics_monto'))
