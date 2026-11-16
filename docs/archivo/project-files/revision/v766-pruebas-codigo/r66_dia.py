# Prueba del revisor · v7.66 «Tu mes» (e7b0af2) · 6o.1 «Por día»: la cuenta, la cajita, su hoja y las igualdades, contra un modelo escrito aquí desde el spec.
# Uso: V766=/ruta/e7b0af2/app/index.html CHROME=… python3 r66_dia.py [ESTADOS [SEMILLA]]     Solo lee la app.
# Modelo propio (no el de la app): el período sale de las fechas en Python (del último día de pago, incluido, al siguiente; un día que el mes no tiene pasa
# al último del mes); lo que te queda = round(salario) − round(lo básico) − (round(pago al mes) con deudas con saldo, o lo pagado desde el último día de pago)
# − round(ahorro al mes) − Σ round(gasto del año ÷ 12). Por día = piso(piso(queda ÷ días) ÷ st) × st, st = 100 en colones y 1 en dólares.
# La cajita sale solo con lo básico y Por día > 0. La hoja: queda, «Entre {días} días», piso(queda ÷ días) «por día», «unos {Por día}».
import os, sys, json, math, random, datetime as dt
from playwright.sync_api import sync_playwright
V766 = os.environ['V766']; N = int(sys.argv[1]) if len(sys.argv) > 1 else 300; random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 766)
R = lambda x: math.floor(x + 0.5)
def dim(y, m): return (dt.date(y + (m == 12), m % 12 + 1, 1) - dt.timedelta(days=1)).day
def mk(y, m, P):   # m 1..12, con vuelta de año
    while m < 1: m += 12; y -= 1
    while m > 12: m -= 12; y += 1
    return dt.date(y, m, min(P, dim(y, m)))
def periodo(hoy, P):
    last = mk(hoy.year, hoy.month, P)
    if last > hoy: last = mk(hoy.year, hoy.month - 1, P)
    nxt = mk(last.year, last.month + 1, P)
    return last, nxt, (nxt - last).days
FECHAS = ['2026-10-20', '2026-10-31', '2026-11-30', '2026-12-31', '2027-01-01', '2027-01-31', '2027-02-28', '2028-02-29', '2028-02-28', '2026-02-27',
          '2027-03-01', '2026-10-15', '2026-10-14', '2026-12-15', '2027-02-01', '2028-03-31', '2026-09-30', '2026-10-01']
def caso_azar(i):
    cur = '₡' if random.random() < .8 else '$'; k = 1 if cur == '₡' else .01
    sal = random.choice([650000, 452317.48, 302999.5, 344999.5, 1000000, 389000.75, 2500000, 180000]) * k
    if random.random() < .3: sal = round(random.uniform(100000, 3000000) * k, 2)
    ess = random.choice([0, 300000, 250000.5, 410000, 123456.78, 600000]) * k
    live = random.random() < .7
    debts = [{'id': 'd0', 'name': 'Tarjeta', 'type': 'card', 'balance': (random.choice([500000, 80000, 1200000]) * k) if live else 0, 'apr': 30, 'min': 15000 * k, 'due': random.randint(1, 28), 'ins': 0}]
    budget = random.choice([0, 25000, 60000, 99999.5, 150000]) * k
    yearly = [{'id': 'y0', 'name': 'Marchamo', 'amount': random.choice([180000, 95000.5, 300000]) * k, 'month': random.randint(1, 12), **({'once': True, 'paid': random.random() < .5} if random.random() < .3 else {})}] if random.random() < .5 else []
    fondo = random.choice([0, 0, 20000, 45000.5, 100000]) * k
    hoy = random.choice(FECHAS) if random.random() < .7 else (dt.date(2026, 1, 1) + dt.timedelta(days=random.randint(0, 900))).isoformat()
    P = random.choice([1, 15, 28, 29, 30, 31, random.randint(1, 31)])
    pagos = []
    if not live:
        h = dt.date.fromisoformat(hoy)
        for j in range(random.randint(0, 3)):
            pagos.append({'id': f'p{j}', 'debt': 'd0', 'date': (h - dt.timedelta(days=random.randint(0, 45))).isoformat(), 'total': random.choice([10000, 25000.5, 40000]) * k, 'interest': 0, 'ins': 0, **({'extra': True} if random.random() < .3 else {})})
    return {'cur': cur, 'lang': random.choice(['es', 'en']), 'salary': sal, 'essentials': ess, 'debts': debts, 'budget': budget, 'yearly': yearly, 'fund': {'balance': 0, 'monthly': fondo, 'log': []}, 'payday': P, 'payments': pagos, '_hoy': hoy}
