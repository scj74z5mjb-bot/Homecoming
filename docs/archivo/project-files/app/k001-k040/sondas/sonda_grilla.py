"""Sonda K001 / K040 sobre la v7.114 (beta-prueba b7c29897). Fuera del repo. No toca la app.

Modelo escrito aparte desde el spec (no desde funciones de la app):
  · Período (B4, 6o «paydays»): L = el último día de pago <= hoy; un día que el mes no tiene pasa al último día del mes.
  · 6ad.2: M = ess (PRO apagado). G = máx(0, Sg − M) + O con los gastos L <= d <= hoy. free = inc − ess − debt − fund.
  · 6ad.2 nota E: G1 = máx(0, Sg1 − M) + O1 con gastos de L a mín(hoy, día 15 de este mes); si L > día 15 de este mes, G1 = 0. G2 = G − G1.
  · N6: e1 = ⌊ess/2⌋, e2 = ess − e1; ahorro entero en la segunda. q1 = a1 − e1 − dA; q2 = (inc − a1) − e2 − dB − fund.
  · Cajas de la hoja: q1' = q1 − G1, q2' = q2 − G2. 6ad.2 (decidido 1 nov): q1' + q2' = free − G = «Lo que te queda».
  · Cajita: del 1 al 15 q1' + mín(0, q2') (6an.5); del 16, «Lo que te queda» (6bl.1).
  · «No alcanza» arriba solo si free − G < 0 (B7). Falso = sale con free − G >= 0.
K040 (sin deudas con saldo): R6 a / 6y.1: lo pagado (sin «extra») desde L cuenta en la parte de deudas hasta el siguiente día de pago.
"""
import asyncio, calendar, datetime as dt, json, os, sys

sys.path.insert(0, '/tmp/claude-0/wbeta/pruebas/v7113')
sys.path.insert(0, '/tmp/claude-0/wbeta/pruebas/lista6l')
import k001_quincena as K  # noqa: E402  (solo para armar el estado y leer: estado_k, PANTALLA_JS)
from _k import abrir, ir, esperar, async_playwright, CHROME, cifra  # noqa: E402
from _comun import deuda, pago  # noqa: E402

OUT = os.environ.get('OUT', '/tmp/claude-0/k001k040/grilla.json')


def clamp(y, m, P):
    return dt.date(y, m, min(P, calendar.monthrange(y, m)[1]))


def L_de(hoy, P):
    c = clamp(hoy.year, hoy.month, P)
    if c <= hoy:
        return c
    y, m = (hoy.year, hoy.month - 1) if hoy.month > 1 else (hoy.year - 1, 12)
    return clamp(y, m, P)


def N_de(hoy, P):
    c = clamp(hoy.year, hoy.month, P)
    if c > hoy:
        return c
    y, m = (hoy.year, hoy.month + 1) if hoy.month < 12 else (hoy.year + 1, 1)
    return clamp(y, m, P)


def modelo(hoy, P, inc, ess, fund, a1, gastos, debt=0, dA=0):
    L = L_de(hoy, P)
    d15 = dt.date(hoy.year, hoy.month, 15)

    def g(desde, hasta):
        en = [(a, k) for a, d, k in gastos if desde <= dt.date.fromisoformat(d) <= hasta]
        Sg = sum(a for a, k in en if k != 'otros'); O = sum(a for a, k in en if k == 'otros')
        return max(0, Sg - ess) + O
    G = g(L, hoy)
    G1 = 0 if L > d15 else g(L, min(hoy, d15))
    G2 = G - G1
    free = inc - ess - debt - fund
    e1 = ess // 2; e2 = ess - e1
    q1 = a1 - e1 - dA; q2 = (inc - a1) - e2 - (debt - dA) - fund
    c1, c2 = q1 - G1, q2 - G2
    cajita = (c1 + min(0, c2)) if hoy.day <= 15 else free - G
    return {'L': L.isoformat(), 'N': N_de(hoy, P).isoformat(), 'G': G, 'G1': G1, 'G2': G2, 'queda': free - G, 'c1': c1, 'c2': c2, 'cajita': cajita}


