# Sonda: el mismo estado 528 en la v7.66 (sin PRO): ¿pagar con la hoja sin tocar deja ₡1 en la deuda?
import os, sys, json
sys.argv = ['x', '0', '7070']
AQ = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(AQ, 'r70_cuenta.py'), encoding='utf-8').read(); src = src[:src.index('\nmain()')]
sys.path.insert(0, AQ)
g = {'__file__': os.path.join(AQ, 'r70_cuenta.py'), '__name__': 'sonda'}; exec(compile(src, 'r70_cuenta.py', 'exec'), g)
I = int(os.environ.get('I', '528'))
for i in range(I + 1): st = g['estado'](i)
st = dict(st); st.pop('pro', None)
from playwright.sync_api import sync_playwright
SET = """([s])=>{const o=JSON.parse(JSON.stringify(s));delete o._hoy;delete o._hora;Object.assign(S,{onboarded:true,toured:true,planDone:true,demo:undefined,aguinaldo:0,hours:173,earned:[]},o);save(true);render(true);return true;}"""
FILAS = """()=>({rows:monthPayments().map(x=>({id:x.d.id,due:x.d.due,plan:x.plan,amount:x.amount,part:x.part})),bal:S.debts.map(d=>[d.id,d.balance]),pays:S.payments.map(p=>[p.debt,p.date,p.total,p.interest])})"""
PAY = """([id])=>{const x=monthPayments().find(r=>r.d.id===id);shPay(id,x.amount);const h=document.querySelector('#sheet').innerText.replace(/\\s+/g,' ').slice(0,300);payConfirm(id);render(true);return {amount:x.amount,hoja:h};}"""
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME'))
    pg = b.new_context(timezone_id='America/Costa_Rica', locale='es-CR').new_page()
    pg.clock.set_fixed_time(f"{st['_hoy']}T{st['_hora']}:00-06:00"); pg.goto('file://' + os.path.abspath(os.environ['APP_HTML'])); pg.wait_for_timeout(300)
    pg.evaluate(SET, [st]); print('antes', json.dumps(pg.evaluate(FILAS), ensure_ascii=False))
    print('pago', json.dumps(pg.evaluate(PAY, ['d1']), ensure_ascii=False))
    print('después', json.dumps(pg.evaluate(FILAS), ensure_ascii=False))
    b.close()
