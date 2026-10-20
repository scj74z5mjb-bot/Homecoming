"""t65-p26 · spec 6n.4 a, b y d (P26; L32 2c; O4 «c»; maqueta O) [Revisión R2], con 65-Q19 (v7.65.1): el estado de cada salida en «Tu mes».

Fila «Tus deudas» (la línea chica, debajo del nombre):
  - «Pagadas este mes ✓» (mn_o_debts_done, ya existe) cuando debtsDone: todas las filas pagadas y lo pagado suma al menos el pago al mes;
  - si no, con filas en «Pagos de este mes» (las de monthPayments()): «Pagadas {n} de {m}» con al menos una fila pagada entera, «Por pagar» con
    ninguna; una fila con un pago a medias no cuenta; una deuda quitada con un pago de este mes entra en {n} y en {m};
  - sin ninguna deuda con saldo: «Tus pagos de este mes» (mn_o_debts_s) o «Pagadas este mes ✓», nunca «Por pagar» ni «Pagadas {n} de {m}».
  El monto no cambia: −{pago al mes}.
Fila del ahorro: «Ahorro de emergencia»; «Apartado ✓» (mn_o_fund_done, ya existe) cuando lo apartado desde el último día de pago llega al ahorro al
mes (con ahorro al mes 0: cualquier monto), «Por apartar» mientras no (también a medias, 65-Q8).

Lo esperado sale de un modelo escrito aquí desde el spec, con el estado crudo:
  - las deudas de EST (Tarjeta BAC mín. 15,000, Préstamo cuota 40,000, Visa mín. 8,000; pago al mes 100,000). Un pago «entero» es de 100,000, más
    que la parte del mes de cualquier deuda (como mucho mínimo + lo de más = 8,000 + 37,000); uno «a medias» es de 1,000, menos que cualquier mínimo.
    Así {n} no depende de cuál deuda se lleva lo de más: n = deudas con pago entero (más las quitadas con pago), m = deudas con saldo + quitadas con pago;
  - el último día de pago es el 30 de setiembre (día de pago 30, hoy 2 de octubre); lo apartado cuenta desde ese día, entradas positivas.
Los textos nuevos se copian del spec (tabla T1); los que ya existían se leen del diccionario.
Con 015aad1 falla: la línea chica de deudas dice «Al mes, en total» y la del ahorro «En otra cuenta o en un bolsillo de tu banco».
Mutantes que tiene que agarrar: contar el pago a medias como pagado; dejar fuera las deudas quitadas; «Apartado ✓» con un apartado a medias.
"""
import datetime, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v765 import solo_este, EST, a_pestana, js, t, deuda, pago, money  # noqa: E402

TX = {'es': {'nm': 'Pagadas {n} de {m}', 'to_pay': 'Por pagar', 'fund': 'Ahorro de emergencia', 'fund_to': 'Por apartar'},
      'en': {'nm': 'Paid {n} of {m}', 'to_pay': 'To pay', 'fund': 'Emergency savings', 'fund_to': 'To set aside'}}
HOY = datetime.date(2026, 10, 2)
NM_RE = {'es': r'Pagadas \d+ de \d+', 'en': r'Paid \d+ of \d+'}   # «Pagadas {n} de {m}» con números (no «Pagadas este mes ✓»)
DESDE = '2026-09-30'   # último día de pago (30) antes de hoy
ENTERO, MEDIAS = 100000, 1000


def modelo_deudas(est):
    """('done'|'nm'|'to_pay'|'s', n, m) desde el estado crudo, con las reglas de 6n.4 a y b."""
    ym = HOY.isoformat()[:7]
    ids = {d['id'] for d in est['debts']}
    vivas = [d for d in est['debts'] if d['balance'] > .005]
    del_mes = [p for p in est['payments'] if not p.get('extra') and p['date'][:7] == ym]
    if not vivas:
        pagado = sum(p['total'] for p in est['payments'] if not p.get('extra') and DESDE <= p['date'] <= HOY.isoformat())
        return ('done' if pagado >= round(est['budget']) - .5 else 's', None, None)
    quitadas = {p['debt'] for p in del_mes if p['debt'] not in ids}
    pagadas = [d for d in vivas if sum(p['total'] for p in del_mes if p['debt'] == d['id']) >= ENTERO]
    n, m = len(pagadas) + len(quitadas), len(vivas) + len(quitadas)
    total = sum(p['total'] for p in del_mes)
    if n == m and total >= round(est['budget']) - .5:
        return ('done', n, m)
    return ('nm', n, m) if n > 0 else ('to_pay', n, m)


