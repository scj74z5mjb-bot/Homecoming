"""¿Qué monto dice el aviso del .ics (archivo) de una cuota adelantada a medias? (nota, no C1)"""
import asyncio, os, sys, re
P = '/tmp/claude-0/wn3/pruebas/v7114'
sys.path.insert(0, os.path.join(P, 'p006')); sys.path.insert(0, P)
from _p006 import *  # noqa
import k2a_f1 as K
async def f(nueva):
    e = K.base('es'); e['payments'].append(pago_mes('a1', 't', '2026-11-11', 10000, mes='2026-12'))
    for d in e['debts']:
        if d['id'] == 't': d['balance'] = 90000
    R = {}
    ctx, pg, errs = await abrir(nueva, e, '2026-11-11')
    try:
        for nombre, sub in (('archivo', 'false'), ('suscripcion', 'true')):
            ics = re.sub(r'\r\n[ \t]', '', await pg.evaluate(f"()=>remindersICS({sub})"))
            ev = [x for x in ics.split('BEGIN:VEVENT')[1:] if 'UID:homecoming-t@' in x][0]
            R['info_' + nombre] = [l for l in ev.split('\r\n') if l.startswith(('DTSTART', 'RRULE', 'DESCRIPTION', 'SUMMARY'))][:4]
        R['errores'] = K.ruido(errs)
    finally:
        await ctx.close()
    return R
if __name__ == '__main__':
    asyncio.run(correr_casos([('desc', f)], 'desc_ics'))
