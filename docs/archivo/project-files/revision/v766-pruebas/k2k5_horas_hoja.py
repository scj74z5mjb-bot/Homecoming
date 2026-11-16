# Prueba del revisor, v7.66 «Tu mes», K2 (la hoja del ingreso, N4) y K5 (las horas, N6). 19–20 oct.
# La app v7.64 no tiene U6 ni la hoja nueva. Lo que se prueba, contra modelo766.py (escrito desde el spec):
#   A. hoy (173): la revelación, la cajita de horas de Hoy y el centro de «Debés en total» dan lo mismo, por la bienvenida real (onbStep 5 y onbFinish);
#   B. con U6 (S.hours = round(h × 52 ÷ 12) puesto a mano después de onbFinish, como lo dejaría U6): Hoy y el centro usan S.hours, y la revelación
#      candidata (deuda ÷ (salario ÷ S.hours)) da lo mismo; cada mutación de K5 contra el modelo;
#   C. Ajustes de hoy con horas raras y con lo que se escribe (lo que pasa hoy, para comparar con U6); horas null, 0 o faltantes al cargar;
#   D. la regla de 40 h: con el mismo dinero, 173 y 260 horas cambian la recomendación (hourly());
#   E. K2: «Cada mes» = «Te llega al mes» = Ajustes (7 ejemplos, con céntimos y 8 cifras); lo que guarda Ajustes con «1.234.567», «₡700,000», «15,5», «31» y 0;
#      el día 31 en noviembre y febrero (C13); el aguinaldo de otro año (C32); la frase del aguinaldo del borrador; «A {name}» contra «Me cayó plata extra»; money(−0).
# Uso: CHROME=... APP=/ruta/index.html python3 k2k5_horas_hoja.py
import asyncio, os, sys, json, re, random, threading, functools, shutil, tempfile
from fractions import Fraction as Fr
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import modelo766 as M

APP = os.path.abspath(os.environ['APP']); CARPETA = tempfile.mkdtemp(prefix='k25-')
shutil.copytree(os.path.dirname(APP), CARPETA, dirs_exist_ok=True); shutil.copyfile(APP, os.path.join(CARPETA, 'index.html'))
KEY = re.search(r"const KEY='([^']+)'", open(APP, encoding='utf8').read()).group(1)
class H(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
while True:
    port = random.randint(20000, 60000)
    try: srv = ThreadingHTTPServer(('127.0.0.1', port), functools.partial(H, directory=CARPETA)); break
    except OSError: continue
threading.Thread(target=srv.serve_forever, daemon=True).start(); BASE = f'http://127.0.0.1:{port}'
FALLAS = []
def falla(t): FALLAS.append(t); print('FALLA', t)

def estado(**k):
    s = {'lang': 'es', 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 650000, 'hours': 173, 'essentials': 300000, 'payday': 24, 'budget': 0,
         'method': 'snowball', 'planDone': True, 'debts': [], 'fund': {'balance': 0, 'monthly': 0, 'log': []}, 'yearly': [], 'aguinaldo': 0, 'payments': [], 'toured': True,
         'tips': {'today': True, 'debts': True, 'money': True, 'progress': True}}
    s.update(k); return s

async def abrir(b, st, cuando='2026-10-14T10:00:00-06:00'):
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica', reduced_motion='reduce'); pg = await ctx.new_page(); pg.errs = []
    pg.on('pageerror', lambda e: pg.errs.append(str(e)))
    await pg.clock.install(time=cuando); await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();if(v)localStorage.setItem(k,v)}", [KEY, json.dumps(st) if st else None]); await pg.goto(BASE + '/index.html'); await pg.wait_for_timeout(350)
    return ctx, pg

PARES = [(1000000, 650000), (12000000, 1450000), (10000000, 600000), (2345678.9, 452317.48), (999, 120000), (50000000, 300000), (7, 650000), (346000, 173000), (123456789, 987654.32)]
LEER_HORAS = """()=>{tab='today';render();const e=document.querySelector('#hoursCard [data-roll]'),hoy=e?+e.dataset.roll:null,txt=(document.querySelector('#hoursCard .num')||{}).textContent;
 shTotal();const m=(typeof RING==='object'&&RING&&RING.all&&RING.all.h||'').match(/([\\d,]+) h de trabajo/);closeSheet(true);
 return {hoy,txt,centro:m?+m[1].replace(/,/g,''):null,hours:S.hours,keys:Object.keys(S).sort().join(',')}}"""

