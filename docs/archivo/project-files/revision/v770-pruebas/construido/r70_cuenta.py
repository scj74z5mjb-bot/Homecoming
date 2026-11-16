# Prueba del revisor · v7.70 PRO construido (8c7d826) · 21 oct 2026. Solo lee la app: la corre en Chromium con reloj fijo.
# Uso: APP_HTML=/ruta/app/index.html CHROME=/ruta/chrome python3 -I r70_cuenta.py [ESTADOS [SEMILLA]]
# Compara, estado por estado, la cuenta del PRO de la app (proBox, proBars, proQuin, proWeek y lo que se ve en Tu plata y en las hojas
# «Por semana» y «Por quincena») con modelo70.py, escrito desde el spec 6q. Estados al azar: colones y dólares, con y sin deudas con saldo,
# pagos del mes (a medias, de más, de deudas quitadas, de la bienvenida), ahorro con entradas y salidas, gastos del año, gastos del PRO buenos
# y rotos, la quincena con montos buenos y malos, días de pago 1 a 31 y horas del día que incluyen 00:05, 12:01, 15:00 y 23:55.
# Además (C6): en cada estado con la quincena y una fila sin pagar, se paga esa fila con la hoja «Ya pagué» sin tocar; si siguen las deudas
# con saldo, las dos cajitas de la quincena del plan y lo que te queda no se mueven.
import os, sys, json, random, datetime as dt
from decimal import Decimal, ROUND_HALF_UP
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from modelo70 import modelo, periodo
from playwright.sync_api import sync_playwright
APP = os.environ['APP_HTML']; N = int(sys.argv[1]) if len(sys.argv) > 1 else 400
rnd = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 7070)
CR = '-06:00'

