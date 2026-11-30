# Prueba del revisor, ronda 3 (15 oct): los números de ¿Y si…? «Me cayó plata extra» (17c y 8e.2), de punta a punta en la app.
# Mismos estados al azar que extras_azar.py (con los pagos del mes anotados con las hojas de la app). Después:
#   (1) ¿Y si…? con un monto: se leen las partes («Esa plata va a X» o «una vez por deuda: ₡a a X y ₡b a Y»), «N meses antes» y «₡I menos de intereses»;
#   (2) se anotan esas partes con «Anotar un pago extra», como dice el texto, y se lee «Terminás» otra vez: tiene que bajar N meses (17c);
#   (3) «₡I menos» contra modelo.py: intereses del plan de «Terminás» (8e.1 B) antes menos después de anotar las partes (8e.2), redondeado al colón;
#   (4) «Con ₡N quedan pagadas todas tus deudas»: las partes suman N; al anotarlas «Terminás» dice este mes, y al pagar lo que falta de «Cuánto va» todo queda en cero (6e8).
#   (5) ronda 4 (16 oct), spec 8e.6: la parte de cada deuda que queda en cero = saldo de hoy + interés que falta (el de su base F1 al colón, menos el anotado, piso 0)
#       + póliza que falta (8e.4) − lo que falta de su fila, hacia arriba, piso 0 (con el pago del mes completo, el saldo de hoy); la última nombrada recibe a lo sumo eso.
#       Y la hoja «Anotar un pago extra» acepta cada parte (el saldo baja justo esa parte).
#   (6) ronda 5 (16 oct), spec 8e.8: si los intereses suben, la frase dice «pagás ₡I más de intereses» (se lee como −I y se compara igual);
#       se cuenta cada variante de la frase. SESGO=h7: bola de nieve con una deuda barata y pequeña y otras caras (donde sale H7).
# Solo en español (el texto se lee con expresiones simples). Uso: CHROME=... APP=/ruta/index.html N=60 SEMILLA=1 python3 ysi_azar.py
import asyncio, os, sys, json, re, random, threading, functools, shutil, tempfile
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_CEILING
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

def variante(txt):
    """8e.8: qué frase de ¿Y si…? salió (sin _more / con _more). K078: con los textos de las cajitas (6n.11, T5); los nombres de las variantes son los de antes."""
    if not txt: return None
    if txt.startswith('Quedan pagadas todas tus deudas'): return 'todas'
    if re.match(r'.+? queda en cero\. Los otros ₡[\d,]+ van a ', txt): v = 'spill'
    elif re.match(r'Quedan en cero .+?\. Los otros ₡[\d,]+ van a ', txt): v = 'spill_n'
    elif re.match(r'.+? queda en cero\.', txt): v = 'paid1+gain'
    elif txt.startswith('Quedan en cero '): v = 'paidn+gain'
    elif txt.startswith('Va a '): v = 'none' if 'no cambia' in txt else 'r'
    elif solo_cuotas(txt): v = 'gain(cuotas)'
    else: return 'otra'
    if v not in ('r', 'none') and 'no cambia' in txt: v += '_same'
    return v + ('_more' if 'Más intereses' in txt else '')

def generar(rng):
    if os.environ.get('SESGO') == 'h7': return generar_h7(rng)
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
    modos = [rng.choice(['nada', 'medias', 'justo', 'justo', 'demas', 'extra_antes', 'extra_despues', 'solo_extra']) for d in ds]
    xs = [rng.choice([5000, 30000, 100000]) for d in ds]
    gone = [dict(id='g0', debt='q0', name='Quitada', date='2026-10-04', total=rng.choice([10000, 60000, 200000]), interest=0, ins=0, extra=False)] if rng.random() < .3 else []
    return dict(ds=ds, bud=bud, met=met, modos=modos, xs=xs, gone=gone, monto=rng.choice([1000, 15000, 60000, 300000]))

