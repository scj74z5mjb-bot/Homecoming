# Prueba del revisor, borrador v7.67 «¿Ya pagaste?», versión 3 (506a829). 20 oct. Solo lee la app: corre funciones de la v7.64 en Chromium.
# Uso: APP_HTML=/ruta/app/index.html CHROME=/ruta/chrome python3 sondas_v767.py
# M1 no existe. Para ver lo que daría, el script arma copias de la v7.64 en una carpeta temporal (la original no se toca):
#  · el pago adelantado se guarda con fecha del día 1 del mes para el que cuenta (así todo lo que agrupa por mes lo ve en ese mes, como mesDe);
#  · «m1»: además, F1′ (la base del mes de hoy suma el capital de los pagos de meses después: en monthPayments y en monthBase)
#    y F1′ b (monthEnd: una fila pagada termina en el saldo de hoy más ese capital);
#  · «sin_o_despues»: solo F1′ b (es la mutación «F1 sin "o después"» de K4);  · «sin_fin_de_mes»: solo F1′ (mutación «monthEnd sin sumar»);
#  · «v764»: ninguna de las dos.
# Lo que la emulación no hace como M1: la fecha guardada no es la de hoy, así que R6 a, el historial y los logros que leen la fecha no sirven aquí.
# El 1 de noviembre, con la fecha del día 1, la copia es igual a anotar ese día: no sirve para ver fallar K4 ese día, solo el 30 de octubre.
# Casos (cifras de entrada del borrador):
#  C1 · E1 en pantalla, el 30 oct y el 1 nov, con cada copia.  C2 · E1 con un pago adelantado a medias y uno entero con «Intereses» bajados a mano.
#  C3 · E3 con «Sí» (1 A) el 30 oct y la Visa de octubre anotada el 31 (el caso de ₡27,433).  C4 · E7 con la Visa de ₡60,000 y la pregunta 3 en B.
#  C5 · K3: las mutaciones del interés anotado (int1), de la plata extra (xc), de d.min y de las deudas quitadas, con funciones de la v7.64.
import os, sys, json, tempfile, shutil
from playwright.sync_api import sync_playwright
APP = os.environ.get('APP_HTML')
if not APP or not os.path.isfile(APP): sys.exit('Falta APP_HTML')
src = open(APP, encoding='utf-8').read()
ADEL = "function ADEL(d,ym){return S.payments.filter(p=>p.debt===d.id&&!p.extra&&p.date.slice(0,7)>ym).reduce((t,p)=>t+principalOf(p),0);}"
P1a = "const start=debts.map((d,i)=>({...d,balance:cents(d.balance+own[i].reduce((t,p)=>t+principalOf(p),0)),xc:xcOf(d,ym)}))"
P1b = "const start=debts.map((d,i)=>({...d,balance:cents(d.balance+own[i].reduce((t,p)=>t+principalOf(p),0)+ADEL(d,ym)),xc:xcOf(d,ym)}))"
P2a = "function monthBase(ds){return ds.map(d=>({...d,balance:cents(d.balance+monthRegular(d).reduce((t,p)=>t+principalOf(p),0)),xc:xcOf(d)}));}"
P2b = ADEL + "function monthBase(ds){return ds.map(d=>({...d,balance:cents(d.balance+monthRegular(d).reduce((t,p)=>t+principalOf(p),0)+ADEL(d,localISO().slice(0,7))),xc:xcOf(d)}));}"
P3a = "const x=row[d.id];if(x&&x.paid)return d.balance;"
P3b = "const x=row[d.id];if(x&&x.paid)return cents(d.balance+ADEL(d,ym));"
for a in (P1a, P2a, P3a): assert src.count(a) == 1, a[:40]
tmp = tempfile.mkdtemp()
def copia(nombre, base, fin):
    s = src.replace(P2a, P2b)  # ADEL va siempre (la definición); la base solo con «base»
    if not base: s = s.replace(P2b, ADEL + P2a)
    else: s = s.replace(P1a, P1b)
    if fin: s = s.replace(P3a, P3b)
    os.makedirs(f'{tmp}/{nombre}'); open(f'{tmp}/{nombre}/index.html', 'w', encoding='utf-8').write(s); return 'file://' + f'{tmp}/{nombre}/index.html'
