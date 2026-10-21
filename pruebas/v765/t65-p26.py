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

Dos casos más (v7.65.1, 6n.4 a y c; X29):
  - «visa_en_0_pagada_corta» (X29): «Pagadas 3 de 3» SIN el ✓. El primero de los dos casos raros de 6n.4 c: «una deuda que quedó en ₡0 con menos de su parte
    (la fila queda pagada y pide 0)». Visa está en ₡0 y se le anotó ₡1,000 este mes; su parte era 1,033 (1,000 de saldo al inicio del mes + 33 de interés
    al 40 %: 1,000 × 40 ÷ 1,200 = 33.3), así que quedó corta por 33. Las otras dos pagaron lo que les toca: pago al mes 100,000 − Préstamo 40,000
    (su cuota) − Visa 1,033 = 58,967 la Tarjeta BAC, y 40,000 el Préstamo. Lo pagado suma 99,967, menos que los 100,000 del pago al mes: tres de tres
    pagadas y debtsDone falso. El spec dice: «Pagadas 3 de 3» sin ✓ (6n.4 c); la fila no lleva la marca ok (la de los ✓). El otro caso raro de 6n.4 c
    (D1, «covered»: un pago de antes cubrió el mes) se probó con un estado escrito a mano (pago «pre» de 60,000 sin deuda + la cuota de 40,000 de una
    compra a cuotas + una tarjeta sin pagos): da «Pagadas 2 de 2» CON ✓ (la suma de lo pagado, 100,000, alcanza el pago al mes), así que no da
    «3 de 3» sin ✓ y no se prueba aquí (el spec dice «casi siempre»; no se encontró un estado de ese tipo).
  - «un_centimo»: deudas con saldo y ninguna fila en «Pagos de este mes». 6n.4 a: «sin pagos del mes en la lista, "Al mes, en total" (`wz5_row_total`),
    como hoy». Una sola deuda con ₡0.01 de saldo (más de medio céntimo, así que está viva: `S.debts.some(d => d.balance > .005)`) y el pago al mes en
    100,000: la parte que le toca se redondea a ₡0 (el motor reparte 0.01 y a colones enteros queda 0), la fila se filtra (amount > 0 || paid) y
    monthPayments() queda vacío. No hay otro camino: el spec no tiene deudas con «primer pago el mes que viene» (no existe ese dato en la deuda) y un
    pago a medias o entero siempre deja una fila; el D1 «covered» deja la fila del pago de antes. El estado se escribe a mano; no se probó llegar a él
    con la interfaz (por ejemplo, una deuda de ₡500.01 a la que se anotan ₡500): no comprobado. Cuenta: la fila dice «Al mes, en total», sin ✓, con el monto de siempre (−100,000).
Mutantes que tienen que agarrar (probados; cada uno falla solo su caso): (1) debtsDone sin la suma (`mp.every(x=>x.paid)` y nada más): X29 sale con el ✓ y la
fila dice «Pagadas este mes ✓»; (2) ante cero filas, «Por pagar» en vez de «Al mes, en total» (`:t('mp_to_pay')` en lugar de `:t('wz5_row_total')`).
"""
import datetime, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v765 import solo_este, EST, a_pestana, js, t, deuda, pago, money  # noqa: E402

TX = {'es': {'nm': 'Pagadas {n} de {m}', 'to_pay': 'Por pagar', 'fund': 'Ahorro de emergencia', 'fund_to': 'Por apartar',
             'nm33': 'Pagadas 3 de 3'},
      'en': {'nm': 'Paid {n} of {m}', 'to_pay': 'To pay', 'fund': 'Emergency savings', 'fund_to': 'To set aside',
             'nm33': 'Paid 3 of 3'}}
HOY = datetime.date(2026, 10, 2)
NM_RE = {'es': r'Pagadas \d+ de \d+', 'en': r'Paid \d+ of \d+'}   # «Pagadas {n} de {m}» con números (no «Pagadas este mes ✓»)
DESDE = '2026-09-30'   # último día de pago (30) antes de hoy
ENTERO, MEDIAS = 100000, 1000


# Dos casos que no se pueden calcular con pagos «enteros» de 100,000: lo esperado sale de 6n.4 c («Pagadas 3 de 3» sin ✓) y de 6n.4 a («sin pagos del
# mes en la lista, "Al mes, en total"»), no de las cuentas de abajo. Cada uno trae también su control, hecho con el estado crudo.
ESPECIAL = {'visa_en_0_pagada_corta': ('nm', 3, 3), 'un_centimo': ('total', None, None)}


def modelo_deudas(est, nombre=None):
    """('done'|'nm'|'to_pay'|'total'|'s', n, m) desde el estado crudo, con las reglas de 6n.4 a y b."""
    if nombre in ESPECIAL:
        return ESPECIAL[nombre]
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
    elif nombre == 'visa_en_0_pagada_corta':   # X29: las tres pagadas, lo pagado (99,967) menos que el pago al mes (100,000)
        for d in e['debts']:
            if d['id'] == 'c':
                d['balance'] = 0
        e['payments'] += [pago('q1', 'a', oct1, 58967), pago('q2', 'b', oct1, 40000), pago('q3', 'c', oct1, 1000)]
    elif nombre == 'un_centimo':               # una deuda viva (más de medio céntimo) cuya parte del mes se redondea a ₡0: monthPayments() vacío
        e['debts'] = [d for d in e['debts'] if d['id'] == 'a']
        e['debts'][0]['balance'] = 0.01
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


CASOS_390 = ['visa_en_0_pagada_corta', 'un_centimo', 'sin_pagos', 'una_entera', 'una_entera_y_media', 'solo_a_medias', 'dos_enteras', 'todas', 'quitada', 'solo_quitada',
             'sin_saldo_poco', 'sin_saldo_todo', 'ahorro_a_medias', 'ahorro_entero', 'ahorro_el_dia_de_pago', 'ahorro_0_nada', 'ahorro_0_algo']

FILAS_JS = r"""
const lee=b=>{if(!b)return null;const nm=b.querySelector('.name');const sm=nm&&nm.querySelector('small');
  const lab=n([...nm.childNodes].filter(x=>x.nodeType===3).map(x=>x.textContent).join(''));
  const sr=sm?sm.getBoundingClientRect():null,br=b.getBoundingClientRect();
  return {nombre:lab,ok:b.classList.contains('ok'),chica:sm?n(sm.textContent):null,monto:n((b.querySelector('.amt')||{}).textContent||''),accion:b.dataset.action||null,
    chica_dentro:sm?(sr.left>=br.left-.5&&sr.right<=br.right+.5&&sm.scrollWidth<=sm.clientWidth+1):null}};
