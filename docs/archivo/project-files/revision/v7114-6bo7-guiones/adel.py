"""Control de Revisión para 6bo.7 (P006): el adelanto desde la hoja de «¿Ya pagaste?», por la pantalla.
Uso: python3 adel.py <app> <salida.jsonl> [N] [semilla] [desde] [hasta]
Por estado (al azar + fijos):
  1. Carga el estado el día de pago (sin pagos normales del mes de hoy, salvo «pre» de la bienvenida).
  2. Anota las filas del mes de hoy con «Ya pagué» desde «Pagos de este mes» (a veces con algo de más: F5 A).
  3. F1: «Terminás» (planEndQ y calN), el plan, saldos, filas, racha, logros y el texto de las 4 pestañas.
  4. Adelanta cada fila del mes siguiente que la hoja de «¿Ya pagaste?» deja tocar, con la hoja sin tocar. F2: lo mismo.
     Regla 9: «Terminás», los meses y las fechas de fin no cambian de F1 a F2.
  5. Mueve el reloj al día 1 del mes siguiente y recarga. FA.
  Camino B: el mismo estado y los mismos pasos 1-2, sin adelanto; el día 1 anota esas mismas filas con «Ya pagué» de «Pagos de este mes». FB.
     Regla 8: FA = FB, menos la fecha guardada, `mes` y los logros sorpresa.
Solo lee la app y la toca como una persona (más shYp()/shMonth() para abrir las hojas)."""
import asyncio, json, os, random, sys, re
sys.path.insert(0, '<trabajo>/g')
_src = open('<trabajo>/g/dif6bn2.py').read()
exec(_src.split('def gen(rng, i):')[0])

DIAS = [('2026-10-30', 30, '2026-11-01'), ('2026-10-26', 25, '2026-11-01'), ('2026-11-15', 15, '2026-12-01'), ('2026-11-30', 30, '2026-12-01')]
TAS = [0, 12, 24, 30, 36.48, 45, 51.51]

def gen(rng, i):
    hoy, payday, d1 = DIAS[i % len(DIAS)] if rng.random() < .8 else rng.choice(DIAS)
    n = rng.choice([1, 2, 2, 3, 3, 4])
    debts = []
    for k in range(n):
        ty = rng.choice(['card', 'card', 'loan', 'loan', 'cuotas'])
        bal = rng.choice([rng.randint(30, 3000) * 1000, rng.randint(3000000, 300000000) / 100])
        due = rng.choice([1, 3, 5, 10, 15, 20, 25, 28, 29, 30, 31])
        if ty == 'cuotas':
            mn = max(5000, round(bal / rng.choice([6, 12, 24])))
            d = deuda(f'd{k}', f'Deuda {k}', ty, bal, mn, due, apr=0)
        elif ty == 'loan':
            apr = rng.choice(TAS)
            mn = max(10000, round(bal / rng.choice([12, 24, 48]) + bal * apr / 1200))
            d = deuda(f'd{k}', f'Préstamo {k}', ty, bal, mn, due, apr=apr, ins=rng.choice([0, 0, 3500, 12000.5]))
        else:
            apr = rng.choice(TAS)
            d = deuda(f'd{k}', f'Tarjeta {k}', ty, bal, max(5000, round(bal * .05)), due, apr=apr)
        debts.append(d)
    mins = sum(d['min'] + (d.get('ins') or 0) for d in debts)
    budget = round(mins + rng.choice([0, 0, 1000, 25000, 100000, 300000]))
    pays = []
    cubre = rng.random() < .2
    if cubre:
        pays.append(pago('pre1', 'onb0', hoy[:8] + '05', rng.choice([20000, 80000, 250000, 900000]), pre=1, name='Tarjeta vieja'))
    # alguna plata extra de este mes, a veces
    if rng.random() < .2:
        dd = rng.choice(debts)
        pays.append(pago('x1', dd['id'], hoy[:8] + '02', rng.choice([5000, 40000]), extra=True))
    est = estado(debts, pays, payday=payday, budget=budget, method=rng.choice(['snowball', 'avalanche']))
    over = {d['id']: (rng.choice([0, 0, 0, 1, 777, 20000, 60000]) if not cubre or rng.random() < .5 else None) for d in debts}
    return {'id': f'a{i}', 'hoy': hoy, 'd1': d1, 'est': est, 'over': over}

