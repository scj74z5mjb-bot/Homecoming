"""t66-dia · spec 6o.1 (N1, N2; C1–C4, C6, C10), K1 del borrador: «Por día» en Tu plata y su hoja, contra el modelo de _v766.py.

Qué mide, por escenario (los fijos del borrador y N al azar con semilla 766; N=400 por defecto, N=40 para una corrida corta):
  - con lo básico y la cuenta mayor que 0: la cajita «Por día» dice «{a}» (sin «unos» desde la v7.70, 6q.8 1 A) y «del mes, parejo» (desde la v8, 6v8.36: «repartido en todo el mes»), con a = floor(floor(free ÷ días) ÷ st) × st
    (st = 100 en colones, 1 en dólares), free = lo que te queda del modelo y días = el largo del período (C1, C2, C3);
  - su hoja: «Lo que te queda» · free, «Entre {n} días, de un pago al siguiente» · «{floor(free ÷ n)} por día» (C4), «Redondeado» · «unos {a}»;
  - = el número grande de arriba, el total de «Tu mes» y la cajita «Hasta tu día de pago» de Hoy (todos money(free));
  - invariantes: a × días ≤ free; a % 100 = 0 en colones; free − a × días ≤ st × días − 1;
  - la cajita de los días dice los días que faltan; = el largo del período solo el día de pago;
  - sin «Por día» cuando el modelo da 0 o no hay lo básico (los casos de C5 se miden aparte en t66-c5).
Fijos: ₡41,292 en 30 días (₡1,376 y ₡1,300), ₡45,000 en 28, 30 y 31 días, ₡2,999/₡3,000 en 30, ₡3,099/₡3,100 en 31, salario ₡302,999.50 y
₡344,999.50 con lo básico ₡300,000 (M5), 9 × 10¹⁵ − 1, dólares, día de pago hoy y ayer con deudas en ₡0 y un pago (W1), 29 feb 2028, 31 dic y 1 ene.
Con la v7.65 falla: no hay cajita «Por día» (la línea «Por semana»).
"""
import asyncio, datetime, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v766 import (filas_mes, solo_este, estado, deuda, pago, poner, cajita, tocar_cajita_txt, texto_hoja, cerrar_hoja, a_pestana, tx, money, por_dia, periodo,  # noqa: E402
                   fecha, reloj_de, plano, esperar, js)

N = int(os.environ.get('N', '400'))
TIPS = {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}


def est_k1(sal, ess, budget=0, payday=30, cur='₡', fm=0, yearly=(), live=True, pays=(), lang='es', debts=None):
    if debts is None:   # v7.82.1 · revisor (30 oct): en dólares la deuda se escala (÷ 500); con K003 (6y.1) el mínimo de ₡15,000 tomado como $15,000 dejaba el caso «dolares» sin cajita
        k = 1 / 500 if cur == '$' else 1
        debts = [deuda('a', 'Tarjeta', 'card', (300000 if live else 0) * k, 15000 * k, 15, apr=30)]
    e = estado(debts, list(pays), salary=sal, essentials=ess, budget=budget, payday=payday, cur=cur, fund={'balance': 0, 'monthly': fm},
               yearly=list(yearly), lang=lang, name='Ana', nameAsked=True, tips=dict(TIPS), toured=True)
    return e


