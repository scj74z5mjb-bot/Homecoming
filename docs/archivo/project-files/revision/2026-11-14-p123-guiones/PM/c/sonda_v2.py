# PM · sonda: «Pago a medias» con céntimos (spec 6bh.3, texto final) en la app y en los modelos.
# Abre cada estado de casos.py en la app real (index.html) y en una copia con la línea de 6bh.3 cambiada a la regla vieja (sinc.html:
# pend = máx(0, parte − lo pagado al colón), sin c ni «lo que falta para terminarla»). Compara con el modelo viejo (rev761, m6bh3), el de App (m6bh3v) y el arreglado (fix).
# Lee: la fila de «Pagos de este mes» (shMonth: «Faltan …»), el final del mes 1 (monthEnd), «Terminás» y «Lo de más va a» de Tu plan (texto en pantalla).
# Uso: CHROME=... APP=.../app/index.html python3 sonda_pm.py   (SOLO=medio,borde)
import asyncio, os, sys, json, re, random, threading, functools, shutil, tempfile
from decimal import Decimal as D
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import casos_v2 as K

APP = os.path.abspath(os.environ['APP']); SINC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sinc.html')
def servir():
    carpeta = tempfile.mkdtemp(prefix='pm-', dir=os.path.dirname(os.path.abspath(__file__))); shutil.copytree(os.path.dirname(APP), carpeta, dirs_exist_ok=True)
    shutil.copyfile(APP, os.path.join(carpeta, 'index.html')); shutil.copyfile(SINC, os.path.join(carpeta, 'sinc.html'))
    class H(SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    while True:
        port = random.randint(20000, 60000)
        try: srv = ThreadingHTTPServer(('127.0.0.1', port), functools.partial(H, directory=carpeta)); break
        except OSError: continue
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    key = None
    with open(APP, encoding='utf8') as fh:
        for linea in fh:
            m = re.search(r"const KEY='([^']+)'", linea)
            if m: key = m.group(1); break
    return f'http://127.0.0.1:{port}', key, carpeta

JS = """()=>{const mp=monthPayments(),g=goneSum(S.debts,S.budget),E=f5Base(S.debts,S.budget,S.method,g),me=monthEnd(S.debts,S.budget,S.method,undefined,E,g),
 P=simulate(S.debts,S.budget,S.method),Q=planEndQ(S.debts,S.budget,S.method,P,mp);
 return {filas:mp.map(x=>({n:x.d.name,amount:x.amount,part:x.part,paid:!!x.paid,plan:x.plan})),fin:me?me.bal:null,m:Q.m,sh:Q.sh,q:Q.q,more:moreTo(S.debts,S.budget,S.method).map(i=>S.debts[i].name)}}"""
TXT = "s=>{const e=document.querySelector(s);return e?e.innerText.replace(/\\s+/g,' ').trim():null}"

async def leer(b, base, key, st, pagina):
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica'); pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.clock.install(time=K.HOY + 'T10:00:00-06:00'); await pg.goto(base + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [key, json.dumps(st)]); await pg.goto(base + '/' + pagina); await pg.wait_for_timeout(500)
    o = await pg.evaluate(JS)
    await pg.evaluate("()=>{closeSheet(true);shMonth()}"); await pg.wait_for_timeout(250); o['hoja'] = await pg.evaluate(TXT, '#sheet')
    await pg.evaluate("()=>closeSheet(true)"); await pg.wait_for_timeout(150)
    await pg.click('#nav [data-tab=debts]'); await pg.wait_for_timeout(350); o['tuplan'] = await pg.evaluate(TXT, '#planCard') or ''
    o['errs'] = errs; await ctx.close(); return o

def meses_tuplan(tp):
    if re.search(r'Terminás todo este mes\.', tp): return 0
    if re.search(r'Terminás todo en 1 mes\.', tp): return 1
    n = re.search(r'Terminás todo en unos (\d+) meses\.', tp); return int(n.group(1)) if n else None
def lo_de_mas(tp):
    m = re.search(r'Lo de más va a (.+?)\.(?: |$)', tp)
    return [x.strip() for x in re.split(r',| y ', m.group(1)) if x.strip()] if m else None
def faltan(hoja, nombre):
    m = re.search(re.escape(nombre) + r'.*?₡([\d,]+) (Faltan ₡([\d,]+)|Por pagar|✓)', hoja or '')
    return None if not m else (m.group(2) if m.group(3) is None else 'Faltan ' + m.group(3))

async def main():
    base, key, carpeta = servir(); SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]; res = {}
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(executable_path=os.environ['CHROME'])
            for nombre, st in K.casos().items():
                if SOLO and nombre not in SOLO: continue
                app = await leer(b, base, key, st, 'index.html'); sinc = await leer(b, base, key, st, 'sinc.html')
                mod = {n: K.modelo(M, st) for n, M in [('viejo', K.VIEJO), ('viejo_v', K.VIEJO_V), ('fix', K.FIX)]}
                res[nombre] = dict(app=app, sinc=sinc, modelo=mod)
            await b.close()
    finally:
        shutil.rmtree(carpeta, ignore_errors=True)
    # comparación: app ↔ fix y sinc ↔ viejo; y que cada lado dé el resultado contrario con el otro
    out = {}
    for nombre, r in res.items():
        def lado(a):
            return dict(fin=[str(D(str(x)).quantize(D('0.01'))) for x in a['fin']] if a['fin'] else None, meses_tuplan=meses_tuplan(a['tuplan']), m=a['m'], sh=a['sh'], q=a['q'],
                        lo_de_mas=lo_de_mas(a['tuplan']), more=a['more'], filas=a['filas'], faltan={d['name']: faltan(a['hoja'], d['name']) for d in K.casos()[nombre]['debts']}, errs=a['errs'])
        A, Sx = lado(r['app']), lado(r['sinc']); Mo = r['modelo']
        def cmp(a, m):
            fin_ok = a['fin'] == [str(D(x).quantize(D('0.01'))) for x in m['fin']]
            ter_ok = a['meses_tuplan'] == max(0, m['terminas'] - 1)       # 6bl.3: meses de calendario = N − 1
            nom_ok = (a['lo_de_mas'] or []) == m['nombres']
            return dict(fin=fin_ok, terminas=ter_ok, nombres=nom_ok)
        out[nombre] = dict(app=A, sinc=Sx, modelo=Mo, app_vs_fix=cmp(A, Mo['fix']), app_vs_viejo=cmp(A, Mo['viejo']), app_vs_viejo_v=cmp(A, Mo['viejo_v']),
                           sinc_vs_viejo=cmp(Sx, Mo['viejo']), sinc_vs_fix=cmp(Sx, Mo['fix']))
    print(json.dumps(out, ensure_ascii=False, indent=1))
    # LADO=viejo: la prueba al revés (la app real contra el modelo de rev761 sin el arreglo, y la copia sin c contra el modelo arreglado): tiene que fallar
    ka, kb = ('app_vs_viejo', 'sinc_vs_fix') if os.environ.get('LADO') == 'viejo' else ('app_vs_fix', 'sinc_vs_viejo')
    fallas = [f'{n}: {ka} {o[ka]}' for n, o in out.items() if not all(o[ka].values())] + \
             [f'{n}: {kb} {o[kb]}' for n, o in out.items() if not all(o[kb].values())] + \
             [f'{n}: errores de consola {o["app"]["errs"] + o["sinc"]["errs"]}' for n, o in out.items() if o['app']['errs'] or o['sinc']['errs']]
    print('RESUMEN', json.dumps(dict(casos=len(out), fallas=fallas), ensure_ascii=False))
    assert not fallas, fallas

if __name__ == "__main__": asyncio.run(main())
