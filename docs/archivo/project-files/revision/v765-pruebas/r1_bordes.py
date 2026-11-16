# Prueba del revisor · v7.65 · R1, tres bordes de la hoja «Ya pagué» en las dos versiones. Solo lee.
# 1) compra a cuotas con un pago mayor que el saldo; 2) tarjeta con un pago mayor que el saldo; 3) total en 0.
import os, json
from playwright.sync_api import sync_playwright
V = {'v764': os.environ['V764'], 'v765': os.environ['V765']}
SETUP = """([debts])=>{S.lang='es';S.cur='₡';S.onboarded=true;S.toured=true;S.planDone=true;S.debts=debts;S.payments=[];S.budget=200000;S.method='snowball';S.payday=30;S.salary=650000;S.hours=173;
  S.essentials=300000;S.fund={balance:0,monthly:0,log:[]};S.yearly=[];save(true);render(true);return true;}"""
CASOS = [('cuotas_mayor', {'id':'d0','name':'Zapatos','type':'cuotas','balance':100000,'apr':0,'min':10000,'due':10,'ins':0}, 200000, []),
         ('tarjeta_mayor', {'id':'d0','name':'Tarjeta','type':'card','balance':17000,'apr':36,'min':5000,'due':10,'ins':0}, 45000, []),
         ('total_cero', {'id':'d0','name':'Tarjeta','type':'card','balance':170000,'apr':36,'min':5000,'due':10,'ins':0}, 20000, [('pTotal','0')])]
LEER = """()=>{const g=id=>document.getElementById(id),tx=id=>g(id)?g(id).textContent.replace(/\\s+/g,' ').trim():null,nm=id=>{const e=g(id);return e&&e.querySelector('.num')?e.querySelector('.num').textContent:null};
  return {B:nm('ypB'),H:nm('ypH'),warn:tx('pWarn'),over:tx('pOver'),sum:tx('ypSum'),prev:tx('pPrev'),i:g('pInt')?g('pInt').value:null};}"""
GUARDAR = """()=>{const d=S.debts[0],n0=S.payments.length;payConfirm('d0');const p=S.payments[S.payments.length-1];return {saved:S.payments.length>n0,rec:p?{total:p.total,interest:p.interest,ins:p.ins}:null,saldo:d.balance,
  warn:document.getElementById('pWarn')?document.getElementById('pWarn').textContent.trim():null,prev:document.getElementById('pPrev')?document.getElementById('pPrev').textContent.trim():null};}"""
out = {}
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME'))
    for k, path in V.items():
        pg = b.new_page(locale='es-CR', timezone_id='America/Costa_Rica'); pg.clock.set_fixed_time('2026-10-20T10:00:00-06:00'); pg.goto('file://' + os.path.abspath(path)); pg.wait_for_timeout(300)
        for nom, d, monto, ed in CASOS:
            pg.evaluate(SETUP, [[d]]); pg.evaluate("([a])=>{closeSheet&&closeSheet(true);shPay('d0',a);}", [monto])
            for fid, v in ed: pg.evaluate("([i,v])=>{const e=document.getElementById(i);e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));}", [fid, v])
            out.setdefault(nom, {})[k] = {'antes': pg.evaluate(LEER), 'al_anotar': pg.evaluate(GUARDAR)}
    b.close()
print(json.dumps(out, ensure_ascii=False, indent=1))
