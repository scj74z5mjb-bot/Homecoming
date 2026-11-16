# Prueba del revisor, borrador v7.67 versión 6.1. 21 oct. Solo lee la app (PRO, proto/v770 @ 8c7d826).
# Los tres mutantes nuevos de K4 (C2 de la versión 6.1), cada uno contra la copia buena que imita M1 (las cuatro llamadas de shPay con el mes de la fila y
# payConfirm con el pago de noviembre guardado el 1 de noviembre):
#   · mut_upd_por_fecha: upd elige la línea con el mes de la fecha (se ve con ₡20,000);
#   · mut_payConfirm_sin_mes: payConfirm guarda el pago sin el mes de la fila (cuenta para octubre);
#   · mut_sync_fecha: sync usa el mes de la fila cuando cambia el monto y el de la fecha cuando cambia la fecha (la copia que el borrador dice «no corrida»).
# Uso: APP_HTML=/ruta/app/index.html CHROME=/ruta/chrome python3 -I e19b_rev.py
import os, sys, json, tempfile
from playwright.sync_api import sync_playwright
APP = os.environ['APP_HTML']; src = open(APP, encoding='utf-8').read(); CR = '-06:00'
ADV = "function ADV(d,ym){return S.payments.filter(p=>p.debt===d.id&&!p.extra&&p.date.slice(0,7)>ym).reduce((t,p)=>t+principalOf(p),0);}"
M1 = [("const start=debts.map((d,i)=>({...d,balance:cents(d.balance+own[i].reduce((t,p)=>t+principalOf(p),0)),xc:xcOf(d,ym)}))",
       "const start=debts.map((d,i)=>({...d,balance:cents(d.balance+own[i].reduce((t,p)=>t+principalOf(p),0)+ADV(d,ym)),xc:xcOf(d,ym)}))"),
      ("function monthBase(ds){return ds.map(d=>({...d,balance:cents(d.balance+monthRegular(d).reduce((t,p)=>t+principalOf(p),0)),xc:xcOf(d)}));}",
       ADV + "function monthBase(ds){return ds.map(d=>({...d,balance:cents(d.balance+monthRegular(d).reduce((t,p)=>t+principalOf(p),0)+ADV(d,localISO().slice(0,7))),xc:xcOf(d)}));}"),
      ("st=debts.map(d=>({...d,balance:cents(d.balance+own(d).reduce((t,p)=>t+principalOf(p),0))}))",
       "st=debts.map(d=>({...d,balance:cents(d.balance+own(d).reduce((t,p)=>t+principalOf(p),0)+ADV(d,ym))}))"),
      ("const x=row[d.id];if(x&&x.paid)return d.balance;", "const x=row[d.id];if(x&&x.paid)return cents(d.balance+ADV(d,ym));"),
      ("if(!x)return cents(d.balance+pi);", "if(!x)return cents(d.balance+ADV(d,ym)+pi);"),
      ("return x.clears?0:cents(Math.max(0,d.balance-(a-pi-pf)));", "return x.clears?0:cents(Math.max(0,d.balance+ADV(d,ym)-(a-pi-pf)));"),
      ("function shPay(id,amount){", "var HM=null;function shPay(id,amount){"),
      ("date:okDate($('pDate').value),total:tot", "date:HM?HM+'-01':okDate($('pDate').value),total:tot")]
ABRE = [("PI0=ty==='cuotas'?{field:0,key:null}:payInt(d,Number(amount)||0,ty==='loan'?insLeft(d,today.slice(0,7)):0,today.slice(0,7));",
         "PI0=ty==='cuotas'?{field:0,key:null}:payInt(d,Number(amount)||0,ty==='loan'?insLeft(d,HM||today.slice(0,7)):0,HM||today.slice(0,7));"),
        ("field('pIns',t('f_ins'),insLeft(d,today.slice(0,7)),'data-amt')", "field('pIns',t('f_ins'),insLeft(d,HM||today.slice(0,7)),'data-amt')")]
