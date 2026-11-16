"""Sonda de Revisión (6an.4): la cajita de la quincena contra lo que dice la pantalla.
Solo lee la pantalla (texto dibujado): el número de arriba (#moneyCard), el total de «Tu mes» (#mnTot), la cajita (#pfQNow) y las dos cajas de la hoja
(#pfQB1, #pfQB2, con shQuin()). Reglas que se revisan, escritas desde 6ad.2 (decidido 1 nov 00:17:46Z) y 6an.4:
  I1  caja1 + caja2 = número de arriba con signo = total de «Tu mes» con signo
  I2  del 1 al 15: cajita = caja1; del 16: caja1 < 0 → cajita = arriba (= caja1 + caja2); caja1 >= 0 → cajita = caja2
  I3  «te falta» si cajita < 0; si no, «te queda»; nunca «−₡0» ni «−$0»
Y cuenta los casos en que la cajita y arriba tienen signo distinto, por tipo.
Uso: python3 sonda.py <carpeta app> [N al azar] [semilla]
"""
import asyncio, json, os, random, re, sys
sys.argv = [sys.argv[0]] + sys.argv[1:]
APPDIR = sys.argv[1]
N = int(sys.argv[2]) if len(sys.argv) > 2 else 200
SEED = int(sys.argv[3]) if len(sys.argv) > 3 else 7
PR = '/tmp/claude-0/w795/pruebas'
sys.path.insert(0, os.path.join(PR, 'v780'))
sys.path.insert(0, os.path.join(PR, 'lista6l'))
sys.argv = [sys.argv[0], APPDIR]
from _v780 import hacer_nueva, est_base, gasto, grp_de, aplicar, async_playwright  # noqa
from _comun import deuda, pago  # noqa

CHROME = '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
OUT = '/tmp/claude-0/v787s/rev6an4'

LEE = r"""()=>{const N=s=>(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
 const q=(s)=>{const e=document.querySelector(s);return e?N(e.textContent):null};
 const r={top_eb:q('#moneyCard .eyebrow'),top:q('#moneyCard .big'),tot_n:q('#mnTot .name'),tot:q('#mnTot .amt'),
   c_eb:q('#pfQNow .eyebrow'),c_num:q('#pfQNow .num'),c_sub:q('#pfQNow .sub'),n_caj:document.querySelectorAll('#pfQNow').length,
   short_eb:t('mn_short'),left_eb:t('mn_left_eb'),falta:t('pf_q_falta'),queda:t('pf_q_queda'),day:localISO(),
   ln:(()=>{try{return leftNow()}catch(e){return 'err'}})(),Q:(()=>{try{const Q=proQuin();return Q&&{h:Q.h,q1:Q.q1,q2:Q.q2,q1p:Q.q1p,q2p:Q.q2p,G1:Q.G1,G2:Q.G2,Gh:Q.Gh,move:Q.move}}catch(e){return 'err:'+e}})()};
 const txt=N((document.getElementById('view')||document.body).innerText);r.menos0=/[−-]\s?[₡$]0(?![\d,])/.test(txt);
 try{shQuin()}catch(e){}
 const caja=k=>{const x=document.getElementById('pfQB'+k);if(!x)return null;const f=[...x.querySelectorAll('.runway')];const l=f[f.length-1];return l?N(l.children[1].textContent):null};
 r.b1=caja(1);r.b2=caja(2);const sb=document.getElementById('sheetBody')||document.getElementById('sheet');r.hoja=sb?N(sb.innerText):'';
 r.menos0_hoja=/[−-]\s?[₡$]0(?![\d,])/.test(r.hoja);
 try{closeSheet(true)}catch(e){}
 return r}"""


def num(s):
    if s is None:
        return None
    m = re.search(r'(\d[\d,]*)', s)
    if not m:
        return None
    v = int(m.group(1).replace(',', ''))
    return -v if s.strip().startswith(('−', '-')) else v


def iso(y, m, d):
    return f'{y:04d}-{m:02d}-{d:02d}'


def dias_mes(y, m):
    import calendar
    return calendar.monthrange(y, m)[1]


