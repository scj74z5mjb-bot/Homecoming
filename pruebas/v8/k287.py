"""v8 · spec 6v8.129 (K287; Wil 1 dic 22:30:23Z «2. Sumarlo al saldo el día 1»; 22:35:20Z «Sí, en los dos casos»; 22:35:22Z «Sí, con una fila»;
22:35:27Z «Sí, gana lo que escribió»): el interés que el pago no cubrió (y la póliza que faltó) se suma al saldo guardado al abrir la app en el
mes siguiente, con el mismo monto que el plan contaba en el mes (k287Falta = la parte de monthEnd), y «Terminás» del 30 y del 1 es el mismo.
Estados abiertos como la app (localStorage y recarga, reloj fijo). La prueba la escribe quien construye; la referencia independiente va aparte.
  fijo        caso c de Revisión 3: tarjeta ₡353,524 al 36 %, «Ya pagué» de ₡5,000 con ₡0 de interés y «Sí, era todo» el 13 nov (saldo guardado
              ₡348,524). 30 nov: julio de 2028. 1 dic: saldo ₡359,129.72 (₡348,524 + ₡10,605.72), b0 sube lo mismo, julio de 2028, «Debés en total»
              ₡359,130; recargar el mismo día no suma otra vez; abrir el 9 ene suma lo mismo una sola vez (diciembre sin pagos no suma).
              Con window.__k287=false el 1 dic dice junio de 2028 y el saldo no cambia.
  n2          (a+) el mismo pago con ₡5,000 de interés escrito (nada de capital): suma ₡5,605.72; saldo ₡359,129.72 y julio de 2028 los dos días.
  poliza      préstamo de ₡600,000 al 24 % con póliza ₡10,000, cuota ₡30,000, pagó ₡18,000 con la póliza dentro (₡10,000) y ₡0 de interés, y «Sí»:
              suma solo los ₡12,000 de interés, sin póliza, y la fila es la de intereses. En Costa Rica la póliza viene en la cuota y se paga siempre
              (Wil 2 dic 05:33:34Z); hasta K338 (2 dic) este caso pagaba ₡8,000 sin la póliza, una entrada que en Costa Rica no pasa.
  mano_antes  el saldo escrito a mano el 20 nov (después del pago): el 30 nov el plan no suma ese interés y el 1 dic tampoco (gana lo que escribió).
  mano_despues después de la suma, el saldo escrito a mano el 5 dic (₡360,000) y después «Deshacer» del pago de noviembre: la nota no se toca y el
              saldo sube los ₡5,000 del pago, a ₡365,000 (H8, voto de Wil 2 dic 05:35:20Z «1. Como hoy: devuelve el pago»).
  deshacer    después de la suma, «Deshacer el último pago» (Progreso, por toques) del pago de noviembre: la fila ya no está pagada, la nota se va y el
              saldo vuelve a ₡353,524 (el de antes del pago).
  tarde       después de la suma, un pago de ₡20,000 con ₡0 de interés y fecha 20 nov que se guarda el 3 dic: la cuenta de noviembre se rehace por
              diferencia (el pago ya llega al interés: la nota se va y el saldo queda en ₡328,524 = ₡348,524 − ₡20,000).
  dolares     tarjeta de $1,000 al 30 %, pagó $10 con $0 de interés y «Sí»: suma $25 al céntimo; con $0.60 que falta no suma (menos de 1, como monthEnd).
  desde       datos sin S.k287 (la app de antes) abiertos el 1 dic: no se toca noviembre; S.k287.desde queda en 2026-12 al guardar.
  onb         «Faltan de anotar» no se cierra.
  historial   hoja de la deuda a 320 y 440, ES y EN, día y noche: la fila «Intereses de noviembre que el pago no cubrió» / «November interest your
              payment didn't cover» con «+₡10,606», arriba del pago, sin horas; «Pagaste en total» sigue en ₡5,000; la fila cabe (sin cortar).
  sin_fecha   tarjeta ₡500,000 al 36 %, pago al mes ₡15,100: el 1 dic el saldo pasa a ₡510,000, el plan no termina y Hoy y Tu plan dicen los textos de
              hoy («Tu pago no cubre los intereses», «son más que tu pago»), sin texto nuevo.
  h2          (H2, Wil 2 dic 03:42:14Z) la fila sin pagar también suma: «No, me falta pagar», cerrar la pregunta y un pago menor (₡3,000).
  h2_toques   (H2 por pantalla, la directora 2 dic 04:28Z) «Ya pagué» de ₡5,000 el 13 nov por toques con ₡0 de interés, «No» y «Sí»; el 1 dic los dos suman.
  h7          (H7, Wil 2 dic 03:42:14Z) quitar un pago de octubre con noviembre cerrado rehace octubre y noviembre.
K287H2=0 (window.__k287h2=false) hace fallar h2 y h2_toques (su «No»), y K287H7=0 (window.__k287h7=false) hace fallar h7.
K287H3=0 (window.__k287h3=false, la regla del día) hace fallar h3 (tarjeta); con APPDIR= una copia con la lectura (a) (la hora del pago sola, sin mirar la fecha) falla h3 (atrasada).
MUTANTE_H8=1 (deshacer sin devolver el capital encima de un saldo escrito a mano después del pago) hace fallar mano_despues (H8, voto de Wil 2 dic 05:35:20Z).
Mutante: K287=0 (window.__k287=false al cargar) hace fallar fijo, n2, poliza, deshacer, tarde, dolares e historial. Uso (desde pruebas/):
CHROME=… python3 v8/k287.py (APPDIR=copia; SOLO=fijo). Usa assert; solo Chromium; no comprobado en iPhone.
"""
import json, os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'v7116'))
import _c116 as C  # noqa: E402

