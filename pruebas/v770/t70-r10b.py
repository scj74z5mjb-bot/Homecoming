"""t70-r10b · spec 6q.2 R10b y 6q.3 N7, N9 y N10 (PRO-6 B, P3 «1 A, 2 B», cajitas 11 A y 12 A), al día con 6u.2 B9 (v7.80): la quincena de hoy y su frase.

Con 6u cambia la resta de la de hoy (B9): Gh = máx(0, Sgh − eh) + Oh, con Sgh lo anotado en los 5 grupos y Oh lo de «Otros» desde el 1 o el 16 (antes, 6q:
Gh = Qh + máx(0, Bh − eh), con Gustitos y Sin grupo enteros). Los gastos de los casos de 6q que eran «Sin grupo» o «Gustitos enteros» van a «Otros» (cuentan
enteros, así que sus números no cambian); «Comida» sigue contra la mitad de lo básico. Hay que tener los grupos guardados (B0): sin ellos no se resta nada
(B1d, «sin cajitas no se resta nada»). Casos nuevos de 6u: Gustitos contra la mitad de lo básico (n2_10_gustos_450, p3_gustos_150, p3_mezcla) y sin
grupos (p3_sin_grupos). Los estados guardan los grupos con el reparto de pro_ref.repartir (Σ a = lo básico).

Casos fijos del spec N9/N10:
  plan de la pregunta N2 (₡1,000,000; ₡700,000 del 1 al 15; lo básico ₡400,000; ahorro ₡200,000; q1 ₡500,000, q2 −₡100,000):
    hoy 20 sin gastos → la de hoy −₡100,000 y «Pasá ₡100,000»; hoy 10 con ₡450,000 de Gustitos → ₡50,000 sin frase;
    con ₡520,000 → −₡20,000 y «no alcanza por ₡20,000».
  caso 1 de P3 (₡300,000 del 1 al 15, sin deudas, plan ₡100,000 / ₡300,000, ₡150,000 de Gustitos el 10) → −₡50,000 y solo «Pasá ₡50,000».
  caso 2 (más ₡2,500) → −₡52,500 y «Pasá ₡52,500».
Bordes: el 15 es de la primera y el 16 de la segunda; lo del 1 al 15 no cuenta el 16; Comida ₡200,001 con la mitad de lo básico ₡200,001 da Gh = 0;
cuenta desde el 1 aunque el día de pago sea el 5 (I < L); desde el 16 con gastos, «Pasá» sale del plan. Y 150 al azar contra pro_ref.quincena.
Falla con la v7.66 (no hay proQuin). Mutantes: m15 a m19 de mutantes.py.

Al día con 6ad (v7.87, «anotar gratis»), a propósito:
  · 6ad.2 (DECIDIDO, Wilmer 1 nov 00:17:46Z, «Sí, que sumen siempre igual»): la cajita de hoy resta el mismo G que «Lo que te queda»: qh' = qh − G,
    con G = máx(0, Sg − M) + O del período de B4 (L ≤ d ≤ hoy, con todo lo básico), no Gh desde el 1 o el 16 contra la mitad. Reemplaza la resta de
    Gh de B9 y la regla de N7. Lo de arriba que dice «desde el 1 o el 16» y «contra la mitad de lo básico» ya no vale; los casos se quedan con su
    número nuevo escrito a mano. Se comprueba q1' + q2' = free − G.
  · 6ad.2 reemplaza B1d: sin grupos guardados también resta (p3_sin_grupos).
  · 6ad.2 «La frase de la quincena desde el 16» (Wilmer, 1 nov, tarjeta «A: usar la cajita»): desde el 16 «Pasá» sale de q1 y q2' = q2 − G (N9) y
    «Esta quincena no alcanza…» no sale nunca; del 1 al 15 sigue igual. Casos a mano: dia16_gasto (ahora «Pasá ₡50,000») y n2_20_gasto (₡101,000).
  · 6ad.3: en la hoja de la quincena la fila de lo gastado muestra G con el nombre de B7, sin la línea chica «desde el 1» / «desde el 16».
De la revisión de la matemática del 21 oct (C1), con la hoja de la quincena abierta (*_hoja): M41 (la hoja con «Pasá…» del plan) y M42 («desde el 16» en la primera).
"""
import datetime
from _v770 import solo_este, est_pro, gasto, leer_con, filas_peso, M
from _azar import al_azar