FIG = r"""()=>{const P=plan(),mp=monthPayments(),Q=planEndQ(S.debts,S.budget,S.method,P,mp),D=d1State(S.debts,S.budget);
 const B=monthBase(S.debts),E=f5Base(S.debts,S.budget,S.method);
 return {m:Q.m,sh:Q.sh,q:!!Q.q,cal:calN(Q.m,Q.sh),payoff:Q.R&&Q.R.payoff?Object.assign({},Q.R.payoff):null,mode:D.mode,
  f5:S.debts.map((d,i)=>Math.round(((E[i]&&E[i].xc)||0)-((B[i]&&B[i].xc)||0))),
  bal:S.debts.map(d=>[d.id,d.balance]),rows:mp.map(x=>[x.d.id,Math.round(x.amount),!!x.paid,Math.round(x.plan||0)]),
  streak:onTimeStreak(),earned:(S.earned||[]).slice().sort(),mes:S.payments.filter(p=>p.mes).map(p=>[p.debt,p.mes,p.date])}}"""
TXTV = "()=>{const e=document.getElementById('view');return e?e.innerText.replace(/[\\u00a0\\u202f]/g,' ').replace(/[ \\t]+/g,' ').trim():null}"

async def tabs(pg):
    o = {}
    for t in ['today', 'debts', 'savings', 'progress']:
        b = pg.locator(f'.tabs [data-tab={t}]')
        if await b.count() == 0:
            o[t] = None; continue
        await b.first.click(); await pg.wait_for_timeout(260)
        o[t] = await pg.evaluate(TXTV)
    await pg.locator('.tabs [data-tab=today]').first.click(); await pg.wait_for_timeout(150)
    return o

async def foto(pg):
    f = await pg.evaluate(FIG)
    f['tabs'] = await tabs(pg)
    return f

async def cerrar(pg):
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await pg.wait_for_timeout(80)

async def confirmar(pg, total=None):
    """En la hoja «Ya pagué» abierta: cambia el total (si se pide) y toca «Anotar el pago». Si sale «¿Pagaste todo?», toca «Sí»."""
    await pg.wait_for_selector('#sheet [data-action=pay-confirm]', timeout=3000)
    if total is not None:
        await pg.evaluate("(v)=>{const i=document.getElementById('pTotal');i.value=String(v);i.dispatchEvent(new Event('input',{bubbles:true}))}", total)
        await pg.wait_for_timeout(60)
    await pg.click('#sheet [data-action=pay-confirm]'); await pg.wait_for_timeout(200)
    preg = False
    if await pg.locator('#sheet [data-action=pay-all][data-v="1"]').count():
        preg = True
        await pg.click('#sheet [data-action=pay-all][data-v="1"]'); await pg.wait_for_timeout(200)
    await pg.wait_for_timeout(450)
    return preg

async def pagar_mes(pg, ids, over=None):
    """«Pagos de este mes»: anota la fila de cada deuda de ids (si está sin pagar) con el monto de la fila (+ over)."""
    hechos = []
    for i in ids:
        await cerrar(pg)
        await pg.evaluate("()=>shMonth()"); await pg.wait_for_timeout(150)
        r = pg.locator(f'#sheet .mp-row[data-id="{i}"]:not(.done) .mp-pick')
        if await r.count() == 0:
            continue
        await r.first.click(); await pg.wait_for_timeout(80)
        amt = await pg.evaluate("()=>{const b=document.getElementById('mpPay');return b?+b.dataset.amount:null}")
        if not amt or amt <= 0:
            continue
        await pg.click('#mpPay'); await pg.wait_for_timeout(150)
        x = (over or {}).get(i) or 0
        preg = await confirmar(pg, amt + x if x else None)
        hechos.append([i, amt, x, preg])
    await cerrar(pg)
    return hechos

