"""t70-r12 · spec 6q.2 R12 (T12 A): al cambiar el día de pago, L, N y d salen del día nuevo; los gastos no cambian de fecha; cuenta lo del período nuevo.

Al día con 6u (v7.80): el período es el de B4 (como R4) y lo que se lee es bgState().G (B5 a B7) y «Por día» (dayAmount() con free − G entre los días del período
nuevo, B7), en vez de proSpent() y la cajita «Por semana», que salió (6u.3).

Gastos de «Otros» el 3, el 10 y el 18 de octubre (cuentan enteros, B7); hoy el 20. Día de pago 30 → cuentan los tres; 15 → solo el 18; 5 → el 10 y el 18; 20 → ninguno
(hoy es día de pago: L = hoy). Se cambia S.payday (lo que guarda «Día de pago» de Ajustes, ya probado en otras pruebas) y se lee G, «Por día» y las fechas.
Con día de pago 10 y 18 el gasto del mismo día cuenta (B4: L ≤ d): G = 6000 y 4000.
Falla con la v7.70.4 (no hay bgState). Mutantes: m35 (lo gastado desde el 1 del mes, no desde el día de pago), b04b (el período empieza el día después).
"""
import datetime
from _v770 import solo_este, est_pro, gasto, leer_con, poner, reloj_de, M

D = datetime.date
H = D(2026, 10, 20)
GS = [gasto(1, '2026-10-03', 1000, 'otros'), gasto(2, '2026-10-10', 2000, 'otros'), gasto(3, '2026-10-18', 4000, 'otros')]
# 10 y 18: el gasto que cae justo en el día de pago (L) cuenta, L ≤ d (B4); un mutante que empiece el día después los agarra
PASOS = [(30, 7000), (15, 4000), (5, 6000), (20, 0), (31, 7000), (10, 6000), (18, 4000)]


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(390, 844, reloj=reloj_de(H))
    est = est_pro(GS, payday=30, grp='auto')
    await poner(pg, est)
    has = await pg.evaluate("()=>typeof bgState==='function'&&typeof dayAmount==='function'")
    R['ok_hay'] = has
    for P, want in PASOS:
        if not has:
            break
        got = await pg.evaluate("(P)=>{S.payday=P;save();const b=bgState();return {G:b.G,ok:b.ok,day:dayAmount(),dates:S.pro.g.map(x=>x.d),pd:S.payday};}", P)
        e = dict(est, payday=P)
        parts = (await leer_con(pg, e, H))['parts']
        m = M.bg(e, H, parts)
        pd = M.por_dia(parts, m['G'], H, P)
        R[f'info_{P}'] = dict(got, modelo_por_dia=pd)
        R[f'ok_{P}'] = (got['ok'] is True and got['G'] == want and got['dates'] == [x['d'] for x in GS] and m['G'] == want and got['day'] == pd)
        await pg.evaluate("(st)=>{S=Object.assign(sample(),JSON.parse(st));save();}", __import__('json').dumps(est))
    # «Por día» baja con el período: con día de pago 30 son 30 días (L = 30 set, el siguiente 30 oct); con 15, 31 (15 oct a 15 nov); el cambio de G y de d se ve en el número
    R['ok_control_por_dia_cambia'] = len({R[f'info_{P}']['day'] for P, _ in PASOS if has}) > 1
    R['errores'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t70-r12', caso)
