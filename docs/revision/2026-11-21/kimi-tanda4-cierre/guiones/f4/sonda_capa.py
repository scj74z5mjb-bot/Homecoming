# Sonda propia del revisor (no es código de Kimi). Corre la app de Homecoming en f368f892 (misma capa 26 byte a byte que jubilant-fishstick ea18bea).
# Mide: (E0) si performance.now avanza con clock.install; (E1/E2) si dos guardados seguidos con las esperas viejas pierden el 2.º;
# (E3) el guion de depurar_guardado.py: ¿la capa descarta o sale «¿Pagaste todo?»? y qué pasa al cerrar; (E4) si la confirmación nueva puede fallar;
# (E5) el caso 25 con las esperas nuevas: saldos y fechas.
import asyncio, json, os, sys, functools, threading, random
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright

APPDIR = sys.argv[1]
CHROME = '<chrome>'
KEY = 'homecoming.v7.proto'
class H(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
while True:
    port = random.randint(20000, 60000)
    try: srv = ThreadingHTTPServer(('127.0.0.1', port), functools.partial(H, directory=APPDIR)); break
    except OSError: continue
threading.Thread(target=srv.serve_forever, daemon=True).start(); BASE = f'http://127.0.0.1:{port}'

def estado(debts, pays, bud, met, lang='es'):
    return {'lang': lang, 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 900000, 'hours': 173, 'essentials': 400000, 'payday': 30, 'budget': bud, 'method': met,
            'planDone': True, 'debts': debts, 'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'aguinaldo': 0, 'payments': pays, 'toured': True, 'tips': {'today': True, 'debts': True, 'money': True, 'progress': True}}

C25 = dict(ds=[dict(id='d0', onb=False, name='Tarjeta Roja', type='card', balance=587000, apr=36.48, min=18000, due=15, ins=0),
               dict(id='d1', onb=False, name='Banco Azul', type='card', balance=291000, apr=36.48, min=9000, due=15, ins=0),
               dict(id='d2', onb=False, name='Moto Verde', type='card', balance=172000, apr=36, min=17000, due=15, ins=0)], bud=44000, met='avalanche')
C1 = dict(ds=[dict(id='d0', onb=False, name='Tarjeta Roja', type='card', balance=56000, apr=36.48, min=6000.45, due=15, ins=0),
              dict(id='d1', onb=False, name='Banco Azul', type='loan', balance=251000, apr=30, min=25000.45, due=15, ins=0)], bud=151002, met='snowball')

# registro de toques: uno en window (captura) ANTES de la app y otro en document (solo los que la capa deja pasar)
LOG = """(()=>{window.__toques=[];addEventListener('click',e=>{const b=e.target&&e.target.closest&&e.target.closest('[data-action]');if(b)window.__toques.push({a:b.dataset.action,t:Math.round(performance.now()),pasa:false})},true);
document.addEventListener('click',e=>{const b=e.target&&e.target.closest&&e.target.closest('[data-action]');if(b){const u=window.__toques[window.__toques.length-1];if(u)u.pasa=true}},true);})()"""

async def abrir(b, st, cuando='2026-10-14'):
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica'); pg = await ctx.new_page(); pg.errs = []
    pg.on('pageerror', lambda e: pg.errs.append(str(e)))
    await pg.add_init_script(LOG)
    await pg.clock.install(time=cuando + 'T10:00:00-06:00'); await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(st)]); await pg.goto(BASE + '/index.html'); await pg.wait_for_timeout(400)
    return ctx, pg

async def npay(pg): return await pg.evaluate("()=>S.payments.length")

async def ya_viejo(pg, did, monto):
    await pg.evaluate("([i,a])=>{closeSheet(true);shPay(i,a)}", [did, int(monto)]); await pg.wait_for_timeout(120)
    await pg.evaluate("()=>document.querySelector('[data-action=pay-confirm]').click()"); await pg.wait_for_timeout(150)
    await pg.evaluate("()=>closeSheet(true)")

async def extra_viejo(pg, did, monto):
    await pg.evaluate("()=>{closeSheet(true);shExtra()}"); await pg.wait_for_timeout(120)
    await pg.select_option('#xDebt', did); await pg.fill('#xAmt', str(int(monto))); await pg.wait_for_timeout(60)
    await pg.evaluate("()=>document.querySelector('[data-action=extra-confirm]').click()"); await pg.wait_for_timeout(150)
    await pg.evaluate("()=>closeSheet(true)")

