# Prueba del revisor · v7.66 «Tu mes» (e7b0af2) · 6o.2 la hoja «Lo que te llega al mes»: la sugerencia del aguinaldo en filas (C15, C33), C32, C8, C12 y C13,
# contra un modelo escrito aquí desde el spec. Uso: V766=… CHROME=… python3 r66_ing.py [ESTADOS [SEMILLA]]     Solo lee la app.
# Modelo (C15): A = round(aguinaldo); ahorro = round(min(max(0, 3 × lo básico − ahorro de hoy), round(A × 0,5))); resto = A − ahorro;
# deuda = min(round(saldo de la meta), round(resto × 0,7)); para vos = resto − deuda. La meta es la que «Me cayó plata extra» trae marcada (C33);
# si no hay ninguna (solo céntimos), sin fila «A …». C32: solo el aguinaldo de este año (sin año = este año, regla de la v7.51). C8: el aguinaldo no
# cambia lo que te queda, «Por día», la hora ni las horas, tampoco en diciembre. C12: «Cada mes» = «Te llega al mes» = Ajustes. C13: el día escrito.
import os, sys, json, math, random, datetime as dt
from playwright.sync_api import sync_playwright
V766 = os.environ['V766']; N = int(sys.argv[1]) if len(sys.argv) > 1 else 300; random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 7662)
R = lambda x: math.floor(x + 0.5)
HOYS = ['2026-10-20', '2026-12-10', '2026-11-30', '2027-01-15', '2026-12-20']
NOMBRES = ['Tarjeta BAC', 'Préstamo', 'Visa & Co', 'Moto <Honda>', 'Celular']
def caso(i):
    cur = '₡' if random.random() < .8 else '$'; k = 1 if cur == '₡' else .01; hoy = random.choice(HOYS); yr = int(hoy[:4])
    ag = random.choice([0, 100000, 2270446.61, 325000.5, 650000, 999999.99, 1, 3]) * k
    agy = random.choice([yr, yr, yr - 1, None])
    ess = random.choice([0, 300000, 800000, 452317.48, 10107.04]) * k
    debts, pays = [], []
    for j in range(random.randint(0, 3)):
        bal = random.choice([500000, 10000.5, 2805031.5, 0.4, 0, 120000, 0.6, 1500]) * (k if random.random() < .9 else 1)
        typ = random.choice(['card', 'card', 'loan'])
        debts.append({'id': f'd{j}', 'name': random.choice(NOMBRES) + f' {j}', 'type': typ, 'balance': bal, 'apr': random.choice([0, 24, 36]), 'min': random.choice([5000, 15000, 40000]) * k, 'due': random.randint(1, 28), 'ins': 0})
        if random.random() < .4:
            pays.append({'id': f'p{j}', 'debt': f'd{j}', 'date': hoy[:8] + '02', 'total': random.choice([5000, 15000, 40000, 100000]) * k, 'interest': 0, 'ins': 0})
    fb = random.choice([0, 0, 50000, 900000, 3 * ess, ess]) * (k if random.random() < .9 else 1)
    return {'cur': cur, 'lang': random.choice(['es', 'en']), 'salary': random.choice([650000, 452317.48, 1234567.89, 389000.5]) * k, 'payday': random.choice([1, 15, 30, 31, random.randint(1, 31)]),
            'aguinaldo': ag, 'aguiYear': agy, 'essentials': ess, 'debts': debts, 'payments': pays, 'budget': random.choice([30000, 80000, 150000, 400000]) * k,
            'method': random.choice(['snowball', 'avalanche']), 'fund': {'balance': fb, 'monthly': random.choice([0, 25000]) * k, 'log': []}, '_hoy': hoy}