def fijo(nom, sal, ess, hoy, P, cur='₡'):
    return nom, {'cur': cur, 'lang': 'es', 'salary': sal, 'essentials': ess, 'debts': [], 'budget': 0, 'yearly': [], 'fund': {'balance': 0, 'monthly': 0, 'log': []}, 'payday': P, 'payments': [], '_hoy': hoy}
FIJOS = [fijo('41,292 en 30 días', 341292, 300000, '2026-11-20', 15), fijo('45,000 en 28 días', 345000, 300000, '2027-02-10', 31),
         fijo('45,000 en 30 días', 345000, 300000, '2026-11-20', 15), fijo('45,000 en 31 días', 345000, 300000, '2026-10-20', 15),
         fijo('2,999 en 30 días', 302999, 300000, '2026-11-20', 15), fijo('3,000 en 30 días', 303000, 300000, '2026-11-20', 15),
         fijo('3,099 en 31 días', 303099, 300000, '2026-10-20', 15), fijo('3,100 en 31 días', 303100, 300000, '2026-10-20', 15),
         fijo('salario 302,999.50', 302999.5, 300000, '2026-11-20', 15), fijo('salario 344,999.50', 344999.5, 300000, '2026-11-20', 15),
         fijo('$27.07 por día (812.10 en 30)', 2812.1, 2000, '2026-11-20', 15, '$'), fijo('el mismo día de pago (15 oct)', 345000, 300000, '2026-10-15', 15),
         fijo('día de pago 31 en febrero bisiesto', 345000, 300000, '2028-02-29', 31), fijo('día de pago 30, hoy 28 feb 2027', 345000, 300000, '2027-02-28', 30),
         fijo('día de pago 31, hoy 31 dic (cambio de año)', 345000, 300000, '2026-12-31', 31), fijo('sin lo básico', 345000, 0, '2026-10-20', 15),
         fijo('no alcanza', 290000, 300000, '2026-10-20', 15), fijo('queda 0', 300000, 300000, '2026-10-20', 15)]
SETUP = """([s])=>{Object.assign(S,{onboarded:true,toured:true,planDone:true,demo:undefined,aguinaldo:0,method:'snowball',hours:173,earned:[]},s);delete S._hoy;
  S.debts=s.debts.map(d=>({...d}));S.payments=s.payments.map(p=>({...p}));S.yearly=s.yearly.map(y=>({...y}));S.fund={...s.fund,log:[]};save(true);tab='savings';render(true);return true;}"""
LEER = """()=>{const tx=e=>e?e.textContent.replace(/\\s+/g,' ').trim():null,pd=paydays(),iso=d=>localISO(d);
  const caj=document.querySelector('#mnDay'),dias=document.querySelector('#mnDays'),row=caj?caj.parentElement:null;
  const o={free:freeCash(),dy:dayAmount(),last:iso(pd.last),next:iso(pd.next),days:pd.days,left:daysToPayday(),caj:caj?{eb:tx(caj.querySelector('.eyebrow')||caj.firstElementChild),txt:tx(caj)}:null,
    uno:dias?dias.parentElement.classList.contains('uno'):null,big:tx(document.querySelector('#moneyCard .big')),tot:tx(document.querySelector('#mnTot .amt')),
    semana:/semana|week/i.test(tx(document.querySelector('#view'))||''),T:{eb:t('day_eb'),sub:t('day_sub'),left:t('mn_left_eb'),round:t('day_round')}};
  o.money=x=>0;delete o.money;
  if(caj){shPerDay();const rs=[...document.querySelectorAll('#sheet #dayRows .runway')].map(r=>[tx(r.querySelector('span')),tx(r.querySelector('strong'))]);o.hoja=rs;o.cierre=tx(document.querySelector('#sheet #dayRows+p'));closeSheet(true);}
  tab='today';render(true);o.hoyUntil=tx(document.querySelector('#untilCard'));tab='savings';render(true);return o;}"""
