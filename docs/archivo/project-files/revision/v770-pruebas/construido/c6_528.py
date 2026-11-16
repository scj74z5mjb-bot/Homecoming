# Sonda: el estado 528 (semilla 7070) de r70_cuenta.py, donde pagar una fila con la hoja sin tocar movió q1 y q2 en 1.
import os, sys, json
sys.argv = ['x', '0', '7070']
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r70_cuenta.py'), encoding='utf-8').read()
src = src[:src.index('\nmain()')]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
g = {'__file__': os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r70_cuenta.py'), '__name__': 'sonda'}
exec(compile(src, 'r70_cuenta.py', 'exec'), g)
I = int(os.environ.get('I', '528'))
for i in range(I + 1): st = g['estado'](i)
from playwright.sync_api import sync_playwright
FILAS = """()=>{const p=monthParts();return {parts:p,rows:monthPayments().map(x=>({id:x.d.id,due:x.d.due,plan:x.plan,amount:x.amount,part:x.part,paidTotal:x.paidTotal,paid:x.paid})),quin:proQuin()&&(q=>({dA:q.dA,q1:q.q1,q2:q.q2}))(proQuin()),budget:S.budget,pays:S.payments.filter(p=>p.date>=localISO(paydays().last)).map(p=>[p.debt,p.date,p.total,p.interest,p.extra||false])};}"""
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME'))
    ctx = b.new_context(timezone_id='America/Costa_Rica', locale='es-CR', viewport={'width': 390, 'height': 900})
    pg = ctx.new_page(); pg.clock.set_fixed_time(f"{st['_hoy']}T{st['_hora']}:00-06:00"); pg.goto('file://' + os.path.abspath(os.environ['APP_HTML'])); pg.wait_for_timeout(300)
    pg.evaluate(g['SETUP'], [st])
    print('estado', json.dumps({k: st[k] for k in ('salary', 'essentials', 'budget', 'payday', 'method', '_hoy', '_hora', 'cur')}, ensure_ascii=False))
    print('deudas', json.dumps(st['debts'], ensure_ascii=False))
    a = pg.evaluate(FILAS); print('antes', json.dumps(a, ensure_ascii=False))
    A = pg.evaluate(g['LEER']); fila = next((r for r in A['rows'] if not r['paid'] and not r['gone'] and r['amount'] > 0), None)
    print('pago', fila)
    print(pg.evaluate(g['PAGAR'], [fila['id']]))
    a2 = pg.evaluate(FILAS); print('después', json.dumps(a2, ensure_ascii=False))
    b.close()
