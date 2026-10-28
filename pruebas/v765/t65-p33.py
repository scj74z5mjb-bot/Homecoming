"""t65-p33 · spec 6n.10 (P33; LENGUAJE 21 y 24; W4 «c»; PF6; 8f 10 B; maqueta Q, yp-3) con la A de 65-P1 (Wilmer, 20 oct, 01:56:57Z): la hoja «Ya pagué».

De arriba abajo (6n.10 a–l):
  - el nombre de la deuda, «Total pagado» (f_total) y el monto grande (#pTotal);
  - debajo del monto, los avisos: pay_bad y el de «debe» (overMsg), a la vista (65-Q4);
  - dos cajitas, «Bajó la deuda» (dh_principal) y «Horas a casa» (dh_hours); en columna debajo de 360;
    lo que baja = mín(total − intereses − pólizas, saldo); las horas = piso((pagado antes + lo que baja) ÷ (salario ÷ horas)) − piso(pagado antes ÷ …);
    con intereses + pólizas más que el pago, las dos dicen «—» y «Anotar el pago» no anota;
  - con la A de 65-P1: debajo de las cajitas, una línea (#pOver): F3 «Lo que pagás por encima de los intereses baja tu deuda y trae horas a casa.»
    (en compras a cuotas, «Sin intereses: todo lo que pagás baja la deuda.»), o, si el pago no alcanza para los intereses del mes, «Este pago no
    alcanza…» en su lugar; nunca las dos, y F3 nunca dos veces;
  - «Cambiar intereses o fecha» (en compras a cuotas, «Cambiar la fecha»), cerrado al abrir; cerrado dice «Intereses {interes} · {date}»,
    «Intereses y pólizas {interes} · {date}» o «Fecha: {date}» ({interes} = intereses + pólizas de los campos; {date} la fecha larga), en uno o dos
    renglones, sin texto escondido (65-Q16); adentro, los campos, #pHint (solo la línea de U2; vacío con tasa 0 y en compras a cuotas) y la fecha;
  - los campos se llenan solos (PF6): la póliza arranca con lo que falta del mes (insLeft, 8e.4: con la póliza ya anotada este mes, 0);
  - abajo, «Anotar el pago» y «Homecoming nunca mueve plata, solo anota.» (sh_pay_sub);
  - los ids pTotal, pInt, pIns, pDate, pHint y data-action="pay-confirm" no cambian; lo que se guarda es lo de la v7.64:
    {debt, date, total, interest: intereses + (lo que pasa del saldo), ins}.
Los números esperados salen de las cuentas de arriba, escritas aquí con el estado crudo y los valores de los campos (no de la pantalla de la v7.64).
Control: la hoja abre con el monto pedido; la deuda queda con su saldo menos lo que bajó.
Con la v7.64 falla: no hay cajitas ni «Cambiar intereses o fecha», y la línea de abajo es pay_preview.
Mutantes: d.ins en vez de insLeft(); pay_int_over adentro del desplegable; F3 dos veces (afuera y en #pHint) con tasa 0; F3 y «Este pago no
alcanza…» juntos; el resumen cortado con «…» en un renglón.
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v765 import solo_este, estado, deuda, pago, esperar, money, RENGLONES_JS  # noqa: E402

TX = {'es': {'f3': 'Lo que pagás por encima de los intereses baja tu deuda y trae horas a casa.', 'f3c': 'Sin intereses: todo lo que pagás baja la deuda.',
             'over': 'Este pago no alcanza para los intereses del mes', 'more': 'Cambiar intereses o fecha', 'more_c': 'Cambiar la fecha',
             'sum': 'Intereses {interes} · {date}', 'sum_i': 'Intereses y pólizas {interes} · {date}', 'sum_c': '{date}',
             'b': 'Bajó la deuda', 'h': 'Horas a casa', 'tot': 'Total pagado', 'sub': 'Homecoming nunca mueve plata, solo anota.',
             'bad': 'Los intereses y las pólizas no pueden ser más que el pago.', 'debe': 'Zapatos debe ₡100,000.', 'u2': 'Calculado con tu tasa'},
      'en': {'f3': 'What you pay above the interest lowers your debt and brings hours home.', 'f3c': 'No interest: everything you pay lowers the debt.',
             'over': "This payment doesn't cover this month's interest", 'more': 'Change interest or date', 'more_c': 'Change the date',
             'sum': 'Interest {interes} · {date}', 'sum_i': 'Interest and insurance {interes} · {date}', 'sum_c': '{date}',
             'b': 'Lowered the debt', 'h': 'Hours home', 'tot': 'Total paid', 'sub': 'Homecoming never moves money, it only records.',
             'bad': 'Interest and insurance cannot be more than the payment.', 'debe': 'Zapatos owes ₡100,000.', 'u2': 'Worked out with your rate'}}
FECHA = {'es': '2 de octubre de 2026', 'en': 'October 2, 2026'}


def EST(lang, debts, payments=()):
    return estado(debts, list(payments), lang=lang, name='Ana', nameAsked=True)


# caso: (deudas, pagos, id, monto, tipo de la línea de abajo, póliza que se espera en el campo al abrir)
CASOS = {
    'tarjeta': ([deuda('a', 'Tarjeta', 'card', 310000, 15000, 5, apr=36)], [], 'a', 40000, 'f3', None),
    'poliza': ([deuda('b', 'Préstamo', 'loan', 900000, 40000, 15, apr=20, ins=3000)], [], 'b', 45000, 'f3', 3000),
    'poliza_ya': ([deuda('b', 'Préstamo', 'loan', 900000, 40000, 15, apr=20, ins=3000)],
                  [dict(pago('q1', 'b', '2026-10-01', 20000, 15000), ins=3000)], 'b', 30000, 'f3', 0),
    'cuotas': ([deuda('z', 'Zapatos', 'cuotas', 100000, 20000, 10)], [], 'z', 20000, 'f3c', None),
    'no_alcanza': ([deuda('a', 'Tarjeta', 'card', 1000000, 50000, 5, apr=36)], [], 'a', 20000, 'over', None),
    'tasa_0': ([deuda('m', 'Mamá', 'loan', 200000, 20000, 20, apr=0)], [], 'm', 20000, 'f3', 0),
    'mas_que_saldo': ([deuda('a', 'Tarjeta', 'card', 10000, 5000, 5, apr=36)], [], 'a', 50000, 'f3', None),
}
LEER = RENGLONES_JS + r"""()=>{const S_=document.getElementById('sheet');if(!S_||!S_.classList.contains('open'))return null;const n=x=>(x||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
  const g=id=>document.getElementById(id),R=e=>{if(!e)return null;const r=e.getBoundingClientRect();return {t:r.top,b:r.bottom,l:r.left,r:r.right,w:r.width}};
  const cj=[...S_.querySelectorAll('.cajita')],det=S_.querySelector('details'),sm=det&&det.querySelector('summary'),small=sm&&sm.querySelector('small');
  const over=g('pOver'),hint=g('pHint'),btn=S_.querySelector('[data-action=pay-confirm]');
  const warn=[...S_.querySelectorAll('.warn')].filter(e=>e.offsetParent!==null&&n(e.textContent)).map(e=>({txt:n(e.textContent),...R(e)}));
  const tail=btn?[...S_.querySelectorAll('p')].filter(p=>btn.compareDocumentPosition(p)&Node.DOCUMENT_POSITION_FOLLOWING).map(p=>n(p.textContent)):[];
  return {ids:['pTotal','pInt','pIns','pDate','pHint'].filter(i=>!!g(i)),btn:!!btn,total:g('pTotal')?g('pTotal').value:null,
    int:g('pInt')?numK('pInt'):0,ins:g('pIns')?numK('pIns'):0,
    caj:cj.map(c=>({eb:n((c.querySelector('.eyebrow')||{}).textContent),num:n((c.querySelector('.num')||{}).textContent),...R(c)})),
    over:over?n(over.textContent):null,overDentro:!!(over&&det&&det.contains(over)),overVis:!!(over&&over.offsetParent!==null),
    hint:hint?n(hint.textContent):null,hintDentro:!!(hint&&det&&det.contains(hint)),
    detOpen:det?det.open:null,more:sm?n(sm.firstChild&&sm.firstChild.nodeType===3?sm.firstChild.textContent:(sm.querySelector('span')||sm).childNodes[0].textContent):null,
    sum:small?n(small.textContent):null,sumLin:small?renglones(small):null,sumCorta:small?small.scrollWidth>small.clientWidth+1:null,
    total_r:R(g('pTotal')),warn,texto:n(S_.innerText),tail,ancho:innerWidth,
    nombre:n((S_.querySelector('.yp-n')||{}).textContent),lbl:n(((S_.querySelector('label[for=pTotal]'))||{}).textContent)}}"""


def horas(est, k):
    hr = est['salary'] / est.get('hours', 173)
    pp = sum(max(0, p['total'] - p['interest'] - p.get('ins', 0)) for p in est['payments'])
    return math.floor((pp + k) / hr + 1e-9) - math.floor(pp / hr + 1e-9)


async def abrir(pg, did, monto):
    await pg.evaluate("([i,m])=>shPay(i,m)", [did, monto]); await esperar(pg, 650)


async def caso(nueva):
    R = {}
    for lang in ('es', 'en'):
        T = TX[lang]
        for nom, (ds, ps, did, monto, linea, ins0) in CASOS.items():
            for W, H in ((440, 956), (320, 568)):
                est = EST(lang, ds, ps)
                ctx, pg, errs = await nueva(W, H, est=est)
                await abrir(pg, did, monto)
                x = await pg.evaluate(LEER)
                kk = f'{lang}_{nom}_{W}'
                R[f'info_{kk}'] = x
                R[f'ok_control_{kk}_hoja_con_el_monto'] = bool(x) and (x['total'] or '').replace(',', '') == str(monto)
                if not x:
                    await ctx.close(); continue
                d = ds[0]; cuo = d['type'] == 'cuotas'
                R[f'ok_{kk}_ids_iguales'] = x['btn'] and x['ids'] == (['pTotal', 'pDate', 'pHint'] if cuo else ['pTotal', 'pInt', 'pIns', 'pDate', 'pHint'] if d['type'] == 'loan' else ['pTotal', 'pInt', 'pDate', 'pHint'])
                R[f'ok_{kk}_arriba_nombre_y_total_pagado'] = x['nombre'] == d['name'] and x['lbl'] == T['tot']
                if ins0 is not None and d['type'] == 'loan':
                    R[f'ok_{kk}_poliza_arranca_con_lo_que_falta'] = abs(x['ins'] - ins0) < .005
                pr = monto - x['int'] - x['ins']; k = min(pr, d['balance'])
                cj = x['caj']
                R[f'ok_{kk}_dos_cajitas'] = len(cj) == 2 and cj[0]['eb'] == T['b'] and cj[1]['eb'] == T['h']
                if len(cj) == 2:
                    R[f'ok_{kk}_bajo_la_deuda'] = cj[0]['num'] == money(k)
                    R[f'ok_{kk}_horas_a_casa'] = cj[1]['num'] == f'{horas(est, k):,} h'
                    R[f'ok_{kk}_cajitas_{"en_columna" if W < 360 else "lado_a_lado"}'] = (cj[1]['t'] >= cj[0]['b'] - .5) if W < 360 else (abs(cj[0]['t'] - cj[1]['t']) < 1 and cj[1]['l'] > cj[0]['r'])
                    R[f'ok_{kk}_cajitas_debajo_del_monto'] = bool(x['total_r']) and cj[0]['t'] >= x['total_r']['b']
                # la línea de debajo de las cajitas (65-P1 A)
                f3 = T['f3c'] if cuo else T['f3']
                if linea == 'over':
                    R[f'ok_{kk}_no_alcanza_a_la_vista'] = (x['over'] or '').startswith(T['over']) and x['overVis'] and not x['overDentro']
                    R[f'ok_{kk}_sin_f3_con_no_alcanza'] = T['f3'] not in x['texto']
                    R[f'ok_{kk}_phint_sin_no_alcanza'] = T['over'] not in (x['hint'] or '')
                else:
                    R[f'ok_{kk}_f3_afuera_debajo_de_las_cajitas'] = x['over'] == f3 and x['overVis'] and not x['overDentro']
                    R[f'ok_{kk}_f3_una_sola_vez'] = x['texto'].count(f3) == 1
                    R[f'ok_{kk}_sin_no_alcanza'] = T['over'] not in x['texto']
                if len(cj) == 2 and x['over'] is not None:
                    yo = await pg.evaluate("()=>document.getElementById('pOver').getBoundingClientRect().top")
                    R[f'ok_{kk}_linea_debajo_de_las_cajitas'] = yo >= cj[1]['b'] - .5
                # #pHint adentro: solo la línea de U2; vacío con tasa 0 y en compras a cuotas
                R[f'ok_{kk}_phint_adentro'] = x['hintDentro']
                if cuo or d.get('apr') == 0:
                    R[f'ok_{kk}_phint_vacio'] = x['hint'] == ''
                elif linea == 'f3':
                    R[f'ok_{kk}_phint_con_la_linea_de_u2'] = (x['hint'] or '').startswith(T['u2'])
                # «Cambiar intereses o fecha», cerrado, con el resumen
                R[f'ok_{kk}_desplegable_cerrado'] = x['detOpen'] is False
                R[f'ok_{kk}_desplegable_dice'] = x['more'] == (T['more_c'] if cuo else T['more'])
                fecha = FECHA[lang]
                esp = T['sum_c'].replace('{date}', fecha) if cuo else (T['sum_i'] if x['ins'] > 0 else T['sum']).replace('{interes}', money(x['int'] + x['ins'])).replace('{date}', fecha)
                R[f'ok_{kk}_resumen'] = x['sum'] == esp
                R[f'ok_{kk}_resumen_uno_o_dos_renglones_sin_cortar'] = x['sumLin'] in (1, 2) and x['sumCorta'] is False
                # abajo
                R[f'ok_{kk}_sh_pay_sub_debajo_del_boton'] = T['sub'] in x['tail']
                R[f'ok_{kk}_sin_avisos'] = not x['warn']
                # anotar: lo guardado es lo de la v7.64
                if W == 440:
                    n0 = await pg.evaluate("()=>S.payments.length")
                    await pg.click('#sheet [data-action=pay-confirm]'); await esperar(pg, 900)
                    # v7.70.2, spec 6t.4 B: con menos de lo que el plan le pone este mes, la app pregunta «¿Pagaste todo…?»; «No, me falta pagar» guarda lo mismo que antes
                    if await pg.evaluate("()=>!!document.querySelector('#sheet [data-action=pay-all][data-v=\"0\"]')"):
                        R[f'info_{kk}_pregunta_6t4'] = True
                        await pg.click('#sheet [data-action=pay-all][data-v="0"]'); await esperar(pg, 900)
                    p = await pg.evaluate("()=>{const p=S.payments[S.payments.length-1];return {n:S.payments.length,p,bal:S.debts.find(d=>d.id===p.debt).balance}}")
                    want = {'debt': did, 'date': '2026-10-02', 'total': monto, 'interest': round(x['int'] + pr - k, 2), 'ins': x['ins']}
                    got = {q: p['p'].get(q) for q in want}
                    R[f'info_{kk}_guardado'] = got
                    R[f'ok_{kk}_guarda_lo_mismo_que_la_v764'] = p['n'] == n0 + 1 and all(abs(got[q] - want[q]) < .005 if isinstance(want[q], (int, float)) else got[q] == want[q] for q in want)
                    R[f'ok_control_{kk}_saldo_baja'] = abs(p['bal'] - max(0, d['balance'] - k)) < .005
                R[f'errores_{kk}'] = errs; await ctx.close()
        # avisos debajo del monto (65-Q4) y «—» con un pago imposible (6n.10 e)
        ctx, pg, errs = await nueva(390, 844, est=EST(lang, [deuda('a', 'Tarjeta', 'card', 310000, 15000, 5, apr=36)]))
        await abrir(pg, 'a', 40000)
        await pg.evaluate("()=>{const d=document.querySelector('#sheet details');if(d)d.open=true}")
        await pg.fill('#pInt', '50,000'); await esperar(pg, 300)
        x = await pg.evaluate(LEER)
        R[f'info_{lang}_imposible'] = x
        R[f'ok_{lang}_imposible_aviso_debajo_del_monto'] = bool(x) and any(w['txt'] == T['bad'] and w['t'] >= x['total_r']['b'] - .5 and (not x['caj'] or w['b'] <= x['caj'][0]['t'] + .5) for w in x['warn'])
        R[f'ok_{lang}_imposible_cajitas_con_raya'] = bool(x) and [c['num'] for c in x['caj']] == ['—', '—']
        n0 = await pg.evaluate("()=>S.payments.length")
        await pg.click('#sheet [data-action=pay-confirm]'); await esperar(pg, 500)
        R[f'ok_{lang}_imposible_no_anota'] = await pg.evaluate("(n)=>S.payments.length===n", n0)
        R[f'errores_{lang}_imposible'] = errs; await ctx.close()
        ctx, pg, errs = await nueva(390, 844, est=EST(lang, [deuda('z', 'Zapatos', 'cuotas', 100000, 20000, 10), deuda('a', 'Tarjeta', 'card', 310000, 15000, 5, apr=36)]))
        await abrir(pg, 'z', 20000)
        await pg.fill('#pTotal', '150,000'); await esperar(pg, 300)
        x = await pg.evaluate(LEER)
        R[f'info_{lang}_debe'] = x
        deb = T['debe'] if lang == 'es' else 'Zapatos owes ₡100,000.'
        R[f'ok_{lang}_debe_debajo_del_monto'] = bool(x) and any(w['txt'].startswith(deb) and w['t'] >= x['total_r']['b'] - .5 and (not x['caj'] or w['b'] <= x['caj'][0]['t'] + .5) for w in x['warn'])
        R[f'errores_{lang}_debe'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t65-p33', caso)
