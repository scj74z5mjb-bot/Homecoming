"""K001 v3: la cuadrícula cerca del día de pago con el PRO prendido y grupos, deudas vivas (una vence en la primera quincena y otra en la segunda;
un juego con una compra a cuotas), quincenas desiguales y gastos en varios grupos y en «Otros», cerca y lejos del día de pago. Fuera del repo.

Modelo escrito desde el spec (no desde funciones de la app):
  · Período (B4; «paydays»: un día que el mes no tiene pasa al último del mes): L = último día de pago <= hoy.
  · 6ad.2 / B5–B7 con grupos válidos (B0: Σ a = ess): M = Σ a_i = ess; Sg = Σ de los 5 grupos y O = «Otros», con gastos L <= d <= hoy;
    G = máx(0, Sg − M) + O (el Sg TOTAL: invariante de 6ad.2, un grupo pasado no cuenta aparte).
  · 6y.1: la parte de deudas = Σ `plan` de las filas de «Pagos de este mes» (mes de calendario de hoy). Supuesto para que la cuenta sea escribible
    sin el motor: sin pagos anotados, sin interés (apr 0) y pago al mes = Σ mínimos, así que el `plan` de cada fila es su mínimo (N6, K5: «en una
    fila sin pagar es amount + part», con part = 0 porque no hay «de más»).
  · N6: dA = mín(debt, Σ plan de las filas que vencen el 15 o antes); dB = debt − dA; e1 = ⌊ess/2⌋, e2 = ess − e1; ahorro entero en la segunda;
    q1 = a1 − e1 − dA; q2 = (inc − a1) − e2 − dB − fund. free = inc − ess − debt − fund.
  · Nota E de 6ad.2: G1 = máx(0, Sg1 − M) + O1 con gastos de L a mín(hoy, día 15 de este mes); si L > día 15 de este mes, G1 = 0; G2 = G − G1.
    Cajas de la hoja: q1' = q1 − G1, q2' = q2 − G2. «Lo que te queda» = free − G.
  · Cajita: del 1 al 15, q1' + mín(0, q2') (6an.5); del 16, «Lo que te queda» (6bl.1).
  · «No alcanza» falso: «No alcanza por» (Hoy o Tu plata) o «Esta quincena no alcanza por» (hoja) con free − G >= 0.
APPDIR = app; OUT = json; PAYDAYS, MESES filtran.
"""
import asyncio, calendar, datetime as dt, json, os, sys

W = '/tmp/claude-0/wbeta/pruebas'
sys.path.insert(0, W + '/v7113'); sys.path.insert(0, W + '/lista6l'); sys.path.insert(0, W + '/v780')
import k001_quincena as K  # noqa: E402  (PANTALLA_JS para leer)
from _k import abrir, ir, esperar, async_playwright, CHROME, est_base, gasto, cifra  # noqa: E402
from _comun import deuda  # noqa: E402
from _v780 import grp_de, MAQUETA_A  # noqa: E402

OUT = os.environ.get('OUT', '/tmp/claude-0/k001k040/v3/grilla_v3.json')
INC, ESS, FUND = 1300000, 800000, 50000          # lo básico = la maqueta (casa 300k, comida 250k, pasajes 100k, familia 60k, gustitos 90k)
SPLITS = [650000, 500000, 900000]                 # lo que entra del 1 al 15: 650/650, 500/800, 900/400
DEUDAS = {
    'D1': [('p', 'Préstamo', 'loan', 3000000, 150000, 10), ('t', 'Tarjeta', 'card', 900000, 50000, 25)],
    'D2': [('p', 'Préstamo', 'loan', 3000000, 150000, 10), ('t', 'Tarjeta', 'card', 900000, 50000, 25), ('c', 'Celular', 'cuotas', 400000, 40000, 5)],
}


def clamp(y, m, P):
    return dt.date(y, m, min(P, calendar.monthrange(y, m)[1]))


def L_de(hoy, P):
    c = clamp(hoy.year, hoy.month, P)
    if c <= hoy:
        return c
    y, m = (hoy.year, hoy.month - 1) if hoy.month > 1 else (hoy.year - 1, 12)
    return clamp(y, m, P)


