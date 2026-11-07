"""v7112/logros_umbral.py · punto 8 del pedido de App (7 nov; Revisión del inventario K063, sección 1b: «lo que el mismo inventario ya
dice que no listó: … umbrales de logros»): cuándo se gana cada logro, justo antes y justo en el borde. La racha «Al día» (ontime1–12) va
aparte, en racha_al_dia.py. achtest (roja, de otro carril) mira los textos de los logros; esta prueba mira solo si el sticker está ganado.

Lo que dice el spec (6h, salvo donde se dice):
  · Para arrancar: plan armado, gastos básicos, primer pago.
  · Tu colchón: primer ahorro; 1, 2 y 3 meses de gastos básicos cubiertos. 6q.9 b (P8 A): «un escalón de N meses está cumplido si
    S.fund.balance ≥ N × lo básico − 0,005. Así, con ₡30,321.12 de ahorro y ₡10,107.04 de lo básico, el sticker se gana».
  · Plata extra: 1 y 5 pagos extra. 6aa.3: «Un pago repartido cuenta como un pago extra para los logros y no gana “Dos pagos el mismo
    día” (s_double) por sí solo».
  · Horas a casa: 8, 40, 173, 346, 519, 1038, 2076. §9 y «Horas que cuadran» (l. 160): las horas en casa sin redondear hacia arriba
    («nunca se muestra un logro antes de ganarlo»): piso(capital pagado ÷ (salario ÷ horas al mes)). 6bh.3 b: el redondeo va con el capital.
  · Deudas saldadas: una en cero; todas en cero.
  · Sorpresas: pagar antes del día 5, dos pagos el mismo día, un pago en diciembre.
  · Lo que no dice el spec, y por eso no se prueba: si «pagar antes del día 5» cuenta un pago extra, y si «una en cero» pide un pago
    anotado a esa deuda (aquí cada deuda en cero tiene su pago, y ningún pago extra cae antes del día 5).
Lo que se ve: el álbum (Progreso › «Tu álbum»): la cajita de un logro ganado tiene el sticker (`.ach-slot.on`). Cada caso arranca con
S.earned vacío (lo ganado no se pierde, §6h: si no, un logro de una corrida anterior quedaría pegado).
Lo esperado: escrito a mano desde las reglas de arriba, con cuentas en céntimos y la hora exacta (₡865,000 ÷ 173 = ₡5,000).

Casos (SOLO=id,id), reloj 28 oct 2026, 390 px, ES salvo donde se dice:
  arranque0     sin deudas, sin lo básico, sin pagos: plan, ess y pay1 sin ganar
  arranque1     plan armado, lo básico ₡400,000 y un pago: los tres ganados
  colchon_a     ahorro ₡10,107.03 con lo básico ₡10,107.04: fund0 sí, fund1 no
  colchon_b     ahorro ₡30,321.11: fund0, fund1 y fund2 sí; fund3 no
  colchon_c     ahorro ₡30,321.12 (el ejemplo de 6q.9 b): los cuatro (3 × 10,107.04 en coma flotante da 30,321.120000000003)
  colchon0      ahorro ₡0: ninguno de Tu colchón
  extra4        4 pagos extra (y un pago del mes): extra1 sí, extra5 no
  extra5        5 pagos extra: los dos
  extra5_grp    5 partes de pago extra, dos del mismo pago repartido (grp) el mismo día: cuentan 4 → extra5 no; y s_double no
  horas_a       ₡39,999.99 de capital (7.99… h): ningún logro de horas
  horas_b       ₡40,000 justos (8 h): h8 sí, h40 no
  horas_c       ₡199,999 + ₡665,000 + una última cuota de ₡1 con red ₡0.01 (6bh.3 b): ₡865,000 de capital con el redondeo → 173 h
                (h8, h40 y h173); sin el redondeo serían ₡864,999.99 → 172 h
  horas_d       ₡10,380,000 (2,076 h): los siete; EN, noche, 320
  saldada1      dos deudas, una en cero con su pago: debt1 sí, debtall no
  saldadas      las dos en cero con pagos: debt1 y debtall
  sorpresa_si   pago del mes el día 4, dos pagos el mismo día y uno en diciembre de 2025: s_early, s_double y s_dec
  sorpresa_no   pagos del mes los días 5, 6 y 7 de octubre, ninguno en diciembre, ninguno el mismo día: ninguna sorpresa

Prueba de que puede fallar (copias de app/index.html con UN cambio, APP=copia; 7 nov 2026, v7.112 5bbf58c0, Chromium 1243):
  | mutante (en ACH, fundStep, extraCount, hoursFloor, principalPaid)                  | falla                              |
  | s_early `<5` → `<=5`                                                               | sorpresa_no                        |
  | extra5 `>=5` → `>=4`                                                               | extra4, extra5_grp                 |
  | extraCount sin juntar las partes de un grp (`return L.length;`)                    | extra5_grp                         |
  | fundStep sin el margen (`>=n*S.essentials`)                                        | colchon_c                          |
  | fundStep con margen de ₡0.02                                                       | colchon_a, colchon_b               |
  | horas `hoursFloor()>=m` → `>m`                                                     | horas_b, horas_c, horas_d          |
  | hoursFloor con Math.round                                                          | horas_a                            |
  | principalPaid con principalOf (sin el redondeo red)                                | horas_c                            |
  | debtall con `some` en vez de `every`                                               | saldada1                           |
  | s_double sin la regla del grp                                                      | extra5_grp                         |
  | s_dec `'12'` → `'11'`                                                              | sorpresa_si                        |
  | pay1 `>=1` → `>=2`                                                                 | arranque1                          |
  | fund0 `>0` → `>=0`                                                                 | colchon0                           |
  | debt1 `d.balance<=0` → `d.balance<0`                                               | saldada1, saldadas                 |
Con la v7.112 sin cambio pasa. Los umbrales de «Al día» (ontime) están en racha_al_dia.py.

Uso (desde pruebas/):  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python v7112/logros_umbral.py          APP=/ruta/copia/index.html python v7112/logros_umbral.py          SOLO=colchon_c
"""
import asyncio, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _k063cifras import (deuda, estado, ok, hoja, correr)  # noqa: E402