async def parte_a(b):
    print('== A. hoy (173): revelación = Hoy = centro, por la bienvenida')
    for debt, sal in PARES:
        ctx, pg = await abrir(b, None)
        rv = await pg.evaluate(f"()=>{{onbData.name='';onbData.debt={debt};onbData.pay=1000;onbData.sal={sal};onbStep=5;render();const e=document.getElementById('revealNum');return {{roll:+e.dataset.roll,txt:e.textContent}}}}")
        await pg.click('[data-action=onb-finish]'); await pg.wait_for_timeout(200)
        if await pg.locator('#tourSkip').count(): await pg.click('#tourSkip'); await pg.wait_for_timeout(200)
        o = await pg.evaluate(LEER_HORAS); mod, _ = M.revelacion(debt, sal, 173)
        ok = rv['roll'] == o['hoy'] == o['centro'] == mod and rv['txt'] == f'{mod:,}'
        print(f'  deuda {debt} ingreso {sal}: revelación {rv["txt"]} · Hoy {o["txt"]} · centro {o["centro"]} · modelo {mod:,} · S.hours {o["hours"]}', 'ok' if ok else 'DISTINTO')
        if not ok: falla(f'A {debt}/{sal}: {rv} {o} modelo {mod}')
        if pg.errs: falla(f'A consola {pg.errs}')
        await ctx.close()

H_LISTA = ['1', '20', '37,5', '40', '48', '54', '60', '112']
MUT_SH = {'4,33': 'Math.round(h*4.33)', '4': 'Math.round(h*4)', '4,345': 'Math.round(h*4.345)', 'floor': 'Math.floor(h*52/12)', 'sin redondear': 'h*52/12', 'floor de lo escrito': 'Math.round(Math.floor(x)*52/12)'}

async def parte_b(b):
    print('== B. con U6: S.hours de la semana; Hoy y el centro con S.hours; la revelación candidata; mutaciones')
    ctx, pg = await abrir(b, None)
    atr = {k: [] for k in list(MUT_SH) + ['revelación con 173', 'onbFinish escribe 173']}; n = 0
    for debt, sal in PARES:
        for hs in H_LISTA:
            await pg.evaluate("()=>{try{localStorage.removeItem(KEY)}catch(e){}}")
            js = f"""()=>{{const x=numS('{hs}'),h=Math.round(x),SH=Math.round(h*52/12),debt={debt},sal={sal};
 onbData.name='';onbData.debt=debt;onbData.pay=1000;onbData.sal=sal;onbStep=5;render();onbFinish();const t=document.getElementById('tourSkip');if(t)t.click();
 const rev=SH>0?Math.round(debt/(sal/SH)):0,rev173=Math.round(debt/(sal/173));
 const leer=hh=>{{S.hours=hh;save();tab='today';render();const e=document.querySelector('#hoursCard [data-roll]');const hoy=e?+e.dataset.roll:null;shTotal();const m=(typeof RING==='object'&&RING&&RING.all&&RING.all.h||'').match(/([\\d,]+) h de trabajo/);closeSheet(true);return {{hoy,centro:m?+m[1].replace(/,/g,''):null}}}};
 const c=leer(SH),m173=leer(173),mut={{}};
 {''.join(f"mut[{json.dumps(k)}]=(()=>{{const hh={v};const r=leer(hh);return {{SH:hh,hoy:r.hoy,centro:r.centro,rev:hh>0?Math.round(debt/(sal/hh)):0}}}})();" for k, v in MUT_SH.items())}
 return {{x,h,SH,rev,rev173,c,m173,mut}}}}"""
            o = await pg.evaluate(js); n += 1
            SHm = M.horas_mes(hs.replace(',', '.')); mod, _ = M.revelacion(debt, sal, SHm)
            if o['SH'] != SHm: falla(f'B S.hours {hs}: página {o["SH"]} modelo {SHm}')
            if not (o['rev'] == o['c']['hoy'] == o['c']['centro'] == mod): falla(f'B {debt}/{sal}/{hs}: rev {o["rev"]} Hoy {o["c"]} modelo {mod}')
            if o['rev173'] != o['c']['hoy']: atr['revelación con 173'].append((debt, sal, hs))
            if o['m173']['hoy'] != o['rev']: atr['onbFinish escribe 173'].append((debt, sal, hs))
            for k, r in o['mut'].items():
                if r['SH'] != SHm: atr[k].append((debt, sal, hs, 'S.hours'))
                if r['hoy'] != mod: atr[k].append((debt, sal, hs, 'horas'))
    print(f'  {n} combinaciones (9 pares × 8 h); fallas de la candidata: {len([f for f in FALLAS if f.startswith("B")])}')
    for k, v in atr.items():
        pant = [x for x in v if len(x) == 3 or x[3] == 'horas']; shs = [x for x in v if len(x) == 4 and x[3] == 'S.hours']
        hs = lambda l: sorted({x[2] for x in l}, key=lambda s: float(s.replace(',', '.')))
        print(f'  mutación {k}: se ve en {len(v)} de {n}' + (f' · S.hours distinto en h {hs(shs)}' if shs else '') + (f' · horas de pantalla distintas en {len(pant)} (h {hs(pant)})' if pant else ' · las horas de pantalla no cambian') + ('' if v else ' — NO SE VE'))
    if pg.errs: falla(f'B consola {pg.errs[:3]}')
    await ctx.close()

