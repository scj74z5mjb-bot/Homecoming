# Matemática de la maqueta P (SOLO MAQUETA: no está en simulate ni en el spec), escrita aparte en Python desde los datos guardados (S) y comparada con la pantalla.
#  1. S2a «por semana, con lo gastado»: (lo que te queda en el mes − lo gastado) ÷ días que faltan para el pago × 7, hacia abajo al millar (a la unidad en otra moneda).
#     Lo gastado = lo anotado en «Lo que te queda» + lo que te pasaste de lo básico (lo básico ya está restado). Sin lo que te queda positivo, no hay cajita.
#     Si lo gastado pasa de lo que te queda: «No alcanza por {lo que falta}». Con menos de 7 días: «Hasta el {día}» con lo que queda, hacia abajo al millar.
#     Se mira la cajita y las cajitas de su hoja (lo que te queda, lo gastado, te queda hoy, por día, por semana).
#     Casos: los 7 ejemplos (base, cards, small, house, tight, split, cuotas) × 3 montos anotados (0, la mitad de lo que te queda, lo que te queda + ₡5,000)
#     + base en dólares + base con 5 días para el pago + base pasándose de lo básico + base con un gasto de antes del día de pago y datos rotos (no cuentan).
#  2. 9b la quincena: entra (lo escrito y el resto), sale (lo básico y gastos del año mitad y mitad, cada deuda en su quincena, el ahorro en la segunda), queda, y «Pasá…».
#     Los pagos de cada deuda este mes salen del motor (monthPayments, lo mismo que «Pagos de este mes»): se leen de la página; lo nuevo es el reparto.
#  3. 10b las barras: lo pintado = lo que ya salió ÷ lo planeado del grupo (lo básico, deudas, ahorro, lo que te queda), entre 0 y 100 %.
# Uso: python3 p-s2a.py [--romper]   --romper cambia en la página S2a por la cuenta de O2c (sin restar lo gastado), el ahorro a la primera quincena y las barras
# contra lo que entra: tiene que fallar en las tres partes.
import sys, os, asyncio, json, math, calendar, re
from datetime import date, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p_comun import *
APP = os.environ.get('APP', 'P'); ROMPER = '--romper' in sys.argv
HOY = datetime(2026, 10, 5, 15, 0, 0).date()
def jround(x):
    try: x = float(x)
    except (TypeError, ValueError): return 0
    return 0 if math.isnan(x) else math.floor(x + 0.5)
def mk(y, m, P):
    while m < 0: y -= 1; m += 12
    while m > 11: y += 1; m -= 12
    return date(y, m + 1, min(P, calendar.monthrange(y, m + 1)[1]))
def ciclo(S):
    try: P = int(float(S.get('payday') or 1)) or 1
    except ValueError: P = 1
    P = max(1, min(31, P))
    last = mk(HOY.year, HOY.month - 1, P)
    if last > HOY: last = mk(HOY.year, HOY.month - 2, P)
    nxt = mk(last.year, last.month, P)
    return last, nxt
def partes(S):
    last, nxt = ciclo(S)
    live = any((d.get('balance') or 0) > .005 for d in S['debts'])
    since, now = last.isoformat(), HOY.isoformat()
    paid = jround(sum(float(p.get('total') or 0) for p in S['payments'] if not p.get('extra') and since <= p['date'] <= now))
    plan = jround(S.get('budget'))
    yr = sum(0 if (y.get('once') and y.get('paid')) else jround(float(y['amount']) / 12) for y in S['yearly'])
    P = {'inc': jround(S.get('salary')), 'ess': jround(S.get('essentials')), 'debt': plan if live else paid, 'fund': jround(S['fund'].get('monthly')), 'yr': yr, 'live': live, 'paid': paid}
    P['free'] = P['inc'] - P['ess'] - P['debt'] - P['fund'] - P['yr']
    P['last'], P['next'], P['dias'] = last, nxt, max(1, (nxt - HOY).days)
    return P
