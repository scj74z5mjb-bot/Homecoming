# Prueba del revisor, borrador v7.67 «¿Ya pagaste?», versión 4 (b3b4870). 20 oct. Solo lee la app: corre funciones de la v7.64 en Chromium.
# Uso: APP_HTML=/ruta/app/index.html CHROME=/ruta/chrome python3 sondas_v4.py [N]   (N = estados al azar para A1; 60 si no se dice)
# Copias temporales de la v7.64 (la original no se toca):
#  · «sa»: monthEnd SIN el atajo «sin pagos este mes, null» (quitado en la función misma, para todo);
#  · «m1»: M1 emulado, F1′ (base de monthPayments, monthBase y d1State con «o después») y F1′ b en toda deuda (lo que dice la v4);
#  · «m1_sa»: m1 y además sin el atajo;  · «m1_sod»: la mutación «F1 sin "o después"» (solo F1′ b).
# El pago adelantado se guarda con fecha del día 1 de su mes (lo que agrupa por mes lo ve ahí). Intereses: los de payInt para ese mes; el capital no pasa del saldo (payConfirm :2481).
# Casos:
#  A1 · P1 sin el atajo contra el oráculo: estados al azar sin ningún pago en octubre; P1 (copia «sa») contra las filas del 1 de noviembre
#       después de anotar con «Ya pagué» (la hoja sin tocar) todas las filas de octubre. Además P2 (la mutación «con el atajo») y si «Terminás» cambia
#       al quitar el atajo en monthEnd mismo.
#  A2 · Febrero, dos deudas que vencen el 28, día de pago 30, nada anotado en febrero (3a B, 3b E): la tarjeta del 28 con y sin el atajo, y «Sí» (1 A).
#  B1 · El orden de «Sí»: febrero, la Visa con dos filas (28 feb y 28 mar), el Préstamo de febrero anotado el 5. Hoy primero, siguiente primero, oráculo.
#  B2 · Lo mismo con la 1 B: la fila de febrero de la Visa a medias, la de marzo anotada, y después el resto de febrero.
#  C1 · E9 (día 15) con P1 en los dos órdenes; 3a A con C y con D («Sí» el 15 y la Visa de octubre el 20).
#  C2 · K4, «F1 sin "o después"» con la 3b en E: E3 con la Visa de octubre anotada el 30 y después «Sí».
import os, sys, json, random, tempfile
from playwright.sync_api import sync_playwright
APP = os.environ.get('APP_HTML')
if not APP or not os.path.isfile(APP): sys.exit('Falta APP_HTML')
NAZAR = int(sys.argv[1]) if len(sys.argv) > 1 else 60
src = open(APP, encoding='utf-8').read()
ADEL = "function ADEL(d,ym){return S.payments.filter(p=>p.debt===d.id&&!p.extra&&p.date.slice(0,7)>ym).reduce((t,p)=>t+principalOf(p),0);}"
P = {
 'atajo': ("if(!S.payments.some(p=>p.date.startsWith(ym)))return null;", ""),
 'mp': ("const start=debts.map((d,i)=>({...d,balance:cents(d.balance+own[i].reduce((t,p)=>t+principalOf(p),0)),xc:xcOf(d,ym)}))",
        "const start=debts.map((d,i)=>({...d,balance:cents(d.balance+own[i].reduce((t,p)=>t+principalOf(p),0)+ADEL(d,ym)),xc:xcOf(d,ym)}))"),
 'mb': ("function monthBase(ds){return ds.map(d=>({...d,balance:cents(d.balance+monthRegular(d).reduce((t,p)=>t+principalOf(p),0)),xc:xcOf(d)}));}",
        "function monthBase(ds){return ds.map(d=>({...d,balance:cents(d.balance+monthRegular(d).reduce((t,p)=>t+principalOf(p),0)+ADEL(d,localISO().slice(0,7))),xc:xcOf(d)}));}"),
 'd1': ("st=debts.map(d=>({...d,balance:cents(d.balance+own(d).reduce((t,p)=>t+principalOf(p),0))}))",
        "st=debts.map(d=>({...d,balance:cents(d.balance+own(d).reduce((t,p)=>t+principalOf(p),0)+ADEL(d,ym))}))"),
 'f_pag': ("const x=row[d.id];if(x&&x.paid)return d.balance;", "const x=row[d.id];if(x&&x.paid)return cents(d.balance+ADEL(d,ym));"),
 'f_sin': ("if(!x)return cents(d.balance+pi);", "if(!x)return cents(d.balance+ADEL(d,ym)+pi);"),
 'f_nop': ("return x.clears?0:cents(Math.max(0,d.balance-(a-pi-pf)));", "return x.clears?0:cents(Math.max(0,d.balance+ADEL(d,ym)-(a-pi-pf)));"),
}
for a, _ in P.values(): assert src.count(a) == 1, a[:50]
assert src.count('function monthBase(ds)') == 1
COPIAS = {'sa': ['atajo'], 'm1': ['mp', 'mb', 'd1', 'f_pag', 'f_sin', 'f_nop'], 'm1_sa': ['mp', 'mb', 'd1', 'f_pag', 'f_sin', 'f_nop', 'atajo'], 'm1_sod': ['f_pag', 'f_sin', 'f_nop']}
tmp = tempfile.mkdtemp(); URL = {'v764': 'file://' + os.path.abspath(APP)}
for nom, lista in COPIAS.items():
    s = src.replace('function monthBase(ds)', ADEL + 'function monthBase(ds)', 1)
    for k in lista: s = s.replace(*P[k])
    os.makedirs(f'{tmp}/{nom}'); open(f'{tmp}/{nom}/index.html', 'w', encoding='utf-8').write(s); URL[nom] = 'file://' + f'{tmp}/{nom}/index.html'
