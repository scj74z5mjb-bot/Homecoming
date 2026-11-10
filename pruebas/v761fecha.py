# v761fecha.py · la fecha quieta en pantalla (spec «Reglas exactas de la fecha quieta», F1 a F5, Wilmer 14 oct): los pasos 2 y 5 de Armá tu plan dicen el mes y los meses
# que da el modelo aparte (fechaquieta_ref.py, de otro agente, escrito solo desde el spec). Reloj fijo: 14 oct 2026. Usa assert; falla con la v7.60.2 (APP=ruta prueba otro index.html).
import asyncio, os, json, re, random, socket, threading, functools, shutil, tempfile, sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); import fechaquieta_ref as FQ
SRC = os.environ.get('APP') or os.path.join(AQUI, '..', 'app', 'index.html')
CARPETA = tempfile.mkdtemp(); shutil.copytree(os.path.join(AQUI, '..', 'app'), CARPETA, dirs_exist_ok=True); shutil.copy(SRC, os.path.join(CARPETA, 'index.html'))
KEY = re.search(r"const KEY='([^']+)'", open(SRC, encoding='utf8').read()).group(1)
class H(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
while True:
    port = random.randint(20000, 60000)
    try: srv = ThreadingHTTPServer(('127.0.0.1', port), functools.partial(H, directory=CARPETA)); break
    except OSError: continue
threading.Thread(target=srv.serve_forever, daemon=True).start(); BASE = f'http://127.0.0.1:{port}'
MES = {'es': 'enero febrero marzo abril mayo junio julio agosto setiembre octubre noviembre diciembre'.split(), 'en': 'January February March April May June July August September October November December'.split()}
ABR = {'es': 'ene. feb. mar. abr. may. jun. jul. ago. set. oct. nov. dic.'.split(), 'en': 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()}
def deuda(id, name, type, balance, min, apr): return {'id': id, 'onb': False, 'name': name, 'type': type, 'balance': balance, 'apr': apr, 'min': min, 'due': 15, 'ins': 0}
TAR = deuda('t', 'Tarjeta', 'card', 200000, 20000, 36); PRE = deuda('u', 'Préstamo', 'loan', 900000, 40000, 24)
def parte(base, bud, met, id):
    r = FQ.simular([FQ.deuda(d['id'], d['balance'], d['apr'], d['min']) for d in base], bud, met); return int(r['pagos'][0][id])
def caso(nombre, base, pagos, bud=100000, met='snowball'):
    """base: las deudas el 1.º del mes; pagos: (id, total, extra). El saldo de hoy = base − capital (interés del mes = saldo × tasa ÷ 1200, como «Ya pagué»)."""
    hoy = [dict(d) for d in base]; ps = []
    for k, (id, tot, extra) in enumerate(pagos):
        d = next(x for x in hoy if x['id'] == id); it = 0 if extra else round(next(x for x in base if x['id'] == id)['balance'] * d['apr'] / 1200)
        d['balance'] = max(0, d['balance'] - max(0, tot - it)); ps.append({'id': f'p{k}', 'debt': id, 'date': '2026-10-05', 'total': tot, 'interest': it, 'ins': 0, 'extra': extra})
    return nombre, hoy, ps, bud, met
CASOS = [
    caso('la tarjeta pagada y el préstamo no (el ejemplo del spec)', [TAR, PRE], [('t', parte([TAR, PRE], 100000, 'snowball', 't'), False)]),
    caso('las dos pagadas enteras', [TAR, PRE], [('t', parte([TAR, PRE], 100000, 'snowball', 't'), False), ('u', parte([TAR, PRE], 100000, 'snowball', 'u'), False)]),
    caso('el préstamo a medias', [TAR, PRE], [('u', 20000, False)]),
    caso('la tarjeta pagada de más (F5)', [TAR, PRE], [('t', 90000, False)]),
    caso('avalancha con la tarjeta pagada', [TAR, PRE], [('t', parte([TAR, PRE], 100000, 'avalanche', 't'), False)], met='avalanche'),
    caso('control: sin pagos', [TAR, PRE], []),
    caso('control: plata extra al préstamo (F3)', [TAR, PRE], [('u', 300000, True)]),
]
def estado(debts, pays, bud, met, lang):
    return {'lang': lang, 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 900000, 'hours': 173, 'essentials': 400000, 'payday': 30, 'budget': bud, 'method': met, 'planDone': True, 'debts': debts, 'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'aguinaldo': 0, 'payments': pays, 'toured': True, 'tips': {'today': True, 'debts': True, 'money': True, 'progress': True}}
JS_PASO = "n=>{closeSheet(true);wiz=null;wizOpen();for(let k=0;k<12&&wiz&&wiz.step<n;k++){const s=wiz.step;if(s===4){const c=document.querySelector('.wiz [data-action=wiz-choose][data-m='+S.method+']')||document.querySelector('.wiz [data-action=wiz-choose]');if(c)c.click();}else wizNext();if(!wiz||wiz.step===s)break;}return wiz&&wiz.step}"
def en_cal(r, lang):
    """v7.113 · spec 6bl.3 (opción A): «este mes» / «en 1 mes» / «en N meses» con N = meses del plan − 1 (los meses de calendario hasta la fecha)."""
    n = FQ.n_calendario(r)
    return ('este mes' if n == 0 else 'en 1 mes' if n == 1 else f'en {n} meses') if lang == 'es' else ('this month' if n == 0 else 'in 1 month' if n == 1 else f'in {n} months')


def fecha(fin, lang, corta):
    y, m = map(int, fin.split('-'))
    return f"{ABR[lang][m-1]} {y}" if corta else (f"{MES[lang][m-1]} de {y}" if lang == 'es' else f"{MES[lang][m-1]} {y}")
async def main():
    malos = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        for lang in ['es', 'en']:
            for nombre, hoy, ps, bud, met in CASOS:
                ctx = await b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica')
                pg = await ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
                await pg.clock.install(time='2026-10-14T10:00:00-06:00')
                await pg.goto(BASE + '/manifest.webmanifest'); await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(estado(hoy, ps, bud, met, lang))])
                await pg.goto(BASE + '/index.html'); await pg.wait_for_timeout(700)
                rp = [FQ.pago_normal(x['debt'], x['date'], x['total'], x['interest'], 0, x['extra']) for x in ps]; rh = [FQ.deuda(d['id'], d['balance'], d['apr'], d['min']) for d in hoy]
                # paso 5
                st = await pg.evaluate(JS_PASO, 5); await pg.wait_for_timeout(400)
                v = await pg.evaluate("()=>{const c=document.querySelectorAll('.wz-top .wz-stat')[1],z=document.querySelector('.wz-zero .wz-k');return {v:c&&c.querySelector('.wz-v').textContent.trim(),h:c&&c.querySelector('.wz-h').textContent.trim(),z:z&&z.textContent.trim()}}")
                r = FQ.terminas(rh, rp, '2026-10-14', bud, met)
                want_v, want_h = fecha(r['fin'], lang, True), en_cal(r, lang)   # v7.113 · spec 6bl.3: N de calendario
                ok5 = st == 5 and v['v'] == want_v and v['h'] == want_h
                # «{name} queda en cero en {date}»: la primera en quedar en cero, con su mes del modelo
                rs = FQ.simular(FQ.base_del_mes(rh, rp, '2026-10-14'), bud, met); prim = None
                for k, sal in enumerate(rs['saldos']):
                    z = [d['id'] for d in hoy if d['balance'] > .005 and sal.get(d['id'], 0) == 0]
                    if z: prim = (z, k); break
                if v['z'] and prim and len(prim[0]) == 1:
                    nm = next(d['name'] for d in hoy if d['id'] == prim[0][0]); y, m = 2026 + (9 + prim[1]) // 12, (9 + prim[1]) % 12 + 1
                    want_z = (f"{nm} queda en cero en {fecha(f'{y}-{m:02d}', lang, False)}" if lang == 'es' else f"{nm} reaches zero in {fecha(f'{y}-{m:02d}', lang, False)}")
                    ok5 = ok5 and v['z'] == want_z
                else: want_z = None
                # paso 2 con lo de más en 0: «Pagando {mins} al mes, terminás en {m}.»
                st2 = await pg.evaluate(JS_PASO, 2); await pg.fill('#wBudget', '0'); await pg.wait_for_timeout(300)
                t2 = await pg.evaluate("()=>document.getElementById('wBudgetR').textContent.trim()"); mins = await pg.evaluate("()=>wizMins(wizAll())")
                r2 = FQ.terminas(rh, rp, '2026-10-14', mins, met)
                want2 = f"{en_cal(r2, lang)} ({fecha(r2['fin'], lang, False)})"   # v7.113 · spec 6bl.3
                ok2 = st2 == 2 and want2 in t2
                res = {'caso': nombre, 'lang': lang, 'paso5': [v['v'], v['h'], v['z']], 'quiero5': [want_v, want_h, want_z], 'paso2': t2, 'quiero2': want2, 'errores': errs}
                print(json.dumps(res, ensure_ascii=False), 'PASA' if ok5 and ok2 and not errs else 'FALLA')
                if not (ok5 and ok2 and not errs): malos.append(res)
                await ctx.close()
        await b.close()
    assert not malos, f'{len(malos)} casos fallan'
asyncio.run(main())
