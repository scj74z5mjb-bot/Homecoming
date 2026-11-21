# Prueba del revisor, ronda 2 (15 oct; ronda 3: el modelo con 8e.1 B): spec 8d.1, 8d.2 y 8d.5 en estados al azar con deudas quitadas que tienen pagos este mes.
# Contra modelo.py (escrito desde el spec, con 8d.1 y su piso): los meses de Tu plan y del paso 5, «Lo de más va a» y «Empezás por».
# F3: pagar justo lo que dice «Cuánto va a cada deuda» no mueve la fecha. F4: el 3 de noviembre la fecha sigue igual (salvo la excepción N2 de 8e.1 B: 116-Q44).
# 8d.2: «Me cayó plata extra» sugiere la primera deuda que nombra ¿Y si…?. 8d.5: «Pongo un pago extra» solo falta si ninguna deuda necesita algo después del plan del mes.
# Estados: 2 a 4 deudas (compras a cuotas, pólizas, mínimos con céntimos), 1 o 2 deudas quitadas con 1 o 2 pagos normales este mes (de ₡5,000 a ₡250,000),
# a veces un pago «extra» a una quitada o uno del mes pasado (no cuentan), y pagos de este mes a las deudas que quedan (a medias, justos, de más, enteros).
# Uso: CHROME=... APP=/ruta/index.html N=120 SEMILLA=1 python3 quitadas_azar.py   (opcional SOLO=3,17)
import asyncio, os, sys, json, re, random, threading, functools, shutil, tempfile, math
from decimal import Decimal as D
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import modelo as M