def gastos_de(hoy, L, var):
    """Gastos en varios grupos y en «Otros». Solo fechas <= hoy; dos antes de L (no cuentan). 'g' = moderado; 'x' = los grupos se pasan de M."""
    d = lambda x: x.isoformat()
    gs = [(380000, d(L), 'casa'),                                   # el gasto grande, el día de pago
          (70000, d(L), 'otros'),
          (90000, d(L - dt.timedelta(days=2)), 'otros'),          # del período anterior: no cuenta
          (200000, d(L - dt.timedelta(days=1)), 'comida')]        # del período anterior: no cuenta
    lejos = [(L + dt.timedelta(days=k)) for k in (3, 9, 13, 20)]
    extra = [(150000, 'comida'), (60000, 'pasajes'), (120000, 'otros'), (50000, 'gustos')]
    if var == 'x':
        extra = [(300000, 'comida'), (60000, 'pasajes'), (120000, 'otros'), (90000, 'familia')]
    for f, (a, k) in zip(lejos, extra):
        if f <= hoy:
            gs.append((a, d(f), k))
    if hoy.day >= 2 and dt.date(hoy.year, hoy.month, 1) >= L:       # uno el 1 del mes de hoy, si está en el período
        gs.append((30000, d(dt.date(hoy.year, hoy.month, 1)), 'gustos'))
    return gs


def modelo(hoy, P, a1, gastos, debts):
    L = L_de(hoy, P)
    d15 = dt.date(hoy.year, hoy.month, 15)

    def g(desde, hasta):
        en = [(a, k) for a, f, k in gastos if desde <= dt.date.fromisoformat(f) <= hasta]
        Sg = sum(a for a, k in en if k != 'otros'); O = sum(a for a, k in en if k == 'otros')
        return max(0, Sg - ESS) + O
    G = g(L, hoy)
    G1 = 0 if L > d15 else g(L, min(hoy, d15))
    G2 = G - G1
    debt = sum(x[4] for x in debts)
    dA = min(debt, sum(x[4] for x in debts if min(x[5], calendar.monthrange(hoy.year, hoy.month)[1]) <= 15))
    free = INC - ESS - debt - FUND
    e1 = ESS // 2; e2 = ESS - e1
    q1 = a1 - e1 - dA; q2 = (INC - a1) - e2 - (debt - dA) - FUND
    c1, c2 = q1 - G1, q2 - G2
    caj = (c1 + min(0, c2)) if hoy.day <= 15 else free - G
    return {'L': L.isoformat(), 'G': G, 'G1': G1, 'G2': G2, 'debt': debt, 'dA': dA, 'free': free, 'queda': free - G, 'q1': q1, 'q2': q2, 'c1': c1, 'c2': c2, 'cajita': caj}


def estado(P, a1, gastos, dset):
    e = est_base(grp=grp_de(MAQUETA_A), on=True, gastos=[gasto(i + 1, f, a, k) for i, (a, f, k) in enumerate(gastos)], q={'on': True, 'a': a1},
                 payday=P, salary=INC, essentials=ESS)
    e['fund'] = {'balance': 0, 'monthly': FUND}
    ds = DEUDAS[dset]
    e['debts'] = [deuda(i, n, t, b, m, due, apr=0, **({'n': 10} if t == 'cuotas' else {})) for i, n, t, b, m, due in ds]
    e['budget'] = sum(x[4] for x in ds)
    e['lang'] = 'es'
    return e


HOJA = r"""()=>{const N=s=>(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
  const caja=k=>{const x=document.getElementById('pfQB'+k);if(!x)return null;return [...x.querySelectorAll('.runway')].map(r=>[N(r.children[0]&&r.children[0].textContent),N(r.children[1]&&r.children[1].textContent)])};
  const s=document.getElementById('sheet');return {c1:caja(1),c2:caja(2),texto:N(s&&s.innerText)}}"""