D = datetime.date


def n2(g=(), **k):
    return est_pro(g, q={'on': True, 'a': 700000}, **dict(dict(salary=1000000, essentials=400000, fund={'balance': 0, 'monthly': 200000, 'log': []}, grp='auto'), **k))


def p3(g=(), **k):
    return est_pro(g, q={'on': True, 'a': 300000}, **dict(dict(salary=800000, essentials=400000, grp='auto'), **k))


G = lambda i, d, a, k='otros': gasto(i, d, a, k)
# (nombre, hoy, estado, (h, Gh, la de hoy, move, short))
FIJOS = [
    ('n2_20', D(2026, 10, 20), n2(), (2, 0, -100000, 100000, None)),
    ('n2_10_450', D(2026, 10, 10), n2([G(1, '2026-10-03', 450000)]), (1, 450000, 50000, None, None)),
    ('n2_10_520', D(2026, 10, 10), n2([G(1, '2026-10-03', 520000)]), (1, 520000, -20000, None, 20000)),
    ('p3_1', D(2026, 10, 10), p3([G(1, '2026-10-10', 150000)]), (1, 150000, -50000, 50000, None)),
    ('p3_2', D(2026, 10, 10), p3([G(1, '2026-10-10', 150000), G(2, '2026-10-09', 2500)]), (1, 152500, -52500, 52500, None)),
    ('dia15', D(2026, 10, 15), p3([G(1, '2026-10-15', 150000)]), (1, 150000, -50000, 50000, None)),
    # 6ad.2: lo del 15 cuenta el 16 (está en el período desde el 30 sep): G = ₡150,000 y la de hoy 300,000 − 150,000 (antes (2, 0, 300000, …))
    ('dia16', D(2026, 10, 16), p3([G(1, '2026-10-15', 150000)]), (2, 150000, 150000, None, None)),
    # 6ad.2 «La frase de la quincena desde el 16»: q1 = 100,000, q2 = 300,000, G = 350,000, q2' = −50,000 y q1 ≥ 50,000: «Pasá ₡50,000»
    # (antes «Esta quincena no alcanza…» con (2, 350000, −50000, None, 50000))
    ('dia16_gasto', D(2026, 10, 16), p3([G(1, '2026-10-16', 350000)]), (2, 350000, -50000, 50000, None)),
    ('comida_mitad', D(2026, 10, 20), p3([G(1, '2026-10-16', 200001, 'comida')], essentials=400001), (2, 0, 299999, None, None)),
    # 6ad.2: Comida ₡200,002 contra todo lo básico (₡400,001), no contra la mitad: G = 0 (antes Gh = 1; «se pierde el aviso … en esta mitad»)
    ('comida_mas', D(2026, 10, 20), p3([G(1, '2026-10-16', 200002, 'comida')], essentials=400001), (2, 0, 299999, None, None)),
    # 6ad.2: con día de pago el 5 el período empieza el 5 (B4); lo del 2 ya no cuenta: G = 0 (antes contaba desde el 1: (1, 150000, −50000, 50000, None))
    ('desde_1_con_L5', D(2026, 10, 10), p3([G(1, '2026-10-02', 150000)], payday=5), (1, 0, 100000, None, None)),
    # 6ad.2 «La frase de la quincena desde el 16»: q1 = 500,000, q2 = −100,000, G = 1,000, q2' = −101,000: «Pasá ₡101,000» (antes ₡100,000, con q2 sin restar G)
    ('n2_20_gasto', D(2026, 10, 20), n2([G(1, '2026-10-17', 1000)]), (2, 1000, -101000, 101000, None)),
    ('futuro', D(2026, 10, 10), p3([G(1, '2026-10-11', 150000)]), (1, 0, 100000, None, None)),
    # 6u.2 B9 (casos nuevos, a mano): q1 y q2 del plan salen de N6 y no cambian; lo que cambia es lo que resta la de hoy
    # n2: q1 = 700,000 − 200,000 = 500,000 y q2 = 300,000 − (200,000 + 200,000) = −100,000. 6ad.2: Gustitos 450,000 contra M = 400,000 (antes contra
    # eh = 200,000, Gh = 250,000): G = 50,000, la de hoy 450,000; «Pasá ₡100,000» (con q1' y q2, N9)
    ('n2_10_gustos_450', D(2026, 10, 10), n2([G(1, '2026-10-03', 450000, 'gustos')]), (1, 50000, 450000, 100000, None)),
    # p3: q1 = 300,000 − 200,000 = 100,000; Gustitos 150,000 ≤ eh = 200,000: Gh = 0 (con 6q restaba 150,000)
    ('p3_gustos_150', D(2026, 10, 10), p3([G(1, '2026-10-10', 150000, 'gustos')]), (1, 0, 100000, None, None)),
    # 6ad.2: Casa 100,000 + Gustitos 150,000 = Sg 250,000 ≤ M = 400,000 (antes contra eh: 50,000 de más), más Otros 20,000: G = 20,000, la de hoy 80,000 y
    # q2 = 300,000: ni «Pasá» ni «no alcanza» (antes Gh = 70,000 y la de hoy 30,000)
    ('p3_mezcla', D(2026, 10, 10), p3([G(1, '2026-10-05', 100000, 'casa'), G(2, '2026-10-06', 150000, 'gustos'), G(3, '2026-10-07', 20000, 'otros')]),
     (1, 20000, 80000, None, None)),
    # 6ad.2 (reemplaza «B1d aplicado a B9»): sin grupos guardados hay tarjeta (inc > 0 y ess > 0) y «Otros» resta entero: G = 150,000, la de hoy −50,000
    # y «Pasá ₡50,000» (como p3_1)
    ('p3_sin_grupos', D(2026, 10, 10), p3([G(1, '2026-10-10', 150000)], grp=None), (1, 150000, -50000, 50000, None)),
]


