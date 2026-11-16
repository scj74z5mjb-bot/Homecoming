# Prueba del revisor, v7.66 «Tu mes», K1 («Por día», N1 y N2). 19 oct.
# La app v7.64 todavía no tiene «Por día». Lo que se prueba:
#   1. que lo que «Por día» va a usar (paydays().days, daysToPayday(), freeCash()) y las tres pantallas de hoy
#      (Tu plata arriba, el total de «Tu mes», la cajita de Hoy) dan lo que dice el modelo propio (modelo766.py, escrito desde el spec);
#   2. la fórmula N1 y la división de la hoja (N2, C4), evaluadas dentro de la página con las funciones de la app, contra el modelo;
#   3. cada mutación de K1 (M1–M7 y «sin el floor de adentro»): en qué casos da distinto que el modelo.
# Reloj fijo (clock.install) y zona America/Costa_Rica. Escenarios fijos del borrador + N al azar con semilla fija.
# Uso: CHROME=... APP=/ruta/index.html N=400 SEMILLA=766 python3 k1_pordia.py
import asyncio, os, sys, json, re, random, threading, functools, shutil, tempfile
from datetime import date, timedelta
from fractions import Fraction as Fr
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import modelo766 as M

APP = os.path.abspath(os.environ['APP']); CARPETA = tempfile.mkdtemp(prefix='k1-')
shutil.copytree(os.path.dirname(APP), CARPETA, dirs_exist_ok=True); shutil.copyfile(APP, os.path.join(CARPETA, 'index.html'))
KEY = re.search(r"const KEY='([^']+)'", open(APP, encoding='utf8').read()).group(1)
class H(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
while True:
    port = random.randint(20000, 60000)
    try: srv = ThreadingHTTPServer(('127.0.0.1', port), functools.partial(H, directory=CARPETA)); break
    except OSError: continue
threading.Thread(target=srv.serve_forever, daemon=True).start(); BASE = f'http://127.0.0.1:{port}'

def dinero(n, cur): n = int(n); return cur + f'{n:,}'

def estado(salary, ess, payday, cur='₡', budget=0, debts=(), payments=(), fund_monthly=0, yearly=()):
    return {'lang': 'es', 'theme': 'light', 'cur': cur, 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': salary, 'hours': 173, 'essentials': ess,
            'payday': payday, 'budget': budget, 'method': 'snowball', 'planDone': True, 'debts': list(debts), 'fund': {'balance': 0, 'monthly': fund_monthly, 'log': []},
            'yearly': list(yearly), 'aguinaldo': 0, 'payments': list(payments), 'toured': True, 'tips': {'today': True, 'debts': True, 'money': True, 'progress': True}}

def con_libre(free, ess, payday, cur='₡', centimos=0):
    """sin deudas, sin ahorro ni gastos del año: salary = free + ess (+ céntimos que no cambian el redondeo si son < .5)"""
    return estado(free + ess + centimos, ess, payday, cur)

FIJOS = []
def fijo(nombre, st, hoy, hora='10:00'): FIJOS.append(dict(nombre=nombre, st=st, hoy=hoy, hora=hora))
# ejemplos del borrador
fijo('41292 en 30 (día 24, 3 oct)', con_libre(41292, 300000, 24), date(2026, 10, 3))
fijo('2999 en 30', con_libre(2999, 300000, 24), date(2026, 10, 3))
fijo('3000 en 30', con_libre(3000, 300000, 24), date(2026, 10, 3))
fijo('3099 en 31 (día 24, 30 oct)', con_libre(3099, 300000, 24), date(2026, 10, 30))
fijo('3100 en 31', con_libre(3100, 300000, 24), date(2026, 10, 30))
fijo('45000 en 28 (día 15, 20 feb 2027)', con_libre(45000, 300000, 15), date(2027, 2, 20))
fijo('45000 en 30 (día 24, 3 oct)', con_libre(45000, 300000, 24), date(2026, 10, 3))
fijo('45000 en 31 (día 24, 30 oct)', con_libre(45000, 300000, 24), date(2026, 10, 30))
fijo('negativo', con_libre(-12345, 300000, 24), date(2026, 10, 3))
fijo('cero', con_libre(0, 300000, 24), date(2026, 10, 3))
fijo('sin lo básico', estado(500000, 0, 24), date(2026, 10, 3))
fijo('9e15-1', con_libre(9 * 10**15 - 1 - 300000, 300000, 24), date(2026, 10, 3))
fijo('salario ,48 (452317.48, sin deudas)', estado(452317.48, 300000, 24), date(2026, 10, 3))
fijo('salario ,48 con pago 55500.50 (6l R)', estado(452317.48, 300000, 24, budget=55500.50, debts=[dict(id='d1', name='Visa', type='card', balance=200000, apr=36, min=10000, due=5, ins=0)]), date(2026, 10, 3))
# M5: céntimos >= ,5 y free = 100·m·d (el borrador lo dice en la mutación; no está en la lista de escenarios)
fijo('M5: salario 303000,5 → free 3000 en 30', estado(303000 - 0.5, 300000, 24), date(2026, 10, 3))
fijo('M5: salario 345000,5 → free 45000 en 30', estado(345000 - 0.5, 300000, 24), date(2026, 10, 3))
fijo('dólares 27.07×30', con_libre(812, 1000, 24, cur='$'), date(2026, 10, 3))
fijo('dólares 2999 en 30', con_libre(2999, 1000, 24, cur='$'), date(2026, 10, 3))
for P in (1, 15, 24, 28, 29, 30, 31):
    for hoy in (date(2026, 10, min(P, 31)), date(2026, 10, min(P, 31)) - timedelta(days=1), date(2026, 10, min(P, 31)) + timedelta(days=1),
                date(2027, 2, 28), date(2028, 2, 29), date(2028, 2, 28), date(2026, 12, 31), date(2027, 1, 1), date(2026, 11, 30)):
        for hora in ('00:05', '23:55'):
            fijo(f'día {P}, hoy {hoy}, {hora}', con_libre(41292, 300000, P), hoy, hora)
# todas las deudas en 0 y pagos en el período (R6 a): el corte del día de pago
pz = [dict(id='p1', debt='d1', date='2026-10-24', total=10000.4, interest=0, ins=0, extra=False),      # el día de pago: cuenta (período nuevo)
      dict(id='p2', debt='d1', date='2026-10-23', total=7000, interest=0, ins=0, extra=False),         # el día antes: período anterior
      dict(id='p3', debt='d1', date='2026-10-25', total=5000.2, interest=0, ins=0, extra=False),
      dict(id='p4', debt='d1', date='2026-10-26', total=9999, interest=0, ins=0, extra=True)]          # extra: no cuenta
d0 = [dict(id='d1', name='Visa', type='card', balance=0, apr=36, min=10000, due=5, ins=0)]
for hoy in (date(2026, 10, 23), date(2026, 10, 24), date(2026, 10, 25), date(2026, 10, 26)):
    fijo(f'deudas en 0, pagos, hoy {hoy}', estado(400000, 300000, 24, budget=50000, debts=d0, payments=pz), hoy)
fijo('con ahorro y gastos del año', estado(500000.5, 300000.4, 24, budget=60000, debts=[dict(id='d1', name='Visa', type='card', balance=100, apr=0, min=50, due=5, ins=0)],
     fund_monthly=20000.5, yearly=[dict(id='y1', name='Marchamo', amount=210000, month=12), dict(id='y2', name='Regalo', amount=6, month=3, once=True, paid='2026-09-01'),
                                   dict(id='y3', name='Riteve', amount=18, month=4)]), date(2026, 10, 3))

def azar(rng, k):
    P = rng.choice([1, 15, 24, 28, 29, 30, 31, rng.randint(1, 31), rng.randint(1, 31)])
    hoy = rng.choice([date(2026, 10, 1) + timedelta(days=rng.randint(0, 540)), date(2027, 2, 28), date(2028, 2, 29), date(2026, 12, 31), date(2027, 1, 1)])
    if rng.random() < .3:                                                     # el día de pago, el día antes o el después en ese mes
        dp = M.dia_de_pago(hoy.year, hoy.month, P); hoy = dp + timedelta(days=rng.choice([-1, 0, 0, 1]))
    cur = '$' if rng.random() < .2 else '₡'; esc = 1 if cur == '$' else 1000
    ess = 0 if rng.random() < .08 else (rng.randint(1, 900) * 1000 if cur == '₡' else rng.randint(100, 3000))
    if rng.random() < .2: ess = ess + rng.choice([0.4, 0.5, 0.49, 0.51])
    modo = rng.choice(['vivas', 'vivas', 'cero', 'nada'])
    debts, pays, budget = [], [], 0
    last, nxt, days = M.periodo(hoy, P)
    if modo == 'vivas':
        debts = [dict(id='d1', name='Visa', type='card', balance=rng.randint(1000, 900000), apr=rng.choice([0, 24, 36]), min=5000, due=5, ins=0)]
        budget = rng.randint(5, 400) * esc + rng.choice([0, 0, 0.5, 0.49, 0.25])
    elif modo == 'cero':
        debts = [dict(id='d1', name='Visa', type='card', balance=0, apr=36, min=5000, due=5, ins=0)]
        budget = rng.randint(5, 400) * (1000 if cur == '₡' else 1)
        for j in range(rng.randint(0, 4)):
            dd = last + timedelta(days=rng.randint(-3, max(0, (hoy - last).days + 2)))
            pays.append(dict(id=f'p{j}', debt='d1', date=dd.isoformat(), total=rng.randint(1, 90000 if cur == '₡' else 90) + rng.choice([0, 0, 0.5, 0.2]), interest=0, ins=0, extra=rng.random() < .15))
    fm = 0 if rng.random() < .5 else rng.randint(1, 60000 if cur == '₡' else 60) + rng.choice([0, 0.5, 0.3])
    yr = [] if rng.random() < .6 else [dict(id='y1', name='Marchamo', amount=rng.randint(1, 300000 if cur == '₡' else 300), month=rng.randint(1, 12))]
    S0 = estado(0, ess, P, cur, budget, debts, pays, fm, yr); p0 = M.partes(S0, hoy)
    # el ingreso: alrededor de una frontera de centena (100·m·d), o al azar
    st = 100 if cur == '₡' else 1
    tipo = rng.random()
    if tipo < .35: free_obj = st * rng.randint(0, 60) * days + rng.choice([-1, 0, 0, 1, -days, days - 1])
    elif tipo < .5: free_obj = rng.randint(-5000, 5000) if cur == '₡' else rng.randint(-50, 50)
    elif tipo < .55: free_obj = rng.randint(10**12, 9 * 10**15)
    else: free_obj = rng.randint(0, 2000000 if cur == '₡' else 6000)
    sal = free_obj + p0['ess'] + p0['debt'] + p0['fund'] + p0['yr']
    sal = sal + rng.choice([0, 0, 0, -0.5, 0.48, 0.49, -0.49, 0.25]) if sal > 1 else max(1, sal)
    if rng.random() < .03: sal = 0                                            # salario 0 (solo por archivo)
    S0['salary'] = sal
    return dict(nombre=f'azar {k}', st=S0, hoy=hoy, hora=rng.choice(['00:05', '10:00', '23:55']))

LEER = """()=>{const q=s=>{const e=document.querySelector(s);return e?e.textContent.replace(/\\s+/g,' ').trim():null};
 const free=freeCash(),pd=paydays(),dtp=daysToPayday(),p=monthParts(),cur=S.cur||'₡',st=cur==='₡'?100:1,F=Math.floor,R=Math.round;
 const now=today(),dm=new Date(now.getFullYear(),now.getMonth()+1,0).getDate(),dl=new Date(pd.last.getFullYear(),pd.last.getMonth()+1,0).getDate();
 const f5=S.salary-p.ess-p.debt-p.fund-p.yr;
 const a=(fr,d,s,fo,fi)=>fr>0?fo(fi(fr/d)/s)*s:0;
 const o={free,days:pd.days,last:localISO(pd.last),next:localISO(pd.next),dtp,p,
  cand:a(free,pd.days,st,F,F),hoja:F(free/pd.days),
  mut:{M1:a(free,dtp,st,F,F),M2_las_dos:a(free,pd.days,st,R,R),M2_afuera:a(free,pd.days,st,R,F),M2_adentro:a(free,pd.days,st,F,R),
   M3:a(free,pd.days,cur==='₡'?1000:1,F,F),M4:a(free,pd.days,100,F,F),M5:a(f5,pd.days,st,F,F),M6_mes_de_hoy:a(free,dm,st,F,F),M6_mes_del_pago:a(free,dl,st,F,F),
   sin_floor_adentro:free>0?F(free/pd.days/st)*st:0},
  hojaMut:{M7:R(free/pd.days),M5:F(f5/pd.days)}};
 tab='savings';render();o.top=q('#moneyCard .big');o.tot=q('#mnTot .amt');o.mndays=q('#mnDays .num');o.eyebrow=q('#moneyCard .eyebrow');
 tab='today';render();o.until=q('#untilCard .num');return o;}"""

async def correr(b, c):
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica'); pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.clock.install(time=c['hoy'].isoformat() + 'T' + c['hora'] + ':00-06:00'); await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(c['st'])]); await pg.goto(BASE + '/index.html'); await pg.wait_for_timeout(300)
    o = await pg.evaluate(LEER); await ctx.close(); o['errs'] = errs; return o

def revisar(c, o):
    S, hoy, f = c['st'], c['hoy'], []
    cur = S['cur']; last, nxt, days = M.periodo(hoy, S['payday']); dtp = M.dias_al_pago(hoy, S['payday']); p = M.partes(S, hoy); free = p['free']
    exacto = abs(free) < 2**53
    if o['days'] != days: f.append(f'days app {o["days"]} modelo {days}')
    if o['last'] != last.isoformat() or o['next'] != nxt.isoformat(): f.append(f'período app {o["last"]}→{o["next"]} modelo {last}→{nxt}')
    if o['dtp'] != dtp: f.append(f'daysToPayday app {o["dtp"]} modelo {dtp}')
    if exacto and o['free'] != free: f.append(f'freeCash app {o["free"]} modelo {free}')
    a = M.por_dia(free, days, cur); hj = M.division_hoja(free, days)
    if exacto and o['cand'] != a: f.append(f'N1 en la página {o["cand"]} modelo {a}')
    if exacto and free > 0 and o['hoja'] != hj: f.append(f'división de la hoja en la página {o["hoja"]} modelo {hj}')
    # las pantallas de hoy: el mismo número
    if Fr(str(S['essentials'])) > 0:
        if exacto and o['top'] != dinero(abs(free), cur): f.append(f'Tu plata arriba {o["top"]} modelo {dinero(abs(free), cur)}')
        if exacto and o['tot'] != dinero(abs(free), cur): f.append(f'total de «Tu mes» {o["tot"]} modelo {dinero(abs(free), cur)}')
        if exacto and free >= 0 and o['until'] != dinero(free, cur): f.append(f'Hoy {o["until"]} modelo {dinero(free, cur)}')
        if o['top'] != o['tot'] or (free >= 0 and o['until'] != o['top']): f.append(f'pantallas distintas: {o["top"]} / {o["tot"]} / {o["until"]}')
    n = re.match(r'(\d+)', o['mndays'] or '')
    if n and int(n.group(1)) != dtp: f.append(f'cajita de los días {o["mndays"]} modelo {dtp}')
    # invariantes de N1 sobre el modelo (exacto)
    inv = []
    if free > 0:
        if not a * days <= free: inv.append('a·d > free')
        if cur == '₡' and a % 100: inv.append('a % 100 ≠ 0')
        if not free - a * days < 101 * days: inv.append('free − a·d ≥ 101·d')
        if not free - a * days <= (100 if cur == '₡' else 1) * days - 1: inv.append('free − a·d > st·d − 1')
    if (days == dtp) != (hoy == last): inv.append('{n} = días que faltan fuera del día de pago')
    f += inv
    cajita = M.sale_cajita(S, free, a)
    # una mutación se ve si hay lo básico y da otro número: o cambia la cajita, o la hace salir o desaparecer
    mut = {k: (v != a) for k, v in o['mut'].items()} if exacto and Fr(str(S['essentials'])) > 0 else {}
    hmut = {k: (v != hj) for k, v in o['hojaMut'].items()} if exacto and free > 0 and cajita else {}
    return f, dict(free=free, days=days, dtp=dtp, a=a, hoja=hj, cajita=cajita, mut=mut, hmut=hmut, exacto=exacto)

async def main():
    rng = random.Random(int(os.environ.get('SEMILLA', '766'))); N = int(os.environ.get('N', '400'))
    casos = list(FIJOS) + [azar(rng, k) for k in range(N)]
    cuenta = dict(casos=0, fallas=0, con_cajita=0, no_exactos=0, errores_consola=0); atrapa = {}; atrapa_fijos = {}; atrapa_hoja = {}; fallas = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        for c in casos:
            o = await correr(b, c); f, r = revisar(c, o); cuenta['casos'] += 1
            if o['errs']: cuenta['errores_consola'] += 1; f.append('consola: ' + '; '.join(o['errs'])[:200])
            cuenta['con_cajita'] += r['cajita']; cuenta['no_exactos'] += not r['exacto']
            for k, v in r['mut'].items():
                if v:
                    atrapa[k] = atrapa.get(k, 0) + 1
                    if not c['nombre'].startswith('azar'): atrapa_fijos.setdefault(k, []).append(c['nombre'])
            for k, v in r['hmut'].items():
                if v: atrapa_hoja[k] = atrapa_hoja.get(k, 0) + 1; (atrapa_fijos.setdefault('hoja ' + k, []).append(c['nombre']) if not c['nombre'].startswith('azar') else None)
            linea = dict(caso=c['nombre'], hoy=c['hoy'].isoformat(), hora=c['hora'], payday=c['st']['payday'], cur=c['st']['cur'], salary=c['st']['salary'],
                         free=r['free'], days=r['days'], dtp=r['dtp'], a=r['a'], hoja=r['hoja'], cajita=r['cajita'], top=o['top'], tot=o['tot'], until=o['until'], fallas=f)
            print(json.dumps(linea, ensure_ascii=False)); sys.stdout.flush()
            if f: cuenta['fallas'] += 1; fallas.append(linea)
        await b.close()
    print('CUENTA', json.dumps(cuenta, ensure_ascii=False))
    print('MUTACIONES (casos con cajita donde «Por día» da distinto que el modelo):', json.dumps(atrapa, ensure_ascii=False))
    print('MUTACIONES DE LA HOJA (fila 2):', json.dumps(atrapa_hoja, ensure_ascii=False))
    for k in sorted(atrapa_fijos): print('  fijos que atrapan', k, '→', len(atrapa_fijos[k]), atrapa_fijos[k][:6])
    todas = ['M1', 'M2_las_dos', 'M2_afuera', 'M2_adentro', 'M3', 'M4', 'M5', 'M6_mes_de_hoy', 'M6_mes_del_pago', 'sin_floor_adentro']
    print('SIN ATRAPAR:', [k for k in todas if not atrapa.get(k)], 'hoja:', [k for k in ('M7', 'M5') if not atrapa_hoja.get(k)])
    print('FALLAS', len(fallas))
    for l in fallas[:30]: print('  ', json.dumps(l, ensure_ascii=False)[:600])

asyncio.run(main())