CR = '-06:00'
SETUP = """([debts,budget,method,payday])=>{S.lang='es';S.cur='₡';S.onboarded=true;S.toured=true;S.planDone=true;S.demo=undefined;S.debts=debts.map(d=>({...d}));
  S.budget=budget;S.method=method;S.payday=payday;S.salary=650000;S.essentials=300000;S.fund={balance:0,monthly:0,log:[]};S.yearly=[];S.payments=[];S.aguinaldo=0;save(true);render(true);return true;}"""
LEER = """()=>{const mp=monthPayments(),R=simulate(S.debts,S.budget,S.method),e=planEndQ(S.debts,S.budget,S.method,R,mp);
  return {filas:mp.map(x=>[x.d.name,x.amount,!!x.paid,x.part||0]),terminas:e?[e.m,e.sh,monthShort(e.m,e.sh)]:null,saldos:S.debts.map(d=>[d.name,d.balance]),
   intereses:S.payments.map(p=>[S.debts.find(d=>d.id===p.debt).name,p.date,p.total,p.interest]),racha:onTimeStreak()};}"""
# P1: el mes 2 desde el fin de mes de monthEnd (en la copia «sa», sin el atajo); P2: el mes 1 con los saldos de hoy
P1 = """()=>{const g=goneSum(S.debts,S.budget),E=f5Base(S.debts,S.budget,S.method,g),me=monthEnd(S.debts,S.budget,S.method,undefined,E,g);
  const ds=me?S.debts.map((d,i)=>({...d,balance:me.bal[i],xc:0})):S.debts;const sp=monthSplit(ds,S.budget,S.method);return {nulo:!me,filas:S.debts.map((d,i)=>[d.name,sp.amount[i]]).filter(x=>x[1]>0)};}"""
P2 = "()=>{const sp=monthSplit(S.debts,S.budget,S.method);return S.debts.map((d,i)=>[d.name,sp.amount[i]]).filter(x=>x[1]>0);}"
PAGAR = """([name,amount])=>{const d=S.debts.find(x=>x.name===name);shPay(d.id,amount);const f=[num('pTotal'),$('pInt')?num('pInt'):null,$('pIns')?num('pIns'):null,$('pDate').value];payConfirm(d.id);
  const p=S.payments[S.payments.length-1];return {hoja:f,guardado:[p.date,p.total,p.interest,p.ins],saldo:d.balance};}"""
ADELANTAR = """([name,amount,ym])=>{const d=S.debts.find(x=>x.name===name),ins=debtType(d)==='loan'?insLeft(d,ym):0,pi=payInt(d,amount,ins,ym),i=pi.field,pr=amount-i-ins,k=Math.min(pr,d.balance);
  const rec={id:uid(),debt:d.id,date:ym+'-01',total:amount,interest:cents(i+pr-k),ins};S.payments.push(rec);d.balance=cents(Math.max(0,d.balance-k));save(true);render(true);
  return {hoja_intereses:pi.field,guardado:[rec.date,rec.total,rec.interest,rec.ins],saldo:d.balance};}"""
