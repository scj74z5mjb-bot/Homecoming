# Prueba del revisor · v7.65 «Textos» (015aad1) · R5, ¿Y si…? en cajitas (spec 6n.11 d, tabla T5). 20 oct 2026. Solo lee.
# Uso: V764=/ruta/v764/app/index.html V765=/ruta/v765/app/index.html CHROME=/ruta/chrome python3 r5_wi.py [ESTADOS [SEMILLA]]
# Estados al azar (tarjetas, préstamos con póliza, compras a cuotas, pagos de este mes, bola de nieve o avalancha, ahorro, lo básico, ES/EN).
# En cada estado, las cuatro pestañas de ¿Y si…? con varios montos, lo mismo en las dos versiones:
#  · la v7.64: los parámetros con que arma su frase (se envuelve t() solo durante el cálculo);
#  · la v7.65: lo que se ve en #wRes (la línea, cada cajita con rótulo, número y bajada, «no cambia» abajo, la instrucción).
# Compara, por rama: los mismos meses, el mismo número de intereses con el mismo «más/menos», el mismo sobrante, los mismos nombres,
# el mismo monto, mitad, «te quedan», «alcanzan para», «cubre», «sale de tus pagos» y la misma instrucción. Lo que 6n.11 deja de mostrar
# (need, pct, intereses de ₡0, intereses con solo compras a cuotas, «0 meses») se cuenta aparte.
# Además, aritmética propia (no la de la app) para «Me entra más» (sueldo × % ÷ 100 y su mitad), el gasto sorpresa (ahorro − gasto,
# ahorro, gasto − ahorro, (ahorro − gasto) ÷ lo básico hacia abajo a un decimal) y «Me quedo sin trabajo» (ahorro ÷ (lo básico + mínimos)).
import os, sys, json, math, random, re
from playwright.sync_api import sync_playwright
V = {'v764': os.environ['V764'], 'v765': os.environ['V765']}
NE = int(sys.argv[1]) if len(sys.argv) > 1 else 150; SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 765
SETUP = """([debts,pays,cur,salary,hours,lang,budget,method,ess,fund])=>{S.lang=lang;S.cur=cur;S.onboarded=true;S.toured=true;S.planDone=true;S.demo=undefined;S.debts=debts.map(d=>({...d}));
  S.payments=pays.map(p=>({...p}));S.budget=budget;S.method=method;S.payday=30;S.salary=salary;S.hours=hours;
  S.essentials=ess;S.fund={balance:fund,monthly:0,log:[]};S.yearly=[];S.aguinaldo=0;save(true);render(true);
  const L={};for(const k of ['wi_sooner','wi_int','wi_more_int','wi_more','wi_plan','wi_yours','wi_left','wi_lasts','wi_of_ess','wi_cover','wi_rest','wi_later','wi_job_sub','wi_same','less_month','one_month'])L[k]=I18N[S.lang][k]!==undefined?t(k):null;
  /* para elegir montos que dejan una deuda justo en cero (ramas «queda pagada» sin sobrante): lo que pide cada una, en el orden de ataque */
  const pl={};monthPayments().forEach(x=>{pl[x.d.id]=x;});const nd=[];for(const i of wiOrder(targetDebt())){const d=S.debts[i];if(liveName(d)){const n=wiNeed(d,pl);if(n>0)nd.push(n);}}
  return {L,mins:mins(),nd};}"""
ENVOLVER = """()=>{if(!window.__t0){window.__t0=t;window.__log=[];t=function(k,v){if(window.__on&&/^(wi_|until_need_ess|month_one|less_month|one_month|n_months)/.test(k))window.__log.push([k,v?JSON.parse(JSON.stringify(v)):null]);return window.__t0(k,v);};}return true;}"""
CORRER = """([k,v])=>{closeSheet&&closeSheet(true);window.__on=false;shWhatIf(k);const e=document.getElementById('wAmt');window.__log=[];window.__on=true;
  if(e){e.value=String(v);e.dispatchEvent(new Event('input',{bubbles:true}));}else{/* «Me quedo sin trabajo»: sin campo, se vuelve a abrir */closeSheet(true);shWhatIf(k);}
  window.__on=false;const w=document.getElementById('wRes'),tx=x=>x?x.textContent.replace(/\\s+/g,' ').trim():'';
  const caj=[...w.querySelectorAll('.cajita, .cajitas > *')].filter((x,i,a)=>a.indexOf(x)===i&&x.querySelector('.eyebrow')).map(c=>[tx(c.querySelector('.eyebrow')),tx(c.querySelector('.num')),tx(c.querySelector('.sub'))]);
  return {log:window.__log,text:tx(w),lines:[...w.querySelectorAll('.wi-line')].map(tx),caj,same:!!w.querySelector('.wi-same'),how:[...w.querySelectorAll('p.hint')].filter(p=>!p.classList.contains('wi-same')).map(tx),
    k:document.querySelector('#sheet .chip.on')?document.querySelector('#sheet .chip.on').dataset.k:null};}"""

