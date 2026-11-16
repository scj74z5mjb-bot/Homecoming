"""El .ics de «Recordármelos en el calendario» en los bordes del mes y del año: DTSTART, RRULE y COUNT contra un modelo escrito aparte."""
import json, re, sys, datetime as dt, calendar
sys.path.insert(0, '/tmp/claude-0/p059/c')
from _base import *
from _comun import deuda, estado

def dim(y, m): return calendar.monthrange(y, m)[1]
def occ_rule(rule, start, n=26):
    """Expande FREQ=MONTHLY;BYMONTHDAY=..;(BYSETPOS=-1);(COUNT=..) desde DTSTART (fecha)."""
    p = dict(x.split('=') for x in rule.split(';'))
    days = [int(x) for x in p['BYMONTHDAY'].split(',')]
    cnt = int(p.get('COUNT', 10**6)); out = []; y, m = start.year, start.month
    while len(out) < min(n, cnt):
        c = [dt.date(y, m, d) for d in days if d <= dim(y, m)]
        if 'BYSETPOS' in p: c = [c[int(p['BYSETPOS'])]] if c else []
        for d in c:
            if d >= start and len(out) < min(n, cnt): out.append(d)
        m += 1
        if m > 12: m = 1; y += 1
    return out
def esperado(hoy, day, n=26, saltar_este=False):
    y, m = hoy.year, hoy.month; out = []
    first = dt.date(y, m, min(day, dim(y, m)))
    if first < hoy or saltar_este:
        m += 1
        if m > 12: m = 1; y += 1
    while len(out) < n:
        out.append(dt.date(y, m, min(day, dim(y, m)))); m += 1
        if m > 12: m = 1; y += 1
    return out
def parse(ics):
    ev = []; cur = None
    for l in ics.replace('\r\n ', '').split('\r\n'):
        if l == 'BEGIN:VEVENT': cur = {}
        elif l == 'END:VEVENT': ev.append(cur); cur = None
        elif cur is not None and ':' in l:
            k, v = l.split(':', 1)
            if k not in cur: cur[k] = v
    return ev

RELOJES = ['2026-11-02T10:00:00-06:00', '2026-11-30T10:00:00-06:00', '2026-12-31T23:30:00-06:00', '2027-01-01T00:10:00-06:00',
           '2027-01-31T10:00:00-06:00', '2027-02-01T10:00:00-06:00', '2027-02-28T10:00:00-06:00', '2027-03-01T08:00:00-06:00',
           '2028-02-28T10:00:00-06:00', '2028-02-29T10:00:00-06:00', '2028-03-01T10:00:00-06:00']
async def main(b):
    res = []; malos = []
    for tz in ['America/Costa_Rica', 'Europe/Madrid', 'Pacific/Kiritimati']:
        for reloj in RELOJES:
            for pday in [15, 29, 30, 31]:
                debts = [deuda('d%d' % d, 'Deuda %d' % d, 'tarjeta', 100000, 10000, d) for d in (1, 28, 29, 30, 31)]
                est = estado(debts, payday=pday)
                ctx, pg, errs = await pagina(b, est, reloj=reloj, tz=tz)
                hoy_local = dt.date.fromisoformat(await pg.evaluate("localISO()"))
                ics = await pg.evaluate("remindersICS(false)")
                for e in parse(ics):
                    uid = e['UID']; st = dt.date.fromisoformat(e['DTSTART'][:4] + '-' + e['DTSTART'][4:6] + '-' + e['DTSTART'][6:8])
                    got = occ_rule(e['RRULE'], st, 14)
                    day = pday if 'payday' in uid else int(re.search(r'homecoming-d(\d+)@', uid).group(1))
                    exp = esperado(hoy_local, day, 14)
                    if got != exp:
                        malos.append({'tz': tz, 'reloj': reloj, 'hoy_local': str(hoy_local), 'payday': pday, 'uid': uid, 'DTSTART': e['DTSTART'], 'RRULE': e['RRULE'],
                                      'sale': [str(x) for x in got[:4]], 'deberia': [str(x) for x in exp[:4]]})
                res.append((tz, reloj, pday, len(errs)))
                await ctx.close()
    print(json.dumps({'casos': len(res), 'errores_consola': sum(r[3] for r in res), 'malos': malos[:30], 'n_malos': len(malos)}, ensure_ascii=False, indent=1))
correr(main)
