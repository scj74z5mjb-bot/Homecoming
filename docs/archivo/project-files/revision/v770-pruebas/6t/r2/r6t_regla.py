# Prueba del revisor · spec 6t (v7.70.2, texto de 2ff39a4), antes de construir · 28 oct 2026. Solo lee la app: la corre en Chromium con reloj fijo.
# Uso: APP_HTML=/ruta/app/index.html CHROME=/ruta/chrome python3 -I r6t_regla.py [ESTADOS [SEMILLA]]   (sale 0 si los grupos «regla» pasan)
#
# Los números esperados salen del texto de 6t, nunca de la pantalla. El ciclo de un gasto de cada año se modela de otra forma que yrDone:
# el ciclo de una fecha es el año Y cuyo mes de cobro (último día incluido) es el primero que llega desde esa fecha. Un gasto de cada año
# está pagado «en este ciclo» si la fecha del pago y la de hoy caen en el mismo ciclo. Uno de una sola vez pagado no resta nunca.
#
# Grupos que tienen que pasar cuando 6t esté construida (y que fallan con la v7.70.1, que es lo que hay en 275803e):
#   regla_6t2_azar   yearlyMonthly() = Σ (pagado en este ciclo ? 0 : round(monto/12)), y freeCash() con esa misma parte, en estados al azar.
#   regla_6t2_fijos  el ejemplo del spec (Regalos de diciembre, ₡120,000, pagado el 28 oct 2026) por la pantalla: «Ya lo pagué» → ₡28,708 baja
#                    a ₡18,708 en la tarjeta, en «Tu mes» y en la quincena del PRO; «Lo que te queda» sube ₡10,000; sigue así el 31 dic a las
#                    23:59 y vuelve el 1 ene 2027 a las 00:00; «Todavía no lo pagué» lo devuelve en el acto; el último y el primer día de un
#                    mes de cobro en febrero de año bisiesto; uno pagado el último día de su mes de cobro vuelve al día siguiente.
#   regla_6t1_pantalla  «Tu mes» lee sus filas: ahorro a medias (0 < A < fm − 0,5) en dos filas «Apartado ✓» (con ok) −round(a) y «Por apartar»
#                    −(fm − round(a)), a = mín(A, fm); deudas a medias en dos filas «Pagado ✓» −p y «Por pagar» −(D − round(p)), p = mín(P, D);
#                    fuera de esos casos, una fila. REGLA_DEUDAS=spec (P = monthParts().paid, desde el último día de pago,
#                    como dice 6t.1) o REGLA_DEUDAS=mes (P = los pagos sin «extra» del mes de calendario, la ventana de «Pagos de este mes»: la propuesta).
# Grupos que miden los bordes que la regla escrita deja abiertos (hallazgos: no deciden la salida):
#   borde_ahorro_casi_cero  lo apartado es menos de medio colón (o dólar): la fila «Apartado ✓» diría −₡0 (o −$0).
#   (En 275803e había un grupo borde_centimos: money(a) + money(fm − a) ≠ money(fm). 2ff39a4 lo resolvió: la segunda es fm − round(a).)
#   dato_filas_suman_D  (dato) las filas de «Pagos de este mes» suman el pago al mes D; no suman D con deudas quitadas que tienen pagos del mes.
#   regla_6t2b_gracia  (34b7f1a, 6t.2 b) un gasto marcado 1 o 2 meses después de su mes de cobro cuenta para el cobro que pasó y la app sigue
#                    apartando todo el ciclo (Regalos el 1 ene 2027: 12 × ₡10,000; Riteve de marzo el 2 abr 2026: 12 × ₡1,208); con «El próximo»
#                    (dato propuesto por el revisor: y.next = 1) resta 0. El modelo: cubre = ciclo(fecha) − 1 si 1 ≤ k ≤ GRACIA y no next.
#   borde_mes        un gasto que vuelve el día 1 en medio del período de pago (día de pago 15 o 30): cuánto baja «Lo que te queda» de un día al otro.
#   borde_deudas     «Por pagar» de 6t.1 (D − mín(P, D), P desde el último día de pago) contra lo que falta en «Pagos de este mes» (mes de calendario).
#                    _limpio_dia1 / _limpio_otro_dia: lo mismo sin deudas quitadas ni pagos de más, con día de pago 1 o con otro día (aísla la ventana).
#                    _limpio_filas_suman_D: además, las filas suman D. _P0_con_pagos_del_mes: deja una fila (P = 0) aunque «Pagos de este mes»
#                    ya tiene pagos (y no están todas pagadas). Con REGLA_DEUDAS=mes miden la propuesta.
#   dato_filas_suman_D_limpio  lo mismo que dato_filas_suman_D, sin deudas quitadas ni pagos de más.
import os, sys, json, random, datetime as dt
from playwright.sync_api import sync_playwright
APP = os.environ['APP_HTML']; N = int(sys.argv[1]) if len(sys.argv) > 1 else 600
rnd = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 628)
CR = '-06:00'
D = dt.date


