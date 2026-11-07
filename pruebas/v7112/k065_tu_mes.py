"""v7112/k065_tu_mes.py · segunda prueba de K065 (spec 6bh.2, con 6bh.1 y 6bg.3), aparte de v7109test: un pago de ESTE mes con fecha
DESPUÉS de hoy cuenta como hecho en Tu plata › Tu mes, igual que en la hoja «Pagos de este mes» y en Hoy; uno con fecha del MES QUE VIENE
no cuenta en ninguna pantalla.

Lo que dice el spec (y de dónde sale cada cifra esperada; ninguna sale de una función de la app):
  · 6bh.2: «un pago de este mes con fecha después de hoy cuenta como hecho en todas las pantallas»: Tu mes (lo pagado del mes que decide
    si «Tus deudas» se parte en «Pagado ✓» y «Por pagar») y lo pagado desde el último día de pago cuando ya no hay deudas con saldo.
    «Un pago con fecha de un mes que todavía no empieza no cuenta en el mes de hoy en ninguna pantalla».
  · 6bh.1 / 6bg.3: «Pagado ✓» y «Por pagar» de Tu mes son el «Pagaste» y el «Por pagar» de la hoja; T (lo de deudas) = las filas de la
    hoja: una pendiente cuenta lo pagado más lo que falta; una pagada, lo pagado.
  · 6l R: «Te llega al mes» − lo básico − T − el ahorro − los gastos del año = «Lo que te queda», el mismo arriba en Tu plata, abajo en
    Tu mes y en la cajita «Hasta que te paguen» de Hoy. Sin deudas con saldo, T = lo pagado (sin «extra») desde el último día de pago.
  · Hoy «Tu próximo pago» y «Ya pagué» = la primera fila pendiente (por día de pago).
  · La quincena (R10): Sale de la primera = lo básico ÷ 2 hacia abajo + lo de deudas de las filas que vencen del 1 al 15 (como T; sin
    deudas con saldo, lo pagado, sin pasar de T) + gastos del año ÷ 2; la segunda, el resto más el ahorro. Queda = Entra − Sale.
Las partes del plan salen de _motor_propio.plan (spec §3) con los saldos de inicio del mes (lo guardado + lo que bajaron los pagos de
este mes; los del mes que viene no se suman): montos enteros y sin interés, para que aquí solo se mida la fecha y no el redondeo (eso es
k064_termina.py).

Reloj: miércoles 28 oct 2026, 10:00 (Costa Rica). Día de pago 15: el último fue el 15 oct y el que sigue es el 15 nov.
Casos (SOLO=id,id):
  medias     ES, día, 390, ₡: «Préstamo» (vence el 5, parte ₡40,000) con un pago a medias de ₡15,000 fechado el 30 oct; «Tarjeta» (vence
             el 20, parte ₡60,000) sin pagos. Hoja: Pagaste ₡15,000, Por pagar ₡85,000. Tu mes: «Pagado ✓ −₡15,000» (con ✓) y «Por pagar
             −₡85,000». Queda ₡350,000 en las tres. Hoy y «Ya pagué»: ₡25,000 del Préstamo. Quincena: Sale ₡240,000 / ₡310,000.
  dolares    EN, noche, 320, $: «Card» pagada completa ($300) con fecha 31 oct; «Loan» ($300) con un pago de $300 fechado el 2 nov (mes
             que viene: no cuenta, la fila pide sus $300 enteros). Tu mes: «Paid ✓ −$300» y «To pay −$300». Queda $1,100. Hoy: $300 Loan.
  sin_saldo  ES, noche, 360, ₡, con la quincena: todas en ₡0. «Visa» pagada con ₡30,000 el 20 oct y ₡90,000 el 30 oct (este mes, después de
             hoy: cuenta); «Préstamo» con ₡50,000 el 3 nov (mes que viene: no cuenta). Tu mes: «Tus deudas · Pagadas este mes ✓ −₡120,000»;
             Queda ₡330,000 arriba, en Tu mes y en Hoy; Hoy dice «₡120,000 en total»; quincena Sale ₡320,000 / ₡250,000, Queda ₡130,000 /
             ₡200,000.
  control    las cuentas de arriba hechas a mano contra _motor_propio (sin navegador).

Prueba de que puede fallar (copias de app/index.html con UN cambio, APP=copia; 7 nov 2026, v7.112 8f2f5802, Chromium 1243):
  | mutante (antes → después)                                                                          | resultado (claves en false)            |
  | MA, Tu mes solo cuenta hasta hoy: en monthParts `pm=r(S.payments.filter(p=>!p.extra&&p.date.startsWith(ym)).`  | falla: medias y dolares,               |
  |     → `…p.date.startsWith(ym)&&p.date<=now).`                                                      | tumes_pagado_y_por_pagar (una fila sola «Tus deudas · Por pagar −₡100,000») |
  | MB, sin saldo solo cuenta hasta hoy: `(p.date<=now||p.date.startsWith(now.slice(0,7)))` → `p.date<=now` | falla: sin_saldo (Tu mes, arriba, Hoy, «en total», quincena) |
  | MC, sin saldo cuenta también el mes que viene: lo mismo → `true`                                    | falla: sin_saldo (lo mismo)            |
  | MD, Tu mes cuenta también el mes que viene: `…p.date.startsWith(ym)).` (pm) → `…p.date>=ym).`       | falla: dolares (tumes_pagado_y_por_pagar) |
  | ME, la hoja solo cuenta hasta hoy: monthRegular `p.date.startsWith(ym));}` → `…&&p.date<=localISO());}` | falla: medias, dolares (hoja, Tu mes, Hoy, «Ya pagué») y sin_saldo (quincena) |
Con la v7.112 sin cambio pasa.

Uso (desde pruebas/):  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python v7112/k065_tu_mes.py          APP=/ruta/copia/index.html python v7112/k065_tu_mes.py          SOLO=medias
Solo Chromium; no comprobado en iPhone.
"""
import asyncio, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _k063cifras import (deuda, estado, c, money, norm, ok, llenar, correr)  # noqa: E402
from _motor_propio import plan  # noqa: E402