async def adelantar(pg, ymN):
    """Hoja de «¿Ya pagaste?»: anota cada fila del mes siguiente que se puede tocar, con la hoja sin tocar."""
    hechos = []
    for _ in range(8):
        await cerrar(pg)
        await pg.evaluate("()=>shYp()"); await pg.wait_for_timeout(150)
        k = await pg.evaluate("(ym)=>{const r=[...document.querySelectorAll('#sheet .mp-row[data-mes=\"'+ym+'\"]:not(.done)')].find(e=>{const p=e.querySelector('.mp-pick');return p&&!p.disabled});return r?r.dataset.k:null}", ymN)
        if not k:
            break
        await pg.click(f'#sheet .mp-pick[data-k="{k}"]'); await pg.wait_for_timeout(80)
        info = await pg.evaluate("()=>{const b=document.getElementById('mpPay');return b?{id:b.dataset.id,amt:+b.dataset.amount,mes:b.dataset.mes}:null}")
        if not info or info['mes'] != ymN:
            break
        await pg.click('#mpPay'); await pg.wait_for_timeout(150)
        lo = await pg.evaluate("()=>{const d=document.getElementById('pDate');return d?[d.min,d.max,d.value]:null}")
        preg = await confirmar(pg)
        hechos.append([info['id'], info['amt'], lo, preg])
    await cerrar(pg)
    return hechos

async def recargar(pg, base, dia):
    await pg.clock.set_system_time(dia + 'T10:00:00-06:00')
    await pg.goto(base + '/index.html')
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await pg.wait_for_timeout(150)
    for sel in ['#tourSkip']:
        sk = pg.locator(sel)
        if await sk.count() and await sk.first.is_visible():
            await sk.first.click(); await pg.wait_for_timeout(150)

async def cargar(pg, base, hoy, est):
    await pg.clock.set_system_time(hoy + 'T10:00:00-06:00')
    await pg.goto(base + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(est)])
    await recargar(pg, base, hoy)

async def medir(pg, base, c):
    o = {}
    ids = [d['id'] for d in c['est']['debts']]
    ymN = c['d1'][:7]
    # camino A
    await cargar(pg, base, c['hoy'], c['est'])
    paga = [i for i in ids if c['over'].get(i) is not None]
    o['mesHoy'] = await pagar_mes(pg, paga, c['over'])
    o['F1'] = await foto(pg)
    o['adel'] = await adelantar(pg, ymN)
    o['F2'] = await foto(pg)
    await recargar(pg, base, c['d1'])
    o['FA'] = await foto(pg)
    # camino B
    await cargar(pg, base, c['hoy'], c['est'])
    o['mesHoyB'] = await pagar_mes(pg, paga, c['over'])
    await recargar(pg, base, c['d1'])
    o['pagB'] = await pagar_mes(pg, [a[0] for a in o['adel']])
    o['FB'] = await foto(pg)
    return o

async def trabajador(br, base, casos, sal, lock):
    ctx = await br.new_context(viewport={'width': 390, 'height': 844}, locale='es-CR', service_workers='block', timezone_id='America/Costa_Rica', reduced_motion='reduce')
    pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('console', lambda m: errs.append('console:' + m.text) if m.type == 'error' and 'favicon' not in m.text and '404' not in m.text else None)
    await pg.clock.install(time='2026-10-30T10:00:00-06:00')
    for c in casos:
        errs.clear()
        rec = {'id': c['id'], 'hoy': c['hoy'], 'd1': c['d1'], 'over': c['over']}
        try:
            rec.update(await medir(pg, base, c))
        except Exception as ex:
            rec['excepcion'] = repr(ex)[:400]
        rec['err'] = list(errs)
        rec['est'] = c['est']
        async with lock:
            sal.write(json.dumps(rec, ensure_ascii=False) + '\n'); sal.flush()

def fijos9():
    # F5 A con tasa y adelanto: pagó de más en octubre; la tarjeta vence el 10
    out = []
    d = [deuda('a', 'Tarjeta A', 'card', 400000, 20000, 10, apr=36), deuda('b', 'Préstamo B', 'loan', 900000, 45000, 20, apr=24, ins=3500)]
    for ov in (0, 1, 50000, 150000):
        for mt in ('snowball', 'avalanche'):
            out.append({'id': f'f5_{ov}_{mt}', 'hoy': '2026-10-30', 'd1': '2026-11-01', 'est': estado(d, [], payday=30, budget=100000, method=mt), 'over': {'a': ov, 'b': 0}})
    # modo «cubierto»: un pago de la bienvenida sin asignar cubre las filas de octubre
    for tot in (60000, 300000):
        out.append({'id': f'cub_{tot}', 'hoy': '2026-10-30', 'd1': '2026-11-01',
                    'est': estado(d, [pago('pre1', 'onb0', '2026-10-05', tot, pre=1, name='Vieja')], payday=30, budget=100000), 'over': {'a': None, 'b': None}})
    # el adelanto deja la deuda en cero
    d2 = [deuda('a', 'Tarjeta A', 'card', 40000, 20000, 10, apr=36), deuda('b', 'Préstamo B', 'loan', 900000, 45000, 20, apr=24)]
    out.append({'id': 'cero', 'hoy': '2026-10-30', 'd1': '2026-11-01', 'est': estado(d2, [], payday=30, budget=100000), 'over': {'a': 0, 'b': 0}})
    return out