HOJA_QUIN = ('n2_20', 'n2_10_450', 'n2_10_520', 'p3_1', 'dia15', 'dia16_gasto')
VER_HOJA = r"""async(G)=>{tab='savings';render();await new Promise(r=>setTimeout(r,300));const tx=e=>e?e.textContent.replace(/\s+/g,' ').trim():null;
  const abajo=tx(document.getElementById('pfQPh'));shQuin();await new Promise(r=>setTimeout(r,400));const b=document.getElementById('sheetBody');
  const o={abajo,hoja:tx(b.querySelector(':scope > p.body')),desde:tx(b.querySelector('.pf-qbox .runway small')),todo:tx(b),
    T:{move:t('pp_move'),short:t('pf_q_short'),since_1:t('pf_q_since_1'),since_16:t('pf_q_since_16'),spent:t('pp_spent_k'),bg_other:t('bg_other'),bg_over_row:t('bg_over_row'),bg_more_row:t('bg_more_row')},money:{}};
  [100000,50000,20000,52500,G].forEach(x=>o.money[x]=money(x));
  o.cajas=[...b.querySelectorAll('.pf-qbox')].map(bx=>({id:bx.id,filas:[...bx.querySelectorAll('.runway')].map(r=>[tx(r.querySelector('span')),tx(r.querySelector('strong'))])}));closeSheet(true);await new Promise(r=>setTimeout(r,250));return o;}"""


COB = {'cajitas': 0, 'Gh_mayor_0': 0, 'sin_grupos_con_cajitas': 0, 'frase_pasa': 0, 'frase_no_alcanza': 0}