res = {}
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME'))
    def nuevo(url, debts, budget, method, payday, f0='2026-10-01'):
        ctx = b.new_context(locale='es-CR', timezone_id='America/Costa_Rica'); pg = ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.clock.set_fixed_time(f0 + 'T10:00:00' + CR); pg.goto(url); pg.wait_for_timeout(250)
        pg.evaluate(SETUP, [debts, budget, method, payday]); return ctx, pg, errs
    def dia(pg, f): pg.clock.set_fixed_time(f + 'T10:00:00' + CR); pg.evaluate('()=>render(true)'); pg.wait_for_timeout(40)
    def fila(pg, name): return next((r[1] for r in pg.evaluate(LEER)['filas'] if r[0] == name and not r[2]), None)
    def pagar(pg, f, name, amount=None):
        dia(pg, f)
        if amount is None: amount = fila(pg, name)
        r = pg.evaluate(PAGAR, [name, amount]); pg.wait_for_timeout(330); return r
    def adel(pg, name, amount, ym): return pg.evaluate(ADELANTAR, [name, amount, ym])

    # A1 · P1 sin el atajo contra el oráculo, estados al azar sin pagos en el mes
    rnd = random.Random(76704); filas_a1 = []; resumen = {'estados': 0, 'P1_igual_oraculo': 0, 'P2_igual_oraculo': 0, 'P1_distinto': [], 'terminas_cambia_sin_atajo': 0,
                                                         'terminas_cambia_al_anotar_lo_pedido': 0, 'sin_atajo_igual_a_despues_de_anotar': 0, 'errores_consola': 0}
    for n in range(NAZAR):
        k = rnd.choice([1, 2, 2, 3, 3]); debts = []
        for j in range(k):
            loan = rnd.random() < .45
            bal = round(rnd.uniform(15000, 1500000) * (1 if rnd.random() < .5 else 1) + (rnd.choice([0, 0, .4, .55]) if rnd.random() < .3 else 0), 2)
            apr = rnd.choice([0, 12, 18.5, 24, 29.9, 36, 40, 47.5, 51.51]) if not loan else rnd.choice([9.5, 14, 18, 24, 27.75])
            mn = max(5000, round(bal * rnd.uniform(.03, .1)))
            debts.append({'id': f'd{j}', 'name': f'{"Préstamo" if loan else "Tarjeta"} {j}', 'type': 'loan' if loan else 'card', 'balance': bal, 'apr': apr, 'min': mn,
                          'due': rnd.randint(1, 28), 'ins': (rnd.choice([0, 0, 1500, 4250.5]) if loan else 0)})
        budget = sum(d['min'] + d['ins'] for d in debts) + rnd.choice([0, 5000, 20000, 60000, 150000])
        meth = rnd.choice(['snowball', 'avalanche']); payday = rnd.randint(1, 31); hoy = f'2026-10-{rnd.randint(2, 28):02d}'
        uno = {'debts': debts, 'budget': budget, 'method': meth, 'payday': payday, 'hoy': hoy}
        ctx, pg, errs = nuevo(URL['sa'], debts, budget, meth, payday); dia(pg, hoy); p1 = pg.evaluate(P1); t_sa = pg.evaluate(LEER)['terminas']; ctx.close(); e1 = list(errs)
        ctx, pg, errs = nuevo(URL['v764'], debts, budget, meth, payday); dia(pg, hoy); p2 = pg.evaluate(P2); t0 = pg.evaluate(LEER)['terminas']
        oct_ = [(r[0], r[1]) for r in pg.evaluate(LEER)['filas'] if not r[2]]
        for name, amt in oct_: pagar(pg, hoy, name, amt)
        t1 = pg.evaluate(LEER)['terminas']; dia(pg, '2026-11-01'); nov = [[r[0], r[1]] for r in pg.evaluate(LEER)['filas'] if not r[2]]; ctx.close(); e1 += errs
        key = lambda L: sorted([list(x) for x in L])
        ok1 = key(p1['filas']) == key(nov); ok2 = key(p2) == key(nov)
        resumen['estados'] += 1; resumen['P1_igual_oraculo'] += ok1; resumen['P2_igual_oraculo'] += ok2; resumen['errores_consola'] += len(e1)
        resumen['terminas_cambia_sin_atajo'] += (t_sa != t0); resumen['terminas_cambia_al_anotar_lo_pedido'] += (t1 != t0); resumen['sin_atajo_igual_a_despues_de_anotar'] += (t_sa == t1)
        uno.update({'P1_sin_atajo': p1, 'P2': p2, 'oraculo_1_nov': nov, 'P1_ok': ok1, 'P2_ok': ok2, 'terminas': {'con_atajo_antes': t0, 'sin_atajo_antes': t_sa, 'despues_de_anotar_octubre': t1},
                    'errores': e1})
        if not ok1: resumen['P1_distinto'].append(n)
        filas_a1.append(uno)
    res['A1_resumen'] = resumen; res['A1_estados'] = filas_a1

    # A2 · febrero, dos deudas que vencen el 28, nada anotado en febrero: la tarjeta del 28 (3a B) trae las dos filas de febrero y las dos de marzo
    F2 = [{'id': 'v1', 'name': 'Visa', 'type': 'card', 'balance': 60000, 'apr': 40, 'min': 10000, 'due': 28, 'ins': 0},
          {'id': 'p1', 'name': 'Préstamo', 'type': 'loan', 'balance': 800000, 'apr': 24, 'min': 35000, 'due': 28, 'ins': 0}]
    a2 = {}
    for nom in ('m1', 'm1_sa'):
        ctx, pg, errs = nuevo(URL[nom], F2, 80000, 'snowball', 30, '2027-02-01'); dia(pg, '2027-02-28')
        feb = [(r[0], r[1]) for r in pg.evaluate(LEER)['filas'] if not r[2]]; mar = pg.evaluate(P1); tarjeta = {'febrero': feb, 'marzo': mar}
        si = [pagar(pg, '2027-02-28', n, a) for n, a in feb] + [adel(pg, n, a, '2027-03') for n, a in mar['filas']]
        dia(pg, '2027-03-01'); a2[nom] = {'tarjeta_28_feb': tarjeta, 'si_hoy_primero': si, '1_mar': pg.evaluate(LEER), 'errores': errs}; ctx.close()
    ctx, pg, errs = nuevo(URL['v764'], F2, 80000, 'snowball', 30, '2027-02-01')
    for n in ('Visa', 'Préstamo'): pagar(pg, '2027-02-28', n)
    dia(pg, '2027-03-01'); mar_or = [(r[0], r[1]) for r in pg.evaluate(LEER)['filas'] if not r[2]]
    for n, a in mar_or: pagar(pg, '2027-03-01', n, a)
    a2['oraculo_feb_el_28_marzo_el_1'] = {'filas_1_mar_antes_de_anotar': mar_or, '1_mar': pg.evaluate(LEER), 'errores': errs}; ctx.close()
    res['A2_febrero_sin_pagos'] = a2

    # B1 · el orden de «Sí»: la Visa vence el 28, el Préstamo el 5 (anotado el 5 de febrero), día de pago 30
    F1d = [dict(F2[0]), dict(F2[1], due=5)]
    b1 = {}
    for orden in ('hoy_primero', 'siguiente_primero'):
        ctx, pg, errs = nuevo(URL['m1'], F1d, 80000, 'snowball', 30, '2027-02-01'); pagar(pg, '2027-02-05', 'Préstamo'); dia(pg, '2027-02-28')
        feb = [(r[0], r[1]) for r in pg.evaluate(LEER)['filas'] if not r[2]]; mar = pg.evaluate(P1)
        hoy = [lambda n=n, a=a: pagar(pg, '2027-02-28', n, a) for n, a in feb]; sig = [lambda n=n, a=a: adel(pg, n, a, '2027-03') for n, a in mar['filas']]
        pasos = [f() for f in (hoy + sig if orden == 'hoy_primero' else sig + hoy)]
        dia(pg, '2027-03-01'); b1[orden] = {'tarjeta_28_feb': {'febrero': feb, 'marzo': mar}, 'pasos': pasos, '1_mar': pg.evaluate(LEER), 'errores': errs}; ctx.close()
    ctx, pg, errs = nuevo(URL['v764'], F1d, 80000, 'snowball', 30, '2027-02-01'); pagar(pg, '2027-02-05', 'Préstamo'); pagar(pg, '2027-02-28', 'Visa')
    dia(pg, '2027-03-01'); mar_or = [(r[0], r[1]) for r in pg.evaluate(LEER)['filas'] if not r[2]]
    for n, a in mar_or: pagar(pg, '2027-03-01', n, a)
    b1['oraculo'] = {'filas_1_mar_antes_de_anotar': mar_or, '1_mar': pg.evaluate(LEER), 'errores': errs}; ctx.close()
    res['B1_orden_febrero'] = b1

    # B2 · la 1 B: la fila de febrero de la Visa a medias (₡20,000), la de marzo anotada con lo que pide la hoja en ese momento, y el resto de febrero después
    ctx, pg, errs = nuevo(URL['m1'], F1d, 80000, 'snowball', 30, '2027-02-01'); pagar(pg, '2027-02-05', 'Préstamo')
    medias = pagar(pg, '2027-02-28', 'Visa', 20000); mar = pg.evaluate(P1); visa_mar = dict(mar['filas'])['Visa']
    a_mar = adel(pg, 'Visa', visa_mar, '2027-03'); resto = pagar(pg, '2027-02-28', 'Visa'); dia(pg, '2027-03-01')
    res['B2_1B_febrero_a_medias'] = {'febrero_a_medias': medias, 'P1_despues_de_la_media': mar, 'visa_marzo': a_mar, 'resto_de_febrero': resto, '1_mar': pg.evaluate(LEER), 'errores': errs}; ctx.close()

    # C1 · E9: día de pago 15, Visa (vence el 20), Préstamo (vence el 10, anotado el 10), la tarjeta del 15 con la 3a en B; y la 3a en A con C (P2) y con D (P1)
    Q = [{'id': 'v1', 'name': 'Visa', 'type': 'card', 'balance': 60000, 'apr': 40, 'min': 10000, 'due': 20, 'ins': 0},
         {'id': 'p1', 'name': 'Préstamo', 'type': 'loan', 'balance': 800000, 'apr': 24, 'min': 35000, 'due': 10, 'ins': 0}]
    c1 = {}
    for orden in ('visa_primero', 'prestamo_primero'):
        ctx, pg, errs = nuevo(URL['m1'], Q, 80000, 'snowball', 15); pagar(pg, '2026-10-10', 'Préstamo'); dia(pg, '2026-10-15')
        visa = fila(pg, 'Visa'); pres = dict(pg.evaluate(P1)['filas'])['Préstamo']
        pasos = [pagar(pg, '2026-10-15', 'Visa', visa), adel(pg, 'Préstamo', pres, '2026-11')] if orden == 'visa_primero' else [adel(pg, 'Préstamo', pres, '2026-11'), pagar(pg, '2026-10-15', 'Visa', visa)]
        dia(pg, '2026-11-01'); c1['3aB_P1_' + orden] = {'tarjeta': [['Visa oct', visa], ['Préstamo nov', pres]], 'pasos': pasos, '1_nov': pg.evaluate(LEER), 'errores': errs}; ctx.close()
    for letra, fuente in (('C', 'P2'), ('D', 'P1')):
        ctx, pg, errs = nuevo(URL['m1'], Q, 80000, 'snowball', 15); pagar(pg, '2026-10-10', 'Préstamo'); dia(pg, '2026-10-15')
        tar = dict(pg.evaluate(P2)) if fuente == 'P2' else dict(pg.evaluate(P1)['filas'])
        si = [adel(pg, n, a, '2026-11') for n, a in tar.items()]; v20 = pagar(pg, '2026-10-20', 'Visa'); dia(pg, '2026-11-01')
        c1['3aA_3b' + letra] = {'tarjeta_nov': tar, 'si': si, 'visa_octubre_el_20': v20, '1_nov': pg.evaluate(LEER), 'errores': errs}; ctx.close()
    res['C1_E9'] = c1

    # C2 · «F1 sin "o después"» con la 3b en E: E3 (Visa vence el 15, Préstamo el 5), la Visa de octubre anotada el 30, después «Sí» con P1
    E3 = [dict(Q[0], due=15), dict(Q[1], due=5)]
    c2 = {}
    for nom in ('m1', 'm1_sod'):
        ctx, pg, errs = nuevo(URL[nom], E3, 80000, 'snowball', 30); pagar(pg, '2026-10-05', 'Préstamo'); pagar(pg, '2026-10-30', 'Visa')
        antes = pg.evaluate(LEER); tar = pg.evaluate(P1); si = [adel(pg, n, a, '2026-11') for n, a in tar['filas']]; despues = pg.evaluate(LEER)
        dia(pg, '2026-11-01'); c2[nom] = {'30_oct_antes': antes, 'tarjeta': tar, 'si': si, '30_oct_despues': despues, '1_nov': pg.evaluate(LEER), 'errores': errs}; ctx.close()
    res['C2_K4_sin_o_despues_con_3bE'] = c2
    b.close()
print(json.dumps(res, ensure_ascii=False, indent=1))