FIJOS = [('C15 borde: 3 × lo básico termina en ,50 (₡100,000.50 → ₡300,001.50)', {'cur': '₡', 'lang': 'es', 'salary': 650000, 'payday': 30, 'aguinaldo': 1000000, 'aguiYear': 2026, 'essentials': 100000.5,
            'debts': [{'id': 'd0', 'name': 'Préstamo', 'type': 'loan', 'balance': 3000000, 'apr': 0, 'min': 50000, 'due': 25, 'ins': 0}], 'payments': [], 'budget': 50000, 'method': 'snowball', 'fund': {'balance': 0, 'monthly': 0, 'log': []}, '_hoy': '2026-10-20'}),
         ('C15 ejemplo 1 (₡100,000; meta ₡10,000.50)', {'cur': '₡', 'lang': 'es', 'salary': 650000, 'payday': 30, 'aguinaldo': 100000, 'aguiYear': 2026, 'essentials': 800000,
            'debts': [{'id': 'd0', 'name': 'Tarjeta', 'type': 'card', 'balance': 10000.5, 'apr': 0, 'min': 5000, 'due': 25, 'ins': 0}], 'payments': [], 'budget': 5000, 'method': 'snowball', 'fund': {'balance': 0, 'monthly': 0, 'log': []}, '_hoy': '2026-10-20'}),
         ('C15 ejemplo 2 (₡2,270,446.61; meta ₡2,805,031.50)', {'cur': '₡', 'lang': 'es', 'salary': 650000, 'payday': 30, 'aguinaldo': 2270446.61, 'aguiYear': 2026, 'essentials': 800000,
            'debts': [{'id': 'd0', 'name': 'Préstamo', 'type': 'loan', 'balance': 2805031.5, 'apr': 0, 'min': 5000, 'due': 25, 'ins': 0}], 'payments': [], 'budget': 5000, 'method': 'snowball', 'fund': {'balance': 0, 'monthly': 0, 'log': []}, '_hoy': '2026-10-20'}),
         ('C13 día 31 en noviembre', {'cur': '₡', 'lang': 'es', 'salary': 452317.48, 'payday': 31, 'aguinaldo': 0, 'aguiYear': None, 'essentials': 300000, 'debts': [], 'payments': [], 'budget': 0, 'method': 'snowball', 'fund': {'balance': 0, 'monthly': 0, 'log': []}, '_hoy': '2026-11-10'}),
         ('C32 aguinaldo del año pasado', {'cur': '₡', 'lang': 'es', 'salary': 650000, 'payday': 30, 'aguinaldo': 500000, 'aguiYear': 2025, 'essentials': 300000, 'debts': [], 'payments': [], 'budget': 0, 'method': 'snowball', 'fund': {'balance': 0, 'monthly': 0, 'log': []}, '_hoy': '2026-10-20'}),
         ('C33 solo una deuda de ₡0.40 con su pago del mes', {'cur': '₡', 'lang': 'es', 'salary': 650000, 'payday': 30, 'aguinaldo': 500000, 'aguiYear': 2026, 'essentials': 300000,
            'debts': [{'id': 'd0', 'name': 'Tarjeta', 'type': 'card', 'balance': 0.4, 'apr': 0, 'min': 5000, 'due': 5, 'ins': 0}], 'payments': [{'id': 'p0', 'debt': 'd0', 'date': '2026-10-02', 'total': 5000, 'interest': 0, 'ins': 0}], 'budget': 5000, 'method': 'snowball', 'fund': {'balance': 0, 'monthly': 0, 'log': []}, '_hoy': '2026-10-20'})]
SETUP = """([s])=>{Object.assign(S,{onboarded:true,toured:true,planDone:true,demo:undefined,yearly:[],hours:173,earned:[]},s);delete S._hoy;if(s.aguiYear==null)delete S.aguiYear;
  S.debts=s.debts.map(d=>({...d}));S.payments=s.payments.map(p=>({...p}));S.fund={...s.fund,log:[]};save(true);tab='savings';render(true);return true;}"""
LEER = """()=>{const tx=e=>e?e.textContent.replace(/\\s+/g,' ').trim():null,num=e=>{const x=tx(e);return x==null?null:x;};
  const live=S.debts.filter(d=>d.balance>.005),tg=extraTarget()||targetDebt(),o={tg:tg?{id:tg.id,name:tg.name,balance:tg.balance}:null,live:live.map(d=>[d.id,d.balance,liveName(d)])};
  shIng(false);o.month=num(document.querySelector('#ingMonth .num')||document.querySelector('#ingMonth'));o.pay=tx(document.querySelector('#ingPay'));o.agui=tx(document.querySelector('#ingAgui'));
  o.sug=document.querySelector('#ingSug')?[...document.querySelectorAll('#ingSug .ing-r')].map(r=>[tx(r.querySelector('span')),tx(r.querySelector('strong'))]):null;o.sugH=tx(document.querySelector('#ingSug .ing-sh'));closeSheet(true);
  if(live.length){shExtra();const x=document.querySelector('#xDebt');o.extraSel=x?x.value:null;closeSheet(true);}
  const d=document.createElement('div');d.innerHTML=moneyTop();const inc=[...d.querySelectorAll('.row-btn')].find(b=>b.dataset.action==='settings'&&b.dataset.f==='sSal');o.incRow=inc?tx(inc.querySelector('.amt')):null;
  o.until=tx(d.querySelector('#mnDays'));o.setSal=setVal('sal');o.setPay=setVal('pay');
  const C8=()=>({free:freeCash(),dy:dayAmount(),hr:hourly(),hf:hoursFloor(),inc:monthParts().inc});o.c8a=C8();const ag=S.aguinaldo,ay=S.aguiYear;S.aguinaldo=0;o.c8b=C8();S.aguinaldo=ag;S.aguiYear=ay;
  o.T={fund:t('ing_sug_fund'),you:t('ing_sug_you'),h:t('ing_sug_h')};o.Tdebt=tg?t('ing_sug_debt',{name:esc(tg.name)}):null;return o;}"""
FMT = """([xs,cur])=>{S.cur=cur;return xs.map(x=>money(x));}"""
def modelo(s, tg):
    yr = int(s['_hoy'][:4]); ok = s['aguinaldo'] > 0 and (s['aguiYear'] is None or s['aguiYear'] == yr)
    if not ok: return None
    A = R(s['aguinaldo']); f = s['fund']['balance']; e = s['essentials']
    toF = R(min(max(0, 3 * e - f), R(A * 0.5))); rest = A - toF
    toD = min(R(tg['balance']), R(rest * 0.7)) if tg else 0
    return {'A': A, 'fund': toF, 'debt': toD, 'you': rest - toD, 'tg': tg}
