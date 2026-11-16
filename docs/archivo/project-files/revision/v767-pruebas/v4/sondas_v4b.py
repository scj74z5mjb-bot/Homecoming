# Prueba del revisor, borrador v7.67 v4 (b3b4870), segunda parte. 20 oct. Solo lee la app. Uso: APP_HTML=… CHROME=… python3 sondas_v4b.py
# Copias como en sondas_v4.py: «m1_sa» (M1 emulado, F1′ y F1′ b en toda deuda, monthEnd sin el atajo) y la original.
# F1 · el caso del otro revisor (3a B, día 15): Tienda ₡50,000 al 24 %, mínimo ₡10,000, vence el 10, SIN anotar (quedó atrás); Préstamo ₡800,000 al 24 %,
#      ₡35,000, vence el 20 (va en la tarjeta); ₡80,000, bola de nieve. C, D y E, con lo que pasa después.
# F2 · C con un candado por deuda (la fila del mes siguiente de una deuda no se anota mientras su fila de este mes esté sin pagar), con la 1 B, en E3.
import os, sys, json, tempfile
from playwright.sync_api import sync_playwright
APP = os.environ.get('APP_HTML')
if not APP or not os.path.isfile(APP): sys.exit('Falta APP_HTML')
src = open(APP, encoding='utf-8').read()
ADEL = "function ADEL(d,ym){return S.payments.filter(p=>p.debt===d.id&&!p.extra&&p.date.slice(0,7)>ym).reduce((t,p)=>t+principalOf(p),0);}"
P = [("if(!S.payments.some(p=>p.date.startsWith(ym)))return null;", ""),
 ("const start=debts.map((d,i)=>({...d,balance:cents(d.balance+own[i].reduce((t,p)=>t+principalOf(p),0)),xc:xcOf(d,ym)}))",
  "const start=debts.map((d,i)=>({...d,balance:cents(d.balance+own[i].reduce((t,p)=>t+principalOf(p),0)+ADEL(d,ym)),xc:xcOf(d,ym)}))"),
 ("function monthBase(ds){return ds.map(d=>({...d,balance:cents(d.balance+monthRegular(d).reduce((t,p)=>t+principalOf(p),0)),xc:xcOf(d)}));}",
  ADEL + "function monthBase(ds){return ds.map(d=>({...d,balance:cents(d.balance+monthRegular(d).reduce((t,p)=>t+principalOf(p),0)+ADEL(d,localISO().slice(0,7))),xc:xcOf(d)}));}"),
 ("st=debts.map(d=>({...d,balance:cents(d.balance+own(d).reduce((t,p)=>t+principalOf(p),0))}))",
  "st=debts.map(d=>({...d,balance:cents(d.balance+own(d).reduce((t,p)=>t+principalOf(p),0)+ADEL(d,ym))}))"),
 ("const x=row[d.id];if(x&&x.paid)return d.balance;", "const x=row[d.id];if(x&&x.paid)return cents(d.balance+ADEL(d,ym));"),
 ("if(!x)return cents(d.balance+pi);", "if(!x)return cents(d.balance+ADEL(d,ym)+pi);"),
 ("return x.clears?0:cents(Math.max(0,d.balance-(a-pi-pf)));", "return x.clears?0:cents(Math.max(0,d.balance+ADEL(d,ym)-(a-pi-pf)));")]
s = src
for a, c in P: assert src.count(a) == 1, a[:40]; s = s.replace(a, c)
tmp = tempfile.mkdtemp(); os.makedirs(f'{tmp}/m1_sa'); open(f'{tmp}/m1_sa/index.html', 'w', encoding='utf-8').write(s)
URL = {'m1_sa': 'file://' + f'{tmp}/m1_sa/index.html', 'v764': 'file://' + os.path.abspath(APP)}
CR = '-06:00'
SETUP = """([debts,budget,method,payday])=>{S.lang='es';S.cur='₡';S.onboarded=true;S.toured=true;S.planDone=true;S.demo=undefined;S.debts=debts.map(d=>({...d}));
  S.budget=budget;S.method=method;S.payday=payday;S.salary=650000;S.essentials=300000;S.fund={balance:0,monthly:0,log:[]};S.yearly=[];S.payments=[];S.aguinaldo=0;save(true);render(true);return true;}"""