def modelo_ahorro(est):
    fm = est['fund'].get('monthly', 0)
    ap = sum(x['amount'] for x in est['fund'].get('log', []) if x['amount'] > 0 and x['date'] >= DESDE)
    return 'done' if (ap >= fm - .5 if fm > 0 else ap > 0) else 'to'


def caso_est(nombre):
    e = EST()
    oct1 = '2026-10-01'
    if nombre == 'sin_pagos':
        pass
    elif nombre == 'una_entera':
        e['payments'] += [pago('q1', 'a', oct1, ENTERO)]
    elif nombre == 'una_entera_y_media':
        e['payments'] += [pago('q1', 'a', oct1, ENTERO), pago('q2', 'b', oct1, MEDIAS)]
    elif nombre == 'solo_a_medias':
        e['payments'] += [pago('q2', 'b', oct1, MEDIAS), pago('q3', 'c', oct1, MEDIAS)]
    elif nombre == 'dos_enteras':
        e['payments'] += [pago('q1', 'a', oct1, ENTERO), pago('q2', 'b', oct1, ENTERO), pago('q3', 'c', oct1, MEDIAS)]
    elif nombre == 'todas':
        e['payments'] += [pago('q1', 'a', oct1, ENTERO), pago('q2', 'b', oct1, ENTERO), pago('q3', 'c', oct1, ENTERO)]
    elif nombre == 'quitada':           # Visa se quitó después de pagarle este mes; la Tarjeta, entera
        e['debts'] = [d for d in e['debts'] if d['id'] != 'c']
        e['payments'] += [pago('q1', 'a', oct1, ENTERO), pago('q3', 'c', oct1, 20000)]
    elif nombre == 'solo_quitada':
        e['debts'] = [d for d in e['debts'] if d['id'] != 'c']
        e['payments'] += [pago('q3', 'c', oct1, 20000)]
    elif nombre == 'sin_saldo_poco':    # ninguna deuda con saldo: lo pagado desde el día de pago, menos que el pago al mes
        for d in e['debts']:
            d['balance'] = 0
        e['payments'] += [pago('q1', 'a', oct1, 50000)]
    elif nombre == 'sin_saldo_todo':
        for d in e['debts']:
            d['balance'] = 0
        e['payments'] += [pago('q1', 'a', oct1, 60000), pago('q2', 'b', oct1, 40000)]
    # el ahorro
    elif nombre == 'ahorro_a_medias':
        e['fund']['log'] = e['fund']['log'] + [{'id': 'f2', 'date': oct1, 'amount': 10000}]
    elif nombre == 'ahorro_entero':
        e['fund']['log'] = e['fund']['log'] + [{'id': 'f2', 'date': oct1, 'amount': 20000}]
    elif nombre == 'ahorro_el_dia_de_pago':
        e['fund']['log'] = e['fund']['log'] + [{'id': 'f2', 'date': DESDE, 'amount': 20000}]
    elif nombre == 'ahorro_0_nada':
        e['fund']['monthly'] = 0
    elif nombre == 'ahorro_0_algo':
        e['fund']['monthly'] = 0
        e['fund']['log'] = e['fund']['log'] + [{'id': 'f2', 'date': oct1, 'amount': 5000}]
    return e


CASOS_390 = ['sin_pagos', 'una_entera', 'una_entera_y_media', 'solo_a_medias', 'dos_enteras', 'todas', 'quitada', 'solo_quitada',
             'sin_saldo_poco', 'sin_saldo_todo', 'ahorro_a_medias', 'ahorro_entero', 'ahorro_el_dia_de_pago', 'ahorro_0_nada', 'ahorro_0_algo']