const filas=[...document.querySelectorAll('#payOrder .row-btn')];
const deu=filas.find(b=>{const nm=b.querySelector('.name');return nm&&n([...nm.childNodes].filter(x=>x.nodeType===3).map(x=>x.textContent).join(''))===arg});
return {deudas:lee(deu),ahorro:lee(document.querySelector('#payOrder [data-scroll=fundCard]')),
  info_filas_de_monthPayments:(()=>{try{return monthPayments().length}catch(e){return null}})(),
  info_filas_pagadas:(()=>{try{return monthPayments().filter(x=>x.paid).length}catch(e){return null}})(),desborda:desbordaPagina()}"""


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
                est_d, n, m = modelo_deudas(e, nombre)
                R[f'info_{k}_modelo'] = [est_d, n, m, modelo_ahorro(e)]
                done, s = await t(pg, 'mn_o_debts_done'), await t(pg, 'mn_o_debts_s')
                total = await t(pg, 'wz5_row_total')
                esperado = {'done': done, 's': s, 'to_pay': X['to_pay'], 'total': total, 'nm': X['nm'].replace('{n}', str(n)).replace('{m}', str(m))}[est_d]
                fila = d['deudas']
                R[f'ok_control_{k}_fila_de_deudas'] = fila is not None
                if nombre == 'visa_en_0_pagada_corta':
                    # el caso llega al estado que dice 6n.4 c: tres filas, las tres pagadas, y lo pagado menos que el pago al mes (cuentas con el estado crudo)
                    pagado = sum(p['total'] for p in e['payments'] if p['date'][:7] == '2026-10')
                    R[f'ok_control_{k}_tres_filas_todas_pagadas'] = (d['info_filas_de_monthPayments'], d['info_filas_pagadas']) == (3, 3)
                    R[f'ok_control_{k}_lo_pagado_menos_que_el_pago_al_mes'] = pagado == 99967 and pagado < e['budget']
                    R[f'ok_control_{k}_una_deuda_en_0_con_pago'] = [dd['id'] for dd in e['debts'] if dd['balance'] <= .005] == ['c']
                    R[f'ok_{k}_X29_pagadas_3_de_3_sin_la_marca'] = bool(fila) and fila['chica'] == X['nm33'] and fila['ok'] is False
                    R[f'ok_{k}_X29_sin_el_check_de_pagadas_este_mes'] = bool(fila) and done not in (fila['chica'] or '') and '✓' not in (fila['chica'] or '')
                if nombre == 'un_centimo':
                    # deudas con saldo y ninguna fila en la lista del mes
                    R[f'ok_control_{k}_hay_una_deuda_con_saldo'] = [dd['balance'] for dd in e['debts']] == [0.01] and e['budget'] > 0
                    R[f'ok_control_{k}_ninguna_fila_en_monthPayments'] = d['info_filas_de_monthPayments'] == 0
                    R[f'ok_{k}_sin_filas_dice_al_mes_en_total'] = bool(fila) and fila['chica'] == total and fila['ok'] is False
                    R[f'info_{k}_accion_de_la_fila'] = fila['accion'] if fila else None   # hoy abre «Cuánto pago al mes» (data-action=budget); el spec no la cambia
                if fila:
                    R[f'ok_{k}_deudas_linea_chica'] = fila['chica'] == esperado
                    R[f'ok_{k}_deudas_marca_ok_solo_si_done'] = fila['ok'] == (est_d == 'done')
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
                    # v7.70, spec 6q.8 13 A: sin ahorro al mes, «Por apartar, lo que puedas» y la columna del monto vacía
                    sin_mes = e['fund'].get('monthly', 0) == 0 and modelo_ahorro(e) != 'done'
                    R[f'ok_{k}_ahorro_linea_chica'] = a['chica'] == (await t(pg, 'mn_o_fund_done') if modelo_ahorro(e) == 'done' else await t(pg, 'mn_o_fund_any_s') if sin_mes else X['fund_to'])
                    if e['fund'].get('monthly', 0) == 0:
                        R[f'ok_{k}_ahorro_0_lo_que_puedas'] = a['monto'] in ('', None)   # con o sin ✓, sin ahorro al mes la columna queda vacía
                    if W == 320:
                        R[f'ok_{k}_ahorro_linea_chica_dentro'] = bool(a['chica_dentro'])
                R[f'ok_{k}_sin_desborde'] = d['desborda'] is False
                R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t65-p26', caso)