LEER = """()=>{const mp=monthPayments(),R=simulate(S.debts,S.budget,S.method),e=planEndQ(S.debts,S.budget,S.method,R,mp);
  return {filas:mp.map(x=>[x.d.name,x.amount,!!x.paid,x.part||0]),terminas:e?[e.m,e.sh,monthShort(e.m,e.sh)]:null,saldos:S.debts.map(d=>[d.name,d.balance]),
   pagos:S.payments.map(p=>[S.debts.find(d=>d.id===p.debt).name,p.date,p.total,p.interest])};}"""
# P1 con lo de la lista «atras» sin pagar (queda con el saldo de hoy): el fin de mes de monthEnd (sin el atajo en esta copia) y, para esas deudas, el saldo de hoy
P1 = """(atras)=>{const g=goneSum(S.debts,S.budget),E=f5Base(S.debts,S.budget,S.method,g),me=monthEnd(S.debts,S.budget,S.method,undefined,E,g);
  const ds=S.debts.map((d,i)=>({...d,balance:atras.includes(d.name)?d.balance:me.bal[i],xc:0})),sp=monthSplit(ds,S.budget,S.method);return S.debts.map((d,i)=>[d.name,sp.amount[i]]).filter(x=>x[1]>0);}"""
PAGAR = """([name,amount])=>{const d=S.debts.find(x=>x.name===name);shPay(d.id,amount);const f=[num('pTotal'),$('pInt')?num('pInt'):null,$('pDate').value];payConfirm(d.id);
  const p=S.payments[S.payments.length-1];return {hoja:f,guardado:[p.date,p.total,p.interest],saldo:d.balance};}"""
ADELANTAR = """([name,amount,ym])=>{const d=S.debts.find(x=>x.name===name),ins=debtType(d)==='loan'?insLeft(d,ym):0,pi=payInt(d,amount,ins,ym),i=pi.field,pr=amount-i-ins,k=Math.min(pr,d.balance);
  const rec={id:uid(),debt:d.id,date:ym+'-01',total:amount,interest:cents(i+pr-k),ins};S.payments.push(rec);d.balance=cents(Math.max(0,d.balance-k));save(true);render(true);
  return {hoja_intereses:pi.field,guardado:[rec.date,rec.total,rec.interest],saldo:d.balance};}"""
