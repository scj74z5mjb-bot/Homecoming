# Sonda P6 (6q.9 a) · «Ya pagué» de una compra a cuotas con un pago mayor que el saldo: «—» en las dos cajitas, sin «Sin intereses…», aviso rojo,
# y «Anotar el pago» no anota. Saldo ₡100,000; pagos ₡100,000, ₡100,000.5, ₡100,000.51, ₡100,001 y ₡150,000. También en dólares (saldo $100).
import os, json
from playwright.sync_api import sync_playwright
SET = """([cur,bal,v])=>{Object.assign(S,{onboarded:true,toured:true,planDone:true,demo:undefined,earned:[],cur,salary:900000,essentials:300000,budget:20000,payments:[],yearly:[],
  debts:[{id:'c1',name:'Refri a cuotas',type:'cuotas',balance:bal,apr:0,min:20000,due:15,ins:0}]});delete S.pro;save(true);render(true);shPay('c1',v);
  const e=document.getElementById('pTotal');e.value=String(v);e.dispatchEvent(new Event('input',{bubbles:true}));
  const tx=i=>{const x=document.getElementById(i);return x?x.textContent.replace(/\\s+/g,' ').trim():null;},n0=S.payments.length;
  const o={v,ypB:tx('ypB'),ypH:tx('ypH'),pOver:tx('pOver'),pWarn:tx('pWarn')};payConfirm('c1');o.anotado=S.payments.length>n0;o.saldo=S.debts[0].balance;closeSheet(true);return o;}"""
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME'))
    pg = b.new_context(timezone_id='America/Costa_Rica', locale='es-CR').new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.clock.set_fixed_time('2026-10-20T10:00:00-06:00'); pg.goto('file://' + os.path.abspath(os.environ['APP_HTML'])); pg.wait_for_timeout(300)
    out = [pg.evaluate(SET, ['₡', 100000, v]) for v in (100000, 100000.5, 100000.51, 100001, 150000)]
    out += [pg.evaluate(SET, ['$', 100, v]) for v in (100, 100.5, 100.51, 150)]
    b.close()
print(json.dumps({'casos': out, 'errores': errs}, ensure_ascii=False, indent=1))