def azar(rng, i):
    y, m = rng.choice([(2026, 10), (2026, 11), (2027, 2), (2026, 12)])
    dm = dias_mes(y, m)
    d = rng.choice([1, 2, 10, 14, 15, 15, 16, 16, 17, 20, 25, min(28, dm), dm])
    hoy = iso(y, m, d)
    dolares = rng.random() < 0.2
    k = 0.002 if dolares else 1
    R = lambda a, b: max(1, int(round(rng.randint(a, b) * k)))
    sal = R(500000, 1600000)
    ess = R(150000, 900000)
    payday = rng.choice([1, 15, 24, 30, 31, 5, 20, 16])
    debts, pays = [], []
    for j in range(rng.choice([0, 0, 1, 2, 3])):
        due = rng.choice([1, 5, 15, 16, 20, 28, 31, rng.randint(1, 31)])
        mn = R(10000, 90000)
        dd = deuda(f'd{j}', f'Deuda {j}', rng.choice(['tarjeta', 'prestamo', 'cuotas']), R(80000, 2000000), mn, due)
        if dd['type'] == 'cuotas':
            dd['apr'] = 0
        debts.append(dd)
        if rng.random() < 0.5:
            pd_ = min(d, rng.randint(1, d))
            t = rng.choice([mn, R(5000, 150000), mn * 2])
            p = pago(f'p{j}', f'd{j}', iso(y, m, pd_), t)
            if rng.random() < 0.3:
                p['all'] = 1
            pays.append(p)
    budget = sum(x['min'] for x in debts) + (R(0, 100000) if debts else 0)
    fund = rng.choice([0, R(20000, 150000)])
    gs = []
    for j in range(rng.choice([0, 1, 2, 3, 5])):
        gd = rng.choice([1, 10, 15, 16, d, rng.randint(1, d)])
        gd = min(gd, d)
        gm, gmm = (y, m)
        if rng.random() < 0.2:      # del mes anterior (puede caer en el período con día de pago a mitad de mes)
            gm, gmm = (y, m - 1) if m > 1 else (y - 1, 12)
            gd = rng.randint(1, dias_mes(gm, gmm))
        gs.append(gasto(j + 1, iso(gm, gmm, gd), R(5000, 450000), rng.choice(['otros', 'casa', 'comida', 'gustos', 'pasajes', 'familia'])))
    on = rng.random() < 0.5
    qa = max(1, int(sal * rng.uniform(0.15, 0.85)))
    grp = None
    if rng.random() < 0.6:
        a = [int(ess * f) for f in (0.4, 0.25, 0.15, 0.1)]
        a.append(ess - sum(a))
        if rng.random() < 0.2:
            a[0] += 1     # grupos que no suman lo básico (no válidos)
        grp = grp_de(dict(zip(['casa', 'comida', 'pasajes', 'familia', 'gustos'], a)))
    e = est_base(grp=grp, gastos=gs, on=on, q={'on': True, 'a': qa})
    e.update(salary=sal, essentials=ess, payday=payday, debts=debts, payments=pays, budget=budget, fund={'balance': 0, 'monthly': fund})
    if debts:
        e['method'] = rng.choice(['snowball', 'avalanche'])
    if rng.random() < 0.3:
        e['yearly'] = [{'id': 'y1', 'name': 'Marchamo', 'amount': R(50000, 300000) + rng.choice([0, 1, 7]), 'month': 12}]
    if dolares:
        e['cur'] = '$'
    e['lang'] = rng.choice(['es', 'es', 'en'])
    return f'azar{i}', hoy, e


def revisa(nombre, hoy, r):
    top = num(r['top'])
    if r['top_eb'] == r['short_eb']:
        top = -top if top is not None else None
    tot = num(r['tot'])
    if r['tot_n'] == r['short_eb'] and tot is not None:
        tot = -tot
    c, b1, b2 = num(r['c_num']), num(r['b1']), num(r['b2'])
    h = 1 if int(hoy[8:10]) <= 15 else 2
    out = {'caso': nombre, 'hoy': hoy, 'h': h, 'top': top, 'tot': tot, 'b1': b1, 'b2': b2, 'cajita': c, 'sub': r['c_sub'], 'ln': r['ln'], 'Q': r['Q']}
    mal = []
    if r['n_caj'] != 1:
        mal.append(f"cajitas={r['n_caj']}")
        out['mal'] = mal
        return out
    if None in (top, tot, b1, b2, c):
        mal.append('falta un número')
    else:
        if b1 + b2 != top:
            mal.append(f'I1 caja1+caja2={b1 + b2} y arriba {top}')
        if tot != top:
            mal.append(f'I1 total de Tu mes {tot} y arriba {top}')
        esp = b1 if h == 1 else (top if b1 < 0 else b2)
        if c != esp:
            mal.append(f'I2 cajita {c} y la regla {esp}')
        if r['c_sub'] != (r['falta'] if c < 0 else r['queda']):
            mal.append(f"I3 «{r['c_sub']}» con {c}")
        # signo distinto entre la cajita y arriba
        if (c < 0) != (top < 0):
            out['signo_distinto'] = ('1-15' if h == 1 else '16+') + (' cajita<0, arriba>=0' if c < 0 else ' cajita>=0, arriba<0')
    if r['menos0'] or r['menos0_hoja']:
        mal.append('−₡0 en pantalla')
    if r['c_num'] and re.match(r'^[−-][₡$]0$', r['c_num']):
        mal.append('cajita −0')
    out['mal'] = mal
    return out


