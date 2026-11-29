"""K104 (spec 116-Q56, arreglo del 29 nov): el pago de la bienvenida que se reparte con «¿A qué deuda fue?» y después ₡5,000,000 de más.
Copiada de los casos del revisor independiente de Revisión 2 (29 nov, /mnt/project-files/revision/2026-11-29-v8-k104-k105/revisor/caso_d1.py
y caso_d1b.py, md5 3ec090b2 y 80037e40); solo cambian la ruta de los ayudantes, el Chromium (CHROME), el mutante y el final con assert.
Casos: d1_primera (control: ₡5,000,000 en el paso 2 antes de la pregunta), d1_wmore5, d1_paso2_vuelta y d1_una. Los q54 no van:
la sección 4 de ese informe espera el voto de Wil (después de la beta, 29 nov 08:12:40Z).
Lo esperado sale de 116-Q56/Q57 (6bu.9): si salió el aviso, el paso 5 y Tu plan dicen «este mes» y cada fila queda en cero; y lo guardado es lo más chico.
Uso: APPDIR=<carpeta app> SOLO=caso python3 v7116/k104_d1.py. MUTANTE=1 corre con window.__v8K104=false (lo de antes) y tiene que fallar
en d1_wmore5, d1_paso2_vuelta y d1_una. Falla con 243c048f (sin el arreglo) en esos tres.
"""
import asyncio, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _c116 as C  # noqa
import _campos as K  # noqa
from playwright.async_api import async_playwright

AVISO = 'Con ese monto pagás todas tus deudas de una vez.'
TU_PLAN = 'Terminás todo este mes.'
PASO5 = 'Terminás nov. 2026 este mes'
RELOJ = '2026-11-13T10:00:00-06:00'
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]


def est_d1(P=30000, fecha='2026-11-03'):
    ds = [C.deuda('o', 'Todas mis deudas', 'loan', 1090000, 56000, 15, apr=20, onb=True),
          C.deuda('a', 'Tarjeta Roja', 'card', 400000, 20000, 5, apr=36),
          C.deuda('b', 'Préstamo del banco', 'loan', 720000, 36000, 20, apr=24, ins=5000)]
    e = C.estado(ds, [dict(C.pago('x1', 'o', fecha, P, interest=0), pre=1)], budget=56000, salary=1500000)
    e['planDone'] = False
    return e


def est_nuevo():
    ds = [C.deuda('o', 'Todas mis deudas', 'loan', 1120000, 56000, 15, apr=20, onb=True)]
    e = C.estado(ds, [], budget=56000, salary=1500000)
    e['planDone'] = False
    return e


DIAG = """()=>{if(!wiz)return null;const W=wizAll(),m=wizMins(W),o={to:wizTo()};const D=d1State(W,wiz.budget);
 const en=X=>endsNow(W,X,wiz.method||S.method||'snowball',o);
 return {step:wiz.step,budget:wiz.budget,more:wiz.more,preTo:wiz.preTo||null,wizTo:wizTo(),mode:D.mode,R:D.R,P:D.P,mins:m,
   ends_al_guardado:en(wiz.budget),ends_menos1:en(wiz.budget-1),
   owed_con_to:owedAll(X=>endsNow(W,X,wiz.method||'snowball',o),m+5e6,W),
   owed_sin_to:owedAll(X=>endsNow(W,X,wiz.method||'snowball',{to:null}),m+5e6,W),
   owed_to_a:owedAll(X=>endsNow(W,X,wiz.method||'snowball',{to:'a'}),m+5e6,W)}}"""

DIAG_S = """()=>{const m=mins();const B=monthBase(S.debts),I=recInt(S.debts);
 return {budget:S.budget,mins:m,method:S.method,ends_guardado:endsNow(S.debts,S.budget,S.method),ends_menos1:endsNow(S.debts,S.budget-1,S.method),
   owed_ahora:owedAll(x=>endsNow(S.debts,x,S.method),m+5e6,B,I),
   pre:S.payments.filter(p=>p.pre).map(p=>({id:p.id,to:p.to||null,total:p.total})),antes:S.payments.filter(p=>p.antes).map(p=>({debt:p.debt,total:p.total,interest:p.interest,date:p.date})),
   debts:S.debts.map(d=>({id:d.id,n:d.name,bal:d.balance,onb:!!d.onb})),
   mp:monthPayments().map(x=>({n:x.d.name,gone:!!x.d.gone,amount:x.amount,part:x.part,clears:!!x.clears,paid:!!x.paid,saldo:x.d.balance}))}}"""


