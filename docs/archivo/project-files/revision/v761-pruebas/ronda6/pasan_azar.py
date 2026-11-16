# Prueba del revisor, ronda 6 (16 oct): la cajita «{name} queda en cero en {mes} · {min} pasan a {next}» del paso 5, en dos versiones de la app (APP y APP2) con los
# mismos estados. Cuenta los casos donde la misma deuda cae primero y el monto cambia, y los clasifica: ¿el monto de APP es el de este mes (su fila) y el de APP2 el del plan?
# Estados: SESGO=sobre (una deuda que no es la del mes paga de más con «Ya pagué» y queda más chica que la del mes), SESGO=extra (lo mismo con plata extra), o los de nombres.py.
# Uso: CHROME=... APP=... APP2=... N=150 SEMILLA=1 SESGO=sobre python3 pasan_azar.py
import os, sys, random, json, re, asyncio, shutil, tempfile, functools, threading
from decimal import Decimal as D
sys.argv = sys.argv[:1]
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'nombres.py'); G = {'__file__': _p, '__name__': 'nom'}
exec(compile(open(_p, encoding='utf8').read().replace('asyncio.run(main())', ''), _p, 'exec'), G)
M = G['M']; r0 = G['r0']; async_playwright = G['async_playwright']
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
def servir(app):
    carpeta = tempfile.mkdtemp(prefix='pas-'); shutil.copytree(os.path.dirname(app), carpeta, dirs_exist_ok=True); shutil.copyfile(app, os.path.join(carpeta, 'index.html'))
    class H(SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    while True:
        port = random.randint(20000, 60000)
        try: srv = ThreadingHTTPServer(('127.0.0.1', port), functools.partial(H, directory=carpeta)); break
        except OSError: continue
    threading.Thread(target=srv.serve_forever, daemon=True).start(); return f'http://127.0.0.1:{port}', re.search(r"const KEY='([^']+)'", open(app, encoding='utf8').read()).group(1)

def generar_sesgo(rng, modo):
    n = rng.choice([2, 3, 3]); met = rng.choice(['snowball', 'snowball', 'avalanche']); apr0 = rng.choice([18, 24, 30, 36]); base = []
    for k in range(n):
        bal = rng.randrange(30, 120) * 1000 if k == 0 else rng.randrange(50, 300) * 1000
        apr = apr0 if met == 'avalanche' else rng.choice([12, 18, 24, 30, 36]); mn = max(5000, round(bal * rng.choice([.03, .05, .1]) / 1000) * 1000)
        base.append(dict(id='d%d' % k, onb=False, name=G['NOMBRES'][k], type=rng.choice(['card', 'loan']), balance=bal, apr=apr, min=mn, due=15, ins=0))
    bud = sum(int(M.minimo_visible(d, d['balance'])) for d in base) + rng.choice([5000, 20000, 40000])
    r = M.simular(base, bud, met); partes = r['pagos'][0] if r['pagos'] else {}; o = M.orden(base, [D(str(d['balance'])) for d in base], met)
    meta = o[0]; otras = [i for i in range(n) if i != meta]; j = rng.choice(otras)
    hoy = [dict(d) for d in base]; ps = []
    # la deuda j queda más chica que la meta: pago de más (F5 A) o plata extra
    objetivo = D(str(base[meta]['balance'])) - rng.choice([2000, 10000, 25000]); x = D(str(base[j]['balance'])) - objetivo
    if x <= 0 or objetivo <= 1000: return None
    it = M.interes(base[j]['balance'], base[j]['apr']); parte = partes.get(j, D(0))
    if modo == 'sobre':
        tot = r0(parte + x); cap = max(D(0), D(tot) - it); hoy[j]['balance'] = float(max(D(0), D(str(base[j]['balance'])) - cap))
        ps.append(dict(id='p0', debt=base[j]['id'], date='2026-10-05', total=tot, interest=float(it), ins=0, extra=False))
    else:
        tot = r0(parte); cap = max(D(0), D(tot) - it); hoy[j]['balance'] = float(max(D(0), D(str(base[j]['balance'])) - cap - x))
        ps.append(dict(id='p0', debt=base[j]['id'], date='2026-10-05', total=tot, interest=float(it), ins=0, extra=False)); ps.append(dict(id='p1', debt=base[j]['id'], date='2026-10-08', total=r0(x), interest=0, ins=0, extra=True))
    return dict(hoy=hoy, ps=ps, bud=bud, met=met, monto=1000)

async def leer(b, base, key, c):
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica'); pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.clock.install(time=G['HOY'] + 'T10:00:00-06:00'); await pg.goto(base + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [key, json.dumps(G['estado'](c, 'es'))]); await pg.goto(base + '/index.html'); await pg.wait_for_timeout(400)
    await pg.evaluate(G['JS_PASO'], 5); await pg.wait_for_timeout(250)
    z = await pg.evaluate("()=>{const e=document.querySelector('.wz-zero');return e?e.innerText.replace(/\\s+/g,' ').trim():null}")
    filas = await pg.evaluate("()=>monthPayments().map(x=>[x.d.name,x.amount,!!x.paid,x.part||0])")
    await ctx.close(); return z, filas, errs

async def main():
    rng = random.Random(int(os.environ.get('SEMILLA', '1'))); N = int(os.environ.get('N', '150')); modo = os.environ.get('SESGO', 'sobre')
    A = servir(os.path.abspath(os.environ['APP'])); B = servir(os.path.abspath(os.environ['APP2'])); cuenta = dict(casos=0, con_cajita=0, monto_distinto=0)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        for k in range(N):
            c = G['generar'](rng) if modo == 'nom' else generar_sesgo(rng, modo)
            if c is None: continue
            za, fa, ea = await leer(b, *A, c); zb, fb, eb = await leer(b, *B, c); cuenta['casos'] += 1
            ma = re.match(r'(.+?) queda en cero en (.+?)₡([\d,]+) pasan a (.+)$', za or ''); mb = re.match(r'(.+?) queda en cero en (.+?)₡([\d,]+) pasan a (.+)$', zb or '')
            out = dict(k=k, met=c['met'], app=za, app2=zb, err=ea + eb)
            if ma: cuenta['con_cajita'] += 1
            if ma and mb and ma.group(1) == mb.group(1) and ma.group(3) != mb.group(3):
                cuenta['monto_distinto'] += 1; amt = int(ma.group(3).replace(',', '')); fila = next((x for x in fa if x[0] == ma.group(1)), None)
                out['clase'] = 'APP_menos' if int(mb.group(3).replace(',', '')) > amt else 'APP_mas'; cuenta[out['clase']] = cuenta.get(out['clase'], 0) + 1; out['filas'] = fa; out['est'] = c
            print(json.dumps(out, ensure_ascii=False, default=str), flush=True)
        await b.close()
    print('RESUMEN', json.dumps(cuenta))
asyncio.run(main())