async def ya_nuevo(pg, did, monto, despues=800, antes_resp=800):
    # misma secuencia que describe el informe (escrita por el revisor): confirmación por S.payments y esperas configurables
    await pg.evaluate("([i,a])=>{closeSheet(true);shPay(i,a)}", [did, int(monto)]); await pg.wait_for_timeout(120)
    n0 = await npay(pg)
    await pg.evaluate("()=>document.querySelector('[data-action=pay-confirm]').click()"); await pg.wait_for_timeout(150)
    preg = bool(await pg.query_selector('#sheet.open [data-action=pay-all]'))
    if preg:
        await pg.wait_for_timeout(antes_resp)
        await pg.evaluate("()=>document.querySelector('#sheet.open [data-action=pay-all][data-v=\"0\"]').click()"); await pg.wait_for_timeout(150)
    n1 = await npay(pg)
    if n1 != n0 + 1: raise AssertionError(f'Ya pagué no guardó {did}: {n0} → {n1} (pregunta={preg})')
    await pg.wait_for_timeout(despues); await pg.evaluate("()=>closeSheet(true)"); return preg

async def extra_nuevo(pg, did, monto, despues=800):
    await pg.evaluate("()=>{closeSheet(true);shExtra()}"); await pg.wait_for_timeout(120)
    await pg.select_option('#xDebt', did); await pg.fill('#xAmt', str(int(monto))); await pg.wait_for_timeout(60)
    n0 = await npay(pg)
    await pg.evaluate("()=>document.querySelector('[data-action=extra-confirm]').click()"); await pg.wait_for_timeout(150)
    n1 = await npay(pg)
    if n1 != n0 + 1: raise AssertionError(f'Pago extra no guardó {did}: {n0} → {n1}')
    await pg.wait_for_timeout(despues); await pg.evaluate("()=>closeSheet(true)")

MES_FIN = "()=>{const P=plan(),e=planEndQ(S.debts,S.budget,S.method,P,monthPayments());return e.m+e.sh}"
FBAL = "()=>{const P=plan(),e=planEndQ(S.debts,S.budget,S.method,P,monthPayments());return e.F?e.F.bal:null}"
FILAS = "()=>monthPayments().map(x=>({id:x.d.id,gone:!!x.d.gone,amount:x.amount,paid:!!x.paid}))"