def comparar(est, hoy, app):
    if not app['has']:
        return ['sin proQuin']
    m = M.quincena(est, hoy, app['parts'], filas_peso(app))
    if m:
        COB['cajitas'] += 1
        COB['Gh_mayor_0'] += m['Gh'] > 0
        COB['sin_grupos_con_cajitas'] += not M.bg(est, hoy, app['parts'])['ok']
        COB['frase_pasa'] += m['move'] is not None
        COB['frase_no_alcanza'] += m['short'] is not None
    a = app['quin']
    if m is None or a is None:
        return [] if (m is None and a is None) else [{'app': a and a.get('qhp'), 'modelo': m and m['qhp']}]
    out = [{k: [a.get(k), m[k]]} for k in ('h', 'Gh', 'qh', 'qhp', 'q1p', 'q2p', 'move', 'short') if a.get(k) != m[k]]
    # 6ad.2 (decidido 1 nov 00:17:46Z) y 6ad.8: las dos cajitas suman siempre «Lo que te queda»: q1' + q2' = free − G (±0,50)
    G_ = M.bg(est, hoy, app['parts'])['G']
    if abs((a.get('q1p') or 0) + (a.get('q2p') or 0) - M.queda(app['parts'], G_)) > 0.5:
        out.append({'suman_lo_que_te_queda_6ad': [a.get('q1p'), a.get('q2p'), M.queda(app['parts'], G_)]})
    return out


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(390, 844)
    for k, hoy, est, want in FIJOS:
        app = await leer_con(pg, est, hoy)
        q = app['quin'] if app['has'] else None
        got = None if not q else (q['h'], q['Gh'], q['qhp'], q['move'], q['short'])
        R[f'info_{k}'] = got if app['has'] else 'sin proQuin'
        R[f'ok_{k}'] = app['has'] and got == want and comparar(est, hoy, app) == []
        if k in HOJA_QUIN:
            # (C1, M41 y M42) con la hoja de la quincena abierta: la frase de la hoja es la de debajo de las cajitas (N8, T20 A: «la misma frase»)
            # y la fila «Lo gastado» dice «desde el 1» del 1 al 15 y «desde el 16» después (70-Q21)
            G_ = M.bg(est, hoy, app['parts'])['G']
            v = await pg.evaluate(VER_HOJA, G_)
            ph = None if want[3] is None and want[4] is None else v['T']['move' if want[3] is not None else 'short']
            R[f'info_{k}_hoja'] = v
            # 6ad.3: «la fila de lo gastado muestra G … con el nombre de B7 («Otros», «Lo que te pasaste» u «Otros y lo que te pasaste»), sin la línea
            # chica «desde el 1» / «desde el 16», y solo si G > 0» (antes se pedía v['desde'] == «desde el 1» o «desde el 16»)
            b = M.bg(est, hoy, app['parts'])
            nombre = 'bg_more_row' if (b['O'] > 0 and b['G'] - b['O'] > 0) else ('bg_other' if b['O'] > 0 else 'bg_over_row')
            sin_desde = v['desde'] is None and v['T']['since_1'] not in (v['todo'] or '') and v['T']['since_16'] not in (v['todo'] or '')
            # la caja de hoy (h = want[0]); en ella, SOLO ahí, se busca la fila de G (no en todo el texto de la hoja, donde «Otros» puede salir de otro lado)
            caja = next((c['filas'] for c in v['cajas'] if c['id'] == ('pfQB1' if want[0] == 1 else 'pfQB2')), [])
            nombres = {v['T']['bg_other'], v['T']['bg_over_row'], v['T']['bg_more_row']}
            filas_g = [f for f in caja if f[0] in nombres or f[0] == v['T'].get('spent')]
            if want[1] > 0:
                # «solo si G > 0», con el nombre de B7 y el monto −G, entre «Sale» y «Queda»
                fila_g = len(filas_g) == 1 and filas_g[0][0] == v['T'][nombre] and filas_g[0][1] == '−' + v['money'][str(want[1])] and len(caja) == 4
            else:
                # G = 0: la fila NO sale (la caja trae solo Entra, Sale y Queda)
                fila_g = filas_g == [] and len(caja) == 3
            R[f'info_{k}_caja_de_hoy'] = caja
            R[f'ok_{k}_hoja'] = (v['abajo'] == v['hoja'] == (ph and ph.replace('{amount}', v['money'][str(want[3] if want[3] is not None else want[4])]))
                                 and sin_desde and fila_g)
    vistos, malos = await al_azar(pg, 7711, comparar)
    R['info_azar'] = {'vistos': vistos, 'malos': malos[:6]}
    R['ok_azar'] = vistos > 0 and not malos
    R['info_cobertura'] = dict(COB)
    R['ok_control_cobertura'] = vistos < 100 or all(COB[k] > 0 for k in COB)
    R['errores'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t70-r10b', caso)