def estado(i):
    cur = '₡' if rnd.random() < .85 else '$'; k = 1 if cur == '₡' else .01
    inc = rnd.choice([0, 650000, 1000000, 452317.48, 345000, 2500000, 180000, 389000.5]) * k if rnd.random() < .95 else 0
    ess = rnd.choice([0, 300000, 400000, 400001, 250000.5, 123457, 10107.04, 1]) * k
    if rnd.random() < .08: ess = 0
    P = rnd.choice([1, 15, 15, 30, 30, 31, 28, 29, rnd.randint(1, 31)])
    base = dt.date(2026, 1, 1) + dt.timedelta(days=rnd.randint(0, 1000))
    hoy = rnd.choice([base, base, base.replace(day=1), base.replace(day=15), base.replace(day=16), base.replace(day=min(P, 28))])
    L, Nx = periodo(hoy, P)
    if rnd.random() < .15: hoy = L                                        # el día de pago
    if rnd.random() < .1: hoy = Nx - dt.timedelta(days=1)                   # el día antes
    L, Nx = periodo(hoy, P)
    hora = rnd.choice(['00:05', '10:00', '12:01', '15:00', '23:55', f'{rnd.randint(0,23):02d}:{rnd.randint(0,59):02d}'])
    nd = rnd.choice([0, 1, 1, 2, 2, 3])
    debts = []
    for j in range(nd):
        loan = rnd.random() < .5
        bal = rnd.choice([0, 0, 60000, 800000, 1200000, 43000, 35000.4]) * k if rnd.random() < .9 else 0
        debts.append({'id': f'd{j}', 'name': ('Préstamo ' if loan else 'Tarjeta ') + str(j), 'type': 'loan' if loan else 'card', 'balance': bal,
                      'apr': rnd.choice([0, 18, 24, 40, 51.51]), 'min': rnd.choice([10000, 20000, 35000, 5000.5]) * k, 'due': rnd.choice([1, 5, 10, 15, 15, 16, 20, 28, 30, 31]), 'ins': 0})
    live = any(d['balance'] > .005 for d in debts)
    budget = (sum(d['min'] for d in debts) + rnd.choice([0, 5000, 20000, 60000])) * (1 if rnd.random() < .9 else 0) if debts else rnd.choice([0, 50000 * k])
    budget = round(budget, 2)
    pays = []; ym1 = hoy.replace(day=1)
    def fecha_mes():
        return (ym1 + dt.timedelta(days=rnd.randint(0, (hoy - ym1).days))).isoformat()
    for j, d in enumerate(debts):
        if rnd.random() < .45:
            tot = rnd.choice([.5, 1, 1.4]) * d['min']
            pays.append({'id': f'p{j}', 'debt': d['id'], 'date': fecha_mes(), 'total': round(tot, 2), 'interest': 0, 'ins': 0})
        if rnd.random() < .1:
            pays.append({'id': f'x{j}', 'debt': d['id'], 'date': fecha_mes(), 'total': round(30000 * k, 2), 'interest': 0, 'ins': 0, 'extra': True})
    if rnd.random() < .15:   # una deuda quitada con pagos de este mes
        pays.append({'id': 'g1', 'debt': 'quitada', 'date': fecha_mes(), 'total': round(rnd.choice([300000, 20000, 45000.5]) * k, 2), 'interest': 0, 'ins': 0, 'name': 'Tienda'})
    if rnd.random() < .1:    # el pago de la bienvenida
        pays.append({'id': 'pre1', 'debt': 'onb1', 'date': fecha_mes(), 'total': round(rnd.choice([60000, 80000]) * k, 2), 'interest': 0, 'ins': 0, 'pre': 1, 'name': 'Mi deuda'})
    if not live and rnd.random() < .5:   # pagos desde L sin deudas con saldo
        for j in range(rnd.randint(1, 2)):
            dd = L + dt.timedelta(days=rnd.randint(0, max(0, (hoy - L).days)))
            pays.append({'id': f's{j}', 'debt': debts[0]['id'] if debts else 'quitada2', 'date': dd.isoformat(), 'total': round(rnd.choice([20000, 50000, 70000]) * k, 2), 'interest': 0, 'ins': 0, 'name': 'Vieja'})
    fm = rnd.choice([0, 0, 200000, 60000, 45000.5]) * k
    flog = []
    for j in range(rnd.choice([0, 0, 1, 2, 3])):
        fd = (L + dt.timedelta(days=rnd.randint(-20, max(0, (hoy - L).days) + 2)))
        flog.append({'id': f'f{j}', 'date': fd.isoformat(), 'amount': round(rnd.choice([20000, 60000, -15000, 200000, 45000.5]) * k, 2)})
    yearly = [{'id': 'y0', 'name': 'Marchamo', 'amount': rnd.choice([180000, 95001, 300000.5]) * k, 'month': rnd.randint(1, 12)}] if rnd.random() < .4 else []
    on = rnd.random() < .88
    G = []
    for j in range(rnd.choice([0, 1, 3, 5, 8, 12])):
        dd = (L + dt.timedelta(days=rnd.randint(-12, max(0, (hoy - L).days) + 3)))
        if rnd.random() < .3: dd = hoy - dt.timedelta(days=rnd.randint(0, 9))
        a = rnd.choice([1, 999, 2500, 6450, 35000, 52500, 150000, 450000, 200001, 7]) if cur == '₡' else rnd.choice([1, 3, 12, 45, 150])
        kk = rnd.choice(['com', 'pas', 'rec', 'gus', '', 'gus', ''])
        x = {'id': f'g{j}', 'd': dd.isoformat(), 'a': a, 'k': kk, 'g': {'com': 'b', 'pas': 'b', 'rec': 'b'}.get(kk, 'q'), 'm': rnd.choice(['SUPER ÑANDÚ', '', 'BAR', None]), 'src': rnd.choice(['pegado', 'mano'])}
        u = rnd.random()
        if u < .03: x['a'] = -5
        elif u < .06: x['a'] = 10**12
        elif u < .08: x['a'] = 3.5
        elif u < .1: x['d'] = '2026-02-30'
        elif u < .12: x['k'] = 'xx'
        elif u < .14: x['src'] = 'raro'
        elif u < .17: x['g'] = 'q' if x['g'] == 'b' else 'b'          # g que no calza con k: manda k
        elif u < .19: x['a'] = 0
        G.append(x)
    qa = rnd.choice([0, 1, 300000, 700000, 500000.5, None, -5, 'x'])
    incr = round(inc)
    if rnd.random() < .25: qa = rnd.choice([incr - 1, incr, incr + 1, incr - 0.4]) if incr > 2 else qa
    if cur == '$' and isinstance(qa, (int, float)) and qa not in (incr - 1, incr, incr + 1, incr - 0.4): qa = round(qa * k, 2)
    q = {'on': rnd.random() < .6, 'a': qa}
    pro = {'on': on, 'g': G, 'q': q} if rnd.random() < .97 else None
    return {'cur': cur, 'lang': 'es' if rnd.random() < .8 else 'en', 'salary': inc, 'essentials': ess, 'debts': debts, 'budget': budget, 'method': rnd.choice(['snowball', 'avalanche']),
            'payday': P, 'payments': pays, 'fund': {'balance': 0, 'monthly': fm, 'log': flog}, 'yearly': yearly, 'pro': pro, '_hoy': hoy.isoformat(), '_hora': hora}

