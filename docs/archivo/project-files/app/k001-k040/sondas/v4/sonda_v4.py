"""K001 v4: la v3 (PRO con grupos, quincenas desiguales, mismos días de pago y relojes) más deudas con interés (tarjeta 36 %, préstamo 18 %),
pago al mes con «lo de más», pagos ya anotados este mes (uno completo, uno a medias, un pago extra), una compra a cuotas con el mes a medias (6bs)
y gastos con fecha futura (no cuentan). Fuera del repo; no usa funciones de la app.

La parte de deudas (modelo, desde el spec; la cuenta del plan sale de pruebas/mathcheck.py, referencia independiente del motor):
  · F1 (6l): la base del mes de cada deuda = su saldo de hoy + el capital (total − interés − póliza) de los pagos normales (sin «extra») con fecha en
    el mes de calendario de hoy. El pago «extra» baja el saldo y no vuelve a la base (F3).
  · El plan del mes (`plan` de cada fila) = monthSplit(base): sim() de mathcheck, mes 1, y split() con c = cobro_mes1() y clears (6bh.3).
  · 6ak.1 y 6y.1: «Tus deudas» = Σ máx(plan, lo pagado este mes sin «extra») de las filas sin marca (no hay «Sí, era todo» ni deudas terminadas aquí).
  · 6ak.1 (C1, la quincena del PRO): dA = Σ de las filas que vencen el 15 o antes de máx(plan, lo pagado); dB = debt − dA (N6).
  · 6bs: la compra a cuotas a medias (₡15,000 de ₡40,000) no cambia su fila del mes: máx(₡40,000, ₡15,000) = ₡40,000 (6bs no toca «Tus deudas»).
El resto como la v3 (B4, B5–B7 con grupos y Sg total, nota E de 6ad.2, 6an.5, 6bl.1). Los gastos con fecha después de hoy no cuentan (B4: d <= hoy).
APPDIR = app; OUT = json; PAYDAYS, MESES filtran.
"""
import asyncio, calendar, datetime as dt, json, math, os, sys

W = '/tmp/claude-0/wbeta/pruebas'
sys.path.insert(0, W + '/v7113'); sys.path.insert(0, W + '/lista6l'); sys.path.insert(0, W + '/v780')
import k001_quincena as K  # noqa: E402
from _k import abrir, ir, esperar, async_playwright, CHROME, est_base, gasto, cifra  # noqa: E402
from _comun import deuda  # noqa: E402
from _v780 import grp_de, MAQUETA_A  # noqa: E402

# las funciones del motor de mathcheck.py (sin correr su main): todo lo de antes de sus casos al azar
_src = open(W + '/mathcheck.py', encoding='utf-8').read()
MC = {'__file__': W + '/mathcheck.py', '__name__': 'mathcheck_funciones'}
exec(compile(_src.split('random.seed(7); cases=[]')[0], 'mathcheck_funciones', 'exec'), MC)
sim, split, cobro_mes1, termina, est_interest, cents = MC['sim'], MC['split'], MC['cobro_mes1'], MC['termina'], MC['est_interest'], MC['cents']

OUT = os.environ.get('OUT', '/tmp/claude-0/k001k040/v4/grilla_v4.json')
INC, ESS, FUND, BUDGET = 1300000, 800000, 50000, 260000
SPLITS = [650000, 500000, 900000]
# id, nombre, tipo, saldo de la base del mes, tasa, mínimo, día; la compra a cuotas: 10 cuotas de ₡40,000
BASE = [('t', 'Tarjeta', 'card', 600000, 36, 30000, 25), ('p', 'Préstamo', 'loan', 2000000, 18, 90000, 10), ('c', 'Celular', 'cuotas', 400000, 0, 40000, 5)]


def clamp(y, m, P):
    return dt.date(y, m, min(P, calendar.monthrange(y, m)[1]))


def L_de(hoy, P):
    c = clamp(hoy.year, hoy.month, P)
    if c <= hoy:
        return c
    y, m = (hoy.year, hoy.month - 1) if hoy.month > 1 else (hoy.year - 1, 12)
    return clamp(y, m, P)


