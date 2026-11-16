# Prueba del revisor, borrador v7.67 «¿Ya pagaste?», versión 5 (6eab8d6). 21 oct. Solo lee la app: corre funciones de la v7.66 en Chromium.
# Uso: APP_HTML=/ruta/app/index.html CHROME=/ruta/chrome python3 -I sondas_v5.py [N]   (N = estados al azar de A; 120 si no se dice)
# La app original no se toca; la copia que imita M1 (para C) va a una carpeta temporal.
# A · R2 y la regla de P1 en general. P1 (el plan de noviembre desde el fin de octubre) en seis variantes, contra el oráculo
#     (anotar con «Ya pagué», con la hoja sin tocar, cada fila sin pagar de octubre, y leer las filas del 1 de noviembre):
#       c   = el interés que falta como monthEnd: cents(F1·tasa/1200) − anotado (lo de la v4)
#       h   = como la hoja (lo que dice la v5): estInterest(F1) − anotado, a céntimos
#       r   = la otra lectura de la frase: redondear (F1·tasa/1200 − anotado) a colones
#       hoja= lo que guarda la hoja de verdad: payInt (con su tope «no más que lo que queda del pago») y el capital no pasa del saldo (payConfirm)
#       hs  = hoja, y la deuda SIN fila este mes con su saldo de hoy (lo que la app usa el día 1), no con el interés sumado como monthEnd
#       hsr = hs, y el reparto de noviembre como monthPayments: el pago al mes redondeado (Math.round) y el interés ya anotado de noviembre en 0
#     Estados al azar CON pagos en octubre (a medias, con intereses escritos con céntimos, filas pagadas), en colones y en dólares,
#     con pólizas, tarjetas cuyo mínimo no cubre el interés y el modo «covered» (un pago de antes del plan que cubre el mes).
# B · R3 («pagada»): qué filas y qué rows.done da monthPayments() con un pago de antes del plan que cubre el mes (modo covered).
# C · 4B sin puerta: E3 con la 1 B y la 4B; el 30 se anota el Préstamo de noviembre, el 31 la Visa de octubre, y la Visa de noviembre
#     se anota recién el 1 (la tarjeta ya se contestó). Contra E15 (la Visa de noviembre el 31) y contra el oráculo (cada cosa en su día).
import os, sys, json, random, tempfile
from playwright.sync_api import sync_playwright
APP = os.environ.get('APP_HTML')
if not APP or not os.path.isfile(APP): sys.exit('Falta APP_HTML')
NAZAR = int(sys.argv[1]) if len(sys.argv) > 1 else 120
src = open(APP, encoding='utf-8').read()
ADEL = "function ADEL(d,ym){return S.payments.filter(p=>p.debt===d.id&&!p.extra&&p.date.slice(0,7)>ym).reduce((t,p)=>t+principalOf(p),0);}"
PM1 = [("const start=debts.map((d,i)=>({...d,balance:cents(d.balance+own[i].reduce((t,p)=>t+principalOf(p),0)),xc:xcOf(d,ym)}))",
        "const start=debts.map((d,i)=>({...d,balance:cents(d.balance+own[i].reduce((t,p)=>t+principalOf(p),0)+ADEL(d,ym)),xc:xcOf(d,ym)}))"),
       ("function monthBase(ds){return ds.map(d=>({...d,balance:cents(d.balance+monthRegular(d).reduce((t,p)=>t+principalOf(p),0)),xc:xcOf(d)}));}",
        ADEL + "function monthBase(ds){return ds.map(d=>({...d,balance:cents(d.balance+monthRegular(d).reduce((t,p)=>t+principalOf(p),0)+ADEL(d,localISO().slice(0,7))),xc:xcOf(d)}));}"),
       ("st=debts.map(d=>({...d,balance:cents(d.balance+own(d).reduce((t,p)=>t+principalOf(p),0))}))",
        "st=debts.map(d=>({...d,balance:cents(d.balance+own(d).reduce((t,p)=>t+principalOf(p),0)+ADEL(d,ym))}))"),
       ("const x=row[d.id];if(x&&x.paid)return d.balance;", "const x=row[d.id];if(x&&x.paid)return cents(d.balance+ADEL(d,ym));"),
       ("if(!x)return cents(d.balance+pi);", "if(!x)return cents(d.balance+ADEL(d,ym)+pi);"),
       ("return x.clears?0:cents(Math.max(0,d.balance-(a-pi-pf)));", "return x.clears?0:cents(Math.max(0,d.balance+ADEL(d,ym)-(a-pi-pf)));"),
       ("if(!S.payments.some(p=>p.date.startsWith(ym)))return null;", "")]