SETUP = """([s])=>{const o=JSON.parse(JSON.stringify(s));delete o._hoy;delete o._hora;Object.assign(S,{onboarded:true,toured:true,planDone:true,demo:undefined,aguinaldo:0,hours:173,earned:[]},o);
  if(o.pro===null)delete S.pro;save(true);tab='savings';render(true);return true;}"""
LEER = r"""()=>{const tx=e=>e?e.textContent.replace(/\s+/g,' ').trim():null,q=s=>document.querySelector(s),p=monthParts(),pd=paydays();
  const cj=id=>{const e=q('#'+id);return e?{eb:tx(e.querySelector('.eyebrow')),num:tx(e.querySelector('.num')),sub:tx(e.querySelector('.sub'))}:null;};
  const bars={};document.querySelectorAll('#payOrder .pfbar').forEach(b=>{const m=/--ring-(\d)/.exec(b.getAttribute('style')||'');const i=b.querySelector('i');bars[m?m[1]:'?']=i?parseFloat(i.style.width):null;});
  const essRow=q('#payOrder [data-action="ess"] small');
  const o={parts:{inc:p.inc,ess:p.ess,debt:p.debt,fund:p.fund,yr:p.yr},live:!!p.live,free:freeCash(),L:localISO(pd.last),N:localISO(pd.next),d:daysToPayday(),ready:pfReady(),
    rows:(p.debt>0?monthPayments():[]).map(x=>({due:x.d.due,gone:!!x.d.gone,plan:x.plan==null?null:x.plan,paidTotal:x.paidTotal||0,part:x.part||0,paid:!!x.paid,amount:x.amount,id:x.d.id})),
    box:typeof proBox==='function'&&pfReady()?proBox():null,bars0:pfReady()?proBars():null,quin:proQuin(),week:pfReady()?(w=>({W:w.W,n:w.n,c:w.list.length}))(proWeek()):null,
    dom:{week:cj('mnWeek'),day:cj('mnDay'),days:cj('mnDays'),bars,ess:tx(essRow),tline:tx(q('#pfTLine')),wk:cj('pfWk'),nog:cj('pfNog'),wkUno:q('#pfWkC')?q('#pfWkC').classList.contains('uno'):null,
      q1:cj('pfQ1'),q2:cj('pfQ2'),qph:tx(q('#pfQPh')),qeb:tx(q('#pfQuin .eyebrow'))}};
  if(o.box){shPxWeek();o.dom.pxw=[...document.querySelectorAll('#sheet #pxWkC .eyebrow')].map(e=>{const c=e.parentElement;return [tx(e),tx(c.querySelector('.num')),tx(c.querySelector('.sub'))];});o.dom.pxwT=tx(q('#sheet h3'));closeSheet(true);}
  if(o.quin&&pfReady()){shQuin();o.dom.qs=[1,2].map(k=>{const b=q('#sheet #pfQB'+k);return b?[...b.querySelectorAll('.runway')].map(r=>{const sp=r.querySelector('span'),sm=sp.querySelector('small');return [sm?(tx(sp.firstChild)+' '+tx(sm)):tx(sp),tx(r.querySelector('strong'))];}):null;});o.dom.qsPh=tx(q('#sheet p.body'));closeSheet(true);}
  return o;}"""