INIT = (('window.__k287=false',) if os.environ.get('K287') == '0' else ()) + (('window.__k287h2=false',) if os.environ.get('K287H2') == '0' else ()) + (('window.__k287h7=false',) if os.environ.get('K287H7') == '0' else ()) + (('window.__k287h3=false',) if os.environ.get('K287H3') == '0' else ())
D30, D1, E9 = '2026-11-30T10:00:00-06:00', '2026-12-01T10:00:00-06:00', '2027-01-09T10:00:00-06:00'
LEER = """()=>{const R=plan(),mp=monthPayments(),P=R&&R.ok?planEndQ(S.debts,S.budget,S.method,R,mp):null;
 return {bal:S.debts.map(d=>d.balance),b0:S.debts.map(d=>d.b0==null?null:d.b0),n:(S.k287&&S.k287.n)||null,desde:S.k287?S.k287.desde:null,
  fin:P&&R.ok&&Number.isFinite(P.m)?monthShort(P.m,P.sh):null,ok:!!(R&&R.ok)}}"""
GUARDADO = "()=>{const o=JSON.parse(localStorage.getItem('%s')||'{}');return {bal:(o.debts||[]).map(d=>d.balance),k287:o.k287||null}}" % C.KEY


def tarjeta(bal, b0, apr=36, mn=5000, id='t1', name='Tarjeta'):
    d = C.deuda(id, name, 'card', bal, mn, 10, apr=apr); d['b0'] = b0; return d


def est(debts, pagos, budget=25000, k287=True, **k):
    e = C.estado(debts, pagos, budget=budget, salary=900000, **k)
    if k287:
        e['k287'] = {'desde': '2026-11', 'n': [], 's': {}}
    return e


def fijo_est(interest=0):
    return est([tarjeta(348524 if interest == 0 else 353524, 353524)], [C.pago('p1', 't1', '2026-11-13', 5000, interest=interest, all=1)])


MUT_H8 = os.environ.get('MUTANTE_H8') == '1'
# el mutante de H8: deshacer no devuelve el capital si el saldo se escribió a mano el día del pago o después
MUTAR_H8 = "()=>{const o=principalOf;principalOf=function(p){const d=S.debts.find(x=>x.id===p.debt);return d&&d.balAt&&d.balAt>=p.date?0:o(p);}}"
cents_ = lambda x: round(x * 100) / 100


async def abrir(b, e, reloj, **k):
    return await C.abrir(b, e, reloj=reloj, fijo=True, init=INIT, **k)


async def leer_en(b, e, reloj):
    ctx, pg, errs = await abrir(b, e, reloj); r = await pg.evaluate(LEER); g = await pg.evaluate(GUARDADO); await ctx.close(); return r, g, errs


async def fijo(b):
    R = {'errores': []}
    r30, _, e1 = await leer_en(b, fijo_est(), D30)
    ctx, pg, e2 = await abrir(b, fijo_est(), D1)
    r1 = await pg.evaluate(LEER)
    await C.ir(pg, 'debts'); tot = await pg.evaluate("()=>document.getElementById('view').innerText.replace(/\\s+/g,' ')")
    await C.recargar(pg); r1b = await pg.evaluate(LEER); g1 = await pg.evaluate(GUARDADO)
    await ctx.close()
    r9, _, e3 = await leer_en(b, fijo_est(), E9)
    R['info'] = {'30nov': r30, '1dic': r1, '1dic_recarga': r1b, '9ene': r9}
    C.ok(R, '30nov_julio', r30['fin'] == 'jul. 2028' and r30['bal'] == [348524], r30)
    C.ok(R, '1dic_suma_y_julio', r1['bal'] == [359129.72] and r1['b0'] == [364129.72] and r1['fin'] == 'jul. 2028'
         and r1['n'] == [{'d': 't1', 'ym': '2026-11', 'a': 10605.72, 'at': '2026-12-01'}], r1)
    C.ok(R, '1dic_debes_en_total', 'DEBÉS EN TOTAL ₡359,130' in tot.upper() or 'Debés en total ₡359,130' in tot, tot[:200])
    C.ok(R, '1dic_recargar_no_suma_otra_vez', r1b['bal'] == [359129.72] and len(r1b['n']) == 1 and g1['bal'] == [359129.72], [r1b, g1])
    C.ok(R, '9ene_suma_una_vez', r9['bal'] == [359129.72] and len(r9['n']) == 1, r9)
    R['errores'] += e1[:3] + e2[:3] + e3[:3]
    return R


