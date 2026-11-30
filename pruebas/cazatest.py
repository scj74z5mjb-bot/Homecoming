# cazatest.py · «Faltan de anotar» y Armá tu plan contra un modelo independiente, con escenarios al azar (usa assert).
# Lo escribió el agente que cazó regresiones en los arreglos de v7.55 (revq/trabajo-caza/caza.py), no el que construyó: el modelo (cazamodelo.py)
# sale del spec (6l K, N, O, P, Q y sus arreglos) y el motor de mathcheck.py, no del código de la app. Responde al hallazgo 3 del revisor de los
# arreglos de v7.55 («cobertura recortada»: Armá tu plan con «Faltan de anotar» solo lo cubrían casos que comparan la app consigo misma).
# Cada escenario: bienvenida (colones o dólares), deudas desde Deudas (tarjeta, préstamo, compra a cuotas), «Ya pagué», «Me cayó plata extra»,
# corregir saldos (error de dedo, 23), quitar deudas, quitar o renombrar «Faltan de anotar», «Deshacer» y Armá tu plan (pasos 1 a 5: deudas nuevas y
# cambios, lo de más, «Usar», el camino, cambios en el mismo paso 5) y recargar. Después de cada paso compara S y la pantalla con el modelo:
# «Faltan de anotar» (saldo y pago), cada deuda, el total, el aviso del 23, el paso 2 (pagos, «Nada por ahora», la pista, «Usar»), el paso 4, el paso 5
# (total, cada fila del mes, «Este mes pagás», la fecha) y que se guarde lo que dijo el paso 5.
# Los escenarios se arman con las funciones de la app y clics por JS (los mismos data-action que tocan los botones), no con clics de mouse.
# Uso: CHROME=... python cazatest.py [N] [semilla] [hilos]   sin N corre tres tandas: 40 normales (semilla 1000), 20 con pagos chicos que obligan
#      a «Usar» (NEEDY, semilla 3000) y 20 que terminan con «Revisar mi plan» sin tocar nada (REVISAR_IGUAL, semilla 4000).
#      APPDIR=carpeta (o APP) para otra copia de la app; CAZA_OUT=archivo.json guarda el guion y las diferencias de cada escenario.
#      Al final corre siempre un guion fijo de K-2 a con «Me cayó plata extra» a «Faltan de anotar» (scenario_k2a_extra): la plata extra no entra en el tope.
# Con 475c08b (v7.55 antes de los arreglos) falla: el paso 5 no cuenta «Faltan de anotar» y lo guardado no es lo que dijo.
import asyncio, json, os, random, sys, datetime, functools, threading, re, traceback, socket, tempfile
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright
import cazamodelo as Mo
C_SELF = sys.modules[__name__]
from cazamodelo import Modelo, cents, eng, due_min, sim, plan_ok, need, mes_pagos, fin_plan

AQUI = os.path.dirname(os.path.abspath(__file__))
APPDIR = os.environ.get('APPDIR') or os.environ.get('APP') or os.path.join(AQUI, '..', 'app')
CHROME = os.environ.get('CHROME') or ('/opt/pw-browsers/chromium-1194/chrome-linux/chrome' if os.path.exists('/opt/pw-browsers/chromium-1194/chrome-linux/chrome') else None)
HOY = datetime.date.today()
YM = HOY.isoformat()[:7]