async def main():
    out = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        # E0
        ctx, pg = await abrir(b, estado(C25['ds'], [], C25['bud'], C25['met']))
        t0 = await pg.evaluate("()=>performance.now()"); await pg.wait_for_timeout(500); t1 = await pg.evaluate("()=>performance.now()")
        out['E0_perfnow_500ms'] = round(t1 - t0); out['E0_capa'] = await pg.evaluate("()=>window.__v8DobleClic===true")
        await ctx.close()
        # E1: dos «Ya pagué» seguidos con las esperas viejas (paso 2 del caso 25: d1 9000 y d2 17000)
        for apagada in (False, True):
            ctx, pg = await abrir(b, estado(C25['ds'], [], C25['bud'], C25['met']))
            if apagada: await pg.evaluate("()=>{window.__v8DobleClic=false}")
            n0 = await npay(pg); await ya_viejo(pg, 'd1', 9000); await ya_viejo(pg, 'd2', 17000); n1 = await npay(pg)
            out[f'E1_ya_viejo_capa_{"apagada" if apagada else "prendida"}'] = dict(pagos_nuevos=n1 - n0, toques=await pg.evaluate("()=>window.__toques"))
            await ctx.close()
        # E2: dos pagos extra seguidos con las esperas viejas (paso 3 del caso 25: d0 30000 y d2 5000)
        ctx, pg = await abrir(b, estado(C25['ds'], [], C25['bud'], C25['met']))
        n0 = await npay(pg); await extra_viejo(pg, 'd0', 30000); await extra_viejo(pg, 'd2', 5000); n1 = await npay(pg)
        out['E2_extra_viejo'] = dict(pagos_nuevos=n1 - n0, toques=await pg.evaluate("()=>window.__toques")); await ctx.close()
        # E3: el guion de depurar_guardado.py (caso 1: extra d0 30000, 800 ms, «Ya pagué» d1 93299) y después cerrar como el guion viejo
        ctx, pg = await abrir(b, estado(C1['ds'], [], C1['bud'], C1['met']))
        await pg.evaluate("()=>{closeSheet(true);shExtra()}"); await pg.wait_for_timeout(120)
        await pg.select_option('#xDebt', 'd0'); await pg.fill('#xAmt', '30000')
        await pg.evaluate("()=>document.querySelector('[data-action=extra-confirm]').click()"); await pg.wait_for_timeout(800)
        await pg.evaluate("()=>closeSheet(true)")
        await pg.evaluate("()=>{closeSheet(true);shPay('d1',93299)}"); await pg.wait_for_timeout(120)
        a = await npay(pg)
        await pg.evaluate("()=>document.querySelector('[data-action=pay-confirm]').click()"); await pg.wait_for_timeout(150)
        d = await npay(pg); preg = await pg.evaluate("()=>[...document.querySelectorAll('#sheet.open [data-action=pay-all]')].map(x=>x.dataset.v+':'+x.innerText)")
        await pg.evaluate("()=>closeSheet(true)"); await pg.wait_for_timeout(150)
        e = await npay(pg); ult = await pg.evaluate("()=>{const p=S.payments[S.payments.length-1];return {debt:p.debt,total:p.total,all:p.all||0}}")
        out['E3_depurar'] = dict(antes=a, despues_150ms=d, botones_pregunta=preg, despues_de_cerrar=e, ultimo=ult, toques=await pg.evaluate("()=>window.__toques"), errs=pg.errs)
        await ctx.close()
        # E3b: el orden real de la prueba en el caso 1 (paso 2: d1 93299; paso 3: extra d0 30000; F3: las filas pendientes) con las esperas viejas
        ctx, pg = await abrir(b, estado(C1['ds'], [], C1['bud'], C1['met']))
        await ya_viejo(pg, 'd1', 93299); await extra_viejo(pg, 'd0', 30000)
        filas = await pg.evaluate(FILAS); antes = await npay(pg)
        for x in filas:
            if x['gone'] or x['paid'] or x['amount'] <= 0: continue
            await ya_viejo(pg, x['id'], x['amount'])
        out['E3b_caso1_orden_real_viejo'] = dict(filas_F3=filas, pagos_F3=await npay(pg) - antes, pendientes=[x for x in await pg.evaluate(FILAS) if not x['paid'] and x['amount'] > 0], toques=await pg.evaluate("()=>window.__toques"))
        await ctx.close()
        # E4: ¿la confirmación nueva puede fallar? (a) espera de 300 ms en vez de 800 entre dos «Ya pagué»; (b) respuesta a la pregunta a los 150+300 ms
        ctx, pg = await abrir(b, estado(C25['ds'], [], C25['bud'], C25['met']))
        try:
            await ya_nuevo(pg, 'd1', 9000, despues=300); await ya_nuevo(pg, 'd2', 17000, despues=300); out['E4a'] = 'no falló'
        except AssertionError as ex: out['E4a'] = 'AssertionError: ' + str(ex)
        await ctx.close()
        ctx, pg = await abrir(b, estado(C1['ds'], [], C1['bud'], C1['met']))
        try:
            await extra_nuevo(pg, 'd0', 30000); await ya_nuevo(pg, 'd1', 93299, antes_resp=300); out['E4b'] = 'no falló'
        except AssertionError as ex: out['E4b'] = 'AssertionError: ' + str(ex)
        out['E4b_toques'] = await pg.evaluate("()=>window.__toques"); await ctx.close()
        # E4c: control, con 800 ms la misma secuencia pasa
        ctx, pg = await abrir(b, estado(C1['ds'], [], C1['bud'], C1['met']))
        try:
            await extra_nuevo(pg, 'd0', 30000); q = await ya_nuevo(pg, 'd1', 93299); out['E4c'] = f'pasó (pregunta={q})'
        except AssertionError as ex: out['E4c'] = 'AssertionError: ' + str(ex)
        await ctx.close()
        # E5: caso 25 entero con las esperas nuevas (paso 2, paso 3, F3) y el 3 nov
        ctx, pg = await abrir(b, estado(C25['ds'], [], C25['bud'], C25['met']))
        await ya_nuevo(pg, 'd1', 9000); await ya_nuevo(pg, 'd2', 17000); await extra_nuevo(pg, 'd0', 30000); await extra_nuevo(pg, 'd2', 5000)
        m_oct = await pg.evaluate(MES_FIN); f_oct = await pg.evaluate(FBAL); filas = await pg.evaluate(FILAS)
        for x in filas:
            if x['gone'] or x['paid'] or x['amount'] <= 0: continue
            await ya_nuevo(pg, x['id'], x['amount'])
        m_pag = await pg.evaluate(MES_FIN); st = json.loads(await pg.evaluate("k=>localStorage.getItem(k)", KEY)); errs = list(pg.errs); await ctx.close()
        ctx, pg = await abrir(b, st, '2026-11-03'); m_nov = await pg.evaluate(MES_FIN); errs += pg.errs; await ctx.close()
        out['E5_caso25_nuevo'] = dict(m=[m_oct, m_pag, m_nov], F_oct=f_oct, filas_F3=filas, saldos=[(d['id'], d['balance']) for d in st['debts']],
                                      pagos=[(q['debt'], q['total'], q.get('interest'), bool(q.get('extra'))) for q in st['payments']], errs=errs)
        await b.close()
    print(json.dumps(out, ensure_ascii=False, indent=1))

asyncio.run(main())
