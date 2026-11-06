"""v6bz/sug7_compara.py · spec 6bz.7: savSug() de la app contra la referencia independiente sug7_ref.py (otro modelo, desde el spec).
Pone estados al azar en la app (lo básico, ahorro, ahorro al mes, lo que te llega, moneda, gastos en «Otros»), lee D de la app (Hoy = leftNow() + la parte de ahorro)
y comprueba además que después de guardar S, Hoy dice D − S al colón y nunca menos de la mitad de D,
y compara monto, renglón, escalón, n y mes con la referencia. Reloj de la app fijo en noviembre de 2026. Uso: python v6bz/sug7_compara.py [carpeta-app] (N=2000)."""
import os, sys, json, random, http.server, threading, functools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sug7_ref import sugerencia
from sug7_ref2 import sugerencia2  # segunda referencia, escrita desde cero con el spec final (otro modelo); recibe lo que se ve en Hoy, no D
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
    m = rnd.choice([0, 0, round(rnd.uniform(0, 150000) * k), round(rnd.uniform(0, 500000) * k), round(rnd.uniform(0, 150000) * k, 2)])
    G = rnd.choice([0, 0, round(rnd.uniform(1, 200000) * k)])  # «Otros» anotados a mano este período (se llega sin el PRO)
    return dict(cur=cur, e=e, f=f, m=m, sal=sal, G=G)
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
      if(S.pro&&Array.isArray(S.pro.g))S.pro.g=[];if(c.G>0)proAdd(c.G,'otros','','mano');const p=monthParts(),D=leftNow()+p.fund,g=savSug();let after=null;
      if(g){const m0=S.fund.monthly;S.fund.monthly=g.S;after=leftNow();S.fund.monthly=m0;}
      return {D,g,m:p.fund,ess:p.ess,after,hoy:leftNow()};})""", CASOS)
    b.close()
mal = []; cnt = {}
for c, r in zip(CASOS, res):
    ref = sugerencia(c['e'], c['f'], r['m'], r['D'], cur=c['cur'], hoy=(2026, 11), ess=r['ess'], m_raw=c['m'])
    cnt[ref['caso']] = cnt.get(ref['caso'], 0) + 1
    g = r['g']
    if ref['caso'] != 'sugiere':
        r2 = sugerencia2(c['e'], c['f'], c['m'], r['hoy'], cur=c['cur'], hoy=(2026, 11))
        if g is not None or r2['caso'] != ref['caso']: mal.append((c, r, ref))
        continue
    fecha = None
    if ref['fecha']:
        y, mo = ref['fecha'].split('-'); fecha = f"{MES[int(mo) - 1]} {y}"
    ok = g is not None and g['S'] == ref['S'] and g['line'] == ref['linea'] and g['step'] == ref['escalon'] and g['F'] == ref['F'] and g['n'] == ref['n'] and g['when'] == fecha
    # Hoy después de guardar S = D − S al colón, y nunca debajo de la mitad de D (6bz.7, L = C)
    if ok and not (abs(r['after'] - (r['D'] - g['S'])) < 1e-6 and r['after'] >= r['D'] / 2 - 1e-6): ok = False
    r2 = sugerencia2(c['e'], c['f'], c['m'], r['hoy'], cur=c['cur'], hoy=(2026, 11))
    if r2['caso'] != ref['caso'] or (ok and (r2['S'] != g['S'] or r2['linea'] != g['line'] or r2['escalon'] != g['step'] or r2['n'] != g['n'] or abs(r2['hoy_despues'] - r['after']) > 1e-6)): ok = False
    if not ok: mal.append((c, r, ref))
print(json.dumps({'casos': N, 'por_caso': cnt, 'difieren': len(mal), 'errores': errs}, ensure_ascii=False))
for x in mal[:10]: print(json.dumps(x, ensure_ascii=False))
assert not errs and not mal
print("OK: savSug de la app == sug7_ref y sug7_ref2 en", N, "estados al azar")