async def parte_f(b):
    print('== F. prueba 1 de U6: los 112 valores de h en la página, la candidata y cada mutación contra el modelo; la ida y vuelta de Ajustes')
    ctx, pg = await abrir(b, estado())
    js = "()=>{const r=[];for(let h=1;h<=112;h++){const x=h,c=Math.round(h*52/12),m={};" + ''.join(f"m[{json.dumps(k)}]={v};" for k, v in MUT_SH.items() if k != 'floor de lo escrito') + "r.push({h,c,vuelta:Math.round(c*12/52),m});}return r}"
    o = await pg.evaluate(js); malos = []; atr = {}
    for r in o:
        mod = M.horas_mes(r['h'])
        if r['c'] != mod or r['vuelta'] != r['h'] or M.horas_semana(mod) != r['h']: malos.append(r)
        for k, v in r['m'].items():
            if v != mod: atr.setdefault(k, []).append(r['h'])
    print(f'  candidata: {112 - len(malos)} de 112 iguales al modelo y con la ida y vuelta exacta' + (f'; distintos: {malos[:5]}' if malos else ''))
    if malos: falla(f'F candidata {malos[:5]}')
    for k in MUT_SH:
        if k == 'floor de lo escrito': continue
        l = atr.get(k, []); print(f'  mutación {k}: distinta en {len(l)} de 112 · primeros h {l[:12]}')
    fijos = sorted({mod for mod in (M.horas_mes(h) for h in range(1, 113))})
    print(f'  valores de S.hours que no cambian al guardar sin tocar (puntos fijos): {len(fijos)}; 170 está: {170 in fijos}; 173 está: {173 in fijos}')
    no_fijos = [v for v in range(4, 486) if M.jround(Fr(M.horas_semana(v) * 52, 12)) != v]
    print(f'  de 4 a 485, los que «Ajustes guarda siempre» cambiaría: {len(no_fijos)} (por ejemplo {no_fijos[:8]})')
    await ctx.close()