APP = os.path.abspath(os.environ['APP']); CARPETA = tempfile.mkdtemp(prefix='qaz-')
shutil.copytree(os.path.dirname(APP), CARPETA, dirs_exist_ok=True); shutil.copyfile(APP, os.path.join(CARPETA, 'index.html'))
KEY = re.search(r"const KEY='([^']+)'", open(APP, encoding='utf8').read()).group(1)
class H(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
while True:
    port = random.randint(20000, 60000)
    try: srv = ThreadingHTTPServer(('127.0.0.1', port), functools.partial(H, directory=CARPETA)); break
    except OSError: continue
threading.Thread(target=srv.serve_forever, daemon=True).start(); BASE = f'http://127.0.0.1:{port}'
YM = '2026-10'
NOMBRES = ['Tarjeta Roja', 'Banco Azul', 'Moto Verde', 'Casa Gris']
def r0(x): return int(D(str(x)).quantize(D(1), rounding='ROUND_HALF_UP'))

def cero_6y2(ds, pagos):
    """D0 (juicio de Revisión, 14 nov) · spec 6y.2, «al abrir»: una deuda con 0 < saldo < ₡1 (DEUDA_EN_CERO) y algún pago (normal o extra, de cualquier
    mes) queda en ₡0, como hace la app con ceroFix. Se aplica al estado del modelo; a la app se le pasa el estado tal cual, para que ceroFix quede probado"""
    return [dict(d, balance=0.0) if 0 < d['balance'] < 1 and any(p['debt'] == d['id'] for p in pagos) else dict(d) for d in ds]


def generar(rng):
    n = rng.choice([2, 2, 3, 3, 4]); met = rng.choice(['snowball', 'snowball', 'avalanche']); base = []
    for k in range(n):
        tipo = rng.choice(['card', 'card', 'loan', 'loan', 'cuotas']) if k else rng.choice(['card', 'loan'])
        bal = rng.randrange(20, 600) * 1000
        if tipo == 'cuotas':
            cu = rng.choice([10000, 15000, 25000]); bal = cu * rng.randrange(2, 12); base.append(dict(id='d%d' % k, onb=False, name=NOMBRES[k], type='cuotas', balance=bal, apr=0, min=cu, due=15, ins=0)); continue
        apr = rng.choice([0, 12, 18, 24, 24, 30, 36, 36.48]); mn = max(5000, round(bal * rng.choice([.03, .05, .1]) / 1000) * 1000)
        if rng.random() < .25: mn = mn + 0.45
        ins = rng.choice([0, 0, 0, 1500]) if tipo == 'loan' else 0
        base.append(dict(id='d%d' % k, onb=False, name=NOMBRES[k], type=tipo, balance=bal, apr=apr, min=mn, due=15, ins=ins))
    bud = sum(int(M.minimo_visible(d, d['balance'])) for d in base) + rng.choice([0, 5000, 20000, 60000, 150000])
    ps = []
    for q in range(rng.choice([1, 1, 2])):                                         # deudas quitadas con pagos de este mes
        for j in range(rng.choice([1, 1, 2])):
            ps.append(dict(id='g%d%d' % (q, j), debt='q%d' % q, name='Quitada %d' % (q + 1), date='2026-10-%02d' % rng.randrange(2, 13), total=rng.choice([5000, 20000, 40000, 60000, 100000, 150000, 250000]), interest=0, ins=0, extra=False))
        if rng.random() < .2: ps.append(dict(id='gx%d' % q, debt='q%d' % q, name='Quitada %d' % (q + 1), date='2026-10-09', total=30000, interest=0, ins=0, extra=True))      # extra: no cuenta
        if rng.random() < .2: ps.append(dict(id='gp%d' % q, debt='q%d' % q, name='Quitada %d' % (q + 1), date='2026-09-25', total=50000, interest=0, ins=0, extra=False))   # mes pasado: no cuenta
    r = M.simular(base, bud, met); partes = r['pagos'][0] if r['pagos'] else {}
    hoy = [dict(d) for d in base]
    for k, d in enumerate(base):
        it = M.interes(d['balance'], d['apr']); debe = D(str(d['balance'])) + it + d['ins']; parte = partes.get(k, D(0))
        modo = rng.choice(['nada', 'nada', 'nada', 'medias', 'justo', 'demas', 'entera'])
        tot = {'nada': None, 'medias': r0(parte / 2), 'justo': r0(parte), 'demas': r0(min(debe, parte + rng.choice([5000, 20000, 80000]))), 'entera': r0(debe)}[modo]
        if tot and tot > 0:
            tot = min(tot, r0(debe)); ir = max(D(0), min(it, D(tot) - d['ins']))      # como la hoja de «Ya pagué» (payInt): el interés anotado nunca pasa lo disponible
            cap = max(D(0), D(tot) - ir - d['ins'])
            hoy[k]['balance'] = float(max(D(0), D(str(d['balance'])) - cap)); ps.append(dict(id='p%d' % len(ps), debt=d['id'], date='2026-10-05', total=tot, interest=float(ir), ins=d['ins'], extra=False))
    return dict(hoy=hoy, ps=ps, bud=bud, met=met, monto=rng.choice([1000, 15000, 60000, 300000]))

def g_de(c):
    ids = {d['id'] for d in c['hoy']}; por = {}
    for p in c['ps']:
        if not p['extra'] and p['date'].startswith(YM) and p['debt'] not in ids: por[p['debt']] = por.get(p['debt'], D(0)) + D(str(p['total']))
    return sum((v.quantize(D(1), rounding='ROUND_HALF_UP') for v in por.values()), D(0))

def esperado(c):
    ds = [dict(d) for d in c['hoy']]; g = g_de(c)
    N = M.terminas_b(ds, c['ps'], YM, c['bud'], c['met'], gone=g)                   # ronda 3: «Terminás» con 8e.1 B
    nm = M.nombres_b(ds, c['ps'], YM, c['bud'], c['met'], gone=g)
    extra = c['bud'] - sum(int(M.minimo_visible(d, d['balance'])) for d in ds)
    vivas = [i for i, d in enumerate(ds) if d['balance'] > 0]
    return dict(N=N, g=float(g), nombres=[ds[i]['name'] for i in nm], extra=extra, vivas=len(vivas), solo_cuotas=all(ds[i]['type'] == 'cuotas' for i in vivas))

def estado(c, lang='es'):
    return {'lang': lang, 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 900000, 'hours': 173, 'essentials': 400000, 'payday': 30, 'budget': c['bud'], 'method': c['met'],
            'planDone': True, 'debts': c['hoy'], 'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'aguinaldo': 0, 'payments': c['ps'], 'toured': True, 'tips': {'today': True, 'debts': True, 'money': True, 'progress': True}}
JS_PASO = "n=>{closeSheet(true);wiz=null;wizOpen();for(let k=0;k<12&&wiz&&wiz.step<n;k++){const s=wiz.step;if(s===4){const c=document.querySelector('.wiz [data-action=wiz-choose][data-m='+S.method+']')||document.querySelector('.wiz [data-action=wiz-choose]');if(c)c.click();}else wizNext();if(!wiz||wiz.step===s)break;}return wiz&&wiz.step}"
FILAS = "()=>monthPayments().map(x=>({id:x.d.id,gone:!!x.d.gone,amount:x.amount,paid:!!x.paid}))"
MES_FIN = "()=>{const P=plan(),e=planEndQ(S.debts,S.budget,S.method,P,monthPayments());return e.m+e.sh}"   # el mes del plan en que termina (monthsLabel: mes de hoy + m − 1 + sh)

async def abrir(b, st, cuando):
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica'); pg = await ctx.new_page(); pg.errs = []
    pg.on('pageerror', lambda e: pg.errs.append(str(e)))
    await pg.clock.install(time=cuando + 'T10:00:00-06:00'); await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(st)]); await pg.goto(BASE + '/index.html'); await pg.wait_for_timeout(450)
    return ctx, pg

