"""v7107igual.py · la v7.107 es la v7.105 (7bc93633, la que está en el enlace) salvo sus cambios permitidos. Regresión.

Regla 12: la escribió un agente que no construyó la v7.107, desde el spec (6bz, 6bf.3, 6bf.4) y el diff contra la v7.105.

Cambios que se permiten (y nada más):
  · la hoja «¿Querés ahorrar? Acá te ayudo» (spec 6bz; 6bz.5 y 6bz.6 son propuestas y no están): su única huella fuera de la hoja
    es la fila `#cahDoor` (data-action="ahorrar") al final de `#fundProg` en Progreso. En la v7.107 tiene que estar ahí, una sola,
    como último hijo de `#fundProg`, con el texto `cah_h`; en ninguna otra pestaña. Se saca del DOM antes de leer Progreso; nada más se saca;
  · tip37 (spec 6bf.4): en el texto de cada versión, su propio tip37 se cambia por «[tip37]» (el día 13 de noviembre de 2026 el consejo
    del día es el 37, así que se ve);
  · los intereses (P111/P113, spec 6bf): la fila `#intRow` de Progreso NO sale sin `window.HC_INTERESES===true` (6bf.3, «Escondida hasta
    el sí de Wilmer»), así que Progreso tiene que ser igual letra por letra. El motor ganó opciones que no cambian nada de lo de antes
    (simulate con opts.soloMin, monthEnd devuelve `ii`, planEndQ devuelve F): se compara simulate(), plan() y planEndQ() sin su F;
  · el diccionario: solo se agregan las 12 claves cah_* (6bz.3) y las 13 int_* (6bf.3), y solo cambia tip37; ninguna se quita;
  · app/sw.js: solo el nombre del caché, homecoming-v7.105 → homecoming-v7.107.
Lo demás, como v7104igual.py: contra la v7.105 en el mismo estado, el mismo reloj y el mismo Math.random:
  números   simulate() del plan (plan()) y con el otro camino, planEndQ() (sin F), monthParts(), monthPayments(), freeCash(), leftNow(),
            proQuin(), bgState().G
  texto     Hoy, Deudas, Tu plata y Progreso enteras; las hojas «Pagos de este mes», «Por día», la quincena, ¿Y si…? (tres) y el pago extra
  guardado  localStorage al cargar y después de «Ya pagué» › Anotar y de un pago extra (uno de cada V7107IGUAL_ACC estados y todos los fijos)
La llave (6bf.3): sin la bandera, Progreso no tiene `#intRow` en ningún estado (también se revisa que la bandera no esté puesta). Con
`window.HC_INTERESES=true`, en los fijos y en los primeros V7107IGUAL_LLAVE al azar, `#intRow` sale si y solo si hay deudas o pagos,
dice `int_row` con el año, y tocarla abre la hoja con el título `int_h`; al quitar la bandera, la fila se va. Esto se hace también con
los datos de ejemplo de la app (loadDemo «base» y «tight», en español y en inglés), donde la hoja trae «Lo que te ahorrás con tu plan».
Texto basura (pedido del 6 nov, arreglo 1ea590db): en la versión nueva, ninguna pestaña, hoja ni aviso de los que se leen, ni la hoja de
intereses con la bandera, puede mostrar «/*», «*/», «${», «undefined» ni «NaN». Con la de 14b8503b (el comentario «/* B2-bis… */» se
veía en la hoja de intereses) falla.
Estados: 11 fijos (los 9 de v7104igual, sin deudas ni pagos, solo pagos de una deuda quitada), uno el día del tip37, y V7107IGUAL_N (300)
al azar con semilla fija (V7107IGUAL_SEMILLA, 7107); días 1, 15, 28 y 31 de octubre y 6 y 13 de noviembre de 2026.
Cualquier diferencia, aunque sea ₡1, hace fallar la prueba y nombra el estado y qué cambió.

Por defecto compara la versión para la que se escribió: la v7.107 final (`git show ba2d74e5:app/index.html` y su sw.js, caché
homecoming-v7.107; index.html no cambia hasta la v7.108, 34af4cef; el commit del caché, 7703180e, todavía no traía la llave de 6bf.3) contra
la v7.105. Antes comparaba ../app, y con cada versión aprobada después de la v7.107 fallaba sin que hubiera error.

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python v7107igual.py                                   (la v7.107, ba2d74e5, contra la v7.105)
  V7107IGUAL_HTML=/ruta/index.html python v7107igual.py  (otra versión: con la de 2e38447d, la fila de intereses sin llave, falla)
  APP=/carpeta/de/la/app python v7107igual.py            (lo mismo, con la carpeta: APP=../app compara la app de hoy, como antes)
El sw.js que se revisa es el que está junto a ese index.html; si no hay, el de ba2d74e5.
Correr también con FONTCONFIG_FILE=$PWD/letra-angosta.conf. JSON de resumen al final y assert. No comprobado en iPhone ni en WebKit.
"""
import asyncio, functools, json, os, random, shutil, socket, subprocess, tempfile, threading
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(AQUI, '..'))
_h = os.environ.get('V7107IGUAL_HTML') or os.environ.get('APP')
HTML = (os.path.join(_h, 'index.html') if os.path.isdir(_h) else os.path.abspath(_h)) if _h else None
NUEVA = 'ba2d74e5'   # la v7.107 final (la que se compara si no se pide otra)
REF = '7bc93633'   # la v7.105
_CH = '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
CHROME = os.environ.get('CHROME') or (_CH if os.path.exists(_CH) else None)
KEY = 'homecoming.v7.proto'
SEMILLA = int(os.environ.get('V7107IGUAL_SEMILLA', '7107'))
N = int(os.environ.get('V7107IGUAL_N', '300'))
ACC = int(os.environ.get('V7107IGUAL_ACC', '10'))
LLAVE = int(os.environ.get('V7107IGUAL_LLAVE', '30'))
DIAS = ['2026-10-28', '2026-10-01', '2026-10-31', '2026-10-15', '2026-11-06', '2026-11-13']
DIA_TIP37 = '2026-11-13'   # (316 días desde el 1 de enero) % 56 = 36 → tip37 (tipOfDay)
CAH = {'cah_h', 'cah_1', 'cah_1s', 'cah_1z', 'cah_2', 'cah_2s', 'cah_3', 'cah_3s', 'cah_4', 'cah_4s', 'cah_5', 'cah_5s'}
INT = {'int_row', 'int_h', 'int_lab', 'int_none', 'int_sec', 'int_slab', 'int_plan', 'int_min', 'int_end', 'int_note', 'int_never',
       'int_never_n', 'int_same'}