HOY = '2026-10-28'
PAYDAY = 15            # último día de pago 2026-10-15; el que sigue, 2026-11-15
DESDE = '2026-10-15'


# ---------------------------------------------------------------- lo esperado (céntimos enteros, del spec)
def cuenta_del_mes(debts, pagos, budget, metodo='snowball'):
    """las filas de «Pagos de este mes» (spec 6l S P6 a, 6bh.3) en un estado sin céntimos ni interés: parte de cada deuda con los saldos
    de inicio del mes (lo guardado + lo pagado ESTE mes, fecha 2026-10-*, aunque sea después de hoy); lo pagado = solo pagos de este mes."""
    este = [p for p in pagos if p['date'][:7] == HOY[:7] and not p.get('extra')]
    inicio = []
    for d in debts:
        d2 = dict(d); d2['balance'] = d['balance'] + sum(p['total'] for p in este if p['debt'] == d['id']); inicio.append(d2)
    P = plan(inicio, budget, metodo)
    filas = []
    for i, d in enumerate(debts):
        parte = P['a'][i]
        assert parte % 100 == 0, 'el caso debe tener partes enteras'
        pagado = c(sum(p['total'] for p in este if p['debt'] == d['id']))
        if pagado >= parte and pagado > 0:
            filas.append({'id': d['id'], 'due': d['due'], 'paid': True, 'pagado': pagado, 'falta': 0})
        elif parte > 0 or pagado > 0:
            filas.append({'id': d['id'], 'due': d['due'], 'paid': False, 'pagado': pagado, 'falta': parte - pagado})
    filas.sort(key=lambda f: f['due'])
    return filas, P


def pagado_periodo(pagos):
    """sin deudas con saldo (6l U7 W1 con 6bh.2): lo pagado sin «extra» desde el último día de pago; de los de después de hoy, solo los de este mes."""
    return c(sum(p['total'] for p in pagos if not p.get('extra') and p['date'] >= DESDE and (p['date'] <= HOY or p['date'][:7] == HOY[:7])))