s = src
for a, c in PM1:
    assert src.count(a) == 1, a[:50]
    s = s.replace(a, c)
tmp = tempfile.mkdtemp(); os.makedirs(f'{tmp}/m1')
open(f'{tmp}/m1/index.html', 'w', encoding='utf-8').write(s)
URL = {'app': 'file://' + os.path.abspath(APP), 'm1': 'file://' + f'{tmp}/m1/index.html'}
CR = '-06:00'
SETUP = """([debts,budget,method,payday,cur,pays])=>{S.lang='es';S.cur=cur;S.onboarded=true;S.toured=true;S.planDone=true;S.demo=undefined;S.debts=debts.map(d=>({...d}));
  S.budget=budget;S.method=method;S.payday=payday;S.salary=cur==='₡'?650000:1300;S.essentials=cur==='₡'?300000:600;S.fund={balance:0,monthly:0,log:[]};S.yearly=[];S.payments=(pays||[]).map(p=>({...p}));S.aguinaldo=0;save(true);render(true);return true;}"""
LEER = """()=>{const mp=monthPayments(),R=simulate(S.debts,S.budget,S.method),e=planEndQ(S.debts,S.budget,S.method,R,mp);
  return {filas:mp.map(x=>[x.d.name,x.amount,!!x.paid,x.part||0,!!x.d.gone]),hechas:[...mp.done].map(id=>(S.debts.find(d=>d.id===id)||{name:id}).name),
   terminas:e?[e.m,e.sh,monthShort(e.m,e.sh)]:null,saldos:S.debts.map(d=>[d.name,d.balance]),
   pagos:S.payments.map(p=>[(S.debts.find(d=>d.id===p.debt)||{name:p.debt}).name,p.date,p.total,p.interest,p.ins])};}"""
P1V = """(v)=>{const ym=localISO().slice(0,7),mp=monthPayments(),F1=monthBase(S.debts),row={},rc=x=>(S.cur||'₡')==='₡'?Math.round(x):cents(x);let nolog=0;
  mp.forEach(x=>{if(!x.d.gone)row[x.d.id]=x;});
  const ends=S.debts.map((d,i)=>{const regs=monthRegular(d,ym),rec=cents(regs.reduce((t,p)=>t+(+p.interest||0),0)),x=row[d.id];if(x&&x.paid)return d.balance;
    const F=Math.max(F1[i].balance,0),full=F*d.apr/1200,vivo=d.balance>.005||F1[i].balance>.005;
    let pi=0;if(vivo){pi=v==='c'?Math.max(0,cents(cents(full)-rec)):v==='r'?Math.max(0,rc(full-rec)):Math.max(0,cents(estInterest(F,d.apr,S.cur)-rec));}
    if(!x)return (v==='hs'||v==='hsr')?d.balance:cents(d.balance+pi);
    const a=x.amount,pf=insLeft(d,ym);
    if(v!=='hoja'&&v!=='hs'&&v!=='hsr')return x.clears?0:cents(Math.max(0,d.balance-(a-pi-pf)));
    const ty=debtType(d),ins=ty==='loan'?insLeft(d,ym):0,field=ty==='cuotas'?0:payInt(d,a,ins,ym).field,pr=a-field-ins;if(pr<0||a<=0){nolog++;return d.balance;}
    return cents(Math.max(0,d.balance-Math.min(pr,d.balance)));});
  const sp=monthSplit(S.debts.map((d,i)=>({...d,balance:ends[i],xc:0})),v==='hsr'?Math.max(0,Math.round(S.budget)):S.budget,S.method,v==='hsr'?S.debts.map(()=>0):undefined);
  return {filas:S.debts.map((d,i)=>[d.name,sp.amount[i]]).filter(x=>x[1]>0),fin:S.debts.map((d,i)=>[d.name,ends[i]]),nolog};}"""