ERRS, TMP = [], []


def servir(html_bytes):
    d = tempfile.mkdtemp(prefix='v7107igual-'); TMP.append(d)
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
        ('sin_deudas_ni_pagos', base([], [], 0, fund={'balance': 0, 'monthly': 0}), T, False),
        ('solo_pagos_de_quitada', base([], [pago('k1', 'dx', '2026-10-05', 25000, interest=4000, name='Tarjeta vieja')], 0), T, False),
        ('dia_tip37', base([deuda('t', 'Tarjeta', 'card', 300000, 15000, 20, 30)], [pago('k1', 't', '2026-11-03', 15000, interest=7500)],
                           40000, fund={'balance': 0, 'monthly': 0}), DIA_TIP37, False),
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
SEMBRAR = "(()=>{let s=7107;Math.random=()=>{s=(s*1103515245+12345)%2147483648;return s/2147483648;};})()"

CARGAR = r"""([key,json])=>{try{closeSheet(true)}catch(e){};localStorage.clear();localStorage.setItem(key,json);load();return localStorage.getItem(key);}"""

LEER = r"""([wiAmt,xAmt])=>{
 const N=s=>(s||'').replace(/[   ]/g,' ').replace(/[ \t]+/g,' ').replace(/\n+/g,'\n').trim();
 const J=R=>JSON.stringify(R===undefined?null:R,(k,v)=>v===Infinity?'Inf':v===-Infinity?'-Inf':(typeof v==='number'&&isNaN(v))?'NaN':v);
 const cerrar=()=>{try{closeSheet(true)}catch(e){}};
 const T37=N((I18N[S.lang]||{}).tip37||'');
 const X=s=>(s&&T37)?s.split(T37).join('[tip37]'):s;
 const hoja=()=>{const s=document.getElementById('sheet');return s?X(N(s.innerText)):'';};
 const mp=monthPayments();
 const P=plan();let pq=null;
 try{const q=planEndQ(S.debts,S.budget,S.method,P,mp);if(q){const c=Object.assign({},q);delete c.F;pq=J(c);}}catch(e){pq='error:'+e.message;}
 const out={M:J(monthParts()),sim:J(P),simO:J(simulate(S.debts,S.budget,S.method==='snowball'?'avalanche':'snowball')),pq,
   mp:J(mp.map(x=>({id:x.d.id,gone:!!x.d.gone,due:x.d.due,amount:x.amount,paid:x.paid?x.paid.id:null,paidTotal:x.paidTotal,part:x.part,target:x.target,clears:x.clears,plan:x.plan,all:!!x.all,rest:x.rest,fin:!!x.fin}))),
   free:J(freeCash()),left:J(leftNow()),quin:J(typeof proQuin==='function'?proQuin():null),G:J(bgState().G),tabs:{},hojas:{},
   bandera:typeof window.HC_INTERESES,intRow:{},cah:{},fundProg:false};
 for(const tb of ['today','debts','savings','progress']){cerrar();tab=tb;render(true);const v=document.getElementById('view');
   out.intRow[tb]=!!document.getElementById('intRow');
   const cd=v?[...v.querySelectorAll('[data-action="ahorrar"]')]:[];
   if(tb==='progress'){const fp=document.getElementById('fundProg'),el=document.getElementById('cahDoor');out.fundProg=!!fp;
     out.cah[tb]={n:cd.length,id:!!el,enFund:!!(el&&fp&&el.parentElement===fp),ultimo:!!(el&&fp&&fp.lastElementChild===el),
       texto:el?N(el.innerText):null,cah_h:N((I18N[S.lang]||{}).cah_h||'')};
     cd.forEach(e=>e.remove());}
   else out.cah[tb]={n:cd.length};
   out.tabs[tb]=X(N(v?v.innerText:''));}
 tab='savings';render(true);out.pfQuin=(e=>e?N(e.innerText):null)(document.getElementById('pfQuin'));
 if(mp.length){cerrar();shMonth();out.hojas.month=hoja();}
 cerrar();try{shPerDay();out.hojas.perday=hoja();}catch(e){out.hojas.perday='error:'+e.message;}
 if(typeof proQuin==='function'&&proQuin()){cerrar();try{shQuin();out.hojas.quin=hoja();}catch(e){out.hojas.quin='error:'+e.message;}}
 for(const k of ['extra','raise','surprise']){cerrar();shWhatIf(k);const f=document.getElementById('wAmt');
   if(f){f.value=k==='raise'?'10':String(wiAmt);f.dispatchEvent(new Event('input',{bubbles:true}));}
   out.hojas['wi_'+k]=hoja();}
 cerrar();
 if(S.debts.some(d=>d.balance>.005)){shExtra();const f=document.getElementById('xAmt');
   if(f){const tot=S.debts.reduce((a,d)=>a+Math.max(0,d.balance),0),d=S.debts.find(x=>x.id===document.getElementById('xDebt').value),b=d?d.balance:0;
     f.value=(b+(tot-b)*xAmt[0]+xAmt[1]).toFixed(2);f.dispatchEvent(new Event('input',{bubbles:true}));}
   const xp=document.getElementById('xPrev');out.xprev=xp?N(xp.innerText):null;out.hojas.extra=hoja();}
 cerrar();tab='today';render(true);
 return out;}"""

