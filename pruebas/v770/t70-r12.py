"""t70-r12 · spec 6q.2 R12 (T12 A): al cambiar el día de pago, L, N y d salen del día nuevo; los gastos no cambian de fecha; cuenta lo del período nuevo.

Gastos de Gustitos el 3, el 10 y el 18 de octubre; hoy el 20. Día de pago 30 → cuentan los tres; 15 → solo el 18; 5 → el 10 y el 18; 20 → ninguno
(hoy es día de pago: L = hoy). Se cambia S.payday (lo que guarda «Día de pago» de Ajustes, ya probado en otras pruebas) y se lee lo gastado, la cajita y las fechas.
Falla con la v7.66 (no hay proSpent). Mutante: m35 (lo gastado desde el 1 del mes, no desde el día de pago).
"""
import datetime
from _v770 import solo_este, est_pro, gasto, leer_con, poner, reloj_de, M

D = datetime.date
H = D(2026, 10, 20)
GS = [gasto(1, '2026-10-03', 1000, 'gus'), gasto(2, '2026-10-10', 2000, 'gus'), gasto(3, '2026-10-18', 4000, 'gus')]
PASOS = [(30, 7000), (15, 4000), (5, 6000), (20, 0), (31, 7000)]


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(390, 844, reloj=reloj_de(H))
    est = est_pro(GS, payday=30)
    await poner(pg, est)
    has = await pg.evaluate("()=>typeof proSpent==='function'")
    R['ok_hay'] = has
    for P, want in PASOS:
        if not has:
            break
        got = await pg.evaluate("(P)=>{S.payday=P;save();const s=proSpent(),b=proBox();return {G:s.G,box:b&&[b.k,b.n,b.d],dates:S.pro.g.map(x=>x.d),pd:S.payday};}", P)
        e = dict(est, payday=P)
        parts = (await leer_con(pg, e, H))['parts']
        m = M.caja(e, H, parts)
        R[f'info_{P}'] = got
        R[f'ok_{P}'] = (got['G'] == want and got['dates'] == [x['d'] for x in GS] and M.gastado(e, H, parts['ess'])[2] == want
                        and got['box'] == (m and [m[0], m[1], m[3]]))
        await pg.evaluate("(st)=>{S=Object.assign(sample(),JSON.parse(st));save();}", __import__('json').dumps(est))
    R['errores'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t70-r12', caso)
