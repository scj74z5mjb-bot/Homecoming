"""Sonda del borrador N3-N5 (no es del repo): qué dicen hoy «faltan», «termina en», Tu lista, líneas de plan y el .ics."""
import asyncio, os, sys, json, re
P = '/tmp/claude-0/w7114c1/pruebas/v7114'
sys.path.insert(0, os.path.join(P, 'p006')); sys.path.insert(0, P)
import k2a_f1 as K
from _p006 import *  # noqa

async def ver(nueva, pg):
    L = await K.leer(nueva, pg, 'es')
    R = K.resumen(L)
    R['plan'] = L['plan']
    R['fila_texto'] = L['fila_texto']
    R['hoy_cuoCard'] = await pg.evaluate("()=>{const c=cuoEnding().map(d=>d.name);return c}")
    ics = re.sub(r'\r\n[ \t]', '', await pg.evaluate("()=>remindersICS()"))
    ev = [x for x in ics.split('BEGIN:VEVENT')[1:] if 'UID:homecoming-t@' in x]
    R['ics_t'] = [[l for l in e.split('\r\n') if l.startswith(('DTSTART', 'RRULE', 'DESCRIPTION'))][:3] for e in ev]
    R['fila_mes'] = await pg.evaluate("()=>{const d=S.debts.find(x=>x.id==='t'),mp=monthPayments(),x=mp.find(r=>r.d.id==='t')||{};return {amount:x.amount,paid:!!x.paid,done:monthDone(d,mp)}}")
    return R

def caso(e, dias):
    async def f(nueva):
        R = {}
        ctx, pg, errs = await abrir(nueva, e, dias[0])
        try:
            R['info_' + dias[0]] = await ver(nueva, pg)
            for d in dias[1:]:
                await mover(pg, d); R['info_' + d] = await ver(nueva, pg)
            R['errores'] = K.ruido(errs)
        finally:
            await ctx.close()
        return R
    return f

def tele(e, bal, c=None, due=None):
    for d in e['debts']:
        if d['id'] == 't':
            d['balance'] = bal
            if c: d['min'] = c
            if due: d['due'] = due
    return e

C = 33333.33
# N3 con adelanto: debía 95,000, adelanta 15,000 de diciembre
e1 = tele(K.base('es'), 80000); e1['payments'].append(pago_mes('a1', 't', '2026-11-11', 15000, mes='2026-12'))
# N3 sin adelanto: noviembre sin pagar, debía 95,000 (nov..feb 20,000 y mar 15,000), paga 15,000 de noviembre el 3 (día 5 no ha pasado... hoy 11: pasado)
e2 = tele(K.base('es', nov_pagada=False), 80000, due=20); e2['payments'].append(pago_mes('n1', 't', '2026-11-03', 15000))
# N4: control_cen
e3 = tele(K.base('es'), round(4 * C, 2), C, 20); e3['payments'] = [p for p in e3['payments'] if p['debt'] != 't'] + [pago_mes('n1', 't', '2026-12-05', 33333.33)]
# N4 una sola compra (sin Refri ni... ) para ver «Terminás»
e4 = tele(K.base('es', una=True), round(4 * C, 2), C, 20); e4['payments'] = [p for p in e4['payments'] if p['debt'] != 't'] + [pago_mes('n1', 't', '2026-12-05', 33333.33)]
# N5: adelanto a medias 10,000 con saldo múltiplo
e5 = tele(K.base('es'), 90000); e5['payments'].append(pago_mes('a1', 't', '2026-11-11', 10000, mes='2026-12'))
CASOS = [('n3_adelanto', caso(e1, ['2026-11-11', '2026-12-01'])), ('n3_sin_adelanto', caso(e2, ['2026-11-11'])),
         ('n4_exacto', caso(e3, ['2026-12-06'])), ('n4_una', caso(e4, ['2026-12-06'])), ('n5_medias', caso(e5, ['2026-11-11', '2026-12-01']))]
if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'sonda_n3n5'))