def servir(carpeta):
    class H(SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    for _ in range(50):
        port = random.randint(20000, 60000)
        try:
            srv = ThreadingHTTPServer(('127.0.0.1', port), functools.partial(H, directory=carpeta))
            break
        except OSError:
            continue
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


HELP = r"""
(()=>{
window.__toasts=[];const _t=toast;toast=function(m){window.__toasts.push(m);return _t(m);};
window.H={
 click(a,data){const b=document.createElement('button');b.dataset.action=a;for(const k in (data||{}))b.dataset[k]=data[k];b.style.display='none';document.body.appendChild(b);b.click();b.remove();},
 q(sel){const e=document.querySelector(sel);if(!e)throw new Error('no '+sel);e.click();},
 set(id,v){const e=document.getElementById(id);if(!e)throw new Error('no #'+id);
  /* un monto se escribe como lo hace una persona: con el campo tocado y todo lo de antes seleccionado. Antes se ponía el valor sin más: si el foco
     que la app pone a los 250 ms ya había llegado (máquina cargada), la app leía el cambio como teclear sobre el «0» y «55000» quedaba «5,500» */
  if(e.hasAttribute('data-amt')){e.focus();try{e.setSelectionRange(0,e.value.length);}catch(x){}e.dispatchEvent(new InputEvent('beforeinput',{bubbles:true,cancelable:true,inputType:'insertText',data:String(v)}));}
  e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}));},
 st(){return JSON.parse(JSON.stringify(S));},
};})()
"""


def fmt(cur, x):
    return f"{cur}{int(Mo.round_half_up(x)):,}" if x >= 0 else f"{cur}-{int(Mo.round_half_up(-x)):,}"


def nums(s):
    return [int(x.replace(',', '')) for x in re.findall(r'[₡$]\s?(-?[\d,]+)', s or '')]


class Esc:
    def __init__(self, seed):
        self.r = random.Random(seed)
        self.seed = seed
        self.log = []      # guion
        self.diffs = []
        self.n_checks = 0
        self.n_wiz = 0
        self.flags = set()

    def L(self, x):
        self.log.append(x)

    def D(self, kind, **k):
        self.diffs.append(dict(kind=kind, paso=len(self.log), **k))


async def wait(pg, ms):
    await pg.wait_for_timeout(ms)


async def yes(pg):
    for _ in range(20):
        if await pg.evaluate("document.getElementById('confirm').classList.contains('open')"):
            await pg.evaluate("document.getElementById('confirmYes').click()")
            await wait(pg, 60)
            return True
        await wait(pg, 30)
    return False


async def close_sheets(pg):
    await pg.evaluate("closeSheet(true)")


async def state(pg):
    return await pg.evaluate("H.st()")


async def toasts(pg):
    t = await pg.evaluate("window.__toasts.splice(0)")
    return t


def app_faltan(S):
    o = [d for d in S['debts'] if d.get('onb') is True or (d.get('onb') is None and d['name'] in ('Todas mis deudas', 'Faltan de anotar', 'Lo que falta anotar'))]
    return o


def compare(e, M, S, where):
    e.n_checks += 1
    O = app_faltan(S)
    cur = M.cur
    if M.onb is None:
        if O:
            e.D('faltan_sobra', donde=where, app=[O[0]['balance'], O[0]['min']], modelo=None)
    else:
        if not O:
            e.D('faltan_falta', donde=where, app=None, modelo=[M.onb['balance'], M.onb['min']])
        else:
            o = O[0]
            if abs(o['balance'] - M.onb['balance']) > .011 or abs(o['min'] - M.onb['min']) > .011:
                e.D('faltan_valor', donde=where, app=[o['balance'], o['min']], modelo=[M.onb['balance'], M.onb['min']])
    own = [d for d in S['debts'] if d not in O]
    mo = {d['id']: d for d in M.own}
    for d in own:
        m = mo.get(d['id'])
        if not m:
            e.D('deuda_desconocida', donde=where, app=d)
            continue
        if abs(d['balance'] - m['balance']) > .011:
            e.D('saldo_propia', donde=where, id=d['id'], app=d['balance'], modelo=m['balance'])
        if d.get('b0') is not None and m.get('b0') is not None and abs(d['b0'] - m['b0']) > .011:
            e.D('info_b0', donde=where, id=d['id'], app=d.get('b0'), modelo=m.get('b0'))
    if len(own) != len(M.own):
        e.D('n_propias', donde=where, app=len(own), modelo=len(M.own))
    tot_app = cents(sum(d['balance'] for d in S['debts']))
    if abs(tot_app - M.total()) > .011:
        e.D('total', donde=where, app=tot_app, modelo=M.total())


def rnd_amount(r, cur, lo, hi):
    """monto al azar entre lo y hi (en la moneda): colones a mil (a veces a cien), dólares enteros o con céntimos."""
    x = r.uniform(lo, hi)
    if cur == '₡':
        return int(round(x / 1000) * 1000) if r.random() < .8 else int(round(x / 100) * 100)
    return round(x, 2) if r.random() < .3 else int(round(x))


def s(x):
    if isinstance(x, float) and x == int(x):
        x = int(x)
    return str(x)


async def onboard(pg, e, M, sal):
    await pg.evaluate("H.click('onb-next')"); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await wait(pg, 20)
    await pg.evaluate("H.click('onb-skip')"); await wait(pg, 20)
    for v in (M.o0, M.m0, sal):
        await pg.evaluate("v=>{H.set('onbIn',v);if(document.getElementById('onbDay'))H.set('onbDay','15');H.click('onb-next')}", s(v)); await wait(pg, 20)
    if await pg.evaluate("!!document.getElementById('onbIn')"):   # aviso de salario bajo: segundo toque
        await pg.evaluate("H.click('onb-next')")
    await pg.evaluate("H.click('onb-finish')"); await wait(pg, 50)
    await pg.evaluate("try{if(tourI>=0)endTour();}catch(x){};S.toured=true;S.tips={debts:true,money:true,progress:true,today:true};save(true);")
    if M.cur != '₡':
        await pg.evaluate("c=>{H.click('currency',{c});closeSheet(true);render(true);}", M.cur)
    S = await state(pg)
    M.onb_id = S['debts'][0]['id']
    M.onb = {'balance': S['debts'][0]['balance'], 'min': S['debts'][0]['min']}
    e.L(f"bienvenida: debo {s(M.o0)}, pago {s(M.m0)}, salario {sal}, moneda {M.cur}")
    await toasts(pg)


def new_debt(e, M):
    r = e.r
    ty = r.choice(['card', 'card', 'loan', 'cuotas'])
    e.k = getattr(e, 'k', 0) + 1
    k = e.k
    if ty == 'cuotas':
        cuota = rnd_amount(r, M.cur, M.o0 * .01, M.o0 * .08) or (1000 if M.cur == '₡' else 10)
        left = r.randint(1, 18)
        bal = cents(cuota * left)
        return dict(name=f'Compra {k}', type='cuotas', balance=bal, apr=0, min=cuota, left=left, due=r.randint(1, 28), ins=0)
    bal = rnd_amount(r, M.cur, M.o0 * .05, M.o0 * r.choice([.4, .7, 1.1, 1.5]))
    if bal <= 0:
        bal = 1000 if M.cur == '₡' else 10
    apr = r.choice([0, round(r.uniform(5, 40), 1), round(r.uniform(15, 36), 2), 24])
    mn = max(1000 if M.cur == '₡' else 10, rnd_amount(r, M.cur, bal * .005, bal * .03) if os.environ.get('NEEDY') else rnd_amount(r, M.cur, bal * .02, bal * .12))
    return dict(name=f'{"Tarjeta" if ty == "card" else "Préstamo"} {k}', type=ty, balance=bal, apr=apr, min=mn, due=r.randint(1, 28), ins=0)


async def op_add(pg, e, M, d=None):
    d = d or new_debt(e, M)   # d: una deuda fija (guion de K-2 a)
    js = """d=>{H.click('edit',{});document.querySelector('#dType [data-v='+d.type+']').click();H.set('dName',d.name);
      if(d.type==='cuotas'){H.set('dMin',String(d.min));H.set('dLeft',String(d.left));}else{H.set('dBal',String(d.balance));H.set('dApr',String(d.apr));H.set('dMin',String(d.min));}
      H.set('dDue',String(d.due));const ids0=new Set(S.debts.map(x=>x.id));H.q('[data-action=debt-save]');const n=S.debts.filter(x=>!ids0.has(x.id));return n.length?n[0].id:null;}"""
    ids0 = await pg.evaluate("S.debts.map(x=>x.id)")
    did = await pg.evaluate(js, {k: (s(v) if k in ('balance', 'min') else v) for k, v in d.items()})
    # spec 6v8.98 (K165, Wil 29 nov 07:14:54Z «Preguntar al guardar»): con ninguna deuda con saldo y un pago al mes que subiría, «Guardar» pregunta
    # «¿Eso ya incluye esta deuda?». Se contesta «No, es aparte» (D8, lo que el modelo ya calcula), con un toque de verdad 800 ms después
    # (6v8.19 c, K178: antes de 700 ms no se acepta). Revisión 2, 30 nov (revision/2026-11-29-v8-k104-union/INFORME.md §3)
    if not did and await pg.evaluate("$('confirm').classList.contains('open')&&$('confirmText').textContent===t('add_first_q',{budget:money(S.budget)})"):
        await pg.wait_for_timeout(800)
        await pg.click('#confirmNo')
        await pg.wait_for_timeout(500)
        did = await pg.evaluate("ids0=>{const n=S.debts.filter(x=>!ids0.includes(x.id));return n.length?n[0].id:null}", ids0)
        e.L('  «¿Eso ya incluye esta deuda?» (K165): «No, es aparte»')
    await close_sheets(pg)
    e.L(f"+ Agregar deuda en Deudas: {d['name']} ({d['type']}) saldo {s(d['balance'])}, tasa {d['apr']}, pago {s(d['min'])}" + (f", {d['left']} cuotas" if d['type'] == 'cuotas' else ''))
    if not did:
        e.D('no_guardo', op='add', d=d); return
    S = await state(pg)
    ad = [x for x in S['debts'] if x['id'] == did][0]
    M.own.append(dict(id=did, name=ad['name'], type=ad['type'], balance=ad['balance'], apr=ad['apr'], min=ad['min'], due=ad['due'], ins=ad.get('ins', 0), b0=max(0, ad['balance'])))
    if abs(ad['balance'] - d['balance']) > .011:
        e.D('saldo_guardado', esperado=d['balance'], app=ad['balance'])
    M.recalc()
    compare(e, M, S, 'agregar')


def live_debts(M):
    L = []
    if M.onb is not None and M.onb['balance'] > .005:
        L.append(('onb', M.onb_id))
    L += [('own', d['id']) for d in M.own if d['balance'] > .005]
    return L


async def op_pay(pg, e, M, extra=False, fijo=None):
    """fijo=(a cuál, monto, intereses): un pago fijo en vez de uno al azar (guion de K-2 a); a cuál es 'onb' o el id de una deuda tuya."""
    L = live_debts(M)
    if not L:
        return
    kind, did = e.r.choice(L) if fijo is None else [x for x in L if fijo[0] in x][0]
    bal = M.onb['balance'] if kind == 'onb' else [d for d in M.own if d['id'] == did][0]['balance']
    r = e.r
    if extra:
        amt = rnd_amount(r, M.cur, bal * .05, bal * r.choice([.3, .8, 1.0])) if fijo is None else fijo[1]
        amt = (min(amt, bal) if r.random() < .8 else bal) if fijo is None else amt
        if amt <= 0:
            return
        await pg.evaluate("""a=>{H.click('extra');const s=document.getElementById('xDebt');s.value=a.id;s.dispatchEvent(new Event('change',{bubbles:true}));H.set('xAmt',a.v);{const o=document.querySelector('#xFromSeg [data-v=otro]');if(o&&o.offsetParent)o.click();}H.q('[data-action=extra-confirm]');}""", {'id': did, 'v': s(amt)})
        await wait(pg, 320); await close_sheets(pg)
        p = dict(debt=did, total=min(amt, bal), interest=0, ins=0, extra=True, date=HOY.isoformat())
        e.L(f"Me cayó plata extra: {s(amt)} a {'«Faltan de anotar»' if kind == 'onb' else did}")
    else:
        tot = rnd_amount(r, M.cur, bal * .02, bal * r.choice([.2, .5, 1.2]))
        if tot <= 0:
            tot = 1000 if M.cur == '₡' else 10
        ty = 'loan' if kind == 'onb' else [d for d in M.own if d['id'] == did][0]['type']
        if ty == 'cuotas':
            tot = min(tot, bal)   # v7.58 · arreglo 9 (6l S): en una compra a cuotas «Ya pagué» no deja anotar más que el saldo (la hoja avisa y no guarda)
        it = 0 if r.random() < .6 or ty == 'cuotas' else rnd_amount(r, M.cur, 0, tot * .3)
        if fijo is not None:
            tot, it = fijo[1], fijo[2]
        await pg.evaluate("""a=>{H.click('pay',{id:a.id,amount:a.t});if(document.getElementById('pInt'))H.set('pInt',a.i);H.q('[data-action=pay-confirm]');{const pa=document.querySelector('#sheet [data-action=pay-all][data-v="0"]');if(pa)pa.click();}S.payments.forEach(p=>{delete p.pre;});dropOnb();save();}""", {'id': did, 't': s(tot), 'i': s(it)})   # v7.70.2 · spec 6t.4 B: si sale «¿Pagaste todo?», «No, me falta pagar» (lo de antes; el modelo no lleva la marca all:1). v7.59: el modelo es anterior a 6l S D1 (un pago antes del plan marcado pre:1 cubre el mes o pregunta «¿A qué deuda fue?»); D1 lo prueban v759test.py y mathcheck.py. Aquí el pago cuenta como siempre
        await wait(pg, 320); await close_sheets(pg)
        pr = tot - it
        k = min(pr, bal)
        p = dict(debt=did, total=tot, interest=cents(it + pr - k), ins=0, extra=False, date=HOY.isoformat())
        e.L(f"Ya pagué: {s(tot)} (intereses {s(it)}) a {'«Faltan de anotar»' if kind == 'onb' else did}")
    S = await state(pg)
    last = S['payments'][-1] if S['payments'] else None
    if not last or last['debt'] != did:
        e.D('pago_no_guardado', p=p); return
    p['id'] = last['id']
    if abs(last['total'] - p['total']) > .011 or abs(last['interest'] - p['interest']) > .011 or abs(last.get('ins', 0) - p['ins']) > .011:
        e.D('info_pago_registro' if getattr(C_SELF, 'SYNC', False) else 'pago_registro', modelo=dict(p), app=last)
    p.update(total=last['total'], interest=last['interest'], ins=last.get('ins', 0), date=last['date'], extra=bool(last.get('extra')))
    # K-2 a (v7.114): el modelo lleva p0 (lo pagado a «Faltan de anotar» cuando se anotó la primera deuda tuya); la marca pre ya no entra en esa cuenta.
    # «Ya pagué» de arriba borra la marca y vuelve a correr dropOnb() y guarda, para que lo guardado y lo que se ve salgan del mismo estado
    M.pays.append(p)
    k = Mo.principal(p)
    if kind == 'own':
        d = [d for d in M.own if d['id'] == did][0]
        d['balance'] = cents(max(0, d['balance'] - k))
    M.recalc()
    compare(e, M, S, 'pago' if not extra else 'extra')
    await toasts(pg)


async def op_fix(pg, e, M):
    own = [d for d in M.own]
    if not own:
        return
    d = e.r.choice(own)
    r = e.r
    old = d['balance']
    if d['type'] == 'cuotas':
        left = max(1, round(old / d['min'])) + r.choice([-3, -2, -1, 1, 2, 4])
        left = max(1, left)
        new = cents(d['min'] * left)
        await pg.evaluate("a=>{H.click('edit',{id:a.id});H.set('dLeft',String(a.l));H.q('[data-action=debt-save]');}", {'id': d['id'], 'l': left})
        e.L(f"Corregir {d['name']}: cuotas que faltan {left} (saldo {s(old)} → {s(new)})")
    else:
        f = r.choice([.3, .6, .9, 1.1, 1.5, 2.5, 0.0])
        new = rnd_amount(r, M.cur, old * f * .9 + 1, old * f * 1.1 + 2) if f > 0 else 0
        if new == old:
            new = old + (1000 if M.cur == '₡' else 10)
        await pg.evaluate("a=>{H.click('edit',{id:a.id});H.set('dBal',a.v);H.q('[data-action=debt-save]');}", {'id': d['id'], 'v': s(new)})
        e.L(f"Corregir saldo de {d['name']} en su hoja: {s(old)} → {s(new)}")
    await wait(pg, 30); await close_sheets(pg)
    T = await toasts(pg)
    S = await state(pg)
    ad = [x for x in S['debts'] if x['id'] == d['id']]
    if not ad:
        e.D('deuda_perdida', id=d['id']); return
    new = ad[0]['balance']
    b0a = d.get('b0')
    if b0a is not None:
        d['b0'] = max(0, cents(b0a + new - old))
    d['balance'] = new
    if d.get('b0') is None or d['b0'] <= 0:
        pass
    lowered = b0a is not None and d['b0'] < b0a - .005
    M.recalc()
    back = 0
    if lowered:
        back = M.volver()
        if back:
            M.recalc()
            back = M.onb['balance'] if M.onb else 0
    want = f"Volvió «Faltan de anotar»: {fmt(M.cur, back)}." if back else None
    if back:
        e.L(f"  (vuelve «Faltan de anotar» con {s(back)}; aviso: {[t for t in T if 'Volvió' in t]})")
    got = [t for t in T if 'Volvió' in t]
    if want and want not in T:
        e.D('aviso_23', esperado=want, app=T)
    if not want and got:
        e.D('aviso_23_sobra', app=got)
    compare(e, M, S, 'corregir')


async def op_remove(pg, e, M, onb=False):
    if onb:
        if M.onb is None:
            return
        did = M.onb_id; name = '«Faltan de anotar»'
    else:
        if not M.own:
            return
        d = e.r.choice(M.own); did = d['id']; name = d['name']
    await pg.evaluate("id=>{H.click('edit',{id});H.q('[data-action=debt-remove]');}", did)
    ok = await yes(pg)
    await wait(pg, 60); await close_sheets(pg)
    e.L(f"Quitar {name}")
    if not ok:
        e.D('sin_confirmacion', op='quitar'); return
    if onb:
        M.onb = None; M.no = True; M.gone_auto = False
    else:
        M.own = [x for x in M.own if x['id'] != did]
    M.recalc()
    S = await state(pg)
    compare(e, M, S, 'quitar')


async def op_undo(pg, e, M):
    if not M.pays:
        return
    await pg.evaluate("H.click('undo-pay')")
    ok = await yes(pg)
    await wait(pg, 60)
    e.L("Deshacer el último pago")
    if not ok:
        e.D('sin_confirmacion', op='deshacer'); return
    p = M.pays.pop()
    k = Mo.principal(p)
    for d in M.own:
        if d['id'] == p['debt']:
            d['balance'] = cents(d['balance'] + k)
    if p['debt'] == M.onb_id and M.onb is None and not M.no and not any(d['id'] == p['debt'] for d in M.own):
        e.flags.add('deshacer_pago_que_la_quito')
        M.onb = {'balance': k, 'min': 0}   # R10: vuelve; recalc le pone lo que falta y su pago (o se va otra vez si lo anotado la alcanza)
    M.recalc()
    S = await state(pg)
    compare(e, M, S, 'deshacer')


async def op_rename_onb(pg, e, M):
    if M.onb is None:
        return
    await pg.evaluate("id=>{H.click('edit',{id});H.set('dName','Mi deuda vieja');H.q('[data-action=debt-save]');}", M.onb_id)
    await wait(pg, 30); await close_sheets(pg)
    e.L("Cambiarle el nombre a «Faltan de anotar» (pasa a ser tuya)")
    S = await state(pg)
    o = [x for x in S['debts'] if x['id'] == M.onb_id]
    if o:
        o = o[0]
        M.own.insert(0, dict(id=o['id'], name=o['name'], type=o['type'], balance=o['balance'], apr=o['apr'], min=o['min'], due=o['due'], ins=o.get('ins', 0), b0=o['balance']))
    M.onb = None; M.gone_auto = False
    M.recalc()
    compare(e, M, S, 'renombrar')
    await toasts(pg)


# ---------- Armá tu plan ----------
def onb_nombre(M, draft):
    """Cómo se llama la de la bienvenida en el paso 5 (6l N, K-1 a): «Faltan de anotar» si ya cuenta algo anotado; si no, sigue siendo «Todas mis deudas».
       (Cierre de la revisión de v7.55: el arnés esperaba siempre «Faltan de anotar».)"""
    own = [dict(d) for d in draft]
    M.anotar_b0(own)
    got = sum(max(0, d['b0']) for d in own if d.get('b0') is not None)
    return 'Faltan de anotar' if got > .005 else 'Todas mis deudas'


async def wiz_read(pg):
    return await pg.evaluate("""()=>{const v=document.getElementById('view'),q=s=>v.querySelector(s);return {
      step:wiz?wiz.step:null, lead:(q('#wz2Mins .num')||q('.lead')||{}).textContent||'',   /* v7.65 · 6n.9 f (65-P4 A): los mínimos del paso 2 están en la cajita «Tus pagos»; la frase .lead salió */ h1:(q('h1')||{}).textContent||'',
      none:!!q('[data-action=wiz-more-zero]'), useneed:(q('[data-action=wiz-use-need]')||{dataset:{}}).dataset.v||null,
      sum:[...v.querySelectorAll('#wSum .brk-row')].map(r=>[r.querySelector('span').textContent,(r.querySelector('strong')||{}).textContent||'']),
      rows:[...v.querySelectorAll('.wz-rows .wz-row')].map(r=>[r.querySelector('span').childNodes[0].textContent.trim(),r.querySelector('strong').textContent,r.tagName]),
      body:[...v.querySelectorAll('p.body')].map(p=>p.textContent), finish:!!q('[data-action=wiz-finish]'), text:v.innerText,
      top:[...v.querySelectorAll('.wz-top .wz-stat')].map(c=>[...c.querySelectorAll('p')].map(p=>p.textContent.trim())), lbl:(q('.wz-lbl')||{}).textContent||null}}""")   # v7.60.2 · paso 5 en cajitas: arriba «Al mes» (pago) y «Terminás» (mes y año, «en N meses»); el rótulo «Este mes»


async def op_wiz(pg, e, M):
    r = e.r
    e.n_wiz += 1
    redo = await pg.evaluate("S.planDone===true")
    S0 = await state(pg)
    await pg.evaluate("H.click('wiz-open')"); await wait(pg, 20)
    w = await wiz_read(pg)
    if w['step'] != 0:
        e.D('wiz_no_abre', w=w['step']); return
    await pg.evaluate("H.q('.wiz [data-action=wiz-next]')"); await wait(pg, 20)
    e.L(("Revisar mi plan" if redo else "Armá tu plan") + ": abrir")
    # borrador: copia de las deudas propias
    draft = [dict(d) for d in M.own]
    fal0 = M.faltan_para(draft)
    W0 = ([dict(id=M.onb_id, name='Faltan de anotar', type='loan', onb=True, balance=fal0['balance'], apr=20, min=fal0['min'], due=15, ins=0)] if fal0 else []) + [eng(d) for d in draft]
    mins0 = sum(due_min(d) for d in W0)
    removed = []
    edits = 0
    nops = r.choice([0, 0, 1, 1, 2, 3])
    for _ in range(nops):
        c = r.random()
        if c < .35 and len(draft) < 3:
            d = new_debt(e, M)
            js = """d=>{document.querySelector('#wType [data-v='+d.type+']').click();H.set('wName',d.name);
              if(d.type==='cuotas'){H.set('wMin',String(d.min));H.set('wLeft',String(d.left));}else{H.set('wBal',String(d.balance));H.set('wApr',String(d.apr));H.set('wMin',String(d.min));}
              H.set('wDue',String(d.due));const n0=wiz.debts.length;H.q('[data-action=wiz-add]');return wiz.debts.length>n0?JSON.parse(JSON.stringify(wiz.debts[wiz.debts.length-1])):null;}"""
            nd = await pg.evaluate(js, {k: (s(v) if k in ('balance', 'min') else v) for k, v in d.items()})
            e.L(f"  paso 1: agregar {d['name']} ({d['type']}) saldo {s(d['balance'])}, tasa {d['apr']}, pago {s(d['min'])}" + (f", {d['left']} cuotas" if d['type'] == 'cuotas' else ''))
            if not nd:
                e.D('wiz_no_agrego', d=d); continue
            draft.append(dict(id=nd['id'], name=nd['name'], type=nd['type'], balance=nd['balance'], apr=nd['apr'], min=nd['min'], due=nd['due'], ins=nd.get('ins', 0), b0=None, new=True))
        elif c < .75 and draft:
            i = r.randrange(len(draft)); d = draft[i]
            old = d['balance']
            if d['type'] == 'cuotas':
                left = max(1, round(old / d['min']) + r.choice([-2, -1, 1, 3]))
                await pg.evaluate("a=>{H.click('wiz-edit',{i:String(a.i)});H.set('wLeft',String(a.l));H.q('[data-action=wiz-add]');}", {'i': i, 'l': left})
                e.L(f"  paso 1: cambiar {d['name']}: {left} cuotas")
            else:
                f = r.choice([.4, .8, 1.2, 2.0])
                new = rnd_amount(r, M.cur, old * f * .9 + 1, old * f * 1.1 + 2)
                if new <= 0:
                    new = 1000 if M.cur == '₡' else 10
                await pg.evaluate("a=>{H.click('wiz-edit',{i:String(a.i)});H.set('wBal',a.v);H.q('[data-action=wiz-add]');}", {'i': i, 'v': s(new)})
                e.L(f"  paso 1: cambiar saldo de {d['name']}: {s(old)} → {s(new)}")
            wd = await pg.evaluate("i=>JSON.parse(JSON.stringify(wiz.debts[i]))", i)
            nb = wd['balance']
            if d.get('b0') is not None and nb != old:
                d['b0'] = max(0, cents(d['b0'] + nb - old))
            d['balance'] = nb
            edits += 1
        elif draft and len(draft) > 1:
            i = r.randrange(len(draft)); d = draft.pop(i)
            await pg.evaluate("i=>H.click('wiz-rm',{i:String(i)})", i)
            removed.append(d['id'])
            e.L(f"  paso 1: quitar {d['name']}")
    if not draft:
        await pg.evaluate("H.click('wiz-exit')"); return
    await pg.evaluate("H.q('.wiz [data-action=wiz-next]')"); await wait(pg, 20)
    w = await wiz_read(pg)
    # el modelo: W = [Faltan (si se queda)] + borrador
    fal = M.faltan_para(draft)
    W = ([dict(id=M.onb_id, name='Faltan de anotar', type='loan', onb=True, balance=fal['balance'], apr=20, min=fal['min'], due=15, ins=0)] if fal else []) + [eng(d) for d in draft]
    mins = sum(due_min(d) for d in W)
    live0 = [d for d in W if d['balance'] > .005]
    solo = bool(live0) and all(d.get('type') == 'cuotas' for d in live0)   # cierre de v7.59 (A, 8 oct): con solo compras a cuotas Armá tu plan no pregunta «¿Cuánto más podés pagar?»: del paso 1 pasa al 3
    if w['step'] != (3 if solo else 2):
        e.D('wiz_paso2_no', step=w['step'], esperaba=(3 if solo else 2), text=w['text'][:300]); await pg.evaluate("wiz=null;render()"); return
    method0 = S0.get('method', 'snowball')
    if solo:
        more = float(await pg.evaluate("wiz.more||0")); used_need = False   # lo de más queda como estaba (o 0): nadie lo pregunta
        e.L(f"  paso 2: no se pregunta (solo compras a cuotas); lo de más {s(more)}")
    else:
        # paso 2: lo que dice
        lead_n = nums(w['lead'])
        if not lead_n or lead_n[0] != Mo.round_half_up(mins):
            e.D('paso2_mins', app=w['lead'], modelo=fmt(M.cur, mins), W=W)
        z = not plan_ok(W, mins, method0)
        if w['none'] == z:
            e.D('paso2_nada_por_ahora', app_boton=w['none'], modelo_0_alcanza=not z)
        # 6v8.96 (3d7f2918) escribe «poné\u00a00.» con espacio duro: cuenta como espacio (Revisión 2, 30 nov, §3)
        hint = (await pg.evaluate("(document.querySelector('#view .hint')||{}).textContent||''")).replace('\xa0', ' ')
        if z and ('poné 0' in hint or 'enter 0' in hint):
            e.D('paso2_pista_pone_0', hint=hint)
        if not z and not ('poné 0' in hint or 'enter 0' in hint):
            e.D('paso2_pista_sin_pone_0', hint=hint)
        # lo de más guardado (R9)
        pre = await pg.evaluate("document.getElementById('wBudget').value")
        if redo:
            want_more = max(0, Mo.round_half_up(S0['budget'] - mins0) if M.cur == '₡' else cents(S0['budget'] - mins0))   # en dólares, con sus céntimos
            try:
                pv = float(pre.replace(',', '')) if pre.strip() else None
            except ValueError:
                pv = None
            if pv is None or abs(pv - want_more) > (.5 if M.cur == '₡' else .005):
                e.D('revisar_lo_de_mas', app=pre, modelo=want_more, budget=S0['budget'], mins_al_abrir=mins0)
        # elegir lo de más
        nd = need(W, mins, method0, M.cur)
        c = r.random()
        if redo and c < .4:
            more = None   # no tocar
        elif c < .55:
            more = 0
        elif c < .75 and nd:
            more = nd
        else:
            more = rnd_amount(r, M.cur, 0, max(mins, 1000 if M.cur == '₡' else 10) * r.choice([.1, .5, 1.5]))
        if more is not None:
            await pg.evaluate("v=>H.set('wBudget',v)", s(more))
        else:
            more_raw = pre
        await pg.evaluate("H.q('.wiz [data-action=wiz-next]')"); await wait(pg, 20)
        w2 = await wiz_read(pg)
        used_need = False
        if w2['step'] == 2:
            # no dejó pasar: tiene que ser porque no alcanza
            v = more if more is not None else (float(pre.replace(',', '')) if pre.strip() else 0)
            if plan_ok(W, mins + v, method0) and pre.strip() != '' or (more is not None and plan_ok(W, mins + more, method0)):
                e.D('paso2_no_deja_pasar', more=v, mins=mins, W=W)
            if w2['useneed'] is None:
                e.D('paso2_sin_usar', more=v); await pg.evaluate("wiz=null;render()"); return
            sr = await pg.evaluate("(()=>{const e=document.getElementById('wErr');return e?[e.getAttribute('role'),e.textContent]:null})()")
            if not sr or sr[0] != 'alert' or 'ya empieza a bajar' not in sr[1]:
                e.D('paso2_lector', app=sr)
            if abs(float(w2['useneed']) - (nd or 0)) > .5:
                e.D('need_paso2', app=w2['useneed'], modelo=nd, mins=mins, W=W)
            e.L(f"  paso 2: lo de más {s(v)} no alcanza; toca «Usar {w2['useneed']}»")
            await pg.evaluate("H.q('[data-action=wiz-use-need]')"); await wait(pg, 10)
            await pg.evaluate("H.q('.wiz [data-action=wiz-next]')"); await wait(pg, 20)
            used_need = True
            more = float(w2['useneed'])
        else:
            if more is None:
                more = float(pre.replace(',', '')) if pre.strip() else 0
            e.L(f"  paso 2: lo de más {s(more)}" + (" (sin tocar)" if c < .4 and redo else ""))
            if not plan_ok(W, mins + more, method0):
                e.D('paso2_dejo_pasar_sin_alcanzar', more=more, mins=mins, W=W)
    budget = mins + more
    w3 = await wiz_read(pg)
    if w3['step'] == 3:
        await pg.evaluate("H.q('.wiz [data-action=wiz-next]')"); await wait(pg, 20)
    w4 = await wiz_read(pg)
    live = [d for d in W if d['balance'] > .005]
    choice_model = len([d for d in live if d.get('type') != 'cuotas']) > 1
    if (w4['step'] == 4) != choice_model:
        e.D('paso4_aparece', app=w4['step'], modelo_hay_eleccion=choice_model)
    method = method0
    if w4['step'] == 4:
        if w4['useneed'] is not None:
            e.D('paso4_need', app=w4['useneed'], budget=budget)
            await pg.evaluate("H.q('[data-action=wiz-use-need]')"); await wait(pg, 20)
        # v7.58 · D5: un botón por camino; el segundo es el otro camino y un toque lo elige
        otro = r.random() < .3 and await pg.evaluate("document.querySelectorAll('.wiz [data-action=wiz-choose]').length>1")
        method = await pg.evaluate("document.querySelectorAll('.wiz [data-action=wiz-choose]')[%d].dataset.m" % (1 if otro else 0))
        await pg.evaluate("document.querySelectorAll('.wiz [data-action=wiz-choose]')[%d].click()" % (1 if otro else 0)); await wait(pg, 20)
        e.L(f"  paso 4: {method}")
    else:
        method = await pg.evaluate("wiz.method")
    w5 = await wiz_read(pg)
    if w5['step'] != 5:
        e.D('paso5_no', step=w5['step']); await pg.evaluate("wiz=null;render()"); return
    if not [d for d in W if d['balance'] > .005]:
        # todas en cero: el paso 5 dice que no hay plan que armar y se sale sin guardar (cierre de la revisión de v7.55: era una diferencia del arnés)
        # v8 · spec 6v8.13: ese paso trae ahora un solo botón, «Listo» (wiz-finish); antes no tenía ninguno. Se exige que diga «Listo» y se sale igual que antes
        if 'ya están en cero' not in w5['text']:
            e.D('paso5_todo_en_cero', text=w5['text'][:400])
        bl = await pg.evaluate("[...document.querySelectorAll('#view [data-action=wiz-finish]')].map(b=>b.textContent.trim())")
        if bl != ['Listo']:
            e.D('paso5_cero_sin_listo', app=bl)
        e.L("  paso 5: todas en cero, no hay plan; salir")
        await pg.evaluate("wiz=null;render()"); return
    if not w5['finish']:
        e.D('paso5_sin_boton', text=w5['text'][:400], budget=budget, W=W)
        if w5['useneed'] is None:
            await pg.evaluate("wiz=null;render()"); return
        await pg.evaluate("H.q('[data-action=wiz-use-need]')"); await wait(pg, 20)
        w5 = await wiz_read(pg)
        more = float(await pg.evaluate("wiz.more")); budget = mins + more
    async def val5(W, mins, budget, method, fal, tag):
        w5 = await wiz_read(pg)
        live = [d for d in W if d['balance'] > .005]
        wb = await pg.evaluate("wiz.budget")
        sm = {k: nums(v)[0] if nums(v) else None for k, v in w5['sum']}
        tus = [v for k, v in sm.items() if k.startswith('Tu')]
        top = w5['top']   # v7.60.2 · la fila «Al mes, en total» del recibo sube a la cajita de arriba «Al mes»: [[rótulo, pago], [rótulo, mes y año, «en N meses»]]
        tot = nums(top[0][1])[0] if len(top) == 2 and len(top[0]) == 3 and top[0][0] == 'Al mes' and nums(top[0][1]) else None
        n_deudas = f"{len(live)} deuda" if len(live) == 1 else f"{len(live)} deudas"   # v7.60.2 (p21 B) · tercer renglón de «Al mes»: cuántas deudas con saldo cuenta el plan (con «Faltan de anotar» si sigue viva)
        if len(top) == 2 and len(top[0]) == 3 and top[0][2] != n_deudas:
            e.D('paso5_n_deudas', donde=tag, app=top[0], modelo=n_deudas)
        if 'Al mes, en total' in sm:
            e.D('paso5_fila_total_sobra', app=w5['sum'])
        if not tus or tus[0] != Mo.round_half_up(mins):
            e.D('paso5_tus_pagos', donde=tag, app=w5['sum'], modelo=mins)
        if tot is None or abs(tot - Mo.round_half_up(budget)) > 0:
            e.D('paso5_total', donde=tag, app=top, modelo=budget, wiz_budget=wb)
        rows_m = mes_pagos(W, budget, method, M.pays, YM)
        names = {**({M.onb_id: onb_nombre(M, draft)} if fal else {}), **{d['id']: d['name'] for d in draft}}
        want_rows = sorted([(names.get(x['id'], '?gone'), x['amount']) for x in rows_m if x['id'] in names])
        app_rows = sorted([(n, nums(a)[0]) for n, a, _ in w5['rows'] if n in names.values()])
        if want_rows != app_rows:
            e.D('paso5_filas', donde=tag, app=w5['rows'], modelo=want_rows, budget=budget, method=method, W=W)
        msum = sum(x['amount'] + x.get('part', 0) for x in rows_m)   # v7.59 (P6 a): lo ya pagado de una fila a medias cuenta en lo que pagás este mes
        mt = [b_ for b_ in w5['body'] if b_.startswith('Este mes pagás')]
        # v7.60.2 · si la suma de las filas coincide con el plan sale el rótulo «Este mes» (la cifra es entonces «Al mes»); con pagos distintos al plan sigue la frase larga «Este mes pagás {monto}:»
        visto = nums(mt[0])[0] if mt and nums(mt[0]) else (tot if not mt and w5['lbl'] == 'Este mes' else None)
        if visto is None or visto != msum:
            e.D('paso5_este_mes', donde=tag, app=mt or w5['lbl'], modelo=msum)
        fr = [x for x in w5['rows'] if x[0] == onb_nombre(M, draft)]
        if fal and fal['balance'] > .005 and not fr and any(x['id'] == M.onb_id for x in rows_m):
            e.D('paso5_sin_fila_faltan', donde=tag, app=w5['rows'], fal=fal)
        if fr and fr[0][2] == 'BUTTON':
            e.D('paso5_faltan_tocable', donde=tag)
        fin_m = fin_plan(W, budget, method, M.pays, YM, HOY)
        # v7.60.2 · «Terminás todo en N meses (mes de año)» es ahora la cajita «Terminás» ({mes de año} y debajo «en N meses»); sale siempre, también con una sola deuda
        mfin = re.fullmatch(r'(este mes|en 1 mes|en \d+ meses) \((.*)\)', fin_m or '')   # v7.113 · spec 6bl.3: N de calendario; con 0 y 1 la cajita dice «este mes» y «en 1 mes» (tlIn)
        if mfin:
            mm_ = re.fullmatch(r'(\w+) de (\d{4})', mfin.group(2))
            esp_fin = [Mo.CORTOS[mm_.group(1)] + ' ' + mm_.group(2), mfin.group(1)]
            if len(top) != 2 or top[1][:1] != ['Terminás'] or top[1][1:] != esp_fin:
                e.D('paso5_fecha', donde=tag, app=top[1:] if top else top, modelo=esp_fin)
        return app_rows, fin_m, names, live

    app_rows, fin_m, names, live = await val5(W, mins, budget, method, fal, 'paso5')
    # cambios en el mismo paso 5 (6l L y N): una deuda («Volver a tu plan») o «Lo de más» ahí mismo
    for _k in range(r.choice([0, 0, 1, 1, 2])):
        own5 = [d for d in draft]
        if r.random() < .5 and own5:
            d = r.choice(own5); i = draft.index(d); old = d['balance']
            if d['type'] == 'cuotas':
                left = max(1, round(old / d['min']) + r.choice([-2, -1, 1, 3]))
                await pg.evaluate("a=>{H.click('wiz-edit5',{id:a.id});H.set('wLeft',String(a.l));H.q('[data-action=wiz-add]');}", {'id': d['id'], 'l': left})
                e.L(f"  paso 5: tocar {d['name']} y poner {left} cuotas; «Volver a tu plan»")
            else:
                new = rnd_amount(r, M.cur, old * .3 + 1, old * 2 + 2) or (1000 if M.cur == '₡' else 10)
                await pg.evaluate("a=>{H.click('wiz-edit5',{id:a.id});H.set('wBal',a.v);H.q('[data-action=wiz-add]');}", {'id': d['id'], 'v': s(new)})
                e.L(f"  paso 5: tocar {d['name']} y cambiar el saldo {s(old)} → {s(new)}; «Volver a tu plan»")
            await wait(pg, 20)
            wd = await pg.evaluate("i=>JSON.parse(JSON.stringify(wiz.debts[i]))", i)
            nb = wd['balance']
            if d.get('b0') is not None and nb != old:
                d['b0'] = max(0, cents(d['b0'] + nb - old))
            d['balance'] = nb
            st = await pg.evaluate("wiz.step")
            if st == 4:
                if await pg.evaluate("!!document.querySelector('[data-action=wiz-use-need]')"):
                    e.L("  paso 4: no alcanza; «Usar»"); await pg.evaluate("H.q('[data-action=wiz-use-need]')"); await wait(pg, 20)
                method = await pg.evaluate("wiz.pick")
                await pg.evaluate("H.q('.wiz [data-action=wiz-choose]')"); await wait(pg, 20)
                e.L(f"  paso 4 otra vez: {method}")
        else:
            more_old = more
            more = rnd_amount(r, M.cur, 0, max(mins, 1000 if M.cur == '₡' else 10) * r.choice([.05, .3, 1.0]))
            await pg.evaluate("v=>{H.click('wiz-more5');H.set('wMore5',v);wizMore5(true);}", s(more))
            await wait(pg, 20)
            e.L(f"  paso 5: «Cambiar» lo de más ahí mismo: {s(more_old)} → {s(more)}")
        fal = M.faltan_para(draft)
        W = ([dict(id=M.onb_id, name='Faltan de anotar', type='loan', onb=True, balance=fal['balance'], apr=20, min=fal['min'], due=15, ins=0)] if fal else []) + [eng(d) for d in draft]
        mins = sum(due_min(d) for d in W)
        st = await pg.evaluate("wiz.step")
        if st != 5:
            e.D('paso5_no_vuelve', step=st); await pg.evaluate("wiz=null;render()"); return
        method = await pg.evaluate("wiz.method")
        more = float(await pg.evaluate("wiz.more||0"))
        budget = mins + more
        w5 = await wiz_read(pg)
        okm = plan_ok(W, budget, method)
        if not w5['finish']:
            nd5 = need(W, mins, method, M.cur)
            if okm:
                e.D('paso5_sin_boton_y_alcanza', budget=budget, W=W)
            if w5['useneed'] is None:
                e.D('paso5_sin_usar', text=w5['text'][:300]); await pg.evaluate("wiz=null;render()"); return
            if abs(float(w5['useneed']) - (nd5 or 0)) > .5:
                e.D('need_paso5', app=w5['useneed'], modelo=nd5, mins=mins, W=W, method=method)
            e.L(f"  paso 5: no alcanza; «Usar {w5['useneed']}»")
            await pg.evaluate("H.q('[data-action=wiz-use-need]')"); await wait(pg, 20)
            more = float(await pg.evaluate("wiz.more||0")); budget = mins + more
        elif not okm:
            e.D('paso5_boton_sin_alcanzar', budget=budget, W=W, method=method)
        app_rows, fin_m, names, live = await val5(W, mins, budget, method, fal, 'paso5_cambio')
    # terminar
    await pg.evaluate("H.q('[data-action=wiz-finish]')"); await wait(pg, 60)
    e.L(f"  paso 5: dice total {fmt(M.cur, budget)}, filas {app_rows}; «Empezar mi plan»")
    S = await state(pg)
    # el modelo tras terminar
    for d in draft:
        if d.get('new'):
            d.pop('new', None)
            d['b0'] = d['balance'] if d['balance'] > .005 else 0
    M.own = draft
    M.recalc()
    compare(e, M, S, 'terminar_wiz')
    if abs(S['budget'] - budget) > .011 and not (S['budget'] > budget and abs(S['budget'] - sum(due_min(eng(d)) for d in S['debts'])) < .5):
        e.D('guardado_total', app=S['budget'], paso5=budget)
    if S.get('method') != method:
        e.D('guardado_metodo', app=S.get('method'), paso5=method)
    # lo guardado: filas del mes y fecha con S (las funciones de la app sobre lo guardado), y el plan termina
    saved = await pg.evaluate("""()=>{const mp=monthPayments(),R=plan();return {rows:mp.map(x=>[x.d.name,x.amount]),fin:R.ok?(typeof planEndQ==='function'?(e=>monthsLabel(e.m,e.sh))(planEndQ(S.debts,S.budget,S.method,R,mp)):planEndLabel(S.debts,R)):null,ok:R.ok,mins:mins()}}""")
    sr = sorted([(n, Mo.round_half_up(a)) for n, a in saved['rows'] if n in names.values()])
    if sr != app_rows:
        e.D('guardado_filas_vs_paso5', paso5=app_rows, guardado=sr)
    if len(live) > 1 and fin_m and saved['fin'] != fin_m:
        e.D('guardado_fecha', paso5_modelo=fin_m, guardado=saved['fin'])
    if not saved['ok']:
        e.D('plan_no_termina', S_budget=S['budget'])
    SW = [eng(d) for d in S['debts']]
    if not plan_ok(SW, S['budget'], S['method']) and not sim(SW, S['budget'], S['method'])[0]:
        e.D('plan_no_termina_modelo', S_budget=S['budget'])
    if abs(saved['mins'] - mins) > .5 and not (abs(saved['mins'] - sum(due_min(eng(d)) for d in S['debts'])) < .5 and M.total() == cents(sum(d['balance'] for d in S['debts'])) and False):
        e.D('guardado_mins_vs_paso5', paso5=mins, guardado=saved['mins'])
    await toasts(pg)


OPS = [('add', 4), ('pay', 4), ('extra', 1.5), ('fix', 3.5), ('remove', 1.2), ('undo', .8), ('wiz', 3), ('remove_onb', .25), ('rename_onb', .25)]


async def scenario(b, url, seed):
    e = Esc(seed)
    r = e.r
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, locale='es-CR', service_workers='block')
    await ctx.add_init_script("Object.defineProperty(window,'__v8DobleClic',{get:()=>false,set:()=>{},configurable:true});")  # v8 (6v8.19): seguro del doble clic apagado; esta prueba guarda más rápido que una persona y el seguro lo prueban v8/dobleclic.cjs y v8/pagomedias.cjs
    pg = await ctx.new_page()
    errs = []
    pg.on('pageerror', lambda x: errs.append(str(x)))
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    try:
        await pg.goto(url); await wait(pg, 150)
        await pg.evaluate(HELP)
        cur = '$' if r.random() < .25 else '₡'
        o0 = rnd_amount(r, cur, 50000, 3000000) if cur == '₡' else rnd_amount(r, cur, 300, 20000)
        o0 = o0 or 100000
        if os.environ.get('NEEDY'):
            m0 = max(1000 if cur == '₡' else 10, rnd_amount(r, cur, o0 * .004, o0 * .017))
        else:
            m0 = max(1000 if cur == '₡' else 10, rnd_amount(r, cur, o0 * .015, o0 * .1))
        M = Modelo(o0, m0, cur)
        sal = 2500000 if cur == '₡' else 6000
        await onboard(pg, e, M, sal)
        S = await state(pg)
        compare(e, M, S, 'bienvenida')
        # al menos una deuda propia
        await op_add(pg, e, M)
        n = r.randint(3, 9)
        for _ in range(n):
            names = [o for o, _ in OPS]
            wts = [w for _, w in OPS]
            op = r.choices(names, wts)[0]
            if op == 'add' and len(M.own) >= 3:
                op = 'pay'
            if op == 'remove' and len(M.own) <= 1:
                op = 'fix'
            if op == 'add':
                await op_add(pg, e, M)
            elif op == 'pay':
                await op_pay(pg, e, M)
            elif op == 'extra':
                await op_pay(pg, e, M, extra=True)
            elif op == 'fix':
                await op_fix(pg, e, M)
            elif op == 'remove':
                await op_remove(pg, e, M)
            elif op == 'undo':
                await op_undo(pg, e, M)
            elif op == 'wiz':
                await op_wiz(pg, e, M)
            elif op == 'remove_onb':
                await op_remove(pg, e, M, onb=True)
            elif op == 'rename_onb':
                await op_rename_onb(pg, e, M)
        if e.n_wiz == 0 or r.random() < .5:
            await op_wiz(pg, e, M)
        if os.environ.get('REVISAR_IGUAL') and await pg.evaluate("S.planDone===true"):
            S1 = await state(pg)
            await pg.evaluate("H.click('wiz-open')"); await pg.evaluate("H.q('.wiz [data-action=wiz-next]')"); await pg.evaluate("H.q('.wiz [data-action=wiz-next]')")
            for _ in range(4):
                if await pg.evaluate("wiz&&wiz.step===5"):
                    break
                if await pg.evaluate("!!document.querySelector('.wiz [data-action=wiz-choose]')"):
                    await pg.evaluate("H.q('.wiz [data-action=wiz-choose]')")
                else:
                    await pg.evaluate("H.q('.wiz [data-action=wiz-next]')")
            fin_ok = await pg.evaluate("!!document.querySelector('[data-action=wiz-finish]')")
            if fin_ok:
                await pg.evaluate("H.q('[data-action=wiz-finish]')"); await wait(pg, 50)
            S2 = await state(pg)
            e.L("Revisar mi plan sin tocar nada")
            k = lambda S_: [S_['budget'], S_['method'], [[d['id'], d['balance'], d['min']] for d in S_['debts']]]
            if (not fin_ok and any(d['balance'] > .005 for d in S1['debts'])) or k(S1) != k(S2):   # todas en cero: no hay plan que terminar (cierre de v7.55: diferencia del arnés)
                e.D('revisar_sin_tocar_cambia', antes=k(S1), despues=k(S2), termino=fin_ok)
        # recargar: lo guardado se lee igual
        await pg.reload(); await wait(pg, 200); await pg.evaluate(HELP)
        S = await state(pg)
        compare(e, M, S, 'recargar')
    except Exception as x:
        e.D('excepcion', err=traceback.format_exc()[-1500:])
    if errs:
        e.D('errores_consola', errs=errs[:5])
    await ctx.close()
    return e


