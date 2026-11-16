"""Recién salido de la bienvenida (sin día de vencimiento preguntado): ¿qué día pone el .ics a «Todas mis deudas»? Y el día de pago."""
import json, sys
sys.path.insert(0, '/tmp/claude-0/p059/c')
from _base import *
import _comun as C
async def main(b):
    out = {}
    for lang in ['es', 'en']:
        ctx, pg, errs = await pagina(b, None, reloj='2026-11-02T10:00:00-06:00')
        await pg.goto(V.APP); await pg.wait_for_timeout(900)
        await C.bienvenida(pg, ingles=(lang == 'en'))
        S = await pg.evaluate("JSON.parse(JSON.stringify({debts:S.debts,payday:S.payday,lang:S.lang}))")
        ics = await pg.evaluate("remindersICS(false)")
        out[lang] = {'debts': [{k: d.get(k) for k in ('name', 'due', 'onb', 'balance', 'min')} for d in S['debts']], 'payday': S['payday'],
                     'ics': [l for l in ics.split('\r\n') if l.startswith(('SUMMARY', 'DTSTART', 'RRULE', 'DESCRIPTION'))],
                     'hoy': V.norm(await pg.evaluate("document.getElementById('view').innerText"))[:300], 'errores': errs[:3]}
        await ctx.close()
    print(json.dumps(out, ensure_ascii=False, indent=1))
correr(main)