def money(n, cur):
    r = math.floor(n + 0.5) if n >= 0 else -math.floor(-n + 0.5)
    return cur + f'{int(r):,}'
def nmes(s):  # «3 meses», «1 mes», «2.5 months» → 3, 1, 2.5
    m = re.match(r'^\s*(-?[\d.,]+)', s or ''); return float(m.group(1).replace(',', '')) if m else None
def meses_py(m, L):  # monthsText desde el spec: menos de 1 → «menos de un mes»; si no, hacia abajo a un decimal; 1 → «1 mes»
    if m < 1: return ('txt', L['less_month'])
    r = math.floor(m * 10 + 1e-9) / 10
    return ('txt', L['one_month']) if r == 1 else ('n', r)

rnd = random.Random(SEED)
def estado(n):
    cur = rnd.choice(['₡', '₡', '₡', '$']); esc = 1 if cur == '₡' else .01
    debts = []
    for j in range(rnd.choice([1, 2, 2, 3, 4])):
        ty = rnd.choice(['card', 'card', 'loan', 'cuotas']) if not (j == 0 and rnd.random() < .12) else 'cuotas'
        bal = round(rnd.choice([rnd.uniform(20000, 3000000), rnd.uniform(1000, 60000), 0 if rnd.random() < .1 else 250000]) * esc, 2)
        apr = 0 if ty == 'cuotas' else rnd.choice([0, 12, 24, 36, 36.48, 51.51])
        debts.append({'id': f'd{j}', 'name': f'{["Tarjeta","Préstamo","Zapatos","Moto"][j]}', 'type': ty, 'balance': bal, 'apr': apr,
                      'min': round(max(1000 * esc, bal * rnd.choice([.03, .05, .1])), 2), 'due': rnd.randint(1, 28), 'ins': (rnd.choice([0, 1500, 4250.5]) * esc if ty == 'loan' else 0)})
    if rnd.random() < .15:  # a veces solo compras a cuotas
        for d in debts: d.update(type='cuotas', apr=0, ins=0)
    pays = []
    for j in range(rnd.choice([0, 0, 0, 1, 2])):
        d = rnd.choice(debts); tot = round(min(d['balance'], rnd.choice([d['min'], d['min'] * 2])) + 0, 2)
        if tot <= 0: continue
        it = 0 if d['type'] == 'cuotas' else round(min(tot, d['balance'] * d['apr'] / 1200), 2)
        pays.append({'id': f'p{j}', 'debt': d['id'], 'date': rnd.choice(['2026-10-02', '2026-10-15']), 'total': tot, 'interest': it, 'ins': 0})
    mn = sum(d['min'] + d['ins'] for d in debts if d['balance'] > .005)
    budget = round(max(1000 * esc, mn * rnd.choice([.8, 1, 1.05, 1.3, 2, 4]) + rnd.choice([0, 20000 * esc])), 2) if rnd.random() < .93 else round(mn * .5, 2)
    salary = rnd.choice([350000, 650000, 1234567.8, 2500000]) * (1 if cur == '₡' else .01)
    ess = rnd.choice([0, 0, 300000, 450000, 123456.7]) * (1 if cur == '₡' else .01)
    fund = rnd.choice([0, 0, 50000, 900000, 2500000, 777777.7]) * (1 if cur == '₡' else .01)
    tb = sum(d['balance'] for d in debts) or 1000 * esc
    corr = [('extra', round(tb * f + rnd.uniform(0, 500) * esc)) for f in (rnd.uniform(.005, .05), rnd.uniform(.2, .5), rnd.uniform(.6, .99), rnd.uniform(1.05, 1.6))]
    corr += [('raise', p) for p in rnd.sample([1, 3, 5, 10, 15, 33, 50], 2)]
    corr += [('surprise', round(v)) for v in ((fund * rnd.uniform(.1, .95)) if fund > 0 else 1000 * esc, fund + rnd.uniform(1000, 900000) * esc)]
    corr += [('job', 0)]
    return {'n': n, 'debts': debts, 'pays': pays, 'cur': cur, 'salary': salary, 'hours': 173, 'lang': rnd.choice(['es', 'en']), 'budget': budget,
            'method': rnd.choice(['snowball', 'avalanche']), 'ess': ess, 'fund': fund, 'corr': corr}

