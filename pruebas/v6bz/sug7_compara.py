"""v6bz/sug7_compara.py · spec 6bz.7: savSug() de la app contra la referencia independiente sug7_ref.py (otro modelo, desde el spec).
Pone estados al azar en la app (lo básico, ahorro, ahorro al mes, lo que te llega, moneda), lee D de la app (freeCash() + la parte de ahorro)
y compara monto, renglón, escalón, n y mes con la referencia. Reloj de la app fijo en noviembre de 2026. Uso: python v6bz/sug7_compara.py [carpeta-app] (N=2000)."""
import os, sys, json, random, http.server, threading, functools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sug7_ref import sugerencia
from playwright.sync_api import sync_playwright
APP = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), '..', '..', 'app'))
N = int(os.environ.get('N', 2000)); rnd = random.Random(67)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
H = functools.partial(Q, directory=APP)
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
def caso():
    cur = rnd.choice(['₡'] * 4 + ['$'])
    k = 1 if cur == '₡' else 1 / 500
    e = round(rnd.choice([0] + [rnd.uniform(50000, 2500000)] * 9) * k, rnd.choice([0, 0, 2]))
    st = [e * 12 / 52, e, 2 * e, 3 * e]
    f = rnd.choice([0, rnd.uniform(0, 3.3 * e), rnd.choice(st) + rnd.choice([-0.01, 0, 0.01, -1, 1, -1000 * k])])
    f = max(0, round(f, 2))
    sal = round(rnd.uniform(0.6, 2.5) * max(e, 300000 * k), 0)
    m = rnd.choice([0, 0, round(rnd.uniform(0, 150000) * k), round(rnd.uniform(0, 500000) * k)])
    return dict(cur=cur, e=e, f=f, m=m, sal=sal)
CASOS = [caso() for _ in range(N)]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get('CHROME', '/opt/pw-browsers/chromium'))
    ctx = b.new_context(service_workers='block')
    ctx.add_init_script("(()=>{const T=new Date(2026,10,6,12,0,0).getTime(),R=Date;class D extends R{constructor(...a){super(...(a.length?a:[T]))}static now(){return T}};window.Date=D})()")
    pg = ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(f'http://127.0.0.1:{srv.server_port}/index.html'); pg.wait_for_timeout(1500)
    pg.evaluate("()=>{loadDemo('small');S.toured=true;save(true)}")
    MES = pg.evaluate("()=>{S.lang='es';return t('months_abbr').split(',')}")
    res = pg.evaluate("""(cs)=>cs.map(c=>{S.cur=c.cur;S.essentials=c.e;S.fund.balance=c.f;S.fund.monthly=c.m;S.salary=c.sal;
      const p=monthParts(),D=p.inc-p.ess-p.debt-p.yr,g=savSug();return {D,g};})""", CASOS)
    b.close()
mal = []; cnt = {}
for c, r in zip(CASOS, res):
    ref = sugerencia(c['e'], c['f'], c['m'], r['D'], cur=c['cur'], hoy=(2026, 11))
    cnt[ref['caso']] = cnt.get(ref['caso'], 0) + 1
    g = r['g']
    if ref['caso'] != 'sugiere':
        if g is not None: mal.append((c, r, ref))
        continue
    fecha = None
    if ref['fecha']:
        y, mo = ref['fecha'].split('-'); fecha = f"{MES[int(mo) - 1]} {y}"
    ok = g is not None and g['S'] == ref['S'] and g['line'] == ref['linea'] and g['step'] == ref['escalon'] and g['F'] == ref['F'] and g['n'] == ref['n'] and g['when'] == fecha
    if not ok: mal.append((c, r, ref))
print(json.dumps({'casos': N, 'por_caso': cnt, 'difieren': len(mal), 'errores': errs}, ensure_ascii=False))
for x in mal[:10]: print(json.dumps(x, ensure_ascii=False))
assert not errs and not mal
print('OK: savSug de la app == sug7_ref en', N, 'estados al azar')