def ultimo_dia(y, m):
    return (D(y + (m == 12), m % 12 + 1, 1) - dt.timedelta(days=1))


def ciclo(f, mes):
    """el año del mes de cobro que cierra el ciclo de la fecha f (el mes de cobro mismo cuenta entero)."""
    return f.year if f.month <= mes else f.year + 1


GRACIA = int(os.environ.get('GRACIA', '2'))   # 6t.2 b (34b7f1a): un pago con 1 ≤ k ≤ 2 cuenta para el cobro que pasó, salvo y.next = 1 («El próximo»)


def cubre(y):
    p = D.fromisoformat(y['paid']); k = (p.month - y['month'] + 12) % 12
    return ciclo(p, y['month']) - (1 if 1 <= k <= GRACIA and not y.get('next') else 0)


def pagado_en_ciclo(y, hoy):
    if not y.get('paid'):
        return False
    if y.get('once'):
        return True
    return cubre(y) == ciclo(hoy, y['month'])


def rjs(x):   # Math.round de JS: hacia arriba en el empate
    import math
    return math.floor(x + 0.5)


def yr_esperado(yearly, hoy):
    return sum(0 if pagado_en_ciclo(y, hoy) else rjs(y['amount'] / 12) for y in yearly)


SETUP = """([s])=>{const o=JSON.parse(JSON.stringify(s));delete o._hoy;delete o._hora;Object.assign(S,{onboarded:true,toured:true,planDone:true,demo:undefined,aguinaldo:0,hours:173,earned:[]},o);
  if(o.pro===null)delete S.pro;save(true);tab='savings';render(true);return true;}"""
LEER = r"""()=>{const p=monthParts(),mp=p.live?monthPayments():[],since=localISO(paydays().last),tx=e=>e?e.textContent.replace(/\s+/g,' ').trim():null;
  const A=fundLog().filter(x=>x.amount>0&&x.date>=since).reduce((a,x)=>a+x.amount,0);
  const debtsDone=p.live?mp.length>0&&mp.every(x=>x.paid)&&mp.reduce((a,x)=>a+(x.paidTotal||0),0)>=Math.round(S.budget)-.5:p.paid>=p.plan-.5;
  const q=typeof proQuin==='function'?proQuin():null;
  const ym=localISO().slice(0,7),Pmes=Math.round(S.payments.filter(x=>!x.extra&&x.date.startsWith(ym)&&x.date<=localISO()).reduce((a,x)=>a+(+x.total||0),0))||0;
  return {p:{inc:p.inc,ess:p.ess,debt:p.debt,plan:p.plan,paid:p.paid,live:p.live,fund:p.fund,yr:p.yr},free:freeCash(),L:since,A,Pmes,debtsDone,
    filas:mp.map(x=>({id:x.d.id,gone:!!x.d.gone,paid:!!x.paid,amount:x.amount||0,paidTotal:x.paidTotal||0,part:x.part||0,plan:x.plan==null?null:x.plan})),
    mesYr:tx(document.querySelector('#payOrder [data-scroll="yearlyCard"] .amt')),mesFund:tx(document.querySelector('#payOrder [data-scroll="fundCard"] .amt')),
    caja:tx(document.querySelector('#yearlyCaj .num')),q:q?{y1:q.y1,y2:q.y2}:null,
    filasMes:[...document.querySelectorAll('#payOrder .row-btn')].map(r=>{const n=r.querySelector('.name');return {t:n&&n.firstChild?n.firstChild.textContent.trim():'',sub:tx(n&&n.querySelector('small')),amt:tx(r.querySelector('.amt')),ok:r.classList.contains('ok')};})};}"""