def canon764(k, r, cur):
    """Lo que la v7.64 muestra, por rama, desde los parámetros de su frase."""
    lg = r['log']; keys = [x[0] for x in lg]; P = {x[0]: (x[1] or {}) for x in lg}
    for sk in ('wi_short', 'wi_no_plan', 'until_need_ess', 'wi_job_zero'):
        if sk in keys: return {'rama': sk}
    if k == 'extra':
        main = [x for x in keys if re.match(r'^wi_extra_(all|all_exact|spill.*|paid1|paidn|r|r_more|none|none_more)$', x)]
        gain = [x for x in keys if x.startswith('wi_extra_gain')]
        c = {'rama': None, 'meses': None, 'int': None, 'mas': None, 'resto': None, 'nombres': None, 'sig': None, 'need': None,
             'partes': sorted(json.dumps(P[x], ensure_ascii=False, sort_keys=True) for x in keys if x == 'wi_part') if 'wi_part' in keys else []}
        parts = [x[1] for x in lg if x[0] == 'wi_part']; c['partes'] = parts
        def mi(key, p):
            c['meses'] = None if '_same' in key or key.startswith('wi_extra_none') else nmes(p.get('months')); c['int'] = p.get('interest'); c['mas'] = key.endswith('_more')
        if not main:
            c['rama'] = 'cuo'; mi(gain[-1], P[gain[-1]]); return c
        m = main[-1]; p = P[m]; c['need'] = p.get('need')
        if m.startswith('wi_extra_all'): c['rama'] = 'all'; c['resto'] = p.get('rest') if m == 'wi_extra_all' else None
        elif m.startswith('wi_extra_spill'): c['rama'] = 'spill_n' if m.startswith('wi_extra_spill_n') else 'spill_1'; c['resto'] = p['rest']; c['nombres'] = p['names']; c['sig'] = p['next']; mi(m, p)
        elif m in ('wi_extra_paid1', 'wi_extra_paidn'): c['rama'] = 'paid_' + ('n' if m.endswith('n') else '1'); c['nombres'] = p['names']; mi(gain[-1], P[gain[-1]])
        else: c['rama'] = 'goes'; c['nombres'] = p['name']; mi(m, p)
        return c
    if k == 'raise':
        p = P['wi_raise_r']; return {'rama': 'raise', 'monto': p['amount'], 'mitad': p['half'], 'meses': (None if p['months'] in (0, '0') else float(p['months']))}
    if k == 'surprise':
        if 'wi_surprise_cover' in keys: p = P['wi_surprise_cover']; return {'rama': 'cubre', 'quedan': p['left'], 'alcanza': p['months']}
        if 'wi_surprise_part' in keys: p = P['wi_surprise_part']; return {'rama': 'parte', 'cubre': p['cover'], 'resto': p['rest'], 'meses': float(p['months'])}
        p = P['wi_surprise_same']; return {'rama': 'parte', 'cubre': p['cover'], 'resto': p['rest'], 'meses': None}
    p = P['wi_job_r']; return {'rama': 'job', 'alcanza': p['months']}

