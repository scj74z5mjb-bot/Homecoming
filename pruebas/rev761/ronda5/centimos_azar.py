# Prueba del revisor (ronda 5, 16 oct): spec 8e.7 (H6) sin modelo, por comparación.
# Regla: una deuda con menos de ₡1 de saldo hoy y un pago normal este mes se nombra como una deuda que ya quedó en ₡0.
# MODO=cero (la de siempre): cada estado tiene al menos una deuda así (pagó en colones lo que debía con céntimos).
#   Se abre el mismo estado dos veces: tal cual (A) y con esas deudas en ₡0 (A0). Los NOMBRES tienen que ser los mismos en:
#   «Lo de más va a» y la lista de Tu plan, ¿Y si…? «Pongo un pago extra», el paso 4, «Empezás por» del paso 5,
#   «Me cayó plata extra» (si sale el botón y qué deuda viene marcada) y «¿Por qué este orden?». Los números pueden cambiar por céntimos.
#   Además: la deuda con céntimos nunca se nombra en esos lugares (salvo en la lista de Tu plan, donde sale como pagada).
# MODO=sinpago: la deuda con céntimos NO tiene pago normal este mes (la anotó así, o le quedó por plata extra).
#   8e.7 no la toca: se abre el mismo estado en APP y en APP2 (el commit de antes) y los nombres tienen que ser los mismos.
# Uso: CHROME=... APP=/ruta/index.html [APP2=/ruta/otra/index.html] MODO=cero N=150 SEMILLA=1 python3 centimos_azar.py (opcional SOLO=3,7)
import asyncio, os, sys, json, re, random, threading, functools, shutil, tempfile
from decimal import Decimal as D, ROUND_FLOOR
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import modelo as M