async def n2(b):
    R = {'errores': []}
    r30, _, e1 = await leer_en(b, fijo_est(5000), D30); r1, _, e2 = await leer_en(b, fijo_est(5000), D1)
    R['info'] = [r30, r1]
    C.ok(R, 'suma_5605_72_y_mismo_mes', r30['bal'] == [353524] and r1['bal'] == [359129.72] and r1['n'] and r1['n'][0]['a'] == 5605.72
         and r30['fin'] == r1['fin'] == 'jul. 2028', [r30, r1])
    R['errores'] += e1[:3] + e2[:3]
    return R


async def poliza(b):
    R = {'errores': []}
    # K338 (2 dic): el pago trae la póliza dentro (Wil 2 dic 05:33:34Z: en Costa Rica la póliza se paga sí o sí, ya viene en la cuota)
    d = C.deuda('l1', 'Préstamo', 'loan', 600000 - 8000, 30000, 10, apr=24, ins=10000); d['b0'] = 600000
    e = est([d], [C.pago('p1', 'l1', '2026-11-13', 18000, interest=0, ins=10000, all=1)], budget=30000)
    r30, _, e1 = await leer_en(b, e, D30)
    ctx, pg, e2 = await abrir(b, e, D1); r1 = await pg.evaluate(LEER)
    await pg.evaluate("()=>shHist('l1')"); await C.esperar(pg, 500)
    fila = await pg.evaluate("()=>{const r=document.querySelector('#dhList .dh-k287');return r?r.innerText.replace(/\\s+/g,' '):null}")
    await ctx.close()
    pi = round(600000 * 24 / 1200, 2)   # ₡12,000 de interés del mes; anotado ₡0; la póliza vino en el pago
    R['info'] = {'30nov': r30, '1dic': r1, 'fila': fila}
    C.ok(R, 'suma_solo_el_interes', r1['n'] and r1['n'][0]['a'] == pi and not r1['n'][0].get('pf') and r1['bal'] == [round(592000 + pi, 2)], r1)
    C.ok(R, 'mismo_mes', r30['fin'] == r1['fin'] and r30['fin'], [r30['fin'], r1['fin']])
    C.ok(R, 'fila_de_intereses', fila is not None and 'Intereses de noviembre que el pago no cubrió' in fila and 'póliza' not in fila, fila)
    R['errores'] += e1[:3] + e2[:3]
    return R


async def mano_antes(b):
    R = {'errores': []}
    e = fijo_est(); e['debts'][0]['balAt'] = '2026-11-20'; e['debts'][0]['balance'] = 359130
    r30, _, e1 = await leer_en(b, e, D30); r1, _, e2 = await leer_en(b, e, D1)
    e0 = fijo_est(); e0['debts'][0]['balance'] = 359130   # el mismo saldo sin balAt
    r1x, _, e3 = await leer_en(b, e0, D1)
    R['info'] = {'30nov': r30, '1dic': r1, '1dic_sin_balAt': r1x}
    C.ok(R, '1dic_no_suma', r1['bal'] == [359130] and not r1['n'], r1)
    C.ok(R, '30nov_igual_que_1dic', r30['fin'] == r1['fin'], [r30['fin'], r1['fin']])
    C.ok(R, 'control_sin_balAt_el_1dic_suma', r1x['bal'] == [370053.9], r1x)   # el mismo saldo sin balAt: se suma otra vez (lo que evita la regla); F1 = 359,130 + 5,000 de capital, 3 % = 10,923.90
    R['errores'] += e1[:3] + e2[:3] + e3[:3]
    return R


async def undo_por_toques(pg):
    await pg.evaluate("()=>{try{closeSheet(true)}catch(_){};shPays()}"); await C.esperar(pg, 500)
    await pg.click('#undoPay'); await C.esperar(pg, 400)
    await pg.click('#confirmYes'); await C.esperar(pg, 700)


