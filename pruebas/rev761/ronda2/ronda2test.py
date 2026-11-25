# Prueba de los arreglos de la ronda 2 de la revisión de la matemática de la v7.61 (spec 8e, propuesto el 15 oct).
# Escrita aparte, desde el spec (8e, F1 a F7, 8d, 17c) y el informe de la revisión, sin mirar cómo lo calcula la app:
# los valores esperados salen del modelo aparte `pruebas/fechaquieta_ref.py`, con la regla B de 8e.1 (15 oct: con algún
# pago este mes, el mes 1 termina donde quedás si pagás lo que falta de «Cuánto va a cada deuda»). La fecha de la regla A
# (la primera propuesta) y la del modelo del revisor (`regla_interes.py`, que es la regla A) se anotan solo para comparar.
# De la app solo se leen la pantalla y, como en las pruebas del revisor, «Cuánto va a cada deuda»
# (monthPayments), «Me cayó plata extra» (shExtra) y el paso 5 de Armá tu plan.
#
#   H1 (8e.1) · la fecha de «Terminás todo» de Tu plan el 14 oct, otra vez después de pagar lo que pide «Cuánto va a cada
#               deuda» (F3) y el 3 nov (F4): las tres iguales y iguales al modelo. Casos: el 12 del revisor (una tarjeta,
#               «Ya pagué» ₡26,000 y ₡70,000 de plata extra: set. 2027) y cuatro propios (dos deudas con plata extra,
#               una tarjeta pagada de más, un préstamo con póliza y plata extra, avalancha con una pagada de más).
#   H2 (8e.2) · ¿Y si…? «Pongo un pago extra»: sin «₡-»; el ahorro de intereses y los meses salen de los planes desde la
#               base (los de «Terminás», con 8e.1): el caso 34 del revisor (con y sin la deuda quitada) y el 594 de
#               nombres.py (en inglés, sin número negativo).
#   H3 (8e.3) · caso 34 con la quitada (pago mayor que los mínimos y las quitadas dejan el mes 1 en ₡0 de más): Tu plan
#               «Lo de más va a», la deuda marcada en «Me cayó plata extra», ¿Y si…? «Esa plata va a» y el paso 5
#               «Empezás por» nombran la misma deuda, la de F6 del modelo.
#   H1 con quitadas (8e.1 B) · una deuda quitada con pagos este mes (8d.1) y una deuda pagada de más: dos casos propios
#               donde el modelo con la regla A (y la de antes) da una fecha que se corre el 3 nov y B no, y los casos 72 y 80
#               de quitadas_azar.py (semilla 2), donde la app con la regla A rompía F4 (en el modelo las tres reglas dan igual).
#   N2 y F3 (8e.1 B corregida) · el ejemplo de la revisión del código: una tarjeta cuyo mínimo no cubre el interés; anotar
#               solo la cuota de ₡1,000 de una compra a cuotas no puede mover «Terminás» (23 meses con y sin el pago).
#   8e.4 · un préstamo con póliza pagado en dos mitades con la hoja de «Ya pagué» de verdad (campos como vienen): la
#               segunda mitad trae ₡0 de póliza, el saldo queda donde dice el modelo y la fecha no se mueve (F3, F4).
#   Controles · sin pagos este mes (8e.1: no cambia nada; misma fecha que e9506e3), solo plata extra sin pago normal,
#               el caso 34 sin pagos (¿Y si…? igual que e9506e3) y el 34 sin la quitada para H3 (fuera de la regla).
#
# Reloj fijo (14 oct y 3 nov de 2026, hora de Costa Rica). Imprime un JSON por caso y sale con código 1 si algo falla.
# Uso (desde pruebas/): CHROME=... python3 rev761/ronda2/ronda2test.py      APP=/ruta/index.html para otra copia; SOLO=h1-a,h3-34
import asyncio, os, sys, json, re, random, threading, functools, shutil, tempfile, importlib.util
from decimal import Decimal as D
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(AQUI, '..', '..')))      # pruebas/
sys.path.insert(0, AQUI)
import fechaquieta_ref as F       # modelo aparte de la fecha quieta (con 8e.1)
import modelo as MR               # modelo del revisor (sin 8e.1; la regla la agrega regla_interes.simular_i1)

def carga_sin_main(nombre):
    """regla_interes.py corre su prueba al importarlo: se carga sin la última línea («main()»)."""
    ruta = os.path.join(AQUI, nombre + '.py'); src = open(ruta, encoding='utf8').read()
    src = re.sub(r'\nmain\(\)\s*$', '\n', src); m = type(sys)('ri'); m.__file__ = ruta
    exec(compile(src, ruta, 'exec'), m.__dict__); return m
RI = carga_sin_main('regla_interes')