P4a = "if(!x)return cents(d.balance+pi);"; P4b = "if(!x)return cents(d.balance+ADEL(d,ym)+pi);"
P5a = "return x.clears?0:cents(Math.max(0,d.balance-(a-pi-pf)));"; P5b = "return x.clears?0:cents(Math.max(0,d.balance+ADEL(d,ym)-(a-pi-pf)));"
for a_ in (P4a, P5a): assert src.count(a_) == 1, a_
def copia_todas():  # «m1_todas»: F1′ b también en las filas sin pagar y en las deudas sin fila (lo que propone la revisión)
    u = copia('m1t', True, True); f = u[7:]; s = open(f, encoding='utf-8').read().replace(P4a, P4b).replace(P5a, P5b); open(f, 'w', encoding='utf-8').write(s); return u
URL = {'m1_todas': copia_todas(), 'm1': copia('m1', True, True), 'sin_o_despues': copia('sod', False, True), 'sin_fin_de_mes': copia('sfm', True, False), 'v764': 'file://' + os.path.abspath(APP)}
CR = '-06:00'
SETUP = """([debts,budget,method,payday])=>{S.lang='es';S.cur='₡';S.onboarded=true;S.toured=true;S.planDone=true;S.demo=undefined;S.debts=debts.map(d=>({...d}));
  S.budget=budget;S.method=method;S.payday=payday;S.salary=650000;S.essentials=300000;S.fund={balance:0,monthly:0,log:[]};S.yearly=[];S.payments=[];S.aguinaldo=0;save(true);render(true);return true;}"""
LEER = """()=>{const mp=monthPayments(),R=simulate(S.debts,S.budget,S.method),e=planEndQ(S.debts,S.budget,S.method,R,mp);
  return {filas:mp.map(x=>[x.d.name,x.amount,!!x.paid,x.part||0]),P2:(()=>{const sp=monthSplit(S.debts,S.budget,S.method);return S.debts.map((d,i)=>[d.name,sp.amount[i]]).filter(x=>x[1]>0);})(),
   terminas:e?[e.m,monthShort(e.m,e.sh)]:null,saldos:S.debts.map(d=>[d.name,d.balance]),racha:onTimeStreak(),
   botones_ya_pague:[...document.querySelectorAll('[data-action="pay"]')].map(b=>[b.dataset.id,b.dataset.amount])};}"""
PAGAR = """([name,amount])=>{const d=S.debts.find(x=>x.name===name);shPay(d.id,amount);const f=[num('pTotal'),$('pInt')?num('pInt'):null,$('pDate').value];payConfirm(d.id);
  const p=S.payments[S.payments.length-1];return {hoja:f,guardado:[p.date,p.total,p.interest,p.ins],saldo:d.balance};}"""
# «Ya pagué» para el mes ym, anotado hoy, con la hoja sin tocar (o con «Intereses» escrito a mano): payInt con ym, las guardas de payConfirm (:2481).
ADELANTAR = """([name,amount,ym,intMano])=>{const d=S.debts.find(x=>x.name===name),ins=debtType(d)==='loan'?insLeft(d,ym):0,pi=payInt(d,amount,ins,ym),i=intMano==null?pi.field:intMano,pr=amount-i-ins,k=Math.min(pr,d.balance);
  const rec={id:uid(),debt:d.id,date:ym+'-01',total:amount,interest:cents(i+pr-k),ins};S.payments.push(rec);d.balance=cents(Math.max(0,d.balance-k));save(true);render(true);
  return {hoja_intereses:pi.field,guardado:[rec.date,rec.total,rec.interest,rec.ins],saldo:d.balance};}"""