# K-2 a, detalle 1 (spec 6l, «Cambia en la v7.114»; Revisión del 12 nov, f8): «el tope min(saldo, …) usa el saldo con que empezó el mes (saldo + los pagos
# normales a ella de este mes, adelanto incluido; la plata extra no, porque ya bajó lo que debe)». En las tres tandas al azar ningún escenario cae ahí
# (plata extra a «Faltan de anotar» que le deje menos saldo que su pago): pasaban igual con un modelo que sumaba la plata extra al tope. Este guion es fijo
# y los números esperados están hechos a mano desde el spec, con su ejemplo (bienvenida ₡850,000 y ₡60,000; anotás ₡800,000; faltan ₡50,000):
#   pago = redondeo(60,000 × 50,000 ÷ 850,000) = ₡3,529
#   «Me cayó plata extra» ₡47,000 a ella → le quedan ₡3,000; el tope es ₡3,000 (la plata extra no entra) → pago ₡3,000   (si entrara: ₡3,529)
#   «Ya pagué» ₡1,000 a ella, este mes  → le quedan ₡2,000; el tope es 2,000 + 1,000 = ₡3,000 (el pago normal sí entra) → pago ₡3,000
# Se comparan la app y el modelo entre sí (compare) y cada uno con esos números.
K2A_EXTRA = [('agregar', 50000, 3529), ('extra', 3000, 3000), ('pago', 2000, 3000)]