def canon765(k, r, L):
    """Lo que la v7.65 muestra en #wRes, leído de la pantalla."""
    lg = r['log']; keys = [x[0] for x in lg]; P = {x[0]: (x[1] or {}) for x in lg}
    if not r['caj'] and not r['lines']:
        for sk in ('wi_short', 'wi_no_plan', 'until_need_ess', 'wi_job_zero'):
            if sk in keys: return {'rama': sk}
    C = {lab: (num, sub) for lab, num, sub in r['caj']}
    if k == 'extra':
        c = {'rama': None, 'meses': None, 'int': None, 'mas': None, 'resto': None, 'nombres': None, 'sig': None, 'partes': [x[1] for x in lg if x[0] == 'wi_part'],
             'same': r['same'], 'ncaj': len(r['caj'])}
        if 'wi_c_all_fund' in keys or 'wi_all' in keys:
            c['rama'] = 'all'; c['resto'] = P['wi_c_all_fund']['rest'] if 'wi_c_all_fund' in keys else None; c['ncaj'] = len(r['caj']); return c
        for key, rama in (('wi_c_paidn_next', 'spill_n'), ('wi_c_paid1_next', 'spill_1'), ('wi_paidn', 'paid_n'), ('wi_paid1', 'paid_1'), ('wi_goes', 'goes')):
            if key in keys:
                c['rama'] = rama; p = P[key]; c['nombres'] = p.get('names') if rama != 'goes' else p.get('name'); c['resto'] = p.get('rest'); c['sig'] = p.get('next'); break
        if c['rama'] is None: c['rama'] = 'cuo'
        if L['wi_sooner'] in C: c['meses'] = nmes(C[L['wi_sooner']][0])
        for lab, mas in ((L['wi_int'], False), (L['wi_more_int'], True)):
            if lab in C: c['int'] = C[lab][0]; c['mas'] = mas
        return c
    if k == 'raise':
        return {'rama': 'raise', 'monto': C.get(L['wi_more'], [None])[0], 'mitad': C.get(L['wi_plan'], [None])[0], 'mitad2': C.get(L['wi_yours'], [None])[0],
                'meses': nmes(C[L['wi_sooner']][0]) if L['wi_sooner'] in C else None, 'same': r['same'], 'ncaj': len(r['caj'])}
    if k == 'surprise':
        if L['wi_left'] in C: return {'rama': 'cubre', 'quedan': C[L['wi_left']][0], 'alcanza': C.get(L['wi_lasts'], [None])[0], 'sub': C.get(L['wi_lasts'], [None, None])[1], 'ncaj': len(r['caj'])}
        return {'rama': 'parte', 'cubre': C.get(L['wi_cover'], [None])[0], 'resto': C.get(L['wi_rest'], [None])[0], 'meses': nmes(C[L['wi_later']][0]) if L['wi_later'] in C else None, 'same': r['same'], 'ncaj': len(r['caj'])}
    return {'rama': 'job', 'alcanza': C.get(L['wi_cover'], [None])[0], 'sub': C.get(L['wi_cover'], [None, None])[1], 'ncaj': len(r['caj'])}

def barato(n):  # 8e.8: bola de nieve con una deuda barata y chica antes de una cara; la plata extra puede subir los intereses
    e = estado(n); cur = e['cur']; esc = 1 if cur == '₡' else .01
    a0 = round(rnd.uniform(20000, 200000) * esc, 2); b0 = round(rnd.uniform(400000, 3000000) * esc, 2)
    e['debts'] = [{'id': 'd0', 'name': 'Tienda', 'type': 'card', 'balance': a0, 'apr': rnd.choice([0, 0, 6]), 'min': round(a0 * rnd.choice([.03, .1, .25]), 2), 'due': 5, 'ins': 0},
                  {'id': 'd1', 'name': 'Tarjeta', 'type': 'card', 'balance': b0, 'apr': rnd.choice([36.48, 51.51]), 'min': round(b0 * rnd.choice([.03, .05]), 2), 'due': 20, 'ins': 0}]
    e['pays'] = []; e['method'] = 'snowball'; mn = e['debts'][0]['min'] + e['debts'][1]['min']; e['budget'] = round(mn * rnd.choice([1, 1.02, 1.1, 1.5]), 2)
    e['corr'] = [('extra', round(a0 * f)) for f in (rnd.uniform(.05, .4), rnd.uniform(.5, .95))] + [('extra', round(a0 + b0 * rnd.uniform(.01, .3)))]
    return e