def viejo(s, tgv):   # la frase de la v7.65.1 (aguiPlanText), para contar cuánto cambia
    ag = s['aguinaldo']; f = s['fund']['balance']; e = s['essentials']; toF = min(max(0, 3 * e - f), R(ag * .5)); toD = min(tgv['balance'], R((ag - toF) * .7)) if tgv else 0
    return [R(toF), R(toD), R(ag - toF - toD)]
out = {'estados': 0, 'ok': 0, 'mal': [], 'cuentas': {'con_sug': 0, 'sin_sug_otro_anio': 0, 'sin_fila_deuda': 0, 'meta_igual_extra': 0, 'diciembre': 0, 'cambia_1_vs_v7651': 0, 'dolares': 0}, 'fijos': {}, 'errores': []}
casos = FIJOS + [(f'azar {i}', caso(i)) for i in range(N)]
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME')); pg = b.new_page(viewport={'width': 440, 'height': 956}, locale='es-CR', timezone_id='America/Costa_Rica')
    pg.on('pageerror', lambda e: out['errores'].append(str(e))); pg.on('console', lambda m: m.type == 'error' and out['errores'].append(m.text))
    pg.clock.set_fixed_time('2026-10-20T10:00:00-06:00'); pg.goto('file://' + os.path.abspath(V766)); pg.wait_for_timeout(400)
    for nom, s in casos:
        pg.clock.set_fixed_time(s['_hoy'] + 'T10:00:00-06:00'); pg.evaluate(SETUP, [s]); r = pg.evaluate(LEER); out['estados'] += 1; mal = []
        M = modelo(s, r['tg']); F = pg.evaluate(FMT, [[s['salary'], s['aguinaldo']] + ([M['fund'], M['debt'], M['you'], M['A']] if M else []), s['cur']]); nb = lambda x: (x or '').replace(' ', ' ')
        # C12 y C13
        if not (nb(r['month']).endswith(F[0]) and nb(r['incRow']) == F[0] and nb(r['setSal']) == F[0]): mal.append(['C12', r['month'], r['incRow'], r['setSal'], F[0]])
        dia = str(max(1, min(31, round(s['payday']))))
        if not (nb(r['pay']).endswith(dia) and r['setPay'] == dia): mal.append(['C13', r['pay'], r['setPay'], dia])
        # C32 y la cajita del aguinaldo
        if M is None:
            if r['sug'] is not None or '—' not in (r['agui'] or ''): mal.append(['C32_sin_sugerencia', r['agui'], r['sug']])
            out['cuentas']['sin_sug_otro_anio'] += s['aguinaldo'] > 0
        else:
            if F[1] not in nb(r['agui']): mal.append(['cajita_aguinaldo', r['agui'], F[1]])
            esp = [[r['T']['fund'], F[2]]] + ([[r['Tdebt'], F[3]]] if M['tg'] else []) + [[r['T']['you'], F[4]]]
            got = [[nb(a), nb(c)] for a, c in (r['sug'] or [])]; esp = [[nb(a).replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>'), nb(c)] for a, c in esp]
            if got != esp: mal.append(['C15_filas', got, esp])
            if M['fund'] + M['debt'] + M['you'] != M['A'] or min(M['fund'], M['debt'], M['you']) < 0: mal.append(['C15_suma', M])
            vals = [int(''.join(ch for ch in c if ch.isdigit())) for a, c in got]
            if sum(vals) != M['A']: mal.append(['C15_suma_en_pantalla', vals, M['A']])
            out['cuentas']['con_sug'] += 1
            if r['tg'] is None: out['cuentas']['sin_fila_deuda'] += 1
            if r['tg'] is None and any(L[2] for L in r['live']): mal.append(['C33_sin_fila_con_deuda_viva', r['live']])
            if r['tg'] is None and r['live'] and not all(L[1] < 1 for L in r['live']): mal.append(['C33_sin_fila_y_no_son_centimos', r['live']])
            vo = viejo(s, r['tg']); out['cuentas']['cambia_1_vs_v7651'] += vo != [M['fund'], M['debt'], M['you']]
        if r['tg'] and r.get('extraSel') is not None:
            if r['extraSel'] != r['tg']['id']: mal.append(['C33_meta_distinta_de_plata_extra', r['tg']['id'], r['extraSel']])
            else: out['cuentas']['meta_igual_extra'] += 1
        # C8
        if r['c8a'] != r['c8b']: mal.append(['C8', r['c8a'], r['c8b']])
        out['cuentas']['diciembre'] += s['_hoy'][5:7] == '12'; out['cuentas']['dolares'] += s['cur'] == '$'
        if nom in dict(FIJOS): out['fijos'][nom] = {'agui': r['agui'], 'sug': r['sug'], 'pay': r['pay'], 'until': r['until'], 'mal': mal}
        if mal: out['mal'].append([nom, mal])
        else: out['ok'] += 1
    b.close()
out['mal'] = out['mal'][:25]
print(json.dumps(out, ensure_ascii=False, indent=1))