TXT = "()=>({fund:t('mn_o_fund'),debts:t('mn_o_debts'),fund_done:t('mn_o_fund_done'),fund_to:t('mn_o_fund_to'),fund_any:t('mn_o_fund_any_s'),paid:t('yv_row_paid'),to_pay:t('mp_to_pay')})"
REGLA_DEUDAS = os.environ.get('REGLA_DEUDAS', 'spec')   # spec: P = monthParts().paid (como dice 6t.1); mes: P = lo pagado en el mes de calendario (como «Pagos de este mes»)
MONEY = "(ns)=>ns.map(n=>money(n))"


def estado(i):
    cur = '₡' if rnd.random() < .8 else '$'; k = 1 if cur == '₡' else .01
    base = D(2026, 1, 1) + dt.timedelta(days=rnd.randint(0, 900))
    hoy = rnd.choice([base, base, base.replace(day=1), ultimo_dia(base.year, base.month), base.replace(day=15), base.replace(day=16)])
    P = rnd.choice([1, 15, 15, 30, 30, 31, rnd.randint(1, 28)])
    inc = rnd.choice([650000, 1000000, 452317.48, 389000.5]) * k
    ess = rnd.choice([300000, 250000.5, 123457]) * k
    yearly = []
    for j in range(rnd.choice([0, 1, 2, 3, 4])):
        mes = rnd.randint(1, 12)
        y = {'id': f'y{j}', 'name': f'Gasto {j}', 'amount': rnd.choice([210000, 14500, 120000, 95001, 300000.5, 6, 18]) * k, 'month': mes}
        if rnd.random() < .2: y['once'] = True
        u = rnd.random()
        if u < .55:
            # el pago: en este ciclo, en el anterior, el último día del mes de cobro, el primero después, o tarde (1 a 60 días después del mes de cobro)
            fin_prev = ultimo_dia(ciclo(hoy, mes) - 1, mes)
            ops = [hoy, hoy - dt.timedelta(days=rnd.randint(0, 400)), fin_prev, fin_prev + dt.timedelta(days=1),
                   fin_prev + dt.timedelta(days=rnd.randint(1, 60))]
            f = rnd.choice(ops)
            if f > hoy: f = hoy
            y['paid'] = f.isoformat()
        yearly.append(y)
    debts = []
    for j in range(rnd.choice([0, 1, 2, 3])):
        debts.append({'id': f'd{j}', 'name': f'Deuda {j}', 'type': rnd.choice(['card', 'loan']), 'balance': rnd.choice([60000, 800000, 1200000, 43000]) * k,
                      'apr': rnd.choice([0, 24, 40]), 'min': rnd.choice([10000, 20000, 35000]) * k, 'due': rnd.choice([1, 5, 10, 14, 15, 16, 20, 28, 30]), 'ins': 0})
    budget = round((sum(d['min'] for d in debts) + rnd.choice([0, 5000, 20000, 60000]) * k), 2) if debts else 0
    pays = []
    ini = hoy - dt.timedelta(days=45)
    for j, d in enumerate(debts):
        for r in range(rnd.choice([0, 0, 1, 1, 2])):
            f = ini + dt.timedelta(days=rnd.randint(0, (hoy - ini).days))
            pays.append({'id': f'p{j}{r}', 'debt': d['id'], 'date': f.isoformat(), 'total': round(rnd.choice([.3, .5, 1, 1.4]) * d['min'], 2), 'interest': 0, 'ins': 0})
    if debts and rnd.random() < .15:   # una deuda quitada con pagos de este mes
        pays.append({'id': 'g1', 'debt': 'quitada', 'date': hoy.replace(day=1 + rnd.randint(0, hoy.day - 1)).isoformat(), 'total': round(25000 * k, 2), 'interest': 0, 'ins': 0, 'name': 'Tienda'})
    fm = rnd.choice([0, 60000, 60000, 45000.5, 50]) * (k if cur == '₡' else 1)
    if cur == '$': fm = rnd.choice([0, 50, 120, 75])
    log = []
    for j in range(rnd.choice([0, 1, 1, 2, 3])):
        f = hoy - dt.timedelta(days=rnd.randint(0, 40))
        a = rnd.choice([20000, 60000, 10000.5, 30000.25, -15000]) if cur == '₡' else rnd.choice([12.5, 20, 37.75, 0.3, -10])
        log.append({'id': f'f{j}', 'date': f.isoformat(), 'amount': a})
    pro = {'on': True, 'g': [], 'q': {'on': True, 'a': round(inc * .45)}} if rnd.random() < .3 else None
    return {'cur': cur, 'lang': 'es', 'salary': inc, 'essentials': ess, 'debts': debts, 'budget': budget, 'method': 'snowball', 'payday': P, 'payments': pays,
            'fund': {'balance': 500000 * k, 'monthly': fm, 'log': log}, 'yearly': yearly, 'pro': pro, '_hoy': hoy.isoformat(), '_hora': '12:00'}