FRASES = "()=>({mn:t('mn_short'),pq:t('pf_q_short',{amount:'@@'}).split('@@')[0].trim(),pp:t('pp_move',{amount:'@@'}).split('@@')[0].trim()})"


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
    await pg.evaluate("()=>shQuin()"); await esperar(pg, 700)
    H = await pg.evaluate(HOJA)
    await ctx.close()
    q = cifra(P['big']); q = -q if (q is not None and (P['mc'] or '').startswith(F['mn'])) else q
    na = {'hoy': F['mn'] in hoyv, 'tu_plata': F['mn'] in P['vista'], 'hoja': F['pq'] in (H['texto'] or '')}
    qc = lambda c: cifra(c[-1][1]) if c else None
    return {'queda': q, 'c1': qc(H['c1']), 'c2': qc(H['c2']), 'cajita': cifra(P['qn']['num']) if P['qn'] else None, 'cajita_sub': P['qn'] and P['qn']['sub'],
            'no_alcanza': na, 'pasa': F['pp'] in (H['texto'] or ''), 'filas1': H['c1'], 'filas2': H['c2'], 'errs': errs[:3]}


def relojes(y, m, P):
    last = calendar.monthrange(y, m)[1]
    base = dt.date(y, m, min(P, last))
    return sorted({base - dt.timedelta(days=1), base, base + dt.timedelta(days=1), dt.date(y, m, 15), dt.date(y, m, 16), dt.date(y, m, last)})


async def main():
    paydays = [int(x) for x in os.environ.get('PAYDAYS', '15,24,28,30,31').split(',')]
    meses = [(2026, 11), (2027, 2), (2028, 2)]
    solo_meses = os.environ.get('MESES')
    casos = []
    k = 0
    for (y, m) in meses:
        if solo_meses and f'{y}-{m:02d}' not in solo_meses.split(','):
            continue
        for P in paydays:
            if (y, m) == (2028, 2) and P < 28:
                continue
            for hoy in relojes(y, m, P):
                for j, a1 in enumerate(SPLITS):          # las tres quincenas en cada reloj; deudas y gastos rotan
                    dset = 'D1' if (k + j) % 2 == 0 else 'D2'
                    var = 'g' if (k + j) % 3 != 2 else 'x'
                    casos.append((P, hoy, a1, dset, var))
                k += 1
    R = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for P, hoy, a1, dset, var in casos:
            L = L_de(hoy, P)
            gs = gastos_de(hoy, L, var)
            debts = DEUDAS[dset]
            M = modelo(hoy, P, a1, gs, debts)
            V = await leer(b, estado(P, a1, gs, dset), hoy)
            suma = None if V['c1'] is None or V['c2'] is None else V['c1'] + V['c2']
            r = {'P': P, 'hoy': hoy.isoformat(), 'a1': a1, 'deudas': dset, 'gastos_var': var, 'gastos': gs, 'modelo': M,
                 'app': {x: V[x] for x in ('queda', 'c1', 'c2', 'cajita', 'cajita_sub', 'no_alcanza', 'pasa', 'errs')},
                 'suma_igual_queda': suma is not None and suma == V['queda'],
                 'queda_igual_modelo': V['queda'] == M['queda'],
                 'cajas_igual_modelo': (V['c1'], V['c2']) == (M['c1'], M['c2']),
                 'cajita_igual_modelo': V['cajita'] == M['cajita'],
                 'no_alcanza_falso': any(V['no_alcanza'].values()) and M['queda'] >= 0,
                 'no_alcanza_falta': (not V['no_alcanza']['tu_plata']) and M['queda'] < 0}
            if not (r['suma_igual_queda'] and r['queda_igual_modelo'] and r['cajas_igual_modelo'] and r['cajita_igual_modelo']) or r['no_alcanza_falso'] or r['no_alcanza_falta'] or V['errs']:
                r['filas1'], r['filas2'] = V['filas1'], V['filas2']
            R.append(r)
            print(json.dumps({x: r[x] for x in ('P', 'hoy', 'a1', 'deudas', 'gastos_var', 'suma_igual_queda', 'queda_igual_modelo', 'cajas_igual_modelo', 'cajita_igual_modelo', 'no_alcanza_falso')}),
                  '| app', V['c1'], V['c2'], V['queda'], V['cajita'], '| modelo', M['c1'], M['c2'], M['queda'], M['cajita'], flush=True)
        await b.close()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(R, open(OUT, 'w'), ensure_ascii=False, indent=1)
    print('guardado', OUT, len(R))

asyncio.run(main())