def servir(app):
    carpeta = tempfile.mkdtemp(prefix='rev-'); shutil.copytree(os.path.dirname(app), carpeta, dirs_exist_ok=True); shutil.copyfile(app, os.path.join(carpeta, 'index.html'))
    class H(SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    while True:
        port = random.randint(20000, 60000)
        try: srv = ThreadingHTTPServer(('127.0.0.1', port), functools.partial(H, directory=carpeta)); break
        except OSError: continue
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f'http://127.0.0.1:{port}', re.search(r"const KEY='([^']+)'", open(app, encoding='utf8').read()).group(1)

APP = os.path.abspath(os.environ['APP']); APP2 = os.path.abspath(os.environ['APP2']) if os.environ.get('APP2') else None
MODO = os.environ.get('MODO', 'cero')
HOY, YM = '2026-10-14', '2026-10'
NOMBRES = ['Tarjeta Roja', 'Banco Azul', 'Moto Verde', 'Casa Gris']
def r0(x): return int(D(str(x)).quantize(D(1), rounding='ROUND_HALF_UP'))
def piso(x): return int(D(str(x)).to_integral_value(ROUND_FLOOR))

def generar(rng):
    n = rng.choice([2, 2, 3, 3, 4]); met = rng.choice(['snowball', 'avalanche']); base = []
    for k in range(n):
        tipo = rng.choice(['card', 'card', 'loan', 'loan', 'cuotas']) if k else rng.choice(['card', 'loan'])
        bal = rng.randrange(20, 600) * 1000
        if tipo == 'cuotas':
            cu = rng.choice([10000, 15000, 25000]); bal = cu * rng.randrange(2, 12); base.append(dict(id='d%d' % k, onb=False, name=NOMBRES[k], type='cuotas', balance=bal, apr=0, min=cu, due=15, ins=0)); continue
        bal = bal + rng.randrange(0, 1000) + rng.choice([0, .2, .45, .8])   # saldos con colones y céntimos, como en el estado de cuenta
        apr = rng.choice([0, 12, 18, 24, 24, 30, 36, 36.48]); mn = max(5000, round(bal * rng.choice([.03, .05, .1]) / 1000) * 1000)
        if rng.random() < .25: mn = mn + 0.45
        ins = rng.choice([0, 0, 0, 1500]) if tipo == 'loan' else 0
        base.append(dict(id='d%d' % k, onb=False, name=NOMBRES[k], type=tipo, balance=bal, apr=apr, min=mn, due=15, ins=ins))
    bud = sum(int(M.minimo_visible(d, d['balance'])) for d in base) + rng.choice([0, 0, 5000, 20000, 60000, 150000])
    r = M.simular(base, bud, met); partes = r['pagos'][0] if r['pagos'] else {}
    hoy = [dict(d) for d in base]; ps = []; cent = []
    # una o dos deudas (no compras a cuotas) quedan con céntimos
    cand = [k for k, d in enumerate(base) if d['type'] != 'cuotas']; rng.shuffle(cand); elegidas = set(cand[:rng.choice([1, 1, 2])])
    for k, d in enumerate(base):
        it = M.interes(d['balance'], d['apr']); debe = D(str(d['balance'])) + it + d['ins']; parte = partes.get(k, D(0))
        if k in elegidas:
            if MODO == 'cero':
                if debe == debe.to_integral_value(): continue   # sin céntimos que dejar (por ejemplo al 0 %)
                tot = piso(debe); cap = D(tot) - it - d['ins']; hoy[k]['balance'] = float(D(str(d['balance'])) - cap)
                ps.append(dict(id='p%d' % len(ps), debt=d['id'], date='2026-10-05', total=tot, interest=float(it), ins=d['ins'], extra=False)); cent.append(k); continue
            else:   # sinpago: anotada con céntimos, o le quedaron por plata extra (sin pago normal este mes)
                f = rng.choice([0.2, 0.35, 0.5, 0.8])
                if rng.random() < .5: hoy[k]['balance'] = f
                else:
                    hoy[k]['balance'] = f; ps.append(dict(id='p%d' % len(ps), debt=d['id'], date='2026-10-08', total=int(d['balance']), interest=0, ins=0, extra=True))
                cent.append(k); continue
        modo = rng.choice(['nada', 'nada', 'medias', 'justo', 'justo', 'demas', 'entera'])
        tot = {'nada': None, 'medias': r0(parte / 2), 'justo': r0(parte), 'demas': r0(min(debe, parte + rng.choice([5000, 20000, 80000]))), 'entera': r0(debe)}[modo]
        if tot and tot > 0:
            tot = min(tot, r0(debe)); cap = max(D(0), D(tot) - it - d['ins'])
            hoy[k]['balance'] = float(max(D(0), D(str(d['balance'])) - cap)); ps.append(dict(id='p%d' % len(ps), debt=d['id'], date='2026-10-05', total=tot, interest=float(it), ins=d['ins'], extra=False))
        if rng.random() < .15 and hoy[k]['balance'] > 1:
            x = min(hoy[k]['balance'], rng.choice([10000, 30000])); hoy[k]['balance'] -= x; ps.append(dict(id='p%d' % len(ps), debt=d['id'], date='2026-10-08', total=x, interest=0, ins=0, extra=True))
        if rng.random() < .2: ps.append(dict(id='p%d' % len(ps), debt=d['id'], date='2026-09-20', total=d['min'], interest=0, ins=0, extra=False))
    monto = rng.choice([1000, 15000, 60000, 300000])
    if MODO == 'cero':   # v2: también las que quedaron con céntimos por redondear un pago entero (no solo las elegidas)
        cent = [k for k, d in enumerate(hoy) if 0 < d['balance'] < 1 and any(p['debt'] == d['id'] and not p['extra'] and p['date'].startswith(YM) for p in ps)]
    return dict(hoy=hoy, ps=ps, bud=bud, met=met, monto=monto, cent=cent)

def estado(hoy, c, lang):
    return {'lang': lang, 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 900000, 'hours': 173, 'essentials': 400000, 'payday': 30, 'budget': c['bud'], 'method': c['met'],
            'planDone': True, 'debts': hoy, 'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'aguinaldo': 0, 'payments': c['ps'], 'toured': True, 'tips': {'today': True, 'debts': True, 'money': True, 'progress': True}}
JS_PASO = "n=>{closeSheet(true);wiz=null;wizOpen();for(let k=0;k<12&&wiz&&wiz.step<n;k++){const s=wiz.step;if(s===4){const c=document.querySelector('.wiz [data-action=wiz-choose][data-m='+S.method+']')||document.querySelector('.wiz [data-action=wiz-choose]');if(c)c.click();}else wizNext();if(!wiz||wiz.step===s)break;}return wiz&&wiz.step}"
TXT = "s=>{const e=document.querySelector(s);return e?e.innerText.replace(/\\s+/g,' ').trim():null}"

async def leer(b, base, key, st, monto):
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica'); pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.clock.install(time=HOY + 'T10:00:00-06:00'); await pg.goto(base + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [key, json.dumps(st)]); await pg.goto(base + '/index.html'); await pg.wait_for_timeout(450)
    out = {}
    # Hoy: «Me cayó plata extra»
    await pg.click('#nav [data-tab=today]'); await pg.wait_for_timeout(250)
    out['hoy'] = await pg.evaluate(TXT, '#view')
    btn = await pg.query_selector('#view [data-action=extra]'); out['extra_btn'] = btn is not None; out['extra_sel'] = None; out['extra_tip'] = None
    if btn:
        await pg.evaluate("()=>shExtra()"); await pg.wait_for_timeout(300)
        out['extra_sel'] = await pg.evaluate("()=>{const s=document.querySelector('#xDebt');return s&&s.selectedOptions[0]?s.selectedOptions[0].textContent.trim():null}")
        out['extra_tip'] = await pg.evaluate("()=>{const e=document.querySelector('#sheet .hint:last-of-type');return e?e.innerText.replace(/\\s+/g,' ').trim():null}")
        await pg.evaluate("()=>closeSheet(true)"); await pg.wait_for_timeout(150)
    # Deudas: Tu plan, ¿Por qué este orden?, ¿Y si…?
    await pg.click('#nav [data-tab=debts]'); await pg.wait_for_timeout(300)
    out['tp'] = await pg.evaluate(TXT, '#planCard') or ''
    await pg.evaluate("()=>shWhy()"); await pg.wait_for_timeout(200); out['why'] = await pg.evaluate(TXT, '#sheet'); await pg.evaluate("()=>closeSheet(true)"); await pg.wait_for_timeout(150)
    out['ysi'] = None; out['chips'] = None
    if await pg.query_selector('#planCard [data-action=whatif], #view .rc-acciones [data-action=whatif]'):
        await pg.click('#planCard [data-action=whatif], #view .rc-acciones [data-action=whatif]'); await pg.wait_for_timeout(300)
        out['chips'] = await pg.evaluate("()=>[...document.querySelectorAll('#sheet [data-action=whatif][data-k]')].map(b=>b.dataset.k+(b.classList.contains('on')?'*':''))")
        if any(x.startswith('extra') for x in out['chips']) and await pg.query_selector('#wAmt'):
            await pg.fill('#wAmt', str(monto)); await pg.wait_for_timeout(220); out['ysi'] = await pg.evaluate(TXT, '#wRes')
        await pg.evaluate("()=>closeSheet(true)"); await pg.wait_for_timeout(150)
    # Armá tu plan: paso 4 y paso 5
    s4 = await pg.evaluate(JS_PASO, 4); await pg.wait_for_timeout(250); out['p4'] = await pg.evaluate(TXT, '.wiz') if s4 == 4 else None
    s5 = await pg.evaluate(JS_PASO, 5); await pg.wait_for_timeout(250)
    out['p5'] = await pg.evaluate("()=>{const e=document.querySelector('.wz-starts .wz-v');return e?e.textContent.replace(/\\s+/g,' ').trim():null}") if s5 == 5 else None
    out['p5txt'] = await pg.evaluate(TXT, '.wiz') if s5 == 5 else None
    out['pasos'] = [s4, s5]; out['errs'] = errs; await ctx.close(); return out

def en_orden(txt):
    if not txt: return []
    pos = sorted((m.start(), n) for n in NOMBRES for m in re.finditer(re.escape(n), txt)); return [n for _, n in pos]
def lo_de_mas(tp):
    ms = [x for x in re.finditer(r'(?:Lo de más va a|What you add on top goes to) (.+?)\. ', (tp or '') + ' ') if x.group(1) not in ('one debt at a time', 'una sola deuda a la vez')]
    return re.split(r' y | and |, ', ms[-1].group(1)) if ms else []
def sin_numeros(t): return re.sub(r'₡-?[\d,.]+|\d+', '#', t or '')

LUGARES = [('lo de más', lambda o: lo_de_mas(o['tp'])), ('¿Y si…?', lambda o: en_orden(o['ysi'])), ('paso 4', lambda o: en_orden(o['p4'])),
           ('paso 5 «Empezás por»', lambda o: [o['p5']] if o['p5'] else []), ('«Me cayó plata extra» marcada', lambda o: [o['extra_sel']] if o['extra_sel'] else []),
           ('«Me cayó plata extra» texto', lambda o: en_orden(o['extra_tip'])), ('¿Por qué este orden?', lambda o: en_orden(o['why']))]

async def main():
    rng = random.Random(int(os.environ.get('SEMILLA', '1'))); N = int(os.environ.get('N', '150')); SOLO = {int(x) for x in os.environ.get('SOLO', '').split(',') if x}
    b1, k1 = servir(APP); b2, k2 = servir(APP2) if APP2 else (b1, k1)
    cuenta = dict(casos=0, fallas=0, sin_centimos=0, boton_distinto=0, texto_distinto=0, nombra_centimos=0, por_lugar={}); fallas = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        for k in range(N):
            c = generar(rng)
            if SOLO and k not in SOLO: continue
            if not c['cent']: cuenta['sin_centimos'] += 1; continue
            lang = 'en' if k % 5 == 4 else 'es'
            A = estado(c['hoy'], c, lang)
            if MODO == 'cero':
                hoy0 = [dict(d, balance=0.0) if i in c['cent'] else dict(d) for i, d in enumerate(c['hoy'])]; B = estado(hoy0, c, lang); oa = await leer(b, b1, k1, A, c['monto']); ob = await leer(b, b1, k1, B, c['monto'])
            else:
                oa = await leer(b, b1, k1, A, c['monto']); ob = await leer(b, b2, k2, A, c['monto'])
            cuenta['casos'] += 1; f = []; cents = [c['hoy'][i]['name'] for i in c['cent']]
            vivas0 = sum(1 for i, d in enumerate(c['hoy']) if i not in c['cent'] and d['balance'] > 0 and d['type'] != 'cuotas')   # v2: deudas con saldo que reciben lo de más (sin céntimos ni compras a cuotas)
            una = []   # diferencias porque con ₡0 queda una sola deuda (o ninguna): la app cambia de modo; se cuentan aparte
            for lugar, fn in LUGARES:
                xa, xb = fn(oa), fn(ob)
                if xa != xb:
                    msg = f'{lugar}: {xa} y {"con ₡0" if MODO == "cero" else "APP2"} {xb}'
                    if MODO == 'cero' and vivas0 <= 1: una.append(msg)
                    else: f.append(msg); cuenta['por_lugar'][lugar] = cuenta['por_lugar'].get(lugar, 0) + 1
                if MODO == 'cero' and any(n in xa for n in cents): f.append(f'[8e.7] {lugar} nombra {[n for n in cents if n in xa]}, pagada con céntimos'); cuenta['nombra_centimos'] += 1
            if oa['extra_btn'] != ob['extra_btn']: (una if MODO == 'cero' and vivas0 < 1 else f).append(f'el botón «Me cayó plata extra» {"sale" if oa["extra_btn"] else "no sale"} y {"con ₡0" if MODO == "cero" else "APP2"} {"sale" if ob["extra_btn"] else "no sale"}'); cuenta['boton_distinto'] += 1
            if [x.rstrip('*') for x in (oa['chips'] or [])] != [x.rstrip('*') for x in (ob['chips'] or [])]: (una if MODO == 'cero' and vivas0 < 1 else f).append(f'¿Y si…? botones {oa["chips"]} y {ob["chips"]}')
            nota = []
            for campo in ('tp', 'ysi', 'p5txt', 'hoy'):
                if sin_numeros(oa[campo]) != sin_numeros(ob[campo]): nota.append(campo)
            if nota: cuenta['texto_distinto'] += 1
            if oa['errs'] or ob['errs']: f.append(f'errores: {oa["errs"][:1]} {ob["errs"][:1]}')
            if oa['pasos'] != ob['pasos']: (una if MODO == 'cero' and vivas0 <= 1 else f).append(f'pasos {oa["pasos"]} {ob["pasos"]}')
            if oa['pasos'][1] != 5: f.append(f'no llegó al paso 5 {oa["pasos"]}')
            if una: cuenta['una_deuda'] = cuenta.get('una_deuda', 0) + 1
            out = dict(k=k, lang=lang, met=c['met'], bud=c['bud'], monto=c['monto'], cent=cents, saldos={d['name']: d['balance'] for d in c['hoy']}, texto_distinto=nota, fallas=f, una_deuda=una, vivas0=vivas0,
                       a=dict(va=lo_de_mas(oa['tp']), p5=oa['p5'], extra=oa['extra_sel'], ysi=(oa['ysi'] or '')[:160]), b=dict(va=lo_de_mas(ob['tp']), p5=ob['p5'], extra=ob['extra_sel'], ysi=(ob['ysi'] or '')[:160]))
            if f or una: fallas.append(dict(out, est=c, la=oa, lb=ob))
            if f: cuenta['fallas'] += 1
            print(json.dumps(out, ensure_ascii=False), flush=True)
        await b.close()
    json.dump(fallas, open(os.environ.get('FALLAS', '/dev/null'), 'w'), ensure_ascii=False, indent=1, default=str)
    print('RESUMEN', json.dumps(cuenta, ensure_ascii=False))
asyncio.run(main())
