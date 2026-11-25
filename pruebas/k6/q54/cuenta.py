"""Compara la cuenta Q54 de la app con ref_q54.py, sin modificar la referencia."""
import json
import os
from pathlib import Path
import sys
from decimal import Decimal
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'pruebas/k6/q54'))
import ref_q54 as REF

HOY = '2026-11-20'
CASOS = [
    ('revision', '₡', dict(id='a', name='Tarjeta', type='card', balance=440000, apr=36, min=46000, due=5, ins=0)),
    ('tarjeta_centimos', '₡', dict(id='b', name='Tarjeta', type='card', balance=1250000, apr=30, min=62500.40, due=15, ins=0)),
    ('prestamo_poliza', '₡', dict(id='c', name='Préstamo', type='loan', balance=5000000, apr=18, min=135000, due=10, ins=12500)),
    ('cuotas', '₡', dict(id='d', name='Compra', type='cuotas', balance=100000, apr=0, min=25000, due=12, ins=0)),
    ('dolares', '$', dict(id='e', name='Card', type='card', balance=2031, apr=24, min=73.52, due=5, ins=0)),
    ('saldo_bajo', '₡', dict(id='f', name='Tarjeta', type='card', balance=10000, apr=36, min=46000, due=5, ins=0)),
    ('interes_topado', '₡', dict(id='g', name='Tarjeta', type='card', balance=440000, apr=36, min=20000, due=5, ins=0)),
    ('prestamo_dolar', '$', dict(id='h', name='Loan', type='loan', balance=5000, apr=18, min=135.40, due=10, ins=12.33)),
    ('p15_centimos_saldo_bajo', '₡', dict(id='p15', name='Tarjeta', type='card', balance=10000, apr=36, min=46000.40, due=5, ins=0)),
    ('p3_prestamo_saldo_bajo', '₡', dict(id='p3l', name='Préstamo', type='loan', balance=5000, apr=36, min=46000, due=5, ins=0)),
    ('p3_cuotas_saldo_bajo', '₡', dict(id='p3c', name='Compra', type='cuotas', balance=10000, apr=0, min=33333.33, due=5, ins=0)),
    ('p17_poliza_centimos_tope', '₡', dict(id='p17', name='Préstamo', type='loan', balance=4400000, apr=36, min=50000, due=10, ins=10517.33)),
]

def estado(cur):
    return dict(lang='es', theme='light', cur=cur, onboarded=True, name='', nameAsked=True,
                salary=900000, hours=173, essentials=300000, payday=30, budget=100000,
                method='snowball', planDone=True, debts=[], fund=dict(balance=0, monthly=0, log=[]),
                yearly=[], aguinaldo=0, payments=[], startAt='2026-11-01', toured=True,
                tips=dict(today=True, debts=True, money=True, progress=True), pro=dict(on=True, g=[], q=dict(on=False, a=0)))

def numero(x):
    return Decimal(str(x)).quantize(Decimal('0.01'))

def guardar_ui(page, deuda, cur, hoy, payday):
    page.clock.set_fixed_time(__import__('datetime').datetime.fromisoformat(hoy + 'T10:00:00'))
    sale = page.evaluate('''([d,cur,e,hoy,payday])=>{try{closeSheet(true)}catch(e){}S=e;S.cur=cur;S.payday=payday;S.debts=[];S.payments=[];S.budget=500000;S.planDone=false;S.startAt=hoy.slice(0,8)+'01';save(true);tab='debts';render();
      wiz={step:5,debts:[d],budget:500000,fund:0,method:'snowball',more:100000,base:{debts:[],budget:100000,fund:0,method:'snowball'}};wizFinish();
      return document.getElementById('sheet').classList.contains('open')&&!!document.querySelector('[data-q54]')}''',
      [deuda, cur, estado(cur), hoy, payday])
    if not sale:
        return dict(sale=False, n=page.evaluate('()=>S.payments.length'))
    page.locator(f'[data-q54="{deuda["id"]}"]').check()
    page.locator('#q54Save').click()
    page.wait_for_timeout(30)
    return page.evaluate('''()=>({sale:true,n:S.payments.length,p:S.payments[S.payments.length-1],balance:S.debts[0].balance})''')