def fijos():
    F = []
    # (nombre, estado, hoy)
    F.append(('41292_30', est_k1(441292, 400000, 0, 24, debts=[]), '2026-10-05'))            # 24 set → 24 oct: 30 días
    F.append(('45000_28', est_k1(445000, 400000, 0, 1, debts=[]), '2027-02-10'))             # 1 feb → 1 mar 2027: 28
    F.append(('45000_30', est_k1(445000, 400000, 0, 1, debts=[]), '2026-11-10'))             # 1 nov → 1 dic: 30
    F.append(('45000_31', est_k1(445000, 400000, 0, 1, debts=[]), '2026-10-10'))             # 1 oct → 1 nov: 31
    F.append(('45000_m6', est_k1(445000, 400000, 0, 24, debts=[]), '2026-10-03'))            # M6: 24 set → 24 oct son 30; octubre tiene 31
    F.append(('2999_30', est_k1(402999, 400000, 0, 24, debts=[]), '2026-10-05'))
    F.append(('3000_30', est_k1(403000, 400000, 0, 24, debts=[]), '2026-10-05'))
    F.append(('3099_31', est_k1(403099, 400000, 0, 1, debts=[]), '2026-10-10'))
    F.append(('3100_31', est_k1(403100, 400000, 0, 1, debts=[]), '2026-10-10'))
    F.append(('m5_302999', est_k1(302999.5, 300000, 0, 24, debts=[]), '2026-10-05'))
    F.append(('m5_344999', est_k1(344999.5, 300000, 0, 24, debts=[]), '2026-10-05'))
    F.append(('enorme', est_k1(9e15, 1, 0, 24, debts=[]), '2026-10-05'))
    F.append(('dolares', est_k1(2000, 1000, 150, 24, cur='$', fm=38), '2026-10-05'))       # $812 en 30 días: $27
    F.append(('dolares_cent', est_k1(1812.49, 1000, 0, 24, cur='$', debts=[]), '2026-10-05'))
    pz = [pago('w1', 'a', '2026-10-10', 50000, 0)]
    F.append(('pago_hoy_w1', est_k1(950000, 400000, 100000, 15, live=False, pays=pz), '2026-10-15'))   # día de pago hoy: lo pagado vuelve a 0
    F.append(('pago_ayer_w1', est_k1(950000, 400000, 100000, 15, live=False, pays=pz), '2026-10-14'))  # el día antes: cuenta el pago del 10
    F.append(('feb29', est_k1(880000, 500000, 90000, 29), '2028-02-29'))
    F.append(('dic31', est_k1(880000, 500000, 90000, 31, yearly=[{'id': 'y', 'name': 'Marchamo', 'amount': 250000, 'month': 12}]), '2026-12-31'))
    F.append(('ene1', est_k1(880000, 500000, 90000, 31, fm=25000), '2027-01-01'))
    F.append(('ingles', est_k1(441292, 400000, 0, 24, debts=[], lang='en'), '2026-10-05'))
    F.append(('salario_cent', est_k1(452317.48, 300000.4, 60000, 30), '2026-10-05'))
    return F


def al_azar(n):
    rg = random.Random(766)
    out = []
    for i in range(n):
        P = rg.choice([1, 15, 24, 28, 29, 30, 31])
        base = rg.choice([datetime.date(2026, 10, 1), datetime.date(2026, 11, 1), datetime.date(2027, 2, 1), datetime.date(2028, 2, 1), datetime.date(2026, 12, 1)])
        last, nxt, _ = periodo(base.replace(day=28), P)
        k = rg.random()
        if k < .25:
            hoy = last
        elif k < .4:
            hoy = last - datetime.timedelta(days=1)
        elif k < .55:
            hoy = last + datetime.timedelta(days=1)
        elif k < .7:
            hoy = rg.choice([datetime.date(2027, 2, 28), datetime.date(2028, 2, 29), datetime.date(2026, 12, 31), datetime.date(2027, 1, 1)])
        else:
            hoy = last + datetime.timedelta(days=rg.randint(0, 27))
        cur = '$' if rg.random() < .15 else '₡'
        f = 1 / 500 if cur == '$' else 1
        cent = lambda x: round(x + rg.choice([0, 0, .5, rg.random()]), 2)
        sal = cent(rg.randint(150000, 2500000) * f)
        ess = 0 if rg.random() < .08 else cent(rg.randint(50000, 1500000) * f)
        live = rg.random() < .7
        budget = rg.randint(0, 400000) * f
        fm = 0 if rg.random() < .5 else rg.randint(1000, 120000) * f
        yearly = [{'id': f'y{j}', 'name': 'Gasto', 'amount': rg.randint(20000, 600000) * f, 'month': rg.randint(1, 12)} for j in range(rg.randint(0, 2))]
        pays = []
        if not live:
            for j in range(rg.randint(0, 3)):
                dd = hoy - datetime.timedelta(days=rg.randint(-3, 40))
                pays.append(pago(f'p{j}', 'a', dd.isoformat(), cent(rg.randint(5000, 200000) * f), 0))
        e = est_k1(sal, ess, budget, P, cur=cur, fm=fm, yearly=yearly, live=live, pays=pays, lang='en' if rg.random() < .2 else 'es')
        out.append((f'r{i:03d}', e, hoy.isoformat()))
    return out