async def deshacer(b):
    R = {'errores': []}
    ctx, pg, errs = await abrir(b, fijo_est(), D1)
    a = await pg.evaluate(LEER); await undo_por_toques(pg); d = await pg.evaluate(LEER); g = await pg.evaluate(GUARDADO); await ctx.close()
    R['info'] = {'antes': a, 'despues': d, 'guardado': g}
    C.ok(R, 'nota_se_va_y_saldo_vuelve', a['bal'] == [359129.72] and d['bal'] == [353524] and d['n'] == [] and g['bal'] == [353524], [a, d])
    R['errores'] += errs[:3]
    return R


async def mano_despues(b):
    R = {'errores': []}
    ctx, pg, errs = await abrir(b, fijo_est(), '2026-12-05T10:00:00-06:00')
    a = await pg.evaluate(LEER)
    await pg.evaluate("()=>shDebt('t1','dBal')"); await C.esperar(pg, 500)
    await C.llenar(pg, '#dBal', '360000'); await pg.click('#sheet [data-action=debt-save]'); await C.esperar(pg, 700)
    m = await pg.evaluate(LEER); at = await pg.evaluate("()=>S.debts[0].balAt")
    if MUT_H8: await pg.evaluate(MUTAR_H8)
    await undo_por_toques(pg); d = await pg.evaluate(LEER)
    # K329 (D2 de la referencia v3; spec 6v8.129 punto 5, «También sin pagos»): la hoja de la deuda, por toques desde Deudas, sin pagos y con la nota
    await pg.click('nav.tabs [data-tab=debts], .tabs [data-tab=debts]'); await C.esperar(pg, 700)
    await pg.locator('#view [data-action=dhist][data-id=t1]').first.click(); await C.esperar(pg, 800)
    h = await pg.evaluate("""()=>{const sh=document.getElementById('sheet'),k=sh.querySelector('#dhList .dh-k287'),L=[...sh.querySelectorAll('#dhList .row-btn')];
      return {abierta:sheetOpen(),fila:k?k.querySelector('small').textContent:null,monto:k?k.querySelector('.amt').textContent:null,filas:L.length,
       frase:[...sh.querySelectorAll('p.body')].some(p=>p.textContent===t('dh_empty')),hero:!!sh.querySelector('#dhHero'),
       orden:k&&[...sh.querySelectorAll('p.body')].some(p=>p.textContent===t('dh_empty')&&(p.compareDocumentPosition(k)&Node.DOCUMENT_POSITION_FOLLOWING))}}""")
    await ctx.close()
    R['info'] = {'abrir': a, 'a_mano': m, 'balAt': at, 'deshacer': d, 'hoja_sin_pagos': h}
    C.ok(R, 'k329_fila_sin_pagos', h['abierta'] and h['fila'] == 'Intereses de noviembre que el pago no cubrió' and h['monto'] == '+₡10,606' and h['filas'] == 1, h)
    C.ok(R, 'k329_frase_se_queda_y_fila_debajo', h['frase'] and h['orden'] and not h['hero'], h)
    C.ok(R, 'a_mano_guarda_fecha', m['bal'] == [360000] and at == '2026-12-05', [m['bal'], at])
    C.ok(R, 'deshacer_no_toca_la_nota', d['n'] == a['n'] and d['bal'] == [365000], d)   # 360,000 + los ₡5,000 del pago que se deshace
    # H8 (voto de Wil 2 dic 05:35:20Z, «1. Como hoy: devuelve el pago»; spec 6v8.129 punto 4): deshacer devuelve el capital del pago encima del saldo escrito
    C.ok(R, 'h8_deshacer_devuelve_el_pago', m['bal'] == [360000] and d['bal'] == [cents_(m['bal'][0] + 5000)], [m['bal'], d['bal']])
    R['errores'] += errs[:3]
    return R


async def tarde(b):
    R = {'errores': []}
    ctx, pg, errs = await abrir(b, fijo_est(), '2026-12-03T10:00:00-06:00')
    a = await pg.evaluate(LEER)
    await pg.evaluate("()=>{S.payments.push({id:'p2',debt:'t1',date:'2026-11-20',total:20000,interest:0,ins:0});S.debts[0].balance=cents(S.debts[0].balance-20000);save();}")
    d = await pg.evaluate(LEER); await ctx.close()
    R['info'] = {'antes': a, 'despues': d}
    C.ok(R, 'se_rehace_noviembre', a['bal'] == [359129.72] and d['n'] == [] and d['bal'] == [328524] and d['b0'] == [353524], d)
    R['errores'] += errs[:3]
    return R