async def paso5_texto(pg):
    w = C.norm(await pg.evaluate("()=>{const w=document.querySelector('.wiz');return w?w.innerText:''}"))
    i = w.find('Terminás')
    return w[i:i + 70] if i >= 0 else None


async def avanzar(pg, hasta=5, contestar='a'):
    """«Siguiente» hasta el paso `hasta`; contesta «¿A qué deuda fue?» con la deuda `contestar`. Devuelve lo que pasó en el camino."""
    vio = []
    for _ in range(14):
        st = await pg.evaluate("()=>wiz&&wiz.step")
        if await pg.locator('#view [data-action=wiz-pre]').count():
            vio.append('pregunta_a_que_deuda')
            await pg.locator(f'#view [data-action=wiz-pre][data-id={contestar}]').first.click(); await C.esperar(pg, 600)
            continue
        if st == hasta and await pg.locator('#view [data-action=wiz-finish]').count():
            return vio
        if st == hasta and hasta != 5:
            return vio
        if st == 4 and await pg.locator('.wiz [data-action=wiz-choose]').count():
            await pg.locator('.wiz [data-action=wiz-choose]').first.click(); await C.esperar(pg, 500); continue
        nx = pg.locator('.wiz [data-action=wiz-next]')
        if not await nx.count():
            vio.append(f'sin_siguiente_en_{st}'); return vio
        await nx.first.click(); await C.esperar(pg, 500)
    vio.append('no_llego'); return vio


async def leer_tu_plan(pg):
    await C.ir(pg, 'debts')
    en_cero, filas, fuente = await C.filas_cuanto_va(pg)
    v = C.norm(await pg.evaluate("()=>document.getElementById('view').innerText"))
    i = v.find('Terminás')
    return {'tu_plan_este_mes': TU_PLAN in v, 'tu_plan': v[i:i + 60] if i >= 0 else None, 'filas_en_cero': en_cero, 'fuente': fuente, 'filas': filas}


async def d1_wmore5(b, P=30000, contestar='a'):
    R = {}
    ctx, pg, errs = await C.abrir(b, est_d1(P), reloj=RELOJ)
    await K.ev(pg, "()=>{closeSheet(true);wiz=null;wizOpen()}", 600)
    R['camino'] = await avanzar(pg, 5, contestar)
    R['antes_5M'] = {'diag': await pg.evaluate(DIAG), 'paso5': await paso5_texto(pg)}
    t0 = await C.ahora(pg)
    await K.clic(pg, '.wiz [data-action=wiz-more5]', 400)
    await pg.fill('#wMore5', '5,000,000'); await pg.press('#wMore5', 'Enter'); await C.esperar(pg, 700)
    R['aviso'] = AVISO in ' '.join(await C.toasts(pg, t0))
    R['despues_5M'] = {'diag': await pg.evaluate(DIAG), 'paso5': await paso5_texto(pg)}
    R['paso5_este_mes'] = R['despues_5M']['paso5'] is not None and PASO5 in R['despues_5M']['paso5']
    if await pg.locator('#view [data-action=wiz-pre]').count():
        R['pregunta_otra_vez'] = True
    await K.clic(pg, '.wiz [data-action=wiz-finish]', 1000)
    R['q54_hoja'] = await pg.evaluate("()=>!!document.getElementById('q54Save')")
    if R['q54_hoja']:
        await K.ev(pg, "()=>closeSheet(true)", 500)
    R['tu_plan'] = await leer_tu_plan(pg)
    R['S'] = await pg.evaluate(DIAG_S)
    R['errores'] = errs
    await ctx.close()
    R['ok_si_avisa_paso5_este_mes'] = (not R['aviso']) or R['paso5_este_mes']
    R['ok_si_avisa_tu_plan_este_mes'] = (not R['aviso']) or (R['tu_plan']['tu_plan_este_mes'] and R['tu_plan']['filas_en_cero'])
    R['ok_guardado_es_lo_mas_chico'] = R['S']['owed_ahora'] is None or abs(R['S']['owed_ahora'] - R['S']['budget']) < .005
    return R