ESPERA = r"""([m,lang])=>{const sg=n=>n<0?'−'+money(-n):money(n),pd=paydays(),day=ordDay(pd.next.getDate()),e={};
  if(m.box){const b=m.box;e.week={eb:b.k==='week'?t('px_wk_eb'):b.k==='until'?t('pp_until',{payday:day}):t('mn_short'),num:money(b.n),sub:t('pp_logged')};
    e.daysSub=b.k==='until'?null:t('until_day',{payday:day});
    const sp=[t('pp_spent_k'),m.G>0?'−'+money(m.G):money(0),null];
    e.pxw=b.k==='short'?[sp,[t('mn_short'),money(b.n),null]]:b.k==='until'?[sp,[t('pp_today'),money(b.r),null],[t('pp_until',{payday:day}),money(b.n),t('day_round')]]
      :[sp,[t('pp_today'),money(b.r),null],[t('day_eb'),money(b.per),t('pp_over',{n:m.d})],[t('day_round'),money(b.n),null]];}
  if(m.bars){e.ess=m.bars.essLine!=null?t('pp_spent_amt',{amount:money(m.bars.essLine)}):null;
    e.tline=m.bars.line?(m.bars.line[0]==='spent'?t('pp_spent_amt',{amount:money(m.bars.line[1])}):t('r_h_short',{amount:money(m.bars.line[1])})):null;}
  if(m.week&&m.week.c>0){e.wk={eb:t('pf_wk_h'),num:money(m.week.W)};e.nog=m.week.n>0?{eb:t('pf_nog'),num:String(m.week.n)}:null;e.wkUno=!(m.week.n>0);}
  const Q=m.quin;if(Q&&m.listo){e.q1={eb:t('pp_q1s'),num:sg(Q.c1),sub:t('pf_q_left')};e.q2={eb:t('pp_q2s'),num:sg(Q.c2),sub:t('pf_q_left')};
    e.qph=Q.move!=null?t('pp_move',{amount:money(Q.move)}):Q.short!=null?t('pf_q_short',{amount:money(Q.short)}):null;
    e.qs=[1,2].map(k=>{const me=Q.h===k,r=[[t('pp_in'),money(k===1?Q.a1:Q.a2)],[t('pp_out'),sg(-(k===1?Q.s1:Q.s2))]];
      if(me)r.push([t('pp_spent_k')+' '+t(k===1?'pf_q_since_1':'pf_q_since_16'),Q.Gh>0?'−'+money(Q.Gh):money(0)]);r.push([t('pp_rest'),sg(me?Q.qhp:(k===1?Q.q1:Q.q2))]);return r;});}
  return e;}"""

def norm(x):
    return None if x in (None, '') else x