async def h2(b):
    """H2 (Wil 2 dic 03:42:14Z): con la fila sin pagar también se suma. Fijo con «No, me falta pagar» (all:0), cerrando la pregunta (sin all) y un
    pago menor de ₡3,000 sin respuesta: el 1 dic se suman los ₡10,605.72 que el pago no cubrió (₡359,129.72; con ₡3,000, ₡361,129.72)."""
    R = {'errores': []}; inf = {}
    for nom, total, extra, quiero in (('no', 5000, {'all': 0}, 359129.72), ('cerrar', 5000, {}, 359129.72), ('menor', 3000, {}, 361129.72)):
        e = est([tarjeta(353524 - total, 353524)], [C.pago('p1', 't1', '2026-11-13', total, interest=0, **extra)])
        r30, _, e1 = await leer_en(b, e, D30); r1, g1, e2 = await leer_en(b, e, D1)
        inf[nom] = {'30nov': r30, '1dic': r1}
        C.ok(R, f'{nom}_suma', r1['bal'] == [quiero] and g1['bal'] == [quiero] and r1['n'] and r1['n'][0]['a'] == 10605.72, [r30, r1])
        R['errores'] += e1[:3] + e2[:3]
    R['info'] = inf
    return R


async def h2_toques(b):
    """H2 por pantalla (la directora, 2 dic 04:28Z): «Ya pagué» de ₡5,000 el 13 nov tocando la hoja (₡0 en «Intereses incluidos»), y a «¿Pagaste todo?»
    «No» o «Sí» («No» no guarda `all`: payCommit con all=false, como cerrar). Después, el reloj al 1 dic y recargar: con las dos respuestas se suman los ₡10,605.72 (₡359,129.72). K287H2=0 tumba «No»."""
    R = {'errores': []}; inf = {}
    for nom, v in (('no', '0'), ('si', '1')):
        ctx, pg, errs = await abrir(b, est([tarjeta(353524, 353524)], []), '2026-11-13T10:00:00-06:00')
        await pg.evaluate("()=>{tab='today';render(true);shPay('t1')}"); await pg.wait_for_selector('#sheet [data-action=pay-confirm]', state='visible'); await C.esperar(pg, 400)
        await C.llenar(pg, '#pTotal', '5000'); await C.esperar(pg, 300)
        await pg.click('#sheet details.yp-more summary'); await C.esperar(pg, 300); await C.llenar(pg, '#pInt', '0'); await C.esperar(pg, 900)
        await pg.click('#sheet [data-action=pay-confirm]'); await C.esperar(pg, 1200)
        preg = await pg.locator(f'#sheet.open [data-action=pay-all][data-v="{v}"]').count()
        if preg:
            await pg.click(f'#sheet.open [data-action=pay-all][data-v="{v}"]'); await C.esperar(pg, 1500)
        g13 = await pg.evaluate("()=>{const p=S.payments[S.payments.length-1];return p&&{total:p.total,interest:p.interest,all:p.all===undefined?null:p.all,bal:S.debts[0].balance}}")
        await pg.clock.set_fixed_time(D1); await C.recargar(pg); await C.esperar(pg, 600)
        r1 = await pg.evaluate(LEER); g1 = await pg.evaluate(GUARDADO); await ctx.close()
        inf[nom] = {'13nov': g13, '1dic': r1}
        C.ok(R, f'{nom}_pregunta_y_respuesta', bool(preg) and g13 and g13['total'] == 5000 and g13['interest'] == 0 and g13['all'] == (1 if v == '1' else None) and g13['bal'] == 348524, g13)
        C.ok(R, f'{nom}_suma', r1['bal'] == [359129.72] and g1['bal'] == [359129.72] and bool(r1['n']) and r1['n'][0]['a'] == 10605.72, r1)
        R['errores'] += errs[:3]
    R['info'] = inf
    return R


async def h3_paso(pg, que, hora):
    """Por toques, a la hora dada del 13 nov: «saldo» escribe ₡353,524 (o ₡350,000 en el inverso) en la hoja de la deuda; «pago» anota «Ya pagué»
    de ₡5,000 con ₡0 en «Intereses incluidos» y contesta «Sí, era todo»."""
    await pg.clock.set_fixed_time('2026-11-13T%s:00-06:00' % hora); await C.esperar(pg, 200)
    if que[0] == 'saldo':
        await pg.evaluate("()=>{try{closeSheet(true)}catch(_){};shDebt('t1','dBal')}"); await C.esperar(pg, 500)
        await C.llenar(pg, '#dBal', que[1]); await pg.click('#sheet [data-action=debt-save]'); await C.esperar(pg, 700)
        await pg.evaluate("()=>{try{closeSheet(true)}catch(_){}}"); await C.esperar(pg, 300)
        return
    await pg.evaluate("()=>{tab='today';render(true);shPay('t1')}"); await pg.wait_for_selector('#sheet [data-action=pay-confirm]', state='visible'); await C.esperar(pg, 400)
    await C.llenar(pg, '#pTotal', '5000'); await C.esperar(pg, 300)
    await pg.click('#sheet details.yp-more summary'); await C.esperar(pg, 300)
    if len(que) > 1:   # la fecha del pago, atrasada
        await pg.fill('#pDate', que[1]); await pg.dispatch_event('#pDate', 'change'); await C.esperar(pg, 400)
    await C.llenar(pg, '#pInt', '0'); await C.esperar(pg, 900)
    await pg.click('#sheet [data-action=pay-confirm]'); await C.esperar(pg, 1200)
    if await pg.locator('#sheet.open [data-action=pay-all][data-v="1"]').count():
        await pg.click('#sheet.open [data-action=pay-all][data-v="1"]'); await C.esperar(pg, 1500)