def barato2(n, fijo=False):  # como el caso «va_mas_int» de t65-wi (solo el estado de entrada): pago al mes = los mínimos, una deuda al 0 % y dos con tasa ya pagadas este mes
    e = estado(n); cur = '₡'; e['cur'] = cur; e['lang'] = 'es'
    j = (lambda x: x) if fijo else (lambda x: round(x * rnd.uniform(.85, 1.15)))
    d0, d1, d2 = j(233000), j(283260), j(233920)
    e['debts'] = [{'id': 'd0', 'name': 'Visa Roja', 'type': 'loan', 'balance': d0, 'apr': 0, 'min': 7000, 'due': 15, 'ins': 0},
                  {'id': 'd1', 'name': 'Banco Azul', 'type': 'loan', 'balance': d1, 'apr': 24, 'min': 31000, 'due': 15, 'ins': 0},
                  {'id': 'd2', 'name': 'Moto Verde', 'type': 'card', 'balance': d2, 'apr': 24, 'min': 12000, 'due': 15, 'ins': 0}]
    e['pays'] = [{'id': 'p1', 'debt': 'd1', 'date': '2026-10-01', 'total': 36000, 'interest': round(d1 * .02 + 595, 0) if not fijo else 6260, 'ins': 0},
                 {'id': 'p2', 'debt': 'd2', 'date': '2026-10-01', 'total': 17000, 'interest': round(d2 * .02 + 242, 0) if not fijo else 4920, 'ins': 0}]
    e['budget'] = 50000; e['method'] = 'snowball'; e['salary'] = 900000; e['ess'] = 300000; e['fund'] = 600000
    e['corr'] = [('extra', 5000)] + ([] if fijo else [('extra', rnd.choice([1000, 2500, 12000, 40000]))])
    return e