LLAVE_VER = r"""()=>{try{closeSheet(true)}catch(e){};tab='progress';render(true);const r=document.getElementById('intRow');
 return {hay:!!r,debe:!!(S.debts.length||S.payments.length),texto:r?r.innerText.replace(/\s+/g,' ').trim():null,
   espera:t('int_row',{year:localISO().slice(0,4)}).replace(/\s+/g,' ').trim(),int_h:t('int_h')};}"""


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
    return {'nueva': a[max(0, i - 60):i + 80], 'v7105': b[max(0, i - 60):i + 80]}


BASURA = ('/*', '*/', '${', 'undefined', 'NaN')


def basura(textos):
    """Lo que no puede verse nunca: comentarios del código, plantillas sin llenar, undefined, NaN (pedido del 6 nov, arreglo 1ea590db)."""
    out = []
    for nom, tx in textos:
        for b in BASURA:
            i = (tx or '').find(b)
            if i >= 0: out.append({'donde': nom, 'que': b, 'cerca': tx[max(0, i - 50):i + 60]})
    return out


def revisar_diccionario(dn, dv):
    """Solo se agregan cah_* y int_*, solo cambia tip37, nada se quita."""
    malo = {}
    for lg in ('es', 'en'):
        a, b = dn.get(lg, {}), dv.get(lg, {})
        mas, menos = set(a) - set(b), set(b) - set(a)
        cambia = {k for k in set(a) & set(b) if a[k] != b[k]}
        if mas != CAH | INT or menos or cambia != {'tip37'}:
            malo[lg] = {'agregadas_de_mas': sorted(mas - CAH - INT), 'faltan_de_las_nuevas': sorted((CAH | INT) - mas),
                        'quitadas': sorted(menos), 'cambiadas': sorted(cambia)}
    return malo


