"""v7112/k064_termina.py · segunda prueba de K064 para la deuda que termina este mes (spec 6bh.3, «Una deuda que termina este mes» y
«Pago a medias»), aparte de v7109test: su fila nunca baja de lo que falta para terminarla, redondeado hacia arriba al colón; el colón
que hace falta sale de OTRA que recibe lo de más y no termina; si no hay otra, el total sube.

Lo que dice el spec (lo esperado sale de aquí y de _motor_propio.plan, spec §3, en céntimos; ninguna cifra sale de una función de la app):
  · 151 (invariante 1): cada fila es su parte hacia abajo y las unidades que faltan para llegar al pago del mes (la suma de las partes,
    al colón) van a las de más céntimos.
  · 6bh.3: sea c lo que el banco cobra este mes (póliza y mínimo, sin pasar de lo que se debe). Ninguna fila baja de c hacia arriba; la que
    termina este mes no baja de lo que falta para terminarla hacia arriba. El colón que falta sale de la que recibe lo de más y no termina
    (la de más «lo de más» primero); si ninguna puede dar, el total sube.
  · 6bh.3 «Pago a medias»: Faltan = máx(0, parte − lo pagado al colón, c − lo pagado hacia arriba, y si termina este mes: lo que falta
    para terminarla − lo pagado, hacia arriba). «Si con la regla de siempre da menos, la fila pide lo que falta hacia arriba, y esa fila
    cuenta así en T. En la hoja, «Pagaste» y «Por pagar» siguen sumando T.»
  · 6l R: «Lo que te queda» = te llega − lo básico − T − el ahorro, igual en Tu mes y en Hoy. Hoy «Tu próximo pago» y «Ya pagué» = la
    primera fila pendiente por día de pago. Quien paga lo que pide «Ya pagué» en la que termina la deja en ₡0 (6bh.3 b: lo que pasa del
    saldo, menos de ₡1, es redondeo).
Se mira en Hoy («Tu próximo pago» y lo que trae «Ya pagué»), la hoja «Pagos de este mes» (#payList y su titular), Tu plata › Tu mes
(«Tus deudas» y «Lo que te queda») y el paso 5 de Armá tu plan (.wz-rows; solo en los estados sin pagos del mes).

Reloj: miércoles 28 oct 2026, 10:00 (Costa Rica). Casos (SOLO=id,id):
  colon_otra  ES, día, 390, ₡, bola de nieve: «Préstamo chico» termina con ₡51,315.63 (vence el 5); «Tarjeta» recibe lo que sobra de lo de
              más (₡41,184.12) y no termina; «Compra» a cuotas paga su cuota de ₡7,500.25. Pago ₡100,000. Filas ₡51,316 / ₡7,501 / ₡41,183:
              el colón de la cuota sale de la Tarjeta, no del préstamo que termina. Después, «Ya pagué» con lo que trae deja el préstamo en ₡0.
  total_sube  ES, noche, 360, ₡: «Préstamo» termina con ₡51,315.63; la otra es una compra a cuotas de ₡5,072.38 (no recibe lo de más). Pago
              ₡56,500 (lo de más que sobra no tiene a dónde ir). Nadie puede dar el colón: ₡51,316 + ₡5,073 = ₡56,389 (las partes suman
              ₡56,388.01). «Lo que te queda» ₡393,611.
  dolares     EN, noche, 320, $, avalancha, con interés: «Small loan» (48 %) termina con $312.43 (saldo $300.41 + $12.02 de interés);
              «Card» (36 %) recibe lo que sobra ($237.22); «Car loan» (12 %) paga su mínimo de $150.35. Pago $700. Filas $313 / $151 / $236.
  a_medias    ES, día, 390: colon_otra con un pago de ₡20,000.60 al préstamo el 3 oct. Faltan = máx(51,316 − 20,001, ⌈51,315.63 − 20,000.60⌉)
              = ₡31,316 (la regla de siempre daría ₡31,315). T = 20,001 + 31,316 + 41,183 + 7,501 = ₡100,001; la hoja: Pagaste ₡20,001 y
              Por pagar ₡80,000; Tu mes «Pagado ✓ −₡20,001» y «Por pagar −₡80,000»; queda ₡349,999.
  control     las cuentas de arriba hechas a mano contra el modelo (sin navegador).

Prueba de que puede fallar (copias de app/index.html con UN cambio, APP=copia; 7 nov 2026, v7.112 8f2f5802, Chromium 1243):
  | mutante (antes → después)                                                                   | resultado (casos en rojo)                      |
  | K1, sin el piso de la que termina (monthSplit): `cl[i]?Math.ceil(a[i]-1e-9):0` → `0`        | colon_otra, dolares, a_medias: la Tarjeta/Card |
  |     pide ₡41,184/$237 (el colón ya no sale de ella) y T sube ₡1 («Lo que te queda» ₡349,999); paso 5 dice ₡51,315. La fila de la que     |
  |     termina sigue en ₡51,316 en Hoy y en la hoja porque Faltan (6bh.3 «Pago a medias») tiene su propio piso: por eso total_sube pasa     |
  | K2, el colón sale de la que termina (monthSplit, si left<0 da primero la que termina)         | lo mismo que K1                                |
  | K3, sin el piso de la que termina en Faltan: `clr?Math.ceil(cents(aB-pX)-1e-9):0` → `0`      | a_medias: pide ₡31,315 («Faltan ₡31,315»)      |
  | K1+K3 (ningún piso de la que termina)                                                       | los cuatro: Hoy «₡51,315», «Ya pagué» 51,315 y el pago queda con «cero» 0.63 (se perdona, no se paga) |
  | K2+K3                                                                                       | los cuatro, lo mismo                           |
Con la v7.112 sin cambio pasa. Ojo: la app pone en ₡0 una deuda a la que le queda menos de ₡1 (6t.7 punto 6, «cero»): mirar solo el saldo
después de pagar no ve el colón que falta; la prueba mira que el pago no lleve «cero».

Uso (desde pruebas/):  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python v7112/k064_termina.py          APP=/ruta/copia/index.html python v7112/k064_termina.py          SOLO=total_sube
Solo Chromium; no comprobado en iPhone.
"""
import asyncio, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _k063cifras as K  # noqa: E402
from _k063cifras import (deuda, estado, c, unidades, money, hacia_arriba, ok, llenar, JS_PASO, correr)  # noqa: E402
from _motor_propio import plan  # noqa: E402