async def scenario_k2a_extra(b, url):
    e = Esc('k2a-extra')
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, locale='es-CR', service_workers='block')
    await ctx.add_init_script("Object.defineProperty(window,'__v8DobleClic',{get:()=>false,set:()=>{},configurable:true});")  # v8 (6v8.19): seguro del doble clic apagado; esta prueba guarda más rápido que una persona y el seguro lo prueban v8/dobleclic.cjs y v8/pagomedias.cjs
    pg = await ctx.new_page()
    errs = []
    pg.on('pageerror', lambda x: errs.append(str(x)))
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    try:
        await pg.goto(url); await wait(pg, 150)
        await pg.evaluate(HELP)
        M = Modelo(850000, 60000, '₡')
        await onboard(pg, e, M, 2500000)
        compare(e, M, await state(pg), 'bienvenida')
        for paso, saldo, pago in K2A_EXTRA:
            if paso == 'agregar':
                await op_add(pg, e, M, dict(name='Tarjeta 1', type='card', balance=800000, apr=24, min=40000, due=10, ins=0))
            elif paso == 'extra':
                await op_pay(pg, e, M, extra=True, fijo=('onb', 47000, 0))
            else:
                await op_pay(pg, e, M, fijo=('onb', 1000, 0))
            O = app_faltan(await state(pg))
            app = [O[0]['balance'], O[0]['min']] if O else None
            mod = [M.onb['balance'], M.onb['min']] if M.onb else None
            if mod != [saldo, pago]:
                e.D('k2a_extra_modelo', paso_guion=paso, modelo=mod, spec=[saldo, pago])
            if app != [saldo, pago]:
                e.D('k2a_extra_app', paso_guion=paso, app=app, spec=[saldo, pago])
        if len(e.log) != 4 or e.n_checks != 4:   # bienvenida + los tres pasos: si alguno no se hizo, el guion no midió nada
            e.D('k2a_extra_guion_incompleto', guion=list(e.log), comparaciones=e.n_checks)
    except Exception as x:
        e.D('excepcion', err=traceback.format_exc()[-1500:])
    if errs:
        e.D('errores_consola', errs=errs[:5])
    await ctx.close()
    return e