RESTO = [("const r=ty==='cuotas'?null:payInt(d,tot,ins,dt.slice(0,7));", "const r=ty==='cuotas'?null:payInt(d,tot,ins,HM||dt.slice(0,7));"),
         ("const v=insLeft(d,okDate($('pDate').value).slice(0,7));", "const v=insLeft(d,HM||okDate($('pDate').value).slice(0,7));"),
         ("const r=payInt(d,numK('pTotal'),$('pIns')?numK('pIns'):0,okDate($('pDate').value).slice(0,7))",
          "const r=payInt(d,numK('pTotal'),$('pIns')?numK('pIns'):0,HM||okDate($('pDate').value).slice(0,7))")]
PC = M1[-1]                      # payConfirm guarda el 1 de HM (M1 emulado)
M1_SIN_PC = M1[:-1]
FD = [("var HM=null;function shPay(id,amount){", "var HM=null,FD=0;function shPay(id,amount){"),
      ("$('pDate').addEventListener('input',()=>{sync();upd();});$('pDate').addEventListener('change',()=>{sync();upd();});",
       "$('pDate').addEventListener('input',()=>{FD=1;sync();FD=0;upd();});$('pDate').addEventListener('change',()=>{FD=1;sync();FD=0;upd();});")]
# las copias: la buena (las cuatro llamadas y payConfirm con el mes) y los tres mutantes nuevos de K4 de la versión 6.1
COPIAS = {'buena': (M1, ABRE + RESTO, []),
          'mut_upd_por_fecha': (M1, ABRE + RESTO[1:], []),
          'mut_payConfirm_sin_mes': (M1_SIN_PC, ABRE + RESTO, []),
          'mut_sync_fecha': (M1, ABRE + RESTO, FD)}
tmp = tempfile.mkdtemp(); URL = {'app': 'file://' + os.path.abspath(APP)}
for nom, (base, extra, despues) in COPIAS.items():
    s = src
    for a, c in base + extra:
        assert src.count(a) == 1, a[:60]
        s = s.replace(a, c)
    for a, c in despues:                       # sobre la copia ya parchada
        assert s.count(a) == 1, a[:60]
        s = s.replace(a, c)
    if despues: s = s.replace("HM||okDate($('pDate').value)", "(FD?null:HM)||okDate($('pDate').value)")
    os.makedirs(f'{tmp}/{nom}'); open(f'{tmp}/{nom}/index.html', 'w', encoding='utf-8').write(s); URL[nom] = 'file://' + f'{tmp}/{nom}/index.html'
SETUP = """([debts,budget,method,payday])=>{S.lang='es';S.cur='₡';S.onboarded=true;S.toured=true;S.planDone=true;S.demo=undefined;S.debts=debts.map(d=>({...d}));
  S.budget=budget;S.method=method;S.payday=payday;S.salary=650000;S.essentials=300000;S.fund={balance:0,monthly:0,log:[]};S.yearly=[];S.payments=[];S.aguinaldo=0;save(true);render(true);return true;}"""
LEER = """()=>{const mp=monthPayments(),R=simulate(S.debts,S.budget,S.method),e=planEndQ(S.debts,S.budget,S.method,R,mp);
  return {filas:mp.map(x=>[x.d.name,x.amount,!!x.paid,x.part||0]),terminas:e?monthShort(e.m,e.sh):null,saldo:S.debts[0].balance,
   pagos:S.payments.map(p=>[p.date,p.total,p.interest,p.ins])};}"""
# la hoja de noviembre: HM = mes de la fila; monto = el de la fila de noviembre (P1: ₡55,500, todo el pago al mes a la única deuda)
HOJA = """([hm,monto,tocar,anotar])=>{const d=S.debts[0];if(typeof HM!=='undefined')HM=hm;shPay(d.id,monto);const n=x=>($(x)&&$(x).querySelector('.num')||{}).textContent;
  const r={al_abrir:num('pInt'),baja_al_abrir:n('ypB'),linea_al_abrir:($('pOver')||{}).textContent};
  if(tocar){const e=$('pTotal');e.value=String(monto);e.dispatchEvent(new Event('input',{bubbles:true}));r.despues_de_escribir=num('pInt');r.baja_despues=n('ypB');r.linea_despues=($('pOver')||{}).textContent;}
  if(anotar){payConfirm(d.id);}else{closeSheet(true);} if(typeof HM!=='undefined')HM=null;return r;}"""
