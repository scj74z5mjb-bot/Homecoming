# Prueba del revisor (15 oct; ronda 5, 16 oct: 8e.7 con M.nombrable y «Me cayó plata extra»): F2 (los meses de Tu plan y del paso 5), F6 («Lo de más va a», «Empezás por») y 17c («Esa plata va a»), contra modelo.py (escrito desde el spec).
# Lee la pantalla, no las funciones. Estados al azar con: 2 a 4 deudas, compras a cuotas, pólizas, mínimos con céntimos, pagos de este mes (a medias, justos, de más, enteros),
# plata extra de este mes y pagos del mes pasado. Incluye lo de más en ₡0 (hueco 1) y deudas que quedaron en cero hoy (los casos donde App cambió la referencia).
# Uso: CHROME=... APP=/ruta/index.html N=150 SEMILLA=1 python3 nombres.py (opcional: SOLO=359,511 o DESDE=0 HASTA=250, con el mismo azar)
import asyncio, os, sys, json, re, random, threading, functools, shutil, tempfile
from decimal import Decimal as D
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import modelo as M

APP = os.path.abspath(os.environ['APP']); CARPETA = tempfile.mkdtemp(prefix='rev-')
shutil.copytree(os.path.dirname(APP), CARPETA, dirs_exist_ok=True); shutil.copyfile(APP, os.path.join(CARPETA, 'index.html'))
KEY = re.search(r"const KEY='([^']+)'", open(APP, encoding='utf8').read()).group(1)
class H(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
while True:
    port = random.randint(20000, 60000)
    try: srv = ThreadingHTTPServer(('127.0.0.1', port), functools.partial(H, directory=CARPETA)); break
    except OSError: continue
threading.Thread(target=srv.serve_forever, daemon=True).start(); BASE = f'http://127.0.0.1:{port}'
HOY, YM = '2026-10-14', '2026-10'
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
    bud = sum(int(M.minimo_visible(d, d['balance'])) for d in base) + rng.choice([0, 0, 5000, 20000, 60000, 150000])
    # la parte de cada deuda con el plan desde el 1.º (para pagar justo, de más o entera)
    r = M.simular(base, bud, met); partes = r['pagos'][0] if r['pagos'] else {}
    hoy = [dict(d) for d in base]; ps = []
    for k, d in enumerate(base):
        it = M.interes(d['balance'], d['apr']); debe = D(str(d['balance'])) + it + d['ins']; parte = partes.get(k, D(0))
        modo = rng.choice(['nada', 'nada', 'medias', 'justo', 'justo', 'demas', 'entera', 'entera'])
        tot = {'nada': None, 'medias': r0(parte / 2), 'justo': r0(parte), 'demas': r0(min(debe, parte + rng.choice([5000, 20000, 80000]))), 'entera': r0(debe)}[modo]
        if tot and tot > 0:
            tot = min(tot, r0(debe)); cap = max(D(0), D(tot) - it - d['ins'])
            hoy[k]['balance'] = float(max(D(0), D(str(d['balance'])) - cap)); ps.append(dict(id='p%d' % len(ps), debt=d['id'], date='2026-10-05', total=tot, interest=float(it), ins=d['ins'], extra=False))
        if rng.random() < .15 and hoy[k]['balance'] > 0:   # plata extra este mes (F3)
            x = min(hoy[k]['balance'], rng.choice([10000, 30000])); hoy[k]['balance'] -= x; ps.append(dict(id='p%d' % len(ps), debt=d['id'], date='2026-10-08', total=x, interest=0, ins=0, extra=True))
        if rng.random() < .2: ps.append(dict(id='p%d' % len(ps), debt=d['id'], date='2026-09-20', total=d['min'], interest=0, ins=0, extra=False))   # el mes pasado: no cuenta
    monto = rng.choice([1000, 15000, 60000, 300000])
    return dict(hoy=hoy, ps=ps, bud=bud, met=met, monto=monto)

def estado(c, lang):
    return {'lang': lang, 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 900000, 'hours': 173, 'essentials': 400000, 'payday': 30, 'budget': c['bud'], 'method': c['met'],
            'planDone': True, 'debts': c['hoy'], 'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'aguinaldo': 0, 'payments': c['ps'], 'toured': True, 'tips': {'today': True, 'debts': True, 'money': True, 'progress': True}}
JS_PASO = "n=>{closeSheet(true);wiz=null;wizOpen();for(let k=0;k<12&&wiz&&wiz.step<n;k++){const s=wiz.step;if(s===4){const c=document.querySelector('.wiz [data-action=wiz-choose][data-m='+S.method+']')||document.querySelector('.wiz [data-action=wiz-choose]');if(c)c.click();}else wizNext();if(!wiz||wiz.step===s)break;}return wiz&&wiz.step}"

def esperado(c):
    ds = [dict(d) for d in c['hoy']]; r = M.plan_mes1(ds, c['ps'], YM, c['bud'], c['met']); NB = M.terminas_b(ds, c['ps'], YM, c['bud'], c['met'])   # ronda 3: N con 8e.1 B; K078: plan_mes1 (8e.5 y 8e.9)
    vivas = [i for i, d in enumerate(ds) if M.nombrable(d, c['ps'], YM)]; extra = c['bud'] - sum(int(M.minimo_visible(d, d['balance'])) for d in ds)
    nm = M.nombres_b(ds, c['ps'], YM, c['bud'], c['met']); m1 = r['meta1']
    return dict(N=NB, nombres=[ds[i]['name'] for i in nm], meta1=ds[m1]['name'] if m1 is not None else None, meta1_viva=m1 is not None and M.nombrable(ds[m1], c['ps'], YM), extra=extra, cent=[d['name'] for d in ds if d['balance'] > 0 and not M.nombrable(d, c['ps'], YM)],
                solo_cuotas=all(ds[i]['type'] == 'cuotas' for i in vivas), vivas=len(vivas), hits1=[ds[i]['name'] for i in (r['hits'][0] if r['hits'] else [])])

async def correr(b, c, lang):
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica'); pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.clock.install(time=HOY + 'T10:00:00-06:00'); await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(estado(c, lang))]); await pg.goto(BASE + '/index.html'); await pg.wait_for_timeout(500)
    await pg.click('#nav [data-tab=today]'); await pg.wait_for_timeout(250); xs = None
    bx = await pg.query_selector('#view [data-action=extra]')
    if bx:
        await bx.click(); await pg.wait_for_timeout(250)
        xs = await pg.evaluate("()=>{const s=document.querySelector('#xDebt');return s&&s.selectedOptions[0]?s.selectedOptions[0].textContent.trim():null}"); await pg.evaluate("()=>closeSheet(true)")
    await pg.click('#nav [data-tab=debts]'); await pg.wait_for_timeout(350)
    tp = await pg.evaluate("()=>{const e=document.querySelector('#planCard');return e?e.innerText.replace(/\\s+/g,' ').trim():''}")
    ysi = None
    if await pg.query_selector('#planCard [data-action=whatif], #view .rc-acciones [data-action=whatif]'):
        await pg.click('#planCard [data-action=whatif], #view .rc-acciones [data-action=whatif]'); await pg.wait_for_timeout(350); await pg.fill('#wAmt', str(c['monto'])); await pg.wait_for_timeout(250)
        ysi = await pg.evaluate("()=>document.querySelector('#wRes').innerText.replace(/\\s+/g,' ').trim()")
    st = await pg.evaluate(JS_PASO, 5); await pg.wait_for_timeout(300)
    p5 = await pg.evaluate("()=>{const q=s=>{const e=document.querySelector(s);return e?e.textContent.replace(/\\s+/g,' ').trim():null};const c=document.querySelectorAll('.wz-top .wz-stat')[1];return {start:q('.wz-starts .wz-v'),endh:c?c.querySelector('.wz-h').textContent.trim():null}}")
    await ctx.close(); return tp, ysi, st, p5, errs, xs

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

async def main():
    rng = random.Random(int(os.environ.get('SEMILLA', '1'))); N = int(os.environ.get('N', '150')); SOLO = {int(x) for x in os.environ.get('SOLO', '').split(',') if x}; DESDE = int(os.environ.get('DESDE', '0')); HASTA = int(os.environ.get('HASTA', str(N))); cuenta = dict(casos=0, fallas=0, extra0=0, cero_hoy=0, con_nombres=0); fallas = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        for k in range(N):
            c = generar(rng); e = esperado(dict(c, hoy=cero_6y2(c['hoy'], c['ps']))); e['cent'] = [d['name'] for d in c['hoy'] if d['balance'] > 0 and not M.nombrable(d, c['ps'], YM)]   # D0 · spec 6y.2 al abrir: el modelo con lo que la app tiene después de abrir; la app recibe c tal cual; «cent» con el estado tal cual (8e.7)
            if (SOLO and k not in SOLO) or not (DESDE <= k < HASTA): continue   # ronda 2: corre solo una parte, con el mismo azar
            if e['N'] is None: continue
            lang = 'en' if k % 5 == 4 else 'es'
            tp, ysi, st, p5, errs, xs = await correr(b, c, lang); cuenta['casos'] += 1
            nombres = [d['name'] for d in c['hoy']]; f = []
            ms = [x for x in re.finditer(r'(?:Lo de más va a|What you add on top goes to) (.+?)\. ', tp + ' ') if x.group(1) not in ('one debt at a time', 'una sola deuda a la vez')]
            m = ms[-1] if ms else None
            va = re.split(r' y | and |, ', m.group(1)) if m else []
            nc = max(0, e['N'] - 1)   # 6bl.3: meses de calendario (ver meses_tuplan)
            n = meses_tuplan(tp)
            if n is not None and n != nc: f.append(f'Tu plan dice {n} meses y el modelo {nc} de calendario (plan de {e["N"]})')
            if p5['endh'] and meses_paso5(p5['endh']) != nc: f.append(f'paso 5 dice «{p5["endh"]}» y el modelo {nc} meses de calendario (plan de {e["N"]})')
            if ysi and re.search(r'₡-\d', ysi): f.append('¿Y si…? dice un ahorro negativo')   # ronda 3 (8e.2)
            if va: cuenta['con_nombres'] += 1
            if va and va != e['nombres']: f.append(f'Tu plan «Lo de más va a {m.group(1)}» y el modelo {e["nombres"]}')
            if e['extra'] > 0 and e['vivas'] > 1 and not e['solo_cuotas'] and e['nombres'] and not va: f.append(f'Tu plan no dice «Lo de más va a» y el modelo nombra {e["nombres"]}')
            hay0 = any(d['balance'] <= 0 for d in c['hoy']); cuenta['cero_hoy'] += hay0
            if e['extra'] > 0:
                if p5['start'] and e['nombres'] and p5['start'] != e['nombres'][0]: f.append(f'«Empezás por {p5["start"]}» y el modelo {e["nombres"][0]}')
                y1 = primero(ysi, nombres)
                if y1 and e['nombres'] and y1 not in e['nombres'] and 'quedan pagadas todas' not in (ysi or '') and 'all your debts' not in (ysi or ''):
                    f.append(f'¿Y si…? nombra primero «{y1}» y el modelo {e["nombres"]}: «{ysi}»')
            else:   # hueco 1: lo de más en ₡0 (spec 8c, aclaración propuesta: «la meta del orden de este mes»)
                cuenta['extra0'] += 1
                quiero = e['meta1'] if e['meta1_viva'] else (e['nombres'][0] if e['nombres'] else None)
                if p5['start'] and quiero and p5['start'] != quiero: f.append(f'[lo de más ₡0] «Empezás por {p5["start"]}» y la meta del orden de este mes es {quiero}')
                y1 = primero(ysi, nombres)
                if y1 and p5['start'] and y1 != p5['start'] and 'quedan pagadas todas' not in (ysi or ''): f.append(f'[lo de más ₡0] ¿Y si…? nombra «{y1}» y el paso 5 «{p5["start"]}»: «{ysi}»')
            # ronda 5 (8e.7): la deuda pagada con céntimos no se nombra; 8d.2: «Me cayó plata extra» marca la misma que ¿Y si…?
            for lugar, x in (('«Lo de más va a»', va), ('«Empezás por»', [p5['start']] if p5['start'] else []), ('¿Y si…?', [primero(ysi, nombres)] if primero(ysi, nombres) else []), ('«Me cayó plata extra»', [xs] if xs else [])):
                if any(n in e['cent'] for n in x): f.append(f'[8e.7] {lugar} nombra {x}, pagada con céntimos')
            y1 = primero(ysi, nombres)
            if xs and y1 and xs != y1 and 'quedan pagadas todas' not in (ysi or '') and 'all your debts' not in (ysi or ''): f.append(f'[8d.2] «Me cayó plata extra» marca {xs} y ¿Y si…? nombra {y1}')
            if ysi and re.search(r'₡-\d', ysi): pass
            if ysi and ('va a —' in ysi or 'goes to —' in ysi): f.append(f'[texto] ¿Y si…? dice «{ysi[:80]}»')
            if st != 5: f.append(f'no llegó al paso 5 ({st})')
            if errs: f.append(f'errores: {errs}')
            out = dict(k=k, lang=lang, met=c['met'], bud=c['bud'], extra=e['extra'], cero_hoy=hay0, tuplan=tp[-220:], va=va, modelo=e['nombres'], hits1=e['hits1'], N=e['N'], p5=p5, ysi=(ysi or '')[:200], extra_marca=xs, cent=e['cent'], fallas=f)
            if f: cuenta['fallas'] += 1; fallas.append(dict(out, est=c))
            print(json.dumps(out, ensure_ascii=False), flush=True)
        await b.close()
    json.dump(fallas, open(os.environ.get('FALLAS', '/dev/null'), 'w'), ensure_ascii=False, indent=1, default=str)
    print('RESUMEN', json.dumps(cuenta))
    # Puesta al día (12 nov): antes la prueba salía con código 0 aunque hubiera fallas (y desde la v7.113 moría con ValueError en el primer «este mes»).
    # Los casos rojos que queden no se tapan: la prueba sale con error y los nombra (FALLAS=archivo guarda el detalle).
    assert not fallas, f'ronda5/nombres.py: {len(fallas)} casos con fallas: ' + ', '.join(str(x['k']) for x in fallas)
asyncio.run(main())
