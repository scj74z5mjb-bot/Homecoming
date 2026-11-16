"""Pareja o viaje en otra zona: el otro teléfono (Kiritimati, UTC+14, o Madrid) anota «Ya pagué» cuando en Costa Rica todavía es el 30 nov.
El pago llega con fecha 1 dic. ¿Qué ve el teléfono de Costa Rica? (el saldo ya bajó)."""
import json, sys
sys.path.insert(0, '/tmp/claude-0/p059/c')
from _base import *
from _comun import deuda, estado, pago
async def leer(pg):
    o = {}
    await V.ir(pg, 'today'); o['hoy'] = V.norm(await pg.evaluate("document.getElementById('view').innerText"))[:420]
    o['monthParts'] = await pg.evaluate("(()=>{const p=monthParts();return {debt:p.debt,paid:p.paid,pm:p.pm}})()")
    o['filas'] = await pg.evaluate("monthPayments().map(x=>({n:x.d.name,amount:x.amount,paid:!!x.paid,paidTotal:x.paidTotal}))")
    return o
async def main(b):
    out = {}
    # 1) lo que llega del otro teléfono (Kiritimati): el pago de noviembre con fecha local de allá, 1 dic
    S = estado([deuda('d1', 'Tarjeta', 'tarjeta', 90000, 10000, 30)], payments=[pago('p1', 'd1', '2026-12-01', 10000, 0)], budget=10000, payday=30)
    errs = []
    # control: el mismo pago con fecha 30 nov
    Sc = estado([deuda('d1', 'Tarjeta', 'tarjeta', 90000, 10000, 30)], payments=[pago('p1', 'd1', '2026-11-30', 10000, 0)], budget=10000, payday=30)
    ctx, pg, e0 = await pagina(b, Sc, reloj='2026-11-30T18:00:00-06:00', tz='America/Costa_Rica')
    out['control_30nov'] = await leer(pg); await ctx.close()
    # 2) el mismo estado en el teléfono de Costa Rica, el 30 nov a las 18:00
    ctx, pg, errs2 = await pagina(b, S, reloj='2026-11-30T18:00:00-06:00', tz='America/Costa_Rica')
    out['cr_localISO'] = await pg.evaluate("localISO()")
    out['costa_rica'] = await leer(pg)
    out['errores'] = errs + errs2
    await ctx.close()
    print(json.dumps(out, ensure_ascii=False, indent=1))
correr(main)