EST = [estado(n) for n in range(NE)] + [barato(NE + j) for j in range(max(1, NE // 6))] + [barato2(10**4, True)] + [barato2(10**4 + j) for j in range(max(1, NE // 6))]
out = {'estados': len(EST), 'corridas': 0, 'iguales': 0, 'por_rama': {}, 'difs': [], 'propia_ok': 0, 'propia_mal': [], 'propia_sin': 0,
       'oculto_int_0': 0, 'oculto_int_cuo': 0, 'meses_uno': 0, 'mas_int': 0, 'errores_consola': []}
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME')); pgs = {}
    for kv, path in V.items():
        pg = b.new_page(locale='es-CR', timezone_id='America/Costa_Rica'); errs = []; pg.on('pageerror', lambda e, errs=errs: errs.append(str(e)))
        pg.on('console', lambda m, errs=errs: errs.append('console: ' + m.text) if m.type == 'error' else None)
        pg.clock.set_fixed_time('2026-10-20T10:00:00-06:00'); pg.goto('file://' + os.path.abspath(path)); pg.wait_for_timeout(300); pg.evaluate(ENVOLVER); pgs[kv] = (pg, errs)
    for e in EST:
        info = {}
        for kv, (pg, errs) in pgs.items(): info[kv] = pg.evaluate(SETUP, [e['debts'], e['pays'], e['cur'], e['salary'], e['hours'], e['lang'], e['budget'], e['method'], e['ess'], e['fund']])
        L = info['v765']['L']; cur = e['cur']; nd = info['v765']['nd']
        extra_justo = [('extra', nd[0])] + ([('extra', nd[0] + nd[1])] if len(nd) > 1 else []) if nd else []
        for k, v in e['corr'] + extra_justo:
            R = {kv: pg.evaluate(CORRER, [k, v]) for kv, (pg, errs) in pgs.items()}
            if R['v764']['k'] != k: continue  # 8d.5: sin «Pongo un pago extra» la hoja abre en otra pestaña (igual en las dos)
            out['corridas'] += 1
            a = canon764(k, R['v764'], cur); z = canon765(k, R['v765'], L); f = []
            rama = a['rama']; out['por_rama'][f'{k}:{rama}'] = out['por_rama'].get(f'{k}:{rama}', 0) + 1
            if a['rama'] != z['rama']: f.append(('rama', a['rama'], z['rama']))
            elif k == 'extra' and rama not in ('wi_short', 'wi_no_plan'):
                cuo = rama == 'cuo' or all(d['type'] == 'cuotas' for d in e['debts'] if d['balance'] > .005)
                for x in ('resto', 'nombres', 'sig', 'partes'):
                    if a.get(x) != z.get(x): f.append((x, a.get(x), z.get(x)))
                if rama == 'all':
                    if z['ncaj'] or z['same']: f.append(('all_con_cajitas', z['ncaj'], z['same']))
                else:
                    em = a['meses'] if (a['meses'] or 0) > 0 else None
                    if em != z['meses']: f.append(('meses', a['meses'], z['meses']))
                    if (z['meses'] is None) != z['same']: f.append(('no_cambia', z['meses'], z['same']))
                    if a['meses'] == 1: out['meses_uno'] += 1
                    cero = a['int'] == money(0, cur)
                    ei = None if (cero or cuo) else a['int']
                    if cuo and a['int'] is not None: out['oculto_int_cuo'] += 1
                    elif cero and a['int'] is not None: out['oculto_int_0'] += 1
                    if ei != z['int']: f.append(('int', a['int'], a['mas'], z['int'], z['mas']))
                    elif ei is not None and a['mas'] != z['mas']: f.append(('mas', a['mas'], z['mas']))
                    if z['mas']: out['mas_int'] += 1
            elif k == 'raise' and rama == 'raise':
                if (a['monto'], a['mitad'], a['mitad']) != (z['monto'], z['mitad'], z['mitad2']): f.append(('raise', a, z))
                if a['meses'] != z['meses'] or (z['meses'] is None) != z['same']: f.append(('raise_meses', a['meses'], z['meses'], z['same']))
                amt = e['salary'] * v / 100
                if (money(amt, cur), money(amt / 2, cur)) == (z['monto'], z['mitad']): out['propia_ok'] += 1
                else: out['propia_mal'].append(('raise', e['n'], v, money(amt, cur), money(amt / 2, cur), z['monto'], z['mitad']))
            elif k == 'surprise' and rama in ('cubre', 'parte'):
                for x in ('quedan', 'alcanza', 'cubre', 'resto', 'meses'):
                    if x in a and a[x] != z.get(x): f.append((x, a[x], z.get(x)))
                fd = e['fund']
                if rama == 'cubre':
                    tp, val = meses_py((fd - v) / e['ess'], L); okm = (z['alcanza'] == val) if tp == 'txt' else (nmes(z['alcanza']) == val)
                    if z['quedan'] == money(fd - v, cur) and okm and z['sub'] == L['wi_of_ess']: out['propia_ok'] += 1
                    else: out['propia_mal'].append(('cubre', e['n'], v, money(fd - v, cur), val, z))
                else:
                    if (z['cubre'], z['resto']) == (money(fd, cur), money(v - fd, cur)) and (z['meses'] is None) == z['same']: out['propia_ok'] += 1
                    else: out['propia_mal'].append(('parte', e['n'], v, money(fd, cur), money(v - fd, cur), z))
            elif k == 'job' and rama == 'job':
                if a['alcanza'] != z['alcanza']: f.append(('job', a['alcanza'], z['alcanza']))
                big = all(d['balance'] > d['min'] * 3 + d['ins'] for d in e['debts'] if d['balance'] > .005)
                if big:
                    mn = sum(math.ceil(d['min'] - .005) for d in e['debts'] if d['balance'] > .005)
                    tp, val = meses_py(e['fund'] / (e['ess'] + mn), L); okm = (z['alcanza'] == val) if tp == 'txt' else (nmes(z['alcanza']) == val)
                    if okm and z['sub'] == L['wi_job_sub']: out['propia_ok'] += 1
                    else: out['propia_mal'].append(('job', e['n'], val, mn, info['v765']['mins'], z))
                else: out['propia_sin'] += 1
            if f: out['difs'].append({'n': e['n'], 'k': k, 'v': v, 'f': f})
            else: out['iguales'] += 1
    for kv, (pg, errs) in pgs.items(): out['errores_consola'] += [kv + ': ' + x for x in errs[:5]]
    b.close()
out['n_difs'] = len(out['difs']); out['difs'] = out['difs'][:20]; out['n_propia_mal'] = len(out['propia_mal']); out['propia_mal'] = out['propia_mal'][:10]
print(json.dumps(out, ensure_ascii=False, indent=1))