async def d1_paso2_vuelta(b, P=30000, contestar='a'):
    """Llega al paso 5 (contesta la pregunta), vuelve al paso 2 con «Atrás» y escribe 5,000,000 en wBudget."""
    R = {}
    ctx, pg, errs = await C.abrir(b, est_d1(P), reloj=RELOJ)
    await K.ev(pg, "()=>{closeSheet(true);wiz=null;wizOpen()}", 600)
    R['camino'] = await avanzar(pg, 5, contestar)
    R['antes_5M'] = {'diag': await pg.evaluate(DIAG), 'paso5': await paso5_texto(pg)}
    for _ in range(5):
        st = await pg.evaluate("()=>wiz&&wiz.step")
        if st == 2:
            break
        await K.ev(pg, "()=>wizBack()", 500)
    R['en_paso'] = await pg.evaluate("()=>wiz&&wiz.step")
    await pg.fill('#wBudget', '5,000,000'); await C.esperar(pg, 400)
    r = C.norm(await pg.evaluate("()=>{const r=document.getElementById('wBudgetR');return r?r.innerText:''}"))
    R['aviso'] = AVISO in r
    await K.clic(pg, '.wiz [data-action=wiz-next]', 500)
    R['camino2'] = await avanzar(pg, 5, contestar)
    R['despues_5M'] = {'diag': await pg.evaluate(DIAG), 'paso5': await paso5_texto(pg)}
    R['paso5_este_mes'] = R['despues_5M']['paso5'] is not None and PASO5 in R['despues_5M']['paso5']
    await K.clic(pg, '.wiz [data-action=wiz-finish]', 1000)
    if await pg.evaluate("()=>!!document.getElementById('q54Save')"):
        await K.ev(pg, "()=>closeSheet(true)", 500)
    R['tu_plan'] = await leer_tu_plan(pg)
    R['S'] = await pg.evaluate(DIAG_S)
    R['errores'] = errs
    await ctx.close()
    R['ok_si_avisa_paso5_este_mes'] = (not R['aviso']) or R['paso5_este_mes']
    R['ok_si_avisa_tu_plan_este_mes'] = (not R['aviso']) or (R['tu_plan']['tu_plan_este_mes'] and R['tu_plan']['filas_en_cero'])
    R['ok_guardado_es_lo_mas_chico'] = R['S']['owed_ahora'] is None or abs(R['S']['owed_ahora'] - R['S']['budget']) < .005
    return R


async def d1_primera(b, P=30000, contestar='a'):
    """Control: 5,000,000 en el paso 2 la primera vez (sin pregunta todavía)."""
    R = {}
    ctx, pg, errs = await C.abrir(b, est_d1(P), reloj=RELOJ)
    await K.ev(pg, "()=>{closeSheet(true);wiz=null;wizOpen()}", 600)
    R['camino'] = await avanzar(pg, 2)
    R['en_paso'] = await pg.evaluate("()=>wiz&&wiz.step")
    await pg.fill('#wBudget', '5,000,000'); await C.esperar(pg, 400)
    r = C.norm(await pg.evaluate("()=>{const r=document.getElementById('wBudgetR');return r?r.innerText:''}"))
    R['aviso'] = AVISO in r
    R['diag_paso2'] = await pg.evaluate(DIAG)
    await K.clic(pg, '.wiz [data-action=wiz-next]', 500)
    R['camino2'] = await avanzar(pg, 5, contestar)
    R['despues_5M'] = {'diag': await pg.evaluate(DIAG), 'paso5': await paso5_texto(pg)}
    R['paso5_este_mes'] = R['despues_5M']['paso5'] is not None and PASO5 in R['despues_5M']['paso5']
    await K.clic(pg, '.wiz [data-action=wiz-finish]', 1000)
    if await pg.evaluate("()=>!!document.getElementById('q54Save')"):
        await K.ev(pg, "()=>closeSheet(true)", 500)
    R['tu_plan'] = await leer_tu_plan(pg)
    R['S'] = await pg.evaluate(DIAG_S)
    R['errores'] = errs
    await ctx.close()
    R['ok_si_avisa_paso5_este_mes'] = (not R['aviso']) or R['paso5_este_mes']
    R['ok_si_avisa_tu_plan_este_mes'] = (not R['aviso']) or (R['tu_plan']['tu_plan_este_mes'] and R['tu_plan']['filas_en_cero'])
    R['ok_guardado_es_lo_mas_chico'] = R['S']['owed_ahora'] is None or abs(R['S']['owed_ahora'] - R['S']['budget']) < .005
    return R


