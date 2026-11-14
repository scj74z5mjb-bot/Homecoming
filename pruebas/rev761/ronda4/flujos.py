# Prueba del revisor, ronda 2 (15 oct): los dos flujos que pidió la revisión y no se habían probado.
# (1) Saldo corregido a mano. A: pagó con «Ya pagué» (bien). A2: después corrige el saldo con el del banco (₡500 menos). B: pagó en el banco y solo corrigió el saldo, sin anotar el pago.
# (2) Primer mes con un pago de la bienvenida anotado antes del plan (pre) y una deuda quitada con un pago este mes: modos D1 share, ask, covered y asignado («¿A qué deuda fue?»).
# En cada uno: «Cuánto va a cada deuda», la fecha el 14 oct, la fecha después de pagar lo que dice «Cuánto va» (F3) y el 3 nov (F4).
# Uso: CHROME=... APP=/ruta/index.html python3 flujos.py
import asyncio, os, sys, json, re, random, threading, functools, shutil, tempfile
from decimal import Decimal as D
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import modelo as M
APP = os.path.abspath(os.environ['APP']); CARPETA = tempfile.mkdtemp(prefix='flu-')
shutil.copytree(os.path.dirname(APP), CARPETA, dirs_exist_ok=True); shutil.copyfile(APP, os.path.join(CARPETA, 'index.html'))
KEY = re.search(r"const KEY='([^']+)'", open(APP, encoding='utf8').read()).group(1)
class H(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
while True:
    port = random.randint(20000, 60000)
    try: srv = ThreadingHTTPServer(('127.0.0.1', port), functools.partial(H, directory=CARPETA)); break
    except OSError: continue
threading.Thread(target=srv.serve_forever, daemon=True).start(); BASE = f'http://127.0.0.1:{port}'
def deuda(id, name, type, bal, mn, apr): return {'id': id, 'onb': False, 'name': name, 'type': type, 'balance': bal, 'apr': apr, 'min': mn, 'due': 15, 'ins': 0}
def estado(debts, pays, bud, met='snowball'):
    return {'lang': 'es', 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 900000, 'hours': 173, 'essentials': 400000, 'payday': 30, 'budget': bud, 'method': met,
            'planDone': True, 'debts': debts, 'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'aguinaldo': 0, 'payments': pays, 'toured': True, 'tips': {'today': True, 'debts': True, 'money': True, 'progress': True}}
LEE = "()=>{const P=plan(),mp=monthPayments(),e=planEndQ(S.debts,S.budget,S.method,P,mp),D=d1State(S.debts,S.budget);const t=document.querySelector('#planCard');return {rows:mp.map(x=>({id:x.d.id,gone:!!x.d.gone,amount:x.amount,paid:!!x.paid})),m:e.m+e.sh,q:e.q,modo:D.mode,txt:t?t.innerText.replace(/\\s+/g,' ').trim():''}}"
def mes_abs(ym, m): y, mm = map(int, ym.split('-')); k = mm - 1 + m - 1; return '%04d-%02d' % (y + k // 12, k % 12 + 1)
async def leer(b, st, cuando):
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica'); pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.clock.install(time=cuando + 'T10:00:00-06:00'); await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(st)]); await pg.goto(BASE + '/index.html'); await pg.wait_for_timeout(450)
    await pg.click('#nav [data-tab=debts]'); await pg.wait_for_timeout(250)
    r = await pg.evaluate(LEE); n = re.search(r'Terminás todo en unos (\d+) meses', r['txt']); r['n'] = int(n.group(1)) if n else None; r['errs'] = errs; await ctx.close(); return r
def pagar(debts, pays, rows, no_pagar=()):
    hoy = [dict(d) for d in debts]; ps = list(pays)
    for x in rows:
        if x['gone'] or x['paid'] or x['amount'] <= 0 or x['id'] in no_pagar: continue
        d = next(y for y in hoy if y['id'] == x['id']); ya = any(p['debt'] == d['id'] and not p.get('extra') and p['date'].startswith('2026-10') for p in ps)
        it = D(0) if ya else M.interes(d['balance'], d['apr']); cap = max(D(0), D(x['amount']) - it)
        d['balance'] = float(max(D(0), D(str(d['balance'])) - cap)); ps.append(dict(id='y' + d['id'], debt=d['id'], date='2026-10-14', total=x['amount'], interest=float(it), ins=0, extra=False))
    return hoy, ps
async def caso(b, nombre, debts, pays, bud, no_pagar=(), f4_no_se_promete=None):
    r1 = await leer(b, estado(debts, pays, bud), '2026-10-14')
    hoy, ps = pagar(debts, pays, r1['rows'], no_pagar)
    r2 = await leer(b, estado(hoy, ps, bud), '2026-10-14'); r3 = await leer(b, estado(hoy, ps, bud), '2026-11-03')
    out = dict(caso=nombre, modo=r1['modo'], q=r1['q'], cuanto_va=[(x['id'], x['amount'], 'pagada' if x['paid'] else '') for x in r1['rows']],
               fechas=[mes_abs('2026-10', r1['m']), mes_abs('2026-10', r2['m']), mes_abs('2026-11', r3['m'])], errs=r1['errs'] + r2['errs'] + r3['errs'])
    out['F3'] = out['fechas'][0] == out['fechas'][1]; out['F4'] = out['fechas'][1] == out['fechas'][2]
    if f4_no_se_promete: out['F4_esperado'] = f4_no_se_promete   # K078: F4 no se mide en este caso (motivo); F3 y los errores sí
    print(json.dumps(out, ensure_ascii=False)); return out
async def main():
    res = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        # (1) saldo corregido a mano. Tarjeta ₡300,000 al 36 % (mínimo ₡15,000), Préstamo ₡500,000 al 24 % (cuota ₡25,000), ₡80,000 al mes. Pagó ₡55,000 a la Tarjeta el 5 oct (interés ₡9,000)
        T = deuda('a', 'Tarjeta', 'card', 300000, 15000, 36); P = deuda('b', 'Préstamo', 'loan', 500000, 25000, 24)
        pagoT = dict(id='p1', debt='a', date='2026-10-05', total=55000, interest=9000, ins=0, extra=False)
        res.append(await caso(b, '(1) control: no pagó nada todavía', [T, P], [], 80000))
        res.append(await caso(b, '(1A) pagó con «Ya pagué»', [dict(T, balance=254000), P], [pagoT], 80000))
        res.append(await caso(b, '(1A2) pagó con «Ya pagué» y corrigió el saldo al del banco (₡500 menos)', [dict(T, balance=253500), P], [pagoT], 80000))
        res.append(await caso(b, '(1B) pagó en el banco y solo corrigió el saldo; paga lo que pide «Cuánto va»', [dict(T, balance=254000), P], [], 80000))
        res.append(await caso(b, '(1B2) igual, pero no paga otra vez la Tarjeta (ya la pagó en el banco)', [dict(T, balance=254000), P], [], 80000, no_pagar=('a',),
                            f4_no_se_promete='N1 de la ronda 2 de la revisión (15 oct, §2.3): solo corrigió el saldo y no anotó el pago; «Cuánto va» pide la Tarjeta otra vez y '
                                             'no la paga. F4 solo se promete si se paga lo que pide «Cuánto va» (spec F3 deja que corregir un saldo mueva la fecha): '
                                             'riesgo de uso, no un error de cuenta. La fecha pasa de ago. 2027 a set. 2027 el 3 nov.'))
        # (2) pago de la bienvenida antes del plan (₡30,000 el 3 oct, sin asignar) y una deuda quitada con ₡40,000 el 6 oct. Tarjeta ₡200,000 (mín. ₡20,000), Préstamo ₡900,000 (cuota ₡40,000)
        A = deuda('a', 'Tarjeta', 'card', 200000, 20000, 36); B = deuda('b', 'Préstamo', 'loan', 900000, 40000, 24)
        bien = dict(id='w1', debt='gone', date='2026-10-03', total=30000, interest=0, ins=0, pre=1)
        quit = dict(id='q1', debt='q', name='Préstamo Chico', date='2026-10-06', total=40000, interest=0, ins=0, extra=False)
        for bud in [150000, 80000]:
            res.append(await caso(b, f'(2) bienvenida sin asignar + quitada, ₡{bud} al mes', [A, B], [bien, quit], bud))
            res.append(await caso(b, f'(2) solo bienvenida sin asignar, ₡{bud} al mes', [A, B], [bien], bud))
        res.append(await caso(b, '(2) bienvenida que cubre el mes (₡120,000) + quitada, ₡100,000 al mes', [A, B], [dict(bien, total=120000), quit], 100000))
        res.append(await caso(b, '(2) bienvenida asignada a la Tarjeta + quitada, ₡150,000 al mes', [A, B], [dict(bien, to='a'), quit], 150000))
        await b.close()
    print('RESUMEN', [(r['caso'], r['modo'], 'q' if r['q'] else 'vieja', r['fechas'], 'F3' if r['F3'] else 'F3 FALLA', 'F4' if r['F4'] else ('F4 no se promete (N1)' if r.get('F4_esperado') else 'F4 FALLA')) for r in res])
    # K078 (13 nov): antes no tenía assert e imprimía «F4 FALLA» en 1B2, que el revisor dio por esperado (N1). Ahora 1B2 lleva su motivo y no mide F4;
    # F4 se sigue midiendo en los otros 10 casos, y F3 y los errores de consola en los 11.
    malos = [r['caso'] + ': ' + ', '.join(x for x, ok in (('F3', r['F3']), ('F4', r['F4'] or bool(r.get('F4_esperado'))), ('errores', not r['errs'])) if not ok) for r in res
             if not (r['F3'] and (r['F4'] or r.get('F4_esperado')) and not r['errs'])]
    assert len(res) == 11, 'ronda4/flujos.py: corrió ' + str(len(res)) + ' casos y son 11'
    assert not malos, 'ronda4/flujos.py: ' + str(len(malos)) + ' casos fallan: ' + ' | '.join(malos)
asyncio.run(main())