def gastos_de(hoy, L, var):
    d = lambda x: x.isoformat()
    gs = [(380000, d(L), 'casa'), (70000, d(L), 'otros'),
          (90000, d(L - dt.timedelta(days=2)), 'otros'), (200000, d(L - dt.timedelta(days=1)), 'comida'),
          (100000, d(hoy + dt.timedelta(days=3)), 'otros'), (50000, d(hoy + dt.timedelta(days=1)), 'comida')]   # los dos últimos, con fecha futura
    lejos = [(L + dt.timedelta(days=k)) for k in (3, 9, 13, 20)]
    extra = [(150000, 'comida'), (60000, 'pasajes'), (120000, 'otros'), (50000, 'gustos')]
    if var == 'x':
        extra = [(300000, 'comida'), (60000, 'pasajes'), (120000, 'otros'), (90000, 'familia')]
    for f, (a, k) in zip(lejos, extra):
        if f <= hoy:
            gs.append((a, d(f), k))
    if hoy.day >= 2 and dt.date(hoy.year, hoy.month, 1) >= L:
        gs.append((30000, d(dt.date(hoy.year, hoy.month, 1)), 'gustos'))
    return gs


def plan_del_mes():
    ds = [{'id': i, 'name': n, 'type': t, 'balance': b, 'apr': a, 'min': m, 'due': due, 'ins': 0} for i, n, t, b, a, m, due in BASE]
    ok, meses, inter, payoff, short, alloc, target = sim(ds, BUDGET, 'snowball')
    c = cobro_mes1(ds, BUDGET)
    return dict(zip([x['id'] for x in ds], split(alloc, c, termina(ds, payoff)))), alloc, ds[target]['id'] if target is not None else None


PLAN, ALLOC, META = plan_del_mes()