async def leer(pg, lang):
    """Tu plata: la cajita «Por día», la de los días, el número de arriba y el total de «Tu mes»; la hoja de «Por día»; Hoy: «Hasta tu día de pago»."""
    o = {}
    await a_pestana(pg, 'savings')
    o['dia'] = await cajita(pg, tx(lang, 'day_eb'))
    o['dias'] = await cajita(pg, tx(lang, 'eb_until'))
    o['plata'] = plano(await pg.evaluate("()=>document.getElementById('view').innerText"))
    # v8 · spec 6v8.1 fila 35: la fila «Lo que te queda» de «Tu mes» (#mnTot) sale; el número queda solo arriba, en la franja (#moneyCard .big)
    o['arriba'] = await pg.evaluate("()=>{const b=document.querySelector('.cr-franja #moneyCard .big');return b?b.innerText:null}")
    o['hoja'] = None
    if o['dia'] and o['dia']['es_boton']:
        if await tocar_cajita_txt(pg, tx(lang, 'day_eb'), 600):
            o['hoja'] = plano(await texto_hoja(pg))
        await cerrar_hoja(pg)
    await a_pestana(pg, 'today')
    o['hoy'] = await cajita(pg, tx(lang, 'eb_until'))
    return o


def esperado(e, hoy, filas=None):
    free, d, div, a = por_dia(e, hoy, filas)
    last, nxt, _ = periodo(hoy, e['payday'])
    st = 100 if e['cur'] == '₡' else 1
    return {'free': free, 'dias': d, 'div': div, 'a': a, 'st': st, 'faltan': max(1, (nxt - hoy).days), 'hoy_es_pago': hoy == last,
            'con_cajita': e['essentials'] > 0 and a > 0}


def revisar(nombre, e, hoy, o, filas=None):
    """Devuelve la lista de lo que no calza (vacía si todo bien) y un resumen."""
    X = esperado(e, hoy, filas); L = e['lang']; cur = e['cur']; malos = []
    m = lambda n: money(n, cur)
    # invariantes del modelo (no de la app): si fallan, el modelo está mal
    if X['a'] > 0 and (X['a'] * X['dias'] > X['free'] or (cur == '₡' and X['a'] % 100) or X['free'] - X['a'] * X['dias'] > X['st'] * X['dias'] - 1):
        malos.append('modelo')
    dia = o['dia']
    if X['con_cajita']:
        if not dia:
            malos.append('sin cajita «Por día»')
        else:
            # v7.70, spec 6q.8 1 A: la cajita dice el monto sin «unos» (la hoja lo sigue diciendo)
            if not plano(dia['texto']).lower().startswith(f"{tx(L, 'day_eb')} {m(X['a'])} ".lower()) or tx(L, 'day_about', amount='').strip() in plano(dia['texto']):  # v8 (6v8.4): el rótulo va en mayúsculas
                malos.append(f"cajita dice {dia['texto']!r}, espera {tx(L, 'day_eb') + ' ' + m(X['a'])!r} sin «unos»")
            if tx(L, 'day_sub') not in plano(dia['texto']):
                malos.append('cajita sin day_sub')
            if not dia['es_boton']:
                malos.append('la cajita no abre')
            h = o['hoja'] or ''
            for fila in (f"{tx(L, 'mn_left_eb')} {m(X['free'])}", f"{tx(L, 'day_days', n=X['dias'])} {tx(L, 'day_per', amount=m(X['div']))}",
                         f"{tx(L, 'day_round')} {tx(L, 'day_per', amount=m(X['a']))}", tx(L, 'day_close')):   # v7.101 · spec 6ba.8 4: la hoja dice «Redondeado» y el número grande «{a} por día», sin «unos» (antes «Redondeado · unos {a}»)
                if fila not in h:
                    malos.append(f'hoja sin {fila!r}')
        # la regla de 6o.1 a, con lo que dice la pantalla
        if dia:
            import re
            mm = re.search(r'[\d,]+', plano(dia['texto']).split(tx(L, 'day_eb'))[-1])
            a_pant = int(mm.group(0).replace(',', '')) if mm else None
            if a_pant is not None and (a_pant * X['dias'] > X['free'] or (cur == '₡' and a_pant % 100) or X['free'] - a_pant * X['dias'] > X['st'] * X['dias'] - 1):
                malos.append(f'invariante con {a_pant}')
    elif dia:
        malos.append(f"hay cajita «Por día» y el modelo da {X['a']} (lo básico {e['essentials']}): {dia['texto']!r}")
    # = arriba, Tu mes y Hoy
    if e['essentials'] > 0:
        txt = o['plata']
        if o.get('arriba') is not None:   # v8, fila 35: el número de la franja, exacto (sin la fila de «Tu mes», que ya no está)
            if plano(o['arriba']).strip() != m(abs(X['free'])):
                malos.append(f"arriba dice {o['arriba']!r}, espera {m(abs(X['free']))}")
        elif txt.count(m(abs(X['free']))) < 2:
            malos.append(f"arriba y «Tu mes» no dicen {m(abs(X['free']))}")
        if X['free'] >= 0 and not (o['hoy'] and m(X['free']) in plano(o['hoy']['texto'])):
            malos.append(f"Hoy no dice {m(X['free'])}: {o['hoy'] and o['hoy']['texto']!r}")
    # la cajita de los días
    dd = o['dias']
    exp_d = ('1 día' if L == 'es' else '1 day') if X['faltan'] == 1 else (f"{X['faltan']} días" if L == 'es' else f"{X['faltan']} days")
    if not dd or exp_d not in plano(dd['texto']):
        malos.append(f"días: {dd and dd['texto']!r}, espera {exp_d!r}")
    if (X['faltan'] == X['dias']) != X['hoy_es_pago']:
        malos.append('los días que faltan = el período fuera del día de pago (modelo)')
    sem = 'por semana' if L == 'es' else 'per week'
    if sem in o['plata'].lower():
        malos.append('dice «por semana»')
    return malos, X