def quincena(inc, ess, fund, a1, deudas_1a15):
    e1 = ess // 2; e2 = ess - e1
    return {'s1': e1 + deudas_1a15[0], 's2': e2 + deudas_1a15[1] + fund, 'q1': a1 - e1 - deudas_1a15[0], 'q2': (inc - a1) - e2 - deudas_1a15[1] - fund}


# ---------------------------------------------------------------- estados
def _pago(id, debt, date, total):
    return {'id': id, 'debt': debt, 'date': date, 'total': total, 'interest': 0, 'ins': 0}


MEDIAS_D = [deuda('t', 'Tarjeta', 300000, 20000, 20), deuda('p', 'Préstamo', 800000, 40000, 5, type='loan')]   # el Préstamo ya bajó ₡15,000
MEDIAS_P = [_pago('f1', 'p', '2026-10-30', 15000)]
DOL_D = [deuda('a', 'Card', 2700, 150, 8), deuda('b', 'Loan', 8700, 300, 22, type='loan')]   # los dos ya bajaron $300 (cada uno con su pago)
DOL_P = [_pago('f2', 'a', '2026-10-31', 300), _pago('n1', 'b', '2026-11-02', 300)]
SIN_D = [deuda('v', 'Visa', 0, 20000, 10), deuda('q', 'Préstamo', 0, 25000, 25, type='loan')]
SIN_P = [_pago('h1', 'v', '2026-10-20', 30000), _pago('f3', 'v', '2026-10-30', 90000), _pago('n2', 'q', '2026-11-03', 50000)]


def armar(debts, pagos, budget, lang, tema, cur, salary, ess, fund, quin=None):
    e = estado(debts, budget, lang, tema, cur, salary=salary, essentials=ess, payday=PAYDAY)
    e['payments'] = [dict(p) for p in pagos]
    e['fund'] = {'balance': 0, 'monthly': fund}
    if quin:
        e['pro'] = {'on': False, 'g': [], 'q': {'on': True, 'a': quin}}
    return e


# ---------------------------------------------------------------- lo que se ve (solo lectura del DOM y toques)
LEER_TUMES = r"""()=>{const N=s=>(s||'').replace(/[   ]/g,' ').replace(/\s+/g,' ').trim();
  const rows=[...document.querySelectorAll('#payOrder .row-btn')].map(b=>{const nm=b.querySelector('.name'),sm=nm&&nm.querySelector('small');
    return {lab:N([...nm.childNodes].filter(n=>!(n.nodeType===1&&n.tagName==='SMALL')).map(n=>n.textContent).join('')),sm:sm?N(sm.textContent):'',
      amt:N((b.querySelector('.amt')||{}).textContent),ok:b.classList.contains('ok')};});
  const tot=document.querySelector('#mnTot .amt'),top=document.querySelector('#moneyCard .big'),qn=document.querySelector('#pfQNow .num');
  return {rows,tot:tot?N(tot.textContent):null,top:top?N(top.textContent):null,quin:qn?N(qn.textContent):null};}"""
LEER_HOY = r"""()=>{const N=s=>(s||'').replace(/[   ]/g,' ').replace(/\s+/g,' ').trim();
  const f=document.querySelector('#view .focus-card'),b=f&&f.querySelector('.big'),l=f&&f.querySelector('.linea'),fb=f&&f.querySelector('.focus-body'),u=document.querySelector('#untilCard .num');
  return {big:b?N(b.textContent):null,linea:l?N(l.innerText):null,body:fb?N(fb.textContent):null,until:u?N(u.textContent):null,pay:!!(f&&f.querySelector('[data-action=pay]'))};}"""
LEER_HOJA = r"""()=>{const N=s=>(s||'').replace(/[   ]/g,' ').replace(/\s+/g,' ').trim();const h=document.getElementById('mpHero');
  return {big:h?N(h.querySelector('.big').textContent):null,hint:h?N((h.querySelector('.hint')||{}).textContent):null,
    rows:[...document.querySelectorAll('#payList .mp-row')].map(r=>({id:r.dataset.id,done:r.classList.contains('done'),amt:N(r.querySelector('.mp-r .amt').textContent),sm:N(r.querySelector('.mp-r small').textContent)}))};}"""