def pagos_de(hoy, var):
    """var 'p': en el mes de calendario de hoy y con fecha <= hoy: el préstamo, su parte entera; la tarjeta, la mitad de su parte; la compra a cuotas,
    ₡15,000 de ₡40,000 (6bs: mes a medias); y ₡25,000 «extra» a la tarjeta. El interés de cada pago normal: saldo de la base × tasa ÷ 1200 (6l U2 regla 1)."""
    if var != 'p':
        return []
    f = lambda dd: dt.date(hoy.year, hoy.month, max(1, min(hoy.day, dd))).isoformat()
    b = {x[0]: x for x in BASE}
    ps = [{'id': 'p1', 'debt': 'p', 'date': f(8), 'total': PLAN['p'], 'interest': est_interest(b['p'][3], b['p'][4], '₡'), 'ins': 0},
          {'id': 'p2', 'debt': 't', 'date': f(3), 'total': PLAN['t'] // 2, 'interest': est_interest(b['t'][3], b['t'][4], '₡'), 'ins': 0},
          {'id': 'p3', 'debt': 'c', 'date': f(4), 'total': 15000, 'interest': 0, 'ins': 0},
          {'id': 'p4', 'debt': 't', 'date': f(6), 'total': 25000, 'interest': 0, 'ins': 0, 'extra': True}]
    return ps


def saldos_hoy(ps):
    s = {x[0]: x[3] for x in BASE}
    for p in ps:
        s[p['debt']] = cents(s[p['debt']] - (p['total'] if p.get('extra') else max(0, p['total'] - p['interest'] - p['ins'])))
    return s


def modelo(hoy, P, a1, gastos, ps):
    L = L_de(hoy, P)
    d15 = dt.date(hoy.year, hoy.month, 15)

    def g(desde, hasta):
        en = [(a, k) for a, f, k in gastos if desde <= dt.date.fromisoformat(f) <= hasta]
        Sg = sum(a for a, k in en if k != 'otros'); O = sum(a for a, k in en if k == 'otros')
        return max(0, Sg - ESS) + O
    G = g(L, hoy)
    G1 = 0 if L > d15 else g(L, min(hoy, d15))
    G2 = G - G1
    pagado = {x[0]: 0 for x in BASE}
    for p in ps:
        if not p.get('extra') and p['date'][:7] == hoy.isoformat()[:7]:
            pagado[p['debt']] += p['total']
    fila = {i: max(PLAN[i], round(pagado[i])) for i in PLAN}
    debt = sum(fila.values())
    last = calendar.monthrange(hoy.year, hoy.month)[1]
    dA = min(debt, sum(fila[x[0]] for x in BASE if min(x[6], last) <= 15))
    free = INC - ESS - debt - FUND
    e1 = ESS // 2; e2 = ESS - e1
    q1 = a1 - e1 - dA; q2 = (INC - a1) - e2 - (debt - dA) - FUND
    c1, c2 = q1 - G1, q2 - G2
    caj = (c1 + min(0, c2)) if hoy.day <= 15 else free - G
    return {'L': L.isoformat(), 'G': G, 'G1': G1, 'G2': G2, 'filas': fila, 'debt': debt, 'dA': dA, 'free': free, 'queda': free - G, 'c1': c1, 'c2': c2, 'cajita': caj}


def estado(P, a1, gastos, ps):
    e = est_base(grp=grp_de(MAQUETA_A), on=True, gastos=[gasto(i + 1, f, a, k) for i, (a, f, k) in enumerate(gastos)], q={'on': True, 'a': a1},
                 payday=P, salary=INC, essentials=ESS)
    e['fund'] = {'balance': 0, 'monthly': FUND}
    s = saldos_hoy(ps)
    e['debts'] = [deuda(i, n, t, s[i], m, due, apr=a, **({'n': 10} if t == 'cuotas' else {})) for i, n, t, b, a, m, due in BASE]
    e['payments'] = ps
    e['budget'] = BUDGET
    e['lang'] = 'es'
    return e


HOJA = r"""()=>{const N=s=>(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
  const caja=k=>{const x=document.getElementById('pfQB'+k);if(!x)return null;return [...x.querySelectorAll('.runway')].map(r=>[N(r.children[0]&&r.children[0].textContent),N(r.children[1]&&r.children[1].textContent)])};
  const s=document.getElementById('sheet');return {c1:caja(1),c2:caja(2),texto:N(s&&s.innerText)}}"""
FRASES = "()=>({mn:t('mn_short'),pq:t('pf_q_short',{amount:'@@'}).split('@@')[0].trim(),pp:t('pp_move',{amount:'@@'}).split('@@')[0].trim()})"
TUMES = r"""()=>{const N=s=>(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();const v=document.getElementById('view');
  const c=v&&[...v.querySelectorAll('.card')].find(x=>/Tu mes/.test(x.innerText));return c?N(c.innerText).slice(0,400):null}"""


async def leer(b, e, hoy):
    for i in range(4):
        try:
            ctx, pg, errs = await abrir(b, 440, 956, e, 'light', 'es', reloj=hoy.isoformat() + 'T10:00:00-06:00'); break
        except Exception as ex:
            print('reintento', str(ex)[:60], flush=True)
    ctx.set_default_timeout(45000)
    F = await pg.evaluate(FRASES)
    hoyv = await pg.evaluate("()=>(document.getElementById('view')||document.body).innerText.replace(/\\s+/g,' ')")
    await ir(pg, 'savings')
    P = await pg.evaluate(K.PANTALLA_JS)
    T = await pg.evaluate(TUMES)
    await pg.evaluate("()=>shQuin()"); await esperar(pg, 700)
    H = await pg.evaluate(HOJA)
    await ctx.close()
    q = cifra(P['big']); q = -q if (q is not None and (P['mc'] or '').startswith(F['mn'])) else q
    na = {'hoy': F['mn'] in hoyv, 'tu_plata': F['mn'] in P['vista'], 'hoja': F['pq'] in (H['texto'] or '')}
    qc = lambda c: cifra(c[-1][1]) if c else None
    return {'queda': q, 'c1': qc(H['c1']), 'c2': qc(H['c2']), 'cajita': cifra(P['qn']['num']) if P['qn'] else None, 'cajita_sub': P['qn'] and P['qn']['sub'],
            'no_alcanza': na, 'pasa': F['pp'] in (H['texto'] or ''), 'tu_mes': T, 'filas1': H['c1'], 'filas2': H['c2'], 'errs': errs[:3]}


def relojes(y, m, P):
    last = calendar.monthrange(y, m)[1]
    base = dt.date(y, m, min(P, last))
    return sorted({base - dt.timedelta(days=1), base, base + dt.timedelta(days=1), dt.date(y, m, 15), dt.date(y, m, 16), dt.date(y, m, last)})


async def main():
    print('plan del mes (mathcheck):', PLAN, 'alloc', ALLOC, 'lo de más va a', META, flush=True)
    paydays = [int(x) for x in os.environ.get('PAYDAYS', '15,24,28,30,31').split(',')]
    solo_meses = os.environ.get('MESES')
    casos = []; k = 0
    for (y, m) in [(2026, 11), (2027, 2), (2028, 2)]:
        if solo_meses and f'{y}-{m:02d}' not in solo_meses.split(','):
            continue
        for P in paydays:
            if (y, m) == (2028, 2) and P < 28:
                continue
            for hoy in relojes(y, m, P):
                for j, a1 in enumerate(SPLITS):
                    casos.append((P, hoy, a1, 'p' if (k + j) % 3 != 0 else 'n', 'g' if (k + j) % 2 == 0 else 'x'))
                k += 1
    lim = int(os.environ.get('LIMITE', '0') or 0)
    if lim:
        casos = casos[:lim]
    R = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for P, hoy, a1, pv, var in casos:
            L = L_de(hoy, P)
            gs = gastos_de(hoy, L, var)
            ps = pagos_de(hoy, pv)
            M = modelo(hoy, P, a1, gs, ps)
            V = await leer(b, estado(P, a1, gs, ps), hoy)
            suma = None if V['c1'] is None or V['c2'] is None else V['c1'] + V['c2']
            r = {'P': P, 'hoy': hoy.isoformat(), 'a1': a1, 'pagos': pv, 'gastos_var': var, 'gastos': gs, 'pagos_anotados': ps, 'modelo': M,
                 'app': {x: V[x] for x in ('queda', 'c1', 'c2', 'cajita', 'cajita_sub', 'no_alcanza', 'pasa', 'tu_mes', 'errs')},
                 'suma_igual_queda': suma is not None and suma == V['queda'],
                 'queda_igual_modelo': V['queda'] == M['queda'],
                 'cajas_igual_modelo': (V['c1'], V['c2']) == (M['c1'], M['c2']),
                 'cajita_igual_modelo': V['cajita'] == M['cajita'],
                 'no_alcanza_falso': any(V['no_alcanza'].values()) and M['queda'] >= 0,
                 'no_alcanza_falta': (not V['no_alcanza']['tu_plata']) and M['queda'] < 0}
            if not (r['suma_igual_queda'] and r['queda_igual_modelo'] and r['cajas_igual_modelo'] and r['cajita_igual_modelo']) or r['no_alcanza_falso'] or r['no_alcanza_falta'] or V['errs']:
                r['filas1'], r['filas2'] = V['filas1'], V['filas2']
            R.append(r)
            print(json.dumps({x: r[x] for x in ('P', 'hoy', 'a1', 'pagos', 'gastos_var', 'suma_igual_queda', 'queda_igual_modelo', 'cajas_igual_modelo', 'cajita_igual_modelo', 'no_alcanza_falso')}),
                  '| app', V['c1'], V['c2'], V['queda'], V['cajita'], '| modelo', M['c1'], M['c2'], M['queda'], M['cajita'], M['debt'], M['dA'], flush=True)
        await b.close()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump({'plan_mathcheck': PLAN, 'alloc': ALLOC, 'meta': META, 'casos': R}, open(OUT, 'w'), ensure_ascii=False, indent=1)
    print('guardado', OUT, len(R))

asyncio.run(main())
