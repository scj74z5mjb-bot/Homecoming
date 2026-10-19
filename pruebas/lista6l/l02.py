"""l02 · arreglo 2 (spec 6l S), los bordes que nombra el plan: en inglés («30th», no «31st») y en febrero (28).
(a) 2 de noviembre de 2026 en inglés: las filas de Deudas dicen «due on the 30th» y la hoja «Day the payment is due 30th»; nada dice «31st».
(b) 2 de febrero de 2027 en español (28 días): una deuda del 31 y otra del 30 dicen 28 en las filas, la hoja y Hoy; nada dice 29, 30 ni 31 como día."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *

DEUDAS = [deuda('t31', 'Red Card', 'card', 400000, 20000, 31, apr=30),
          deuda('p31', 'Blue Loan', 'loan', 1200000, 60000, 31, apr=18),
          deuda('c31', 'Phone', 'cuotas', 240000, 40000, 31)]
MES31_EN = '(?:January|March|May|July|August|October|December)'


async def leer_todo(pg, ids):
    L = {}
    await ir(pg, 'today'); L['hoy'] = await txt(pg, '#view')
    if await pg.locator('#view [data-action=month]').count():
        await pg.click('#view [data-action=month]'); await esperar(pg, 500); L['pagos_del_mes'] = await hoja(pg); await cerrar_hoja(pg)
    await ir(pg, 'debts'); L['deudas'] = await txt(pg, '#view')
    for i in ids:
        await abrir_deuda(pg, i); L['hoja_' + i] = await hoja(pg); await cerrar_hoja(pg)
    await ir(pg, 'savings'); L['tu_plata'] = await txt(pg, '#view')
    return L


async def caso(nueva):
    R = {}
    # (a) inglés, noviembre
    ctx, pg, errs = await nueva(reloj='2026-11-02T10:00:00-06:00', reducir=True, locale='en-US')
    await inyectar(pg, estado(DEUDAS, payday=31, budget=150000, lang='en'))
    L = await leer_todo(pg, [d['id'] for d in DEUDAS])
    malo = re.compile(r'(?<![\d.,])31(?:st)?(?!\d|[.,]\d)')
    fecha = re.compile(MES31_EN + r' $')     # «October 31» es una fecha de verdad (octubre tiene 31): no cuenta
    def m31(v):
        return [v[max(0, m.start() - 30):m.end() + 8] for m in malo.finditer(v) if not fecha.search(v[max(0, m.start() - 12):m.start()])]
    R['en_dicen_31'] = {k: m31(v) for k, v in L.items() if m31(v)}
    R['ok_en_nada_dice_31st'] = not R['en_dicen_31']
    filas = dict(await filas_deudas(pg)); R['en_filas'] = filas
    R['ok_en_filas_30th'] = all('due on the 30th' in filas.get(d['name'], '') for d in DEUDAS)   # v7.64 · las filas están en la lista (6m.4 d)
    tarjetas = dict((n, s) for n, s, _, _ in await tarjetas_deudas(pg)); R['en_tarjetas'] = tarjetas   # v7.64 · 6m.4 c: el carrusel
    R['ok_en_tarjetas_30th'] = sorted(tarjetas) == ['Blue Loan', 'Red Card'] and all(s == 'due on the 30th' for s in tarjetas.values())
    R['ok_en_hojas_30th'] = all(re.search(r'Day the payment is due\s*30th', L['hoja_' + d['id']]) for d in DEUDAS)
    R['errores_a'] = errs; await ctx.close()
    # (b) febrero de 2027 (28 días), español: una del 31 y una del 30
    D2 = [deuda('t31', 'Tarjeta Roja', 'card', 400000, 20000, 31, apr=30), deuda('p30', 'Préstamo Azul', 'loan', 1200000, 60000, 30, apr=18)]
    ctx, pg, errs = await nueva(reloj='2027-02-02T10:00:00-06:00', reducir=True)
    await inyectar(pg, estado(D2, payday=15, budget=100000))
    L = await leer_todo(pg, ['t31', 'p30'])
    dia = re.compile(r'(?:toca pagar el|Toca pagar el|Día que toca pagar)\s*(\d+)')
    R['feb_dias'] = {k: dia.findall(v) for k, v in L.items() if dia.search(v)}
    R['ok_feb_todos_28'] = bool(R['feb_dias']) and all(x == '28' for v in R['feb_dias'].values() for x in v)
    R['ok_feb_filas_28'] = all(re.search(r'toca pagar el 28\b', s) for n, s in await filas_deudas(pg))   # v7.64 · las filas están en la lista (6m.4 d)
    tj = await tarjetas_deudas(pg); R['feb_tarjetas'] = tj   # v7.64 · 6m.4 c: el carrusel
    R['ok_feb_tarjetas_28'] = len(tj) == 2 and all(s == 'toca pagar el 28' for _, s, _, _ in tj)
    R['errores_b'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    correr('l02', caso)