async def parte_c(b):
    print('== C. Ajustes de hoy (horas al mes) y horas raras al cargar')
    for hv in (170, 173, 2, 40, 1000, 0.4, None, 'falta', 0, -5, 'abc'):
        st = estado(); st['debts'] = [dict(id='d1', name='Visa', type='card', balance=500000, apr=36, min=20000, due=5, ins=0)]; st['budget'] = 40000
        if hv == 'falta': st.pop('hours')
        else: st['hours'] = hv
        ctx, pg = await abrir(b, st)
        o = await pg.evaluate("""()=>{const r={cargado:S.hours===undefined?'undefined':S.hours,onboarded:!!S.onboarded,fila:setVal('hrs')};tab='today';render();
          const e=document.querySelector('#hoursCard .num');r.hoy=e?e.textContent.trim():null;
          shSetField('hrs');const f=document.getElementById('sHrs');r.campo=f?f.value:null;
          const b=document.querySelector('[data-action=set-save][data-k=hrs]');if(b)b.click();r.sin_tocar=S.hours===undefined?'undefined':S.hours;return r}""")
        u6 = None if not isinstance(o['cargado'], (int, float)) else M.horas_semana(o['cargado'])
        print(f'  guardado {hv!r}: al cargar {o["cargado"]!r} · fila de Ajustes {o["fila"]!r} · campo {o["campo"]!r} · Hoy {o["hoy"]!r} · guardar sin tocar → {o["sin_tocar"]!r} · con U6 la fila diría {u6!r}')
        if o['sin_tocar'] != o['cargado']: falla(f'C guardar sin tocar cambió {hv!r}: {o}')
        await ctx.close()
    ctx, pg = await abrir(b, estado())
    for txt in ('', '0', '0,4', '37,5', '113', '-5', '48', '40 horas', 'abc'):
        o = await pg.evaluate(f"""()=>{{S.hours=170;save();shSetField('hrs');const f=document.getElementById('sHrs');f.value={json.dumps(txt)};f.dispatchEvent(new Event('input',{{bubbles:true}}));
          document.querySelector('[data-action=set-save][data-k=hrs]').click();return S.hours}}""")
        x = Fr(str(await pg.evaluate(f"()=>numS({json.dumps(txt)})"))); h = M.jround(x)
        u6 = 173 if x == 0 else (M.horas_mes(x) if 1 <= h <= 112 else 'no guarda')
        print(f'  escribir {txt!r} en Ajustes: hoy guarda {o!r} (al mes) · num() lee {x} · con U6 (semana) guardaría {u6!r}' + ('  ← «0» después de redondear: ¿173 o «no guarda»?' if x != 0 and h == 0 else ''))
    await ctx.close()

async def parte_d(b):
    print('== D. la regla de 40 h (Armá tu plan) con el mismo dinero y otras horas')
    debts = [dict(id='d1', name='Visa', type='card', balance=900000, apr=48, min=30000, due=5, ins=0), dict(id='d2', name='Moto', type='loan', balance=300000, apr=12, min=25000, due=15, ins=0)]
    st = estado(planDone=False, budget=90000, debts=debts)
    ctx, pg = await abrir(b, st)
    diff = await pg.evaluate("()=>{const W=S.debts.map(d=>({...d}));return simulate(W,S.budget,'snowball').interest-simulate(W,S.budget,'avalanche').interest}")
    await ctx.close()
    sal = round(diff * 173 / 30)                                    # con 173 h: unas 30 h de diferencia (menos de 40); con 260 h: unas 45
    for hh in (173, 260, 87):
        st2 = dict(st, salary=sal, hours=hh); ctx, pg = await abrir(b, st2)
        o = await pg.evaluate("()=>{closeSheet(true);wiz=null;wizOpen();for(let k=0;k<12&&wiz&&wiz.step<4;k++){const s=wiz.step;wizNext();if(!wiz||wiz.step===s)break;}return {step:wiz&&wiz.step,pick:wiz&&wiz.pick,dh:Math.round((" + str(diff) + ")/hourly())}}")
        esperado = 'avalanche' if M.jround(Fr(str(diff)) / (Fr(sal) / hh)) >= 40 else 'snowball'
        print(f'  ahorro de la avalancha ₡{diff:,.0f}, ingreso ₡{sal:,}, S.hours {hh}: {o["dh"]} h → la app elige {o["pick"]} (modelo: {esperado}; paso {o["step"]})')
        if o['pick'] != esperado: falla(f'D {hh}: {o} modelo {esperado}')
        await ctx.close()

