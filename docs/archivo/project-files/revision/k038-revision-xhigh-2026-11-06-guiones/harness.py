"""Revisión K038 (independiente). Genera estados con la propia app (v7.105: payCommit, la función de «Ya pagué») y los lee en la v7.105 y en C2.
Uso: python harness.py SALIDA.jsonl N [trabajadores] [semilla]
Familias por índice: R (realista con céntimos), N (sin céntimos), F (realista + pagos con fecha futura, como de otro teléfono).
"""
import asyncio, functools, json, os, random, socket, sys, threading, time, multiprocessing as mp_
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler

AQUI = os.path.dirname(os.path.abspath(__file__))
CHROME = '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
KEY = 'homecoming.v7.proto'
GEN = open(os.path.join(AQUI, 'gen.js'), encoding='utf-8').read()
LEER = open(os.path.join(AQUI, 'leer.js'), encoding='utf-8').read()
SEED_RANDOM = "(()=>{let s=4242;Math.random=()=>{s=(s*1103515245+12345)%2147483648;return s/2147483648;};})()"
CARGAR = "([k,j])=>{try{closeSheet(true)}catch(e){};localStorage.clear();localStorage.setItem(k,j);load();tab='today';render(true);return 1;}"
VERS = {'base': os.path.join(AQUI, 'base'), 'c2': os.environ.get('RK_C2DIR', os.path.join(AQUI, 'c2'))}


def servir(d):
    class H(SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    s = socket.socket(); s.bind(('127.0.0.1', 0)); port = s.getsockname()[1]; s.close()
    srv = ThreadingHTTPServer(('127.0.0.1', port), functools.partial(H, directory=d))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f'http://127.0.0.1:{port}'


def dias(rng):
    y, m = rng.choice([(2026, 10), (2026, 11), (2026, 12), (2027, 2)])
    dim = {10: 31, 11: 30, 12: 31, 2: 28}[m]
    d = rng.choice([1, 2, 15, 16, dim, dim - 1] + list(range(1, dim + 1)))
    return f'{y}-{m:02d}-{d:02d}'


async def abrir(br, url, errs, tag):
    ctx = await br.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica', reduced_motion='reduce', locale='es-CR')
    await ctx.add_init_script(SEED_RANDOM)
    pg = await ctx.new_page()
    pg.on('pageerror', lambda e: errs.append((tag, 'pageerror ' + str(e)[:200])))
    pg.on('console', lambda m: errs.append((tag, 'console ' + m.text[:200])) if m.type == 'error' and '404' not in m.text and 'favicon' not in m.text else None)
    await pg.clock.set_fixed_time('2026-10-28T10:00:00-06:00')
    await pg.goto(url + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>localStorage.setItem(k,v)", [KEY, json.dumps({'lang': 'es', 'onboarded': True, 'nameAsked': True, 'debts': [], 'payments': [], 'salary': 0, 'essentials': 0, 'budget': 0, 'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'planDone': True, 'toured': True})])
    await pg.goto(url + '/index.html')
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await pg.wait_for_timeout(300)
    return pg


async def trabajar(casos, salida):
    from playwright.async_api import async_playwright
    errs = []
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CHROME)
        urls = {k: servir(v) for k, v in VERS.items()}
        g = await abrir(br, urls['base'], errs, 'gen')
        pgs = {k: await abrir(br, urls[k], errs, k) for k in VERS}
        with open(salida, 'w', encoding='utf-8') as f:
            for c in casos:
                hoy = c['hoy']
                n0 = len(errs)
                try:
                    await g.clock.set_fixed_time(hoy + 'T10:00:00-06:00')
                    await g.evaluate(SEED_RANDOM)
                    G = await g.evaluate(GEN, [c['seed'], c['fam'], hoy, KEY])
                    await g.wait_for_timeout(5)
                except Exception as ex:
                    f.write(json.dumps({'i': c['i'], 'genErr': str(ex)[:300]}) + '\n'); continue
                rec = {'i': c['i'], 'fam': c['fam'], 'hoy': hoy, 'seed': c['seed'], 'st': G['st'], 'log': G['log']}
                for k, pg in pgs.items():
                    try:
                        await pg.clock.set_fixed_time(hoy + 'T10:00:00-06:00')
                        await pg.evaluate(SEED_RANDOM)
                        await pg.evaluate(CARGAR, [KEY, G['st']])
                        await pg.evaluate(SEED_RANDOM)
                        rec[k] = await pg.evaluate(LEER)
                    except Exception as ex:
                        rec[k] = {'err': str(ex)[:300]}
                rec['errs'] = errs[n0:n0 + 6]
                f.write(json.dumps(rec, ensure_ascii=False) + '\n')
        await br.close()
    return len(errs)


def _run(a):
    return asyncio.run(trabajar(*a))


def main():
    salida, n = sys.argv[1], int(sys.argv[2])
    W = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    semilla = int(sys.argv[4]) if len(sys.argv) > 4 else 2611
    rng = random.Random(semilla)
    casos = []
    for i in range(n):
        r = rng.random()
        fam = 'R' if r < .70 else 'N' if r < .85 else 'F'
        casos.append({'i': i, 'fam': fam, 'hoy': dias(rng), 'seed': rng.randrange(1, 2**31)})
    parts = [casos[k::W] for k in range(W)]
    t0 = time.time()
    with mp_.Pool(W) as pool:
        res = pool.map(_run, [(parts[k], f'{salida}.{k}') for k in range(W)])
    with open(salida, 'w', encoding='utf-8') as f:
        for k in range(W):
            f.write(open(f'{salida}.{k}', encoding='utf-8').read()); os.remove(f'{salida}.{k}')
    print(json.dumps({'casos': n, 'seg': round(time.time() - t0), 'errores': res}))


if __name__ == '__main__':
    main()