HOJA = r"""()=>{const N=s=>(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
  const caja=k=>{const x=document.getElementById('pfQB'+k);if(!x)return null;return [...x.querySelectorAll('.runway')].map(r=>[N(r.children[0]&&r.children[0].textContent),N(r.children[1]&&r.children[1].textContent)])};
  const s=document.getElementById('sheet');return {c1:caja(1),c2:caja(2),texto:N(s&&s.innerText)}}"""
TUMES = r"""()=>{const N=s=>(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();const v=document.getElementById('view');
  const f=v&&v.querySelector('[data-action=pays]');const fr=document.getElementById('mnFree');
  return {fila:f?N(f.innerText):null,libre:fr?N(fr.innerText):null}}"""
FRASES = "()=>({mn:t('mn_short'),rh:t('r_h_short',{amount:'@@'}).split('@@')[0].trim(),pq:t('pf_q_short',{amount:'@@'}).split('@@')[0].trim()})"


def queda_caja(c):
    return cifra(c[-1][1]) if c else None


async def leer(b, e, hoy):
    ctx, pg, errs = await abrir(b, 440, 956, e, 'light', 'es', reloj=hoy.isoformat() + 'T10:00:00-06:00')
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
    n = cifra(P['qn']['num']) if P['qn'] else None
    no_alc = {'hoy': F['mn'] in hoyv or F['rh'] in hoyv, 'tu_plata': F['mn'] in P['vista'] or F['rh'] in P['vista'],
              'hoja': F['pq'] in (H['texto'] or '')}
    return {'queda': q, 'c1': queda_caja(H['c1']), 'c2': queda_caja(H['c2']), 'cajita': n, 'cajita_sub': P['qn'] and P['qn']['sub'],
            'cajita_eb': P['qn'] and P['qn']['eb'], 'no_alcanza': no_alc, 'filas1': H['c1'], 'filas2': H['c2'], 'tumes': T, 'errs': errs[:3]}


def relojes(y, m, P):
    last = calendar.monthrange(y, m)[1]
    pe = min(P, last)
    base = dt.date(y, m, pe)
    s = {base - dt.timedelta(days=1), base, base + dt.timedelta(days=1), dt.date(y, m, 15), dt.date(y, m, 16), dt.date(y, m, last)}
    return sorted(s)


MESES = [(2026, 11), (2027, 2)]
PAYDAYS = [int(x) for x in os.environ.get('PAYDAYS', '15,24,28,30,31').split(',')]
SOLO_MESES = os.environ.get('MESES')   # p. ej. '2026-11': solo esos meses (para la corrida contra la copia con la regla vieja)
INC, ESS, FUND, A1 = 850000, 500000, 100000, 425000


async def k001(b, R):
    """Escenario A: alquiler ₡300,000 (casa) el día de pago L. Escenario B: además ₡100,000 en «Otros» el día de pago L.
    Control C (que puede fallar): ₡400,000 en «Otros» el día L → el mes no alcanza (queda −₡150,000): «No alcanza» tiene que salir."""
    for (y, m) in MESES + [(2028, 2)]:
        if SOLO_MESES and f'{y}-{m:02d}' not in SOLO_MESES.split(','):
            continue
        for P in PAYDAYS:
            if (y, m) == (2028, 2) and P < 28:
                continue
            for hoy in relojes(y, m, P):
                L = L_de(hoy, P)
                escen = {'A': [(300000, L.isoformat(), 'casa')], 'B': [(300000, L.isoformat(), 'casa'), (100000, L.isoformat(), 'otros')]}
                if P in (15, 30):
                    escen['C'] = [(400000, L.isoformat(), 'otros')]
                for sid, gs in escen.items():
                    M = modelo(hoy, P, INC, ESS, FUND, A1, gs)
                    e = K.estado_k('es', gs, A1, P, INC, ESS, FUND)
                    V = await leer(b, e, hoy)
                    suma = None if V['c1'] is None or V['c2'] is None else V['c1'] + V['c2']
                    hay_no = any(V['no_alcanza'].values())
                    r = {'k': 'K001', 'esc': sid, 'P': P, 'hoy': hoy.isoformat(), 'modelo': M, 'app': {kk: V[kk] for kk in ('queda', 'c1', 'c2', 'cajita', 'cajita_sub', 'no_alcanza', 'errs')},
                         'suma_igual_queda': suma == V['queda'], 'queda_igual_modelo': V['queda'] == M['queda'],
                         'cajas_igual_modelo': (V['c1'], V['c2']) == (M['c1'], M['c2']), 'cajita_igual_modelo': V['cajita'] == M['cajita'],  # cifra() ya trae el signo de «−₡…» (pfSigned); antes se invertía dos veces
                         'no_alcanza_falso': hay_no and M['queda'] >= 0, 'no_alcanza_falta': (not V['no_alcanza']['tu_plata']) and M['queda'] < 0}
                    if not (r['suma_igual_queda'] and r['queda_igual_modelo'] and r['cajas_igual_modelo'] and r['cajita_igual_modelo']) or r['no_alcanza_falso'] or r['no_alcanza_falta']:
                        r['filas1'], r['filas2'] = V['filas1'], V['filas2']
                    R.append(r)
                    print(json.dumps({x: r[x] for x in ('esc', 'P', 'hoy', 'suma_igual_queda', 'queda_igual_modelo', 'cajas_igual_modelo', 'cajita_igual_modelo', 'no_alcanza_falso', 'no_alcanza_falta')}), flush=True)