HOJA = """(name)=>{const d=S.debts.find(x=>x.name===name),x=monthPayments().find(r=>r.d.id===d.id&&!r.paid);if(!x)return null;shPay(d.id,x.amount);const f=[num('pTotal'),$('pInt')?num('pInt'):null,$('pIns')?num('pIns'):null];closeSheet(true);return f;}"""
res = {}
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME'))
    def nuevo(url, debts, budget, method, payday):
        ctx = b.new_context(locale='es-CR', timezone_id='America/Costa_Rica'); pg = ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.clock.set_fixed_time('2026-10-01T10:00:00' + CR); pg.goto(url); pg.wait_for_timeout(300)
        pg.evaluate(SETUP, [debts, budget, method, payday]); return ctx, pg, errs
    def dia(pg, f): pg.clock.set_fixed_time(f + 'T10:00:00' + CR); pg.evaluate('()=>render(true)'); pg.wait_for_timeout(60)
    def pagar(pg, f, name, amount=None):
        dia(pg, f)
        if amount is None: amount = next(r[1] for r in pg.evaluate(LEER)['filas'] if r[0] == name and not r[2])
        r = pg.evaluate(PAGAR, [name, amount]); pg.wait_for_timeout(400); return r
    TAR = [{'id': 't1', 'name': 'Tarjeta BAC', 'type': 'card', 'balance': 900000, 'apr': 36, 'min': 55500, 'due': 15, 'ins': 0}]
    # C1 · E1
    c1 = {}
    for nombre in ('m1', 'sin_o_despues', 'sin_fin_de_mes', 'v764'):
        ctx, pg, errs = nuevo(URL[nombre], TAR, 55500, 'snowball', 30)
        pagar(pg, '2026-10-15', 'Tarjeta BAC'); dia(pg, '2026-10-30'); antes = pg.evaluate(LEER)
        a = pg.evaluate(ADELANTAR, ['Tarjeta BAC', 55500, '2026-11', None]); despues = pg.evaluate(LEER)
        dia(pg, '2026-11-01'); nov1 = pg.evaluate(LEER)
        c1[nombre] = {'30_oct_antes': antes, 'adelantado': a, '30_oct_despues': despues, '1_nov': nov1, 'errores': errs}; ctx.close()
    ctx, pg, errs = nuevo(URL['v764'], TAR, 55500, 'snowball', 30)
    pagar(pg, '2026-10-15', 'Tarjeta BAC'); r = pagar(pg, '2026-11-01', 'Tarjeta BAC'); c1['oraculo_anotado_el_1_nov'] = {'pago': r, '1_nov': pg.evaluate(LEER), 'errores': errs}; ctx.close()
    res['C1_E1'] = c1
    # C2 · E1, adelantado a medias (₡30,000, intereses ₡10,000) y entero (₡55,500, intereses ₡10,000); el 3 nov
    c2 = {}
    for etq, monto in (('a_medias_30000', 30000), ('entero_55500', 55500)):
        ctx, pg, errs = nuevo(URL['m1'], TAR, 55500, 'snowball', 30)
        pagar(pg, '2026-10-15', 'Tarjeta BAC'); dia(pg, '2026-10-30'); a = pg.evaluate(ADELANTAR, ['Tarjeta BAC', monto, '2026-11', 10000])
        dia(pg, '2026-11-03'); c2[etq] = {'adelantado': a, '3_nov': pg.evaluate(LEER), 'hoja_ya_pague_3_nov': pg.evaluate(HOJA, 'Tarjeta BAC'), 'errores': errs}; ctx.close()
    res['C2_E1_base_de_payInt'] = c2
    # C3 · E3, pregunta 3 en A o B con día 30 (igual), 3 C (P2), 1 A: «Sí» anota lo de noviembre el 30; la Visa de octubre se anota el 31
    DOS = [{'id': 'v1', 'name': 'Visa', 'type': 'card', 'balance': 60000, 'apr': 40, 'min': 10000, 'due': 15, 'ins': 0},
           {'id': 'p1', 'name': 'Préstamo', 'type': 'loan', 'balance': 800000, 'apr': 24, 'min': 35000, 'due': 5, 'ins': 0}]
    c3 = {}
    for orden in (('Préstamo', 'Visa'), ('Visa', 'Préstamo')):
        ctx, pg, errs = nuevo(URL['m1'], DOS, 80000, 'snowball', 30)
        pagar(pg, '2026-10-05', 'Préstamo'); dia(pg, '2026-10-30'); r30 = pg.evaluate(LEER); tarjeta = dict((n, m) for n, m in r30['P2'])
        si = [pg.evaluate(ADELANTAR, [n, tarjeta[n], '2026-11', None]) for n in orden]; r30b = pg.evaluate(LEER)
        dia(pg, '2026-10-31'); visa_oct = pagar(pg, '2026-10-31', 'Visa'); r31 = pg.evaluate(LEER)
        dia(pg, '2026-11-01'); c3[' → '.join(orden)] = {'30_oct': r30, 'si': si, '30_oct_despues_de_si': r30b, 'visa_de_octubre_el_31': visa_oct, '31_oct': r31, '1_nov': pg.evaluate(LEER), 'errores': errs}; ctx.close()
    # C3d · lo mismo que C3 (Préstamo → Visa) hasta después de «Sí», con F1′ b en todas las filas
    ctx, pg, errs = nuevo(URL['m1_todas'], DOS, 80000, 'snowball', 30)
    pagar(pg, '2026-10-05', 'Préstamo'); dia(pg, '2026-10-30'); r30 = pg.evaluate(LEER); tarjeta = dict((n, m) for n, m in r30['P2'])
    si = [pg.evaluate(ADELANTAR, [n, tarjeta[n], '2026-11', None]) for n in ('Préstamo', 'Visa')]
    c3['m1_todas_Préstamo → Visa'] = {'30_oct': r30, 'si': si, '30_oct_despues_de_si': pg.evaluate(LEER), 'errores': errs}; ctx.close()
    # E1 con m1_todas, para ver que no cambia nada ahí
    ctx, pg, errs = nuevo(URL['m1_todas'], TAR, 55500, 'snowball', 30)
    pagar(pg, '2026-10-15', 'Tarjeta BAC'); dia(pg, '2026-10-30'); pg.evaluate(ADELANTAR, ['Tarjeta BAC', 55500, '2026-11', None])
    c3['m1_todas_E1_30_oct'] = {'30_oct_despues': pg.evaluate(LEER), 'errores': errs}; ctx.close()
    # C3b · lo mismo con la mutación «F1 sin "o después"» (en E1 no se ve: C1)
    ctx, pg, errs = nuevo(URL['sin_o_despues'], DOS, 80000, 'snowball', 30)
    pagar(pg, '2026-10-05', 'Préstamo'); dia(pg, '2026-10-30'); r30 = pg.evaluate(LEER); tarjeta = dict((n, m) for n, m in r30['P2'])
    si = [pg.evaluate(ADELANTAR, [n, tarjeta[n], '2026-11', None]) for n in ('Préstamo', 'Visa')]
    c3['mutacion_sin_o_despues_Préstamo → Visa'] = {'30_oct': r30, 'si': si, '30_oct_despues_de_si': pg.evaluate(LEER), 'errores': errs}; ctx.close()
    # C3c · pregunta 3 D (P1) con «Sí» en 1 A, y la Visa de octubre nunca se anota
    ctx, pg, errs = nuevo(URL['m1'], DOS, 80000, 'snowball', 30)
    pagar(pg, '2026-10-05', 'Préstamo'); dia(pg, '2026-10-30'); r30 = pg.evaluate(LEER)
    p1 = dict((n, m) for n, m in pg.evaluate("""()=>{const g=goneSum(S.debts,S.budget),E=f5Base(S.debts,S.budget,S.method,g),me=monthEnd(S.debts,S.budget,S.method,undefined,E,g);
      const ds=me?S.debts.map((d,i)=>({...d,balance:me.bal[i],xc:0})):S.debts;const sp=monthSplit(ds,S.budget,S.method);return S.debts.map((d,i)=>[d.name,sp.amount[i]]).filter(x=>x[1]>0);}"""))
    si = [pg.evaluate(ADELANTAR, [n, p1[n], '2026-11', None]) for n in ('Préstamo', 'Visa')]
    dia(pg, '2026-11-01'); c3['3D_si_sin_anotar_octubre'] = {'P1_30_oct': p1, 'si': si, '1_nov': pg.evaluate(LEER), 'errores': errs}; ctx.close()
    res['C3_E3_si_y_despues_octubre'] = c3
    # C4 · día de pago 15, Visa ₡60,000 (vence el 20), Préstamo (vence el 10), pregunta 3 en B: la tarjeta del 15 oct trae la Visa de octubre y el Préstamo de noviembre
    Q = [dict(DOS[0], due=20), dict(DOS[1], due=10)]
    c4 = {}
    for etq in ('prestamo_primero', 'visa_primero_monto_de_antes', 'visa_primero_monto_recalculado'):
        ctx, pg, errs = nuevo(URL['m1'], Q, 80000, 'snowball', 15)
        pagar(pg, '2026-10-10', 'Préstamo'); dia(pg, '2026-10-15'); r15 = pg.evaluate(LEER)
        visa_oct = next(r[1] for r in r15['filas'] if r[0] == 'Visa' and not r[2]); pres_nov = dict((n, m) for n, m in r15['P2'])['Préstamo']; pasos = []
        if etq == 'prestamo_primero':
            pasos.append(pg.evaluate(ADELANTAR, ['Préstamo', pres_nov, '2026-11', None])); pasos.append(pagar(pg, '2026-10-15', 'Visa', visa_oct))
        else:
            pasos.append(pagar(pg, '2026-10-15', 'Visa', visa_oct))
            m = pres_nov if etq.endswith('de_antes') else dict((n, x) for n, x in pg.evaluate(LEER)['P2'])['Préstamo']
            pasos.append(pg.evaluate(ADELANTAR, ['Préstamo', m, '2026-11', None]))
        dia(pg, '2026-11-01'); c4[etq] = {'15_oct': r15, 'pasos': pasos, '1_nov': pg.evaluate(LEER), 'errores': errs}; ctx.close()
    res['C4_dia15_pregunta3B'] = c4
    # C5 · K3 con funciones de la v7.64 (la proyección P2 = monthSplit con los saldos de hoy, sin pagos de noviembre)
    c5 = {}
    ctx, pg, errs = nuevo(URL['v764'], DOS, 80000, 'snowball', 30)
    pagar(pg, '2026-10-05', 'Préstamo'); pagar(pg, '2026-10-30', 'Visa'); dia(pg, '2026-10-30')
    c5['int1_E3_visa_anotada'] = pg.evaluate("""()=>{const f=sp=>S.debts.map((d,i)=>[d.name,sp.amount[i]]);return {bien:f(monthSplit(S.debts,S.budget,S.method)),mutacion_recInt_de_octubre:f(monthSplit(S.debts,S.budget,S.method,recInt(S.debts))),recInt:recInt(S.debts),saldos:S.debts.map(d=>d.balance)};}""")
    c5['d_min_E3'] = pg.evaluate("()=>S.debts.map(d=>[d.name,d.min])"); ctx.close()
    AB = [{'id': 'a1', 'name': 'Tienda A', 'type': 'card', 'balance': 100000, 'apr': 24, 'min': 10000, 'due': 8, 'ins': 0},
          {'id': 'b1', 'name': 'Tienda B', 'type': 'card', 'balance': 80000, 'apr': 24, 'min': 10000, 'due': 12, 'ins': 0}]
    ctx, pg, errs = nuevo(URL['v764'], AB, 60000, 'snowball', 30)
    dia(pg, '2026-10-03'); pg.evaluate("()=>{const d=S.debts[0],k=70000;S.payments.push({id:uid(),debt:d.id,date:localISO(),total:k,interest:0,ins:0,extra:true});d.balance=cents(d.balance-k);save(true);render(true);}")
    pagar(pg, '2026-10-08', 'Tienda A'); pagar(pg, '2026-10-12', 'Tienda B'); dia(pg, '2026-10-30')
    c5['xc_plata_extra_de_octubre'] = pg.evaluate("""()=>{const f=sp=>S.debts.map((d,i)=>[d.name,sp.amount[i]]),ds=S.debts.map(d=>({...d,xc:xcOf(d,'2026-10')}));
      return {saldos_hoy:S.debts.map(d=>[d.name,d.balance]),filas_octubre:monthPayments().map(x=>[x.d.name,x.amount,!!x.paid]),bien:f(monthSplit(S.debts,S.budget,S.method)),mutacion_xc_de_octubre:f(monthSplit(ds,S.budget,S.method)),xc:ds.map(d=>d.xc)};}""")
    c5['errores'] = errs; ctx.close()
    # el mismo, con saldos que hacen que el orden importe: B empieza más grande (120,000) y recibe la plata extra (70,000)
    AB2 = [dict(AB[0], balance=100000), dict(AB[1], balance=120000)]
    ctx, pg, errs = nuevo(URL['v764'], AB2, 60000, 'snowball', 30)
    dia(pg, '2026-10-03'); pg.evaluate("()=>{const d=S.debts[1],k=70000;S.payments.push({id:uid(),debt:d.id,date:localISO(),total:k,interest:0,ins:0,extra:true});d.balance=cents(d.balance-k);save(true);render(true);}")
    pagar(pg, '2026-10-08', 'Tienda A'); pagar(pg, '2026-10-12', 'Tienda B'); dia(pg, '2026-10-30')
    c5['xc_caso_2'] = pg.evaluate("""()=>{const f=sp=>S.debts.map((d,i)=>[d.name,sp.amount[i]]),ds=S.debts.map(d=>({...d,xc:xcOf(d,'2026-10')}));
      return {saldos_hoy:S.debts.map(d=>[d.name,d.balance]),filas_octubre:monthPayments().map(x=>[x.d.name,x.amount,!!x.paid]),bien:f(monthSplit(S.debts,S.budget,S.method)),mutacion_xc_de_octubre:f(monthSplit(ds,S.budget,S.method)),xc:ds.map(d=>d.xc)};}""")
    c5['errores_2'] = errs; ctx.close()
    res['C5_K3'] = c5
    b.close()
shutil.rmtree(tmp)
print(json.dumps(res, ensure_ascii=False, indent=1))
