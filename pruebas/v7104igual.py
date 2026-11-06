"""v7104igual.py · la v7.104 es la v7.103 salvo sus dos cambios (spec 6bd.1 y 6bd.3, P074). Regresión.

Regla 12: la escribió el revisor 2 de la v7.104, que no construyó la versión, desde su barrido de la revisión.

Cambios que se permiten (y nada más):
  · el texto de `wi_no_plan` (6bd.1, K053): en ¿Y si…? se compara con la frase de cada versión cambiada por «[wi_no_plan]»;
  · el aviso del pago extra que se pasa (`#xPrev`: extra_pass / extra_pass_n, 6bd.3 P074) con céntimos: en los estados sin céntimos
    tiene que ser igual letra por letra; con céntimos se compara solo que exista en las dos o en ninguna.
  · spec 6bg (propuesta K038, proto/k038): «Tus deudas» de Tu mes partida en dos («Pagado ✓» y «Por pagar») no se compara con la v7.103 sino
    con la hoja de la misma versión: sus dos números tienen que ser «Pagaste» y «Por pagar» de «Pagos de este mes». Se parte en los mismos
    estados que la v7.103, salvo cuando la hoja dice ₡0 pagado (una sola fila).
Todo lo demás se compara contra la v7.103 (f08eda38) en el mismo estado, el mismo reloj y el mismo Math.random:
  números   simulate() del plan (plan()) y con el otro camino, monthParts(), monthPayments(), freeCash() y leftNow() («Lo que te queda»),
            proQuin() (la quincena del PRO), bgState().G
  texto     Hoy, Deudas, Tu plata (con «Tu mes», el recibo de «Hasta que te paguen», por semana y la quincena #pfQuin) y Progreso, enteras;
            las hojas «Pagos de este mes» (shMonth), «Por día» (shPerDay), la quincena (shQuin, si hay), ¿Y si…? (pago extra, me sube el
            salario y gasto sorpresa, con un monto) y el aviso del pago extra
  guardado  localStorage al cargar y después de «Ya pagué» › Anotar (› «Sí, era todo» o «No») y de un pago extra que se pasa
            (uno de cada V7104IGUAL_ACC estados y todos los fijos)
Estados: 9 fijos (el ejemplo de 6bd.3 a medias y todo pagado, tres cuotas de ₡1,000.49, una cuota de ₡19,732.32, sin céntimos, una
hipoteca de 23 años, un plan que no baja) y V7104IGUAL_N (300) al azar con semilla fija (V7104IGUAL_SEMILLA, 7104): cuotas, tarjetas y
préstamos con y sin céntimos (uno de cada 4 sin céntimos), pagos a medias, completos, «Sí, era todo», extra, de deudas quitadas, de la
bienvenida, del mes anterior y con fecha futura, PRO con quincena, ES y EN; días 1, 15, 28 y 31 de octubre y 6 de noviembre de 2026.
Cualquier diferencia, aunque sea ₡1, hace fallar la prueba y nombra el estado y qué cambió.

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python v7104igual.py                              (../app contra la v7.103)
  V7104IGUAL_HTML=/ruta/index.html python v7104igual.py   (otra versión: con la de 43c3f233, el 6bd.4 retirado, falla)
JSON de resumen al final y assert. No comprobado en iPhone ni en WebKit.
"""
import asyncio, functools, json, os, random, shutil, socket, subprocess, tempfile, threading
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(AQUI, '..'))
_h = os.environ.get('V7104IGUAL_HTML') or os.path.join(REPO, 'app', 'index.html')
HTML = os.path.join(_h, 'index.html') if os.path.isdir(_h) else os.path.abspath(_h)
REF = 'f08eda38'   # la v7.103
_CH = '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
CHROME = os.environ.get('CHROME') or (_CH if os.path.exists(_CH) else None)
KEY = 'homecoming.v7.proto'
SEMILLA = int(os.environ.get('V7104IGUAL_SEMILLA', '7104'))
N = int(os.environ.get('V7104IGUAL_N', '300'))
ACC = int(os.environ.get('V7104IGUAL_ACC', '10'))
DIAS = ['2026-10-28', '2026-10-01', '2026-10-31', '2026-10-15', '2026-11-06']
ERRS, TMP = [], []