NOMBRADOS = []


def nombrados():
    L = []
    # 1 · el 20, la primera con lo que sobró y la segunda corta (sin deudas): arriba «Lo que te queda» y la cajita «te falta»
    e = est_base(gastos=[gasto(1, '2026-11-18', 300000, 'otros')], on=False, q={'on': True, 'a': 700000}); e['payday'] = 30
    L.append(('sobra_primera_corta_segunda_d20', '2026-11-20', e))
    # 2 · el 10, la primera bien y la segunda corta por una deuda que vence el 20 (el caso del revisor 2 al revés)
    e = est_base(gastos=[gasto(1, '2026-11-05', 50000, 'otros')], on=False, q={'on': True, 'a': 600000}, debts=[deuda('d1', 'Préstamo', 'prestamo', 3000000, 350000, 20)], budget=350000)
    e['payday'] = 30
    L.append(('d10_segunda_corta_por_deuda', '2026-11-10', e))
    # 3 · el caso de la tarjeta (revisor 2): 20 nov, salario 1,000,000 (500,000 la primera), básico 400,000, préstamos 10,000 el 5 y 20,000 el 20, 600,000 en Otros el 10
    e = est_base(gastos=[gasto(1, '2026-11-10', 600000, 'otros')], on=False, q={'on': True, 'a': 500000}, salary=1000000, essentials=400000,
                 debts=[deuda('d1', 'A', 'prestamo', 500000, 10000, 5), deuda('d2', 'B', 'prestamo', 500000, 20000, 20)], budget=30000, fund={'balance': 0, 'monthly': 0}, payday=30)
    L.append(('tarjeta_revisor2_d20', '2026-11-20', e))
    # 4 · lo mismo con el PRO prendido y grupos válidos, y 100,000 de más en Casa el 12
    g = grp_de({'casa': 200000, 'comida': 100000, 'pasajes': 50000, 'familia': 25000, 'gustos': 25000})
    e = est_base(grp=g, gastos=[gasto(1, '2026-11-10', 600000, 'otros'), gasto(2, '2026-11-12', 500000, 'casa')], on=True, q={'on': True, 'a': 500000}, salary=1000000, essentials=400000,
                 debts=[deuda('d1', 'A', 'prestamo', 500000, 10000, 5), deuda('d2', 'B', 'prestamo', 500000, 20000, 20)], budget=30000, fund={'balance': 0, 'monthly': 0}, payday=30)
    L.append(('tarjeta_pro_grupos_d20', '2026-11-20', e))
    e2 = json.loads(json.dumps(e)); e2['pro']['on'] = False
    L.append(('tarjeta_pro_apagado_d20', '2026-11-20', e2))
    # 5 · día de pago 24: lo del 26 del mes pasado cae en la primera
    e = est_base(gastos=[gasto(1, '2026-10-26', 350000, 'otros')], on=False, q={'on': True, 'a': 500000}); e['payday'] = 24
    L.append(('pago24_gasto_mes_pasado_d20', '2026-11-20', e))
    # 6 · una deuda pagada de más en la primera (6ak.1) y «Sí, era todo» con menos
    e = est_base(gastos=[], on=False, q={'on': True, 'a': 450000}, debts=[deuda('d1', 'A', 'tarjeta', 400000, 30000, 5), deuda('d2', 'B', 'prestamo', 800000, 40000, 10)], budget=70000,
                 payments=[pago('p1', 'd1', '2026-11-05', 120000), dict(pago('p2', 'd2', '2026-11-10', 15000), all=1)], payday=30)
    L.append(('pagado_de_mas_y_era_todo_d20', '2026-11-20', e))
    # 7 · gastos el 15 y el 16, hoy 16
    e = est_base(gastos=[gasto(1, '2026-11-15', 200000, 'otros'), gasto(2, '2026-11-16', 30000, 'otros')], on=False, q={'on': True, 'a': 500000}); e['payday'] = 30
    L.append(('gasto15y16_d16', '2026-11-16', e))
    # 8 · febrero, día de pago 30 (pasa a 28), hoy 28
    e = est_base(gastos=[gasto(1, '2027-02-10', 300000, 'otros'), gasto(2, '2027-02-28', 10000, 'otros')], on=False, q={'on': True, 'a': 450000}); e['payday'] = 30
    L.append(('feb28_pago30', '2027-02-28', e))
    # 9 · en dólares
    e = est_base(gastos=[gasto(1, '2026-11-08', 900, 'otros')], on=False, q={'on': True, 'a': 1100}, salary=2300, essentials=1600, fund={'balance': 0, 'monthly': 200}, payday=30, cur='$')
    L.append(('dolares_d20', '2026-11-20', e))
    # 10 · suma exacta 0 con la primera corta (sin «−₡0»)
    e = est_base(gastos=[gasto(1, '2026-11-08', 250000, 'otros')], on=False, q={'on': True, 'a': 500000}); e['payday'] = 30
    L.append(('cero_exacto_d20', '2026-11-20', e))
    # 11 · día de pago el 20 (después del 15): G1 = 0 aunque haya gastos el 10 (antes del período)
    e = est_base(gastos=[gasto(1, '2026-11-10', 300000, 'otros'), gasto(2, '2026-11-22', 100000, 'otros')], on=False, q={'on': True, 'a': 300000}); e['payday'] = 20
    L.append(('pago20_d25', '2026-11-25', e))
    return L


