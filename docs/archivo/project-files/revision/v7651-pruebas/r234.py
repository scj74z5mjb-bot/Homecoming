# Prueba del revisor · v7.65.1 (3c8adde) contra la v7.65 (015aad1) · R2 «Tu mes», R3 «Siguiente paso», R4 Progreso. 20 oct 2026. Solo lee.
# Uso: V765=/ruta/015aad1/app/index.html V7651=/ruta/3c8adde/app/index.html CHROME=/ruta/chrome python3 r234.py [ESTADOS [SEMILLA]]
# Estados al azar; cada uno se pone igual en las dos versiones (reloj fijo; R3 también en otras fechas, para el cambio de año).
#  R2 (6n.4): la línea chica de «Tus deudas» contra el spec a–c con las filas de monthPayments() (m = filas, n = filas con x.paid; el ✓ = todas
#     pagadas y lo pagado ≥ el pago al mes); el ✓ y el monto, iguales a la v7.65; la del ahorro: «Apartado ✓» con lo apartado desde el último día de pago
#     (≥ lo del mes; con 0 al mes, cualquier monto), si no «Por apartar»; igual al ✓ de la v7.65.
#  R3 (6n.5): «faltan {amount} · {mes}» contra un modelo propio: escalones lo básico × 12 ÷ 52, × 1, × 2, × 3; {amount} = techo(escalón − ahorro);
#     mes = día 1 de este mes + techo(lo que falta ÷ ahorro al mes) meses, en corto; sin mes con ahorro al mes < 1 o más de 600 meses; nada en la meta.
#     El monto grande y la frase larga, iguales a la v7.65.
#  R4 (6n.6): el tarrito con horas propias (capital de cada pago ÷ (salario ÷ horas), hacia abajo) y los hitos; la tira contra 6n.6 b–e: horas propias,
#     el ahorro techo(N × lo básico − ahorro), meses al día y pagos extra con prog(); el sticker meta del tarrito, los secretos y los ganados sin línea.
#     El álbum (achProgText), igual a la v7.65. Y 6n.6 d: con el mismo escalón, el ahorro de la tira = el de «Siguiente paso».
import os, sys, json, math, random, datetime
from playwright.sync_api import sync_playwright
V = {'v765': os.environ['V765'], 'v7651': os.environ['V7651']}
NE = int(sys.argv[1]) if len(sys.argv) > 1 else 200; SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 7651
SETUP = """([s])=>{Object.assign(S,{onboarded:true,toured:true,planDone:true,demo:undefined,yearly:[],aguinaldo:0},s);S.debts=s.debts.map(d=>({...d}));S.payments=s.payments.map(p=>({...p}));
  S.fund={...s.fund,log:s.fund.log.map(x=>({...x}))};save(true);render(true);return true;}"""
LEER = """()=>{const tx=e=>e?e.textContent.replace(/\\s+/g,' ').trim():null,div=document.createElement('div');div.innerHTML=moneyTop();
  const rows=[...div.querySelectorAll('.row-btn')].map(b=>{const n=b.querySelector('.name'),sm=n&&n.querySelector('small');return {lab:n?tx(n.firstChild):null,sub:tx(sm),amt:tx(b.querySelector('.amt')),ok:b.classList.contains('ok')};});
  const mp=S.debts.some(d=>d.balance>.005)?monthPayments():[],sn=savNext(),since=localISO(paydays().last),p=monthParts();
  const L=achievements(),J=jarState();let strip=null,jar=null;try{const d2=document.createElement('div');d2.innerHTML=stkCardHTML();strip=[...d2.querySelectorAll('figure')].map(f=>{const b=f.querySelector('[data-id]');return {id:b?b.dataset.id:null,vacio:!!f.querySelector('.slot-wm'),line:tx(f.querySelector('figcaption span'))};});}catch(e){strip='ERR '+e;}
  try{const d3=document.createElement('div');d3.innerHTML=vProgress();const ps=[...d3.querySelectorAll('p.body')].map(tx);jar=ps.find(x=>/\\bh\\b|\\bh para|to go for/.test(x)&&(/para|for/.test(x)))||null;}catch(e){jar='ERR '+e;}
  let savSub=null;try{const d4=document.createElement('div');d4.innerHTML=vSavings();const c=d4.querySelector('#savNext');savSub=c?tx(c.querySelector('.sub')):'(sin cajita)';}catch(e){savSub='ERR '+e;}
  const T=k=>I18N[S.lang][k]!==undefined?t(k):null;
  return {rows,mp:mp.map(x=>({paid:!!x.paid,paidTotal:x.paidTotal||0,amount:x.amount,gone:!!x.d.gone})),live:S.debts.some(d=>d.balance>.005),budget:S.budget,since,pfund:p.fund,pdebt:p.debt,
    sn:{amt:sn.amt,key:sn.key,done:sn.done,line:sn.line,sub:sn.sub===undefined?null:sn.sub},savSub,jar,strip,J:{h:J.h,next:J.next},hf:hoursFloor(),
    ach:L.map(a=>({id:a.id,g:a.g,ok:a.ok,secret:!!a.secret,pr:a.prog?a.prog():null,ptxt:achProgText(a)})),
    T:{debts:T('mn_o_debts'),fund:T('mn_o_fund'),done:T('mn_o_debts_done'),total:T('wz5_row_total'),dsub:T('mn_o_debts_s'),topay:T('mp_to_pay'),fdone:T('mn_o_fund_done'),fto:T('mn_o_fund_to'),fs:T('mn_o_fund_s'),
       abbr:T('months_abbr'),cur:S.cur,ms:Object.fromEntries(MS.map(m=>['h'+m,t('ms_'+m)]))}};}"""
