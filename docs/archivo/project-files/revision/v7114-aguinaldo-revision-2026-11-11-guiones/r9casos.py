"""Revisión · 6bn.7 «restando» y 6bn.9 «Lo que sobra»: casos armados a mano, leídos en la hoja tal como se ve.
Uso: python3 r9casos.py <app_vieja_c9643d7c> <app_nueva_71b0bb94>
Por caso imprime: filas de la hoja en la app vieja y en la nueva («Para vos», sin elegir), si sale «Lo que sobra», y en la nueva,
las filas después de TOCAR «A tu ahorro» y después de tocar «Para vos» otra vez (y si la hoja sigue abierta y qué quedó guardado).
La referencia (fracciones, escrita desde el texto de 6bn.7 y 6bn.9) la calcula aparte ref9.py."""
import sys, json, asyncio
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from r9base import *

T = lambda bal, mn, **k: deuda('c', 'Tarjeta', 'card', bal, mn, 20, apr=0, **k)
def E(debts, pays, ess, fund, agu, budget, **k):
    return estado(debts, pays, essentials=ess, fund={'balance': fund, 'monthly': 0}, aguinaldo=agu, aguiYear=2026, budget=budget, salary=1500000, **k)

CASOS = [
 ('E1_ejemplo_spec', E([T(104500, 10000)], [], 300000, 0, 600000, 10000)),
 ('E2_ejemplo_dolares', E([T(199, 10)], [], 600, 0, 1200, 10, cur='$')),
 ('E3_ejemplo_ingles', E([T(104500, 10000)], [], 300000, 0, 600000, 10000, lang='en')),
 ('S1_sin_deudas', E([], [], 300000, 0, 600000, 0)),
 ('S2_sin_deudas_eligio_ahorro', E([], [], 300000, 0, 600000, 0, aguiSobra='fund')),
 ('S3_deuda_en_0_pagada_este_mes', E([T(0, 10000)], [pago('p1', 'c', '2026-12-02', 104500, 0)], 300000, 0, 600000, 10000, aguiSobra='fund')),
 ('T1_tope_falta_menor', E([T(104500, 10000)], [], 110000, 0, 600000, 10000)),
 ('T2_tope_falta_igual', E([T(104500, 10000)], [], 138500, 0, 600000, 10000)),
 ('T3_tope_falta_1_colon', E([T(104500, 10000)], [], 100000.17, 0, 600000, 10000)),
 ('T4_tope_con_ahorro', E([T(104500, 10000)], [], 300000, 650000.5, 600000, 10000)),
 ('F1_ahorro_lleno', E([T(104500, 10000)], [], 300000, 900000, 600000, 10000, aguiSobra='fund')),
 ('F2_ahorro_de_mas', E([T(104500, 10000)], [], 300000, 1000000, 600000, 10000, aguiSobra='fund')),
 ('B0_sin_lo_basico', E([T(104500, 10000)], [], 0, 0, 600000, 10000, aguiSobra='fund')),
 ('Z0_sobra_0', E([T(1000000, 10000)], [], 300000, 0, 600000, 10000, aguiSobra='fund')),
 ('Z1_sobra_1', E([T(219999, 10000)], [], 300000, 0, 600000, 10000)),
 ('G2_plan_termina_la_ultima', E([T(50000, 5000)], [], 300000, 0, 600000, 60000)),
 ('SAL_saldo_manda', E([T(30000.4, 10000)], [pago('p1', 'c', '2026-12-02', 10000, 0)], 300000, 0, 600000, 10000)),
 ('2D_sobra_no_va_a_otra', E([T(104500, 10000), deuda('b', 'Banco', 'loan', 3000000, 90000, 10, apr=0)], [], 300000, 0, 600000, 100000)),
 ('W1_valor_raro_FUND', E([T(104500, 10000)], [], 300000, 0, 600000, 10000, aguiSobra='FUND')),
 ('W2_valor_raro_true', E([T(104500, 10000)], [], 300000, 0, 600000, 10000, aguiSobra=True)),
 ('X1_impar_empate', E([T(104500, 10000)], [], 300000, 0, 600001, 10000)),
]

async def main():
    vieja, nueva_ = sys.argv[1:3]
    bv, bn = servir(vieja), servir(nueva_)
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])
        pv, ev = await nueva(br); pn, en = await nueva(br)
        for cid, est in CASOS:
            hoy = '2026-12-05'
            r = {'id': cid, 'est': est}
            ev.clear(); en.clear()
            await cargar(pv, bv, hoy, est); r['vieja'] = await hoja(pv)
            await cargar(pn, bn, hoy, est); r['col'] = await pn.evaluate(COL); r['nueva'] = await hoja(pn)
            if r['nueva'] and r['nueva']['pick']:
                r['tocar_ahorro'] = await tocar(pn, 'fund')
                r['tocar_vos'] = await tocar(pn, 'you')
                # recargar con «A tu ahorro» elegido: ¿se guarda?
                await tocar(pn, 'fund')
                await pn.reload(); await pn.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
                await pn.wait_for_timeout(120)
                r['recargar_ahorro'] = await hoja(pn)
            r['err'] = ev + en
            print(json.dumps(r, ensure_ascii=False), flush=True)
        # G2 por la pantalla: con «A tu ahorro» elegido, anotar el pago del mes de la última deuda con «Ya pagué»
        est = dict(CASOS[[c[0] for c in CASOS].index('G2_plan_termina_la_ultima')][1]); est = json.loads(json.dumps(est))
        en.clear()
        await cargar(pn, bn, '2026-12-05', est)
        r = {'id': 'G2b_por_la_pantalla_ya_pague'}
        r['antes'] = await hoja(pn)
        r['tocar_ahorro'] = await tocar(pn, 'fund')
        await pn.evaluate("()=>{closeSheet(true)}"); await pn.wait_for_timeout(100)
        r['fila_mes'] = await pn.evaluate("()=>monthPayments().map(x=>[x.d.name,x.amount,!!x.paid])")
        await pn.evaluate("()=>{const x=monthPayments()[0];shPay(x.d.id,Math.round(x.amount))}"); await pn.wait_for_timeout(200)
        r['hoja_pago'] = await pn.evaluate("()=>{const s=document.getElementById('sheet');return s.innerText.replace(/\\s+/g,' ').slice(0,300)}")
        await pn.click('#sheet [data-action=pay-confirm]'); await pn.wait_for_timeout(300)
        b = pn.locator('#sheet [data-action=pay-all][data-v="1"]')
        if await b.count() and await b.first.is_visible():
            await b.first.click(); await pn.wait_for_timeout(300)
        r['despues_debts'] = await pn.evaluate("()=>S.debts.map(d=>[d.name,d.balance])")
        r['despues_pagos'] = await pn.evaluate("()=>S.payments.map(p=>[p.debt,p.date,p.total])")
        r['col'] = await pn.evaluate(COL)
        r['despues'] = await hoja(pn)
        r['err'] = list(en)
        print(json.dumps(r, ensure_ascii=False), flush=True)
        await br.close()
asyncio.run(main())