# ---------------------------------------------------------------- el reparto del spec (unidades enteras)
def filas_del_mes(inicio, pago, metodo):
    """151 + 6bh.3, con el mes 1 del motor propio sobre los saldos de inicio del mes."""
    P = plan(inicio, pago, metodo); a, cc = P['a'], P['cc']; n = len(a)
    termina = [a[i] > 0 and P['fin'].get(inicio[i]['id']) == 1 for i in range(n)]
    r = [x // 100 for x in a]
    faltan = unidades(sum(a)) - sum(r)
    resto = sorted([i for i in range(n) if a[i] % 100], key=lambda i: (-(a[i] % 100), i))
    assert faltan <= len(resto)
    if 0 < faltan < len(resto):
        assert a[resto[faltan - 1]] % 100 != a[resto[faltan]] % 100, 'empate de céntimos: el caso no decide'
    for i in resto[:faltan]:
        r[i] += 1
    piso = [hacia_arriba(a[i]) if termina[i] else hacia_arriba(cc[i]) for i in range(n)]
    for i in range(n):
        while r[i] < piso[i]:
            r[i] += 1
            dan = sorted([j for j in range(n) if not termina[j] and a[j] > cc[j] and r[j] - 1 >= piso[j]], key=lambda j: (-(a[j] - cc[j]), j))
            if dan:
                r[dan[0]] -= 1          # el colón sale de la que recibe lo de más y no termina
            # si no hay quien dé, el total sube
    return r, P, termina


def faltan_a_medias(parte, a_exacto, c_banco, termina, pagado_cent):
    """6bh.3 «Pago a medias» (texto final)."""
    return max(0, parte - unidades(pagado_cent), hacia_arriba(c_banco - pagado_cent),
               hacia_arriba(a_exacto - pagado_cent) if termina else 0)


# ---------------------------------------------------------------- estados
COLON_OTRA = [deuda('t', 'Tarjeta', 400000, 20000, 25), deuda('l', 'Préstamo chico', 51315.63, 3000.10, 5, type='loan'),
              deuda('k', 'Compra', 90000, 7500.25, 15, type='cuotas')]
TOTAL_SUBE = [deuda('l', 'Préstamo', 51315.63, 5000.40, 12, type='loan'), deuda('k', 'Compra', 60000, 5072.38, 20, type='cuotas')]
DOLARES = [deuda('e', 'Small loan', 300.41, 20, 3, type='loan', apr=48), deuda('f', 'Car loan', 5000, 150.35, 14, type='loan', apr=12),
           deuda('h', 'Card', 2000, 60, 18, apr=36)]
PAGO_MEDIAS = {'id': 'm1', 'debt': 'l', 'date': '2026-10-03', 'total': 20000.60, 'interest': 0, 'ins': 0}


def medias_deudas():
    ds = [dict(d) for d in COLON_OTRA]
    ds[1]['balance'] = round(51315.63 - 20000.60, 2)      # el saldo ya bajó con el pago: ₡31,315.03
    return ds


#            id            deudas guardadas   saldos de inicio  pagos            pago    método        cur  lang  tema    W    llega   básico  ahorro
CASOS_K = {'colon_otra': (COLON_OTRA, COLON_OTRA, [], 100000, 'snowball', '₡', 'es', 'light', 390, 900000, 400000, 50000),
           'total_sube': (TOTAL_SUBE, TOTAL_SUBE, [], 56500, 'snowball', '₡', 'es', 'dark', 360, 900000, 400000, 50000),
           'dolares': (DOLARES, DOLARES, [], 700, 'avalanche', '$', 'en', 'dark', 320, 3000, 1200, 100),
           'a_medias': (medias_deudas(), COLON_OTRA, [PAGO_MEDIAS], 100000, 'snowball', '₡', 'es', 'light', 390, 900000, 400000, 50000)}


def esperado(tg):
    guard, inicio, pagos, pago, metodo, cur, lang, tema, W, inc, ess, fund = CASOS_K[tg]
    r, P, termina = filas_del_mes(inicio, pago, metodo)
    filas = []
    for i, d in enumerate(guard):
        pc = c(sum(p['total'] for p in pagos if p['debt'] == d['id']))
        if pc:
            f = faltan_a_medias(r[i], P['a'][i], P['cc'][i], termina[i], pc)
            filas.append({'id': d['id'], 'name': d['name'], 'due': d['due'], 'paid': f == 0, 'pagado': unidades(pc), 'falta': f})
        else:
            filas.append({'id': d['id'], 'name': d['name'], 'due': d['due'], 'paid': False, 'pagado': 0, 'falta': r[i]})
    filas.sort(key=lambda x: x['due'])
    T = sum(x['pagado'] + x['falta'] for x in filas)
    return {'r': r, 'P': P, 'termina': termina, 'filas': filas, 'T': T, 'queda': inc - ess - fund - T, 'cur': cur}


# ---------------------------------------------------------------- lo que se ve
N_JS = "const N=s=>(s||'').replace(/[\\u00a0\\u202f\\u2009]/g,' ').replace(/\\s+/g,' ').trim();"
LEER_HOY = "()=>{" + N_JS + """const f=document.querySelector('#view .focus-card'),b=f&&f.querySelector('.big'),l=f&&f.querySelector('.linea'),u=document.querySelector('#untilCard .num');
  return {big:b?N(b.textContent):null,linea:l?N(l.innerText):null,until:u?N(u.textContent):null}}"""
LEER_HOJA = "()=>{" + N_JS + """const h=document.getElementById('mpHero');return {big:h?N(h.querySelector('.big').textContent):null,hint:h?N((h.querySelector('.hint')||{}).textContent):null,
  rows:[...document.querySelectorAll('#payList .mp-row')].map(r=>({id:r.dataset.id,done:r.classList.contains('done'),amt:N(r.querySelector('.mp-r .amt').textContent),sm:N(r.querySelector('.mp-r small').textContent)})),
  pay:(b=>b?{id:b.dataset.id,a:b.dataset.amount}:null)(document.getElementById('mpPay'))}}"""
LEER_TUMES = "()=>{" + N_JS + """const rows=[...document.querySelectorAll('#payOrder .row-btn')].map(b=>{const nm=b.querySelector('.name'),sm=nm&&nm.querySelector('small');
  return {lab:N([...nm.childNodes].filter(n=>!(n.nodeType===1&&n.tagName==='SMALL')).map(n=>n.textContent).join('')),sm:sm?N(sm.textContent):'',amt:N((b.querySelector('.amt')||{}).textContent),ok:b.classList.contains('ok')}});
  const t=document.querySelector('#mnTot .amt');return {rows,tot:t?N(t.textContent):null}}"""
LEER_PASO5 = "()=>{" + N_JS + """return [...document.querySelectorAll('.wz-rows .wz-row')].map(r=>[N(r.querySelector('span').childNodes[0].textContent),N(r.querySelector('strong').textContent)])}"""


async def cerrar(pg):
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await pg.wait_for_timeout(150)


async def pestana(pg, cual):
    await cerrar(pg)
    await pg.locator(f'#nav [data-tab={cual}]').first.click(); await pg.wait_for_timeout(500)


async def un_caso(N, R, tg):
    guard, inicio, pagos, pago, metodo, cur, lang, tema, W, inc, ess, fund = CASOS_K[tg]
    E = esperado(tg); filas = E['filas']
    e = estado(guard, pago, lang, tema, cur, method=metodo, salary=inc, essentials=ess, payday=30)
    e['payments'] = [dict(p) for p in pagos]; e['fund'] = {'balance': 0, 'monthly': fund}
    # la premisa: una deuda termina este mes y su parte exacta trae céntimos (si no, no hay nada que medir)
    i_t = [i for i, x in enumerate(E['termina']) if x]
    ok(R, f'{tg}_premisa', len(i_t) == 1 and E['P']['a'][i_t[0]] % 100 > 0, {'a': E['P']['a'], 'c': E['P']['cc'], 'fin': E['P']['fin']})
    term = inicio[i_t[0]] if i_t else None
    pg = await N.abrir(e, W, caso=tg)
    L = await pg.evaluate("l=>I18N[l]", lang)
    # la fila de la que termina nunca baja de lo que falta para terminarla (lo esperado ya lo cumple; aquí se dice aparte, con lo que se ve)
    pend = [x for x in filas if not x['paid']]
    # Hoy
    await pestana(pg, 'today')
    hy = await pg.evaluate(LEER_HOY)
    ok(R, f'{tg}_hoy_proximo', hy['big'] == money(100 * pend[0]['falta'], cur) and pend[0]['name'] in (hy['linea'] or ''),
       {'visto': hy, 'esperado': money(100 * pend[0]['falta'], cur), 'deuda': pend[0]['name']})
    ok(R, f'{tg}_hoy_queda', hy['until'] == money(100 * E['queda'], cur), {'visto': hy['until'], 'esperado': money(100 * E['queda'], cur)})
    # la hoja «Pagos de este mes»
    await pestana(pg, 'savings')
    await pg.locator('#payOrder [data-action=month]').first.click(); await pg.wait_for_timeout(500)
    h = await pg.evaluate(LEER_HOJA)
    esp_rows = [{'id': x['id'], 'done': x['paid'], 'amt': money(100 * (x['pagado'] if x['paid'] else x['falta']), cur),
                 'sm': '✓' if x['paid'] else (llenar(L['mp_left'], amount=money(100 * x['falta'], cur)) if x['pagado'] else L['mp_to_pay'])} for x in filas]
    ok(R, f'{tg}_hoja_filas', h['rows'] == esp_rows, {'visto': h['rows'], 'esperado': esp_rows})
    pag = sum(x['pagado'] for x in filas); falta = sum(x['falta'] for x in filas)
    ok(R, f'{tg}_hoja_titular', h['big'] == money(100 * falta, cur) and h['hint'] == L['pa_paid'] + ' ' + money(100 * pag, cur),
       {'visto': [h['big'], h['hint']], 'esperado': [money(100 * falta, cur), L['pa_paid'] + ' ' + money(100 * pag, cur)]})
    vt = [r for r in h['rows'] if term and r['id'] == term['id']]
    if term and not [x for x in filas if x['id'] == term['id']][0]['paid']:
        # lo que falta para terminarla, al céntimo: saldo de inicio + interés del mes − lo pagado
        dc = E['P']['a'][i_t[0]] - c(sum(p['total'] for p in pagos if p['debt'] == term['id']))
        ok(R, f'{tg}_termina_no_baja', len(vt) == 1 and vt[0]['amt'] == money(100 * hacia_arriba(dc), cur), {'visto': vt, 'debe_centimos': dc})
    # «Ya pagué» de la hoja (la fila elegida es la primera pendiente) = Hoy
    ok(R, f'{tg}_ya_pague_hoja', h['pay'] == {'id': pend[0]['id'], 'a': str(pend[0]['falta'])}, {'visto': h['pay'], 'esperado': [pend[0]['id'], pend[0]['falta']]})
    # Tu mes
    await pestana(pg, 'savings')
    tm = await pg.evaluate(LEER_TUMES)
    deu = [r for r in tm['rows'] if r['lab'] == L['mn_o_debts']]
    if pag:
        esp = [{'lab': L['mn_o_debts'], 'sm': L['yv_row_paid'], 'amt': '−' + money(100 * pag, cur), 'ok': True},
               {'lab': L['mn_o_debts'], 'sm': L['mp_to_pay'], 'amt': '−' + money(100 * falta, cur), 'ok': False}]
    else:
        esp = [{'lab': L['mn_o_debts'], 'sm': L['mp_to_pay'], 'amt': '−' + money(100 * E['T'], cur), 'ok': False}]
    ok(R, f'{tg}_tumes_deudas', deu == esp, {'visto': deu, 'esperado': esp})
    ok(R, f'{tg}_tumes_queda', tm['tot'] == money(100 * E['queda'], cur), {'visto': tm['tot'], 'esperado': money(100 * E['queda'], cur)})
    # el paso 5 de Armá tu plan (las partes del mes; solo sin pagos del mes)
    if not pagos:
        await cerrar(pg)
        st = await pg.evaluate(JS_PASO, 5); await pg.wait_for_timeout(450)
        w = await pg.evaluate(LEER_PASO5)
        esp5 = {d['name']: money(100 * E['r'][i], cur) for i, d in enumerate(guard)}
        ok(R, f'{tg}_paso5', st == 5 and dict(w) == esp5, {'paso': st, 'visto': w, 'esperado': esp5})
        await pg.evaluate("()=>{try{wizClose&&wizClose()}catch(e){};try{wiz=null;render(true)}catch(e){}}"); await pg.wait_for_timeout(300)
    R[f'info_{tg}'] = {'filas': [(x['name'], x['pagado'], x['falta']) for x in filas], 'T': E['T'], 'queda': E['queda']}
    return pg, E, L


async def c_colon_otra(N, R):
    pg, E, L = await un_caso(N, R, 'colon_otra')
    # pagar lo que trae «Ya pagué» desde Hoy deja el préstamo que termina en 0 (no queda debiendo ₡0.63 ni ₡0.37)
    await pestana(pg, 'today')
    await pg.locator('#view .focus-card [data-action=pay]').first.click(); await pg.wait_for_timeout(500)
    v = await pg.evaluate("()=>{const f=document.getElementById('pTotal');return f?f.value:null}")
    ok(R, 'colon_otra_ya_pague_hoy', v is not None and float(v.replace(',', '')) == 51316, {'visto': v, 'esperado': 51316})
    await pg.locator('[data-action=pay-confirm]').first.click(); await pg.wait_for_timeout(600)
    g = json.loads(await pg.evaluate("k=>localStorage.getItem(k)", K.KEY))
    bl = [d['balance'] for d in g['debts'] if d['id'] == 'l']
    pl = [p for p in g['payments'] if p['debt'] == 'l']
    R['info_colon_otra_despues_de_pagar'] = {'saldo': bl, 'pagos': pl}
    # la app pone en ₡0 una deuda a la que le queda menos de ₡1 y anota ese resto en «cero» (lo que no se pagó, 6t.7 punto 6): no basta
    # mirar el saldo. Nadie queda debiendo = lo pagado llega a lo que se debía (₡51,315.63) y el pago no lleva «cero»
    ok(R, 'colon_otra_queda_en_cero', len(pl) == 1 and bl == [0] and c(pl[0]['total']) >= c(51315.63) and not (pl[0].get('cero') or 0) > 0,
       {'saldo': bl, 'pagos': pl})


def _hace(tg):
    async def f(N, R):
        await un_caso(N, R, tg)
    return f


async def c_control(N, R):
    """a mano (céntimos). colon_otra: mínimos 20,000 + 3,000.10 + 7,500.25 = 30,500.35; quedan 69,499.65; el préstamo (48,315.53 después
    de su mínimo) termina: 51,315.63; los 21,184.12 que sobran van a la Tarjeta: 41,184.12. Hacia abajo 41,184 + 51,315 + 7,500 = 99,999;
    falta 1 → .63 (préstamo): 51,316. La cuota no baja de ⌈7,500.25⌉ = 7,501: el colón sale de la Tarjeta → 41,183 / 51,316 / 7,501.
    total_sube: 51,315.63 + 5,072.38 = 56,388.01 (lo que sobra del pago, ₡111.99, no va a la compra a cuotas); hacia abajo 51,315 + 5,072,
    falta 1 → .63: 51,316; la cuota sube a 5,073 y nadie da: 56,389. dolares: interés 300.41 × 4 % = 12.0164 → 12.02 (312.43); Card 60.00,
    Car loan 50.00; mínimos 20 + 150.35 + 60 = 230.35; quedan 469.65: Small loan 292.43 más (termina, 312.43), Card 177.22 más (237.22);
    hacia abajo 312 + 150 + 237 = 699, falta 1 → .43: 313; Car loan sube a 151 y da la Card: 313 / 151 / 236.
    a_medias: Faltan del préstamo = máx(51,316 − 20,001, ⌈3,000.10 − 20,000.60⌉, ⌈51,315.63 − 20,000.60⌉ = ⌈31,315.03⌉) = 31,316."""
    a = esperado('colon_otra'); b = esperado('total_sube'); d = esperado('dolares'); m = esperado('a_medias')
    ok(R, 'control_colon_otra', a['P']['a'] == [4118412, 5131563, 750025] and a['r'] == [41183, 51316, 7501] and a['T'] == 100000, a['r'])
    ok(R, 'control_total_sube', b['P']['a'] == [5131563, 507238] and b['r'] == [51316, 5073] and b['T'] == 56389 and b['queda'] == 393611, b['r'])
    ok(R, 'control_dolares', d['P']['a'] == [31243, 15035, 23722] and d['r'] == [313, 151, 236], d['r'])
    ok(R, 'control_a_medias', [(x['id'], x['pagado'], x['falta']) for x in m['filas']] == [('l', 20001, 31316), ('k', 0, 7501), ('t', 0, 41183)]
       and m['T'] == 100001 and m['queda'] == 349999, m['filas'])


CASOS = [('control', c_control), ('colon_otra', c_colon_otra), ('total_sube', _hace('total_sube')), ('dolares', _hace('dolares')),
         ('a_medias', _hace('a_medias'))]

if __name__ == '__main__':
    asyncio.run(correr(CASOS, 'k064_termina'))