async def caso(nueva):
    R = {}
    esc = fijos() + al_azar(N)
    por_fecha = {}
    for nombre, e, hoy in esc:
        por_fecha.setdefault(hoy, []).append((nombre, e))
    fallas, vistos, con_caj, n_ok = {}, 0, 0, 0
    detalle = {}
    errores = []
    for hoy, L in sorted(por_fecha.items()):
        ctx, pg, errs = await nueva(390, 844, reloj=reloj_de(fecha(hoy)))
        for nombre, e in L:
            await poner(pg, e)
            fm_ = await filas_mes(pg)   # v7.82.1 · 6y.1: la parte de deudas sale de las filas del mes
            o = await leer(pg, e['lang'])
            malos, X = revisar(nombre, e, fecha(hoy), o, fm_)
            vistos += 1; con_caj += X['con_cajita']
            if malos:
                fallas[nombre] = malos[:4]
            else:
                n_ok += 1
            if not nombre.startswith('r'):
                detalle[nombre] = {'hoy': hoy, 'free': X['free'], 'dias': X['dias'], 'div': X['div'], 'a': X['a'], 'cajita': o['dia'] and o['dia']['texto'],
                                   'falla': malos[:3]}
        errores += errs; await ctx.close()
    R['info_escenarios'] = vistos; R['info_con_cajita'] = con_caj; R['info_bien'] = n_ok
    R['info_fijos'] = detalle
    R['info_fallas'] = dict(list(fallas.items())[:25]); R['info_n_fallas'] = len(fallas)
    R['ok_control_hay_de_los_dos'] = 0 < con_caj < vistos
    R['ok_todos_los_escenarios'] = not fallas
    for k in ('41292_30', '45000_28', '45000_30', '45000_31', '3000_30', '3100_31', 'm5_302999', 'm5_344999', 'dolares', 'pago_hoy_w1', '45000_m6', 'enorme'):
        R[f'ok_fijo_{k}'] = k in detalle and not detalle[k]['falla']
    # los números del borrador, dichos en el spec: ₡1,376 y ₡1,300; ₡1,600/₡1,500/₡1,400; ₡100; ₡1,500
    R['ok_borrador_numeros'] = (detalle.get('41292_30', {}).get('div'), detalle.get('41292_30', {}).get('a'), detalle.get('45000_28', {}).get('a'),
                                detalle.get('45000_30', {}).get('a'), detalle.get('45000_31', {}).get('a'), detalle.get('m5_302999', {}).get('a'),
                                detalle.get('m5_344999', {}).get('a')) == (1376, 1300, 1600, 1500, 1400, 100, 1500)
    R['errores'] = errores[:10]
    return R


if __name__ == '__main__':
    solo_este('t66-dia', caso)