def generar_h7(rng):
    """8e.8: bola de nieve; la primera deuda es barata (0 % o 12 %) y pequeña; las otras cobran caro y son más grandes"""
    n = rng.choice([2, 3, 3]); ds = []
    for k in range(n):
        if k == 0:
            tipo = rng.choice(['card', 'loan']); bal = rng.randrange(20, 250) * 1000; apr = rng.choice([0, 0, 12])
        else:
            tipo = rng.choice(['card', 'loan']); bal = rng.randrange(100, 900) * 1000; apr = rng.choice([24, 30, 36, 36.48])
        mn = max(5000, round(bal * rng.choice([.03, .05, .1]) / 1000) * 1000)
        if rng.random() < .25: mn += 0.45
        ins = rng.choice([0, 1500]) if tipo == 'loan' else 0
        ds.append(dict(id='d%d' % k, onb=False, name=NOMBRES[k], type=tipo, balance=bal, apr=apr, min=mn, due=15, ins=ins))
    bud = sum(int(M.minimo_visible(d, d['balance'])) for d in ds) + rng.choice([0, 10000, 40000, 120000])
    modos = [rng.choice(['nada', 'nada', 'medias', 'justo', 'demas', 'extra_despues']) for d in ds]
    xs = [rng.choice([5000, 30000, 100000]) for d in ds]
    return dict(ds=ds, bud=bud, met='snowball', modos=modos, xs=xs, gone=[], monto=rng.choice([5000, 15000, 30000, 60000, 120000, 300000, rng.randrange(1, 400) * 1000]))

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
        await pg.wait_for_timeout(800)
        await pg.evaluate("()=>document.querySelector('#sheet.open [data-action=pay-all][data-v=\"0\"]').click()"); await pg.wait_for_timeout(150)
    n1 = await pg.evaluate("()=>S.payments.length")
    if n1 != n0 + 1: raise AssertionError(f'Ya pagué no guardó {did}: {n0} → {n1}')
    await pg.wait_for_timeout(800)
    await pg.evaluate("()=>closeSheet(true)"); return pol

async def extra(pg, did, monto):
    antes = await pg.evaluate("i=>S.debts.find(d=>d.id===i).balance", did)
    await pg.evaluate("()=>{closeSheet(true);shExtra()}"); await pg.wait_for_timeout(120)
    await pg.select_option('#xDebt', did); await pg.fill('#xAmt', str(int(monto))); await pg.wait_for_timeout(60)
    n0 = await pg.evaluate("()=>S.payments.length")
    await pg.evaluate("()=>{const b=document.querySelector('#sheet.open #xFromSeg [data-v=otro]');if(b)b.click();}")  # 6v8.78 (P210): «¿De dónde salió esta plata?» → «De otro lado», el pago extra de siempre (K175, 29 nov)
    await pg.evaluate("()=>document.querySelector('[data-action=extra-confirm]').click()"); await pg.wait_for_timeout(150)
    n1 = await pg.evaluate("()=>S.payments.length")
    if n1 != n0 + 1: raise AssertionError(f'Pago extra no guardó {did}: {n0} → {n1}')
    await pg.wait_for_timeout(800)
    await pg.evaluate("()=>closeSheet(true)")
    despues = await pg.evaluate("i=>S.debts.find(d=>d.id===i).balance", did)
    return abs((antes - despues) - min(int(monto), antes)) < .006                # True: la hoja anotó el monto (o lo que debía, si era menos)

def need_86(st, filas, did):
    """8e.6, leído del spec (ronda 4): lo que hay que anotar a una deuda para dejarla en cero"""
    d = next(x for x in st['debts'] if x['id'] == did); pays = st['payments']
    fila = next((x for x in filas if x['id'] == did and not x['gone']), None); hoy = D(str(d['balance']))
    if fila and fila['paid']: return int(hoy.to_integral_value(ROUND_CEILING))
    regs = [p for p in pays if p['debt'] == did and not p.get('extra') and p['date'].startswith(YM)]
    rec = sum((D(str(p.get('interest', 0))) for p in regs), D(0))
    f1 = hoy + sum((max(D(0), D(str(p['total'])) - D(str(p.get('interest', 0))) - D(str(p.get('ins', 0)))) for p in regs), D(0))
    i_f1 = (f1 * D(str(d['apr'])) / 1200).quantize(D(1), ROUND_HALF_UP)               # como lo trae «Ya pagué»: al colón
    i_falta = max(D(0), i_f1 - rec)
    pf = M.poliza_falta(d, pays, YM)
    falta = D(str(fila['amount'])) if fila else D(0)
    return int(max(D(0), (hoy + i_falta + pf - falta).to_integral_value(ROUND_CEILING)))