res = {}
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME'))
    def nuevo(url, debts, budget, method, payday):
        ctx = b.new_context(locale='es-CR', timezone_id='America/Costa_Rica'); pg = ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.clock.set_fixed_time('2026-10-01T10:00:00' + CR); pg.goto(url); pg.wait_for_timeout(250)
        pg.evaluate(SETUP, [debts, budget, method, payday]); return ctx, pg, errs
    def dia(pg, f): pg.clock.set_fixed_time(f + 'T10:00:00' + CR); pg.evaluate('()=>render(true)'); pg.wait_for_timeout(40)
    def fila(pg, name): return next((r[1] for r in pg.evaluate(LEER)['filas'] if r[0] == name and not r[2]), None)
    def pagar(pg, f, name, amount=None):
        dia(pg, f); amount = fila(pg, name) if amount is None else amount
        r = pg.evaluate(PAGAR, [name, amount]); pg.wait_for_timeout(330); return r
    def adel(pg, name, amount, ym): return pg.evaluate(ADELANTAR, [name, amount, ym])
    T = [{'id': 't1', 'name': 'Tienda', 'type': 'card', 'balance': 50000, 'apr': 24, 'min': 10000, 'due': 10, 'ins': 0},
         {'id': 'p1', 'name': 'Préstamo', 'type': 'loan', 'balance': 800000, 'apr': 24, 'min': 35000, 'due': 20, 'ins': 0}]
    f1 = {}
    ctx, pg, errs = nuevo(URL['m1_sa'], T, 80000, 'snowball', 15); dia(pg, '2026-10-15')
    f1['15_oct'] = {'filas_octubre': pg.evaluate(LEER)['filas'], 'C_P1_sin_la_Tienda': pg.evaluate(P1, ['Tienda']), 'D_P1_completo': pg.evaluate(P1, []), 'errores': errs}; ctx.close()
    for etq, tienda in (('a_prestamo_el_20_tienda_nunca', None), ('b_prestamo_el_20_tienda_el_25', '2026-10-25')):
        ctx, pg, errs = nuevo(URL['v764'], T, 80000, 'snowball', 15); pagar(pg, '2026-10-20', 'Préstamo')
        if tienda: pagar(pg, tienda, 'Tienda')
        dia(pg, '2026-11-01'); f1[etq] = {'1_nov': pg.evaluate(LEER), 'errores': errs}; ctx.close()
    # c · C con «Sí» (1 A) el 15: primero la fila de este mes (Préstamo de octubre), después lo de noviembre con C; la Tienda de octubre se anota el 25
    ctx, pg, errs = nuevo(URL['m1_sa'], T, 80000, 'snowball', 15); dia(pg, '2026-10-15'); tar = pg.evaluate(P1, ['Tienda'])
    si = [pagar(pg, '2026-10-15', 'Préstamo')] + [adel(pg, n, a, '2026-11') for n, a in tar]; t25 = pagar(pg, '2026-10-25', 'Tienda'); dia(pg, '2026-11-01')
    f1['c_C_si_y_la_tienda_el_25'] = {'tarjeta_nov': tar, 'si': si, 'tienda_oct_el_25': t25, '1_nov': pg.evaluate(LEER), 'errores': errs}; ctx.close()
    # d · E: el 15 la tarjeta espera; la Tienda de octubre se anota el 16 y sale la tarjeta con P1 completo; «Sí»; contra el oráculo (todo a tiempo, noviembre el 1)
    ctx, pg, errs = nuevo(URL['m1_sa'], T, 80000, 'snowball', 15); t16 = pagar(pg, '2026-10-16', 'Tienda'); tar = pg.evaluate(P1, [])
    si = [pagar(pg, '2026-10-16', 'Préstamo')] + [adel(pg, n, a, '2026-11') for n, a in tar]; dia(pg, '2026-11-01')
    f1['d_E_tienda_el_16_y_si'] = {'tienda_oct': t16, 'tarjeta_nov': tar, 'si': si, '1_nov': pg.evaluate(LEER), 'errores': errs}; ctx.close()
    ctx, pg, errs = nuevo(URL['v764'], T, 80000, 'snowball', 15); pagar(pg, '2026-10-16', 'Tienda'); pagar(pg, '2026-10-16', 'Préstamo'); dia(pg, '2026-11-01')
    nov = [(r[0], r[1]) for r in pg.evaluate(LEER)['filas'] if not r[2]]
    for n, a in nov: pagar(pg, '2026-11-01', n, a)
    f1['d_oraculo'] = {'filas_1_nov_antes': nov, '1_nov': pg.evaluate(LEER), 'errores': errs}; ctx.close()
    res['F1_caso_del_otro_revisor'] = f1
    # F2 · C con candado, 1 B, E3 (Visa ₡60,000 vence el 15, sin anotar; Préstamo vence el 5, anotado el 5; día 30)
    E3 = [{'id': 'v1', 'name': 'Visa', 'type': 'card', 'balance': 60000, 'apr': 40, 'min': 10000, 'due': 15, 'ins': 0},
          {'id': 'p1', 'name': 'Préstamo', 'type': 'loan', 'balance': 800000, 'apr': 24, 'min': 35000, 'due': 5, 'ins': 0}]
    ctx, pg, errs = nuevo(URL['m1_sa'], E3, 80000, 'snowball', 30); pagar(pg, '2026-10-05', 'Préstamo'); dia(pg, '2026-10-30')
    tar = dict(pg.evaluate(P1, ['Visa'])); p_nov = adel(pg, 'Préstamo', tar['Préstamo'], '2026-11')   # la Visa de noviembre queda con candado
    v_oct = pagar(pg, '2026-10-31', 'Visa'); tar2 = dict(pg.evaluate(P1, [])); v_nov = adel(pg, 'Visa', tar2['Visa'], '2026-11'); dia(pg, '2026-11-01'); nov1 = pg.evaluate(LEER)
    resto = pagar(pg, '2026-11-01', 'Préstamo'); fin = pg.evaluate(LEER)
    res['F2_C_con_candado_1B'] = {'tarjeta_30_oct': tar, 'prestamo_nov': p_nov, 'visa_oct_el_31': v_oct, 'hoja_despues': tar2, 'visa_nov': v_nov, '1_nov': nov1, 'resto_prestamo_el_1': resto, '1_nov_final': fin, 'errores': errs}; ctx.close()
    ctx, pg, errs = nuevo(URL['v764'], E3, 80000, 'snowball', 30); pagar(pg, '2026-10-05', 'Préstamo'); pagar(pg, '2026-10-31', 'Visa'); dia(pg, '2026-11-01')
    for n, a in [(r[0], r[1]) for r in pg.evaluate(LEER)['filas'] if not r[2]]: pagar(pg, '2026-11-01', n, a)
    res['F2_oraculo'] = {'1_nov': pg.evaluate(LEER), 'errores': errs}; ctx.close()
    b.close()
print(json.dumps(res, ensure_ascii=False, indent=1))
