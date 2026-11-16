# Prueba del revisor, borrador v7.67 versión 6, conflicto 12 (la hoja «Ya pagué» de noviembre abierta el 30 de octubre). 21 oct. Solo lee la app.
# Copias temporales del PRO que imitan M1 (como E8/E19 de App, con código escrito aparte): el adelanto cuenta para noviembre y la base y el fin de mes
# suman los adelantados. En la hoja, HM = el mes de la fila. Además de E19, esta prueba:
#   · anota el pago (payConfirm guarda la fecha del 1 de HM, como el adelanto de E8) y lee «Terminás» el 30 de octubre y el 1 de noviembre;
#   · mira la hoja sin tocar (sin escribir el monto), y un monto menor que el interés de noviembre (la línea «Este pago no alcanza…», que elige upd);
#   · compara con el oráculo: la misma persona anota lo de noviembre el 1 de noviembre en el PRO tal cual.
# Uso: APP_HTML=/ruta/app/index.html CHROME=/ruta/chrome python3 -I e19_rev.py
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
SOLO_UPD = RESTO[:1]
COPIAS = {'hoja_hoy': [], 'hoja_abre': ABRE, 'hoja_abre_upd': ABRE + SOLO_UPD, 'hoja_todo': ABRE + RESTO}
tmp = tempfile.mkdtemp(); URL = {'app': 'file://' + os.path.abspath(APP)}
for nom, extra in COPIAS.items():
    s = src
    for a, c in M1 + extra:
        assert src.count(a) == 1, a[:60]
        s = s.replace(a, c)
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
    # el oráculo: lo de noviembre se anota el 1 de noviembre en el PRO tal cual, con la hoja sin tocar
    ctx, pg, errs = nuevo(URL['app']); o = {'oct_15': pagar_fila(pg, '2026-10-15')}; dia(pg, '2026-10-30'); o['30_oct'] = pg.evaluate(LEER)
    dia(pg, '2026-11-01'); o['1_nov_antes'] = pg.evaluate(LEER); o['nov_1'] = pagar_fila(pg, '2026-11-01'); dia(pg, '2026-11-02'); o['2_nov'] = pg.evaluate(LEER); o['errores'] = errs
    res['oraculo'] = o; ctx.close()
    for nom in COPIAS:
        for tocar in (False, True):
            ctx, pg, errs = nuevo(URL[nom]); r = {'oct_15': pagar_fila(pg, '2026-10-15')}; dia(pg, '2026-10-30')
            r['hoja_nov'] = pg.evaluate(HOJA, ['2026-11', 55500, tocar, True]); pg.wait_for_timeout(330)
            r['30_oct_despues'] = pg.evaluate(LEER); dia(pg, '2026-11-01'); r['1_nov'] = pg.evaluate(LEER); dia(pg, '2026-11-02'); r['2_nov'] = pg.evaluate(LEER)
            r['errores'] = errs; res[f'{nom}_{"escribe" if tocar else "sin_tocar"}'] = r; ctx.close()
    # un monto menor que el interés de noviembre (₡20,000 < ₡26,145): qué dice la línea de abajo (upd) sin anotar
    for nom in COPIAS:
        ctx, pg, errs = nuevo(URL[nom]); pagar_fila(pg, '2026-10-15'); dia(pg, '2026-10-30')
        res[f'{nom}_20000'] = {'hoja_nov': pg.evaluate(HOJA, ['2026-11', 20000, True, False]), 'errores': errs}; ctx.close()
    b.close()
import shutil; shutil.rmtree(tmp)
print(json.dumps(res, ensure_ascii=False, indent=1))