D2 = [deuda('v1', 'Visa', 400000, 20000, 10, apr=30), deuda('p1', 'Préstamo', 15000000, 60000, 20, type='loan', apr=18)]
HORAS = ['h8', 'h40', 'h173', 'h346', 'h519', 'h1038', 'h2076']
FONDO = ['fund0', 'fund1', 'fund2', 'fund3']

ALBUM_JS = """()=>Object.fromEntries([...document.querySelectorAll('#sheet .ach-row .ach-slot[data-id]')].map(b=>[b.dataset.id,b.classList.contains('on')]))"""


def pago(id, debt, date, total, interest=0, ins=0, **k):
    p = {'id': id, 'debt': debt, 'date': date, 'total': total, 'interest': interest, 'ins': ins}
    p.update(k); return p


async def album(N, R, tg, e, W=390):
    e = dict(e); e['earned'] = []
    pg = await N.abrir(e, W, caso=tg)
    await hoja(pg, 'shAlbum()')
    A = await pg.evaluate(ALBUM_JS)
    R[f'info_{tg}_album'] = A
    ok(R, f'{tg}_album_26', len(A) == 26, len(A))
    return A


def mira(R, tg, A, si=(), no=()):
    for k in si:
        ok(R, f'{tg}_{k}_ganado', A.get(k) is True, A.get(k))
    for k in no:
        ok(R, f'{tg}_{k}_sin_ganar', A.get(k) is False, A.get(k))


def est(debts=D2, payments=(), essentials=400000, fund=0, salary=865000, lang='es', tema='light', **k):
    e = estado(debts, 200000, lang, tema, salary=salary, essentials=essentials)
    e['payments'] = [dict(p) for p in payments]; e['fund'] = {'balance': fund, 'monthly': 0}
    e.update(k); return e


# ---------------------------------------------------------------- Para arrancar
async def c_arranque0(N, R):
    A = await album(N, R, 'arranque0', est(debts=[], essentials=0, planDone=False))
    mira(R, 'arranque0', A, no=['plan', 'ess', 'pay1'])


async def c_arranque1(N, R):
    A = await album(N, R, 'arranque1', est(payments=[pago('a1', 'v1', '2026-10-12', 20000)]))
    mira(R, 'arranque1', A, si=['plan', 'ess', 'pay1'])


# ---------------------------------------------------------------- Tu colchón (6q.9 b)
async def c_colchon_a(N, R):
    A = await album(N, R, 'colchon_a', est(essentials=10107.04, fund=10107.03))
    mira(R, 'colchon_a', A, si=['fund0'], no=['fund1', 'fund2', 'fund3'])


async def c_colchon_b(N, R):
    A = await album(N, R, 'colchon_b', est(essentials=10107.04, fund=30321.11))
    mira(R, 'colchon_b', A, si=['fund0', 'fund1', 'fund2'], no=['fund3'])


async def c_colchon_c(N, R):
    A = await album(N, R, 'colchon_c', est(essentials=10107.04, fund=30321.12))
    mira(R, 'colchon_c', A, si=FONDO)


async def c_colchon0(N, R):
    A = await album(N, R, 'colchon0', est(essentials=10107.04, fund=0))
    mira(R, 'colchon0', A, no=FONDO)


# ---------------------------------------------------------------- Plata extra (6aa.3)
def extras(n, grp_dos=False):
    L = [pago('m0', 'v1', '2026-10-10', 20000)]
    for k in range(n):
        p = pago(f'e{k}', 'p1' if k % 2 else 'v1', f'2026-{(k % 3) + 7:02d}-{12 + k:02d}', 10000, extra=True)
        L.append(p)
    if grp_dos:
        L[-1]['grp'] = 'g1'; L[-2]['grp'] = 'g1'; L[-1]['date'] = L[-2]['date']
    return L