async def main():
    rng = random.Random(SEED)
    casos = nombrados() + [azar(rng, i) for i in range(N)]
    res = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        nueva = hacer_nueva(b)
        ctx = pg = None
        errs = []
        for i, (nombre, hoy, e) in enumerate(casos):
            reloj = hoy + 'T10:00:00-06:00'
            fresh = (i % 25 == 0) or not nombre.startswith('azar')
            if fresh:
                if ctx:
                    await ctx.close()
                ctx, pg, errs = await nueva(W=390, H=844, est=e, tema='light', reloj=reloj, lang=e.get('lang', 'es'))
                await pg.click('.tabs [data-tab=savings]'); await pg.wait_for_timeout(400)
            else:
                await aplicar(pg, e, reloj=reloj, tab='savings', espera=150)
                await pg.wait_for_timeout(150)
            r = await pg.evaluate(LEE)
            o = revisa(nombre, hoy, r)
            if errs:
                o['errores'] = errs[:3]; errs.clear()
            if not nombre.startswith('azar'):
                await pg.screenshot(path=f'{OUT}/shot_{nombre}.png', full_page=True)
                o['textos'] = {k: r[k] for k in ('top_eb', 'top', 'tot_n', 'tot', 'c_eb', 'c_num', 'c_sub')}
                o['hoja'] = r['hoja'][:400]
            res.append(o)
        await ctx.close(); await b.close()
    malos = [o for o in res if o.get('mal') or o.get('errores')]
    sig = {}
    for o in res:
        if o.get('signo_distinto'):
            sig[o['signo_distinto']] = sig.get(o['signo_distinto'], 0) + 1
    for o in res:
        if not o['caso'].startswith('azar'):
            print(json.dumps(o, ensure_ascii=False))
    print(json.dumps({'app': APPDIR, 'casos': len(res), 'con_cajita': sum(1 for o in res if o.get('cajita') is not None), 'malos': len(malos),
                      'signo_distinto': sig, 'h2_primera_corta': sum(1 for o in res if o['h'] == 2 and (o.get('b1') or 0) < 0),
                      'h2_primera_sobra': sum(1 for o in res if o['h'] == 2 and (o.get('b1') or 0) > 0)}, ensure_ascii=False))
    for o in malos[:30]:
        print('MAL', json.dumps(o, ensure_ascii=False)[:900])
    json.dump(res, open(f'{OUT}/sonda-{os.path.basename(os.path.dirname(os.path.abspath(APPDIR)))}-{SEED}.json', 'w'), ensure_ascii=False, indent=0)


asyncio.run(main())
