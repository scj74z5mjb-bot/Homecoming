"""Gastos del año en el cambio de año (spec 6t.2 y 6t.2 b, con sus ejemplos): fila de la lista, yearlyMonthly() y la frase de la hoja, en ES y EN."""
import json, sys
sys.path.insert(0, '/tmp/claude-0/p059/c')
from _base import *
from _comun import estado
CASOS = [  # (gasto, fecha, esperado: pagado ✓?, resta al mes)
 ({'id': 'r', 'name': 'Regalos', 'amount': 120000, 'month': 12, 'paid': '2026-10-28'}, '2026-11-30', True, 0),
 ({'id': 'r', 'name': 'Regalos', 'amount': 120000, 'month': 12, 'paid': '2026-10-28'}, '2026-12-31', True, 0),
 ({'id': 'r', 'name': 'Regalos', 'amount': 120000, 'month': 12, 'paid': '2026-10-28'}, '2027-01-01', True, 10000),
 ({'id': 'r', 'name': 'Regalos', 'amount': 120000, 'month': 12, 'paid': '2026-10-28'}, '2027-02-28', True, 10000),
 ({'id': 'r', 'name': 'Regalos', 'amount': 120000, 'month': 12, 'paid': '2026-10-28'}, '2027-03-01', False, 10000),
 ({'id': 'v', 'name': 'Riteve', 'amount': 14500, 'month': 9, 'paid': '2026-10-28'}, '2026-11-30', True, 1208),
 ({'id': 'v', 'name': 'Riteve', 'amount': 14500, 'month': 9, 'paid': '2026-10-28'}, '2026-12-01', False, 1208),
 ({'id': 'v', 'name': 'Riteve', 'amount': 14500, 'month': 9, 'paid': '2026-10-28', 'next': 1}, '2027-09-30', True, 0),
 ({'id': 'v', 'name': 'Riteve', 'amount': 14500, 'month': 9, 'paid': '2026-10-28', 'next': 1}, '2027-11-30', True, 1208),
 ({'id': 'v', 'name': 'Riteve', 'amount': 14500, 'month': 9, 'paid': '2026-10-28', 'next': 1}, '2027-12-01', False, 1208),
 ({'id': 'r', 'name': 'Regalos', 'amount': 120000, 'month': 12, 'paid': '2027-01-01'}, '2027-01-01', True, 10000),
 ({'id': 'e', 'name': 'Escuela', 'amount': 60000, 'month': 1, 'paid': '2026-12-20'}, '2026-12-31', True, 0),
 ({'id': 'e', 'name': 'Escuela', 'amount': 60000, 'month': 1, 'paid': '2026-12-20'}, '2027-01-31', True, 0),
 ({'id': 'e', 'name': 'Escuela', 'amount': 60000, 'month': 1, 'paid': '2026-12-20'}, '2027-02-01', True, 5000),
 ({'id': 'e', 'name': 'Escuela', 'amount': 60000, 'month': 1, 'paid': '2026-12-20'}, '2027-04-01', False, 5000),
]
async def main(b):
    out = []
    for lang in ['es', 'en']:
        ctx, pg, errs = await pagina(b, estado([], lang=lang), reloj='2026-11-02T10:00:00-06:00')
        for y, f, pag, resta in CASOS:
            await pg.clock.set_fixed_time(f + 'T10:00:00-06:00')
            r = await pg.evaluate("""(y)=>{S.yearly=[y];save(true);render(true);const ym=yearlyMonthly();shYearlyView(y.id);
              const s=document.getElementById('sheet').innerText.replace(/\\s+/g,' ');closeSheet(true);shYrList();const row=document.querySelector('.yr-rows').innerText.replace(/\\s+/g,' ');closeSheet(true);
              return {ym,done:yrDone(y),hoja:s.slice(0,330),fila:row}}""", y)
            ok = (r['done'] == pag and r['ym'] == resta)
            out.append({'ok': ok, 'lang': lang, 'gasto': y['name'] + ' ' + y['paid'] + (' next' if y.get('next') else ''), 'hoy': f,
                        'esperado': [pag, resta], 'app': [r['done'], r['ym']], 'fila': r['fila'], 'hoja': r['hoja']})
        await ctx.close()
    print(json.dumps(out, ensure_ascii=False, indent=1))
correr(main)