def chequeo_86(st, filas, partes, todas):
    """partes en el orden del texto; todas menos la última (o todas, con «quedan pagadas todas») tienen que ser lo de 8e.6"""
    f = []; ks = list(partes.keys())
    for j, did in enumerate(ks):
        n = need_86(st, filas, did); a = partes[did]
        if (todas or j < len(ks) - 1) and a != n: f.append(f"8e.6: a {did} le pide ₡{a:,} y el spec da ₡{n:,}")
        if not todas and j == len(ks) - 1 and a > n: f.append(f"8e.6: a {did} (la última) le da ₡{a:,}, más que lo de 8e.6 ₡{n:,}")
    return f

def mes_abs(ym, m): y, mm = map(int, ym.split('-')); k = mm - 1 + m - 1; return '%04d-%02d' % (y + k // 12, k % 12 + 1)
def debs(st): return [dict(d, balance=D(str(d['balance']))) for d in st['debts']]

NOMBRE_RE = '(Tarjeta Roja|Banco Azul|Moto Verde)'
# K078 (13 nov): el lector de antes buscaba las frases largas de antes de las cajitas («Con ₡X quedan pagadas…», «Pagás ₡X menos de intereses»,
# «Terminás N meses antes», «Esa plata va a»). Desde la v7.65 ¿Y si…? sale con cajitas (spec 6n.11, tabla T5) y ese lector no leía ningún caso:
# 0 de 59, y la prueba salía con código 0 sin haber comparado nada. Este lee los textos de hoy (T5):
#   línea «Va a {name}.», «{name} queda pagada.», «Quedan pagadas {names}.» (con «Los otros {rest} van a {next}.» o sin eso) o «Quedan pagadas todas tus deudas.»
#   (con «Los otros {rest} son tuyos: ponelos en tu ahorro.» o sin eso); cajitas «Terminás antes» → «1 mes» / «{n} meses» y «Menos intereses» o «Más intereses» (8e.8) → ₡;
#   sin cajita de meses, «El mes en que terminás todo no cambia.»; sin cajita de intereses, el número redondeado es ₡0 (T5);
#   abajo, «una vez por deuda: ₡a a X y ₡b a Y.» (wi_extra_how). Solo compras a cuotas (sin línea, cierre de v7.60 D1) no se lee: no nombra a nadie.
def solo_cuotas(txt):
    """T5, «Solo compras a cuotas»: sin línea; solo la cajita «Terminás antes» o «El mes en que terminás todo no cambia.»"""
    return bool(txt) and (txt.startswith('Terminás antes') or txt.startswith('El mes en que terminás todo no cambia'))

def partes_how(txt, nombres_id):
    partes = {}
    if 'una vez por deuda:' in txt:
        for a, n in re.findall(r'₡([\d,]+) a ' + NOMBRE_RE, txt.split('una vez por deuda:', 1)[1]): partes[nombres_id[n]] = partes.get(nombres_id[n], 0) + int(a.replace(',', ''))
    return partes

def leer_ysi(txt, monto, nombres_id):
    """partes {id: monto}, meses antes (0 si no cambia), interés menos (negativo si dice «Más intereses»); None si el texto no es de los que se leen"""
    m_t = re.match(r'Quedan pagadas todas tus deudas\.(?: Los otros ₡([\d,]+) son tuyos: ponelos en tu ahorro\.)?', txt)
    if m_t:                                                     # 6e8: anotar las partes y pagar lo que falta de «Cuánto va» deja todo en cero
        resto = int(m_t.group(1).replace(',', '')) if m_t.group(1) else 0
        return dict(todas=True, need=monto - resto, partes=partes_how(txt, nombres_id))   # lo que hace falta = el monto menos lo que sobra
    m_i = re.search(r'(Menos|Más) intereses ₡([\d,]+)', txt)
    di = int(m_i.group(2).replace(',', '')) * (-1 if m_i.group(1) == 'Más' else 1) if m_i else 0   # 8e.8: «Más intereses» = los intereses suben
    m_m = re.search(r'Terminás antes (\d+) mes(?:es)?\b', txt); dm = int(m_m.group(1)) if m_m else (0 if 'El mes en que terminás todo no cambia.' in txt else None)
    if dm is None: return None
    m_v = re.match(r'Va a ' + NOMBRE_RE + r'\.', txt)
    if m_v: partes = {nombres_id[m_v.group(1)]: monto}
    elif re.match(NOMBRE_RE + r' queda en cero\.|Quedan en cero ', txt):
        partes = partes_how(txt, nombres_id)
        if not partes: return None
    else: return None
    return dict(partes=partes, dm=dm, di=di)

async def ysi_texto(pg, monto):
    if await pg.query_selector('#planCard [data-action=whatif], #view .rc-acciones [data-action=whatif]') is None:
        await pg.click('#nav [data-tab=debts]'); await pg.wait_for_timeout(200)
    txt = None
    if await pg.query_selector('#planCard [data-action=whatif], #view .rc-acciones [data-action=whatif]'):
        await pg.click('#planCard [data-action=whatif], #view .rc-acciones [data-action=whatif]'); await pg.wait_for_timeout(250)
        if await pg.query_selector('#wAmt'):
            chips = await pg.evaluate("()=>[...document.querySelectorAll('[data-action=whatif][data-k]')].map(b=>b.dataset.k)")
            if 'extra' in chips:
                await pg.fill('#wAmt', str(monto)); await pg.wait_for_timeout(200)
                txt = await pg.evaluate("()=>document.querySelector('#wRes').innerText.replace(/\\s+/g,' ').trim()")
        await pg.evaluate("()=>closeSheet(true)")
    return txt

INT_APP = "()=>{const e=planEndQ(S.debts,S.budget,S.method,plan(),monthPayments());return {i:e.R.interest,q:e.q}}"

async def main():
    rng = random.Random(int(os.environ.get('SEMILLA', '1'))); N = int(os.environ.get('N', '60')); SOLO = {int(x) for x in os.environ.get('SOLO', '').split(',') if x}
    cuenta = dict(casos=0, leidos=0, fallas=0, meses=0, interes_modelo=0, interes_app=0, terminas_modelo=0, n2=0); fallas = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        for k in range(N):
            c = generar(rng)
            if SOLO and k not in SOLO: continue
            f = []
            ctx, pg = await abrir(b, estado(c['ds'], c['gone'], c['bud'], c['met'], 'es'), '2026-10-14')
            for d, mo, x in zip(c['ds'], c['modos'], c['xs']):
                if mo == 'extra_antes': await extra(pg, d['id'], min(x, int(d['balance'])))
            for d, mo, x in zip(c['ds'], c['modos'], c['xs']):
                st = json.loads(await pg.evaluate(LEER, KEY)); dd = next(y for y in st['debts'] if y['id'] == d['id'])
                fila = await pg.evaluate("i=>{const x=monthPayments().find(r=>r.d.id===i);return x?{amount:x.amount,paid:!!x.paid}:null}", d['id'])
                parte = fila['amount'] if fila and not fila['paid'] else 0
                debe = int(dd['balance'] + float(M.interes(dd['balance'], d['apr'])) + d['ins'])
                monto = {'medias': round(parte / 2), 'justo': parte, 'extra_antes': parte, 'extra_despues': parte, 'demas': min(debe, parte + x)}.get(mo, 0)
                if monto and monto > 0 and dd['balance'] > .005: await ya_pague(pg, d['id'], monto)
            for d, mo, x in zip(c['ds'], c['modos'], c['xs']):
                if mo in ('extra_despues', 'solo_extra'):
                    st = json.loads(await pg.evaluate(LEER, KEY)); dd = next(y for y in st['debts'] if y['id'] == d['id'])
                    if dd['balance'] > .5: await extra(pg, d['id'], min(x, int(dd['balance'])))
            st = json.loads(await pg.evaluate(LEER, KEY))
            if not any(d['balance'] > .005 for d in st['debts']): await ctx.close(); continue
            cuenta['casos'] += 1
            n2 = any(d['type'] != 'cuotas' and D(str(d['min'])) < M.interes(D(str(d['balance'])), d['apr']) + D(str(d['ins'])) for d in st['debts'] if d['balance'] > .005); cuenta['n2'] += n2
            g = sum((D(str(p_['total'])) for p_ in st['payments'] if p_['debt'] == 'q0'), D(0)).quantize(D(1))
            m0 = await pg.evaluate(MES_FIN); a0 = await pg.evaluate(INT_APP)
            filas0 = await pg.evaluate(FILAS)
            txt = await ysi_texto(pg, c['monto']); ids = {d['name']: d['id'] for d in st['debts']}
            r = leer_ysi(txt, c['monto'], ids) if txt else None
            out = dict(k=k, met=c['met'], bud=c['bud'], modos=c['modos'], quitada=bool(c['gone']), n2=n2, monto=c['monto'], ysi=(txt or '')[:220], variante=variante(txt))
            if out['variante']: cuenta.setdefault('variantes', {}); cuenta['variantes'][out['variante']] = cuenta['variantes'].get(out['variante'], 0) + 1
            if txt and re.search(r'₡-\d', txt): f.append('8e.8: dice un número negativo')
            if r is None:
                out['leido'] = False
                if txt and not solo_cuotas(txt): f.append(f'[lector] no reconoce el texto de ¿Y si…?: «{txt[:120]}»'); cuenta['no_leidos'] = cuenta.get('no_leidos', 0) + 1   # K078
                out['fallas'] = f; print(json.dumps(out, ensure_ascii=False), flush=True); await ctx.close()
                if f: cuenta['fallas'] += 1; fallas.append(dict(out, inicio=c, est=st))
                continue
            if r.get('todas'):                                  # «Con ₡N quedan pagadas todas tus deudas»
                cuenta['todas'] = cuenta.get('todas', 0) + 1; out.update(leido=True, todas=True, need=r['need'], partes=r['partes'])
                if sum(r['partes'].values()) != r['need']: f.append(f"todas: las partes suman ₡{sum(r['partes'].values()):,} y el texto dice ₡{r['need']:,}")
                f86 = chequeo_86(st, filas0, r['partes'], True); f += f86; cuenta['f86'] = cuenta.get('f86', 0) + bool(f86); cuenta['partes86'] = cuenta.get('partes86', 0) + len(r['partes'])
                for did, a in r['partes'].items():
                    st_ = json.loads(await pg.evaluate(LEER, KEY)); dd = next(y for y in st_['debts'] if y['id'] == did)
                    if dd['balance'] > .005 and not await extra(pg, did, a): f.append(f'la hoja no anotó ₡{a:,} a {did} (debe ₡{dd["balance"]:,})'); cuenta['rechazo'] = cuenta.get('rechazo', 0) + 1
                m1 = await pg.evaluate(MES_FIN)
                for x in await pg.evaluate(FILAS):
                    if x['gone'] or x['paid'] or x['amount'] <= 0: continue
                    await ya_pague(pg, x['id'], x['amount'])
                st1 = json.loads(await pg.evaluate(LEER, KEY)); quedan = {d['name']: d['balance'] for d in st1['debts'] if d['balance'] > .005}; errs = list(pg.errs); await ctx.close()
                out.update(m1=m1, quedan=quedan)
                if m1 not in (0, 1): f.append(f'todas: después de anotar las partes «Terminás» dice {m1} meses')   # 0: ya todo en cero
                if any(v > 1 for v in quedan.values()): f.append(f'todas: después de pagar lo que falta quedan saldos {quedan}')
                if errs: f.append(f'errores: {errs[:2]}')
                out['fallas'] = f; print(json.dumps(out, ensure_ascii=False), flush=True)
                if f: cuenta['fallas'] += 1; fallas.append(dict(out, inicio=c, est=st))
                continue
            cuenta['leidos'] += 1; out.update(leido=True, partes=r['partes'], dm=r['dm'], di=r['di'])
            f86 = chequeo_86(st, filas0, r['partes'], False); f += f86; cuenta['f86'] = cuenta.get('f86', 0) + bool(f86); cuenta['partes86'] = cuenta.get('partes86', 0) + len(r['partes'])
            out['need86'] = {did: need_86(st, filas0, did) for did in r['partes']}
            I0 = M.interes_b(debs(st), st['payments'], YM, c['bud'], c['met'], gone=g); N0 = M.terminas_b(debs(st), st['payments'], YM, c['bud'], c['met'], gone=g)
            # (2) anotar las partes como dice el texto
            for did, a in r['partes'].items():
                st_ = json.loads(await pg.evaluate(LEER, KEY)); dd = next(y for y in st_['debts'] if y['id'] == did)
                if dd['balance'] > .005 and not await extra(pg, did, a): f.append(f'la hoja no anotó ₡{a:,} a {did} (debe ₡{dd["balance"]:,})'); cuenta['rechazo'] = cuenta.get('rechazo', 0) + 1
            m1 = await pg.evaluate(MES_FIN); a1 = await pg.evaluate(INT_APP); st1 = json.loads(await pg.evaluate(LEER, KEY))
            I1 = M.interes_b(debs(st1), st1['payments'], YM, c['bud'], c['met'], gone=g); N1 = M.terminas_b(debs(st1), st1['payments'], YM, c['bud'], c['met'], gone=g)
            errs = list(pg.errs); await ctx.close()
            out.update(m0=m0, m1=m1, N0=N0, N1=N1, q=[a0['q'], a1['q']], int_app=[round(a0['i'], 2), round(a1['i'], 2)], int_modelo=[str(I0), str(I1)])
            if any(d['balance'] > .005 for d in st1['debts']) and m0 - m1 != r['dm']: f.append(f"17c: dice {r['dm']} meses antes y al anotarlo «Terminás» baja {m0 - m1} ({m0} → {m1})"); cuenta['meses'] += 1
            if N0 is not None and N1 is not None and (N0 != m0 or N1 != m1): f.append(f'Terminás: app {m0}/{m1}, modelo {N0}/{N1}'); cuenta['terminas_modelo'] += 1
            if I0 is not None and I1 is not None:
                dmod = int((I0 - I1).quantize(D(1), rounding='ROUND_HALF_UP'))
                out['di_modelo'] = dmod
                if dmod != r['di']: f.append(f"8e.2: dice ₡{r['di']:,} menos y el modelo da ₡{dmod:,}"); cuenta['interes_modelo'] += 1
            dapp = int((D(str(a0['i'])) - D(str(a1['i']))).quantize(D(1), rounding='ROUND_HALF_UP')); out['di_app_despues'] = dapp   # como money(): .5 sube
            if a0['q'] == a1['q'] and dapp != r['di']: f.append(f"8e.2: dice ₡{r['di']:,} menos y al anotarlo los intereses del plan bajan ₡{dapp:,}"); cuenta['interes_app'] += 1
            if errs: f.append(f'errores: {errs[:2]}')
            out['fallas'] = f; print(json.dumps(out, ensure_ascii=False), flush=True)
            if f: cuenta['fallas'] += 1; fallas.append(dict(out, inicio=c, est=st))
        await b.close()
    print('RESUMEN', json.dumps(cuenta, ensure_ascii=False))
    if os.environ.get('FALLAS'): json.dump(fallas, open(os.environ['FALLAS'], 'w'), ensure_ascii=False, indent=1)
    # K078 (13 nov): antes salía con código 0 aunque no leyera nada (0 de 59 desde las cajitas de la v7.65) y aunque hubiera fallas.
    assert cuenta['leidos'] + cuenta.get('todas', 0) > 0, 'ronda5/ysi_azar.py: no leyó ningún ¿Y si…? (0 de ' + str(cuenta['casos']) + '): el lector no reconoce los textos de la app'
    assert not fallas, 'ronda5/ysi_azar.py: ' + str(len(fallas)) + ' casos con fallas: ' + ', '.join(str(x['k']) for x in fallas)
asyncio.run(main())