NM = "([n,m])=>t('mn_paid_nm',{n,m})"
T1 = "([k,v])=>t(k,v)"

def money(n, cur):
    r = math.floor(n + 0.5) if n >= 0 else -math.floor(-n + 0.5)
    return cur + f'{int(r):,}'
def hrs(n): return f'{int(math.floor(n + 0.5)):,}'
def principal(p): return max(0.0, p['total'] - p['interest'] - p.get('ins', 0))

rnd = random.Random(SEED)
def estado(n, hoy):
    cur = rnd.choice(['₡', '₡', '₡', '$']); esc = 1 if cur == '₡' else .01
    ym = hoy[:7]; prev = (datetime.date.fromisoformat(hoy).replace(day=1) - datetime.timedelta(days=1)).isoformat()[:7]
    debts = []
    for j in range(rnd.choice([0, 1, 2, 3, 3, 4])):
        bal = round(rnd.choice([rnd.uniform(5000, 2500000), rnd.uniform(500, 40000), 0, 0.004]) * esc, 2)
        ty = rnd.choice(['card', 'loan', 'cuotas']); apr = 0 if ty == 'cuotas' else rnd.choice([0, 24, 36.48])
        debts.append({'id': f'd{j}', 'name': ['Tarjeta', 'Préstamo', 'Zapatos', 'Moto'][j], 'type': ty, 'balance': bal, 'apr': apr,
                      'min': round(max(1000 * esc, max(bal, 20000 * esc) * rnd.choice([.03, .05, .1])), 2), 'due': rnd.randint(1, 28), 'ins': 0})
    pays = []
    for j in range(rnd.choice([0, 1, 2, 4, 8, 15])):
        dd = rnd.choice(debts + [{'id': 'zz', 'min': 15000 * esc, 'type': 'card'}]) if debts else {'id': 'zz', 'min': 15000 * esc, 'type': 'card'}
        mes = rnd.choice([ym, ym, prev, '2026-07', '2026-03', '2025-12'])
        tot = round(rnd.choice([dd['min'], dd['min'] * .4, dd['min'] * 1.5, rnd.uniform(1000, 900000) * esc]), 2)
        it = 0 if dd.get('type') == 'cuotas' else round(min(tot, tot * rnd.choice([0, .1, .3, 1.2])), 2)
        pays.append({'id': f'p{j}', 'debt': dd['id'], 'date': f'{mes}-{rnd.randint(1, 20):02d}', 'total': tot, 'interest': min(it, tot), 'ins': 0,
                     **({'extra': True} if rnd.random() < .2 else {}), **({'name': 'Vieja'} if dd['id'] == 'zz' else {})})
    pays.sort(key=lambda p: p['date'])
    mins = sum(d['min'] for d in debts if d['balance'] > .005)
    budget = round(max(0, mins * rnd.choice([1, 1, 1.2, 2]) + rnd.choice([0, 0, 15000 * esc])), 2)
    ess = rnd.choice([0, 300000, 452317.48, 123456.7, 50014.62, 1234.56 * 100]) * (1 if cur == '₡' else .01)
    ess = round(ess, 2)
    fb = round(rnd.choice([0, rnd.uniform(0, 3.5) * (ess or 100000), ess * 3 if ess else 0, ess, ess * 2, ess * 12 / 52, rnd.uniform(0, 1e7) * esc]), 2)
    monthly = round(rnd.choice([0, 0.4, 1, 0.99, 25000 * esc, 60000 * esc, 1234.5 * esc, 3 * esc]), 2)
    log = [{'date': f'{rnd.choice([ym, prev])}-{rnd.randint(1, 28):02d}', 'amount': round(rnd.choice([monthly, monthly * .5, -5000 * esc, 1 * esc, 100000 * esc]), 2)} for _ in range(rnd.choice([0, 0, 1, 2, 3]))]
    log = [x for x in log if x['amount'] != 0]
    earned = rnd.sample(['ontime1', 'h8', 'extra1', 'fund1', 'h40'], rnd.choice([0, 0, 1, 2]))
    return {'debts': debts, 'payments': pays, 'cur': cur, 'lang': rnd.choice(['es', 'en']), 'budget': budget, 'method': rnd.choice(['snowball', 'avalanche']),
            'payday': rnd.choice([30, 15, 1, 28]), 'salary': rnd.choice([350000, 650000, 1234567.8]) * (1 if cur == '₡' else .01), 'hours': rnd.choice([173, 160]),
            'essentials': ess, 'fund': {'balance': fb, 'monthly': monthly, 'log': log}, 'earned': earned}

