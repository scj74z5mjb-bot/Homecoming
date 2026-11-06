"""k038test.py · spec 6bg (propuesta K038): «Pagado ✓» y «Por pagar» de «Tus deudas» en Tu mes son los de «Pagos de este mes».

Regla 12: la escribió quien construyó proto/k038 (no es independiente); la revisa otro agente. Los números esperados de los casos fijos salen de
la cuenta del spec hecha aquí a mano (suma de lo que muestra cada fila, cada una redondeada a la unidad con .5 hacia arriba), no del código de la app.
La comparación con la v7.105 usa la versión de 2b8dc652 (proto/v7105) en el mismo estado, el mismo reloj (10:00 en Costa Rica) y el mismo Math.random.

Casos (SOLO=id,id):
  spec        el ejemplo de 6bd.3 (cuotas de ₡100.50 pagada y de ₡200.50 con ₡50.50, y la tarjeta de ₡25,000): Tu mes «Pagado ✓ −₡152» y
              «Por pagar −₡25,150», iguales a «Pagaste ₡152» y «Por pagar ₡25,150» de la hoja; sin la tarjeta, ₡152 y ₡150. ES y EN, día y noche
  cuatro      M1 de la revisión 1 de la v7.104: cuatro cuotas de ₡200.50 con ₡10.50 cada una y la tarjeta: Tu mes ₡44 y ₡25,761, como la hoja
  tres049     tres cuotas de ₡1,000.49 pagadas con ₡1,000.49 (A2 de la revisión 2): la hoja como la v7.105 («Faltan ₡1» en las tres, ninguna
              en ₡0) y Tu mes ₡3,000 y ₡3
  pagadas050  tres cuotas de ₡100.50 pagadas y una tarjeta a medias sin céntimos: Tu mes ₡403 y ₡51, como la hoja; la fila de la tarjeta
              dice ₡51 (lo que falta de verdad), igual que Hoy y «Ya pagué»
  todo        el mes ya pagado (A1 de la revisión 2: ₡100.50 y ₡200.50 pagadas): Tu mes una fila «Pagadas este mes ✓ −₡302», la hoja ₡302 y
              ₡0, todo igual a la v7.105
  futuro      un pago con fecha de pasado mañana (llega de otro teléfono): Tu mes cuenta lo que la hoja cuenta (₡10,614 y ₡15,000)
  cero        dos pagos de ₡0.40 a dos cuotas: la hoja dice «Pagaste ₡0»; Tu mes una sola fila «Por pagar» con el total (la v7.105
              decía «Pagado ✓ −₡1»)
  una_fila    lo pagado redondeado una vez ya llega al total (₡169,875) y la hoja dice ₡169,874 y ₡1 (una tarjeta pagada con el mínimo exacto
              del banco, ₡66,684.33, queda «Faltan ₡1»): Tu mes sigue con una sola fila «Pagadas 3 de 4» de ₡169,875, como la v7.105
  sincent     sin céntimos, Tu mes y la hoja letra por letra iguales a la v7.105
  azar        K038_N estados al azar (semilla K038_SEMILLA): realistas (cuotas, tarjetas y préstamos con pólizas, con y sin céntimos; pagos
              exactos, del banco, a medias, en dos partes, de más, «Sí, era todo», extra, de deudas quitadas, de la bienvenida, del mes anterior)
              y de estrés (también con fecha futura), días 1 a 31. En cada uno: (1) Tu mes = la hoja; (2) igual a la v7.105 en todo lo demás:
              monthParts, monthPayments, freeCash, leftNow, dayAmount, proQuin, Hoy, Deudas, Progreso, Tu plata sin las filas de «Tus
              deudas», la hoja «Pagos de este mes» entera, «Por día» y la quincena; (3) las filas de «Tus deudas» cambian solo donde la v7.105
              no cuadraba con la hoja. Control: al menos 8 estados donde la v7.105 no cuadraba
  320         Tu plata a 320 × 568 con el ejemplo del spec, día y noche, ES y EN: nada fuera de la pantalla ni montos cortados
  consola     sin errores de consola ni de página

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python k038test.py                         (../app contra la v7.105)
  K038_HTML=/ruta/index.html python k038test.py   (otra versión; con la v7.105 fallan spec, cuatro, tres049, pagadas050, futuro, cero, azar y 320)
  K038_REF=/ruta/index.html                  (la v7.105 para comparar; si no, `git show 2b8dc652:app/index.html`)
JSON por caso y assert al final. No comprobado en iPhone ni en WebKit.
"""
import asyncio, atexit, functools, json, os, random, re, shutil, socket, subprocess, sys, tempfile, threading, traceback
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(AQUI, '..'))
_h = os.environ.get('K038_HTML') or os.path.join(REPO, 'app', 'index.html')
HTML = os.path.join(_h, 'index.html') if os.path.isdir(_h) else os.path.abspath(_h)
REF = '2b8dc652'   # la v7.105 (proto/v7105)
_CH = '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
CHROME = os.environ.get('CHROME') or (_CH if os.path.exists(_CH) else None)
KEY = 'homecoming.v7.proto'
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
N = int(os.environ.get('K038_N', '240'))
SEMILLA = int(os.environ.get('K038_SEMILLA', '38'))
HOY = '2026-10-28'
DIAS = ['2026-10-01', '2026-10-05', '2026-10-10', '2026-10-15', '2026-10-20', '2026-10-28', '2026-10-31', '2026-11-06', '2026-11-15', '2026-11-30']
ERRS, TMP = [], []


