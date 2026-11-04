"""y06-no-sale · spec 6s.1 «Solo si hay dónde mostrarlo» y 6s.7 («no sale con todo pagado, con una deuda ni con solo cuotas agrupadas, incluido
el caso de una compra a cuotas sola como único pendiente: el marco y la fila de la demo tienen que coincidir o el paso no sale»).

Qué mide (con movimiento, 390 × 844), abriendo «¿Cómo funciona esta pantalla?» en Deudas:
  a) todo lo del mes pagado (tres deudas): 2 pasos (Tu plan, A cuál le toca primero), ninguno es el atajo;
  b) una sola deuda, con pago pendiente: 2 pasos (Tu plan, Probá sin miedo), ninguno es el atajo;
  c) las deudas pagadas y lo único pendiente son dos compras a cuotas (agrupadas en «Tus cuotas ›»): 2 pasos, ninguno es el atajo;
  d) las deudas pagadas y lo único pendiente es UNA compra a cuotas (que la v7.70 no agrupa: su fila en la lista lleva «Ya pagué»). Lectura
     (6s.1 y 6s.7 no dicen lo mismo, ver LEEME): pasa si el atajo no sale, o si sale con la demo en esa fila («Lentes»), la fila dentro del
     marco en cada cuadro y corrida ≥ 100 px con «Ya pagué» a la vista;
  en a–c, además, en el último paso y por 2 s: ningún «Ya pagué» a la vista en la pantalla ni un círculo gris (no hay demo inventada);
  e) 6s.1, último punto: los consejos salen por primera vez con todo pagado (2 pasos, sin atajo) y se terminan con «Listo»; al mes siguiente
     (reloj al 2 de noviembre, recarga: lo de octubre ya no cuenta y hay pendientes) «¿Cómo funciona esta pantalla?» trae el atajo, «3 de 3».
Los controles (ok_control_*) confirman con monthPayments() de la app que el escenario es el que se dice (solo de apoyo).
Con la v7.70: a–d pasan (no hay atajo), e falla.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7701 import (TX, RELOJ_NOV, base, todo_pagado, una_deuda, con_cuotas, ir, a_lista, a_carrusel, reposo, como_funciona, tarjeta_quieta, pasos,  # noqa: E402
                    cerrado, correr_atajo, revisar_demo, de, tx_app, color_token, esperar, solo_este)

ATAJO = TX['es']['ct_debts3_t']
PEND = """()=>{const mp=monthPayments().filter(x=>!x.paid&&x.amount>0);return {n:S.debts.length,pend:mp.map(x=>[x.d.name,x.d.type])}}"""
NADA_JS = r"""(paid)=>{const N=s=>String(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();let p=0,c=0;
  for(const b of document.querySelectorAll('#view button,#view [role=button]')){if(N(b.textContent)!==paid)continue;const r=b.getBoundingClientRect(),q=getComputedStyle(b);
    if(r.width<2||q.visibility==='hidden'||parseFloat(q.opacity)<0.1)continue;const h=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);if(h&&b.contains(h))p++}
  for(const e of document.body.querySelectorAll('*')){const w=e.offsetWidth;if(!(w>=20&&w<=90&&Math.abs(w-e.offsetHeight)<=3)||e.closest('#tour'))continue;const q=getComputedStyle(e),s=q.borderTopLeftRadius;
    if(!(s.includes('%')?parseFloat(s)>=45:parseFloat(s)>=w*.45))continue;const m=String(q.backgroundColor).match(/[\d.]+/g);if(!m||m.length<3)continue;const v=m.map(Number),a=v.length>3?v[3]:1;
    if(a<0.05||Math.max(v[0],v[1],v[2])-Math.min(v[0],v[1],v[2])>34||q.visibility==='hidden'||parseFloat(q.opacity)<0.05)continue;if(e.getBoundingClientRect().width>0)c++}
  return [p,c]}"""


async def sin_demo(pg, paid):
    """Por 2 s (10 miradas cada 200 ms: ventana fija para algo que NO debe pasar): ningún «Ya pagué» visible en la pantalla ni círculo gris."""
    peor = [0, 0]
    for _ in range(10):
        p, c = await pg.evaluate(NADA_JS, paid)
        peor = [max(peor[0], p), max(peor[1], c)]
        await esperar(pg, 200)
    return peor


async def caso(nueva):
    R = {}
    for k, est, n, t2 in (('a_todo_pagado', todo_pagado(), 2, 'ct_debts2_t'), ('b_una_deuda', una_deuda(), 2, 'ct_debts2one_t'),
                          ('c_solo_cuotas_agrupadas', con_cuotas(2), 2, 'ct_debts2_t')):
        ctx, pg, errs = await nueva(est=est)
        e = await pg.evaluate(PEND)
        R[f'info_{k}_escenario'] = e
        R[f'ok_control_{k}_escenario'] = (k.startswith('a') and e['n'] == 3 and not e['pend']) or (k.startswith('b') and e['n'] == 1 and len(e['pend']) == 1) or \
                                         (k.startswith('c') and e['n'] >= 2 and len(e['pend']) == 2 and all(x[1] == 'cuotas' for x in e['pend']))
        await ir(pg, 'debts')
        R[f'ok_control_{k}_abre'] = await como_funciona(pg)
        L = await pasos(pg)
        R[f'info_{k}_pasos'] = [(c['n'], c['t']) for c in L]
        R[f'ok_{k}_sin_atajo'] = bool(L) and not any(c['t'] == ATAJO for c in L)
        R[f'ok_{k}_{n}_pasos'] = [(c['n'], c['t']) for c in L] == [(de(1, n), await tx_app(pg, 'ct_debts1_t')), (de(2, n), await tx_app(pg, t2))]
        p, c = await sin_demo(pg, await tx_app(pg, 'paid_btn'))
        R[f'ok_{k}_sin_demo_inventada'] = p == 0 and c == 0
        R[f'info_{k}_paid_y_circulos'] = [p, c]
        R[f'errores_{k}'] = errs
        await ctx.close()

    # d) una compra a cuotas sola como único pendiente
    k = 'd_una_compra_a_cuotas_sola'
    ctx, pg, errs = await nueva(est=con_cuotas(1))
    e = await pg.evaluate(PEND)
    R[f'info_{k}_escenario'] = e
    R[f'ok_control_{k}_escenario'] = e['n'] >= 2 and e['pend'] == [['Lentes', 'cuotas']]
    cfg = {'demo': 'Lentes', 'ref': 'Tarjeta BAC', 'paid': await tx_app(pg, 'paid_btn'), 'title': ATAJO}
    await ir(pg, 'debts')
    await a_lista(pg)
    cfg['rest'] = await reposo(pg, 'Lentes', 'Tarjeta BAC') or 0
    R[f'info_{k}_reposo'] = cfg['rest']
    await a_carrusel(pg)
    R[f'ok_control_{k}_abre'] = await como_funciona(pg)
    L = await pasos(pg)
    R[f'info_{k}_pasos'] = [(c['n'], c['t']) for c in L]
    if any(c['t'] == ATAJO for c in L):
        # sale: la demo tiene que ir en la fila de «Lentes» y el marco tiene que contenerla. Se abre otra vez para medirla desde el paso de antes.
        await pg.click('#tourSkip'); await cerrado(pg)
        await como_funciona(pg)
        sale, vuelve, A = await correr_atajo(pg, cfg, len(L) - 1, observar=500)
        S = {}
        revisar_demo(S, sale, vuelve, A, await color_token(pg, '--apricot'))
        R[f'ok_{k}_si_sale_marco_y_fila_coinciden'] = bool(S.get('ok_marco_ilumina_la_fila') and S.get('ok_fila_se_corre_100') and S.get('ok_paid_visible_con_la_fila_corrida'))
        R[f'info_{k}_demo'] = {x: A.get(x) for x in ('marco', 'fila', 'max_off')}
    else:
        R[f'ok_{k}_si_sale_marco_y_fila_coinciden'] = True
        R[f'info_{k}'] = 'el atajo no sale (válido por 6s.1)'
    R[f'errores_{k}'] = errs
    await ctx.close()

    # e) primera vez sin pendientes; al mes siguiente, con «¿Cómo funciona esta pantalla?»
    k = 'e_despues_con_pendientes'
    ctx, pg, errs = await nueva(est=todo_pagado(tips={'today': True, 'money': True, 'pro': True, 'progress': True, 'progress2': True}))
    await ir(pg, 'debts')
    R[f'ok_control_{k}_salen_solos'] = await tarjeta_quieta(pg)
    L = await pasos(pg)
    R[f'info_{k}_octubre'] = [(c['n'], c['t']) for c in L]
    R[f'ok_{k}_octubre_sin_atajo'] = bool(L) and len(L) == 2 and not any(c['t'] == ATAJO for c in L)
    await pg.click('#tourNext')   # «Listo»
    await cerrado(pg)
    await pg.clock.set_fixed_time(RELOJ_NOV)
    await pg.reload()
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await esperar(pg, 600)
    e = await pg.evaluate(PEND)
    R[f'ok_control_{k}_noviembre_con_pendientes'] = len(e['pend']) >= 1 and await pg.evaluate("()=>!!S.tips&&S.tips.debts===true")
    await ir(pg, 'debts')
    R[f'ok_control_{k}_abre'] = await como_funciona(pg)
    L = await pasos(pg)
    R[f'info_{k}_noviembre'] = [(c['n'], c['t']) for c in L]
    R[f'ok_{k}_noviembre_sale_el_atajo'] = [(c['n'], c['t']) for c in L] == [(de(1, 3), await tx_app(pg, 'ct_debts1_t')), (de(2, 3), await tx_app(pg, 'ct_debts2_t')), (de(3, 3), ATAJO)]
    R[f'errores_{k}'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('y06-no-sale', caso)