def addmeses(hoy, n):
    d = datetime.date.fromisoformat(hoy); y, m = d.year, d.month - 1 + n
    return y + m // 12, m % 12

HOYS = ['2026-10-20', '2026-12-28', '2027-01-31', '2026-02-27']
out = {'estados': 0, 'R2': {'ok': 0, 'mal': [], 'filas_pagadas_sin_check': 0, 'vivas_sin_filas': 0, 'a_medias': 0, 'quitadas_con_pago': 0, 'casos_nm': 0, 'casos_por_pagar': 0},
       'R3': {'ok': 0, 'mal': [], 'con_mes': 0, 'sin_mes': 0, 'meta': 0, 'cambio_de_anio': 0, 'grande_igual': 0, 'frase_igual': 0},
       'R4': {'ok': 0, 'mal': [], 'jar_ok': 0, 'lineas': 0, 'lineas_por_g': {}, 'album_igual': 0, 'ahorro_igual_paso': 0, 'ahorro_paso_mal': [], 'miles': 0},
       'errores_consola': []}
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME')); pgs = {}
    for kv, path in V.items():
        pg = b.new_page(locale='es-CR', timezone_id='America/Costa_Rica'); errs = []; pg.on('pageerror', lambda e, errs=errs: errs.append(str(e)))
        pg.on('console', lambda m, errs=errs: errs.append('console: ' + m.text) if m.type == 'error' else None)
        pg.clock.set_fixed_time('2026-10-20T10:00:00-06:00'); pg.goto('file://' + os.path.abspath(path)); pg.wait_for_timeout(300); pgs[kv] = (pg, errs)
    for n in range(NE):
        hoy = HOYS[0] if n % 3 else rnd.choice(HOYS)
        e = estado(n, hoy); out['estados'] += 1; R = {}
        for kv, (pg, errs) in pgs.items():
            pg.clock.set_fixed_time(hoy + 'T10:00:00-06:00'); pg.evaluate(SETUP, [e]); R[kv] = pg.evaluate(LEER)
        a, z = R['v765'], R['v7651']; T = z['T']; cur = e['cur']; f = []
        # ---------- R2
        rd = {r['lab']: r for r in z['rows']}; ra = {r['lab']: r for r in a['rows']}
        mp = z['mp']; m = len(mp); nn = sum(1 for x in mp if x['paid'])
        done = (m > 0 and nn == m and sum(x['paidTotal'] for x in mp) >= round(e['budget']) - .5) if z['live'] else None
        if T['debts'] in rd:
            r = rd[T['debts']]; ok = True
            if z['live']:
                exp = T['done'] if done else (pg.evaluate(NM, [nn, m]) if (m and nn) else T['topay'] if m else T['total'])
                ok = r['sub'] == exp and r['ok'] == bool(done)
                if m and nn == m and not done: out['R2']['filas_pagadas_sin_check'] += 1
                if not m: out['R2']['vivas_sin_filas'] += 1
                if m and nn and not done: out['R2']['casos_nm'] += 1
                if m and not nn: out['R2']['casos_por_pagar'] += 1
                if any((not x['paid']) and x['amount'] > 0 and x['paidTotal'] == 0 for x in mp) and any(p['date'].startswith(hoy[:7]) for p in e['payments']): out['R2']['a_medias'] += 1
                if any(x['gone'] for x in mp): out['R2']['quitadas_con_pago'] += 1
            else:
                ok = r['sub'] == (ra.get(T['debts']) or {}).get('sub')
            if not ok: f.append(('R2_deudas', r, {'m': m, 'n': nn, 'done': done}))
            if ra.get(T['debts']) and (ra[T['debts']]['amt'] != r['amt'] or ra[T['debts']]['ok'] != r['ok']): f.append(('R2_monto_o_check_vs_v765', ra[T['debts']], r))
        elif T['debts'] in ra: f.append(('R2_fila_deudas_falta', ra[T['debts']]))
        if T['fund'] in rd:
            r = rd[T['fund']]; ap = sum(x['amount'] for x in e['fund']['log'] if x['amount'] > 0 and x['date'] >= z['since']); fm = z['pfund']
            fd = (ap >= fm - .5) if fm > 0 else ap > 0
            if r['sub'] != (T['fdone'] if fd else T['fto']) or r['ok'] != fd: f.append(('R2_ahorro', r, {'ap': ap, 'fm': fm, 'fd': fd}))
            r0 = ra.get(T['fund'])
            if r0 and (r0['ok'] != r['ok'] or r0['amt'] != r['amt']): f.append(('R2_ahorro_vs_v765', r0, r))
        if not any(x[0].startswith('R2') for x in f): out['R2']['ok'] += 1
        # ---------- R3
        ess, fb, mo = e['essentials'], e['fund']['balance'], e['fund']['monthly']
        steps = [ess * 12 / 52, ess, ess * 2, ess * 3]; nxt = next((x for x in steps if fb < x - .005), None)
        if not ess > 0: exp3 = '(sin cajita)'
        elif nxt is None: exp3 = ''; out['R3']['meta'] += 1
        else:
            miss = math.ceil(nxt - fb); nmo = math.ceil(miss / mo) if mo >= 1 else math.inf
            if nmo <= 600:
                y, mi = addmeses(hoy, nmo); mes = T['abbr'].split(',')[mi] + ' ' + str(y); out['R3']['con_mes'] += 1
                if y != int(hoy[:4]): out['R3']['cambio_de_anio'] += 1
                exp3 = pg.evaluate(T1, ['sav_miss_when', {'amount': money(miss, cur), 'month': mes}])
            else: exp3 = pg.evaluate(T1, ['sav_miss', {'amount': money(miss, cur)}]); out['R3']['sin_mes'] += 1
        got3 = (z['savSub'] or '').replace('\u00a0', ' ')
        def norm(s): return (s or '').replace(' · ', ' ').replace('·', '').replace('\u00a0', ' ').split()
        if norm(got3) != norm(exp3) or (z['sn']['sub'] or '') != (exp3 if exp3 != '(sin cajita)' else (z['sn']['sub'] or '')): f.append(('R3', got3, z['sn']['sub'], exp3, {'ess': ess, 'fb': fb, 'mo': mo, 'hoy': hoy}))
        else: out['R3']['ok'] += 1
        if a['sn']['amt'] == z['sn']['amt'] and a['sn']['done'] == z['sn']['done']: out['R3']['grande_igual'] += 1
        else: f.append(('R3_grande', a['sn'], z['sn']))
        if a['sn']['line'] == z['sn']['line']: out['R3']['frase_igual'] += 1
        else: f.append(('R3_frase', a['sn']['line'], z['sn']['line']))
        # ---------- R4
        hourly = e['salary'] / e['hours']; h = math.floor(sum(principal(p) for p in e['payments']) / hourly + 1e-9)
        MS = [8, 40, 173, 346, 519, 1038, 2076]; jn = next((x for x in MS if x > h), None)
        if jn is None: expj = None
        else:
            left = jn - h; expj = pg.evaluate(T1, ['jar_left_one' if left == 1 else 'jar_left', {'n': hrs(left), 'name': T['ms']['h' + str(jn)]}])
        gotj = z['jar']
        if (gotj or None) != (expj.replace('\u00a0', ' ') if expj else None) and (gotj or '').replace('\u00a0', ' ') != (expj or '').replace('\u00a0', ' '): f.append(('R4_jar', gotj, expj, h, z['hf']))
        else: out['R4']['jar_ok'] += 1
        if z['hf'] != h: f.append(('R4_horas_propias', h, z['hf']))
        A = {x['id']: x for x in z['ach']}; A0 = {x['id']: x for x in a['ach']}
        if all(A0[k]['ptxt'] == A[k]['ptxt'] for k in A): out['R4']['album_igual'] += 1
        else: f.append(('R4_album', [(k, A0[k]['ptxt'], A[k]['ptxt']) for k in A if A0[k]['ptxt'] != A[k]['ptxt']][:3]))
        bad4 = False
        if isinstance(z['strip'], str): f.append(('R4_strip_err', z['strip'])); bad4 = True
        else:
            for fg in z['strip']:
                x = A.get(fg['id'])
                if not x: continue
                if not fg['vacio']:
                    if not x['ok'] and not x['secret']: f.append(('R4_ganado_sin_serlo', fg['id'])); bad4 = True
                    continue
                g = x['g']; pr = x['pr']; exp = ''
                if pr and not x['ok'] and not x['secret'] and not (jn is not None and x['id'] == 'h' + str(jn)):
                    if g == 'cushion':
                        if ess > 0:
                            mm = math.ceil(pr[1] * ess - fb)
                            if mm > 0: exp = pg.evaluate(T1, ['ach_miss_amt', {'amount': money(mm, cur)}])
                    else:
                        have = h if g == 'hours' else pr[0]
                        mm = math.ceil(pr[1] - have)
                        if mm > 0:
                            key = {'hours': 'ach_miss_h', 'ontime': 'ach_miss_mo'}.get(g, 'ach_miss_pay')
                            exp = pg.evaluate(T1, [key + ('_one' if mm == 1 else ''), {'n': hrs(mm) if g == 'hours' else mm}])
                            if g == 'hours' and mm >= 1000: out['R4']['miles'] += 1
                got = fg['line'] or ''
                if got.replace('\u00a0', ' ') != exp.replace('\u00a0', ' '): f.append(('R4_linea', fg['id'], got, exp, pr, {'h': h, 'ess': ess, 'fb': fb})); bad4 = True
                elif exp: out['R4']['lineas'] += 1; out['R4']['lineas_por_g'][g] = out['R4']['lineas_por_g'].get(g, 0) + 1
                # 6n.6 d: con el mismo escalón, el mismo monto que «Siguiente paso»
                if g == 'cushion' and exp and nxt is not None and ess > 0 and abs(nxt - pr[1] * ess) < 1e-6:
                    if money(math.ceil(nxt - fb), cur) in (z['sn']['sub'] or ''): out['R4']['ahorro_igual_paso'] += 1
                    else: out['R4']['ahorro_paso_mal'].append((fg['id'], exp, z['sn']['sub']))
                if g == 'cushion' and got and nxt is None and ess > 0: out['R4']['ahorro_paso_mal'].append(('linea_con_meta_cumplida', fg['id'], got, {'ess': ess, 'fb': fb}))
        if not bad4 and not any(x[0].startswith('R4') for x in f): out['R4']['ok'] += 1
        for kk in ('R2', 'R3', 'R4'):
            for x in f:
                if x[0].startswith(kk) and len(out[kk]['mal']) < 12: out[kk]['mal'].append((n, x))
    for kv, (pg, errs) in pgs.items(): out['errores_consola'] += [kv + ': ' + x for x in errs[:5]]
    b.close()
print(json.dumps(out, ensure_ascii=False, indent=1, default=str))