APP = os.path.abspath(os.environ.get('APP') or os.path.join(AQUI, '..', '..', '..', 'app', 'index.html'))
CARPETA = tempfile.mkdtemp(prefix='r2t-')
shutil.copytree(os.path.dirname(APP), CARPETA, dirs_exist_ok=True); shutil.copyfile(APP, os.path.join(CARPETA, 'index.html'))
KEY = re.search(r"const KEY='([^']+)'", open(APP, encoding='utf8').read()).group(1)
class H(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
while True:
    port = random.randint(20000, 60000)
    try: srv = ThreadingHTTPServer(('127.0.0.1', port), functools.partial(H, directory=CARPETA)); break
    except OSError: continue
threading.Thread(target=srv.serve_forever, daemon=True).start(); BASE = f'http://127.0.0.1:{port}'
HOY, NOV, YM = '2026-10-14', '2026-11-03', '2026-10'
SOLO = {x for x in os.environ.get('SOLO', '').split(',') if x}

# ------------------------------------------------------------------ estados
def deuda(id, name, type, bal, mn, apr, ins=0):
    return {'id': id, 'onb': False, 'name': name, 'type': type, 'balance': float(bal), 'apr': apr, 'min': mn, 'due': 15, 'ins': ins}
def pago(id, debt, date, total, interest=0, ins=0, extra=False, name=None):
    p = {'id': id, 'debt': debt, 'date': date, 'total': float(total), 'interest': float(interest), 'ins': float(ins), 'extra': extra}
    if name: p['name'] = name
    return p
def estado(debts, pays, bud, met='snowball', lang='es'):
    return {'lang': lang, 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 900000, 'hours': 173, 'essentials': 400000, 'payday': 30,
            'budget': bud, 'method': met, 'planDone': True, 'debts': debts, 'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'aguinaldo': 0, 'payments': pays,
            'toured': True, 'tips': {'today': True, 'debts': True, 'money': True, 'progress': True}}
def a_modelo(debts): return [F.deuda(d['id'], d['balance'], d['apr'], d['min'], d['ins'], cuota=d['type'] == 'cuotas') for d in debts]
def pagos_modelo(pays): return [F.pago_normal(p['debt'], p['date'], p['total'], p['interest'], p['ins'], p.get('extra', False)) for p in pays]
def mes_abs(ym, n): y, m = map(int, ym.split('-')); k = m - 1 + n - 1; return '%04d-%02d' % (y + k // 12, k % 12 + 1)

def armar(debts, bud, met, acciones, n0=0):
    """Arma el estado del 14 oct desde las deudas como estaban el 1.º: cada acción (id, total o 'parte', extra, fecha)
    se anota como lo haría la hoja de «Ya pagué» o de «Me cayó plata extra» (F._anotar: el interés del pago normal es lo
    que falta del interés del mes de su base F1). 'parte' = la parte de «Cuánto va a cada deuda» en ese momento (modelo)."""
    hoy = a_modelo(debts); ps = []
    for k, (i, t, x, f) in enumerate(acciones):
        d = next(z for z in hoy if z['id'] == i)
        if t == 'parte':
            pt, _ = F.partes_del_mes(F.base_del_mes(hoy, ps, HOY), bud, met); t = pt[i]
        F._anotar(d, ps, t, x, f)
    ds = [dict(o, balance=float(m['balance'])) for o, m in zip(debts, hoy)]
    pays = [pago('p%d' % (n0 + k), p['debt'], p['date'], p['total'], p['interest'], p['ins'], p['extra']) for k, p in enumerate(ps)]
    return ds, pays

# ------------------------------------------------------------------ el modelo (valores esperados)
def esperado_fecha(debts, pays, bud, met, cuando, h1='B'):
    r = F.terminas(a_modelo(debts), pagos_modelo(pays), cuando, bud, met, h1=h1)
    return r['fin'] if r['ok'] else None
def fecha_revisor(debts, pays, bud, met):
    """El modelo del revisor con su regla propuesta (la regla A de 8e.1): regla_interes.fecha_oct(propuesta=True). Sin quitadas.
    Desde que el spec cambió a B solo se anota, para comparar con la regla A de fechaquieta_ref."""
    hoy = [dict(d, balance=D(str(d['balance']))) for d in debts]
    ps = [dict(p, total=D(str(p['total'])), interest=D(str(p['interest'])), ins=D(str(p['ins']))) for p in pays]
    m = RI.fecha_oct(hoy, ps, bud, met, True)
    return mes_abs(YM, m) if m else None
def plan_base(debts, pays, bud, met, h1='B'):
    r, base = F.terminas(a_modelo(debts), pagos_modelo(pays), HOY, bud, met, h1=h1, detalle=True); return r
def nombre_f6(debts, pays, bud, met):
    """F6 / punto 9: la primera deuda con saldo hoy a la que le llega lo de más en el plan desde la base."""
    r = plan_base(debts, pays, bud, met); vivas = {d['id'] for d in debts if d['balance'] > .005}
    for h in r['hits']:
        v = [i for i in h if i in vivas]
        if v: return next(d['name'] for d in debts if d['id'] == v[0])
    return None
def ysi_modelo(debts, pays, bud, met, monto, a_quien, h1='B'):
    """¿Y si…? «Pongo un pago extra» con un monto que cabe en una sola deuda (17c: el plan como queda al anotarlo con
    «Anotar un pago extra»; 8e.2: meses e intereses de los dos planes de «Terminás», con 8e.1 B: el mes 1 termina donde
    quedás si pagás lo que falta, con los intereses ya anotados más los que faltan)."""
    sin = plan_base(debts, pays, bud, met, h1)
    ds2 = [dict(d, balance=d['balance'] - monto) if d['id'] == a_quien else d for d in debts]
    assert next(d for d in debts if d['id'] == a_quien)['balance'] > monto
    con = plan_base(ds2, pays + [pago('ysi', a_quien, HOY, monto, extra=True)], bud, met, h1)
    return dict(meses_antes=sin['meses'] - con['meses'], ahorro=int((sin['interes_total'] - con['interes_total']).quantize(D(1), rounding='ROUND_HALF_UP')))

# ------------------------------------------------------------------ la app
LEE_PLAN = """()=>{const t=document.querySelector('#planCard');const txt=t?t.innerText.replace(/\\s+/g,' ').trim():'';
  let f=null;try{const P=plan(),e=planEndQ(S.debts,S.budget,S.method,P,monthPayments());f=e.m+e.sh}catch(e){}
  return {txt,f,rows:monthPayments().map(x=>({id:x.d.id,gone:!!x.d.gone,amount:x.amount,paid:!!x.paid}))}}"""
JS_PASO = "n=>{closeSheet(true);wiz=null;wizOpen();for(let k=0;k<12&&wiz&&wiz.step<n;k++){const s=wiz.step;if(s===4){const c=document.querySelector('.wiz [data-action=wiz-choose][data-m='+S.method+']')||document.querySelector('.wiz [data-action=wiz-choose]');if(c)c.click();}else wizNext();if(!wiz||wiz.step===s)break;}return wiz&&wiz.step}"

async def abrir(b, st, cuando):
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica'); pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.clock.install(time=cuando + 'T10:00:00-06:00'); await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(st)]); await pg.goto(BASE + '/index.html'); await pg.wait_for_timeout(450)
    await pg.click('#nav [data-tab=debts]'); await pg.wait_for_timeout(250)
    return ctx, pg, errs

async def leer_fecha(b, st, cuando):
    ctx, pg, errs = await abrir(b, st, cuando); r = await pg.evaluate(LEE_PLAN); await ctx.close()
    # Spec 6bl.3, v7.113: «en N meses» son meses de calendario: N = el mes de «Terminás» menos este mes (antes, F2: N = meses del plan, y la
    # fecha era este mes + N − 1). Con N = 0 dice «Terminás todo este mes.» y con 1 «Terminás todo en 1 mes.» (y en inglés igual).
    if re.search(r'Terminás todo este mes|Everything is paid this month', r['txt']):
        r['N'] = 0
    else:
        n = re.search(r'(?:Terminás todo en unos|Terminás todo en|Everything is paid in about|Everything is paid in) (\d+)', r['txt'])
        r['N'] = int(n.group(1)) if n else None
    r['fecha'] = mes_abs(cuando[:7], r['N'] + 1) if r['N'] is not None else None; r['errs'] = errs
    return r

async def leer_nombres(b, st, monto):
    """Tu plan «Lo de más va a», ¿Y si…? con el monto, la deuda marcada en «Me cayó plata extra» y el paso 5 «Empezás por»."""
    ctx, pg, errs = await abrir(b, st, HOY); r = {}
    # v8 (spec 6v8.1 fila 31): «Lo de más va a X.» queda en #planOrder dentro de span.rc-fuera (escondido), así que se lee el textContent, como v760test (decfc7fb);
    # con el camino («El camino a casa») las paradas que reciben lo de más van en .rc-va .rc-nombre (tanda 4 del otro agente, K074)
    tp = await pg.evaluate("()=>{const t=document.querySelector('#planCard');return t?t.textContent.replace(/\\s+/g,' ').trim():''}")
    paradas = await pg.evaluate("()=>[...document.querySelectorAll('#planCard .rc-va .rc-nombre')].map(e=>e.textContent.trim())")
    if paradas:
        r['tuplan'] = ' y '.join(paradas)
    else:
        ms = [x.group(1) for x in re.finditer(r'(?:Lo de más va a|What you add on top goes to) (.+?)\. ', tp + ' ') if x.group(1) not in ('una sola deuda a la vez', 'one debt at a time')]
        r['tuplan'] = ms[-1] if ms else None
    r['sug'] = await pg.evaluate("()=>{try{shExtra();const s=document.querySelector('#xDebt');const v=s?s.options[s.selectedIndex].text:null;closeSheet(true);return v}catch(e){return 'error '+e}}")
    await pg.click('#planCard [data-action=whatif], #view .rc-acciones [data-action=whatif]'); await pg.wait_for_timeout(300); await pg.fill('#wAmt', str(monto)); await pg.wait_for_timeout(250)
    r['ysi'] = await pg.evaluate("()=>document.querySelector('#wRes').innerText.replace(/\\s+/g,' ').trim()")
    # v8 (spec 6v8.1 fila 33, «Deslizar y ver»): la respuesta va en cajitas, «Va a {name}.» (wi_goes); antes «Esa plata va a {name}.»
    m = re.search(r'(?:Esa plata va a|That money goes to|(?:^|\. )Va a|(?:^|\. )It goes to) (.+?)\.', r['ysi']); r['ysi_va'] = m.group(1) if m else None
    await pg.evaluate("()=>closeSheet(true)")
    await pg.evaluate(JS_PASO, 5); await pg.wait_for_timeout(300)
    r['paso5'] = await pg.evaluate("()=>{const e=document.querySelector('.wz-starts .wz-v');return e?e.textContent.replace(/\\s+/g,' ').trim():null}")
    r['errs'] = errs; await ctx.close(); return r

# Puesta al día (12 nov) · spec 6n (v7.65), T3 y T5: ¿Y si…? va con una línea y cajitas. La línea `wi_goes` es «Va a {name}.» / «It goes to {name}.»
# (antes «Esa plata va a {name}.» / «That money goes to {name}.»); los meses van en la cajita «Terminás antes» → «1 mes» / «{n} meses» («You finish
# sooner»), y los intereses en «Menos intereses» → ₡X («Less interest») o, si suben (8e.8), «Más intereses» → ₡X sin signo («More interest»), que aquí
# se lee como ahorro negativo (el signo se conserva, como antes). Lo que se mide no cambia: la misma deuda, los mismos meses y el mismo ahorro del modelo.
# Igual que el arreglo de pruebas/rev761/sueltos.py (51374e09).
def numero_ysi(txt):
    """Las cajitas «Terminás antes» → N mes(es) (o «Terminás después», negativo) y «Menos intereses» → ₡X (o «Más intereses», negativo; o en inglés), como números."""
    m = re.search(r'(Terminás antes|You finish sooner|Terminás después|You finish later) (\d+) (?:mes|meses|month|months)\b', txt)
    antes = (-int(m.group(2)) if m.group(1) in ('Terminás después', 'You finish later') else int(m.group(2))) if m else 0   # wi_later (Revisión, cierre de la tanda 4): después = meses antes negativos
    i = re.search(r'(Menos intereses|Less interest|Más intereses|More interest) ₡(-?[\d,]+)', txt)
    if not i: return antes, None
    x = int(i.group(2).replace(',', '')); return antes, (-x if i.group(1) in ('Más intereses', 'More interest') else x)

def pagar(debts, pays, rows):
    """«Ya pagué» con lo que pide «Cuánto va a cada deuda» (las filas sin pagar), anotado como la hoja (F._anotar)."""
    hoy = a_modelo(debts); ps = pagos_modelo(pays); n = len(ps)
    for x in rows:
        if x['gone'] or x['paid'] or x['amount'] <= 0: continue
        F._anotar(next(d for d in hoy if d['id'] == x['id']), ps, x['amount'], False, HOY)
    ds = [dict(o, balance=float(m['balance'])) for o, m in zip(debts, hoy)]
    return ds, pays + [pago('y%d' % k, p['debt'], p['date'], p['total'], p['interest'], p['ins'], p['extra']) for k, p in enumerate(ps[n:])]

# ------------------------------------------------------------------ casos
RES = []
def anota(caso, fallas, **kw):
    out = dict(caso=caso, ok=not fallas, fallas=fallas, **kw); RES.append(out); print(json.dumps(out, ensure_ascii=False, default=str), flush=True)

async def caso_h1(b, nombre, debts, pays, bud, met, esperado, control=False, e9506e3=None, distinta_de=('antes',)):
    """F3 y F4 con la regla 8e.1 B. esperado: la fecha que dice el modelo (escrita a mano en el caso y comprobada aquí).
    distinta_de: las reglas cuya fecha (en el modelo) tiene que ser otra, para que el caso pueda fallar ('antes', 'A')."""
    f = []
    oct_m = esperado_fecha(debts, pays, bud, met, HOY); vieja = esperado_fecha(debts, pays, bud, met, HOY, h1=False)
    regla_a = esperado_fecha(debts, pays, bud, met, HOY, h1='A')
    sin_q = not any(p['debt'] not in {d['id'] for d in debts} for p in pays)
    rev = fecha_revisor(debts, pays, bud, met) if sin_q else None
    if oct_m != esperado: f.append(f'[modelo] el modelo da {oct_m} y el caso espera {esperado}')
    if control and vieja != oct_m: f.append(f'[modelo] es un control y 8e.1 cambia la fecha ({vieja} -> {oct_m})')
    if not control and 'antes' in distinta_de and vieja == oct_m: f.append(f'[modelo] el caso no puede fallar: la regla de antes da la misma fecha {vieja}')
    if not control and 'A' in distinta_de and regla_a == oct_m: f.append(f'[modelo] el caso no distingue A de B: la regla A da la misma fecha {regla_a}')
    r1 = await leer_fecha(b, estado(debts, pays, bud, met), HOY)
    ds2, ps2 = pagar(debts, pays, r1['rows'])
    r2 = await leer_fecha(b, estado(ds2, ps2, bud, met), HOY)
    r3 = await leer_fecha(b, estado(ds2, ps2, bud, met), NOV)
    nov_m = esperado_fecha(ds2, [p for p in ps2 if not p['date'].startswith(YM)], bud, met, NOV)
    if nov_m != oct_m: f.append(f'[modelo] F4 no se cumple en el modelo: oct {oct_m}, nov {nov_m} (no es un caso de 8e.1)')
    fechas = [r1['fecha'], r2['fecha'], r3['fecha']]
    if r1['fecha'] != oct_m: f.append(f'H1: Tu plan el 14 oct dice {r1["fecha"]} (unos {r1["N"]} meses) y el modelo con 8e.1 B {oct_m}' + (' (igual que la regla de antes)' if r1['fecha'] == vieja != oct_m else '') + (' (igual que la regla A)' if r1['fecha'] == regla_a != oct_m else ''))
    if r2['fecha'] != r1['fecha']: f.append(f'F3: al pagar lo que pide «Cuánto va» la fecha pasa de {r1["fecha"]} a {r2["fecha"]}')
    if r3['fecha'] != r2['fecha']: f.append(f'F4: el 3 nov la fecha pasa de {r2["fecha"]} a {r3["fecha"]}')
    if e9506e3 and r1['fecha'] != e9506e3: f.append(f'control: la fecha cambió respecto de e9506e3 ({e9506e3} -> {r1["fecha"]})')
    errs = r1['errs'] + r2['errs'] + r3['errs']
    if errs: f.append(f'errores de la página: {errs}')
    # «Cuánto va a cada deuda» no cambia con 8e.1: cada fila sin pagar pide lo que falta de su parte del modelo
    # (F5 A con 8d.1: máx(0, parte − lo pagado este mes en pagos normales), ±₡1)
    pt, _ = F.partes_del_mes(F.base_del_mes(a_modelo(debts), pagos_modelo(pays), HOY), bud, met, F.pagado_a_quitadas(a_modelo(debts), pagos_modelo(pays), HOY))
    for x in r1['rows']:
        if x['gone'] or pt is None or x['paid']: continue
        ya = sum(p['total'] for p in pays if p['debt'] == x['id'] and not p.get('extra') and p['date'].startswith(YM))
        falta = max(0.0, float(pt.get(x['id'], 0)) - round(ya))
        if abs(x['amount'] - falta) > 1: f.append(f'«Cuánto va»: {x["id"]} pide {x["amount"]} y el modelo {falta:.0f}')
    anota(nombre, f, regla='8e.1', modelo=dict(oct=oct_m, regla_A=regla_a, regla_de_antes=vieja, revisor_regla_A=rev, nov=nov_m), app=dict(fechas=fechas, N=[r1['N'], r2['N'], r3['N']], funcion=[r1['f'], r2['f'], r3['f']]),
          cuanto_va=[(x['id'], x['amount'], 'pagada' if x['paid'] else '') for x in r1['rows']])

async def caso_n2_f3(b, nombre, sin_pago, con_pago, bud, met, esperado):
    """8e.1 B corregida (N2 y F3): la fecha con un pago anotado tiene que ser la misma que sin él, y la del modelo.
    Con N2 no se mira F4 después de pagar las filas: el spec lo deja como excepción (la hoja no suma el interés que no cubre)."""
    f = []
    m0 = esperado_fecha(sin_pago[0], sin_pago[1], bud, met, HOY); m1 = esperado_fecha(con_pago[0], con_pago[1], bud, met, HOY)
    if (m0, m1) != (esperado, esperado): f.append(f'[modelo] el modelo da {m0} sin el pago y {m1} con él; el caso espera {esperado}')
    r0 = await leer_fecha(b, estado(sin_pago[0], sin_pago[1], bud, met), HOY); r1 = await leer_fecha(b, estado(con_pago[0], con_pago[1], bud, met), HOY)
    if r0['fecha'] != esperado: f.append(f'sin pagos Tu plan dice {r0["fecha"]} (unos {r0["N"]} meses) y el modelo {esperado}')
    if r1['fecha'] != r0['fecha']: f.append(f'F3 (N2): anotar el pago mueve «Terminás» de {r0["fecha"]} a {r1["fecha"]} (unos {r0["N"]} -> {r1["N"]} meses)')
    elif r1['fecha'] != esperado: f.append(f'con el pago Tu plan dice {r1["fecha"]} y el modelo {esperado}')
    if r0['errs'] + r1['errs']: f.append(f'errores de la página: {r0["errs"] + r1["errs"]}')
    anota(nombre, f, regla='8e.1 B (N2, F3)', modelo=dict(sin_pago=m0, con_pago=m1), app=dict(sin_pago=[r0['fecha'], r0['N']], con_pago=[r1['fecha'], r1['N']]))

LEE_HOJA = """()=>{const v=id=>{const e=document.getElementById(id);return e?e.value:null};return {total:v('pTotal'),int:v('pInt'),ins:v('pIns'),date:v('pDate')}}"""
async def pagar_con_hoja(b, st, cuando, debt_id, monto=None):
    """Abre la hoja de «Ya pagué» de verdad con lo que pide «Cuánto va» (o `monto`), lee los campos como vienen y confirma
    sin tocarlos. Devuelve (campos, estado guardado, fila de «Cuánto va» antes de pagar, errores)."""
    ctx, pg, errs = await abrir(b, st, cuando)
    rows = (await pg.evaluate(LEE_PLAN))['rows']; fila = next((x for x in rows if x['id'] == debt_id), None)
    m = monto if monto is not None else (fila['amount'] if fila else 0)
    await pg.evaluate("([i,m])=>shPay(i,m)", [debt_id, m]); await pg.wait_for_timeout(300)
    campos = await pg.evaluate(LEE_HOJA)
    boton = await pg.query_selector('[data-action=pay-confirm]')
    if boton and await boton.is_visible(): await boton.click()
    else: await pg.evaluate("i=>payConfirm(i)", debt_id)
    await pg.wait_for_timeout(300)
    guardado = json.loads(await pg.evaluate("k=>localStorage.getItem(k)", KEY)); await ctx.close()
    return campos, guardado, fila, errs

def num(x):
    return float(str(x).replace(',', '')) if x not in (None, '') else 0.0

async def caso_poliza_mitades(b, nombre, debts, bud, met, esperado):
    """8e.4: préstamo con póliza; «Ya pagué» con la mitad de la fila el 5 oct y lo que falta el 20 oct, con la hoja real."""
    f = []
    L = debts[0]; mitad = None
    r0 = await leer_fecha(b, estado(debts, [], bud, met), '2026-10-05')
    fila0 = next(x for x in r0['rows'] if x['id'] == L['id']); mitad = fila0['amount'] // 2
    c1, st1, _, e1 = await pagar_con_hoja(b, estado(debts, [], bud, met), '2026-10-05', L['id'], mitad)
    c2, st2, fila2, e2 = await pagar_con_hoja(b, st1, '2026-10-20', L['id'])
    p_hoja = [p for p in st2['payments'] if p['debt'] == L['id']]
    # el modelo: la misma hoja (8e.4) con los intereses que la hoja anotó (la hoja redondea el interés al colón)
    ins_esp = [L['ins'], 0]
    if num(c1['ins']) != ins_esp[0]: f.append(f'8e.4: la primera mitad trae póliza {c1["ins"]} y debería traer {ins_esp[0]}')
    if num(c2['ins']) != ins_esp[1]: f.append(f'8e.4: la segunda mitad trae póliza {c2["ins"]} y debería traer {ins_esp[1]} (la póliza ya se anotó el 5 oct)')
    if fila2 is None or abs(fila2['amount'] - (fila0['amount'] - mitad)) > 1: f.append(f'«Cuánto va» el 20 oct pide {fila2 and fila2["amount"]} y debería pedir {fila0["amount"] - mitad}')
    int_total = sum(p['interest'] for p in p_hoja); ins_total = sum(p['ins'] for p in p_hoja)
    int_mes = float(F.interes_mes(L['balance'], L['apr']))
    if abs(int_total - int_mes) > 1: f.append(f'la hoja anotó ₡{int_total} de interés en el mes y el interés del mes es ₡{int_mes}')
    if abs(ins_total - L['ins']) > .005: f.append(f'la hoja anotó ₡{ins_total} de póliza en el mes y la póliza es ₡{L["ins"]}')
    saldo = next(d for d in st2['debts'] if d['id'] == L['id'])['balance']
    saldo_esp = L['balance'] + int_mes - (fila0['amount'] - L['ins'])
    if abs(saldo - saldo_esp) > 1: f.append(f'el saldo queda en ₡{saldo:,.2f} y con la cuota pagada debería quedar en ₡{saldo_esp:,.2f}')
    r1 = await leer_fecha(b, st2, '2026-10-20'); r2 = await leer_fecha(b, st2, NOV)
    oct_m = esperado_fecha(st2['debts'], st2['payments'], bud, met, '2026-10-20')
    if oct_m != esperado: f.append(f'[modelo] el modelo da {oct_m} y el caso espera {esperado}')
    if r0['fecha'] != esperado: f.append(f'antes de pagar Tu plan dice {r0["fecha"]} y el modelo {esperado}')
    if r1['fecha'] != r0['fecha']: f.append(f'F3: después de las dos mitades la fecha pasa de {r0["fecha"]} a {r1["fecha"]}')
    if r2['fecha'] != r1['fecha']: f.append(f'F4: el 3 nov la fecha pasa de {r1["fecha"]} a {r2["fecha"]}')
    errs = e1 + e2 + r0['errs'] + r1['errs'] + r2['errs']
    if errs: f.append(f'errores de la página: {errs}')
    anota(nombre, f, regla='8e.4', hoja=[c1, c2], pagos=[(p['date'], p['total'], p['interest'], p['ins']) for p in p_hoja], saldo=saldo, saldo_modelo=saldo_esp,
          fechas=[r0['fecha'], r1['fecha'], r2['fecha']], modelo=oct_m)

# caso 34 del revisor (quitadas_azar.py, semilla 2): bola de nieve, ₡241,000 al mes
V34 = deuda('d0', 'Tarjeta Roja', 'card', 535000, 54000, 24); A34 = deuda('d1', 'Banco Azul', 'loan', 400000, 12000, 18); M34 = deuda('d2', 'Moto Verde', 'card', 403980, 25000, 24)
PM34 = pago('p2', 'd2', '2026-10-05', 105000, 9980)          # Moto Verde pagada de más (su parte era ₡25,000); base F1 499,000
Q34 = [pago('g00', 'q0', '2026-10-04', 5000, name='Quitada 1'), pago('g01', 'q0', '2026-10-08', 250000, name='Quitada 1')]

async def caso_h2(b, nombre, debts, pays, bud, met, monto, lang='es', esperado=None, e9506e3=None):
    """¿Y si…? sin «₡-». Con esperado=(deuda, meses antes, ahorro): el texto tiene que decir eso (ahorro ±₡1)."""
    f = []
    r = await leer_nombres(b, estado(debts, pays, bud, met, lang), monto)
    antes, ahorro = numero_ysi(r['ysi'])
    if '₡-' in r['ysi'] or (ahorro is not None and ahorro < 0): f.append(f'H2: ¿Y si…? dice un ahorro negativo: «{r["ysi"]}»')
    mod = None
    if esperado:
        quien, m_antes, m_ahorro = esperado
        mod = ysi_modelo(debts, pays, bud, met, monto, next(d['id'] for d in debts if d['name'] == quien))
        if (mod['meses_antes'], mod['ahorro']) != (m_antes, m_ahorro): f.append(f'[modelo] el modelo da {mod} y el caso espera {(m_antes, m_ahorro)}')
        if r['ysi_va'] != quien: f.append(f'¿Y si…? «Va a {r["ysi_va"]}» y el modelo {quien}')
        if antes != mod['meses_antes']: f.append(f'H2: ¿Y si…? dice {antes} meses antes y el modelo (planes desde la base, 8e.1) {mod["meses_antes"]}')
        if ahorro is None or abs(ahorro - mod['ahorro']) > 1: f.append(f'H2: ¿Y si…? dice ₡{ahorro} menos de intereses y el modelo (planes desde la base, 8e.1) ₡{mod["ahorro"]}')
    if e9506e3 and r['ysi'] not in (e9506e3 if isinstance(e9506e3, tuple) else (e9506e3,)): f.append(f'control: ¿Y si…? cambió respecto de e9506e3: «{e9506e3}» -> «{r["ysi"]}»')
    if r['errs']: f.append(f'errores de la página: {r["errs"]}')
    anota(nombre, f, regla='8e.2', ysi=r['ysi'], leido=dict(meses_antes=antes, ahorro=ahorro), modelo=mod)

async def caso_h3(b, nombre, debts, pays, bud, met, monto, disparo=True):
    """8e.3: con pago mayor que los mínimos y las quitadas dejando el mes 1 en ₡0 de más, las cuatro nombran la de F6."""
    f = []
    md = a_modelo(debts); mins = sum(F.techo(min(d['min'], d['balance'] + F.interes_mes(d['balance'], d['apr']) + d['ins'])) for d in md if d['balance'] > 0)
    g = F.pagado_a_quitadas(md, pagos_modelo(pays), HOY); pago1 = max(min(D(bud), mins), D(bud) - g) if g > 0 else D(bud)
    dispara = D(bud) > mins and pago1 <= mins
    if dispara != disparo: f.append(f'[modelo] la regla 8e.3 {"se dispara" if dispara else "no se dispara"} (pago {bud}, mínimos {mins}, quitadas {g}, mes 1 {pago1}) y el caso dice lo contrario')
    f6 = nombre_f6(debts, pays, bud, met)
    r = await leer_nombres(b, estado(debts, pays, bud, met), monto)
    vistos = {'Tu plan «Lo de más va a»': r['tuplan'], '«Me cayó plata extra» marca': r['sug'], '¿Y si…? «Va a»': r['ysi_va'], 'paso 5 «Empezás por»': r['paso5']}
    for k, v in vistos.items():
        if v != f6: f.append(f'H3: {k} {v} y la de F6 (modelo) es {f6}')
    if r['errs']: f.append(f'errores de la página: {r["errs"]}')
    anota(nombre, f, regla='8e.3', dispara=dispara, f6_modelo=f6, app=vistos)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get('CHROME') or None)
        def corre(k): return not SOLO or k in SOLO
        if corre('lee-ysi'):   # Revisión, cierre de la tanda 4: numero_ysi lee también «Terminás después» (wi_later) y «Más intereses», con los textos de la app
            f = []; html = open(APP, encoding='utf-8').read()
            for x in ('Terminás antes', 'Terminás después', 'You finish sooner', 'You finish later', 'Menos intereses', 'Más intereses', 'Less interest', 'More interest'):
                if '"' + x + '"' not in html and "'" + x + "'" not in html: f.append(f'la app ya no tiene el texto «{x}»: numero_ysi no lo leería')
            for txt, esp in (('Va a A. Terminás antes 2 meses Menos intereses ₡1,200', (2, 1200)), ('Va a A. Terminás después 3 meses Más intereses ₡500', (-3, -500)),
                             ('It goes to A. You finish later 1 month More interest ₡40', (-1, -40)), ('It goes to A. You finish sooner 4 months Less interest ₡9', (4, 9)),
                             ('Va a A. Menos intereses ₡10 El mes en que terminás todo no cambia.', (0, 10))):
                if numero_ysi(txt) != esp: f.append(f'numero_ysi(«{txt}») da {numero_ysi(txt)} y tiene que dar {esp}')
            anota('lee-ysi · numero_ysi con «Terminás después» y «Más intereses»', f)
        # ---------------- H1 (8e.1)
        if corre('h1-12'):   # el ejemplo de la revisión (spec 8e.1): ₡317,000 al 30 %, «Ya pagué» ₡26,000 el 5 (interés ₡7,925) y ₡70,000 extra el 8
            V = deuda('d0', 'Tarjeta Roja', 'card', 228925, 16000, 30)
            await caso_h1(b, 'h1-12 · caso 12: una tarjeta, pago normal y ₡70,000 de plata extra', [V], [pago('p1', 'd0', '2026-10-05', 26000, 7925), pago('p2', 'd0', '2026-10-08', 70000, extra=True)], 26000, 'snowball', '2027-09')
        if corre('h1-a'):    # dos deudas, bola de nieve: los pagos del mes enteros el 5 y ₡120,000 de plata extra a la Tarjeta el 9
            ds, ps = armar([deuda('t', 'Tarjeta', 'card', 400000, 20000, 36), deuda('p', 'Préstamo', 'loan', 800000, 35000, 24)], 70000, 'snowball',
                           [('t', 'parte', False, '2026-10-05'), ('p', 'parte', False, '2026-10-05'), ('t', 120000, True, '2026-10-09')])
            await caso_h1(b, 'h1-a · dos deudas, pagos del mes y ₡120,000 de plata extra a la Tarjeta', ds, ps, 70000, 'snowball', '2028-05')
        if corre('h1-b'):    # F5 A: una tarjeta de ₡500,000 al 30 %, pago al mes ₡40,000; «Ya pagué» ₡160,000 (su parte era ₡40,000)
            ds, ps = armar([deuda('c', 'Tarjeta Azul', 'card', 500000, 25000, 30)], 40000, 'snowball', [('c', 160000, False, '2026-10-05')])
            await caso_h1(b, 'h1-b · una tarjeta pagada de más con «Ya pagué» (₡160,000, su parte ₡40,000)', ds, ps, 40000, 'snowball', '2027-09')
        if corre('h1-c'):    # préstamo con póliza: ₡1,500,000 al 24 %, póliza ₡3,000, cuota ₡50,000 (cubre interés ₡30,000 + póliza); ₡360,000 extra
            ds, ps = armar([deuda('l', 'Préstamo Carro', 'loan', 1500000, 50000, 24, ins=3000)], 60000, 'snowball', [('l', 'parte', False, '2026-10-04'), ('l', 360000, True, '2026-10-10')])
            await caso_h1(b, 'h1-c · préstamo con póliza, cuota del mes y ₡360,000 de plata extra', ds, ps, 60000, 'snowball', '2028-12')
        if corre('h1-d'):    # avalancha, dos deudas: la de 36 % pagada de más (₡235,000; su parte ₡50,000), la otra justo
            ds, ps = armar([deuda('a', 'Tarjeta Roja', 'card', 300000, 15000, 36), deuda('b', 'Préstamo Casa', 'loan', 600000, 30000, 24)], 80000, 'avalanche',
                           [('a', 235000, False, '2026-10-05'), ('b', 'parte', False, '2026-10-05')])
            await caso_h1(b, 'h1-d · avalancha, una deuda pagada de más y la otra justo', ds, ps, 80000, 'avalanche', '2027-08')
        # ---------------- H1 con una deuda quitada y una deuda pagada de más (8e.1 B; la regla A rompe F4 en el modelo)
        if corre('h1-q1'):   # bola de nieve, ₡153,000; ₡5,000 a una deuda quitada el 9; dos pagos a medias y Moto Verde pagada de más (₡32,000, su parte ₡27,000)
            ds, ps = armar([deuda('d0', 'Tarjeta Roja', 'card', 537000, 27000, 18), deuda('d1', 'Banco Azul', 'card', 740000, 59000, 36.48), deuda('d2', 'Moto Verde', 'loan', 539000, 27000, 24)], 153000, 'snowball',
                           [('d0', 31000, False, '2026-10-05'), ('d1', 29500, False, '2026-10-05'), ('d2', 32000, False, '2026-10-05')])
            ps = [pago('g1', 'q0', '2026-10-09', 5000, name='Préstamo Chico')] + ps
            await caso_h1(b, 'h1-q1 · quitada (₡5,000) + Moto Verde pagada de más + dos a medias', ds, ps, 153000, 'snowball', '2027-12', distinta_de=('antes', 'A'))
        if corre('h1-q2'):   # bola de nieve, ₡101,000; ₡25,000 a una quitada (el 2 y el 11); Moto Verde pagada de más (₡30,000, su parte ₡10,000) y ₡100,000 de plata extra a Tarjeta Roja
            ds, ps = armar([deuda('d0', 'Tarjeta Roja', 'card', 449000, 36000, 18), deuda('d1', 'Banco Azul', 'loan', 486000, 15000, 18), deuda('d2', 'Moto Verde', 'card', 323000, 10000, 36)], 101000, 'snowball',
                           [('d0', 36000, False, '2026-10-05'), ('d1', 15000, False, '2026-10-05'), ('d2', 30000, False, '2026-10-05'), ('d0', 100000, True, '2026-10-08')])
            ps = [pago('g1', 'q0', '2026-10-02', 5000, name='Préstamo Chico'), pago('g2', 'q0', '2026-10-11', 20000, name='Préstamo Chico')] + ps
            await caso_h1(b, 'h1-q2 · quitada (₡25,000) + Moto Verde pagada de más + plata extra', ds, ps, 101000, 'snowball', '2027-11', distinta_de=('antes', 'A'))
        if corre('h1-q72'):  # quitadas_azar.py semilla 2, caso 72: Tarjeta Roja pagada entera (₡571,650) y ₡150,000 a una quitada
            await caso_h1(b, 'h1-q72 · quitadas_azar caso 72 (la app con la regla A rompía F4)', [deuda('d0', 'Tarjeta Roja', 'loan', 0.0, 17000, 36), deuda('d1', 'Banco Azul', 'card', 152000.0, 7000, 0)],
                          [pago('g00', 'q0', '2026-10-10', 150000, name='Quitada 1'), pago('p1', 'd0', '2026-10-05', 571650, 16650.0), pago('p2', 'd1', '2026-10-05', 72000, 0.0)], 84000, 'snowball', '2026-12', distinta_de=())
        if corre('h1-q80'):  # quitadas_azar.py semilla 2, caso 80: Banco Azul (póliza ₡1,500) pagada entera (₡303,420) y ₡150,000 a una quitada
            await caso_h1(b, 'h1-q80 · quitadas_azar caso 80 (la app con la regla A rompía F4)', [deuda('d0', 'Tarjeta Roja', 'loan', 332000, 17000, 36, ins=1500), deuda('d1', 'Banco Azul', 'loan', 0.0, 30000, 24, ins=1500),
                          deuda('d2', 'Moto Verde', 'card', 320000, 32000, 36.48)], [pago('g00', 'q0', '2026-10-07', 150000, name='Quitada 1'), pago('p1', 'd1', '2026-10-05', 303420, 5920.0, 1500)], 139000, 'snowball', '2027-03', distinta_de=())
        # ---------------- N2 y F3 (8e.1 B corregida) y 8e.4
        if corre('n2-f3'):   # el ejemplo de la revisión del código: Tarjeta A al 45 % (el mínimo no cubre el interés), cuotas, Tarjeta B; ₡326,000, bola de nieve
            TA = deuda('a', 'Tarjeta A', 'card', 2500000, 75000, 45); TB = deuda('b', 'Tarjeta B', 'card', 2500000, 75000, 30)
            CU = deuda('c', 'Compra a cuotas', 'cuotas', 10000, 1000, 0)
            await caso_n2_f3(b, 'n2-f3 · Tarjeta A con N2: anotar solo la cuota de ₡1,000 no mueve «Terminás»', ([TA, CU, TB], []),
                             ([TA, dict(CU, balance=9000.0), TB], [pago('p1', 'c', '2026-10-05', 1000)]), 326000, 'snowball', '2028-08')
        if corre('poliza-2'):   # préstamo ₡1,200,000 al 24 % (interés ₡24,000), póliza ₡3,000, cuota ₡45,000; pagado en dos mitades
            await caso_poliza_mitades(b, 'poliza-2 · préstamo con póliza pagado en dos mitades con la hoja (8e.4)', [deuda('l', 'Préstamo Moto', 'loan', 1200000, 45000, 24, ins=3000)], 45000, 'snowball', '2030-04')
        # ---------------- controles de H1: sin pagos normales este mes 8e.1 no cambia nada (fecha de e9506e3 anotada a mano)
        if corre('c1-sin-pagos'):
            await caso_h1(b, 'c1 · control: dos deudas sin pagos este mes', [deuda('t', 'Tarjeta', 'card', 400000, 20000, 36), deuda('p', 'Préstamo', 'loan', 800000, 35000, 24)], [], 70000, 'snowball',
                          '2028-07', control=True, e9506e3='2028-07')
        if corre('c2-solo-extra'):
            await caso_h1(b, 'c2 · control: solo plata extra (₡70,000), sin pago normal', [deuda('d0', 'Tarjeta Roja', 'card', 247000, 16000, 30)], [pago('p2', 'd0', '2026-10-08', 70000, extra=True)], 26000, 'snowball',
                          '2027-08', control=True, e9506e3='2027-08')
        # ---------------- H2 (8e.2)
        if corre('h2-34'):   # con la quitada: va a Moto Verde (la de F6, 8e.3); el mes no cambia; ahorro del modelo ₡1,810
            await caso_h2(b, 'h2-34 · caso 34 con la quitada, ¿Y si…? ₡15,000', [V34, A34, M34], Q34 + [PM34], 241000, 'snowball', 15000, esperado=('Moto Verde', 0, 1810))
        if corre('h2-34s'):  # sin la quitada (fuera de 8e.3): va a Banco Azul, 1 mes antes, ahorro del modelo ₡1,692
            await caso_h2(b, 'h2-34s · caso 34 sin la quitada, ¿Y si…? ₡15,000', [V34, A34, M34], [PM34], 241000, 'snowball', 15000, esperado=('Banco Azul', 1, 1692))
        if corre('h2-594'):  # nombres.py, N=1000, SEMILLA=20261015, caso 594 (inglés): e9506e3 decía «₡-28,518»
            d594 = [deuda('d0', 'Tarjeta Roja', 'card', 17674.0, 5000.45, 30), deuda('d1', 'Banco Azul', 'card', 410000, 12000, 0), deuda('d2', 'Moto Verde', 'card', 409440.0, 21000, 24),
                    deuda('d3', 'Casa Gris', 'cuotas', 60000, 10000, 0)]
            p594 = [pago('p0', 'd0', '2026-10-05', 10001, 675.0), pago('p1', 'd1', '2026-09-20', 12000), pago('p2', 'd2', '2026-10-05', 21000, 8440.0), pago('p3', 'd3', '2026-10-08', 30000, extra=True)]
            await caso_h2(b, 'h2-594 · nombres.py caso 594 (inglés), ¿Y si…? ₡60,000', d594, p594, 53001, 'snowball', 60000, lang='en')
        if corre('c3-34-sin-pagos'):   # control: sin pagos este mes nada cambia (texto de e9506e3, salida del revisor)
            # Puesta al día (12 nov) · spec 6n, T5, fila «Pago extra que no termina ninguna deuda»: línea «Va a {name}.», cajita «Menos intereses» → {di} y,
            # con {dm} = 0, abajo «El mes en que terminás todo no cambia.». e9506e3 decía lo mismo en una frase: «Esa plata va a Moto Verde. Pagás ₡1,727
            # menos de intereses. El mes en que terminás todo no cambia.». La deuda, el número y la frase del mes son los de e9506e3.
            await caso_h2(b, 'c3 · control: caso 34 sin pagos este mes', [V34, A34, M34], [], 241000, 'snowball', 15000, esperado=('Moto Verde', 0, 1727),
                          e9506e3=('Esa plata va a Moto Verde. Pagás ₡1,727 menos de intereses. El mes en que terminás todo no cambia.',
                                   'Va a Moto Verde. Menos intereses ₡1,727 El mes en que terminás todo no cambia.'))   # v8 (fila 33): las mismas cifras en cajitas
        # ---------------- H3 (8e.3)
        if corre('h3-34'):
            await caso_h3(b, 'h3-34 · caso 34 con la quitada: las cuatro nombran la de F6', [V34, A34, M34], Q34 + [PM34], 241000, 'snowball', 15000)
        if corre('c4-34s'):  # control: sin la quitada 8e.3 no se dispara; las cuatro ya nombran la de F6
            await caso_h3(b, 'c4 · control: caso 34 sin la quitada (8e.3 no se dispara)', [V34, A34, M34], [PM34], 241000, 'snowball', 15000, disparo=False)
        await b.close()
    malos = [r['caso'] for r in RES if not r['ok']]
    print('RESUMEN', json.dumps(dict(casos=len(RES), fallan=len(malos), cuales=malos), ensure_ascii=False))
    assert RES, 'no corrió ningún caso'
    if malos: sys.exit(1)

asyncio.run(main())