def servir(html_bytes):
    d = tempfile.mkdtemp(prefix='v7104igual-'); TMP.append(d)
    app = os.path.join(REPO, 'app')
    for n in os.listdir(app):
        if n != 'index.html':
            os.symlink(os.path.join(app, n), os.path.join(d, n))
    open(os.path.join(d, 'index.html'), 'wb').write(html_bytes)

    class H(SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    s = socket.socket(); s.bind(('127.0.0.1', 0)); port = s.getsockname()[1]; s.close()
    srv = ThreadingHTTPServer(('127.0.0.1', port), functools.partial(H, directory=d))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f'http://127.0.0.1:{port}'


# ---------------------------------------------------------------- estados
def deuda(i, nm, tp, b, mn, due, apr=0, **k):
    d = {'id': i, 'onb': False, 'name': nm, 'type': tp, 'balance': b, 'apr': 0 if tp == 'cuotas' else apr, 'min': mn, 'due': due, 'ins': 0}
    d.update(k); return d


def pago(i, debt, date, total, **k):
    p = {'id': i, 'debt': debt, 'date': date, 'total': total, 'interest': 0, 'ins': 0}
    p.update(k); return p


def base(debts, pays, budget, lang='es', **k):
    e = {'lang': lang, 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': 'Ana', 'nameAsked': True, 'salary': 900000, 'hours': 173,
         'essentials': 400000, 'payday': 30, 'budget': budget, 'method': 'snowball', 'planDone': True, 'debts': debts,
         'fund': {'balance': 80000, 'monthly': 50000}, 'yearly': [], 'payments': pays, 'toured': True,
         'tips': {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True},
         'pro': {'on': False, 'g': [], 'q': {'on': False, 'a': 0}}}
    e.update(k); return e


def fijos():
    """(nombre, estado, día, con céntimos)"""
    c2 = lambda a, b: [deuda('d2', 'Celular', 'cuotas', 1000, a, 5, n=10), deuda('d3', 'Tele', 'cuotas', 2000, b, 10, n=10)]
    T = '2026-10-28'
    pro_q = {'on': True, 'g': [], 'q': {'on': True, 'a': 400000}}
    return [
        ('spec_a_medias', base(c2(100.50, 200.50), [pago('k1', 'd2', '2026-10-05', 100.50), pago('k2', 'd3', '2026-10-06', 50.50)], 301, pro=pro_q), T, True),
        ('spec_todo_pagado', base(c2(100.50, 200.50), [pago('k1', 'd2', '2026-10-05', 100.50), pago('k2', 'd3', '2026-10-06', 50.50),
                                                       pago('k3', 'd3', '2026-10-20', 150)], 301), T, True),
        ('dos_cuotas_pagadas', base(c2(100.50, 200.50), [pago('k1', 'd2', '2026-10-05', 100.50), pago('k2', 'd3', '2026-10-06', 200.50)], 301, lang='en'), T, True),
        ('tres_cuotas_049', base([deuda(i, i.upper(), 'cuotas', 9000, 1000.49, 5 + k, n=9) for k, i in enumerate('abc')],
                                 [pago('k' + i, i, '2026-10-0' + str(5 + k), 1000.49) for k, i in enumerate('abc')], 3002), T, True),
        ('cuota_19732_32', base([deuda('d1', 'Tarjeta', 'card', 128.15, 109, 12, 30), deuda('d2', 'Cuota', 'cuotas', 276, 19732.32, 14, n=3)],
                                [pago('k1', 'd2', '2026-10-14', 19732.32), pago('k2', 'd1', '2026-10-12', 2493.15)], 19842), T, True),
        ('sin_centimos_a_medias', base(c2(100, 200), [pago('k1', 'd2', '2026-10-05', 100), pago('k2', 'd3', '2026-10-06', 50)], 300, pro=pro_q), T, False),
        ('sin_centimos_todo', base(c2(100, 200), [pago('k1', 'd2', '2026-10-05', 100), pago('k2', 'd3', '2026-10-06', 200)], 300), T, False),
        ('hipoteca_23', base([deuda('h', 'Hipoteca', 'loan', 30000000, 260000, 1, 8.5, ins=15000)], [], 275000), T, False),
        ('no_baja', base([deuda('t', 'Tarjeta', 'card', 2000000, 5000, 10, 51.51)], [], 5000), T, False),
    ]


def cen(rng, hi, p, con):
    v = rng.randint(0, hi)
    if con and rng.random() < p:
        v += rng.choice([.5, .4, .6, .49, .51, .05, .95, .3, .7, .15, .25, .75, .01, .99]) if rng.random() < .7 else rng.randint(1, 99) / 100
    return round(v, 2)


def azar(rng, dia, con):
    ym = dia[:7]; y, m, dd = int(dia[:4]), int(dia[5:7]), int(dia[8:10])
    pm_ = f'{y}-{m-1:02d}' if m > 1 else f'{y-1}-12'
    debts = []
    for i in range(rng.randint(1, 4)):
        tp = rng.choice(['card', 'loan', 'cuotas', 'cuotas', 'card'])
        bal = cen(rng, rng.choice([800, 5000, 60000, 400000]), .7, con)
        if rng.random() < .08: bal = 0
        if con and rng.random() < .05: bal = round(rng.randint(0, 99) / 100, 2)
        mn = max(1, cen(rng, rng.choice([300, 3000, 25000]), .7, con))
        d = deuda(f'd{i+1}', f'Deuda {i+1}', tp, bal, mn, rng.randint(1, 28), rng.choice([0, 18, 30, 42, 51.51]))
        if tp == 'loan' and rng.random() < .5: d['ins'] = cen(rng, 3000, .7, con)
        if tp == 'cuotas': d['n'] = rng.randint(1, 24)
        debts.append(d)
    ids = [d['id'] for d in debts]
    mins = sum(d['min'] + d['ins'] for d in debts)
    budget = round(mins + rng.choice([0, 0, rng.randint(0, 2000), rng.randint(0, 50000)]) + (rng.choice([0, .5, .4, .6]) if con and rng.random() < .3 else 0), 2)
    if rng.random() < .1: budget = round(mins * rng.random(), 2 if con else 0)
    pays = []
    for j in range(rng.randint(0, 7)):
        k = rng.random(); debt = rng.choice(ids)
        p = pago(f'p{j+1}', debt, f'{ym}-{rng.randint(1, dd):02d}', cen(rng, rng.choice([200, 3000, 30000]), .8, con))
        if rng.random() < .3: p['interest'] = round(p['total'] * rng.random() * .4, 2 if con else 0)
        if k < .1: p['extra'] = True
        elif k < .2: p['debt'] = 'dx'; p['name'] = 'Tarjeta vieja'
        elif k < .27: p['date'] = f'{pm_}-{rng.randint(1, 28):02d}'
        elif k < .31 and dd < 28: p['date'] = f'{ym}-{rng.randint(dd + 1, 28):02d}'
        elif k < .40: p['all'] = 1
        elif k < .44:
            p['debt'] = 'onb0'; p['pre'] = True
            if rng.random() < .5: p['to'] = rng.choice(ids)
        elif k < .60: p['total'] = next(d['min'] for d in debts if d['id'] == debt)
        if con and rng.random() < .08: p['total'] = round(rng.randint(1, 49) / 100, 2)
        pays.append(p)
    pro_on = rng.random() < .35
    return base(debts, pays, budget, rng.choice(['es', 'en']), salary=rng.choice([450000, 900000, 652317.48 if con else 652317]),
                essentials=rng.choice([0, 200000, 400000.5 if con else 400000]), payday=rng.choice([15, 30, 1, 28]),
                method=rng.choice(['snowball', 'avalanche']), fund={'balance': rng.choice([0, 80000, 1300000]), 'monthly': rng.choice([0, 50000, 12500])},
                yearly=[{'id': 'y1', 'name': 'Marchamo', 'amount': 210000, 'month': 12}] if rng.random() < .3 else [],
                pro={'on': pro_on, 'g': [], 'q': {'on': pro_on and rng.random() < .6, 'a': rng.choice([300000, 400000, 450000])}})


# ---------------------------------------------------------------- lo que se lee en la página
SEMBRAR = "(()=>{let s=7104;Math.random=()=>{s=(s*1103515245+12345)%2147483648;return s/2147483648;};})()"

CARGAR = r"""([key,json])=>{try{closeSheet(true)}catch(e){};localStorage.clear();localStorage.setItem(key,json);load();return localStorage.getItem(key);}"""

LEER = r"""([wiAmt,xAmt])=>{
 const N=s=>(s||'').replace(/[   ]/g,' ').replace(/[ \t]+/g,' ').replace(/\n+/g,'\n').trim();
 const J=R=>JSON.stringify(R===undefined?null:R,(k,v)=>v===Infinity?'Inf':v===-Infinity?'-Inf':(typeof v==='number'&&isNaN(v))?'NaN':v);
 const cerrar=()=>{try{closeSheet(true)}catch(e){}};
 const hoja=()=>{const s=document.getElementById('sheet');return s?N(s.innerText):'';};
 const mp=monthPayments();
 const out={M:J(monthParts()),sim:J(plan()),simO:J(simulate(S.debts,S.budget,S.method==='snowball'?'avalanche':'snowball')),
   mp:J(mp.map(x=>({id:x.d.id,gone:!!x.d.gone,due:x.d.due,amount:x.amount,paid:x.paid?x.paid.id:null,paidTotal:x.paidTotal,part:x.part,target:x.target,clears:x.clears,plan:x.plan,all:!!x.all,rest:x.rest,fin:!!x.fin}))),
   free:J(freeCash()),left:J(leftNow()),quin:J(typeof proQuin==='function'?proQuin():null),G:J(bgState().G),tabs:{},hojas:{}};
 for(const tb of ['today','debts','savings','progress']){cerrar();tab=tb;render(true);const v=document.getElementById('view');
   if(tb==='savings'){/* spec 6bg (K038): «Tus deudas» partida en dos se compara con la hoja (abajo), no con la v7.103 */const dl=N(I18N[S.lang].mn_o_debts),rs=[...document.querySelectorAll('#payOrder .row-btn')].filter(r=>{const n=r.querySelector('.name').cloneNode(true),s=n.querySelector('small');if(s)s.remove();return N(n.textContent)===dl;});
     if(rs.length===2){out.split=rs.map(r=>N(r.querySelector('.amt').innerText).replace(/[^0-9]/g,'')).map(Number);rs.forEach(r=>r.style.display='none');}}
   out.tabs[tb]=N(v?v.innerText:'');}
 out.pfQuin=(e=>e?N(e.innerText):null)(document.getElementById('pfQuin'));
 tab='savings';render(true);out.pfQuin=(e=>e?N(e.innerText):null)(document.getElementById('pfQuin'));
 if(mp.length){cerrar();shMonth();out.hojas.month=hoja();const h=document.getElementById('mpHero'),pk=N(I18N[S.lang].pa_paid),pl=h?[...h.querySelectorAll('p')].map(p=>N(p.innerText)).find(x=>x.startsWith(pk)):null;
   out.hojaSplit=h&&pl?[Number(pl.slice(pk.length).replace(/[^0-9]/g,'')),Number(N(h.querySelector('.big').innerText).replace(/[^0-9]/g,''))]:null;}
 cerrar();try{shPerDay();out.hojas.perday=hoja();}catch(e){out.hojas.perday='error:'+e.message;}
 if(typeof proQuin==='function'&&proQuin()){cerrar();try{shQuin();out.hojas.quin=hoja();}catch(e){out.hojas.quin='error:'+e.message;}}
 const np=I18N[S.lang]&&I18N[S.lang].wi_no_plan;
 for(const k of ['extra','raise','surprise']){cerrar();shWhatIf(k);const f=document.getElementById('wAmt');
   if(f){f.value=k==='raise'?'10':String(wiAmt);f.dispatchEvent(new Event('input',{bubbles:true}));}
   out.hojas['wi_'+k]=hoja().split(np).join('[wi_no_plan]');}
 cerrar();
 if(S.debts.some(d=>d.balance>.005)){shExtra();const f=document.getElementById('xAmt');
   if(f){const tot=S.debts.reduce((a,d)=>a+Math.max(0,d.balance),0),d=S.debts.find(x=>x.id===document.getElementById('xDebt').value),b=d?d.balance:0;
     f.value=(b+(tot-b)*xAmt[0]+xAmt[1]).toFixed(2);f.dispatchEvent(new Event('input',{bubbles:true}));}
   const xp=document.getElementById('xPrev');out.xprev=xp?N(xp.innerText):null;
   if(xp)xp.textContent='[aviso]';out.hojas.extra=hoja();}
 cerrar();tab='today';render(true);
 return out;}"""


async def acciones(pg, ch):
    out = []
    if await pg.evaluate("()=>monthPayments().length>0"):
        await pg.evaluate("()=>{try{closeSheet(true)}catch(e){};shMonth()}"); await pg.wait_for_timeout(120)
        if await pg.locator('#mpPay').count():
            await pg.click('#mpPay'); await pg.wait_for_timeout(150)
            b = pg.locator('[data-action="pay-confirm"]')
            if await b.count():
                await b.first.click(); await pg.wait_for_timeout(200)
                pa = pg.locator('[data-action="pay-all"]')
                if await pa.count():
                    await pa.nth(ch[0]).click(); await pg.wait_for_timeout(150)
        await pg.wait_for_timeout(1300)   # los logros se anotan después (setTimeout)
        out.append(await pg.evaluate("k=>localStorage.getItem(k)", KEY))
    if await pg.evaluate("()=>S.debts.some(d=>d.balance>.005)"):
        await pg.evaluate("()=>{try{closeSheet(true)}catch(e){};shExtra()}"); await pg.wait_for_timeout(150)
        tot = await pg.evaluate("()=>S.debts.reduce((a,d)=>a+Math.max(0,d.balance),0)")
        bal = await pg.evaluate("()=>{const d=S.debts.find(x=>x.id===document.getElementById('xDebt').value);return d?d.balance:0}")
        await pg.fill('#xAmt', f'{round(bal + (tot - bal) * ch[1] + ch[2], 2):.2f}'); await pg.wait_for_timeout(120)
        bt = pg.locator('#xBtn')
        if await bt.count() and await bt.is_enabled():
            await bt.click()
        await pg.wait_for_timeout(1300)
        out.append(await pg.evaluate("k=>localStorage.getItem(k)", KEY))
    return out


def primera_dif(a, b):
    if a == b: return None
    a, b = str(a), str(b); i = 0
    while i < min(len(a), len(b)) and a[i] == b[i]: i += 1
    return {'nueva': a[max(0, i - 60):i + 80], 'v7103': b[max(0, i - 60):i + 80]}


async def main():
    nuevo = open(HTML, 'rb').read()
    viejo = subprocess.run(['git', '-C', REPO, 'show', REF + ':app/index.html'], capture_output=True, check=True).stdout
    rng = random.Random(SEMILLA)
    casos = list(fijos())
    for i in range(N):
        dia = DIAS[i % len(DIAS)]; con = (i % 4) != 3
        casos.append((f'azar{i}', azar(rng, dia, con), dia, con))
    nf = len(fijos())
    R = {'resumen': 'v7104igual', 'html': HTML, 'ref': REF, 'semilla': SEMILLA, 'casos': 0, 'acciones': 0, 'avisos_extra_distintos': 0,
         'wi_no_plan_visto': 0, 'quincena_vista': 0, 'fallan': []}
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CHROME)
        pgs = []
        for nm, h in (('nueva', nuevo), ('v7.103', viejo)):
            b = servir(h)
            ctx = await br.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica',
                                       reduced_motion='reduce', locale='es-CR')
            await ctx.add_init_script(SEMBRAR)
            pg = await ctx.new_page()
            pg.on('pageerror', lambda e, nm=nm: ERRS.append((nm, 'pageerror: ' + str(e)[:200])))
            pg.on('console', lambda m, nm=nm: ERRS.append((nm, 'console: ' + m.text[:200])) if m.type == 'error' and 'favicon' not in (m.location or {}).get('url', '') and '404' not in m.text else None)
            await pg.clock.set_fixed_time(DIAS[0] + 'T10:00:00-06:00')
            await pg.goto(b + '/manifest.webmanifest')
            await pg.evaluate("([k,v])=>localStorage.setItem(k,v)", [KEY, json.dumps(fijos()[0][1])])
            await pg.goto(b + '/index.html')
            await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
            await pg.wait_for_timeout(800)
            pgs.append(pg)
        for k, (nom, st, dia, con) in enumerate(casos):
            R['casos'] += 1
            wiAmt = [300000, 150000.5 if con else 150000, 1000][k % 3]
            xAmt = [(k * 37 % 100) / 100, ([0, .5, .3, .7, .01] if con else [0, 1, 2, 7, 13])[k % 5]]
            L = []
            for pg in pgs:
                await pg.clock.set_fixed_time(dia + 'T10:00:00-06:00')
                await pg.evaluate(SEMBRAR)
                ls0 = await pg.evaluate(CARGAR, [KEY, json.dumps(st, ensure_ascii=False)])
                await pg.evaluate(SEMBRAR)
                L.append({'ls0': ls0, **(await pg.evaluate(LEER, [wiAmt, xAmt]))})
            a, b = L
            dif = {}
            # spec 6bg (propuesta K038): con «Tus deudas» partida en dos, sus dos números son los de la hoja («Pagaste», «Por pagar»), en la nueva;
            # la v7.103 puede no cuadrar (K038). Se parte en los mismos estados en las dos, salvo cuando la hoja dice ₡0 pagado (6bg.3).
            if a.get('split') is not None and a['split'] != a.get('hojaSplit'):
                dif['tu_mes_distinto_de_la_hoja'] = {'nueva': a['split'], 'hoja': a.get('hojaSplit')}
            if (a.get('split') is None) != (b.get('split') is None) and not (b.get('split') and (b.get('hojaSplit') or [1])[0] == 0):
                dif['tu_mes_partida_distinta'] = {'nueva': a.get('split'), 'v7103': b.get('split')}
            for c in ('ls0', 'M', 'sim', 'simO', 'mp', 'free', 'left', 'quin', 'G', 'pfQuin'):
                x = primera_dif(a[c], b[c])
                if x: dif[c] = x
            for t in set(a['tabs']) | set(b['tabs']):
                x = primera_dif(a['tabs'].get(t), b['tabs'].get(t))
                if x: dif['tab_' + t] = x
            for h in set(a['hojas']) | set(b['hojas']):
                x = primera_dif(a['hojas'].get(h), b['hojas'].get(h))
                if x: dif['hoja_' + h] = x
            if (a.get('xprev') is None) != (b.get('xprev') is None) or (not con and a.get('xprev') != b.get('xprev')):
                dif['aviso_extra'] = primera_dif(a.get('xprev'), b.get('xprev')) or {'nueva': a.get('xprev'), 'v7103': b.get('xprev')}
            if a.get('xprev') != b.get('xprev'): R['avisos_extra_distintos'] += 1
            if any('[wi_no_plan]' in v for v in a['hojas'].values()): R['wi_no_plan_visto'] += 1
            if a['quin'] not in ('null', None): R['quincena_vista'] += 1
            if k < nf or k % ACC == 0:
                R['acciones'] += 1
                A = []
                ch = [k % 2, (k * 53 % 100) / 100, ([0, .5, .3, .7, .01] if con else [0, 1, 3])[k % (5 if con else 3)]]
                for pg in pgs:
                    await pg.evaluate(SEMBRAR)
                    A.append(await acciones(pg, ch))
                if A[0] != A[1]:
                    dif['localStorage_acciones'] = primera_dif(A[0], A[1])
            if dif:
                R['fallan'].append({'caso': nom, 'dia': dia, 'centimos': con, 'que': dif, 'estado': st if len(R['fallan']) < 3 else None})
        await br.close()
    for d in TMP: shutil.rmtree(d, True)
    R['errores_consola'] = ERRS[:10]
    R['ok_todo_igual'] = not R['fallan']
    R['ok_sin_errores'] = not ERRS
    R['ok_controles'] = R['wi_no_plan_visto'] > 0 and R['quincena_vista'] > 0 and R['acciones'] > 0
    R['fallan_n'] = len(R['fallan']); R['fallan'] = R['fallan'][:12]
    R['pasa'] = R['ok_todo_igual'] and R['ok_sin_errores'] and R['ok_controles']
    print(json.dumps(R, ensure_ascii=False, indent=1))
    assert R['pasa'], 'v7104igual falla: %d estados distintos de la v7.103 (el primero: %s)' % (R['fallan_n'], R['fallan'][0]['caso'] if R['fallan'] else '-')


if __name__ == '__main__':
    asyncio.run(main())