FILAS_JS = r"""
const lee=b=>{if(!b)return null;const nm=b.querySelector('.name');const sm=nm&&nm.querySelector('small');
  const lab=n([...nm.childNodes].filter(x=>x.nodeType===3).map(x=>x.textContent).join(''));
  const sr=sm?sm.getBoundingClientRect():null,br=b.getBoundingClientRect();
  return {nombre:lab,chica:sm?n(sm.textContent):null,monto:n((b.querySelector('.amt')||{}).textContent||''),accion:b.dataset.action||null,
    chica_dentro:sm?(sr.left>=br.left-.5&&sr.right<=br.right+.5&&sm.scrollWidth<=sm.clientWidth+1):null}};
const filas=[...document.querySelectorAll('#payOrder .row-btn')];
const deu=filas.find(b=>{const nm=b.querySelector('.name');return nm&&n([...nm.childNodes].filter(x=>x.nodeType===3).map(x=>x.textContent).join(''))===arg});
return {deudas:lee(deu),ahorro:lee(document.querySelector('#payOrder [data-scroll=fundCard]')),
  info_filas_de_monthPayments:(()=>{try{return monthPayments().length}catch(e){return null}})(),desborda:desbordaPagina()}"""


async def caso(nueva):
    R = {}
    for lang in ('es', 'en'):
        X = TX[lang]
        for W, H, lista in ((390, 844, CASOS_390), (320, 568, ['una_entera', 'ahorro_a_medias', 'quitada'])):
            for nombre in lista:
                k = f'{lang}_{W}_{nombre}'
                e = caso_est(nombre); e['lang'] = lang
                ctx, pg, errs = await nueva(W, H, est=e)
                await a_pestana(pg, 'savings')
                lab = await t(pg, 'mn_o_debts')
                d = await pg.evaluate(js(FILAS_JS), lab)
                R[f'info_{k}'] = d
                est_d, n, m = modelo_deudas(e)
                R[f'info_{k}_modelo'] = [est_d, n, m, modelo_ahorro(e)]
                done, s = await t(pg, 'mn_o_debts_done'), await t(pg, 'mn_o_debts_s')
                esperado = {'done': done, 's': s, 'to_pay': X['to_pay'], 'nm': X['nm'].replace('{n}', str(n)).replace('{m}', str(m))}[est_d]
                fila = d['deudas']
                R[f'ok_control_{k}_fila_de_deudas'] = fila is not None
                if fila:
                    R[f'ok_{k}_deudas_linea_chica'] = fila['chica'] == esperado
                    if not any(dd['balance'] > .005 for dd in e['debts']):
                        R[f'ok_{k}_sin_saldo_ni_por_pagar_ni_n_de_m'] = X['to_pay'] not in (fila['chica'] or '') and not re.search(NM_RE[lang], fila['chica'] or '')
                    if any(dd['balance'] > .005 for dd in e['debts']):
                        R[f'ok_{k}_deudas_monto_igual'] = fila['monto'] == '−' + money(e['budget'])
                    if W == 320:
                        R[f'ok_{k}_deudas_linea_chica_dentro'] = bool(fila['chica_dentro'])
                a = d['ahorro']
                R[f'ok_control_{k}_fila_del_ahorro'] = a is not None
                if a:
                    R[f'ok_{k}_ahorro_nombre'] = a['nombre'] == X['fund']
                    R[f'ok_{k}_ahorro_linea_chica'] = a['chica'] == (await t(pg, 'mn_o_fund_done') if modelo_ahorro(e) == 'done' else X['fund_to'])
                    if e['fund'].get('monthly', 0) == 0:
                        R[f'ok_{k}_ahorro_0_lo_que_puedas'] = a['monto'] == await t(pg, 'mn_o_fund_any')
                    if W == 320:
                        R[f'ok_{k}_ahorro_linea_chica_dentro'] = bool(a['chica_dentro'])
                R[f'ok_{k}_sin_desborde'] = d['desborda'] is False
                R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t65-p26', caso)