PAGAR = """([name,amount,intx])=>{const d=S.debts.find(x=>x.name===name);const n0=S.payments.length;shPay(d.id,amount);if(intx!=null&&$('pInt'))$('pInt').value=String(intx);
  const f=[num('pTotal'),$('pInt')?num('pInt'):null,$('pIns')?num('pIns'):null,$('pDate').value];payConfirm(d.id);
  const ok=S.payments.length>n0,p=S.payments[S.payments.length-1];if(!ok)closeSheet(true);return {hoja:f,guardado:ok?[p.date,p.total,p.interest,p.ins]:null,saldo:d.balance};}"""
ADELANTAR = """([name,amount,ym])=>{const d=S.debts.find(x=>x.name===name),ins=debtType(d)==='loan'?insLeft(d,ym):0,pi=payInt(d,amount,ins,ym),i=pi.field,pr=amount-i-ins,k=Math.min(pr,d.balance);
  const rec={id:uid(),debt:d.id,date:ym+'-01',total:amount,interest:cents(i+pr-k),ins};S.payments.push(rec);d.balance=cents(Math.max(0,d.balance-k));save(true);render(true);
  return {hoja_intereses:pi.field,guardado:[rec.date,rec.total,rec.interest,rec.ins],saldo:d.balance};}"""