async def h3(b):
    """H3 (voto de Wil 2 dic 05:35:50Z, «2. Guardar la hora ya»; spec 6v8.129 punto 3): el mismo día gana lo que pasó último. Tarjeta al 36 %,
    todo por toques el 13 nov.
      tarjeta  el caso de la tarjeta: saldo ₡353,524 escrito a las 9 a. m. y «Ya pagué» de ₡5,000 con ₡0 de interés y «Sí» a las 3 p. m.:
               el 1 dic se suman los ₡10,605.72 (₡359,129.72). Con la regla del día (la app de antes del voto) da ₡348,524: falla.
      inverso  «Ya pagué» a las 9 a. m. y el saldo del banco, ₡350,000, escrito a las 3 p. m.: el 1 dic no se suma y queda ₡350,000 (control: pasa
               también con la regla del día; falla si la app suma sin mirar el saldo escrito).
      atrasada el saldo ₡353,524 escrito a las 9 a. m. y a las 3 p. m. «Ya pagué» con fecha 10 nov: el día del saldo es posterior a la fecha del
               pago, gana lo escrito como hoy (₡348,524, sin nota). Falla con la hora del pago sola (la lectura (a) que la directora descartó).
    sin_hora (caso aparte) datos guardados sin hora: saldo escrito el 13 nov (balAt, sin balT) y el pago del 13 nov sin anotT: como hoy, gana lo escrito.
    hora_rota (K338, 3 d) datos guardados con balT roto ('x', −5, NaN) y el pago del 13 nov con hora: al abrir el balT se borra (de S y de lo
             guardado después de save) y gana lo escrito (₡348,524, sin nota). Falla si el código no borra la hora rota al abrir."""
    R = {'errores': []}; inf = {}
    for nom, pasos, quiero in (('tarjeta', ((('saldo', '353524'), '09:00'), (('pago',), '15:00')), 359129.72),
                               ('inverso', ((('pago',), '09:00'), (('saldo', '350000'), '15:00')), 350000),
                               ('atrasada', ((('saldo', '353524'), '09:00'), (('pago', '2026-11-10'), '15:00')), 348524)):
        ctx, pg, errs = await abrir(b, est([tarjeta(360000, 360000)], []), '2026-11-13T08:00:00-06:00')
        for que, hora in pasos:
            await h3_paso(pg, que, hora)
        g13 = await pg.evaluate("()=>({bal:S.debts[0].balance,balAt:S.debts[0].balAt||null,pagos:S.payments.map(p=>({total:p.total,interest:p.interest,all:p.all||null,date:p.date}))})")
        await pg.clock.set_fixed_time(D1); await C.recargar(pg); await C.esperar(pg, 600)
        r1 = await pg.evaluate(LEER); g1 = await pg.evaluate(GUARDADO); await ctx.close()
        inf[nom] = {'13nov': g13, '1dic': r1}
        bal13 = 350000 if nom == 'inverso' else 348524
        C.ok(R, f'{nom}_13nov_por_toques', g13['bal'] == bal13 and g13['balAt'] == '2026-11-13'
             and g13['pagos'] == [{'total': 5000, 'interest': 0, 'all': 1, 'date': '2026-11-10' if nom == 'atrasada' else '2026-11-13'}], g13)
        if nom == 'tarjeta':
            C.ok(R, 'tarjeta_1dic_suma', r1['bal'] == [quiero] and g1['bal'] == [quiero] and bool(r1['n']) and r1['n'][0]['a'] == 10605.72, r1)
        else:
            C.ok(R, f'{nom}_1dic_gana_lo_escrito', r1['bal'] == [quiero] and g1['bal'] == [quiero] and not r1['n'], r1)
        R['errores'] += errs[:3]
    # sin_hora: lo guardado antes de esta regla (balAt sin balT, pago sin anotT), el mismo día: como hoy
    e = fijo_est(); e['debts'][0]['balAt'] = '2026-11-13'
    r1, g1, errs = await leer_en(b, e, D1); inf['sin_hora'] = r1
    C.ok(R, 'sin_hora_1dic_gana_lo_escrito', r1['bal'] == [348524] and g1['bal'] == [348524] and not r1['n'], r1)
    R['errores'] += errs[:3]
    # K338 (3 d, informe revision/2026-12-02-k287/final/ punto 5): una hora rota del saldo en los datos del teléfono se borra al abrir (cleanPays en
    # load), como la del pago; la cifra no cambia (sin hora válida gana lo escrito, 3 b)
    for nom, malo in (('x', 'x'), ('negativa', -5), ('nan', 'NaN')):
        e = fijo_est(); e['debts'][0]['balAt'] = '2026-11-13'; e['debts'][0]['balT'] = malo
        e['payments'][0]['anotT'] = int(__import__('datetime').datetime(2026, 11, 13, 15, 0, tzinfo=__import__('datetime').timezone(__import__('datetime').timedelta(hours=-6))).timestamp() * 1000)
        ctx, pg, errs = await abrir(b, e, D1)
        r1 = await pg.evaluate(LEER); en_s = await pg.evaluate("()=>'balT' in S.debts[0]")
        await pg.evaluate("()=>save(true)"); guardado = await pg.evaluate("()=>'balT' in (JSON.parse(localStorage.getItem('%s')).debts[0])" % C.KEY)
        await ctx.close(); inf['hora_rota_' + nom] = {'1dic': r1, 'balT_en_S': en_s, 'balT_guardado': guardado}
        C.ok(R, f'hora_rota_{nom}_se_borra_al_abrir', not en_s and not guardado, inf['hora_rota_' + nom])
        C.ok(R, f'hora_rota_{nom}_gana_lo_escrito', r1['bal'] == [348524] and not r1['n'], r1)
        R['errores'] += errs[:3]
    R['info'] = inf
    return R