def fijos2():
    out = []
    # el adelanto deja en cero la ÚLTIMA deuda
    out.append({'id': 'ultima_cero', 'hoy': '2026-10-30', 'd1': '2026-11-01', 'est': estado([deuda('a', 'Tarjeta A', 'card', 30000, 20000, 10, apr=36)], [], payday=30, budget=40000), 'over': {'a': 0}})
    # modo cubierto con dos deudas y una que el adelanto deja en cero
    d = [deuda('a', 'Tarjeta A', 'card', 30000, 20000, 10, apr=36), deuda('b', 'Préstamo B', 'loan', 900000, 45000, 20, apr=24)]
    out.append({'id': 'cub_cero', 'hoy': '2026-10-30', 'd1': '2026-11-01', 'est': estado(d, [pago('pre1', 'onb0', '2026-10-05', 300000, pre=1, name='Vieja')], payday=30, budget=100000), 'over': {'a': None, 'b': None}})
    # pago de la bienvenida asignado (att) con «to»
    out.append({'id': 'att', 'hoy': '2026-10-30', 'd1': '2026-11-01', 'est': estado(d, [pago('pre1', 'onb0', '2026-10-05', 60000, pre=1, name='Vieja', to='a')], payday=30, budget=100000), 'over': {'a': None, 'b': 0}})
    # cubierto, una sola deuda
    out.append({'id': 'cub_una', 'hoy': '2026-10-30', 'd1': '2026-11-01', 'est': estado([deuda('b', 'Préstamo B', 'loan', 900000, 45000, 20, apr=24, ins=3500)], [pago('pre1', 'onb0', '2026-10-05', 80000, pre=1, name='Vieja')], payday=30, budget=60000), 'over': {'b': None}})
    # cubierto, avalancha, tres deudas, día de pago 15
    d3 = [deuda('a', 'Tarjeta A', 'card', 250000, 12500, 3, apr=51.51), deuda('b', 'Préstamo B', 'loan', 1200000, 60000, 10, apr=18), deuda('c', 'Cuotas C', 'cuotas', 240000, 40000, 12, apr=0)]
    out.append({'id': 'cub_15', 'hoy': '2026-11-15', 'd1': '2026-12-01', 'est': estado(d3, [pago('pre1', 'onb0', '2026-11-02', 500000, pre=1, name='Vieja')], payday=15, budget=150000, method='avalanche'), 'over': {'a': None, 'b': None, 'c': None}})
    # el piso de F5 A: la parte del plan de B (su mínimo) es menos que su interés del mes, y en octubre pagó de más
    dp = [deuda('a', 'Tarjeta A', 'card', 200000, 20000, 10, apr=30), deuda('b', 'Préstamo B', 'loan', 900000, 10000, 20, apr=24)]
    for ov in (15000, 40000):
        for mt in ('snowball', 'avalanche'):
            out.append({'id': f'piso_{ov}_{mt}', 'hoy': '2026-10-30', 'd1': '2026-11-01', 'est': estado(dp, [], payday=30, budget=130000, method=mt), 'over': {'a': 0, 'b': ov}})
    return out

async def main():
    app, out = sys.argv[1:3]
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 60
    sem = int(sys.argv[4]) if len(sys.argv) > 4 else 6107
    rng = random.Random(sem)
    casos = (fijos2() if os.environ.get('FIJOS') == '2' else fijos9()) + [gen(rng, i) for i in range(n)]
    d0 = int(sys.argv[5]) if len(sys.argv) > 5 else 0
    d1 = int(sys.argv[6]) if len(sys.argv) > 6 else len(casos)
    casos = casos[d0:d1]
    base = servir(app)
    par = int(os.environ.get('PAR', '2'))
    lock = asyncio.Lock()
    with open(out, 'a') as sal:
        async with async_playwright() as p:
            br = await p.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])
            parts = [casos[k::par] for k in range(par)]
            await asyncio.gather(*[trabajador(br, base, pt, sal, lock) for pt in parts])
            await br.close()
    print('casos', len(casos))

asyncio.run(main())