def mes_abs(ym, m): y, mm = map(int, ym.split('-')); k = mm - 1 + m - 1; return '%04d-%02d' % (y + k // 12, k % 12 + 1)
# Puesta al día (12 nov) · spec 6bl.3, v7.113 (Wilmer, 10 nov 02:20:32Z, «Meses de calendario en todo»; cambia F2): «en N meses» ya no es
# N = meses del plan sino «N = m − 1 + sh, nunca menos de 0»; aquí sh = 0 (ninguna deuda es la de la bienvenida: F2 «Dónde se queda el arreglo de antes»).
# Con 0 y 1 hay texto propio (Wilmer, 10 nov 03:30:25Z): `plan_end_now` «Terminás todo este mes.», `plan_end_one` «Terminás todo en 1 mes.», y en
# el paso 5 «este mes» y «en 1 mes» (`tlIn`). Antes se leía el número con \D y «este mes» daba ValueError. -1 = un texto que el spec no trae.
# Igual que pruebas/rev761/nombres.py (f96fdd56). Lo que se mide no cambia: el mismo modelo, con N − 1.
def meses_tuplan(tp):
    if re.search(r'Terminás todo este mes\.|Everything is paid this month\.', tp): return 0
    if re.search(r'Terminás todo en 1 mes\.|Everything is paid in 1 month\.', tp): return 1
    n = re.search(r'(?:Terminás todo en unos|Everything is paid in about) (\d+) (meses|months)\.', tp)
    if not n: return -1 if re.search(r'Terminás todo|Everything is paid', tp) else None
    return int(n.group(1)) if int(n.group(1)) >= 2 else -1
def meses_paso5(h):
    if h in ('este mes', 'this month'): return 0
    if h in ('en 1 mes', 'in 1 month'): return 1
    m = re.fullmatch(r'(?:en|in) (\d+) (?:meses|months)', h); return int(m.group(1)) if m and int(m.group(1)) >= 2 else -1

def primero(txt, nombres):
    pos = [(txt.find(n), n) for n in nombres if txt and txt.find(n) >= 0]; return min(pos)[1] if pos else None

def pagar(c, filas):
    """«Ya pagué» con lo que dice «Cuánto va a cada deuda»: el interés del mes solo en el primer pago del mes a esa deuda (como lo anotaría la persona)"""
    hoy = [dict(d) for d in c['hoy']]; ps = list(c['ps'])
    for f in filas:
        if f['gone'] or f['paid'] or f['amount'] <= 0: continue
        d = next(x for x in hoy if x['id'] == f['id']); regs = [p for p in ps if p['debt'] == d['id'] and not p['extra'] and p['date'].startswith(YM)]; ya = bool(regs)
        base = D(str(d['balance'])) + sum((max(D(0), D(str(p['total'])) - D(str(p['interest'])) - D(str(p['ins']))) for p in regs), D(0))
        ins = 0 if ya else d['ins']; pend = max(D(0), M.interes(base, d['apr']) - sum((D(str(p['interest'])) for p in regs), D(0)))   # payInt: lo que falta del interés del mes
        it = max(D(0), min(pend, D(f['amount']) - ins)); cap = max(D(0), D(f['amount']) - it - ins); d['balance'] = float(max(D(0), D(str(d['balance'])) - cap))
        ps.append(dict(id='y' + d['id'], debt=d['id'], date='2026-10-14', total=f['amount'], interest=float(it), ins=ins, extra=False))
    return dict(c, hoy=hoy, ps=ps)

async def main():
    rng = random.Random(int(os.environ.get('SEMILLA', '1'))); N = int(os.environ.get('N', '120')); SOLO = {int(x) for x in os.environ.get('SOLO', '').split(',') if x}
    cuenta = dict(casos=0, fallas=0, g_mayor_que_lo_de_mas=0, escondido=0, f4_probadas=0, n2_f4=0); fallas = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        for k in range(N):
            c_app = generar(rng)
            c = dict(c_app, hoy=cero_6y2(c_app['hoy'], c_app['ps']))   # D0 · spec 6y.2 al abrir: lo que la app tiene después de abrir; la app recibe c_app tal cual
            if SOLO and k not in SOLO: continue
            e = esperado(c)
            if e['N'] is None: continue
            lang = 'en' if k % 5 == 4 else 'es'; f = []; nombres = [d['name'] for d in c['hoy']]
            cuenta['casos'] += 1; cuenta['g_mayor_que_lo_de_mas'] += e['g'] > max(0, e['extra'])
            # 1. Tu plan, ¿Y si…?, «Me cayó plata extra» y el paso 5 (14 oct)
            ctx, pg = await abrir(b, estado(c_app, lang), '2026-10-14')
            filas = await pg.evaluate(FILAS); m_oct = await pg.evaluate(MES_FIN)
            await pg.click('#nav [data-tab=debts]'); await pg.wait_for_timeout(300)
            tp = await pg.evaluate("()=>{const e=document.querySelector('#planCard');return e?e.innerText.replace(/\\s+/g,' ').trim():''}")
            nc = max(0, e['N'] - 1)   # 6bl.3: meses de calendario (ver meses_tuplan)
            n = meses_tuplan(tp)
            if n is not None and n != nc: f.append(f'Tu plan dice {n} meses y el modelo {nc} de calendario (plan de {e["N"]})')
            ms = [x for x in re.finditer(r'(?:Lo de más va a|What you add on top goes to) (.+?)\. ', tp + ' ') if x.group(1) not in ('one debt at a time', 'una sola deuda a la vez')]
            va = re.split(r' y | and |, ', ms[-1].group(1)) if ms else []
            if va and va != e['nombres']: f.append(f'Tu plan «Lo de más va a {", ".join(va)}» y el modelo {e["nombres"]}')
            ysi = None; chips = []
            if await pg.query_selector('#planCard [data-action=whatif], #view .rc-acciones [data-action=whatif]'):
                await pg.click('#planCard [data-action=whatif], #view .rc-acciones [data-action=whatif]'); await pg.wait_for_timeout(300)
                chips = await pg.evaluate("()=>[...document.querySelectorAll('[data-action=whatif][data-k]')].map(b=>b.dataset.k)")
                if 'extra' in chips:
                    await pg.fill('#wAmt', str(c['monto'])); await pg.wait_for_timeout(250)
                    ysi = await pg.evaluate("()=>document.querySelector('#wRes').innerText.replace(/\\s+/g,' ').trim()")
                await pg.evaluate("()=>closeSheet(true)")
            if ysi and re.search(r'₡-\d', ysi): f.append('¿Y si…? dice un ahorro negativo')   # ronda 3 (8e.2)
            # 8d.5: con lo que el plan le da este mes (las filas), ¿a alguna deuda con saldo le falta algo?
            pl = {x['id']: x for x in filas}
            def falta(d):
                x = pl.get(d['id'])
                if x and x['paid']: return math.ceil(d['balance'] - 1e-9)
                return max(0, math.ceil(d['balance'] + r0(D(str(d['balance'])) * D(str(d['apr'])) / 1200) + d['ins'] - (x['amount'] if x else 0) - 1e-9))
            alguna = any(d['balance'] > .005 and falta(d) > 0 for d in c['hoy'])
            if chips and ('extra' in chips) != alguna: f.append(f'8d.5: «Pongo un pago extra» {"está" if "extra" in chips else "no está"} y a alguna deuda {"le falta" if alguna else "no le falta"} algo')
            cuenta['escondido'] += bool(chips) and 'extra' not in chips
            sug = await pg.evaluate("()=>{if(!S.debts.some(d=>d.balance>.005))return null;shExtra();const s=document.querySelector('#xDebt');const v=s?s.options[s.selectedIndex].text:null;closeSheet(true);return v}")
            y1 = primero(ysi, nombres) if ysi else None
            if y1 and sug and y1 != sug: f.append(f'8d.2: «Me cayó plata extra» sugiere {sug} y ¿Y si…? nombra primero {y1}')
            st = await pg.evaluate(JS_PASO, 5); await pg.wait_for_timeout(300)
            p5 = await pg.evaluate("()=>{const q=s=>{const e=document.querySelector(s);return e?e.textContent.replace(/\\s+/g,' ').trim():null};const c=document.querySelectorAll('.wz-top .wz-stat')[1];return {start:q('.wz-starts .wz-v'),endh:c?c.querySelector('.wz-h').textContent.trim():null}}")
            if p5['endh'] and meses_paso5(p5['endh']) != nc: f.append(f'paso 5 dice «{p5["endh"]}» y el modelo {nc} meses de calendario (plan de {e["N"]})')
            if e['extra'] > 0 and p5['start'] and e['nombres'] and p5['start'] != e['nombres'][0]: f.append(f'«Empezás por {p5["start"]}» y el modelo {e["nombres"][0]}')
            errs = list(pg.errs); await ctx.close()
            # 2. F3 y F4: pagar justo lo que dice «Cuánto va a cada deuda»
            c2 = pagar(c, filas)
            ctx, pg = await abrir(b, estado(c2, lang), '2026-10-14'); m_pag = await pg.evaluate(MES_FIN); errs += pg.errs; await ctx.close()
            ctx, pg = await abrir(b, estado(c2, lang), '2026-11-03'); m_nov = await pg.evaluate(MES_FIN); errs += pg.errs; await ctx.close()
            fo, fp, fn = mes_abs('2026-10', m_oct), mes_abs('2026-10', m_pag), mes_abs('2026-11', m_nov)
            hay = any(d['balance'] > .005 for d in c['hoy'])   # sin deudas con saldo, Tu plan no muestra fecha
            sobre = [d['name'] for d in c['hoy'] if any(p['debt'] == d['id'] and not p['extra'] and p['date'].startswith(YM) for p in c['ps']) and pl.get(d['id'], {}).get('paid') and sum(p['total'] for p in c['ps'] if p['debt'] == d['id'] and not p['extra'] and p['date'].startswith(YM)) > pl[d['id']]['amount'] + .5]
            if hay and fo != fp: f.append(f'F3: la fecha pasa de {fo} a {fp} al pagar lo que dice «Cuánto va»')
            # v7.116 · 116-Q41 (14 nov; spec 6by.2 «Lo que este arreglo no resuelve» y 8e.1 B, «Excepciones: N2»): con 6by.2 el final del mes 1 de una
            # deuda N2 (la cuota no cubre interés más póliza) sube por lo que el pago no cubrió, y el 1.º del mes siguiente la base es el saldo real, que no
            # subió: la fecha del 3 nov puede salir antes o después (116-Q44: con bola de nieve, más saldo puede dar menos meses), sin tope de meses. Es la
            # misma excepción que extras_azar.py: solo con una deuda N2 de 6by.2 pagada y solo si la fecha del 3 nov es igual a la de modelo.terminas_b
            # para noviembre. Cualquier otro movimiento de F4 sigue siendo falla. (Lo vio el caso 18 de la semilla 1.)
            # «N2 pagada este mes» es la de 6by.2: la cuota no cubre interés más póliza y sus pagos normales del mes (con el de F3) no tienen capital (F1).
            def regs_mes(d): return [p_ for p_ in c2['ps'] if p_['debt'] == d['id'] and not p_['extra'] and p_['date'].startswith(YM)]
            n2_pagadas = [d['name'] for d in c['hoy'] if d['type'] != 'cuotas' and d['balance'] > .005 and
                          D(str(d['min'])) < M.interes(D(str(d['balance'])), d['apr']) + D(str(d['ins'])) and
                          regs_mes(d) and sum((M.capital(p_) for p_ in regs_mes(d)), D(0)) <= D('0.005')]
            # 116-Q44 / 6by.4: con una N2 de 6by.2 pagada, la fecha del 3 nov se compara SIEMPRE con la del modelo para noviembre, se mueva o no.
            NBn = M.terminas_b([dict(d) for d in c2['hoy']], c2['ps'], '2026-11', c['bud'], c['met']) if hay and n2_pagadas else None
            fm = mes_abs('2026-11', NBn) if NBn is not None else None
            n2_f4 = hay and fp != fn and bool(n2_pagadas) and fn == fm
            if n2_f4: cuenta['n2_f4'] += 1
            elif hay and n2_pagadas and fn != fm: f.append(f'F4: la fecha pasa de {fp} a {fn} el 3 de noviembre (N2 {n2_pagadas}; el modelo para noviembre dice {fm})')
            elif hay and fp != fn and not n2_pagadas: f.append(f'F4: la fecha pasa de {fp} a {fn} el 3 de noviembre' + (f' (pagado de más que su parte: {sobre})' if sobre else '') + (f' (N2 {n2_pagadas}; el modelo para noviembre dice {fm})' if n2_pagadas else ''))
            cuenta['f4_probadas'] += 1
            if errs: f.append(f'errores: {errs}')
            out = dict(k=k, lang=lang, met=c['met'], bud=c['bud'], g=e['g'], extra=e['extra'], N=e['N'], fechas=[fo, fp, fn], va=va, modelo=e['nombres'], p5=p5, chips=chips, sug=sug, ysi=(ysi or '')[:160], fallas=f)
            if n2_f4: out['excepcion'] = f'N2 de F4 (8e.1 B; 116-Q44): {fp} → {fn} el 3 nov con {n2_pagadas} (N2) pagada este mes, igual que el modelo'
            if f: cuenta['fallas'] += 1; fallas.append(dict(out, est=c, filas=filas))
            print(json.dumps(out, ensure_ascii=False), flush=True)
        await b.close()
    json.dump(fallas, open(os.environ.get('FALLAS', '/dev/null'), 'w'), ensure_ascii=False, indent=1, default=str)
    print('RESUMEN', json.dumps(cuenta))
    # Puesta al día (12 nov): antes la prueba salía con código 0 aunque hubiera fallas (y desde la v7.113 moría con ValueError en el primer «este mes»).
    # Los casos rojos que queden no se tapan: la prueba sale con error y los nombra (FALLAS=archivo guarda el detalle).
    assert not fallas, f'ronda5/quitadas_azar.py: {len(fallas)} casos con fallas: ' + ', '.join(str(x['k']) for x in fallas)
asyncio.run(main())