FMT = """([xs,days,cur])=>{S.cur=cur;return {m:xs.map(x=>money(x)),about:xs.map(x=>t('day_about',{amount:money(x)})),per:xs.map(x=>t('day_per',{amount:money(x)})),dd:t('day_days',{n:days})};}"""
def modelo(s):
    hoy = dt.date.fromisoformat(s['_hoy']); last, nxt, days = periodo(hoy, s['payday'])
    live = any(d['balance'] > .005 for d in s['debts'])
    paid = R(sum(p['total'] for p in s['payments'] if not p.get('extra') and last.isoformat() <= p['date'] <= hoy.isoformat()))
    debt = R(s['budget']) if live else paid
    yr = sum(0 if (y.get('once') and y.get('paid')) else R(y['amount'] / 12) for y in s['yearly'])
    free = R(s['salary']) - R(s['essentials']) - debt - R(s['fund']['monthly']) - yr
    st = 100 if s['cur'] == '₡' else 1
    dy = (free // days // st) * st if free > 0 else 0
    left = max(1, (nxt - hoy).days)
    return {'free': free, 'dy': dy, 'last': last.isoformat(), 'next': nxt.isoformat(), 'days': days, 'left': left, 'caja': s['essentials'] > 0 and dy > 0, 'st': st}
out = {'estados': 0, 'ok': 0, 'mal': [], 'cuentas': {'con_cajita': 0, 'sin_cajita': 0, 'dias': {}, 'dolares': 0, 'hoy_es_dia_de_pago': 0, 'cambio_de_anio': 0}, 'fijos': {}, 'errores': []}
casos = FIJOS + [(f'azar {i}', caso_azar(i)) for i in range(N)]
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME')); pg = b.new_page(viewport={'width': 440, 'height': 956}, locale='es-CR', timezone_id='America/Costa_Rica')
    pg.on('pageerror', lambda e: out['errores'].append(str(e))); pg.on('console', lambda m: m.type == 'error' and out['errores'].append(m.text))
    pg.clock.set_fixed_time('2026-10-20T10:00:00-06:00'); pg.goto('file://' + os.path.abspath(V766)); pg.wait_for_timeout(400)
    for nom, s in casos:
        pg.clock.set_fixed_time(s['_hoy'] + 'T10:00:00-06:00'); pg.evaluate(SETUP, [s]); r = pg.evaluate(LEER); M = modelo(s); out['estados'] += 1
        F = pg.evaluate(FMT, [[M['free'], M['dy'], (M['free'] // M['days']) if M['free'] > 0 else 0], M['days'], s['cur']]); mal = []
        for k in ('free', 'dy', 'last', 'next', 'days', 'left'):
            if r[k] != M[k]: mal.append([k, r[k], M[k]])
        if bool(r['caj']) != M['caja']: mal.append(['cajita_sale', bool(r['caj']), M['caja']])
        if r['uno'] != (not M['caja']): mal.append(['dias_sola_y_ancha', r['uno'], not M['caja']])
        if M['dy'] > 0:   # invariantes de 6o.1 a
            if not (M['dy'] * M['days'] <= M['free'] and M['free'] - M['dy'] * M['days'] <= M['st'] * M['days'] - 1 and (M['st'] == 1 or M['dy'] % 100 == 0)): mal.append(['invariante', M])
        if r['caj']:
            esp = (r['T']['eb'] + ' ' + F['about'][1] + ' ' + r['T']['sub']).replace(' ', ' ')
            sq = lambda x: ''.join(x.replace('›', '').split())
            if sq(r['caj']['txt']) != sq(esp): mal.append(['cajita_texto', r['caj']['txt'], esp])
            h = [[a.replace(' ', ' '), c.replace(' ', ' ')] for a, c in (r.get('hoja') or [])]
            hesp = [[r['T']['left'], F['m'][0]], [F['dd'], F['per'][2]], [r['T']['round'], F['about'][1]]]
            hesp = [[a.replace(' ', ' '), c.replace(' ', ' ')] for a, c in hesp]
            if h != hesp: mal.append(['hoja', h, hesp])
        if s['essentials'] > 0 and M['free'] >= 0:
            if (r['big'] or '').replace(' ', ' ') != F['m'][0] or (r['tot'] or '').replace(' ', ' ') != F['m'][0] or F['m'][0] not in (r['hoyUntil'] or ''): mal.append(['igualdad_fila1_total_grande_hoy', r['big'], r['tot'], r['hoyUntil'], F['m'][0]])
        if r['semana']: mal.append(['dice_semana'])
        c = out['cuentas']; c['con_cajita' if M['caja'] else 'sin_cajita'] += 1; c['dias'][str(M['days'])] = c['dias'].get(str(M['days']), 0) + 1
        c['dolares'] += s['cur'] == '$'; c['hoy_es_dia_de_pago'] += M['last'] == s['_hoy']; c['cambio_de_anio'] += M['last'][:4] != M['next'][:4]
        if nom in dict(FIJOS): out['fijos'][nom] = {'queda': M['free'], 'dias': M['days'], 'por_dia': M['dy'], 'cajita': (r['caj'] or {}).get('txt'), 'hoja': r.get('hoja'), 'mal': mal}
        if mal: out['mal'].append([nom, mal])
        else: out['ok'] += 1
    b.close()
out['mal'] = out['mal'][:25]
print(json.dumps(out, ensure_ascii=False, indent=1))
