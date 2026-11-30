# Prueba del revisor, ronda 3 (15 oct), variante de extras_azar.py: un pago normal a medias y DESPUÉS plata extra a la misma deuda (modo «medias_extra»).
# Además de (1)–(5): (6) una fila de «Cuánto va» que dice «con esto queda en cero», pagada con «Ya pagué», deja esa deuda en ₡0 (±₡1).
# Basada en extras_azar.py (spec 8e.1, 8e.2 y 8e.4). Ronda 4 (16 oct): «Terminás» en 0 meses con todo pagado cuenta como este mes; un «Terminás» que no es número es falla.
# Estados al azar con 1 a 3 deudas (tarjetas, préstamos con y sin póliza, compras a cuotas, mínimos con céntimos), a veces una deuda quitada con un pago este mes.
# En la app, el 14 oct, se anotan con sus hojas («Ya pagué» con lo que trae la hoja, «Anotar un pago extra»): nada, a medias, justo, de más,
# plata extra antes o después del pago normal, o solo plata extra. Después:
#   (1) «Terminás» contra modelo.py (terminas_b, escrito desde el spec);
#   (2) F3: pagar con «Ya pagué» lo que falta de «Cuánto va a cada deuda» no mueve la fecha;
#   (3) F4: el 3 nov la fecha es la misma;
#   (4) 8e.2: ¿Y si…? nunca dice un ahorro negativo;
#   (5) 8e.4: en el segundo pago normal del mes a un préstamo con póliza, la hoja trae la póliza que falta.
# Uso: CHROME=... APP=/ruta/index.html N=60 SEMILLA=1 python3 extras_azar.py   (opcional SOLO=3,17)
import asyncio, os, sys, json, re, random, threading, functools, shutil, tempfile
from decimal import Decimal as D
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import modelo as M

APP = os.path.abspath(os.environ['APP']); CARPETA = tempfile.mkdtemp(prefix='ext-')
shutil.copytree(os.path.dirname(APP), CARPETA, dirs_exist_ok=True); shutil.copyfile(APP, os.path.join(CARPETA, 'index.html'))
KEY = re.search(r"const KEY='([^']+)'", open(APP, encoding='utf8').read()).group(1)
class H(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
while True:
    port = random.randint(20000, 60000)
    try: srv = ThreadingHTTPServer(('127.0.0.1', port), functools.partial(H, directory=CARPETA)); break
    except OSError: continue
threading.Thread(target=srv.serve_forever, daemon=True).start(); BASE = f'http://127.0.0.1:{port}'
YM = '2026-10'; NOMBRES = ['Tarjeta Roja', 'Banco Azul', 'Moto Verde']
FILAS = "()=>monthPayments().map(x=>({id:x.d.id,gone:!!x.d.gone,amount:x.amount,paid:!!x.paid}))"
MES_FIN = "()=>{const P=plan(),e=planEndQ(S.debts,S.budget,S.method,P,monthPayments());return e.m+e.sh}"
LEER = "k=>localStorage.getItem(k)"

def estado(debts, pays, bud, met, lang='es'):
    return {'lang': lang, 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 900000, 'hours': 173, 'essentials': 400000, 'payday': 30, 'budget': bud, 'method': met,
            'planDone': True, 'debts': debts, 'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'aguinaldo': 0, 'payments': pays, 'toured': True, 'tips': {'today': True, 'debts': True, 'money': True, 'progress': True}}

def generar(rng):
    n = rng.choice([1, 2, 2, 3, 3]); met = rng.choice(['snowball', 'snowball', 'avalanche']); ds = []
    for k in range(n):
        tipo = rng.choice(['card', 'card', 'loan', 'loan', 'cuotas']) if k else rng.choice(['card', 'loan'])
        if tipo == 'cuotas':
            cu = rng.choice([10000, 15000, 25000]); ds.append(dict(id='d%d' % k, onb=False, name=NOMBRES[k], type='cuotas', balance=cu * rng.randrange(2, 12), apr=0, min=cu, due=15, ins=0)); continue
        bal = rng.randrange(30, 700) * 1000; apr = rng.choice([12, 18, 24, 30, 36, 36.48]); mn = max(5000, round(bal * rng.choice([.03, .05, .1]) / 1000) * 1000)
        if rng.random() < .25: mn += 0.45
        ins = rng.choice([0, 1500, 1500]) if tipo == 'loan' else 0
        ds.append(dict(id='d%d' % k, onb=False, name=NOMBRES[k], type=tipo, balance=bal, apr=apr, min=mn, due=15, ins=ins))
    bud = sum(int(M.minimo_visible(d, d['balance'])) for d in ds) + rng.choice([0, 10000, 40000, 120000])
    modos = [rng.choice(['medias_extra', 'medias_extra', 'nada', 'medias', 'justo', 'extra_despues']) for d in ds]
    xs = [rng.choice([5000, 30000, 100000, 'casi', 'casi']) for d in ds]   # 'casi': deja la deuda a menos de lo que falta de su fila
    gone = [dict(id='g0', debt='q0', name='Quitada', date='2026-10-04', total=rng.choice([10000, 60000, 200000]), interest=0, ins=0, extra=False)] if rng.random() < .3 else []
    return dict(ds=ds, bud=bud, met=met, modos=modos, xs=xs, gone=gone, monto=rng.choice([1000, 15000, 60000, 300000]))

async def abrir(b, st, cuando):
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica'); pg = await ctx.new_page(); pg.errs = []
    pg.on('pageerror', lambda e: pg.errs.append(str(e)))
    await pg.clock.install(time=cuando + 'T10:00:00-06:00'); await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(st)]); await pg.goto(BASE + '/index.html'); await pg.wait_for_timeout(400)
    return ctx, pg