def money_py(n, cur):   # money() de la app: Math.round y comas
    return cur + f"{rjs(n):,}"


def main():
    res = {'estados': 0, 'grupos': {}, 'ejemplos': {}, 'errores_consola': []}
    G = res['grupos']; E = res['ejemplos']

    def marca(g, ok, ej=None):
        c = G.setdefault(g, {'casos': 0, 'fallan': 0}); c['casos'] += 1
        if not ok:
            c['fallan'] += 1
            if ej is not None and len(E.setdefault(g, [])) < 6: E[g].append(ej)

    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=os.environ.get('CHROME'))
        ctx = b.new_context(timezone_id='America/Costa_Rica', locale='es-CR', viewport={'width': 390, 'height': 900})
        pg = ctx.new_page(); errs = []
        pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None); pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.clock.set_fixed_time('2026-10-28T12:00:00' + CR); pg.goto('file://' + os.path.abspath(APP)); pg.wait_for_timeout(400)
        T = pg.evaluate(TXT)

        def poner(st, hora=None):
            pg.clock.set_fixed_time(f"{st['_hoy']}T{hora or st['_hora']}:00{CR}")
            pg.evaluate(SETUP, [st]); return pg.evaluate(LEER)

        # ---------- al azar ----------
        for i in range(N):
            st = estado(i); hoy = D.fromisoformat(st['_hoy']); n0 = len(errs)
            A = poner(st)
            ye = yr_esperado(st['yearly'], hoy); p = A['p']
            marca('regla_6t2_azar', A['p']['yr'] == ye and A['free'] == p['inc'] - p['ess'] - p['debt'] - p['fund'] - ye and
                  (A['mesYr'] == ('−' + money_py(ye, st['cur'])) if ye > 0 and p['ess'] > 0 else True) and (A['q'] is None or A['q']['y1'] + A['q']['y2'] == ye),
                  {'i': i, 'hoy': st['_hoy'], 'yearly': st['yearly'], 'app_yr': A['p']['yr'], 'esperado': ye, 'mesYr': A['mesYr']})
            num = lambda x: int(x.replace('−', '').replace(st['cur'], '').replace(',', ''))
            fm, Af = p['fund'], A['A']
            filas_f = [r for r in A['filasMes'] if r['t'] == T['fund']]
            filas_d = [r for r in A['filasMes'] if r['t'] == T['debts']]
            # 6t.1, ahorro: dos filas solo si fm > 0 y 0 < A < fm − 0,5; a = mín(A, fm)
            if fm > 0 and 0 < Af < fm - .5:
                a = min(Af, fm); s2 = pg.evaluate(MONEY, [a, fm - rjs(a), fm])
                if a < .5: marca('borde_ahorro_casi_cero', False, {'i': i, 'A': Af, 'fm': fm, 'fila_apartado': s2[0]})
                ok = (len(filas_f) == 2 and filas_f[0]['ok'] and filas_f[0]['sub'] == T['fund_done'] and filas_f[1]['sub'] == T['fund_to'] and not filas_f[1]['ok']
                      and num(filas_f[0]['amt']) == rjs(a) and num(filas_f[1]['amt']) == fm - rjs(a) and num(filas_f[0]['amt']) + num(filas_f[1]['amt']) == num(s2[2]))
                marca('regla_6t1_pantalla', ok, {'i': i, 'caso': 'ahorro a medias', 'A': Af, 'fm': fm, 'filas': filas_f})
            elif fm > 0:
                marca('regla_6t1_pantalla', len(filas_f) == 1, {'i': i, 'caso': 'ahorro en una fila', 'A': Af, 'fm': fm, 'filas': filas_f})
            else:   # fm = 0 (aclarado en 2ff39a4): una fila sin monto, «Apartado ✓» si A > 0, si no «Por apartar, lo que puedas»
                marca('regla_6t1_pantalla', len(filas_f) == 1 and filas_f[0]['sub'] == (T['fund_done'] if Af > 0 else T['fund_any']),
                      {'i': i, 'caso': 'ahorro al mes 0', 'A': Af, 'filas': filas_f})
            # 6t.1, deudas (solo con deudas con saldo)
            Dd = p['plan']
            pend = sum(x['amount'] for x in A['filas'] if not x['paid'])
            filas_pagado = sum(x['paidTotal'] + x['part'] for x in A['filas'])
            limpio = not any(x['gone'] for x in A['filas']) and not any(x['paid'] and x['plan'] is not None and x['paidTotal'] > x['plan'] for x in A['filas'])   # sin deudas quitadas ni pagos de más
            # ¿las filas de «Pagos de este mes» suman D (lo pagado de cada fila, hasta su parte, más lo que falta)?
            suma = sum(min(x['paidTotal'] + x['part'], x['plan'] if x['plan'] is not None else x['paidTotal']) if x['paid'] else x['amount'] + x['part'] for x in A['filas'])
            if p['live'] and p['debt'] > 0:
                Pp = p['paid'] if REGLA_DEUDAS == 'spec' else A['Pmes']
                ej = {'i': i, 'regla': REGLA_DEUDAS, 'hoy': st['_hoy'], 'dia_pago': st['payday'], 'L': A['L'], 'D': Dd, 'P': Pp, 'falta_en_pagos_del_mes': pend,
                      'pagado_en_el_mes': filas_pagado, 'pagos': [(x['debt'], x['date'], x['total']) for x in st['payments']]}
                if 0 < Pp < Dd and not A['debtsDone']:
                    pp = min(Pp, Dd)
                    ok = (len(filas_d) == 2 and filas_d[0]['ok'] and filas_d[0]['sub'] == T['paid'] and filas_d[1]['sub'] == T['to_pay']
                          and num(filas_d[0]['amt']) == rjs(pp) and num(filas_d[1]['amt']) == Dd - rjs(pp))
                    marca('regla_6t1_pantalla', ok, {'i': i, 'caso': 'deudas a medias', 'P': Pp, 'D': Dd, 'filas': filas_d})
                    if filas_pagado <= Dd:
                        ej['por_pagar_6t1'] = Dd - pp
                        marca('borde_deudas', Dd - pp == pend, ej)
                        if limpio: marca('borde_deudas_limpio_dia1' if st['payday'] == 1 else 'borde_deudas_limpio_otro_dia', Dd - pp == pend, ej)
                        if limpio and suma == Dd: marca('borde_deudas_limpio_filas_suman_D', Dd - pp == pend, ej)
                else:
                    marca('regla_6t1_pantalla', len(filas_d) == 1, {'i': i, 'caso': 'deudas en una fila', 'P': Pp, 'D': Dd, 'filas': filas_d})
                    if limpio and Pp == 0 and filas_pagado > 0 and not A['debtsDone']:
                        marca('borde_deudas_P0_con_pagos_del_mes', False, ej)
                # dato, no decide
                marca('dato_filas_suman_D', suma == Dd, {'i': i, 'D': Dd, 'suma_filas': suma, 'falta': pend, 'filas': A['filas']})
                if limpio: marca('dato_filas_suman_D_limpio', suma == Dd, {'i': i, 'D': Dd, 'suma_filas': suma, 'falta': pend, 'filas': A['filas']})
            if len(errs) > n0: res['errores_consola'].append({'i': i, 'e': errs[n0:][:3]})
            res['estados'] += 1

        # ---------- fijos por la pantalla ----------
        def demo(fecha, hora='12:00'):
            pg.clock.set_fixed_time(f'{fecha}T{hora}:00{CR}')
            pg.evaluate("()=>{loadDemo('base');S.tips={today:true,debts:true,money:true,savings:true,progress:true};S.toured=true;S.lang='es';"
                        "S.pro={on:true,g:[],q:{on:true,a:Math.round(S.salary*0.45)}};save(true);tab='savings';render(true);}")
            pg.wait_for_timeout(300); return pg.evaluate(LEER)

        def tocar(texto, gid='y3'):
            pg.evaluate(f"()=>shYearlyView('{gid}')"); pg.wait_for_timeout(500)
            pg.locator('#sheetBody button', has_text=texto).first.click(); pg.wait_for_timeout(500)
            pg.evaluate("()=>{closeSheet(true);tab='savings';render(true);}"); pg.wait_for_timeout(300)
            return pg.evaluate(LEER)

        a0 = demo('2026-10-28'); a1 = tocar('Ya lo pagué')
        R = {'antes': {k: a0[k] for k in ('mesYr', 'caja', 'free', 'q')}, 'despues': {k: a1[k] for k in ('mesYr', 'caja', 'free', 'q')}}
        R['paid'] = pg.evaluate("()=>S.yearly.find(y=>y.id==='y3').paid")
        ok = (a0['p']['yr'] == 28708 and a1['p']['yr'] == 18708 and a1['free'] - a0['free'] == 10000 and a1['mesYr'] == '−₡18,708' and a1['caja'] == '₡18,708'
              and a1['q'] is not None and a1['q']['y1'] + a1['q']['y2'] == 18708)
        marca('regla_6t2_fijos', ok, {'caso': 'ejemplo del spec, 28 oct 2026', **R})
        # 31 dic 23:59 y 1 ene 00:00, con el pago del 28 oct guardado
        S_json = pg.evaluate("()=>JSON.stringify(S)")
        for fecha, hora, esp in (('2026-12-31', '23:59', 18708), ('2027-01-01', '00:00', 28708), ('2027-06-15', '12:00', 28708)):
            pg.clock.set_fixed_time(f'{fecha}T{hora}:00{CR}')
            pg.evaluate("(j)=>{S=JSON.parse(j);save(true);render(true);}", S_json); pg.wait_for_timeout(200)
            yr = pg.evaluate("()=>monthParts().yr")
            marca('regla_6t2_fijos', yr == esp, {'caso': f'{fecha} {hora}', 'yr': yr, 'esperado': esp})
        # «Todavía no lo pagué» lo devuelve en el acto (28 oct)
        demo('2026-10-28'); tocar('Ya lo pagué'); a2 = tocar('Todavía no lo pagué')
        marca('regla_6t2_fijos', a2['p']['yr'] == 28708 and a2['mesYr'] == '−₡28,708', {'caso': 'Todavía no lo pagué', 'yr': a2['p']['yr'], 'mesYr': a2['mesYr']})
        # febrero de un año bisiesto: pagado el 10 feb 2028, mes de cobro 2 → resta 0 el 29 feb 2028 y vuelve el 1 mar 2028
        for fecha, hora, esp in (('2028-02-29', '23:59', 0), ('2028-03-01', '00:00', 1208)):
            st = {'cur': '₡', 'lang': 'es', 'salary': 650000, 'essentials': 300000, 'debts': [], 'budget': 0, 'method': 'snowball', 'payday': 15, 'payments': [],
                  'fund': {'balance': 0, 'monthly': 0, 'log': []}, 'yearly': [{'id': 'r', 'name': 'Riteve', 'amount': 14500, 'month': 2, 'paid': '2028-02-10'}], 'pro': None,
                  '_hoy': fecha, '_hora': hora}
            A = poner(st)
            marca('regla_6t2_fijos', A['p']['yr'] == esp, {'caso': f'bisiesto {fecha} {hora}', 'yr': A['p']['yr'], 'esperado': esp})
        # pagado el último día de su mes de cobro: vuelve al día siguiente
        for fecha, esp in (('2026-12-31', 0), ('2027-01-01', 10000)):
            st = {'cur': '₡', 'lang': 'es', 'salary': 650000, 'essentials': 300000, 'debts': [], 'budget': 0, 'method': 'snowball', 'payday': 1, 'payments': [],
                  'fund': {'balance': 0, 'monthly': 0, 'log': []}, 'yearly': [{'id': 'g', 'name': 'Regalos', 'amount': 120000, 'month': 12, 'paid': '2026-12-31'}], 'pro': None,
                  '_hoy': fecha, '_hora': '00:00' if fecha.endswith('01') else '23:59'}
            A = poner(st)
            marca('regla_6t2_fijos', A['p']['yr'] == esp, {'caso': f'pagado el 31 dic, hoy {fecha}', 'yr': A['p']['yr'], 'esperado': esp})

        # ---------- borde: pagado tarde ----------
        # Regalos de diciembre (₡120,000) pagado el 1 ene 2027 (un día tarde, el cobro de dic 2026). ¿Cuántos meses de 2027 se aparta para dic 2027?
        meses = []
        for m in range(1, 13):
            fecha = f'2027-{m:02d}-15'
            st = {'cur': '₡', 'lang': 'es', 'salary': 650000, 'essentials': 300000, 'debts': [], 'budget': 0, 'method': 'snowball', 'payday': 1, 'payments': [],
                  'fund': {'balance': 0, 'monthly': 0, 'log': []}, 'yearly': [{'id': 'g', 'name': 'Regalos', 'amount': 120000, 'month': 12, 'paid': '2027-01-01'}], 'pro': None,
                  '_hoy': fecha, '_hora': '12:00'}
            meses.append(poner(st)['p']['yr'])
        apartado = sum(meses)
        marca('regla_6t2b_gracia', apartado == 120000, {'caso': 'Regalos de diciembre ₡120,000 pagado el 1 ene 2027 (cobro de dic 2026, un día tarde)',
                                                  'resta_cada_mes_2027': meses, 'apartado_para_dic_2027': apartado, 'hoja': None})
        meses2 = []
        for m in list(range(4, 13)) + [1, 2, 3]:
            fecha = f'{2026 if m >= 4 else 2027}-{m:02d}-10'
            st2 = dict(st, yearly=[{'id': 'r', 'name': 'Riteve', 'amount': 14500, 'month': 3, 'paid': '2026-04-02'}], _hoy=fecha)
            meses2.append(poner(st2)['p']['yr'])
        marca('regla_6t2b_gracia', sum(meses2) == 12 * 1208, {'caso': 'Riteve ₡14,500 (marzo) anotado el 2 abr 2026: abr 2026 a mar 2027', 'resta_cada_mes': meses2, 'apartado_para_mar_2027': sum(meses2)})
        meses3 = []
        for m in range(1, 13):
            st3 = dict(st, yearly=[{'id': 'g', 'name': 'Regalos', 'amount': 120000, 'month': 12, 'paid': '2027-01-01', 'next': 1}], _hoy=f'2027-{m:02d}-15')
            meses3.append(poner(st3)['p']['yr'])
        marca('regla_6t2b_gracia', sum(meses3) == 0, {'caso': 'Regalos marcado el 1 ene 2027 eligiendo «El próximo» (next = 1): resta 0 todo 2027', 'resta_cada_mes': meses3})
        st['_hoy'] = '2027-01-01'; poner(st)
        pg.evaluate("()=>shYearlyView('g')"); pg.wait_for_timeout(500)
        E.setdefault('borde_tarde_hoja', []).append(pg.evaluate("()=>document.querySelector('#sheetBody .hint').textContent"))
        pg.evaluate("()=>closeSheet(true)")

        # ---------- borde: vuelve el día 1 en medio del período de pago ----------
        for P in (15, 30):
            fr = []
            for fecha, hora in (('2026-12-31', '23:59'), ('2027-01-01', '00:01')):
                st = {'cur': '₡', 'lang': 'es', 'salary': 650000, 'essentials': 300000, 'debts': [], 'budget': 0, 'method': 'snowball', 'payday': P, 'payments': [],
                      'fund': {'balance': 0, 'monthly': 0, 'log': []}, 'yearly': [{'id': 'g', 'name': 'Regalos', 'amount': 120000, 'month': 12, 'paid': '2026-12-10'}], 'pro': None,
                      '_hoy': fecha, '_hora': hora}
                A = poner(st); fr.append({'hoy': fecha + ' ' + hora, 'L': A['L'], 'free': A['free'], 'yr': A['p']['yr']})
            marca('borde_mes', fr[0]['L'] != fr[1]['L'] or fr[0]['free'] == fr[1]['free'], {'dia_pago': P, 'lecturas': fr})
        b.close()
    res['errores_consola'] = res['errores_consola'][:5]
    print(json.dumps(res, ensure_ascii=False, indent=1, default=str))
    falla = any(G[g]['fallan'] for g in G if g.startswith('regla_'))
    sys.exit(1 if falla else 0)


main()