def comparar(st, A, M, E):
    """Devuelve la lista de diferencias (texto) entre la app (A), el modelo (M) y lo esperado en pantalla (E)."""
    dif = []
    def eq(n, a, b):
        if a != b: dif.append(f'{n}: app {a!r} · modelo {b!r}')
    eq('free', A['free'], M['free']); eq('L', A['L'], M['L']); eq('N', A['N'], M['N']); eq('d', A['d'], M['d']); eq('pfReady', A['ready'], M['listo'])
    b = A['box']; mb = M['box']
    if (b is None) != (mb is None): eq('box', b, mb)
    elif b:
        eq('box.k', b['k'], mb['k']); eq('box.n', b['n'], mb['n']); eq('box.r', b['r'], mb['r'])
        if mb['k'] == 'week': eq('box.per', b.get('per'), mb['per'])
    D = A['dom']
    # la cajita y la de los días
    if M['listo']:
        if mb: eq('dom.week', D['week'], E['week'])
        else: eq('dom.week (no tiene que salir)', D['week'], None)
        eq('dom.Por día con el PRO (no tiene que salir)', D['day'], None)
        if mb: eq('dom.days.sub', norm(D['days']['sub']) if D['days'] else 'sin cajita', E.get('daysSub'))
        if mb: eq('hoja Por semana', D.get('pxw'), E['pxw'])
    else:
        eq('dom.week sin PRO (no tiene que salir)', D['week'], None)
    # las barras
    mbar = M['bars']
    if mbar:
        def pct(x):   # como toFixed(1) de JS: el valor binario exacto de x × 100, y el empate hacia arriba
            return None if x is None else float(Decimal(max(0.0, min(1.0, x)) * 100).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))
        exp = {'1': pct(mbar['ess']), '2': pct(mbar['debt']), '3': pct(mbar['fund']), '4': pct(mbar['tot'])}
        if A['parts']['debt'] <= 0: exp.pop('2')
        exp = {k: v for k, v in exp.items() if v is not None}
        got = {k: v for k, v in D['bars'].items()}
        if set(got) != set(exp): dif.append(f'barras: app {got} · modelo {exp}')
        else:
            for k in exp:
                if abs(got[k] - exp[k]) > 0.001: dif.append(f'barra {k}: app {got[k]} · modelo {exp[k]}')
        eq('línea de lo básico', norm(D['ess']), E.get('ess'))
        eq('línea del total', norm(D['tline']), E.get('tline'))
    else:
        if D['bars']: dif.append(f'barras sin PRO: {D["bars"]}')
    # «Esta semana»
    if M['listo']:
        if M['week']['c'] > 0:
            eq('Esta semana', (D['wk'] or {}).get('num'), E['wk']['num']); eq('Esta semana eb', (D['wk'] or {}).get('eb'), E['wk']['eb'])
            eq('Sin grupo', (D['nog'] or {}).get('num') if D['nog'] else None, E['nog']['num'] if E.get('nog') else None)
            eq('Esta semana ancha', D['wkUno'], E['wkUno'])
        else: eq('Esta semana (no tiene que salir)', D['wk'], None)
        eq('proWeek', A['week'], {k: M['week'][k] for k in ('W', 'n', 'c')})
    # la quincena
    aq = A['quin']; mq = M['quin']
    if (aq is None) != (mq is None): eq('quincena', aq is not None, mq is not None)
    elif aq:
        for k in ('a1', 'a2', 's1', 's2', 'q1', 'q2', 'h', 'Gh', 'qh', 'qhp', 'dA', 'dB'):
            eq('quin.' + k, aq[k], mq[k])
        eq('quin.move', aq['move'], mq['move']); eq('quin.short', aq['short'], mq['short'])
        if aq['q1'] + aq['q2'] != M['free']: dif.append(f'q1 + q2 = {aq["q1"] + aq["q2"]} ≠ free {M["free"]}')
        if M['listo']:
            eq('cajita Primera', D['q1'], E['q1']); eq('cajita Segunda', D['q2'], E['q2'])
            eq('frase', norm(D['qph']), E['qph'])
            eq('hoja quincena', D.get('qs'), E['qs']); eq('frase de la hoja', norm(D.get('qsPh')), E['qph'])
            # N8: Entra − Sale − Lo gastado = Queda
            for k in (1, 2):
                a_ = mq['a1'] if k == 1 else mq['a2']; s_ = mq['s1'] if k == 1 else mq['s2']; g_ = mq['Gh'] if mq['h'] == k else 0
                qd = mq['qhp'] if mq['h'] == k else (mq['q1'] if k == 1 else mq['q2'])
                if a_ - s_ - g_ != qd: dif.append(f'N8 caja {k}: {a_} − {s_} − {g_} ≠ {qd}')
    if M['listo'] and not mq and D['q1']: dif.append('quincena en pantalla sin quincena')
    return dif

