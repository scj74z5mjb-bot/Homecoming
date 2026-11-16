"""Control de 6bn.2 con estados reales: la v7.113 y la v7.114 lado a lado, mismo estado y mismo reloj.
Uso: python3 dif6bn2.py <app113> <app114> <salida.jsonl> [N azar] [semilla] [desde] [hasta]
Por estado guarda, de las dos versiones: wiNeed y el resto r de cada deuda, extraTarget, moreNobody, targetDebt, wiOrder, aguiParts,
la sugerencia del aguinaldo (texto), la deuda marcada en «Anotar un pago extra», ¿Y si…? «Pongo un pago extra» con 6 montos, y el texto
de las cuatro pestañas. Solo lee la app; no la cambia."""
import asyncio, json, os, random, sys, threading, functools, math
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.async_api import async_playwright

CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
KEY = 'homecoming.v7.proto'

def servir(carpeta):
    class Q(SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    h = functools.partial(Q, directory=carpeta)
    s = ThreadingHTTPServer(('127.0.0.1', 0), h)
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return f'http://127.0.0.1:{s.server_address[1]}'

def deuda(id, name, type, balance, mn, due, apr=30, ins=0, **k):
    d = {'id': id, 'onb': False, 'name': name, 'type': type, 'balance': balance, 'apr': apr, 'min': mn, 'due': due, 'ins': ins}
    d.update(k); return d

def estado(debts, payments, **k):
    e = {'lang': 'es', 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': 'Ana', 'nameAsked': True, 'salary': 1500000, 'hours': 173,
         'essentials': 400000, 'payday': 30, 'budget': 100000, 'method': 'snowball', 'planDone': True, 'debts': debts,
         'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'dismissed': {'yearly': True}, 'aguinaldo': 0, 'payments': payments, 'toured': True,
         'tips': {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}}
    e.update(k); return e

def pago(id, debt, date, total, interest=0, **k):
    p = {'id': id, 'debt': debt, 'date': date, 'total': total, 'interest': interest, 'ins': 0}; p.update(k); return p

FECHAS = ['2026-11-10', '2026-11-30', '2026-12-01', '2026-12-05', '2026-12-15', '2026-12-31', '2027-01-15']
TASAS = [0, 12, 20, 24, 25, 30, 36, 36.5, 40, 42.52, 45, 49, 51.51]

def c2(x):
    return round(x * 100) / 100

def gen(rng, i):
    hoy = FECHAS[i % len(FECHAS)]
    ym = hoy[:7]
    dol = rng.random() < .25
    f = 1 / 520 if dol else 1
    nd = rng.choice([1, 2, 2, 3, 3, 4])
    debts, pays = [], []
    for k in range(nd):
        r = rng.random()
        if r < .3:
            bal = rng.uniform(5, 150000) * f              # chica: el plan la puede terminar este mes
        elif r < .38:
            bal = rng.uniform(.01, 3) * (1 if not dol else .02) # céntimos (H6)
        else:
            bal = math.exp(rng.uniform(math.log(50000), math.log(30000000))) * f
        bal = c2(bal) if rng.random() < .75 else float(round(bal))
        bal = max(bal, .01)
        typ = 'cuotas' if rng.random() < .08 else rng.choice(['card', 'card', 'loan'])
        apr = 0 if typ == 'cuotas' else (rng.choice(TASAS) if rng.random() < .7 else round(rng.uniform(0, 55), 2))
        mn = c2(max(0, bal * rng.uniform(.01, .09))) if rng.random() < .93 else 0
        if typ == 'cuotas':
            mn = c2(bal / rng.choice([3, 6, 12])) if bal > 1 else bal
        ins = c2(rng.uniform(500, 15000) * f) if (typ == 'loan' and rng.random() < .3) else 0
        nm = ['Grande', 'Chica', 'Visa', 'Banco', 'Moto'][k]
        d = deuda(f'd{k}', nm, typ, bal, mn, rng.choice([1, 5, 10, 15, 20, 28, 30]), apr=apr, ins=ins)
        if typ == 'cuotas':
            d['cuota'] = mn; d['cuotas'] = max(1, round(bal / mn)) if mn else 1
        debts.append(d)
    smin = sum(min(d['min'], d['balance']) + d['ins'] for d in debts)
    small = min(debts, key=lambda d: d['balance'])
    modo = rng.random()
    if modo < .35:     # alcanza justo para terminar la chica (más un poco)
        budget = smin + (small['balance'] - min(small['min'], small['balance'])) + small['balance'] * .05 + rng.uniform(0, 300000 * f)
    elif modo < .45:
        budget = smin * rng.uniform(.6, .99)             # no alcanza
    else:
        budget = smin * rng.uniform(1, 3) + rng.uniform(0, 50000 * f)
    budget = c2(budget) if rng.random() < .6 else float(round(budget))
    # pagos de este mes
    n = 0
    for d in debts:
        q = rng.random()
        dt = f'{ym}-{rng.choice(["01", "02", hoy[8:]]) if hoy[8:] > "02" else hoy[8:]}'
        if q < .15:
            n += 1; tot = c2(d['min'] + d['ins']); it = c2(d['balance'] * d['apr'] / 1200)
            pays.append(pago(f'p{n}', d['id'], dt, tot, it, ins=d['ins']))
            d['balance'] = c2(max(0, d['balance'] - max(0, tot - it - d['ins'])))
        elif q < .22:
            n += 1; tot = c2(max(1, d['min'] * rng.uniform(.2, .8)))
            pays.append(pago(f'p{n}', d['id'], dt, tot, 0))
            d['balance'] = c2(max(0, d['balance'] - tot))
        elif q < .27:
            n += 1; tot = c2(min(d['balance'], max(1, d['balance'] * rng.uniform(.05, .5))))
            pays.append(pago(f'p{n}', d['id'], dt, tot, 0, extra=True))
            d['balance'] = c2(max(0, d['balance'] - tot))
    q = rng.random()
    if q < .12:     # pago a una deuda borrada, suelto
        n += 1; pays.append(pago(f'p{n}', 'gone1', f'{ym}-02', c2(rng.uniform(1000, 60000) * f), 0, name='Vieja'))
    elif q < .2:    # pago de la bienvenida asignado con «to»
        n += 1; pays.append(pago(f'p{n}', 'gone2', f'{ym}-02', c2(rng.uniform(1000, 60000) * f), 0, name='Todas mis deudas', pre=1, to=rng.choice(debts)['id']))
    ess = c2(rng.uniform(80000, 900000) * f) if rng.random() < .5 else float(round(rng.uniform(80000, 900000) * f))
    fund = c2(rng.uniform(0, 3 * ess)) if rng.random() < .6 else 0.0
    agu = float(round(rng.uniform(100000, 3000000) * f))
    yr = int(hoy[:4])
    e = estado(debts, pays, budget=budget, method=rng.choice(['snowball', 'avalanche']), cur='$' if dol else '₡',
               payday=rng.choice([1, 15, 28, 30, 31]), essentials=ess, fund={'balance': fund, 'monthly': 0}, aguinaldo=agu, aguiYear=yr,
               salary=c2(max(budget * 1.5, rng.uniform(300000, 4000000) * f)))
    return dict(id=f'az{i}', hoy=hoy, est=e)

def fijos():
    """Casos armados a mano: el del spec con muchas tasas; H6 sin fila (céntimos, mínimo 0, avalancha); el pago del mes anotado; deudas borradas."""
    out = []
    G = lambda apr: deuda('g', 'Grande', 'loan', 14449122.95, 781087.46, 10, apr=apr)
    C = lambda apr, bal=99928.03: deuda('c', 'Chica', 'card', bal, 6798.80, 20, apr=apr)
    tasas = sorted(set([round(x * .25, 2) for x in range(0, 241)] + [36.5, 42.52, 51.51, 13.37, 27.77, 33.33]))
    for g in (0, 24):
        for a in tasas:
            out.append(dict(id=f'spec_g{g}_c{a}', hoy='2026-12-05', est=estado([G(g), C(a)], [], budget=1733349.77, salary=3500000,
                                                                                  aguinaldo=2000000, aguiYear=2026, fund={'balance': 0, 'monthly': 0})))
    # el mismo, con el pago de Chica de este mes ya anotado a medias, y con el de Grande anotado
    for a in (25, 36, 40, 42.52):
        out.append(dict(id=f'spec_pagoG_c{a}', hoy='2026-12-05', est=estado([deuda('g', 'Grande', 'loan', 14449122.95 - (781087.46 - 0), 781087.46, 1, apr=0), C(a)],
                    [pago('p1', 'g', '2026-12-01', 781087.46, 0)], budget=1733349.77, salary=3500000, aguinaldo=2000000, aguiYear=2026)))
        out.append(dict(id=f'spec_medioC_c{a}', hoy='2026-12-05', est=estado([G(0), C(a, 99928.03 - 3000)],
                    [pago('p1', 'c', '2026-12-02', 3000, 0)], budget=1733349.77, salary=3500000, aguinaldo=2000000, aguiYear=2026)))
        out.append(dict(id=f'spec_borrada_c{a}', hoy='2026-12-05', est=estado([G(0), C(a)],
                    [pago('p1', 'zz', '2026-12-02', 40000, 0, name='Vieja')], budget=1733349.77, salary=3500000, aguinaldo=2000000, aguiYear=2026)))
        out.append(dict(id=f'spec_to_c{a}', hoy='2026-12-05', est=estado([G(0), C(a)],
                    [pago('p1', 'zz', '2026-12-02', 40000, 0, name='Todas mis deudas', pre=1, to='c')], budget=1733349.77, salary=3500000, aguinaldo=2000000, aguiYear=2026)))
        out.append(dict(id=f'spec_dol_c{a}', hoy='2026-12-05', est=estado([deuda('g', 'Grande', 'loan', 27786.78, 1502.09, 10, apr=0), deuda('c', 'Chica', 'card', 192.17, 13.07, 20, apr=a)],
                    [], budget=3333.36, salary=6730, cur='$', aguinaldo=3800, aguiYear=2026, essentials=770)))
    # H6: una deuda en céntimos SIN fila del mes (avalancha, tasa más baja, mínimo 0): se tiene que seguir nombrando igual en las dos versiones
    for bal in (.01, .4, .6, .99, 1.2):
        for apr in (0, 10):
            out.append(dict(id=f'h6_sinfila_{bal}_{apr}', hoy='2026-12-05', est=estado([deuda('a', 'Cara', 'card', 500000, 25000, 10, apr=48), deuda('b', 'Centimos', 'card', bal, 0, 20, apr=apr)],
                        [], budget=40000, method='avalanche', aguinaldo=800000, aguiYear=2026)))
            out.append(dict(id=f'h6_solo_{bal}_{apr}', hoy='2026-12-05', est=estado([deuda('b', 'Centimos', 'card', bal, 0, 20, apr=apr)],
                        [], budget=40000, aguinaldo=800000, aguiYear=2026)))
    return out

COLECTA = r"""()=>{const o={};const pl={};monthPayments().forEach(x=>{pl[x.d.id]=x;});const ym=localISO().slice(0,7);
 o.debts=S.debts.map(d=>{const x=pl[d.id],regs=monthRegular(d,ym),rec=cents(regs.reduce((t,p)=>t+(+p.interest||0),0)),F1=cents(d.balance+regs.reduce((t,p)=>t+principalOf(p),0)),
   it=Math.max(0,cents(estInterest(F1,d.apr,S.cur)-rec)),ins=insLeft(d,ym),r=cents(d.balance+it+ins-(x?x.amount:0));
   return {id:d.id,name:d.name,bal:d.balance,live:liveName(d),x:x?{amount:x.amount,paid:!!x.paid,clears:!!x.clears}:null,r,need:wiNeed(d,pl)}});
 const et=extraTarget();o.extraTarget=et?et.name:null;o.moreNobody=moreNobody();const td=targetDebt();o.targetDebt=td?td.name:null;
 const ap=aguiParts();o.agui=ap?{A:ap.A,toFund:ap.toFund,toDebt:ap.toDebt,you:ap.you,tg:ap.tg?ap.tg.name:null}:null;o.order=wiOrder().map(i=>S.debts[i].name);
 o.rows=monthPayments().map(x=>[x.d.name,x.amount,!!x.paid]);return o;}"""
N = lambda s: s
TXT = "(sel)=>{const e=document.querySelector(sel);return e?e.innerText.replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim():null}"
MONTOS = [1, 999, 50000, 300000, 2000000, 30000000]

async def medir(pg, base, caso):
    await pg.clock.set_system_time(caso['hoy'] + 'T10:00:00-06:00')
    await pg.goto(base + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(caso['est'])])
    await pg.goto(base + '/index.html')
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await pg.wait_for_timeout(150)
    sk = pg.locator('#tourSkip')
    if await sk.count() and await sk.first.is_visible():
        await sk.first.click(); await pg.wait_for_timeout(200)
    o = await pg.evaluate(COLECTA)
    # sugerencia del aguinaldo, en la hoja
    await pg.evaluate("()=>{try{shIng(false)}catch(e){}}"); await pg.wait_for_timeout(120)
    o['hojaAgui'] = await pg.evaluate(TXT, '#ingSug')
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await pg.wait_for_timeout(80)
    # «Anotar un pago extra»
    await pg.evaluate("()=>{try{shExtra()}catch(e){}}"); await pg.wait_for_timeout(120)
    o['extraMarcada'] = await pg.evaluate("()=>{const s=document.querySelector('#xDebt');return s&&s.selectedOptions[0]?s.selectedOptions[0].textContent.trim():null}")
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await pg.wait_for_timeout(80)
    # ¿Y si…?
    await pg.evaluate("()=>{try{shWhatIf('extra')}catch(e){}}"); await pg.wait_for_timeout(120)
    o['ysiChips'] = await pg.evaluate("()=>[...document.querySelectorAll('#sheet [data-action=whatif][data-k]')].map(b=>b.dataset.k+(b.classList.contains('on')?'*':''))")
    ys = {}
    if await pg.query_selector('#wAmt') and 'extra*' in o['ysiChips']:
        for m in MONTOS:
            await pg.evaluate("(v)=>{const i=document.getElementById('wAmt');i.value=String(v);i.dispatchEvent(new Event('input',{bubbles:true}))}", m)
            ys[str(m)] = await pg.evaluate(TXT, '#wRes')
    o['ysi'] = ys
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await pg.wait_for_timeout(80)
    # las pestañas
    tabs = await pg.evaluate("()=>[...document.querySelectorAll('.tabs [data-tab]')].map(b=>b.dataset.tab)")
    o['tabs'] = {}
    for t in tabs:
        await pg.click(f'.tabs [data-tab={t}]'); await pg.wait_for_timeout(220)
        o['tabs'][t] = await pg.evaluate(TXT, '#view')
    return o