def principal():
    app = os.environ.get('APP', str(ROOT / 'app/index.html'))
    bien = total = 0
    errores = []
    def ok(cond, nombre, detalle):
        nonlocal bien, total
        total += 1
        if cond: bien += 1
        else: errores.append((nombre, detalle))
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.environ['CHROME'])
        page = browser.new_page(viewport=dict(width=390, height=844))
        page.clock.set_fixed_time(__import__('datetime').datetime(2026, 11, 20, 10, 0))
        page.goto('file://' + app)
        page.wait_for_function('()=>typeof window.__q54Pago==="function"')
        for nombre, cur, deuda in CASOS:
            esperado = REF.pago_antes(deuda, HOY, cur)
            recibido = page.evaluate('''([d,cur,e])=>{S=e;S.cur=cur;S.debts=[d];save(true);const B=d.balance,p=window.__q54Pago(d);return {p,B,despues:d.balance}}''',
                                     [deuda, cur, estado(cur)])
            for campo in ('total', 'interest', 'ins'):
                ok(numero(recibido['p'][campo]) == numero(esperado[campo]), f'{nombre}: {campo}',
                   dict(esperado=str(esperado[campo]), recibido=recibido['p'][campo]))
            ok(recibido['p']['date'] == esperado['fecha'], f'{nombre}: fecha', recibido['p'])
            ok(recibido['p']['antes'] == 1 and 'extra' not in recibido['p'], f'{nombre}: marcas', recibido['p'])
            ok(recibido['despues'] == recibido['B'], f'{nombre}: saldo quieto', recibido)
        for nombre, cur, deuda in CASOS[-4:]:
            esperado = REF.pago_antes(deuda, HOY, cur)
            recibido = guardar_ui(page, deuda, cur, HOY, 30)
            correcto = recibido['sale'] and recibido['n'] == 1 and recibido['balance'] == deuda['balance']
            correcto = correcto and recibido['p']['date'] == esperado['fecha'] and recibido['p']['antes'] == 1
            correcto = correcto and all(numero(recibido['p'][k]) == numero(esperado[k]) for k in ('total', 'interest', 'ins'))
            ok(correcto, f'{nombre}: botón Guardar contra referencia', dict(esperado=esperado, recibido=recibido))
        apariciones = 0
        for armar in (1, 5, 10, 15, 20, 25, 28, 30):
            for dia_deuda in (1, 5, 10, 15, 20, 25, 30):
                hoy = f'2026-11-{armar:02d}'
                deuda_fecha = dict(id='fecha', name='Tarjeta', type='card', balance=440000, apr=36, min=46000, due=dia_deuda, ins=0)
                esperado_sale = REF.debe_preguntar(deuda_fecha, hoy, (), nueva=True, dia_de_pago=30)
                apariciones += esperado_sale
                recibido = guardar_ui(page, deuda_fecha, '₡', hoy, 30)
                correcto = recibido['sale'] == esperado_sale
                if esperado_sale:
                    esperado = REF.pago_antes(deuda_fecha, hoy, '₡', dia_de_pago=30)
                    correcto = correcto and recibido['n'] == 1 and recibido['balance'] == deuda_fecha['balance']
                    correcto = correcto and recibido['p']['date'] == esperado['fecha']
                    correcto = correcto and all(numero(recibido['p'][k]) == numero(esperado[k]) for k in ('total', 'interest', 'ins'))
                else:
                    correcto = correcto and recibido['n'] == 0
                ok(correcto, f'fechas: armar {armar}, día de pago de la deuda {dia_deuda}', recibido)
        print(f'Q54 grilla explícita de fechas: {apariciones} de 56; cambia el día de pago de la deuda y payday personal queda en 30')
        page.clock.set_fixed_time(__import__('datetime').datetime(2026, 11, 20, 10, 0))
        d = CASOS[0][2]
        pago = page.evaluate('d=>window.__q54Pago(d)', d)
        saldo = page.evaluate('''([d,p,e])=>{S=e;S.debts=[d];S.payments=[p];save(true);shPays();document.getElementById('undoPay').click();return d.balance}''', [d, pago, estado('₡')])
        page.locator('#confirm [data-action="confirm-yes"]').click()
        page.wait_for_timeout(250)
        undo = page.evaluate('''()=>({balance:S.debts[0].balance,pagos:S.payments.length})''')
        ok(undo['balance'] == saldo and undo['pagos'] == 0, 'deshacer no sube el saldo', undo)
        validacion = page.evaluate('''([d,p,e])=>{S=e;S.startAt='2026-11-20';S.debts=[d];S.payments=[];save(true);const o=JSON.parse(JSON.stringify(shared()));
          o.payments=[p];const viejo={...p,date:'2026-10-05',id:'viejo'};
          const bueno=okShared(o)&&okFile(JSON.parse(JSON.stringify(o))),mal={...o,payments:[p,viejo]};return {ok:bueno,mal:!okShared(mal)&&!okFile(JSON.parse(JSON.stringify(mal)))}}''',
          [d, pago, estado('₡')])
        esperado_valido = REF.acepta_archivo([pago], HOY, start_at='2026-11-20')
        viejo = dict(pago, fecha='2026-10-05')
        esperado_mal = not REF.acepta_archivo([pago, viejo], HOY, start_at='2026-11-20')
        ok(validacion['ok'] == esperado_valido and validacion['mal'] == esperado_mal,
           'respaldo y archivo: aceptan el mes y rechazan otro', validacion)
        a = dict(id='pa', name='Tarjeta', type='card', balance=120000, apr=24, min=20000, due=5, ins=0)
        b = dict(id='pb', name='Préstamo', type='loan', balance=240000, apr=12, min=30000, due=20, ins=0)
        parcial = page.evaluate('''([a,b,e])=>{S=e;S.cur='₡';S.debts=[a,b];S.budget=150000;S.payments=[];save(true);const p=window.__q54Pago(a);S.payments=[p];save(true);
          const base=monthStart().find(d=>d.id==='pa').balance,r=monthPayments().find(x=>x.d.id==='pa');return {p,base,pagado:r.part,completa:!!r.paid,falta:r.amount,plan:r.plan}}''', [a, b, estado('₡')])
        esperado_inicio = REF.saldo_inicio_mes(a['balance'], [parcial['p']])
        ok(numero(parcial['base']) == numero(esperado_inicio), 'lo de más: saldo de inicio B + capital', parcial)
        ok(parcial['pagado'] == 20000 and not parcial['completa'] and parcial['falta'] > 0 and parcial['falta'] < parcial['plan'],
           'lo de más: la fila queda a medias y pide el resto', parcial)
        browser.close()
    for e in errores:
        print('FALLA', json.dumps(e, ensure_ascii=False, default=str))
    print(f'Q54 cuenta: {bien} de {total} contra ref_q54.py')
    assert bien == total

if __name__ == '__main__':
    principal()