async def ya_pague(pg, did, monto):
    """«Ya pagué» con la hoja de la app: el monto escrito; intereses y póliza los que trae la hoja. Devuelve la póliza que trajo."""
    await pg.evaluate("([i,a])=>{closeSheet(true);shPay(i,a)}", [did, int(monto)]); await pg.wait_for_timeout(120)
    pol = await pg.evaluate("()=>{const e=document.querySelector('#pIns');return e?e.value:null}")
    n0 = await pg.evaluate("()=>S.payments.length")
    await pg.evaluate("()=>document.querySelector('[data-action=pay-confirm]').click()"); await pg.wait_for_timeout(150)
    if await pg.query_selector('#sheet.open [data-action=pay-all]'):
        await pg.wait_for_timeout(800)  # la respuesta también tiene el freno de 700 ms
        await pg.evaluate("()=>document.querySelector('#sheet.open [data-action=pay-all][data-v=\"0\"]').click()"); await pg.wait_for_timeout(150)
    n1 = await pg.evaluate("()=>S.payments.length")
    if n1 != n0 + 1: raise AssertionError(f'Ya pagué no guardó {did}: {n0} → {n1}')
    await pg.wait_for_timeout(800)  # la capa 26 no acepta el mismo guardar antes de 700 ms
    await pg.evaluate("()=>closeSheet(true)"); return pol

async def extra(pg, did, monto):
    await pg.evaluate("()=>{closeSheet(true);shExtra()}"); await pg.wait_for_timeout(120)
    await pg.select_option('#xDebt', did); await pg.fill('#xAmt', str(int(monto))); await pg.wait_for_timeout(60)
    n0 = await pg.evaluate("()=>S.payments.length")
    await pg.evaluate("()=>{const b=document.querySelector('#sheet.open #xFromSeg [data-v=otro]');if(b)b.click();}")  # 6v8.78 (P210): «¿De dónde salió esta plata?» → «De otro lado», el pago extra de siempre (K175, 29 nov)
    await pg.evaluate("()=>document.querySelector('[data-action=extra-confirm]').click()"); await pg.wait_for_timeout(150)
    n1 = await pg.evaluate("()=>S.payments.length")
    if n1 != n0 + 1: raise AssertionError(f'Pago extra no guardó {did}: {n0} → {n1}')
    await pg.wait_for_timeout(800)  # la capa 26 no acepta el mismo guardar antes de 700 ms
    await pg.evaluate("()=>closeSheet(true)")

