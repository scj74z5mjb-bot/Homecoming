# PM · barrido al azar con pagos a medias con céntimos: el final del mes 1 de la app (monthEnd) contra el modelo de App (m6bh3v) y el arreglado (fix).
# Sin deudas quitadas; ninguna deuda queda con menos de ₡1 (DEUDA_EN_CERO no está en el modelo). Uso: CHROME=... APP=... N=80 SEMILLA=5 python3 barrido_pm.py
import asyncio, os, sys, json, random
from decimal import Decimal as D
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import casos as K, sonda_pm as SP
from playwright.async_api import async_playwright
NOM = ['Tarjeta Roja', 'Banco Azul', 'Moto Verde']
def generar(rng):
    n = rng.choice([2, 2, 3]); ds = []
    for k in range(n):
        tipo = rng.choice(['card', 'loan']); bal = rng.randrange(40, 500) * 1000; apr = rng.choice([12, 18, 24, 30, 36])
        mn = max(5000, round(bal * rng.choice([.03, .05]) / 1000) * 1000) + rng.choice([0, 0, .30, .45, .90]); ins = rng.choice([0, 0, 1500]) if tipo == 'loan' else 0
        ds.append(K.deuda(k, NOM[k], tipo, bal, apr, mn, ins))
    bud = sum(int(K.FIX.minimo_visible(d, d['balance'])) for d in ds) + rng.choice([0, 0, 3000, 20000])
    met = rng.choice(['snowball', 'avalanche'])
    pt = K.FIX.partes_mes(K.FIX.base_f1(ds, [], K.YM), bud, met) or [D(0)] * n
    pagos = {}
    for k, d in enumerate(ds):
        modo = rng.choice(['nada', 'medias', 'medias', 'casi', 'justo'])
        if modo == 'nada': continue
        base = {'medias': int(pt[k]) // 2, 'casi': int(pt[k]) - 1, 'justo': int(pt[k]) - 1}[modo]
        pagos[k] = float(D(base) + D(rng.choice([50, 50, 75, 99, 10, 40])) / 100)
    return K.armar(ds, pagos, bud, met)
async def main():
    base, key, carpeta = SP.servir(); rng = random.Random(int(os.environ.get('SEMILLA', '5'))); N = int(os.environ.get('N', '80'))
    cuenta = dict(estados=0, app_igual_fix=0, app_igual_viejo_v=0, fix_distinto_de_viejo_v=0); difs = []
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(executable_path=os.environ['CHROME'])
            ctx = await b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica'); pg = await ctx.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            await pg.clock.install(time=K.HOY + 'T10:00:00-06:00')
            for k in range(N):
                st = generar(rng)
                if any(0 < d['balance'] < 1 for d in st['debts']): continue
                await pg.goto(base + '/manifest.webmanifest'); await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [key, json.dumps(st)])
                await pg.goto(base + '/index.html'); await pg.wait_for_timeout(300)
                fa = await pg.evaluate("()=>{const g=goneSum(S.debts,S.budget),E=f5Base(S.debts,S.budget,S.method,g),me=monthEnd(S.debts,S.budget,S.method,undefined,E,g);return me?me.bal:null}")
                if fa is None: continue
                fa = [str(D(str(x)).quantize(D('0.01'))) for x in fa]
                fv = [str(D(x).quantize(D('0.01'))) for x in K.modelo(K.VIEJO_V, st)['fin']]; ff = [str(D(x).quantize(D('0.01'))) for x in K.modelo(K.FIX, st)['fin']]
                cuenta['estados'] += 1; cuenta['app_igual_fix'] += fa == ff; cuenta['app_igual_viejo_v'] += fa == fv; cuenta['fix_distinto_de_viejo_v'] += ff != fv
                if fa != ff: difs.append(dict(k=k, app=fa, fix=ff, viejo_v=fv, est=st))
            await b.close()
    finally:
        import shutil; shutil.rmtree(carpeta, ignore_errors=True)
    print(json.dumps(dict(cuenta=cuenta, errs=errs[:3], difs=difs[:4]), ensure_ascii=False))
asyncio.run(main())