PAGAR = """([monto])=>{const d=S.debts[0];shPay(d.id,monto);payConfirm(d.id);return S.payments.length;}"""
E1 = [{'id': 't1', 'name': 'Tarjeta BAC', 'type': 'card', 'balance': 900000, 'apr': 36, 'min': 55500, 'due': 15, 'ins': 0}]
FECHA = """([hm,monto,f])=>{const d=S.debts[0];HM=hm;shPay(d.id,monto);const n=x=>($(x)&&$(x).querySelector('.num')||{}).textContent;const e=$('pTotal');e.value=String(monto);
  e.dispatchEvent(new Event('input',{bubbles:true}));const r={tras_monto:num('pInt')};const g=$('pDate');g.value=f;g.dispatchEvent(new Event('input',{bubbles:true}));g.dispatchEvent(new Event('change',{bubbles:true}));
  r.tras_fecha=num('pInt');r.baja=n('ypB');closeSheet(true);HM=null;return r;}"""
OCT = """()=>{const mp=monthPayments();return mp.map(x=>[x.d.name,x.amount,!!x.paid,x.paidTotal||0]);}"""
res = {}
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME'))
    def nuevo(url):
        ctx = b.new_context(locale='es-CR', timezone_id='America/Costa_Rica'); pg = ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.clock.set_fixed_time('2026-10-01T10:00:00' + CR); pg.goto(url); pg.wait_for_timeout(250); pg.evaluate(SETUP, [E1, 55500, 'snowball', 30]); return ctx, pg, errs
    def dia(pg, f): pg.clock.set_fixed_time(f + 'T10:00:00' + CR); pg.evaluate('()=>render(true)'); pg.wait_for_timeout(40)
    def pagar_fila(pg, f):
        dia(pg, f); a = next(r[1] for r in pg.evaluate(LEER)['filas'] if not r[2]); pg.evaluate(PAGAR, [a]); pg.wait_for_timeout(330); return a
    for nom in COPIAS:
        r = {}
        # ₡20,000 en la hoja de noviembre: la línea de abajo (upd)
        ctx, pg, errs = nuevo(URL[nom]); pagar_fila(pg, '2026-10-15'); dia(pg, '2026-10-30')
        r['c20000'] = pg.evaluate(HOJA, ['2026-11', 20000, True, False]); e1 = list(errs); ctx.close()
        # la fecha cambiada al 15 de octubre en la hoja de noviembre (sync)
        ctx, pg, errs = nuevo(URL[nom]); pagar_fila(pg, '2026-10-15'); dia(pg, '2026-10-30')
        r['fecha_15_oct'] = pg.evaluate(FECHA, ['2026-11', 55500, '2026-10-15']); e2 = list(errs); ctx.close()
        # anotada (escribiendo el monto): octubre, el 1 y el 2 de noviembre
        ctx, pg, errs = nuevo(URL[nom]); pagar_fila(pg, '2026-10-15'); dia(pg, '2026-10-30')
        r['hoja_nov'] = pg.evaluate(HOJA, ['2026-11', 55500, True, True]); pg.wait_for_timeout(330)
        dia(pg, '2026-10-30'); r['30_oct_filas'] = pg.evaluate(OCT); r['30_oct'] = pg.evaluate(LEER)
        dia(pg, '2026-11-01'); r['1_nov_filas'] = pg.evaluate(OCT); r['1_nov'] = pg.evaluate(LEER); dia(pg, '2026-11-02'); r['2_nov'] = pg.evaluate(LEER)
        r['errores'] = e1 + e2 + errs; res[nom] = r; ctx.close()
    b.close()
import shutil; shutil.rmtree(tmp)
print(json.dumps(res, ensure_ascii=False, indent=1))