async def c_extra4(N, R):
    A = await album(N, R, 'extra4', est(payments=extras(4)))
    mira(R, 'extra4', A, si=['extra1'], no=['extra5'])


async def c_extra5(N, R):
    A = await album(N, R, 'extra5', est(payments=extras(5)))
    mira(R, 'extra5', A, si=['extra1', 'extra5'])


async def c_extra5_grp(N, R):
    A = await album(N, R, 'extra5_grp', est(payments=extras(5, grp_dos=True)))
    mira(R, 'extra5_grp', A, si=['extra1'], no=['extra5', 's_double'])


# ---------------------------------------------------------------- Horas a casa (hora = ₡865,000 ÷ 173 = ₡5,000)
async def c_horas_a(N, R):
    A = await album(N, R, 'horas_a', est(payments=[pago('a1', 'p1', '2026-10-12', 39999.99)]))
    mira(R, 'horas_a', A, no=HORAS)


async def c_horas_b(N, R):
    A = await album(N, R, 'horas_b', est(payments=[pago('a1', 'p1', '2026-10-12', 40000)]))
    mira(R, 'horas_b', A, si=['h8'], no=HORAS[1:])


async def c_horas_c(N, R):
    # 199,999 + 665,000 + la última cuota (total ₡1, de ella ₡0.01 de redondeo): ₡865,000 de capital con el redondeo (6bh.3 b)
    P = [pago('a1', 'p1', '2026-09-12', 199999), pago('a2', 'p1', '2026-10-12', 665000), pago('a3', 'q1', '2026-10-20', 1, red=0.01)]
    D = D2 + [deuda('q1', 'Refri a cuotas', 0, 5000, 20, type='cuotas')]
    A = await album(N, R, 'horas_c', est(debts=D, payments=P))
    mira(R, 'horas_c', A, si=['h8', 'h40', 'h173'], no=HORAS[3:])


async def c_horas_d(N, R):
    A = await album(N, R, 'horas_d', est(payments=[pago('a1', 'p1', '2026-10-12', 10380000)], lang='en', tema='dark'), W=320)
    mira(R, 'horas_d', A, si=HORAS)


# ---------------------------------------------------------------- Deudas saldadas
async def c_saldada1(N, R):
    D = [deuda('v1', 'Visa', 0, 20000, 10, apr=30), deuda('p1', 'Préstamo', 1500000, 60000, 20, type='loan', apr=18)]
    A = await album(N, R, 'saldada1', est(debts=D, payments=[pago('a1', 'v1', '2026-10-12', 20000)]))
    mira(R, 'saldada1', A, si=['debt1'], no=['debtall'])


async def c_saldadas(N, R):
    D = [deuda('v1', 'Visa', 0, 20000, 10, apr=30), deuda('p1', 'Préstamo', 0, 60000, 20, type='loan', apr=18)]
    A = await album(N, R, 'saldadas', est(debts=D, payments=[pago('a1', 'v1', '2026-10-12', 20000), pago('a2', 'p1', '2026-10-21', 60000)]))
    mira(R, 'saldadas', A, si=['debt1', 'debtall'])


# ---------------------------------------------------------------- Sorpresas
async def c_sorpresa_si(N, R):
    P = [pago('a1', 'v1', '2026-10-04', 20000), pago('a2', 'p1', '2026-09-20', 60000), pago('a3', 'v1', '2026-09-20', 20000),
         pago('a4', 'p1', '2025-12-15', 60000)]
    A = await album(N, R, 'sorpresa_si', est(payments=P))
    mira(R, 'sorpresa_si', A, si=['s_early', 's_double', 's_dec'])


async def c_sorpresa_no(N, R):
    P = [pago('a1', 'v1', '2026-10-05', 20000), pago('a2', 'p1', '2026-10-06', 60000), pago('a3', 'v1', '2026-09-07', 20000)]
    A = await album(N, R, 'sorpresa_no', est(payments=P))
    mira(R, 'sorpresa_no', A, no=['s_early', 's_double', 's_dec'])


CASOS = [('arranque0', c_arranque0), ('arranque1', c_arranque1), ('colchon_a', c_colchon_a), ('colchon_b', c_colchon_b),
         ('colchon_c', c_colchon_c), ('colchon0', c_colchon0), ('extra4', c_extra4), ('extra5', c_extra5), ('extra5_grp', c_extra5_grp),
         ('horas_a', c_horas_a), ('horas_b', c_horas_b), ('horas_c', c_horas_c), ('horas_d', c_horas_d), ('saldada1', c_saldada1),
         ('saldadas', c_saldadas), ('sorpresa_si', c_sorpresa_si), ('sorpresa_no', c_sorpresa_no)]

if __name__ == '__main__':
    asyncio.run(correr(CASOS, 'logros_umbral'))