async def agregar(pg, tipo, nombre, saldo, tasa, minimo, dia, poliza=None):
    await K.clic(pg, f'#wType [data-v={tipo}]', 250)
    await pg.fill('#wName', nombre)
    await pg.fill('#wBal', saldo); await pg.fill('#wApr', tasa); await pg.fill('#wMin', minimo)
    if poliza is not None and await pg.locator('#wIns').count():
        await pg.fill('#wIns', poliza)
    await K.poner(pg, '#wDue', dia)
    await K.clic(pg, '.wiz [data-action=wiz-add]', 500)


async def q54(b, marcar=True):
    R = {}
    ctx, pg, errs = await C.abrir(b, est_nuevo(), reloj=RELOJ)
    await K.ev(pg, "()=>{closeSheet(true);wiz=null;wizOpen()}", 600)
    await K.clic(pg, '.wiz [data-action=wiz-next]', 500)   # paso 0 → 1
    await agregar(pg, 'card', 'Tarjeta Roja', '400,000', '36', '20,000', '5')
    await agregar(pg, 'loan', 'Préstamo del banco', '720,000', '24', '36,000', '20', '5,000')
    R['wiz_debts'] = await pg.evaluate("()=>wiz.debts.map(d=>[d.name,d.balance,d.apr,d.min,d.ins,d.due])")
    await K.clic(pg, '.wiz [data-action=wiz-next]', 500)   # paso 1 → 2
    R['en_paso'] = await pg.evaluate("()=>wiz&&wiz.step")
    await pg.fill('#wBudget', '5,000,000'); await C.esperar(pg, 400)
    r = C.norm(await pg.evaluate("()=>{const r=document.getElementById('wBudgetR');return r?r.innerText:''}"))
    R['aviso'] = AVISO in r
    await K.clic(pg, '.wiz [data-action=wiz-next]', 500)
    R['camino'] = await avanzar(pg, 5)
    R['paso5'] = await paso5_texto(pg)
    R['diag_paso5'] = await pg.evaluate(DIAG)
    await K.clic(pg, '.wiz [data-action=wiz-finish]', 1000)
    R['q54_hoja'] = await pg.evaluate("()=>!!document.getElementById('q54Save')")
    R['q54_filas'] = await pg.evaluate("()=>[...document.querySelectorAll('[data-q54]')].map(x=>x.dataset.q54)")
    R['antes_de_marcar'] = {'tu': None, 'S': await pg.evaluate(DIAG_S)}
    if R['q54_hoja'] and marcar:
        await pg.locator('[data-q54]').first.check(); await C.esperar(pg, 200)
        await pg.click('#q54Save'); await C.esperar(pg, 900)
    elif R['q54_hoja']:
        await K.ev(pg, "()=>closeSheet(true)", 500)
    R['tu_plan'] = await leer_tu_plan(pg)
    R['S'] = await pg.evaluate(DIAG_S)
    R['errores'] = errs
    await ctx.close()
    R['ok_si_avisa_tu_plan_este_mes'] = (not R['aviso']) or (R['tu_plan']['tu_plan_este_mes'] and R['tu_plan']['filas_en_cero'])
    R['ok_guardado_es_lo_mas_chico'] = R['S']['owed_ahora'] is None or abs(R['S']['owed_ahora'] - R['S']['budget']) < .005
    return R