async def h7(b):
    """H7 (Wil 2 dic 03:42:14Z): deshacer un pago de octubre con noviembre cerrado rehace octubre y noviembre. Tarjeta ₡353,524 al 36 % al
    empezar octubre, ₡5,000 con ₡0 de interés y «Sí» el 13 oct y el 13 nov. El 1 dic: octubre suma ₡10,605.72 y noviembre ₡10,773.89
    (3 % de ₡359,129.72); saldo ₡364,903.61. Se quita el pago de octubre (saldo + ₡5,000): octubre ya no suma y noviembre suma ₡10,605.72
    (3 % de ₡353,524): saldo ₡359,129.72. Sin H7 noviembre quedaba en ₡10,773.89 (saldo ₡359,297.89)."""
    R = {'errores': []}
    e = est([tarjeta(343524, 353524)], [C.pago('p0', 't1', '2026-10-13', 5000, interest=0, all=1), C.pago('p1', 't1', '2026-11-13', 5000, interest=0, all=1)])
    e['k287'] = {'desde': '2026-10', 'n': [], 's': {}}
    ctx, pg, errs = await abrir(b, e, D1)
    a = await pg.evaluate(LEER)
    await pg.evaluate("()=>{S.payments=S.payments.filter(p=>p.id!=='p0');S.debts[0].balance=cents(S.debts[0].balance+5000);save();}")
    d = await pg.evaluate(LEER); g = await pg.evaluate(GUARDADO); await ctx.close()
    nota = lambda r, ym: [n['a'] for n in (r['n'] or []) if n['ym'] == ym]
    R['info'] = {'antes': a, 'despues': d}
    C.ok(R, 'antes_dos_meses', a['bal'] == [364903.61] and nota(a, '2026-10') == [10605.72] and nota(a, '2026-11') == [10773.89], a)
    C.ok(R, 'despues_rehace_noviembre', d['bal'] == [359129.72] and g['bal'] == [359129.72] and nota(d, '2026-10') == [] and nota(d, '2026-11') == [10605.72], d)
    R['errores'] += errs[:3]
    return R


async def dolares(b):
    R = {'errores': []}
    e = est([tarjeta(990, 1000, apr=30, mn=30)], [C.pago('p1', 't1', '2026-11-13', 10, interest=0, all=1)], budget=60, cur='$')
    r1, _, e1 = await leer_en(b, e, D1)
    e2s = est([tarjeta(39.4, 40, apr=30, mn=10)], [C.pago('p1', 't1', '2026-11-13', 0.6, interest=0.4, all=1)], budget=20, cur='$')
    r2, _, e2 = await leer_en(b, e2s, D1)
    R['info'] = [r1, r2]
    C.ok(R, 'suma_25', r1['bal'] == [1015] and r1['n'] and r1['n'][0]['a'] == 25, r1)
    C.ok(R, 'menos_de_1_no_suma', r2['bal'] == [39.4] and not r2['n'], r2)
    R['errores'] += e1[:3] + e2[:3]
    return R


