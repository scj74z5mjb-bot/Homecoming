"""Día de pago 1/15/28/29/30/31 en meses cortos, febrero 2027 y 2028 y el cambio de año: paydays(), la cajita de los días de Tu plata,
«hasta el …» de Hoy y la hoja «Por día» contra un modelo escrito aparte. ES y EN; zonas CR, Madrid y Kiritimati."""
import json, re, sys, datetime as dt, calendar
sys.path.insert(0, '/tmp/claude-0/p059/c')
from _base import *
from _comun import estado
def dim(y, m): return calendar.monthrange(y, m)[1]
def mk(y, m, P):
    while m < 1: m += 12; y -= 1
    while m > 12: m -= 12; y += 1
    return dt.date(y, m, min(P, dim(y, m)))
def modelo(hoy, P):
    last = mk(hoy.year, hoy.month, P)
    if last > hoy: last = mk(hoy.year, hoy.month - 1, P)
    nxt = mk(last.year, last.month + 1, P)
    return last, nxt, (nxt - last).days, (nxt - hoy).days
def ordn(n, lang):
    if lang == 'es': return str(n)
    s = 'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')
    return f'{n}{s}'
FECHAS = ['2026-11-29', '2026-11-30', '2026-12-01', '2026-12-31', '2027-01-01', '2027-01-30', '2027-01-31', '2027-02-01', '2027-02-15', '2027-02-16',
          '2027-02-27', '2027-02-28', '2027-03-01', '2027-03-30', '2027-03-31', '2028-02-28', '2028-02-29', '2028-03-01']
async def main(b):
    malos = []; n = 0
    for tz, hora in [('America/Costa_Rica', 'T10:00:00-06:00'), ('America/Costa_Rica', 'T23:30:00-06:00'), ('Europe/Madrid', 'T10:00:00+01:00'), ('Pacific/Kiritimati', 'T10:00:00+14:00')]:
        for lang in (['es', 'en'] if tz == 'America/Costa_Rica' and hora.startswith('T10') else ['es']):
            ctx, pg, errs = await pagina(b, estado([], payday=15, lang=lang, salary=900000, essentials=400000, budget=0), reloj='2026-11-02' + hora, tz=tz)
            for f in FECHAS:
                await pg.clock.set_fixed_time(f + hora)
                for P in [1, 15, 28, 29, 30, 31]:
                    n += 1
                    r = await pg.evaluate("""(P)=>{S.payday=P;save(true);tab='savings';render(true);const pd=paydays();const q=s=>{const e=document.querySelector(s);return e?e.innerText.replace(/\\s+/g,' ').trim():null};
                      const o={hoy:localISO(),last:localISO(pd.last),next:localISO(pd.next),days:pd.days,dtp:daysToPayday(),mnDays:q('#mnDays')};
                      tab='today';render(true);o.until=q('#untilCard');return o}""", P)
                    hoy = dt.date.fromisoformat(r['hoy'])
                    L, N, D, falta = modelo(hoy, P)
                    exp_days = 'días' if lang == 'es' else 'days'
                    falta_txt = (f'1 día' if lang == 'es' else '1 day') if falta == 1 else f'{falta} {exp_days}'
                    hasta = ('hasta el ' if lang == 'es' else 'until the ') + ordn(N.day, lang)
                    prob = []
                    if r['hoy'] != f: prob.append('hoy local distinto de la fecha del reloj (zona)') if tz == 'America/Costa_Rica' else None
                    if (r['last'], r['next'], r['days'], r['dtp']) != (str(L), str(N), D, falta): prob.append('paydays')
                    if r['mnDays'] is not None and (falta_txt not in r['mnDays'] or hasta not in r['mnDays']): prob.append('cajita de los días')
                    if r['until'] is not None and hasta not in r['until']: prob.append('Hoy hasta el')
                    if prob:
                        malos.append({'tz': tz, 'hora': hora, 'lang': lang, 'fecha': f, 'payday': P, 'prob': prob, 'app': r,
                                      'modelo': {'last': str(L), 'next': str(N), 'days': D, 'faltan': falta}})
            n_err = len(errs); await ctx.close()
    print(json.dumps({'casos': n, 'n_malos': len(malos), 'malos': malos[:25]}, ensure_ascii=False, indent=1))
correr(main)