def mes_abs(ym, m): y, mm = map(int, ym.split('-')); k = mm - 1 + m - 1; return '%04d-%02d' % (y + k // 12, k % 12 + 1)
def debs(st): return [dict(d, balance=D(str(d['balance']))) for d in st['debts']]

async def main():
    rng = random.Random(int(os.environ.get('SEMILLA', '1'))); N = int(os.environ.get('N', '60')); SOLO = {int(x) for x in os.environ.get('SOLO', '').split(',') if x}
    cuenta = dict(casos=0, fallas=0, n2=0, f3=0, f4=0, modelo=0, negativo=0, poliza=0, polizas_probadas=0); fallas = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        for k in range(N):
            c = generar(rng)
            if SOLO and k not in SOLO: continue
            lang = 'en' if k % 5 == 4 else 'es'; f = []
            ctx, pg = await abrir(b, estado(c['ds'], c['gone'], c['bud'], c['met'], lang), '2026-10-14')
            filas0 = {x['id']: x for x in await pg.evaluate(FILAS)}
            # 1. los pagos de este mes, con las hojas de la app y en orden: plata extra de antes, pagos normales, plata extra de después
            for d, mo, x in zip(c['ds'], c['modos'], c['xs']):
                if mo == 'extra_antes': await extra(pg, d['id'], min(x, int(d['balance'])))
            for d, mo, x in zip(c['ds'], c['modos'], c['xs']):
                st = json.loads(await pg.evaluate(LEER, KEY)); dd = next(y for y in st['debts'] if y['id'] == d['id'])
                fila = await pg.evaluate("i=>{const x=monthPayments().find(r=>r.d.id===i);return x?{amount:x.amount,paid:!!x.paid}:null}", d['id'])
                parte = fila['amount'] if fila and not fila['paid'] else 0
                debe = int(dd['balance'] + float(M.interes(dd['balance'], d['apr'])) + d['ins'])
                monto = {'medias': round(parte / 2), 'medias_extra': round(parte / 2), 'justo': parte, 'extra_antes': parte, 'extra_despues': parte, 'demas': min(debe, parte + (x if x != 'casi' else 30000))}.get(mo, 0)
                if monto and monto > 0 and dd['balance'] > .005:
                    if mo == 'medias' and d['type'] == 'loan' and d['ins'] > 0:   # 8e.4: el segundo pago del mes trae la póliza que falta
                        await ya_pague(pg, d['id'], monto); st2 = json.loads(await pg.evaluate(LEER, KEY)); pagada = sum(q.get('ins', 0) for q in st2['payments'] if q['debt'] == d['id'] and not q.get('extra'))
                        pol = await pg.evaluate("i=>{closeSheet(true);shPay(i,1000);const e=document.querySelector('#pIns');const v=e?e.value:null;closeSheet(true);return v}", d['id'])
                        cuenta['polizas_probadas'] += 1; esp = max(0, d['ins'] - pagada)
                        if pol is None or abs(float(re.sub(r'[^\d.]', '', pol) or 0) - esp) > .005: f.append(f'8e.4: la hoja trae póliza {pol} y faltan {esp}'); cuenta['poliza'] += 1
                    else: await ya_pague(pg, d['id'], monto)
            for d, mo, x in zip(c['ds'], c['modos'], c['xs']):
                if mo in ('extra_despues', 'solo_extra', 'medias_extra'):
                    st = json.loads(await pg.evaluate(LEER, KEY)); dd = next(y for y in st['debts'] if y['id'] == d['id'])
                    if x == 'casi':                              # que quede menos que lo que falta de su fila (la fila pasa a «con esto queda en cero»)
                        fila = await pg.evaluate("i=>{const x=monthPayments().find(r=>r.d.id===i);return x?x.amount:0}", d['id']); x = max(1000, int(dd['balance']) - max(0, int(fila) - 500))
                    if dd['balance'] > .5: await extra(pg, d['id'], min(x, int(dd['balance'])))
            st = json.loads(await pg.evaluate(LEER, KEY))
            if not any(d['balance'] > .005 for d in st['debts']): await ctx.close(); continue
            cuenta['casos'] += 1
            m_oct = await pg.evaluate(MES_FIN); q = await pg.evaluate("()=>planEndQ(S.debts,S.budget,S.method,plan(),monthPayments()).q")
            # N2: un mínimo que no cubre interés más póliza (la app no suma al saldo lo que el pago no cubre: F4 puede fallar, F3 no)
            n2 = any(d['type'] != 'cuotas' and D(str(d['min'])) < M.interes(D(str(d['balance'])), d['apr']) + D(str(d['ins'])) for d in st['debts'] if d['balance'] > .005)
            cuenta['n2'] += n2
            # (1) contra el modelo, con los pagos que guardó la app
            g = sum((D(str(p_['total'])) for p_ in st['payments'] if p_['debt'] == 'q0'), D(0)).quantize(D(1))
            NB = M.terminas_b(debs(st), st['payments'], YM, c['bud'], c['met'], gone=g)
            if q and NB is not None and NB != m_oct: f.append(f'Terminás: la app {m_oct} meses y el modelo {NB}'); cuenta['modelo'] += 1
            # (4) ¿Y si…?
            ysi = None
            if await pg.query_selector('#planCard [data-action=whatif], #view .rc-acciones [data-action=whatif]') is None:
                await pg.click('#nav [data-tab=debts]'); await pg.wait_for_timeout(200)
            if await pg.query_selector('#planCard [data-action=whatif], #view .rc-acciones [data-action=whatif]'):
                await pg.click('#planCard [data-action=whatif], #view .rc-acciones [data-action=whatif]'); await pg.wait_for_timeout(250)
                if await pg.query_selector('#wAmt'):
                    chips = await pg.evaluate("()=>[...document.querySelectorAll('[data-action=whatif][data-k]')].map(b=>b.dataset.k)")
                    if 'extra' in chips:
                        await pg.fill('#wAmt', str(c['monto'])); await pg.wait_for_timeout(200)
                        ysi = await pg.evaluate("()=>document.querySelector('#wRes').innerText.replace(/\\s+/g,' ').trim()")
                await pg.evaluate("()=>closeSheet(true)")
            if ysi and re.search(r'₡-\d', ysi): f.append(f'¿Y si…? dice un ahorro negativo: {ysi[:120]}'); cuenta['negativo'] += 1
            # (2) F3: pagar lo que falta de «Cuánto va» con la hoja de «Ya pagué»
            cero = [x['id'] for x in await pg.evaluate("()=>monthPayments().filter(x=>!x.d.gone&&!x.paid&&x.clears).map(x=>({id:x.d.id}))")]
            for x in await pg.evaluate(FILAS):
                if x['gone'] or x['paid'] or x['amount'] <= 0: continue
                await ya_pague(pg, x['id'], x['amount'])
            st_c = json.loads(await pg.evaluate(LEER, KEY))
            for i in cero:
                bal = next(y['balance'] for y in st_c['debts'] if y['id'] == i)
                if bal > 1: f.append(f'(6) la fila de {i} decía «con esto queda en cero» y después de pagarla quedan ₡{bal:,.2f}'); cuenta['cero'] = cuenta.get('cero', 0) + 1
            cuenta['filas_cero'] = cuenta.get('filas_cero', 0) + len(cero)
            m_pag = await pg.evaluate(MES_FIN); st_pag = await pg.evaluate(LEER, KEY); errs = list(pg.errs); await ctx.close()
            # (3) F4: el 3 nov
            ctx, pg = await abrir(b, json.loads(st_pag), '2026-11-03'); m_nov = await pg.evaluate(MES_FIN); errs += pg.errs; await ctx.close()
            # ronda 4: «Terminás» en 0 meses = ya todo en cero (si se pagó todo en octubre, eso es octubre); un valor que no es número es una falla, no un error de la prueba
            todo0 = not any(y['balance'] > .005 for y in json.loads(st_pag)['debts'])
            malos = [n_ for n_, v_ in (('hoy', m_oct), ('al pagar', m_pag), ('3 nov', m_nov)) if not isinstance(v_, (int, float)) or v_ != v_]
            inf = [v_ == float('inf') for v_ in (m_oct, m_pag, m_nov)]
            if not malos and any(inf):                            # «el plan no termina»: tiene que decirlo en los tres momentos y el modelo también (None)
                if not all(inf) or NB is not None: f.append(f'«Terminás» infinito solo en parte o contra el modelo: {m_oct}, {m_pag}, {m_nov}, modelo {NB}')
                cuenta['no_termina'] = cuenta.get('no_termina', 0) + 1; malos = ['inf']; fo = fp = fn = 'no termina'
            if malos and malos != ['inf']:
                f.append(f'«Terminás» no es un número ({", ".join(malos)}): {m_oct}, {m_pag}, {m_nov}'); cuenta['nan'] = cuenta.get('nan', 0) + 1; fo = fp = fn = '?'
            elif not malos:
                fo, fp, fn = mes_abs('2026-10', m_oct), mes_abs('2026-10', 1 if (m_pag == 0 and todo0) else m_pag), mes_abs('2026-11', m_nov)
            if not malos and fo != fp: f.append(f'F3: {fo} → {fp} al pagar lo que falta de «Cuánto va»' + (' (N2)' if n2 else '')); cuenta['f3'] += 1
            if not malos and fp != fn: f.append(f'F4: {fp} → {fn} el 3 nov' + (' (N2)' if n2 else '')); cuenta['f4'] += 1
            if errs: f.append(f'errores: {errs[:2]}')
            out = dict(k=k, lang=lang, met=c['met'], bud=c['bud'], modos=c['modos'], quitada=bool(c['gone']), q=q, n2=n2, N=m_oct, modelo=NB, fechas=[fo, fp, fn], ysi=(ysi or '')[:140], fallas=f)
            print(json.dumps(out, ensure_ascii=False), flush=True)
            if f: cuenta['fallas'] += 1; fallas.append(dict(out, inicio=c, est=json.loads(st_pag)))
        await b.close()
    print('RESUMEN', json.dumps(cuenta, ensure_ascii=False))
    if os.environ.get('FALLAS'): json.dump(fallas, open(os.environ['FALLAS'], 'w'), ensure_ascii=False, indent=1)
    # K078 (13 nov): antes salía con código 0 aunque hubiera fallas.
    assert cuenta['casos'] > 0, 'ronda4/medias_extra.py: no corrió ningún caso'
    assert not fallas, 'ronda4/medias_extra.py: ' + str(len(fallas)) + ' casos con fallas: ' + ', '.join(str(x['k']) for x in fallas)
asyncio.run(main())