async def trabajador(br, bases, casos, sal, lock):
    pgs = []
    for b in bases:
        ctx = await br.new_context(viewport={'width': 390, 'height': 844}, locale='es-CR', service_workers='block', timezone_id='America/Costa_Rica', reduced_motion='reduce')
        pg = await ctx.new_page(); errs = []
        pg.on('pageerror', lambda e, errs=errs: errs.append(str(e)))
        await pg.clock.install(time='2026-12-05T10:00:00-06:00')
        pgs.append((pg, errs))
    for c in casos:
        rec = {'id': c['id'], 'hoy': c['hoy']}
        for (pg, errs), nm in zip(pgs, ('v113', 'v114')):
            errs.clear()
            try:
                rec[nm] = await medir(pg, bases[0 if nm == 'v113' else 1], c)
            except Exception as ex:
                rec[nm] = {'excepcion': repr(ex)[:300]}
            rec[nm + '_err'] = list(errs)
        rec['est'] = c['est']
        async with lock:
            sal.write(json.dumps(rec, ensure_ascii=False) + '\n'); sal.flush()

async def main():
    a13, a14, out = sys.argv[1:4]
    n = int(sys.argv[4]) if len(sys.argv) > 4 else 300
    sem = int(sys.argv[5]) if len(sys.argv) > 5 else 6202
    rng = random.Random(sem)
    casos = fijos() + [gen(rng, i) for i in range(n)]
    d0 = int(sys.argv[6]) if len(sys.argv) > 6 else 0
    d1 = int(sys.argv[7]) if len(sys.argv) > 7 else len(casos)
    casos = casos[d0:d1]
    bases = [servir(a13), servir(a14)]
    par = int(os.environ.get('PAR', '2'))
    lock = asyncio.Lock()
    with open(out, 'a') as sal:
        async with async_playwright() as p:
            br = await p.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])
            parts = [casos[k::par] for k in range(par)]
            await asyncio.gather(*[trabajador(br, bases, pt, sal, lock) for pt in parts])
            await br.close()
    print('casos', len(casos))

asyncio.run(main())