async def tanda(b, url, N, s0, par, env):
    for k in ('NEEDY', 'REVISAR_IGUAL'):
        os.environ.pop(k, None)
    os.environ.update(env)
    sem = asyncio.Semaphore(par)

    async def one(sd):
        async with sem:
            return await scenario(b, url, sd)
    return await asyncio.gather(*[one(s0 + i) for i in range(N)])


async def main():
    if len(sys.argv) > 1:
        tandas = [(int(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 1000, {k: os.environ[k] for k in ('NEEDY', 'REVISAR_IGUAL') if os.environ.get(k)})]
        par = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    else:
        tandas = [(40, 1000, {}), (20, 3000, {'NEEDY': '1'}), (20, 4000, {'REVISAR_IGUAL': '1'})]
        par = 4
    srv = servir(APPDIR)
    url = f'http://127.0.0.1:{srv.server_address[1]}/index.html'
    res = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for N, s0, env in tandas:
            r = await tanda(b, url, N, s0, par, env)
            bad = [e for e in r if [d for d in e.diffs if not d['kind'].startswith('info_')]]
            print(json.dumps({'tanda': {'N': N, 'semilla': s0, **env}, 'comparaciones': sum(e.n_checks for e in r), 'armá_tu_plan': sum(e.n_wiz for e in r),
                              'escenarios_con_diferencias': len(bad), 'semillas_con_diferencias': [e.seed for e in bad][:20],
                              'flags': sorted({f for e in r for f in e.flags})}, ensure_ascii=False)); sys.stdout.flush()
            res += r
        ek = await scenario_k2a_extra(b, url)   # siempre, también con N y semilla
        print(json.dumps({'tanda': 'K-2 a con plata extra (guion fijo)', 'comparaciones': ek.n_checks, 'esperado_spec': K2A_EXTRA, 'guion': ek.log,
                          'escenarios_con_diferencias': int(bool(ek.diffs)), 'diferencias': ek.diffs}, ensure_ascii=False, default=str)); sys.stdout.flush()
        res.append(ek)
        await b.close()
    kinds = {}
    for e in res:
        for d in e.diffs:
            kinds[d['kind']] = kinds.get(d['kind'], 0) + 1
    bad = [e for e in res if [d for d in e.diffs if not d['kind'].startswith('info_')]]
    out = os.environ.get('CAZA_OUT') or os.path.join(tempfile.gettempdir(), 'cazatest.json')   # no OUT: los corredores de la suite usan ese nombre para su carpeta
    with open(out, 'w', encoding='utf-8') as f:
        json.dump([{'seed': e.seed, 'guion': e.log, 'diffs': e.diffs, 'flags': sorted(e.flags)} for e in res], f, ensure_ascii=False, indent=1, default=str)
    print(json.dumps({'escenarios': len(res), 'comparaciones': sum(e.n_checks for e in res), 'escenarios_con_diferencias': len(bad), 'tipos': kinds, 'detalle': out}, ensure_ascii=False))
    for e in bad[:3]:
        print(json.dumps({'semilla': e.seed, 'guion': e.log, 'diferencias': [d for d in e.diffs if not d['kind'].startswith('info_')][:4]}, ensure_ascii=False, default=str)[:3000])
    assert not bad, f'{len(bad)} escenarios no cuadran con el modelo (detalle en {out})'
    print('TODO PASA')


if __name__ == '__main__':
    asyncio.run(main())