LEER_QUIN = r"""()=>{const N=s=>(s||'').replace(/[   ]/g,' ').replace(/\s+/g,' ').trim();
  return [1,2].map(k=>{const b=document.getElementById('pfQB'+k);return b?[...b.querySelectorAll('.runway')].map(r=>[N(r.querySelector('span').textContent),N(r.querySelector('strong').textContent)]):null;});}"""


async def pestana(pg, cual):
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await pg.wait_for_timeout(150)
    await pg.locator(f'#nav [data-tab={cual}]').first.click(); await pg.wait_for_timeout(500)


async def abrir_hoja_mes(pg):
    """«Pagos de este mes» con un toque: desde Tu mes, la fila «Tus deudas» (data-action=month)."""
    await pestana(pg, 'savings')
    await pg.locator('#payOrder [data-action=month]').first.click(); await pg.wait_for_timeout(500)
    return await pg.evaluate(LEER_HOJA)


async def ya_pague_de_hoy(pg):
    await pestana(pg, 'today')
    await pg.locator('#view .focus-card [data-action=pay]').first.click(); await pg.wait_for_timeout(500)
    v = await pg.evaluate("()=>{const f=document.getElementById('pTotal');return f?f.value:null}")
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}")
    return v


async def quincena_vista(pg):
    await pestana(pg, 'savings')
    q = pg.locator('#pfQNow')
    if not await q.count():
        return None
    await q.first.click(); await pg.wait_for_timeout(500)
    return await pg.evaluate(LEER_QUIN)


def num_de(s):
    """«₡1,234» / «-$56» → unidades (solo para el informe)."""
    t = (s or '').replace('₡', '').replace('$', '').replace(',', '').replace('−', '-').strip()
    try:
        return int(t)
    except ValueError:
        return None


