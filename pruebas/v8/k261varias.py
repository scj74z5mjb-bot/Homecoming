"""spec 6v8.122 punto 10 (K298, voto de Wil 2 dic 00:50:36Z «1. Guardar lo escrito y preguntar»; camino 2, la directora 2 dic 03:21:26Z):
barrido de «Cambiar mi pago» con varias deudas posibles. Ningún aviso «pagás todas» falso, ni antes ni después de contestar.
Estados al azar (semilla fija): dos o tres deudas, un pago de la bienvenida sin respuesta (a veces dos, a veces un pago normal más), reloj 13 nov 2026.
Cada estado va a localStorage y la página recarga (load(), como la app). Por pantalla: Deudas, «Cambiar mi pago», «Lo de más», «Guardar».
Si sale «¿A qué deuda fue?», se corre otra vez desde cero una vez por cada respuesta que ofrece la pregunta.
Falla si:
  antes   sale el aviso sin pregunta y con lo guardado «Terminás» no dice este mes, o lo guardado queda en «pregunta» con dos o más deudas y sin
          respuesta (el aviso dependería de una respuesta que nadie dio: hallazgo 1 de Revisión 3, revision/2026-12-02-k261-tercera/);
          o sale el aviso con la pregunta abierta.
  despues con la respuesta puesta, sale el aviso y «Terminás» no dice este mes, o el pago no quedó con esa respuesta.
Uso (desde pruebas/): CHROME=/opt/pw-browsers/chromium python3 v8/k261varias.py · N=120 estados · SEMILLA=7 · APPDIR= otra app ·
K298B=0 (window.__k298b=false, la primera forma de 10 a) tiene que fallar. Imprime los malos y «k261varias: … de …». Sale con 1 si algo falla.
El generador no representa usuarios reales. No comprobado en iPhone ni en Safari."""
import asyncio, json, os, random, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQUI, '..', 'v7116')); import _c116 as C
APPDIR = os.environ.get('APPDIR') or os.path.join(AQUI, '..', '..', 'app')
N = int(os.environ.get('N', '120')); SEMILLA = int(os.environ.get('SEMILLA', '7'))
INIT = ('window.__k298b=false;',) if os.environ.get('K298B') == '0' else ()
RELOJ = '2026-11-13T10:00:00-06:00'
TODAS = 'pagás todas tus deudas de una vez'

def deuda(rng, i):
    ty = rng.choice(['card', 'card', 'loan']); bal = rng.randint(5, 600) * 100
    mn = bal + rng.randint(0, 50) * 100 if rng.random() < 0.5 else max(1000, round(bal * (0.05 + rng.random() * 0.3) / 100) * 100)
    return C.deuda(i, 'Deuda ' + i, ty, float(bal), float(mn), rng.randint(1, 28), apr=rng.randint(0, 36),
                   ins=(rng.randint(1, 60) * 100 if ty == 'loan' and rng.random() < 0.4 else 0))

def genera(rng):
    ds = [deuda(rng, x) for x in ['a', 'b', 'c'][:rng.choice([2, 2, 3])]]
    pays = [dict(id='w1', debt='onb', date='2026-11-%02d' % rng.randint(1, 13), total=rng.randint(10, 400) * 100, interest=0, ins=0, pre=1)]
    if rng.random() < 0.3:
        pays.append(dict(id='w2', debt='zz', date='2026-11-%02d' % rng.randint(1, 13), total=rng.randint(10, 200) * 100, interest=0, ins=0, pre=1))
    if rng.random() < 0.25:
        pays.append(dict(id='o1', debt=ds[-1]['id'], date='2026-11-%02d' % rng.randint(1, 12), total=rng.randint(10, 80) * 100, interest=0, ins=0))
    return ds, pays, rng.randint(0, 80) * 1000

ST = """()=>{const R=plan(),mp=monthPayments(),Q=planEndQ(S.debts,S.budget,S.method,R,mp),D=d1State(S.debts,S.budget);
  return {budget:S.budget,t:calN(Q.m,Q.sh),toasts:(window.__toasts||[]).map(x=>x[1]),botones:[...document.querySelectorAll('#sheet [data-action=k261-to]')].map(x=>x.dataset.id),
  abierta:sheetOpen(),pend:D.mode==='ask'&&D.un.length>0&&D.A.length>=2,tos:S.payments.filter(p=>p.pre).map(p=>p.to===undefined?null:p.to)}}"""

async def una_vez(pg, est, v, resp=None):
    await C.poner_estado(pg, est); await pg.evaluate("()=>{S.budget=mins();save()}"); await C.recargar(pg)
    await pg.evaluate("()=>{tab='debts';render(true)}"); await C.esperar(pg, 400)
    await pg.click('[data-action=budget]'); await pg.wait_for_selector('#sheet [data-action=budget-save]', state='visible'); await C.esperar(pg, 300)
    m = await pg.evaluate("()=>mins()")
    await C.llenar(pg, '#bAmt', str(v)); await C.esperar(pg, 150); await pg.click('#sheet [data-action=budget-save]'); await C.esperar(pg, 1000)
    s0 = await pg.evaluate(ST); s1 = None
    if resp and resp in s0['botones']:
        await pg.click(f'#sheet [data-action=k261-to][data-id={resp}]'); await C.esperar(pg, 900); s1 = await pg.evaluate(ST)
    return m, s0, s1

async def main():
    from playwright.async_api import async_playwright
    rng = random.Random(SEMILLA); malos = []; n = avisos0 = preguntas = avisos1 = respuestas = 0
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=C.CHROME)
        ctx, pg, errs = await C.abrir(b, C.estado([C.deuda('a', 'A', 'card', 1000.0, 1000.0, 5)]), reloj=RELOJ, carpeta=APPDIR, init=INIT, fijo=True)
        for i in range(N):
            ds, pays, v = genera(rng); est = C.estado(ds, pays, budget=0)
            m, s0, _ = await una_vez(pg, est, v); n += 1
            av0 = any(TODAS in x for x in s0['toasts'])
            if s0['botones']:
                preguntas += 1
                if av0: malos.append((i, 'antes: aviso con la pregunta abierta', m + v, s0['budget']))
                for resp in s0['botones']:
                    _, _, s1 = await una_vez(pg, est, v, resp); respuestas += 1
                    if s1 is None: malos.append((i, 'despues: la respuesta no se pudo tocar', resp)); continue
                    av1 = any(TODAS in x for x in s1['toasts'])
                    avisos1 += av1
                    if av1 and s1['t'] != 0: malos.append((i, 'despues: aviso y «Terminás» no dice este mes', resp, m + v, s1['budget'], s1['t']))
                    if resp not in s1['tos']: malos.append((i, 'despues: el pago no quedó con la respuesta', resp, s1['tos']))
            elif av0:
                avisos0 += 1
                if s0['t'] != 0: malos.append((i, 'antes: aviso y «Terminás» no dice este mes', m + v, s0['budget'], s0['t']))
                if s0['pend']: malos.append((i, 'antes: aviso con lo guardado en «pregunta» sin respuesta', m + v, s0['budget']))
        malos += [('consola', e) for e in errs[:3]]
        await ctx.close(); await b.close()
    for x in malos[:12]: print('MAL', json.dumps(x, ensure_ascii=False))
    print(f'k261varias: {n} estados (semilla {SEMILLA}); avisos sin pregunta {avisos0}, preguntas {preguntas}, respuestas {respuestas}, avisos al contestar {avisos1}; '
          f'{len(malos)} malos' + (' · FALLA' if malos else ' · PASA'))
    sys.exit(1 if malos else 0)

asyncio.run(main())