async def k040(b, R):
    """La tarjeta pagada entera (₡300,000) entre el día de pago y el fin de ese mes; sin otra deuda (variante V) o con un Préstamo vivo (variante W).
    Salario ₡1,000,000, lo básico ₡400,000, sin ahorro, quincena ₡500,000 del 1 al 15."""
    inc, ess, a1, PAGO = 1000000, 400000, 500000, 300000
    for (y, m) in MESES:
        for P in PAYDAYS:
            py, pm = (y, m - 1) if m > 1 else (y - 1, 12)
            Lp = clamp(py, pm, P)                      # el día de pago del mes anterior
            ult = dt.date(py, pm, calendar.monthrange(py, pm)[1])
            X = ult if Lp < ult else Lp                # entre el día de pago y el fin de mes (el mismo día si el pago es el último)
            hs = sorted({X, dt.date(y, m, 1)} | set(relojes(y, m, P)))
            for var in ('V', 'W'):
                for hoy in hs:
                    debts = [deuda('v', 'Tarjeta', 'card', 0, 20000, 5)]
                    if var == 'W':
                        debts.append(deuda('p', 'Préstamo', 'loan', 1000000, 50000, 20, apr=0))
                    e = K.est_base(on=False, gastos=[], q={'on': True, 'a': a1}, payday=P, salary=inc, essentials=ess)
                    e['fund'] = {'balance': 0, 'monthly': 0}; e['lang'] = 'es'
                    e['debts'] = debts; e['payments'] = [pago('p1', 'v', X.isoformat(), PAGO)]; e['budget'] = 100000 if var == 'V' else 50000
                    V = await leer(b, e, hoy)
                    L = L_de(hoy, P)
                    cuenta = X >= L
                    suma = None if V['c1'] is None or V['c2'] is None else V['c1'] + V['c2']
                    r = {'k': 'K040', 'var': var, 'P': P, 'pago': X.isoformat(), 'hoy': hoy.isoformat(), 'L': L.isoformat(), 'periodo_cuenta_el_pago': cuenta,
                         'app': {kk: V[kk] for kk in ('queda', 'c1', 'c2', 'cajita', 'cajita_sub', 'no_alcanza', 'tumes', 'filas1', 'filas2', 'errs')},
                         'suma_igual_queda': suma == V['queda']}
                    if var == 'V':
                        r['queda_esperado_R6a'] = inc - ess - (PAGO if cuenta else 0)
                        r['queda_igual_R6a'] = V['queda'] == r['queda_esperado_R6a']
                    R.append(r)
                    print(json.dumps({x: r.get(x) for x in ('var', 'P', 'pago', 'hoy', 'periodo_cuenta_el_pago', 'suma_igual_queda', 'queda_igual_R6a')}), json.dumps(V['tumes'], ensure_ascii=False), V['queda'], V['c1'], V['c2'], flush=True)


async def main():
    R = []
    solo = os.environ.get('SOLO', 'k001,k040').split(',')
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        if 'k001' in solo:
            await k001(b, R)
        if 'k040' in solo:
            await k040(b, R)
        await b.close()
    out = OUT.replace('.json', '_' + '_'.join(solo) + '.json')
    json.dump(R, open(out, 'w'), ensure_ascii=False, indent=1)
    print('guardado', out, len(R))

asyncio.run(main())