def revisar_sw():
    junto = os.path.join(os.path.dirname(HTML), 'sw.js') if HTML else None
    if junto and os.path.exists(junto):
        nuevo = open(junto, encoding='utf-8').read()
    else:
        nuevo = subprocess.run(['git', '-C', REPO, 'show', NUEVA + ':app/sw.js'], capture_output=True, check=True).stdout.decode()
    viejo = subprocess.run(['git', '-C', REPO, 'show', REF + ':app/sw.js'], capture_output=True, check=True).stdout.decode()
    return "const CACHE='homecoming-v7.107';" in nuevo and nuevo == viejo.replace("homecoming-v7.105", "homecoming-v7.107", 1)


async def main():
    nuevo = open(HTML, 'rb').read() if HTML else subprocess.run(['git', '-C', REPO, 'show', NUEVA + ':app/index.html'], capture_output=True, check=True).stdout
    viejo = subprocess.run(['git', '-C', REPO, 'show', REF + ':app/index.html'], capture_output=True, check=True).stdout
    rng = random.Random(SEMILLA)
    F = fijos(); nf = len(F)
    casos = list(F)
    for i in range(N):
        dia = DIAS[i % len(DIAS)]; con = (i % 4) != 3
        casos.append((f'azar{i}', azar(rng, dia, con), dia, con))
    R = {'resumen': 'v7107igual', 'html': HTML or NUEVA + ':app/index.html', 'ref': REF, 'semilla': SEMILLA, 'casos': 0, 'acciones': 0, 'avisos_extra_distintos': 0,
         'tip37_visto': 0, 'quincena_vista': 0, 'cah_vista': 0, 'intRow_sin_bandera': 0, 'textos_revisados': 0,
         'fallan': []}
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CHROME)
        pgs = []
        for nm, h in (('nueva', nuevo), ('v7.105', viejo)):
            b = servir(h)
            ctx = await br.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica',
                                       reduced_motion='reduce', locale='es-CR')
            await ctx.add_init_script(SEMBRAR)
            pg = await ctx.new_page()
            pg.on('pageerror', lambda e, nm=nm: ERRS.append((nm, 'pageerror: ' + str(e)[:200])))
            pg.on('console', lambda m, nm=nm: ERRS.append((nm, 'console: ' + m.text[:200])) if m.type == 'error' and 'favicon' not in (m.location or {}).get('url', '') and '404' not in m.text else None)
            await pg.clock.set_fixed_time(DIAS[0] + 'T10:00:00-06:00')
            await pg.goto(b + '/manifest.webmanifest')
            await pg.evaluate("([k,v])=>localStorage.setItem(k,v)", [KEY, json.dumps(F[0][1])])
            await pg.goto(b + '/index.html')
            await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
            await pg.wait_for_timeout(800)
            pgs.append(pg)
        dic = [json.loads(await pg.evaluate("()=>JSON.stringify({es:I18N.es,en:I18N.en})")) for pg in pgs]
        R['diccionario_malo'] = revisar_diccionario(*dic)
        R['sw_solo_cache'] = revisar_sw()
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
            for c in ('ls0', 'M', 'sim', 'simO', 'pq', 'mp', 'free', 'left', 'quin', 'G', 'pfQuin'):
                x = primera_dif(a[c], b[c])
                if x: dif[c] = x
            for t in set(a['tabs']) | set(b['tabs']):
                x = primera_dif(a['tabs'].get(t), b['tabs'].get(t))
                if x: dif['tab_' + t] = x
            for h in set(a['hojas']) | set(b['hojas']):
                x = primera_dif(a['hojas'].get(h), b['hojas'].get(h))
                if x: dif['hoja_' + h] = x
            if (a.get('xprev') is None) != (b.get('xprev') is None) or a.get('xprev') != b.get('xprev'):
                dif['aviso_extra'] = primera_dif(a.get('xprev'), b.get('xprev')) or {'nueva': a.get('xprev'), 'v7105': b.get('xprev')}
                R['avisos_extra_distintos'] += 1
            # la llave: sin bandera, ninguna pestaña tiene #intRow (en ninguna de las dos)
            if a['bandera'] != 'undefined' or any(a['intRow'].values()) or any(b['intRow'].values()):
                R['intRow_sin_bandera'] += 1
                dif['intRow_sin_bandera'] = {'bandera': a['bandera'], 'nueva': a['intRow'], 'v7105': b['intRow']}
            # la fila de la hoja de ahorro: en la nueva, una sola, al final de #fundProg, con cah_h; en la v7.105, ninguna
            cp = a['cah']['progress']
            okc = (cp['n'] == 1 and cp['id'] and cp['enFund'] and cp['ultimo'] and (cp['texto'] or '').startswith(cp['cah_h'])) if a['fundProg'] else cp['n'] == 0
            okc = okc and a['fundProg'] and all(a['cah'][t]['n'] == 0 for t in ('today', 'debts', 'savings'))
            okc = okc and all(v['n'] == 0 for v in b['cah'].values())
            if okc: R['cah_vista'] += 1
            else: dif['fila_ahorrar'] = {'nueva': a['cah'], 'fundProg': a['fundProg'], 'v7105': b['cah']}
            if '[tip37]' in a['tabs'].get('today', ''):
                R['tip37_visto'] += 1
                if '[tip37]' not in b['tabs'].get('today', ''): dif['tip37'] = 'la v7.105 no muestra su tip37 el mismo día'
            if a['quin'] not in ('null', None): R['quincena_vista'] += 1
            bs = basura([('tab_' + t, v) for t, v in a['tabs'].items()] + [('hoja_' + h, v) for h, v in a['hojas'].items()]
                        + [('aviso_extra', a.get('xprev')), ('fila_ahorrar', a['cah']['progress'].get('texto'))])
            R['textos_revisados'] += len(a['tabs']) + len(a['hojas']) + 2
            if bs: dif['texto_basura'] = bs[:4]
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
        # ------------------------------------------------ la llave con la bandera puesta (solo la nueva)
        pg = pgs[0]
        LL = {'estados': 0, 'con_fila': 0, 'sin_fila_bien': 0, 'hoja_abierta': 0, 'hoja_con_ahorro': 0, 'se_va_al_quitarla': 0, 'malos': []}
        ejemplos = [('ejemplo_' + k + '_' + lg, k, '2026-11-06', lg) for k in ('base', 'tight') for lg in ('es', 'en')]
        for nom, st, dia, con in ejemplos + casos[:nf + LLAVE]:
            LL['estados'] += 1
            await pg.clock.set_fixed_time(dia + 'T10:00:00-06:00')
            await pg.evaluate(SEMBRAR)
            if isinstance(st, str):   # los datos de ejemplo de la app (loadDemo), en es y en en
                await pg.evaluate(CARGAR, [KEY, json.dumps(F[0][1], ensure_ascii=False)])
                await pg.evaluate("([k,lg])=>{S.lang=lg;loadDemo(k);save(true);}", [st, con])
            else:
                await pg.evaluate(CARGAR, [KEY, json.dumps(st, ensure_ascii=False)])
            await pg.evaluate("()=>{window.HC_INTERESES=true}")
            v = await pg.evaluate(LLAVE_VER)
            malo = None
            if v['hay'] != v['debe']:
                malo = {'fila': v['hay'], 'deberia': v['debe']}
            elif v['hay']:
                LL['con_fila'] += 1
                if not (v['texto'] or '').startswith(v['espera']):
                    malo = {'texto': v['texto'], 'espera': v['espera']}
                else:
                    await pg.click('#intRow [data-action="intereses"]')
                    try:
                        await pg.wait_for_function("t=>{const h=document.querySelector('#sheet h3');return h&&h.textContent.trim()===t}", arg=v['int_h'], timeout=3000)
                        LL['hoja_abierta'] += 1
                        sh = await pg.evaluate("()=>{const s=document.getElementById('sheet');return {tx:s?s.innerText:'',sav:!!document.querySelector('#sheet #intSave, #sheet #intSame, #sheet #intNever')}}")
                        if sh['sav']: LL['hoja_con_ahorro'] += 1
                        bs = basura([('hoja_intereses', sh['tx'])])
                        if bs: malo = {'texto_basura': bs[:4]}
                    except Exception:
                        h3 = await pg.evaluate("()=>{const h=document.querySelector('#sheet h3');return h?h.textContent:null}")
                        malo = {'hoja': h3, 'espera': v['int_h']}
            else:
                LL['sin_fila_bien'] += 1
            await pg.evaluate("()=>{delete window.HC_INTERESES}")
            v2 = await pg.evaluate(LLAVE_VER)
            if v2['hay']: malo = (malo or {}); malo['sigue_sin_bandera'] = True
            else: LL['se_va_al_quitarla'] += 1
            if malo: LL['malos'].append({'caso': nom, **malo})
        await br.close()
    for d in TMP: shutil.rmtree(d, True)
    R['llave'] = LL
    R['errores_consola'] = ERRS[:10]
    R['ok_todo_igual'] = not R['fallan']
    R['ok_sin_errores'] = not ERRS
    R['ok_diccionario'] = not R['diccionario_malo']
    R['ok_sw'] = R['sw_solo_cache']
    R['ok_llave'] = (not LL['malos'] and LL['con_fila'] > 0 and LL['hoja_con_ahorro'] > 0 and LL['sin_fila_bien'] > 0 and LL['hoja_abierta'] == LL['con_fila']
                     and LL['se_va_al_quitarla'] == LL['estados'] and R['intRow_sin_bandera'] == 0)
    R['ok_controles'] = R['tip37_visto'] > 0 and R['quincena_vista'] > 0 and R['acciones'] > 0 and R['cah_vista'] > 0
    R['fallan_n'] = len(R['fallan']); R['fallan'] = R['fallan'][:12]
    R['pasa'] = R['ok_todo_igual'] and R['ok_sin_errores'] and R['ok_diccionario'] and R['ok_sw'] and R['ok_llave'] and R['ok_controles']
    print(json.dumps(R, ensure_ascii=False, indent=1))
    assert R['pasa'], 'v7107igual falla: %d estados distintos de la v7.105 (el primero: %s); llave %s; diccionario %s; sw %s' % (
        R['fallan_n'], R['fallan'][0]['caso'] if R['fallan'] else '-', 'bien' if R['ok_llave'] else 'MAL',
        'bien' if R['ok_diccionario'] else 'MAL', 'bien' if R['ok_sw'] else 'MAL')


if __name__ == '__main__':
    asyncio.run(main())