async def desde(b):
    R = {'errores': []}
    e = fijo_est(); del e['k287']
    ctx, pg, errs = await abrir(b, e, D1)
    a = await pg.evaluate(LEER); g = await pg.evaluate(GUARDADO)
    await pg.evaluate("()=>save()"); g2 = await pg.evaluate(GUARDADO); await ctx.close()
    R['info'] = {'abrir': a, 'guardado': g, 'guardado_despues': g2}
    C.ok(R, 'noviembre_no_se_toca', a['bal'] == [348524] and a['desde'] == '2026-12' and g['bal'] == [348524], a)
    C.ok(R, 'desde_se_guarda', (g2['k287'] or {}).get('desde') == '2026-12', g2)
    R['errores'] += errs[:3]
    return R


async def onb(b):
    R = {'errores': []}
    o = C.deuda('o1', 'Faltan de anotar', 'card', 195000, 6000, 10, apr=20); o['onb'] = True; o['o0'] = 200000; o['m0'] = 6000
    e = est([o, tarjeta(348524, 353524)], [C.pago('p1', 't1', '2026-11-13', 5000, interest=0, all=1), C.pago('p0', 'o1', '2026-11-13', 5000, interest=0, all=1)], budget=40000)
    r1, _, e1 = await leer_en(b, e, D1)
    R['info'] = r1
    C.ok(R, 'faltan_de_anotar_sin_nota', r1['n'] is not None and all(n['d'] != 'o1' for n in r1['n']), r1)
    R['errores'] += e1[:3]
    return R


async def historial(b):
    R = {'errores': []}
    TX = {'es': ('Intereses de noviembre que el pago no cubrió', '+₡10,606'), 'en': ("November interest your payment didn't cover", '+₡10,606')}
    for lang in ('es', 'en'):
        for W in (320, 440):
            for tema in ('light', 'dark'):
                ctx, pg, errs = await abrir(b, fijo_est(), D1, lang=lang, W=W, H=900, tema=tema)
                await pg.evaluate("()=>shHist('t1')"); await C.esperar(pg, 500)
                r = await pg.evaluate("""()=>{const L=[...document.querySelectorAll('#dhList .row-btn')],k=document.querySelector('#dhList .dh-k287');if(!k)return null;const s=k.querySelector('small'),a=k.querySelector('.amt');
                  return {pos:L.indexOf(k),n:L.length,txt:s.textContent,amt:a.textContent,horas:!!a.querySelector('small'),corta:s.scrollWidth>s.clientWidth+1||a.scrollWidth>a.clientWidth+1,der:k.getBoundingClientRect().right<=innerWidth,
                   total:(document.querySelector('#dhHero .big')||{}).textContent||null}}""")
                k = f'{lang}_{W}_{tema}'; R[k] = r
                C.ok(R, f'{k}_fila', r is not None and r['txt'] == TX[lang][0] and r['amt'] == TX[lang][1] and not r['horas'] and r['pos'] == 0 and r['n'] == 2, r)
                C.ok(R, f'{k}_cabe_y_total_igual', r is not None and not r['corta'] and r['der'] and (r['total'] or '').strip() == '₡5,000', r)
                R['errores'] += errs[:3]; await ctx.close()
    return R


async def sin_fecha(b):
    R = {'errores': []}
    d = tarjeta(495000, 500000, mn=15000)
    e = est([d], [C.pago('p1', 't1', '2026-11-13', 5000, interest=0, all=1)], budget=15100)
    ctx, pg, errs = await abrir(b, e, D1)
    r = await pg.evaluate(LEER)
    await C.ir(pg, 'today'); hoy = await pg.evaluate("()=>document.getElementById('view').innerText.replace(/\\s+/g,' ')")
    await C.ir(pg, 'debts'); deu = await pg.evaluate("()=>document.getElementById('view').innerText.replace(/\\s+/g,' ')")
    await ctx.close()
    R['info'] = {'leer': r, 'hoy': hoy[:600], 'deudas': deu[:600]}
    C.ok(R, 'saldo_510000_sin_fin', r['bal'] == [510000] and not r['ok'], r)
    C.ok(R, 'textos_de_hoy', 'Tu pago no cubre los intereses' in hoy and 'son más que tu pago' in deu and 'Terminás' not in deu, R['info'])
    R['errores'] += errs[:3]
    return R


if __name__ == '__main__':
    C.correr([('fijo', fijo), ('n2', n2), ('poliza', poliza), ('mano_antes', mano_antes), ('mano_despues', mano_despues), ('h3', h3), ('deshacer', deshacer),
              ('tarde', tarde), ('dolares', dolares), ('desde', desde), ('onb', onb), ('historial', historial), ('sin_fecha', sin_fecha), ('h2', h2), ('h2_toques', h2_toques), ('h7', h7)], 'k287')