res = {}
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME'))
    def nuevo(url, debts, budget, method, payday, cur='₡', pays=None, f0='2026-10-01'):
        ctx = b.new_context(locale='es-CR', timezone_id='America/Costa_Rica'); pg = ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.clock.set_fixed_time(f0 + 'T10:00:00' + CR); pg.goto(url); pg.wait_for_timeout(250)
        pg.evaluate(SETUP, [debts, budget, method, payday, cur, pays or []]); return ctx, pg, errs
    def dia(pg, f): pg.clock.set_fixed_time(f + 'T10:00:00' + CR); pg.evaluate('()=>render(true)'); pg.wait_for_timeout(40)
    def filas(pg): return [r for r in pg.evaluate(LEER)['filas'] if not r[2] and not r[4]]
    def fila(pg, name): return next((r[1] for r in filas(pg) if r[0] == name), None)
    def pagar(pg, f, name, amount=None, intx=None):
        dia(pg, f)
        if amount is None: amount = fila(pg, name)
        r = pg.evaluate(PAGAR, [name, amount, intx]); pg.wait_for_timeout(330); return r
    def adel(pg, name, amount, ym): return pg.evaluate(ADELANTAR, [name, amount, ym])
    key = lambda L: sorted([[x[0], x[1]] for x in L])

    # A · P1 en sus cuatro variantes contra el oráculo
    rnd = random.Random(76705); estados = []; R = {'estados': 0, 'errores_consola': 0, 'oraculo_no_pudo_anotar': 0}
    for v in ('c', 'h', 'r', 'hoja', 'hs', 'hsr'): R['igual_' + v] = 0; R['distinto_' + v] = []
    for n in range(NAZAR):
        cur = '$' if rnd.random() < .25 else '₡'; esc = 1 if cur == '₡' else 1 / 500
        k = rnd.choice([1, 2, 2, 3, 3]); debts = []; modo = rnd.choices(['normal', 'tope', 'covered'], [70, 15, 15])[0]
        for j in range(k):
            loan = rnd.random() < .45
            bal = round(rnd.uniform(15000, 1500000) * esc + rnd.choice([0, .4, .55, .25, .5]), 2)
            apr = rnd.choice([12, 18.5, 24, 29.9, 36, 40, 47.5, 51.51]) if not loan else rnd.choice([9.5, 14, 18, 24, 27.75])
            mn = max(round(5000 * esc, 2), round(bal * rnd.uniform(.03, .1), 2 if cur == '$' else 0))
            if modo == 'tope' and j == 0 and not loan: apr = 51.51; mn = round(bal * rnd.uniform(.025, .04), 2 if cur == '$' else 0)
            debts.append({'id': f'd{j}', 'name': f'{"Préstamo" if loan else "Tarjeta"} {j}', 'type': 'loan' if loan else 'card', 'balance': bal, 'apr': apr, 'min': mn,
                          'due': rnd.randint(1, 28), 'ins': (rnd.choice([0, 0, 1500 * esc, round(4250.5 * esc, 2)]) if loan else 0)})
        budget = round(sum(d['min'] + d['ins'] for d in debts) + rnd.choice([0, 5000, 20000, 60000, 150000]) * esc, 2 if cur == '$' else 0)
        meth = rnd.choice(['snowball', 'avalanche']); payday = rnd.randint(1, 31); hoy = f'2026-10-{rnd.randint(20, 28):02d}'
        pays = []
        if modo == 'covered': pays = [{'id': 'pre1', 'debt': 'onb1', 'date': '2026-10-03', 'total': budget, 'interest': 0, 'ins': 0, 'pre': 1, 'name': 'Mi deuda'}]
        plan_oct = [(d['name'], rnd.choices(['nada', 'media', 'media_int', 'entera'], [40, 20, 25, 15])[0], rnd.randint(2, 18)) for d in debts]
        uno = {'modo': modo, 'cur': cur, 'debts': debts, 'budget': budget, 'method': meth, 'payday': payday, 'hoy': hoy, 'octubre': plan_oct, 'pagos_previos': pays}
        ctx, pg, errs = nuevo(URL['app'], debts, budget, meth, payday, cur, pays)
        previos = []
        for name, que, d0 in plan_oct:
            if que == 'nada': continue
            f = f'2026-10-{d0:02d}'; dia(pg, f); a = fila(pg, name)
            if not a: continue
            if que == 'entera': previos.append([name, que, pagar(pg, f, name, a)]); continue
            part = round(a * rnd.uniform(.25, .75), 2 if cur == '$' else 0)
            if que == 'media': previos.append([name, que, pagar(pg, f, name, part)]); continue
            r0 = pg.evaluate("([name,amount])=>{const d=S.debts.find(x=>x.name===name),ty=debtType(d),ym=localISO().slice(0,7);return ty==='cuotas'?0:payInt(d,amount,ty==='loan'?insLeft(d,ym):0,ym).field;}", [name, part])
            intx = round(max(0, r0 - rnd.choice([.37, .5, .25, 1.75, 0.13])), 2)
            previos.append([name, que, pagar(pg, f, name, part, intx)])
        dia(pg, hoy); v1 = {v: pg.evaluate(P1V, v) for v in ('c', 'h', 'r', 'hoja', 'hs', 'hsr')}
        oct_ = [(r[0], r[1]) for r in filas(pg)]; log = [pagar(pg, hoy, nm, am) for nm, am in oct_]
        R['oraculo_no_pudo_anotar'] += sum(1 for x in log if x['guardado'] is None)
        dia(pg, '2026-11-01'); nov = [[r[0], r[1]] for r in filas(pg)]; saldos_nov = pg.evaluate(LEER)['saldos']; ctx.close()
        uno.update({'previos': previos, 'filas_oct_hoy': oct_, 'oraculo_anotado': log, 'oraculo_1_nov': nov, 'saldos_1_nov': saldos_nov, 'P1': v1, 'errores': errs})
        R['estados'] += 1; R['errores_consola'] += len(errs)
        for v in ('c', 'h', 'r', 'hoja', 'hs', 'hsr'):
            ok = key(v1[v]['filas']) == key(nov); uno['ok_' + v] = ok
            R['igual_' + v] += ok
            if not ok: R['distinto_' + v].append(n)
        uno['fin_hoja_igual_saldos_1_nov'] = v1['hoja']['fin'] == saldos_nov
        estados.append(uno)
    R['fin_hoja_igual_saldos_1_nov'] = sum(1 for u in estados if u['fin_hoja_igual_saldos_1_nov'])
    R['por_modo'] = {m: {'estados': sum(1 for u in estados if u['modo'] == m), **{v: sum(1 for u in estados if u['modo'] == m and u['ok_' + v]) for v in ('c', 'h', 'r', 'hoja', 'hs', 'hsr')}} for m in ('normal', 'tope', 'covered')}
    R['por_moneda'] = {c: {'estados': sum(1 for u in estados if u['cur'] == c), **{v: sum(1 for u in estados if u['cur'] == c and u['ok_' + v]) for v in ('c', 'h', 'r', 'hoja', 'hs', 'hsr')}} for c in ('₡', '$')}
    res['A_resumen'] = R; res['A_estados'] = estados

    # A2 · casos fijos: (a) E13 con un pago a medias el 10 con ₡300.40 de intereses escritos; (b) el tope: una tarjeta al 51.51 % con un mínimo que no cubre el interés
    #      y un préstamo con un saldo entre los dos fines de mes, con bola de nieve; (c) covered: E3 con un pago de antes del plan de ₡80,000 el 3
    E13 = [{'id': 'd0', 'name': 'Tarjeta 0', 'type': 'card', 'balance': 31394.59, 'apr': 29.9, 'min': 5000, 'due': 13, 'ins': 0},
           {'id': 'd1', 'name': 'Préstamo 1', 'type': 'loan', 'balance': 684614.72, 'apr': 27.75, 'min': 46135, 'due': 6, 'ins': 0}]
    fijos = {}
    for etq, debts, budget, meth, prev, hoy, pays in (
            ('E13_sin_pagos', E13, 71135, 'avalanche', [], '2026-10-27', []),
            ('E13_tarjeta_a_medias_300.40', E13, 71135, 'avalanche', [('Tarjeta 0', 3000, 300.40, '2026-10-10')], '2026-10-27', []),
            ('tope_bola_de_nieve', [{'id': 's', 'name': 'Tienda', 'type': 'card', 'balance': 20000, 'apr': 24, 'min': 5000, 'due': 8, 'ins': 0},
                                    {'id': 'm', 'name': 'Micro', 'type': 'card', 'balance': 1034847.18, 'apr': 51.51, 'min': 41454, 'due': 10, 'ins': 0},
                                    {'id': 'q', 'name': 'Préstamo', 'type': 'loan', 'balance': 1067488, 'apr': 18, 'min': 30000, 'due': 12, 'ins': 0}], 91854, 'snowball', [], '2026-10-27', []),
            ('covered_visa_43000', [{'id': 'v1', 'name': 'Visa', 'type': 'card', 'balance': 43000, 'apr': 40, 'min': 10000, 'due': 15, 'ins': 0},
                            {'id': 'p1', 'name': 'Préstamo', 'type': 'loan', 'balance': 800000, 'apr': 24, 'min': 35000, 'due': 5, 'ins': 0}], 80000, 'snowball', [], '2026-10-30',
             [{'id': 'pre1', 'debt': 'onb1', 'date': '2026-10-03', 'total': 80000, 'interest': 0, 'ins': 0, 'pre': 1, 'name': 'Mi deuda'}]),
            ('covered_E3', [{'id': 'v1', 'name': 'Visa', 'type': 'card', 'balance': 60000, 'apr': 40, 'min': 10000, 'due': 15, 'ins': 0},
                            {'id': 'p1', 'name': 'Préstamo', 'type': 'loan', 'balance': 800000, 'apr': 24, 'min': 35000, 'due': 5, 'ins': 0}], 80000, 'snowball', [], '2026-10-30',
             [{'id': 'pre1', 'debt': 'onb1', 'date': '2026-10-03', 'total': 80000, 'interest': 0, 'ins': 0, 'pre': 1, 'name': 'Mi deuda'}])):
        ctx, pg, errs = nuevo(URL['app'], debts, budget, meth, 30, '₡', pays)
        pv = [pagar(pg, f, nm, am, ix) for nm, am, ix, f in prev]
        dia(pg, hoy); leer_hoy = pg.evaluate(LEER); v1 = {v: pg.evaluate(P1V, v) for v in ('c', 'h', 'r', 'hoja', 'hs', 'hsr')}
        oct_ = [(r[0], r[1]) for r in filas(pg)]; log = [pagar(pg, hoy, nm, am) for nm, am in oct_]
        dia(pg, '2026-11-01'); l1 = pg.evaluate(LEER); nov = [[r[0], r[1]] for r in l1['filas'] if not r[2] and not r[4]]
        fijos[etq] = {'previos': pv, 'hoy': leer_hoy, 'P1': v1, 'oraculo_anotado': log, '1_nov': l1, 'oraculo_1_nov': nov,
                      'iguales': {v: key(v1[v]['filas']) == key(nov) for v in v1}, 'errores': errs}; ctx.close()
    res['A2_fijos'] = fijos

    # C · 4B sin puerta (M1 emulado). E3: Visa ₡60,000 vence el 15 (sin anotar), Préstamo vence el 5 (anotado el 5), día 30, 1 B
    E3 = [{'id': 'v1', 'name': 'Visa', 'type': 'card', 'balance': 60000, 'apr': 40, 'min': 10000, 'due': 15, 'ins': 0},
          {'id': 'p1', 'name': 'Préstamo', 'type': 'loan', 'balance': 800000, 'apr': 24, 'min': 35000, 'due': 5, 'ins': 0}]
    c = {}
    for etq in ('E15_visa_nov_el_31', 'sin_puerta_visa_nov_el_1'):
        ctx, pg, errs = nuevo(URL['m1'], E3, 80000, 'snowball', 30); pagar(pg, '2026-10-05', 'Préstamo'); dia(pg, '2026-10-30')
        # la tarjeta de la 4B: como la 4A (la Visa con el saldo de hoy), la Visa de noviembre con candado
        tar = dict(pg.evaluate("""()=>{const mp=monthPayments(),ym=localISO().slice(0,7),F1=monthBase(S.debts),row={};mp.forEach(x=>{if(!x.d.gone)row[x.d.id]=x;});
          const ends=S.debts.map((d,i)=>{const x=row[d.id];if(!x||x.paid)return d.balance;if(d.name==='Visa')return d.balance;const regs=monthRegular(d,ym),rec=cents(regs.reduce((t,p)=>t+(+p.interest||0),0));
            const pi=Math.max(0,cents(estInterest(Math.max(F1[i].balance,0),d.apr,S.cur)-rec));return x.clears?0:cents(Math.max(0,d.balance-(x.amount-pi-insLeft(d,ym))));});
          const sp=monthSplit(S.debts.map((d,i)=>({...d,balance:ends[i],xc:0})),S.budget,S.method);return S.debts.map((d,i)=>[d.name,sp.amount[i]]).filter(x=>x[1]>0);}"""))
        p_nov = adel(pg, 'Préstamo', tar['Préstamo'], '2026-11')
        v_oct = pagar(pg, '2026-10-31', 'Visa')
        pasos = {'tarjeta_30_oct': tar, 'prestamo_nov_el_30': p_nov, 'visa_oct_el_31': v_oct}
        if etq.startswith('E15'):
            dia(pg, '2026-10-31'); v = pg.evaluate(P1V, 'h'); vn = dict(v['filas'])['Visa']; pasos['visa_nov_el_31'] = adel(pg, 'Visa', vn, '2026-11'); pasos['P1_31'] = v
        dia(pg, '2026-11-01'); pasos['filas_1_nov'] = pg.evaluate(LEER)['filas']
        for nm, am in [(r[0], r[1]) for r in filas(pg)]: pasos.setdefault('anotado_1_nov', []).append(pagar(pg, '2026-11-01', nm, am))
        dia(pg, '2026-11-02'); pasos['final'] = pg.evaluate(LEER); pasos['errores'] = errs; c[etq] = pasos; ctx.close()
    ctx, pg, errs = nuevo(URL['app'], E3, 80000, 'snowball', 30); pagar(pg, '2026-10-05', 'Préstamo'); pagar(pg, '2026-10-31', 'Visa')
    dia(pg, '2026-11-01'); f1n = pg.evaluate(LEER)['filas']; an = [pagar(pg, '2026-11-01', nm, am) for nm, am in [(r[0], r[1]) for r in filas(pg)]]
    dia(pg, '2026-11-02'); c['oraculo_cada_cosa_en_su_dia'] = {'filas_1_nov': f1n, 'anotado_1_nov': an, 'final': pg.evaluate(LEER), 'errores': errs}; ctx.close()
    res['C_4B_sin_puerta'] = c
    b.close()
print(json.dumps(res, ensure_ascii=False, indent=1))