def entradas(st, A):
    hoy = dt.date.fromisoformat(st['_hoy'])
    return {'hoy': hoy, 'P': st['payday'], 'cur': st['cur'], 'on': bool(st['pro'] and st['pro'].get('on') is True),
            'gastos': (st['pro'] or {}).get('g', []) if st['pro'] else [], 'q': (st['pro'] or {}).get('q') if st['pro'] else None,
            'parts': A['parts'], 'live': A['live'], 'filas': A['rows'], 'fondo': [(x['date'], x['amount']) for x in st['fund']['log']]}

PAGAR = """([id])=>{const mp=monthPayments(),x=mp.find(r=>r.d.id===id&&!r.paid&&r.amount>0);if(!x)return {ok:false};const n0=S.payments.length;shPay(id,x.amount);payConfirm(id);
  const ok=S.payments.length>n0;if(!ok)closeSheet(true);render(true);return {ok,amount:x.amount};}"""

def main():
    res = {'estados': 0, 'con_diferencias': [], 'errores_consola': [], 'c6_pagos': 0, 'c6_movio': [], 'c6_modelo_dif': [], 'cuentas': {}}
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=os.environ.get('CHROME'))
        ctx = b.new_context(timezone_id='America/Costa_Rica', locale='es-CR', viewport={'width': 390, 'height': 900})
        pg = ctx.new_page(); errs = []
        pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None); pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.clock.set_fixed_time('2026-10-20T10:00:00' + CR); pg.goto('file://' + os.path.abspath(APP)); pg.wait_for_timeout(300)
        for i in range(N):
            st = estado(i)
            pg.clock.set_fixed_time(f"{st['_hoy']}T{st['_hora']}:00{CR}")
            n0 = len(errs)
            pg.evaluate(SETUP, [st]); A = pg.evaluate(LEER)
            M = modelo(entradas(st, A)); E = pg.evaluate(ESPERA, [M, st['lang']])
            dif = comparar(st, A, M, E)
            for kk in ('box', 'quin', 'week'):
                if M[kk]: res['cuentas'][kk] = res['cuentas'].get(kk, 0) + 1
            if M['box']: res['cuentas']['box_' + M['box']['k']] = res['cuentas'].get('box_' + M['box']['k'], 0) + 1
            if M['quin'] and M['quin']['move'] is not None: res['cuentas']['pasa'] = res['cuentas'].get('pasa', 0) + 1
            if M['quin'] and M['quin']['short'] is not None: res['cuentas']['no_alcanza'] = res['cuentas'].get('no_alcanza', 0) + 1
            if M['quin'] and M['quin']['Gh'] > 0: res['cuentas']['Gh>0'] = res['cuentas'].get('Gh>0', 0) + 1
            if dif: res['con_diferencias'].append({'i': i, 'estado': st, 'dif': dif[:12]})
            # C6: pagar una fila sin pagar con la hoja sin tocar
            if A['quin'] and A['live']:
                fila = next((r for r in A['rows'] if not r['paid'] and not r['gone'] and r['amount'] > 0), None)
                if fila:
                    R = pg.evaluate(PAGAR, [fila['id']])
                    if R['ok']:
                        A2 = pg.evaluate(LEER); res['c6_pagos'] += 1
                        if A2['live'] and A2['quin']:
                            for kk in ('q1', 'q2'):
                                if A2['quin'][kk] != A['quin'][kk]: res['c6_movio'].append({'i': i, kk: [A['quin'][kk], A2['quin'][kk]], 'fila': fila})
                            if A2['free'] != A['free']: res['c6_movio'].append({'i': i, 'free': [A['free'], A2['free']]})
                        M2 = modelo(entradas(st, A2)); E2 = pg.evaluate(ESPERA, [M2, st['lang']])
                        d2 = comparar(st, A2, M2, E2)
                        if d2: res['c6_modelo_dif'].append({'i': i, 'dif': d2[:8]})
            if len(errs) > n0: res['errores_consola'].append({'i': i, 'e': errs[n0:][:3]})
            res['estados'] += 1
        b.close()
    res['n_con_diferencias'] = len(res['con_diferencias'])
    print(json.dumps(res, ensure_ascii=False, indent=1, default=str))

main()