CASOS = {
    'd1_primera': d1_primera,
    'd1_wmore5': d1_wmore5,
    'd1_paso2_vuelta': d1_paso2_vuelta,
    'q54_marcada': lambda b: q54(b, True),
    'q54_sin_marcar': lambda b: q54(b, False),
}


FALLAN = []


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get('CHROME') or None)
        for n, f in CASOS.items():
            if SOLO and n not in SOLO:
                continue
            try:
                R = await f(b)
            except Exception as ex:
                import traceback
                R = {'excepcion': repr(ex)[:500], 'traza': traceback.format_exc()[-1500:]}
            print(json.dumps({'caso': n, 'app': C.APPDIR, **R}, ensure_ascii=False, default=str)); sys.stdout.flush()
            malos = [k for k, v in R.items() if k.startswith('ok_') and v is not True]
            if 'excepcion' in R or R.get('errores') or not any(k.startswith('ok_') for k in R):
                malos.append('excepcion_o_errores')
            if malos:
                FALLAN.append([n, malos])
        await b.close()
    print(json.dumps({'resumen': 'v7116/k104_d1.py', 'fallan': FALLAN}, ensure_ascii=False))
    assert not FALLAN, 'k104_d1 falla: ' + json.dumps(FALLAN, ensure_ascii=False)



def est_d1_una(P=20000, fecha='2026-11-03'):
    ds = [C.deuda('o', 'Todas mis deudas', 'loan', 700000, 36000, 15, apr=20, onb=True),
          C.deuda('b', 'Préstamo del banco', 'loan', 720000, 36000, 20, apr=24, ins=5000)]
    e = C.estado(ds, [dict(C.pago('x1', 'o', fecha, P, interest=0), pre=1)], budget=36000, salary=1500000)
    e['planDone'] = False
    return e

async def d1_una(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, est_d1_una(), reloj=RELOJ)
    await K.ev(pg, "()=>{closeSheet(true);wiz=null;wizOpen()}", 600)
    R['camino'] = await avanzar(pg, 5, 'b')
    R['antes_5M'] = {'diag': await pg.evaluate(DIAG.replace("{to:'a'}","{to:'b'}")), 'paso5': await paso5_texto(pg)}
    t0 = await C.ahora(pg)
    await K.clic(pg, '.wiz [data-action=wiz-more5]', 400)
    await pg.fill('#wMore5', '5,000,000'); await pg.press('#wMore5', 'Enter'); await C.esperar(pg, 700)
    R['aviso'] = AVISO in ' '.join(await C.toasts(pg, t0))
    R['despues_5M'] = {'diag': await pg.evaluate(DIAG.replace("{to:'a'}","{to:'b'}")), 'paso5': await paso5_texto(pg)}
    R['paso5_este_mes'] = R['despues_5M']['paso5'] is not None and PASO5 in R['despues_5M']['paso5']
    await K.clic(pg, '.wiz [data-action=wiz-finish]', 1000)
    if await pg.evaluate("()=>!!document.getElementById('q54Save')"):
        await K.ev(pg, "()=>closeSheet(true)", 500)
    R['tu_plan'] = await leer_tu_plan(pg)
    R['S'] = await pg.evaluate(DIAG_S)
    R['errores'] = errs
    await ctx.close()
    R['ok_si_avisa_paso5_este_mes'] = (not R['aviso']) or R['paso5_este_mes']
    R['ok_si_avisa_tu_plan_este_mes'] = (not R['aviso']) or (R['tu_plan']['tu_plan_este_mes'] and R['tu_plan']['filas_en_cero'])
    R['ok_guardado_es_lo_mas_chico'] = R['S']['owed_ahora'] is None or abs(R['S']['owed_ahora'] - R['S']['budget']) < .005
    return R

CASOS = {'d1_primera': d1_primera, 'd1_wmore5': d1_wmore5, 'd1_paso2_vuelta': d1_paso2_vuelta, 'd1_una': d1_una}
if os.environ.get('MUTANTE') == '1':
    _abrir = C.abrir

    async def _abrir_mut(*a, **k):
        k['init'] = tuple(k.get('init') or ()) + ('window.__v8K104=false',)
        return await _abrir(*a, **k)
    C.abrir = _abrir_mut
asyncio.run(main())