async def parte_e(b):
    print('== E. K2: la hoja del ingreso')
    ctx, pg = await abrir(b, estado())
    o = await pg.evaluate("""()=>{const r=[];for(const k of DEMOS){const d=demoData(k);Object.assign(S,d,{onboarded:true,toured:true});save();tab='savings';render();
        const e=document.querySelector('#payOrder [data-f="sSal"] .amt');r.push({k,sal:S.salary,mes:e?e.textContent.trim():null,ajustes:setVal('sal'),money:money(S.salary),inc:money(monthParts().inc)});}
      for(const v of [452317.48,12345678.9,99999999.5,0.5]){S.salary=v;save();tab='savings';render();const e=document.querySelector('#payOrder [data-f="sSal"] .amt');r.push({k:String(v),sal:v,mes:e?e.textContent.trim():null,ajustes:setVal('sal'),money:money(v),inc:money(monthParts().inc)});}
      return r}""")
    for r in o:
        mod = '₡' + f'{M.jround(Fr(str(r["sal"]))):,}'
        ok = r['mes'] == r['ajustes'] == r['money'] == r['inc'] == mod
        print(f'  {r["k"]}: «Te llega al mes» {r["mes"]} · Ajustes {r["ajustes"]} · modelo {mod}', 'ok' if ok else 'DISTINTO')
        if not ok: falla(f'E cada mes {r}')
    for campo, k in (('sSal', 'sal'), ('sPay', 'pay')):
        for txt in ('1.234.567', '₡700,000', '15,5', '31', '0', '-5'):
            v = await pg.evaluate(f"""()=>{{S.salary=650000;S.payday=24;save();shSetField('{k}');const f=document.getElementById('{campo}');f.value={json.dumps(txt)};f.dispatchEvent(new Event('input',{{bubbles:true}}));
              document.querySelector('[data-action=set-save][data-k={k}]').click();return {{salary:S.salary,payday:S.payday}}}}""")
            print(f'  Ajustes {k} {txt!r} → salary {v["salary"]!r}, payday {v["payday"]!r}')
    await ctx.close()
    for cuando, nombre in (('2026-11-10T10:00:00-06:00', 'noviembre'), ('2027-02-10T10:00:00-06:00', 'febrero')):
        ctx, pg = await abrir(b, estado(payday=31), cuando)
        o = await pg.evaluate("()=>{tab='savings';render();const e=document.querySelector('#mnDays');return {ajustes:setVal('pay'),cajita:e?e.innerText.replace(/\\s+/g,' '):null,next:localISO(paydays().next)}}")
        print(f'  día 31 en {nombre}: Ajustes {o["ajustes"]!r} · Tu plata {o["cajita"]!r} · paydays().next {o["next"]}')
        await ctx.close()
    # C32: el aguinaldo de otro año
    st = estado(aguinaldo=650000, aguiYear=2026, essentials=300000, debts=[dict(id='d1', name='Visa', type='card', balance=500000, apr=36, min=20000, due=5, ins=0)], budget=40000)
    ctx, pg = await abrir(b, st, '2027-10-14T10:00:00-06:00')
    o = await pg.evaluate("()=>{shSetField('sal');const f=document.getElementById('agui'),p=document.getElementById('aguiPlan');return {anio:S.aguiYear,campo:f?f.value:null,plan:p?p.textContent:null}}")
    print(f'  aguinaldo guardado en 2026, hoy 14 oct 2027: aguiYear {o["anio"]} · campo {o["campo"]!r} · sugerencia {o["plan"][:90]!r}')
    await ctx.close()
    # la frase del aguinaldo del borrador y money(−0)
    st = estado(aguinaldo=100000, aguiYear=2026, essentials=800000, debts=[dict(id='d1', name='Visa', type='card', balance=10000.5, apr=36, min=5000, due=5, ins=0)], budget=20000)
    ctx, pg = await abrir(b, st)
    o = await pg.evaluate("()=>({plan:aguiPlanText().replace(/<[^>]+>/g,''),m0:money(-0),m04:money(-0.4),m05:money(-0.5),m1:money(-1),m15:money(-1.5)})")
    print(f'  aguinaldo ₡100,000, lo básico ₡800,000, meta ₡10,000.50: {o["plan"]!r}')
    print(f'  money(−0) {o["m0"]!r} · money(−0,4) {o["m04"]!r} · money(−0,5) {o["m05"]!r} · money(−1) {o["m1"]!r} · money(−1,5) {o["m15"]!r}')
    h = M.agui_hoy(100000, 0, 800000, '10000.50')
    esperado = f'Con ₡{h["ag"]:,}, te sugiero: ₡{h["fondo"]:,} a tu ahorro, ₡{h["meta"]:,} a Visa, y ₡{h["vos"]:,} para vos.'
    if not o['plan'].startswith(esperado): falla(f'E aguinaldo: {o["plan"]!r} modelo {esperado!r}')
    await ctx.close()
    # «A {name}» (targetDebt) contra «Me cayó plata extra» (extraTarget()||targetDebt()) y «Lo de más va a»
    rng = random.Random(766); dif = []; dtg = []; dlm = []; n = 0
    casos = [dict(debts=[dict(id='d1', name='Visa', type='card', balance=30000, apr=24, min=5000, due=5, ins=0), dict(id='d2', name='Banco', type='loan', balance=500000, apr=24, min=20000, due=15, ins=0)], budget=60000, method='snowball')]
    for _ in range(60):
        k = rng.choice([2, 3]); ds = []
        for i in range(k):
            bal = rng.choice([rng.randint(5, 60) * 1000, rng.randint(100, 900) * 1000]); ds.append(dict(id=f'd{i}', name=['Visa', 'Banco', 'Moto'][i], type=rng.choice(['card', 'loan']), balance=bal, apr=rng.choice([0, 18, 24, 36]), min=max(5000, round(bal * .05 / 1000) * 1000), due=rng.choice([5, 15, 25]), ins=0))
        casos.append(dict(debts=ds, budget=sum(d['min'] for d in ds) + rng.choice([0, 10000, 40000, 120000]), method=rng.choice(['snowball', 'avalanche'])))
    ctx, pg = await abrir(b, estado())
    for c in casos:
        o = await pg.evaluate("""(c)=>{S.debts=c.debts;S.budget=c.budget;S.method=c.method;S.aguinaldo=650000;S.aguiYear=2026;S.payments=[];save();
          const tg=targetDebt(),live=S.debts.filter(d=>d.balance>.005),ex=extraTarget()||targetDebt()||live.find(liveName)||live[0];
          const m=aguiPlanText().replace(/<[^>]+>/g,'').match(/a tu ahorro, [^ ]+ a (.+?), y /);tab='debts';render();const pc=document.querySelector('#planCard'),t=pc?pc.innerText.replace(/\\s+/g,' '):'';const lm=t.match(/Lo de más va a ([^.·]+?)(?:\\.|·| \\()/);
          return {tg:tg?tg.name:null,extra:ex?ex.name:null,agui:m?m[1]:null,lomas:lm?lm[1].trim():null}}""", c)
        n += 1
        if o['agui'] != o['extra']: dif.append((c['budget'], c['method'], [(d['name'], d['balance'], d['min']) for d in c['debts']], o))
        if o['agui'] != o['tg']: dtg.append(o)
        if o['lomas'] and not o['lomas'].startswith(o['agui'] or '#'): dlm.append(o)
    print(f'  «A {{name}}» del aguinaldo contra «Me cayó plata extra»: distintos en {len(dif)} de {n} estados · contra targetDebt(): {len(dtg)} · contra el primer nombre de «Lo de más va a» (cuando sale): {len(dlm)}')
    for d in dif[:4]: print('    ', d)
    await ctx.close()

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        PARTES = os.environ.get('PARTES', 'abcdef')
        for k, f in zip('abcdef', (parte_a, parte_b, parte_c, parte_d, parte_e, parte_f)):
            if k in PARTES: await f(b)
        await b.close()
    print('FALLAS', len(FALLAS))
    for f in FALLAS[:40]: print('  ', f[:400])

asyncio.run(main())