def servir(html_bytes):
    d = tempfile.mkdtemp(prefix='k038-'); TMP.append(d)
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


def html_ref():
    p = os.environ.get('K038_REF')
    if p:
        return open(p, 'rb').read()
    return subprocess.run(['git', '-C', REPO, 'show', REF + ':app/index.html'], capture_output=True, check=True).stdout


def ok(R, k, cond, info=None):
    R['ok_' + k] = bool(cond)
    if not cond and info is not None:
        R.setdefault('falla', {})[k] = info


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


TAR = lambda: deuda('d1', 'Tarjeta Azul', 'card', 300000, 25000, 15, 42)
DOS = lambda a, b: [deuda('d2', 'Celular', 'cuotas', 1000, a, 5, n=10), deuda('d3', 'Tele', 'cuotas', 2000, b, 10, n=10)]
FIJOS = {
    'spec': lambda: base([TAR()] + DOS(100.50, 200.50), [pago('k1', 'd2', '2026-10-05', 100.50), pago('k2', 'd3', '2026-10-06', 50.50)], 25302),
    'spec2': lambda: base(DOS(100.50, 200.50), [pago('k1', 'd2', '2026-10-05', 100.50), pago('k2', 'd3', '2026-10-06', 50.50)], 301,
                          pro={'on': True, 'g': [], 'q': {'on': True, 'a': 400000}}),
    'cuatro': lambda: base([TAR()] + [deuda(f'c{i}', f'Cuota {i}', 'cuotas', 2005, 200.50, 3 + i, n=10) for i in range(4)],
                           [pago(f'k{i}', f'c{i}', f'2026-10-0{3 + i}', 10.50) for i in range(4)], 25805),
    'tres049': lambda: base([deuda(i, i.upper(), 'cuotas', 9000, 1000.49, 5 + k, n=9) for k, i in enumerate('abc')],
                            [pago('k' + i, i, f'2026-10-0{5 + k}', 1000.49) for k, i in enumerate('abc')], 3002),
    'pagadas050': lambda: base([deuda(f'c{i}', f'Cuota {i}', 'cuotas', 1005, 100.50, 3 + i, n=10) for i in range(3)] + [deuda('t', 'Tarjeta', 'card', 300000, 150, 20, 42)],
                               [pago(f'k{i}', f'c{i}', f'2026-10-0{3 + i}', 100.50) for i in range(3)] + [pago('kt', 't', '2026-10-10', 100)], 453),
    'todo': lambda: base(DOS(100.50, 200.50), [pago('k1', 'd2', '2026-10-05', 100.50), pago('k2', 'd3', '2026-10-06', 50.50), pago('k3', 'd3', '2026-10-20', 150)], 301),
    'todo2': lambda: base(DOS(100.50, 200.50), [pago('k1', 'd2', '2026-10-05', 100.50), pago('k2', 'd3', '2026-10-06', 200.50)], 301, lang='en'),
    'futuro': lambda: base([TAR(), deuda('d2', 'Celular', 'cuotas', 6140, 614, 20, n=10)], [pago('k1', 'd1', '2026-10-15', 10000), pago('k2', 'd2', '2026-10-30', 614)], 25614),
    'cero': lambda: base([TAR()] + DOS(100, 200), [pago('k1', 'd2', '2026-10-05', 0.40), pago('k2', 'd3', '2026-10-06', 0.40)], 25300),
    # R1053 de la medición (scratchpad k038): la tarjeta 4 pagada con el mínimo exacto del banco (₡66,684.33) queda «Faltan ₡1»
    'una_fila': lambda: base([deuda('d1', 'Tarjeta 1', 'card', 779395, 20123, 27, 51.51), deuda('d2', 'Cuotas 2', 'cuotas', 495410, 49541, 12, n=10),
                              deuda('d3', 'Préstamo 3', 'loan', 16070991, 94868.63, 18, 24), deuda('d4', 'Tarjeta 4', 'card', 1160912, 66684.33, 7, 30.11)],
                             [pago('p1', 'd1', '2026-10-12', 4629, all=1), pago('p2', 'd2', '2026-10-06', 49541), pago('p3', 'd3', '2026-10-10', 49020.28, interest=49020.28, all=1),
                              pago('p4', 'd4', '2026-10-01', 66684.33)], 231216.96, payday=1, method='avalanche'),
    'sincent': lambda: base([TAR()] + DOS(100, 200), [pago('k1', 'd2', '2026-10-05', 100), pago('k2', 'd3', '2026-10-06', 50)], 25300),
}


