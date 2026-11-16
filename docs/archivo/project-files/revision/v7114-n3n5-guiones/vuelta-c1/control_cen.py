"""Control de antes (no es C1): la cuota de este mes con céntimos pagada exacta (₡33,333.33, sin adelanto). ¿«termina en» y el .ics?"""
import asyncio, os, sys, json
P = '/tmp/claude-0/wn3/pruebas/v7114'
sys.path.insert(0, os.path.join(P, 'p006')); sys.path.insert(0, P)
from _p006 import *  # noqa
import k2a_f1 as K
sys.path.insert(0, '/tmp/claude-0/-home-user/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/c1')
import ics_propio
K.leer_ics = ics_propio.leer_ics
C = 33333.33
def caso(pagado):
    async def f(nueva):
        R = {}
        e = K.base('es')
        for d in e['debts']:
            if d['id'] == 't': d['balance'], d['min'], d['due'] = round(5 * C - pagado + 33334, 2) if False else round(4 * C + (C - pagado), 2), C, 20
        e['payments'] = [p for p in e['payments'] if p['debt'] != 't'] + [pago_mes('n1', 't', '2026-12-05', pagado)]
        ctx, pg, errs = await abrir(nueva, e, '2026-12-06')
        try:
            got = await pg.evaluate("""()=>{const d=S.debts.find(x=>x.id==='t'),mp=monthPayments(),k=cuoEndOf(d,mp),r=mp.find(z=>z.d.id==='t')||{};
                return {ics:remindersICS(), saldo:d.balance, termina:Math.floor(k/12)+'-'+String(k%12+1).padStart(2,'0'), faltan:cuoLeft(d), fila:{amount:r.amount,pagada:!!r.paid}}}""")
            got['cal'] = K.leer_ics(got.pop('ics'), 't')
            R['info'] = got
            R['info_modelo'] = 'dic pagado al banco; quedan ene, feb, mar, abr (4 × 33,333.33): termina en abril'
            R['errores'] = K.ruido(errs)
        finally:
            await ctx.close()
        return R
    return f
CASOS = [('dic_exacto_33333.33', caso(33333.33)), ('dic_lo_que_pide_33334', caso(33334))]
if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'control_cen'))