def gastos(S, P):
    pro = S.get('pro') if isinstance(S.get('pro'), dict) else {}
    L = [x for x in (pro.get('g') if isinstance(pro.get('g'), list) else []) if isinstance(x, dict) and isinstance(x.get('id'), str) and re.fullmatch(r'\d{4}-\d{2}-\d{2}', str(x.get('d', '')))
         and x.get('g') in ('b', 'q') and isinstance(x.get('a'), (int, float)) and math.isfinite(x['a']) and x['a'] > 0]
    L = [x for x in L if P['last'].isoformat() <= x['d'] <= HOY.isoformat()]
    b = jround(sum(x['a'] for x in L if x['g'] == 'b')); q = jround(sum(x['a'] for x in L if x['g'] == 'q'))
    return b, q, q + max(0, b - P['ess'])
def s2a(S):
    P = partes(S); b, q, G = gastos(S, P); free, d = P['free'], P['dias']; st = 1000 if (S.get('cur') or '₡') == '₡' else 1
    if not free > 0: return None
    qq = free - G
    if qq < 0: return {'k': 'short', 'amt': -qq, 'hoja': [free, G, -qq]}
    if d < 7: return {'k': 'until', 'amt': (qq // st) * st, 'hoja': [free, G, qq, (qq // st) * st], 'dia': P['next'].day}
    pdia = qq // d
    return {'k': 'week', 'amt': (7 * pdia // st) * st, 'hoja': [free, G, qq, pdia, (7 * pdia // st) * st]}
def n(s):
    if s is None: return None
    m = re.search(r'\d[\d,]*', s); return int(m.group().replace(',', '')) if m else None
ROMPER_JS = ("ppS2a=function(){const free=freeCash(),d=daysToPay(),st=(S.cur||'₡')==='₡'?1000:1,G=0,q=free-G;if(!(free>0))return null;if(q<0)return {k:'short',free,G,q,d,amt:-q};if(d<7)return {k:'until',free,G,q,d,amt:Math.floor(q/st)*st};const pdia=Math.floor(q/d);return {k:'week',free,G,q,d,pdia,amt:Math.floor(7*pdia/st)*st};};"
             "const _q=ppQuin;ppQuin=function(){const R=_q();if(!R)return R;const f=monthParts().fund;return Object.assign({},R,{sA:R.sA+f,sB:R.sB-f,qA:R.qA-f,qB:R.qB+f});};"
             "ppBar=function(k,used,plan){const f=Math.max(0,Math.min(1,used/monthParts().inc));return `<span class=\"pp-bar\" style=\"--pc:var(--ring-${k})\"><i style=\"width:${(f*100).toFixed(1)}%\"></i></span>`;};")
LEE_CAJA = "(()=>{const b=document.querySelector('#ppWk');return b?[b.querySelector('.eyebrow').textContent,b.querySelector('.num').textContent,b.querySelector('.sub').textContent]:null})()"
LEE_HOJA = "(()=>[...document.querySelectorAll('#sheet .pp-s2a .mini')].map(c=>[c.querySelector('.eyebrow').textContent,c.querySelector('.num').textContent]))()"
def gset(lista): return 'S.pro=' + json.dumps({'g': lista}) + ';'
async def main(b):
    mal = []; filas = []
    ctx, pg = await abrir(b, APP, 390, 844, 'light')
    await pg.evaluate("document.body.classList.add('pp-on')")
    async def cargar(dem, ex):
        await pg.evaluate(f"closeSheet(true);loadDemo('{dem}');S.toured=true;S.tips={{debts:1,progress:1,money:1}};{ex}save();tab='savings';render()"); await pg.wait_for_timeout(500)
        if ROMPER: await pg.evaluate(ROMPER_JS + "render()"); await pg.wait_for_timeout(200)
    # ---------------------------------------------------------------- 1. S2a
    CASOS = []
    for dem in ('base', 'cards', 'small', 'house', 'tight', 'split', 'cuotas'):
        for nivel in ('0', 'mitad', 'mas'): CASOS.append((dem, nivel, ''))
    CASOS += [('base', 'mitad', "S.cur='$';"), ('base', 'mitad', 'S.payday=10;'), ('base', 'basico', ''), ('base', 'viejo', '')]
    for dem, nivel, ex in CASOS:
        await cargar(dem, ex)
        S0 = json.loads(await pg.evaluate('JSON.stringify(S)')); P0 = partes(S0); f = max(P0['free'], 0); hoy = HOY.isoformat()
        g = {'0': [], 'mitad': [{'id': 'm1', 'd': hoy, 'a': f // 2, 'g': 'q'}] if f // 2 > 0 else [], 'mas': [{'id': 'm2', 'd': hoy, 'a': f + 5000, 'g': 'q'}],
             'basico': [{'id': 'b1', 'd': hoy, 'a': P0['ess'] + 20000, 'g': 'b'}],
             'viejo': [{'id': 'v1', 'd': '2026-09-01', 'a': 9000, 'g': 'q'}, {'id': 'v2', 'd': hoy, 'a': -5, 'g': 'q'}, {'id': 'v3', 'd': hoy, 'a': 4000, 'g': 'x'}, {'id': 7, 'd': hoy, 'a': 4000, 'g': 'q'}, {'id': 'v5', 'd': hoy, 'a': 3000, 'g': 'q'}]}[nivel]
        await pg.evaluate(gset(g) + "save();render()"); await pg.wait_for_timeout(500)
        if ROMPER: await pg.evaluate(ROMPER_JS + "render()"); await pg.wait_for_timeout(200)
        S = json.loads(await pg.evaluate('JSON.stringify(S)'))
        e = s2a(S); caja = await pg.evaluate(LEE_CAJA); hoja = None
        if caja is not None:
            await pg.click('#ppWk'); await pg.wait_for_timeout(450); hoja = await pg.evaluate(LEE_HOJA); await pg.evaluate('closeSheet(true)'); await pg.wait_for_timeout(250)
        cur = '$' if '$' in ex else '₡'
        if e is None: ok = caja is None; vista = None
        else:
            lab = {'week': 'Por semana', 'until': f'Hasta el {e.get("dia")}', 'short': 'No alcanza por'}[e['k']]
            vista = {'k': caja[0] if caja else None, 'amt': n(caja[1]) if caja else None, 'hoja': [n(x[1]) for x in hoja] if hoja else None}
            ok = (caja is not None and caja[0] == lab and vista['amt'] == e['amt'] and vista['hoja'] == e['hoja'] and caja[2] == 'con lo anotado'
                  and (e['k'] == 'short' or (caja[1].startswith('unos ' + cur) if e['amt'] > 0 else caja[1] == cur + '0')))
        nom = f'{dem} {nivel}' + (' $' if cur == '$' else ' 5 días' if 'payday=10' in ex else '')
        filas.append((nom, P0['free'], gastos(S, partes(S))[2], partes(S)['dias'], (e or {}).get('k', '—'), (e or {}).get('amt', '—'), caja[1] if caja else 'sin cajita', 'igual' if ok else 'DISTINTO'))
        if not ok: mal.append(f's2a {nom}: python {e} · pantalla {caja} {hoja}')
    print('1. S2a · copia:', APP, '| romper:', ROMPER)
    print('  caso              lo que te queda  lo gastado  días  tipo   python     pantalla')
    for x in filas: print('  %-17s %15s %11s %5s %-6s %9s  %-16s %s' % x)
    n1 = len(filas)
    # ---------------------------------------------------------------- 2. quincena (9b)
    q_filas = []
    for dem, a in [('base', 700000), ('base', 800000), ('cards', None), ('small', None), ('house', None), ('tight', None), ('split', None), ('cuotas', None)]:
        await cargar(dem, '')
        S0 = json.loads(await pg.evaluate('JSON.stringify(S)')); P0 = partes(S0); a = a or (P0['inc'] * 48 // 100)
        await pg.evaluate("S.pro={q:{on:true,a:%d}};save();render()" % a); await pg.wait_for_timeout(450)
        if ROMPER: await pg.evaluate(ROMPER_JS + "render()"); await pg.wait_for_timeout(200)
        S = json.loads(await pg.evaluate('JSON.stringify(S)')); P = partes(S)
        mp = await pg.evaluate("monthPayments().map(x=>[dueThisMonth(x.d),x.amount])")
        dA = min(P['debt'], jround(sum(m for d_, m in mp if d_ <= 15))) if P['live'] else 0; dB = P['debt'] - dA
        A = min(a, P['inc']); B = P['inc'] - A; h = lambda x: x // 2
        sA = h(P['ess']) + dA + h(P['yr']); sB = (P['ess'] - h(P['ess'])) + dB + (P['yr'] - h(P['yr'])) + P['fund']; qA, qB = A - sA, B - sB
        def aviso(q, o): return f'Pasá ₡{-q:,} de la otra quincena.' if q < 0 and o >= -q else None
        esp = [[A, sA, abs(qA), qA < 0, aviso(qA, qB)], [B, sB, abs(qB), qB < 0, aviso(qB, qA)]]
        vis = await pg.evaluate("[...document.querySelectorAll('#ppQuin .pp-q')].map(q=>{const r=[...q.querySelectorAll('.brk-row strong')].map(x=>x.textContent);const m=q.querySelector('.pp-move');return [r,m?m.textContent:null]})")
        got = [[n(v[0][0]), n(v[0][1]), n(v[0][2]), v[0][2].startswith('−'), v[1]] for v in vis] if vis else None
        ok = got == esp and qA + qB == P['free']
        q_filas.append((f'{dem} {a:,}', P['free'], qA, qB, aviso(qA, qB) or aviso(qB, qA) or '—', 'igual' if ok else 'DISTINTO'))
        if not ok: mal.append(f'quincena {dem}: python {esp} · pantalla {got}')
    print('2. Quincena (9b)')
    print('  caso                lo que te queda   del 1 al 15  del 16 al fin  aviso')
    for x in q_filas: print('  %-19s %15s %13s %14s  %-40s %s' % x)
    # ---------------------------------------------------------------- 3. barras (10b)
    b_filas = []
    for dem in ('base', 'cards', 'small', 'house', 'tight', 'split', 'cuotas'):
        await cargar(dem, '')
        S0 = json.loads(await pg.evaluate('JSON.stringify(S)')); P0 = partes(S0); hoy = HOY.isoformat()
        g = [{'id': 'x1', 'd': hoy, 'a': 35000, 'g': 'b'}, {'id': 'x2', 'd': hoy, 'a': max(1, max(P0['free'], 0) // 3), 'g': 'q'}]
        await pg.evaluate(gset(g) + "save();render()"); await pg.wait_for_timeout(450)
        if ROMPER: await pg.evaluate(ROMPER_JS + "render()"); await pg.wait_for_timeout(200)
        S = json.loads(await pg.evaluate('JSON.stringify(S)')); P = partes(S); bb, qq, G = gastos(S, P)
        ym = HOY.isoformat()[:7]; porDeuda = {}
        for p in S['payments']:
            if not p.get('extra') and p['date'].startswith(ym): porDeuda[p['debt']] = porDeuda.get(p['debt'], 0) + float(p['total'])
        pagado = sum(jround(v) for v in porDeuda.values()) if P['live'] else P['paid']
        since = P['last'].isoformat(); apartado = jround(sum(x['amount'] for x in (S['fund'].get('log') or []) if x['amount'] > 0 and x['date'] >= since))
        fr = lambda u, p: round(max(0, min(1, u / p)) * 100, 1) if p > 0 else 0.0
        esp = {'1': fr(bb, P['ess']), '2': fr(pagado, P['debt']) if P['debt'] > 0 else None, '3': fr(apartado, P['fund']) if P['fund'] > 0 else None, '5': fr(G, P['free']) if P['free'] > 0 else None}
        esp = {k: v for k, v in esp.items() if v is not None}
        vis = await pg.evaluate("Object.fromEntries([...document.querySelectorAll('#payOrder .pp-bar')].map(b=>[b.style.getPropertyValue('--pc').match(/ring-(\\d)/)[1],parseFloat(b.querySelector('i').style.width)]))")
        ok = vis == esp
        b_filas.append((dem, esp, vis, 'igual' if ok else 'DISTINTO'))
        if not ok: mal.append(f'barras {dem}: python {esp} · pantalla {vis}')
    print('3. Barras (10b): % pintado por color del carrusel (1 lo básico, 2 deudas, 3 ahorro, 5 lo que te queda)')
    for x in b_filas: print('  %-7s python %s · pantalla %s  %s' % x)
    if pg.errs: mal.append(f'consola {pg.errs[:2]}')
    await ctx.close()
    print('casos:', n1 + len(q_filas) + len(b_filas), f'(S2a {n1}, quincena {len(q_filas)}, barras {len(b_filas)})', '| distintos:', len(mal))
    for x in mal[:40]: print('  ', x)
    print('OK' if not mal else 'FALLA')
    return not mal
sys.exit(0 if asyncio.run(con_navegador(main)) else 1)