def _m(rng, lo, hi, con, p):
    v = rng.randint(lo, hi)
    if con and rng.random() < p:
        v += rng.randint(1, 99) / 100
    return round(v, 2)


def realista(rng, con):
    """Primer paso: deudas sin pagos (los pagos los arma pagos_de() con lo que la app dice que le toca a cada deuda)."""
    debts = []
    for i in range(rng.choice([1, 2, 2, 3, 3, 3, 4, 5])):
        tp = rng.choice(['card', 'card', 'loan', 'cuotas', 'cuotas'])
        if tp == 'card':
            bal = _m(rng, 30000, 1500000, con, .6)
            d = deuda(f'd{i+1}', f'Tarjeta {i+1}', tp, bal, _m(rng, 5000, max(6000, int(bal * .08)), con, .55), rng.randint(1, 28), rng.choice([36, 42, 51.51]))
        elif tp == 'loan':
            d = deuda(f'd{i+1}', f'Préstamo {i+1}', tp, _m(rng, 300000, 25000000, con, .75), _m(rng, 15000, 400000, con, .7), rng.randint(1, 28), rng.choice([8.5, 12, 18, 24]))
            if rng.random() < .55:
                d['ins'] = _m(rng, 1500, 25000, con, .7); d['min'] = round(d['min'] + d['ins'], 2)
        else:
            q = _m(rng, 3000, 60000, con, .4); n = rng.randint(1, 24)
            d = deuda(f'd{i+1}', f'Cuotas {i+1}', tp, round(q * n, 2), q, rng.randint(1, 28), n=n)
        if rng.random() < .07: d['_fin'] = True
        debts.append(d)
    mins = sum(d['min'] for d in debts)
    b = mins + rng.choice([0, 0, 0, rng.randint(1, 20) * 1000, rng.randint(1, 9999)])
    pro = rng.random() < .35
    return base(debts, [], round(b + (rng.choice([.5, .37]) if con and rng.random() < .15 else 0), 2) if con else int(round(b)), rng.choice(['es', 'es', 'en']),
                salary=rng.choice([450000, 652317.48 if con else 652317, 900000]), essentials=rng.choice([0, 200000, 400000.5 if con else 400000]),
                payday=rng.choice([15, 30, 1, 28, 31]), method=rng.choice(['snowball', 'avalanche']),
                fund={'balance': rng.choice([0, 80000]), 'monthly': rng.choice([0, 50000, 12500])},
                pro={'on': pro, 'g': [], 'q': {'on': pro and rng.random() < .6, 'a': rng.choice([200000, 300000])}})