# ---------------------------------------------------------------- casos
async def c_medias(N, R):
    cur, lang = '₡', 'es'
    inc, ess, fund, budget = 900000, 400000, 50000, 100000
    filas, P = cuenta_del_mes(MEDIAS_D, MEDIAS_P, budget)
    pag = sum(f['pagado'] for f in filas); falta = sum(f['falta'] for f in filas); T = pag + falta
    queda = 100 * (inc - ess - fund) - T
    pg = await N.abrir(armar(MEDIAS_D, MEDIAS_P, budget, lang, 'light', cur, inc, ess, fund, quin=450000), 390, caso='medias')
    L = await pg.evaluate("l=>I18N[l]", lang)
    await comunes(pg, R, 'medias', L, cur, filas, pag, falta, T, queda, partir=True)
    # quincena: vence del 1 al 15 solo el Préstamo (día 5): su fila cuenta lo pagado más lo que falta
    d1 = sum(f['pagado'] + f['falta'] for f in filas if f['due'] <= 15) // 100
    Q = quincena(inc, ess, fund, 450000, (d1, T // 100 - d1))
    await mirar_quincena(pg, R, 'medias', L, cur, Q, 450000, inc)


async def c_dolares(N, R):
    cur, lang = '$', 'en'
    inc, ess, fund, budget = 3000, 1200, 100, 600
    filas, P = cuenta_del_mes(DOL_D, DOL_P, budget)
    pag = sum(f['pagado'] for f in filas); falta = sum(f['falta'] for f in filas); T = pag + falta
    queda = 100 * (inc - ess - fund) - T
    pg = await N.abrir(armar(DOL_D, DOL_P, budget, lang, 'dark', cur, inc, ess, fund), 320, caso='dolares')
    L = await pg.evaluate("l=>I18N[l]", lang)
    await comunes(pg, R, 'dolares', L, cur, filas, pag, falta, T, queda, partir=True)
    # el pago del 2 nov no cuenta: la fila del Loan pide su parte entera, sin «Faltan»
    h = await abrir_hoja_mes(pg)
    lb = [r for r in h['rows'] if r['id'] == 'b']
    ok(R, 'dolares_mes_que_viene_no_cuenta', len(lb) == 1 and not lb[0]['done'] and lb[0]['amt'] == money(30000, cur) and lb[0]['sm'] == L['mp_to_pay'],
       {'visto': lb, 'esperado': {'amt': money(30000, cur), 'sm': L['mp_to_pay']}})


async def c_sin_saldo(N, R):
    cur, lang = '₡', 'es'
    inc, ess, fund = 900000, 400000, 50000
    T = pagado_periodo(SIN_P)
    queda = 100 * (inc - ess - fund) - T
    pg = await N.abrir(armar(SIN_D, SIN_P, 0, lang, 'dark', cur, inc, ess, fund, quin=450000), 360, caso='sin_saldo')
    L = await pg.evaluate("l=>I18N[l]", lang)
    await pestana(pg, 'savings')
    tm = await pg.evaluate(LEER_TUMES)
    deu = [r for r in tm['rows'] if r['lab'] == L['mn_o_debts']]
    esp = [{'lab': L['mn_o_debts'], 'sm': L['mn_o_debts_done'], 'amt': '−' + money(T, cur), 'ok': True}]
    ok(R, 'sin_saldo_tumes_deudas', deu == esp, {'visto': deu, 'esperado': esp})
    ok(R, 'sin_saldo_tumes_total', tm['tot'] == money(queda, cur), {'visto': tm['tot'], 'esperado': money(queda, cur)})
    ok(R, 'sin_saldo_arriba', tm['top'] == money(queda, cur), {'visto': tm['top'], 'esperado': money(queda, cur)})
    await pestana(pg, 'today')
    hy = await pg.evaluate(LEER_HOY)
    ok(R, 'sin_saldo_hoy_queda', hy['until'] == money(queda, cur), {'visto': hy['until'], 'esperado': money(queda, cur)})
    fr = llenar(L['focus_done_b'], total=money(T, cur), payday='15')
    ok(R, 'sin_saldo_hoy_total', not hy['pay'] and hy['body'] is not None and hy['body'].startswith(money(T, cur) + ' '), {'visto': hy, 'esperado_empieza': fr})
    # quincena: sin deudas con saldo, lo pagado de las filas que vencen del 1 al 15 (Visa, día 10), sin pasar de T
    d1 = min(T, c(30000 + 90000)) // 100
    Q = quincena(inc, ess, fund, 450000, (d1, T // 100 - d1))
    await mirar_quincena(pg, R, 'sin_saldo', L, cur, Q, 450000, inc)
    R['info_sin_saldo'] = {'T': T // 100, 'queda': queda // 100}


async def comunes(pg, R, tg, L, cur, filas, pag, falta, T, queda, partir):
    """la hoja, Tu mes (partido en «Pagado ✓» y «Por pagar»), arriba, Hoy y «Ya pagué»."""
    h = await abrir_hoja_mes(pg)
    esp_rows = [{'id': f['id'], 'done': f['paid'], 'amt': money(f['pagado'] if f['paid'] else f['falta'], cur),
                 'sm': '✓' if f['paid'] else (llenar(L['mp_left'], amount=money(f['falta'], cur)) if f['pagado'] > 0 else L['mp_to_pay'])} for f in filas]
    ok(R, f'{tg}_hoja_filas', h['rows'] == esp_rows, {'visto': h['rows'], 'esperado': esp_rows})
    ok(R, f'{tg}_hoja_por_pagar', h['big'] == money(falta, cur), {'visto': h['big'], 'esperado': money(falta, cur)})
    ok(R, f'{tg}_hoja_pagaste', h['hint'] == L['pa_paid'] + ' ' + money(pag, cur), {'visto': h['hint'], 'esperado': L['pa_paid'] + ' ' + money(pag, cur)})
    await pestana(pg, 'savings')
    tm = await pg.evaluate(LEER_TUMES)
    deu = [r for r in tm['rows'] if r['lab'] == L['mn_o_debts']]
    esp = [{'lab': L['mn_o_debts'], 'sm': L['yv_row_paid'], 'amt': '−' + money(pag, cur), 'ok': True},
           {'lab': L['mn_o_debts'], 'sm': L['mp_to_pay'], 'amt': '−' + money(falta, cur), 'ok': False}]
    ok(R, f'{tg}_tumes_pagado_y_por_pagar', deu == esp, {'visto': deu, 'esperado': esp})
    ok(R, f'{tg}_tumes_T', sum(-num_de(r['amt']) for r in deu if num_de(r['amt']) is not None) == T // 100, {'visto': [r['amt'] for r in deu], 'T': T // 100})
    ok(R, f'{tg}_tumes_total', tm['tot'] == money(queda, cur), {'visto': tm['tot'], 'esperado': money(queda, cur)})
    ok(R, f'{tg}_arriba', tm['top'] == money(queda, cur), {'visto': tm['top'], 'esperado': money(queda, cur)})
    pend = [f for f in filas if not f['paid']]
    await pestana(pg, 'today')
    hy = await pg.evaluate(LEER_HOY)
    ok(R, f'{tg}_hoy_queda', hy['until'] == money(queda, cur), {'visto': hy['until'], 'esperado': money(queda, cur)})
    nom = {d['id']: d['name'] for d in (MEDIAS_D + DOL_D)}
    ok(R, f'{tg}_hoy_proximo', hy['big'] == money(pend[0]['falta'], cur) and nom[pend[0]['id']] in (hy['linea'] or ''),
       {'visto': hy, 'esperado': money(pend[0]['falta'], cur), 'deuda': nom[pend[0]['id']]})
    v = await ya_pague_de_hoy(pg)
    ok(R, f'{tg}_ya_pague', v is not None and abs(float(v.replace(',', '')) - pend[0]['falta'] / 100) < 1e-9, {'visto': v, 'esperado': pend[0]['falta'] / 100})


async def mirar_quincena(pg, R, tg, L, cur, Q, a1, inc):
    q = await quincena_vista(pg)
    sg = lambda n: ('−' + money(-100 * n, cur)) if n < 0 else money(100 * n, cur)
    esp = [[[L['pp_in'], money(100 * a1, cur)], [L['pp_out'], sg(-Q['s1'])], [L['pp_rest'], sg(Q['q1'])]],
           [[L['pp_in'], money(100 * (inc - a1), cur)], [L['pp_out'], sg(-Q['s2'])], [L['pp_rest'], sg(Q['q2'])]]]
    ok(R, f'{tg}_quincena', q == esp, {'visto': q, 'esperado': esp})


async def c_control(N, R):
    """las cuentas a mano (spec §3 y 6bh.2): medias, inicio Préstamo 815,000 y Tarjeta 300,000; mínimos 40,000 + 20,000; lo de más
    40,000 a la Tarjeta (la de menos saldo): partes 60,000 y 40,000; el Préstamo pagó 15,000 el 30 oct → falta 25,000.
    dolares: inicio Card 3,000 (2,700 + 300 del 31 oct) y Loan 8,700 (el pago del 2 nov no se suma); mínimos 150 + 300, lo de más 150 a
    Card: 300 y 300; Card pagada. sin_saldo: desde el 15 oct, 30,000 + 90,000 (el 30 oct es de este mes) = 120,000; el del 3 nov no."""
    f1, _ = cuenta_del_mes(MEDIAS_D, MEDIAS_P, 100000)
    f2, _ = cuenta_del_mes(DOL_D, DOL_P, 600)
    ok(R, 'control_medias', [(f['id'], f['pagado'], f['falta']) for f in f1] == [('p', 1500000, 2500000), ('t', 0, 6000000)], f1)
    ok(R, 'control_dolares', [(f['id'], f['paid'], f['pagado'], f['falta']) for f in f2] == [('a', True, 30000, 0), ('b', False, 0, 30000)], f2)
    ok(R, 'control_sin_saldo', pagado_periodo(SIN_P) == 12000000, pagado_periodo(SIN_P))
    ok(R, 'control_quincena', quincena(900000, 400000, 50000, 450000, (40000, 60000)) == {'s1': 240000, 's2': 310000, 'q1': 210000, 'q2': 140000})


CASOS = [('control', c_control), ('medias', c_medias), ('dolares', c_dolares), ('sin_saldo', c_sin_saldo)]

if __name__ == '__main__':
    asyncio.run(correr(CASOS, 'k065_tu_mes'))