def pagos_de(rng, e, dia, con, plan):
    ym, dd = dia[:7], int(dia[8:10]); y, m = int(dia[:4]), int(dia[5:7]); pm_ = f'{y}-{m-1:02d}' if m > 1 else f'{y-1}-12'
    pays = []

    def P(debt, total, date=None, **kw):
        pays.append(pago(f'p{len(pays)+1}', debt, date or f'{ym}-{rng.randint(1, dd):02d}', round(total, 2), **kw)); return pays[-1]
    for d in e['debts']:
        pl = plan.get(d['id']) or int(-(-d['min'] // 1))
        if d.pop('_fin', None):
            P(d['id'], max(1, min(d['balance'], pl))); d['balance'] = 0; continue
        r = rng.random()
        if r < (.25 if d['due'] <= dd else .7): pass
        elif r < .55: P(d['id'], pl)
        elif r < .66: P(d['id'], d['min'] if con else pl)
        elif r < .76: P(d['id'], _m(rng, max(1, int(pl * .1)), max(2, int(pl * .9)), con, .45))
        elif r < .83:
            a = _m(rng, max(1, int(pl * .3)), max(2, int(pl * .6)), con, .45); P(d['id'], a); P(d['id'], (d['min'] if con and rng.random() < .5 else pl) - a)
        elif r < .89: P(d['id'], pl + _m(rng, 1, max(2, int(pl * .5)), con, .45))
        else: P(d['id'], _m(rng, max(1, int(pl * .2)), max(2, int(pl * .8)), con, .45), all=1)
        if rng.random() < .1: P(d['id'], _m(rng, 500, 50000, con, .5), extra=True)
        if rng.random() < .2: P(d['id'], _m(rng, 500, 50000, con, .4), date=f'{pm_}-{rng.randint(1, 28):02d}')
    if rng.random() < .1: P('dx', _m(rng, 1000, 40000, con, .5), name='Tarjeta vieja')
    if rng.random() < .05:
        ids = [d['id'] for d in e['debts'] if d['type'] != 'cuotas']; p = P('onb0', _m(rng, 1000, 60000, con, .5), pre=True)
        if ids and rng.random() < .6: p['to'] = rng.choice(ids)
    e['payments'] = pays
    return e


def _c(rng, hi, p, con):
    v = rng.randint(0, hi)
    if con and rng.random() < p:
        v += rng.choice([.5, .4, .6, .49, .51, .05, .95, .3, .7, .01, .99]) if rng.random() < .7 else rng.randint(1, 99) / 100
    return round(v, 2)


def estres(rng, dia, con):
    """El barrido del revisor 2 de la v7.104 (v7104igual.azar), con pagos de fecha futura."""
    ym, dd = dia[:7], int(dia[8:10]); y, m = int(dia[:4]), int(dia[5:7]); pm_ = f'{y}-{m-1:02d}' if m > 1 else f'{y-1}-12'
    debts = []
    for i in range(rng.randint(1, 4)):
        tp = rng.choice(['card', 'loan', 'cuotas', 'cuotas', 'card'])
        bal = _c(rng, rng.choice([800, 5000, 60000, 400000]), .7, con)
        if rng.random() < .08: bal = 0
        if con and rng.random() < .05: bal = round(rng.randint(0, 99) / 100, 2)
        d = deuda(f'd{i+1}', f'Deuda {i+1}', tp, bal, max(1, _c(rng, rng.choice([300, 3000, 25000]), .7, con)), rng.randint(1, 28), rng.choice([0, 18, 42, 51.51]))
        if tp == 'loan' and rng.random() < .5: d['ins'] = _c(rng, 3000, .7, con)
        if tp == 'cuotas': d['n'] = rng.randint(1, 24)
        debts.append(d)
    ids = [d['id'] for d in debts]; mins = sum(d['min'] + d['ins'] for d in debts)
    budget = round(mins + rng.choice([0, 0, rng.randint(0, 2000), rng.randint(0, 50000)]) + (rng.choice([0, .5, .4, .6]) if con and rng.random() < .3 else 0), 2)
    pays = []
    for j in range(rng.randint(0, 7)):
        k = rng.random(); debt = rng.choice(ids)
        p = pago(f'p{j+1}', debt, f'{ym}-{rng.randint(1, dd):02d}', _c(rng, rng.choice([200, 3000, 30000]), .8, con))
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
    pro = rng.random() < .35
    return base(debts, pays, budget, rng.choice(['es', 'en']), salary=rng.choice([450000, 900000]), essentials=rng.choice([0, 200000, 400000]),
                payday=rng.choice([15, 30, 1, 28]), method=rng.choice(['snowball', 'avalanche']),
                pro={'on': pro, 'g': [], 'q': {'on': pro and rng.random() < .6, 'a': rng.choice([300000, 400000])}})


# ---------------------------------------------------------------- lo que se lee en la página (DOM; los números crudos solo para comparar versiones)
SEMBRAR = "(()=>{let s=7104;Math.random=()=>{s=(s*1103515245+12345)%2147483648;return s/2147483648;};})()"
CARGAR = r"""([key,json])=>{try{closeSheet(true)}catch(e){};localStorage.clear();localStorage.setItem(key,json);load();return 1;}"""
PLAN = r"""()=>{const o={};monthPayments().forEach(x=>{if(!x.d.gone)o[x.d.id]=x.plan;});return o;}"""
LEER = r"""()=>{
 const N=s=>(s||'').replace(/[   ]/g,' ').replace(/[ \t]+/g,' ').replace(/\n+/g,'\n').trim();
 const num=s=>{s=N(s);const d=s.replace(/[^0-9]/g,'');return d?(/[−-]/.test(s)?-1:1)*parseInt(d,10):null;};
 const J=R=>JSON.stringify(R===undefined?null:R,(k,v)=>v===Infinity?'Inf':(typeof v==='number'&&isNaN(v))?'NaN':v);
 const cerrar=()=>{try{closeSheet(true)}catch(e){}};const hoja=()=>{const s=document.getElementById('sheet');return s?N(s.innerText):'';};
 const L=I18N[S.lang]||I18N.es,dl=N(L.mn_o_debts),mp=monthPayments();
 const o={raw:J({M:monthParts(),mp:mp.map(x=>({id:x.d.id,a:x.amount,p:!!x.paid,pt:x.paidTotal,pa:x.part,pl:x.plan,all:!!x.all,r:x.rest})),f:freeCash(),l:leftNow(),
   d:S.essentials>0?dayAmount():null,q:typeof proQuin==='function'?proQuin():null}),tabs:{},hojas:{},live:monthParts().live,
   lab:{paid:N(L.yv_row_paid),toPay:N(L.mp_to_pay),done:N(L.mn_o_debts_done),pa:N(L.pa_paid)}};
 for(const tb of ['today','debts','progress']){cerrar();tab=tb;render(true);o.tabs[tb]=N(document.getElementById('view').innerText);}
 cerrar();tab='savings';render(true);
 const rows=[...document.querySelectorAll('#payOrder .row-btn')].filter(r=>{const n=r.querySelector('.name').cloneNode(true),s=n.querySelector('small');if(s)s.remove();return N(n.textContent)===dl;});
 o.tm=rows.map(r=>({sm:N((r.querySelector('.name small')||{}).innerText),amt:num(r.querySelector('.amt').innerText)}));
 rows.forEach(r=>r.style.display='none');o.tabs.savings_sin_deudas=N(document.getElementById('view').innerText);
 if(mp.length){cerrar();shMonth();const h=document.getElementById('mpHero'),lin=[...h.querySelectorAll('p')].map(p=>N(p.innerText)),pl=lin.find(x=>x.startsWith(o.lab.pa));
   o.sh={left:num(h.querySelector('.big').innerText),paid:pl?num(pl.slice(o.lab.pa.length)):null,
     rows:[...document.querySelectorAll('#payList .mp-row')].map(r=>({id:r.dataset.id,done:r.classList.contains('done'),amt:num(r.querySelector('.amt').innerText),sm:num(r.querySelector('.mp-r small').innerText)})),
     pay:(b=>b?{id:b.dataset.id,a:+b.dataset.amount}:null)(document.getElementById('mpPay'))};o.hojas.month=hoja();}
 cerrar();try{shPerDay();o.hojas.perday=hoja();}catch(e){o.hojas.perday='error:'+e.message;}
 if(typeof proQuin==='function'&&proQuin()){cerrar();try{shQuin();o.hojas.quin=hoja();}catch(e){o.hojas.quin='error:'+e.message;}}
 cerrar();tab='today';render(true);
 const fc=document.querySelector('.focus-card .big'),pb=document.querySelector('.focus-card [data-action=pay]');
 o.hoy={next:fc?num(fc.innerText):null,id:pb?pb.dataset.id:null,pre:pb?+pb.dataset.amount:null};
 return o;}"""


def cuadra(x):
    """Tu mes contra la hoja, en una misma versión. None si cuadra (o no hay qué comparar); si no, qué no cuadra."""
    if not x['live'] or not x.get('sh') or not x['tm']:
        return None
    sh, tm, lab = x['sh'], x['tm'], x['lab']
    if len(tm) == 2:
        if tm[0]['sm'] != lab['paid'] or tm[1]['sm'] != lab['toPay']:
            return {'filas_raras': tm}
        if (abs(tm[0]['amt']), abs(tm[1]['amt'])) != (sh['paid'], sh['left']):
            return {'tu_mes': (abs(tm[0]['amt']), abs(tm[1]['amt'])), 'hoja': (sh['paid'], sh['left'])}
        return None
    t = abs(tm[0]['amt'])
    if t != sh['paid'] + sh['left']:
        return {'tu_mes_total': t, 'hoja': (sh['paid'], sh['left'])}
    if tm[0]['sm'] == lab['done'] and sh['left'] != 0:
        return {'pagadas_con_por_pagar': sh['left']}
    return None


def dif(a, b):
    if a == b: return None
    a, b = str(a), str(b); i = 0
    while i < min(len(a), len(b)) and a[i] == b[i]: i += 1
    return {'nueva': a[max(0, i - 50):i + 70], 'v7105': b[max(0, i - 50):i + 70]}


class Pags:
    def __init__(self, br, url_n, url_r):
        self.br, self.url, self.p = br, {'n': url_n, 'r': url_r}, {}

    async def pg(self, k, W=390, H=844, tema='light'):
        kk = (k, W, H, tema)
        if kk in self.p: return self.p[kk]
        ctx = await self.br.new_context(viewport={'width': W, 'height': H}, service_workers='block', timezone_id='America/Costa_Rica',
                                        reduced_motion='reduce', locale='es-CR', color_scheme=tema)
        await ctx.add_init_script(SEMBRAR)
        pg = await ctx.new_page()
        pg.on('pageerror', lambda e: ERRS.append((k, 'pageerror: ' + str(e)[:200])))
        pg.on('console', lambda m: ERRS.append((k, 'console: ' + m.text[:200])) if m.type == 'error' and 'favicon' not in (m.location or {}).get('url', '') and '404' not in m.text else None)
        await pg.clock.set_fixed_time(HOY + 'T10:00:00-06:00')
        await pg.goto(self.url[k] + '/manifest.webmanifest')
        await pg.evaluate("([k,v])=>localStorage.setItem(k,v)", [KEY, json.dumps(base([], [], 0))])
        await pg.goto(self.url[k] + '/index.html')
        await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
        await pg.wait_for_timeout(400)
        self.p[kk] = pg
        return pg

    async def leer(self, k, st, dia=HOY, lang=None, tema='light', W=390, H=844):
        pg = await self.pg(k, W, H, tema)
        st = json.loads(json.dumps(st)); st['theme'] = tema
        if lang: st['lang'] = lang
        await pg.clock.set_fixed_time(dia + 'T10:00:00-06:00')
        await pg.evaluate(SEMBRAR); await pg.evaluate(CARGAR, [KEY, json.dumps(st, ensure_ascii=False)]); await pg.evaluate(SEMBRAR)
        return await pg.evaluate(LEER)


def tm_par(x):
    return tuple(abs(r['amt']) for r in x['tm'])


async def fijo(P, R, nom, esperado_tm, esperado_sh, langs=(('es', 'light'),), hoja_v7105=True, extra=None):
    """Tu mes (montos de las filas de «Tus deudas») y la hoja (Pagaste, Por pagar) como dice el spec; la hoja igual a la v7.105."""
    for lang, tema in langs:
        tg = f'{nom}_{lang}_{tema}'
        x, r = await P.leer('n', FIJOS[nom](), lang=lang, tema=tema), await P.leer('r', FIJOS[nom](), lang=lang, tema=tema)
        ok(R, f'tu_mes_{tg}', tm_par(x) == esperado_tm, {'tu_mes': x['tm'], 'esperado': esperado_tm, 'v7105': r['tm']})
        ok(R, f'hoja_{tg}', (x['sh']['paid'], x['sh']['left']) == esperado_sh, {'hoja': (x['sh']['paid'], x['sh']['left']), 'esperado': esperado_sh})
        ok(R, f'cuadra_{tg}', cuadra(x) is None, cuadra(x))
        if hoja_v7105:
            ok(R, f'hoja_igual_v7105_{tg}', x['hojas'].get('month') == r['hojas'].get('month') and x['sh'] == r['sh'], dif(x['hojas'].get('month'), r['hojas'].get('month')) or {'n': x['sh'], 'r': r['sh']})
        for c in ('raw', 'tabs', 'hoy'):
            ok(R, f'{c}_igual_v7105_{tg}', x[c] == r[c], dif(x[c], r[c]))
        if extra:
            extra(R, tg, x, r)
        R.setdefault('visto', {})[tg] = {'tu_mes': x['tm'], 'hoja': [x['sh']['paid'], x['sh']['left']], 'filas': [(f['id'], f['done'], f['amt']) for f in x['sh']['rows']], 'v7105_tu_mes': r['tm']}


TODOS = (('es', 'light'), ('en', 'dark'), ('es', 'dark'), ('en', 'light'))


async def c_spec(P, R):
    await fijo(P, R, 'spec', (152, 25150), (152, 25150), TODOS)
    await fijo(P, R, 'spec2', (152, 150), (152, 150))


async def c_cuatro(P, R):
    await fijo(P, R, 'cuatro', (44, 25761), (44, 25761))


async def c_tres049(P, R):
    def sin_cero(R, tg, x, r):
        pend = [f for f in x['sh']['rows'] if not f['done']]
        ok(R, f'faltan_1_en_las_tres_{tg}', len(pend) == 3 and all(f['amt'] == 1 and f['sm'] == 1 for f in pend), x['sh']['rows'])
    await fijo(P, R, 'tres049', (3000, 3), (3000, 3), extra=sin_cero)


async def c_pagadas050(P, R):
    def tarjeta(R, tg, x, r):
        f = [f for f in x['sh']['rows'] if f['id'] == 't']
        ok(R, f'tarjeta_51_{tg}', f and f[0]['amt'] == 51 and not f[0]['done'] and x['hoy']['next'] == 51 and x['hoy']['pre'] == 51 and x['sh']['pay'] == {'id': 't', 'a': 51}, {'filas': x['sh']['rows'], 'hoy': x['hoy'], 'pay': x['sh']['pay']})
    await fijo(P, R, 'pagadas050', (403, 51), (403, 51), extra=tarjeta)


async def c_todo(P, R):
    for nom, lang in (('todo', 'es'), ('todo2', 'en')):
        x, r = await P.leer('n', FIJOS[nom]()), await P.leer('r', FIJOS[nom]())
        ok(R, f'una_fila_302_{nom}', len(x['tm']) == 1 and x['tm'][0]['sm'] == x['lab']['done'] and abs(x['tm'][0]['amt']) == 302, x['tm'])
        ok(R, f'hoja_302_y_0_{nom}', (x['sh']['paid'], x['sh']['left']) == (302, 0), x['sh'])
        ok(R, f'igual_v7105_{nom}', all(x[c] == r[c] for c in ('raw', 'tabs', 'hoy', 'tm', 'sh', 'hojas')), {c: dif(x[c], r[c]) for c in ('raw', 'tabs', 'hoy', 'tm', 'sh', 'hojas') if x[c] != r[c]})


async def c_futuro(P, R):
    await fijo(P, R, 'futuro', (10614, 15000), (10614, 15000))


async def c_cero(P, R):
    x, r = await P.leer('n', FIJOS['cero']()), await P.leer('r', FIJOS['cero']())
    ok(R, 'hoja_pagaste_0', (x['sh']['paid'], x['sh']['left']) == (0, 25300), x['sh'])
    ok(R, 'una_fila_por_pagar', len(x['tm']) == 1 and x['tm'][0]['sm'] == x['lab']['toPay'] and abs(x['tm'][0]['amt']) == 25300, {'n': x['tm'], 'v7105': r['tm']})
    ok(R, 'cuadra', cuadra(x) is None, cuadra(x))
    ok(R, 'hoja_igual_v7105', x['hojas'].get('month') == r['hojas'].get('month'), dif(x['hojas'].get('month'), r['hojas'].get('month')))
    ok(R, 'control_v7105_decia_1', tm_par(r) == (1, 25299), r['tm'])


async def c_una_fila(P, R):
    """Cuándo se parte en dos no cambia (6bg.4): lo pagado redondeado una vez (₡169,875) ya llega al total, así que la v7.105 muestra una sola
    fila «Pagadas 3 de 4» con ₡169,875, aunque la hoja diga ₡169,874 pagado y ₡1 por pagar. Sigue igual (no hay número de «Pagado» que no cuadre)."""
    x, r = await P.leer('n', FIJOS['una_fila']()), await P.leer('r', FIJOS['una_fila']())
    ok(R, 'hoja_169874_y_1', (x['sh']['paid'], x['sh']['left']) == (169874, 1), x['sh'])
    ok(R, 'una_fila_169875', len(x['tm']) == 1 and abs(x['tm'][0]['amt']) == 169875 and x['tm'][0]['sm'] not in (x['lab']['paid'], x['lab']['done'], x['lab']['toPay']), x['tm'])
    ok(R, 'igual_v7105', all(x[c] == r[c] for c in ('raw', 'tabs', 'hoy', 'tm', 'sh', 'hojas')), {c: dif(x[c], r[c]) for c in ('raw', 'tabs', 'hoy', 'tm', 'sh', 'hojas') if x[c] != r[c]})


async def c_sincent(P, R):
    for lang, tema in TODOS:
        x, r = await P.leer('n', FIJOS['sincent'](), lang=lang, tema=tema), await P.leer('r', FIJOS['sincent'](), lang=lang, tema=tema)
        ok(R, f'igual_v7105_{lang}_{tema}', all(x[c] == r[c] for c in ('raw', 'tabs', 'hoy', 'tm', 'sh', 'hojas')) and tm_par(x) == (150, 25150), {c: dif(x[c], r[c]) for c in ('raw', 'tabs', 'hoy', 'tm', 'sh', 'hojas') if x[c] != r[c]})


async def c_azar(P, R):
    rng = random.Random(SEMILLA)
    malos = {'no_cuadra': [], 'se_mueve': [], 'tu_mes_cambia_sin_motivo': []}
    n_desajuste_v7105, n_cent, n_partidas = 0, 0, 0
    pn = await P.pg('n')
    for i in range(N):
        dia = DIAS[i % len(DIAS)]; con = i % 5 != 4
        if i % 3 == 2:
            st = estres(rng, dia, con)
        else:
            st = realista(rng, con)
            await pn.clock.set_fixed_time(dia + 'T10:00:00-06:00')
            await pn.evaluate(SEMBRAR); await pn.evaluate(CARGAR, [KEY, json.dumps(st, ensure_ascii=False)])
            st = pagos_de(rng, st, dia, con, await pn.evaluate(PLAN))
        x, r = await P.leer('n', st, dia), await P.leer('r', st, dia)
        n_cent += con
        cx, cr = cuadra(x), cuadra(r)
        if cr: n_desajuste_v7105 += 1
        if len(x['tm']) == 2: n_partidas += 1
        if cx: malos['no_cuadra'].append({'i': i, 'dia': dia, 'que': cx})
        d = {c: dif(x[c], r[c]) for c in ('raw', 'tabs', 'hoy', 'sh', 'hojas') if x[c] != r[c]}
        if d: malos['se_mueve'].append({'i': i, 'dia': dia, 'que': d})
        if x['tm'] != r['tm'] and not cr:
            malos['tu_mes_cambia_sin_motivo'].append({'i': i, 'dia': dia, 'n': x['tm'], 'v7105': r['tm']})
    ok(R, 'tu_mes_igual_a_la_hoja', not malos['no_cuadra'], malos['no_cuadra'][:4])
    ok(R, 'nada_mas_cambia', not malos['se_mueve'], malos['se_mueve'][:3])
    ok(R, 'tu_mes_cambia_solo_donde_no_cuadraba', not malos['tu_mes_cambia_sin_motivo'], malos['tu_mes_cambia_sin_motivo'][:4])
    ok(R, 'control_hay_desajustes_en_v7105', n_desajuste_v7105 >= 8, n_desajuste_v7105)
    R['visto'] = {'estados': N, 'con_centimos': n_cent, 'tu_mes_partido': n_partidas, 'v7105_no_cuadraba': n_desajuste_v7105}


async def c_320(P, R):
    for lang, tema in TODOS:
        pg = await P.pg('n', 320, 568, tema)
        st = FIJOS['spec'](); st['theme'] = tema; st['lang'] = lang
        await pg.clock.set_fixed_time(HOY + 'T10:00:00-06:00')
        await pg.evaluate(CARGAR, [KEY, json.dumps(st, ensure_ascii=False)])
        await pg.evaluate("()=>{try{closeSheet(true)}catch(e){};tab='savings';render(true);}"); await pg.wait_for_timeout(300)
        m = await pg.evaluate("""()=>{const W=innerWidth,out=[];document.querySelectorAll('#payOrder .row-btn, #payOrder .row-btn *').forEach(e=>{const r=e.getBoundingClientRect();
          if(r.width>0&&(r.right>W+.5||r.left<-.5))out.push(e.className+' '+r.left.toFixed(1)+','+r.right.toFixed(1));if(e.classList&&e.classList.contains('amt')&&e.scrollWidth>e.clientWidth+1)out.push('cortado '+e.innerText);});
          return {out:out.slice(0,6),sw:document.documentElement.scrollWidth,W,filas:[...document.querySelectorAll('#payOrder .row-btn .amt')].map(a=>a.innerText.trim())};}""")
        ok(R, f'320_{lang}_{tema}', not m['out'] and m['sw'] <= m['W'] + 1 and any('152' in f for f in m['filas']), m)


CASOS = [('spec', c_spec), ('cuatro', c_cuatro), ('tres049', c_tres049), ('pagadas050', c_pagadas050), ('todo', c_todo), ('futuro', c_futuro),
         ('cero', c_cero), ('una_fila', c_una_fila), ('sincent', c_sincent), ('azar', c_azar), ('320', c_320), ('consola', None)]


async def main():
    nuevo, viejo = open(HTML, 'rb').read(), html_ref()
    resumen, fallan = {}, []
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CHROME) if CHROME else await p.chromium.launch()
        P = Pags(br, servir(nuevo), servir(viejo))
        for nom, fn in CASOS:
            if SOLO and nom not in SOLO:
                continue
            R = {'caso': nom}
            if fn is None:
                ok(R, 'sin_errores', not ERRS, ERRS[:8])
            else:
                try:
                    await fn(P, R)
                except Exception as ex:
                    R['ok_sin_excepcion'] = False; R['excepcion'] = (type(ex).__name__ + ': ' + str(ex))[:400]; R['traza'] = traceback.format_exc()[-800:]
            R['pasa'] = all(v for k, v in R.items() if k.startswith('ok_')) and any(k.startswith('ok_') for k in R)
            print(json.dumps(R, ensure_ascii=False, default=str)); sys.stdout.flush()
            resumen[nom] = 'pasa' if R['pasa'] else 'falla'
            if not R['pasa']:
                fallan.append(nom)
        await br.close()
    for d in TMP:
        shutil.rmtree(d, True)
    print(json.dumps({'resumen': 'k038test', 'html': HTML, 'ref': REF, 'casos': resumen, 'fallan': fallan}, ensure_ascii=False))
    assert resumen and not fallan, f'fallan: {fallan}'


if __name__ == '__main__':
    asyncio.run(main())
