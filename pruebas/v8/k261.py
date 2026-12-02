"""spec 6v8.122 (K261; Wil 1 dic 07:42:20Z, «1. Asignar sola y preguntar»): al guardar «Cambiar mi pago» con un pago de antes del plan sin
respuesta y D1 en «se pregunta» (con el pago recién guardado): con una deuda posible se asigna sola; con varias sale «¿A qué deuda fue?».
Todo por la hoja de verdad (shBudget, el campo bAmt, «Guardar»). Reloj 13 nov 2026.
Casos:
  una         el de Revisión 2 (revision/2026-12-01-k261/): «Préstamo del banco» ₡71,667 al 20 %, cuota ₡30,000, día 15; «Ya pagué» de
              antes del plan (pre:1) ₡30,000 sin respuesta; lo de más ₡1: el pago queda con to = el préstamo, no sale pregunta, la hoja se cierra,
              la fila del préstamo pide solo el ₡1 de más (no la cuota otra vez) y «Terminás» (meses de calendario) es el mismo que con ₡0 de más: feb. 2027;
              Hoy pide solo el ₡1 de más («Tu próximo pago ₡1», no ₡30,001; spec punto 6 corregido); con el reloj del 1 dic, la misma fecha (referencia de Revisión 3, punto 1).
  una_igual   (Revisión 3, b) el mismo estado ya guardado con ₡30,001 y «Guardar» sin cambiar el monto: también asigna.
  varias      dos deudas posibles (préstamo y tarjeta; el celular ya tiene un pago con to y no es posible) y pagos pre:1 sin respuesta de dos
              deudas quitadas distintas (₡20,000 y ₡10,000), pago al mes ₡45,000, «Guardar» sin cambiar: sale la hoja con «Tu plan», «¿A qué deuda fue?», una fila por pago («pagado el …» y el monto)
              y un botón por deuda; al tocar «Tarjeta», los dos pagos quedan con to = la tarjeta (Revisión 3, a) y la hoja se cierra. No se tocan:
              un pre:1 de octubre, uno con to, uno de plata extra y uno que no es pre y uno pre a una deuda que sigue en la lista (Revisión 3, referencia punto 4).
  cerrar      lo mismo, pero se cierra la pregunta sin contestar: ningún to nuevo y ninguna hoja abierta; al guardar otra vez, vuelve la pregunta.
  modo        el caso se decide con el monto recién guardado: pagos sin respuesta por ₡45,000; con ₡45,000 guardado es «cubierto» y no pregunta;
              al guardar ₡55,000 (lo de más ₡10,000) es «se pregunta» y sale la pregunta; y al revés, de ₡55,000 a ₡45,000, no sale.
  doble       (punto 8) el estado de «varias»: «Guardar» y, 150 ms después, un toque en «Tarjeta»: no guarda to y la pregunta sigue; a los
              900 ms el toque sí cuenta. DOBLE=0 (window.__k261doble=false) tiene que fallar.
  todas       control de 116-Q56: con lo de más que paga todo, el caso es «se reparte»: no pregunta y sale «Con ese monto pagás todas tus deudas
              de una vez.» como antes.
  pantalla    (H3 de Revisión 3, punto 4) préstamo y tarjeta, ₡25,000 de antes del plan, ₡50,000 al mes; por la pantalla de Deudas,
              ₡12,000 de más y «Guardar»; se cierra la pregunta sin contestar con el fondo, atrás y Esc: guarda ₡52,000 sin to y Deudas dice
              «TU PLAN ₡52,000 al mes» antes de cambiar de pestaña. H3=0 (window.__k261h3=false) tiene que fallar.
  aviso       (H4, m4 de Revisión 3, punto 5) «pagás todas» con la pregunta abierta: el aviso no sale antes de contestar y sale al contestar.
  ingles      (H4, m10 de Revisión 3) la pregunta en inglés: «Your plan», «Which debt did it go to?», nada en español.
  borde       (punto 9, H1 de Revisión 3 con una deuda) tarjeta ₡16,400 al 0 %, mínimo ₡20,500, ₡15,000 de la bienvenida: con ₡33,000 de más
              guarda ₡31,400, «pagás todas», «Terminás» este mes y Hoy pide ₡16,400; con ₡0 de más, como antes (₡16,400, el mes que viene, ₡5,500).
              UNA=0 (window.__k261una=false) tiene que fallar.
Uso (desde pruebas/): CHROME=/opt/pw-browsers/chromium python3 v8/k261.py · APPDIR= otra app · SOLO=una,varias · K261=0 (window.__k261=false)
tiene que fallar en una, una_igual, varias, cerrar, modo y doble. Imprime JSON por caso y «k261: N de M casos». Sale con 1 si algo falla. No comprobado en iPhone."""
import asyncio, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQUI, '..', 'v7116')); import _c116 as C
APPDIR = os.environ.get('APPDIR') or os.path.join(AQUI, '..', '..', 'app')
RELOJ = '2026-11-13T10:00:00-06:00'
INIT = ('window.__k261=false;',) if os.environ.get('K261') == '0' else () + (('window.__k261doble=false;',) if os.environ.get('DOBLE') == '0' else ()) + (('window.__k261h3=false;',) if os.environ.get('H3') == '0' else ()) + (('window.__k261una=false;',) if os.environ.get('UNA') == '0' else ())
P = lambda: C.deuda('p', 'Préstamo del banco', 'loan', 71667.0, 30000.0, 15, apr=20)
T = lambda: C.deuda('t', 'Tarjeta', 'card', 50000.0, 10000.0, 20, apr=36)
U = lambda: C.deuda('u', 'Celular', 'card', 20000.0, 5000.0, 25, apr=30)
def pre(i, debt, tot, dia='2026-11-13', **k): return {**dict(id=i, debt=debt, date=dia, total=tot, interest=0, ins=0, pre=1), **k}
def e_una(b): return C.estado([P()], [pre('w1', 'onb', 30000, interest=1667)], budget=b)
QUIETOS = [pre('q1', 'x9', 5000, '2026-10-20'), pre('q2', 'x8', 4000, to='u'), dict(pre('q3', 'x7', 3000), extra=1), dict(id='q4', debt='x6', date='2026-11-04', total=2000, interest=0, ins=0), pre('q5', 'u', 1000)]
def e_varias(b, montos=(20000, 10000)):
    return C.estado([P(), T(), U()], [pre('w1', 'x1', montos[0], '2026-11-03', name='Viejo 1'), pre('w2', 'x2', montos[1], '2026-11-05')] + [dict(x) for x in QUIETOS], budget=b)
ESTADO = """()=>({tos:Object.fromEntries(S.payments.map(p=>[p.id,p.to===undefined?null:p.to])),abierta:typeof sheetOpen==='function'&&sheetOpen(),
  hoja:(document.getElementById('sheet').innerText||'').replace(/\\s+/g,' ').slice(0,400),botones:[...document.querySelectorAll('#sheet [data-action=k261-to]')].map(x=>x.dataset.id),
  budget:S.budget,toasts:(window.__toasts||[]).map(x=>x[1])})"""
async def guardar(pg, mas=None):
    await pg.evaluate("()=>{tab='debts';render(true);shBudget()}"); await pg.wait_for_selector('#sheet [data-action=budget-save]', state='visible'); await C.esperar(pg, 400)
    if mas is not None: await C.llenar(pg, '#bAmt', str(mas)); await C.esperar(pg, 200)
    await pg.click('#sheet [data-action=budget-save]'); await C.esperar(pg, 1200)
    return await pg.evaluate(ESTADO)
async def termina(pg, b):
    return await pg.evaluate("(b)=>{const o=S.budget;S.budget=b;try{const R=plan(),mp=monthPayments(),Q=planEndQ(S.debts,b,S.method,R,mp);const f=new Date();f.setDate(1);f.setMonth(f.getMonth()+Q.m-1+Q.sh);return {t:calN(Q.m,Q.sh),fin:f.getFullYear()+'-'+(f.getMonth()+1),filas:mp.map(x=>[x.d.id,x.amount,!!x.paid])}}finally{S.budget=o}}", b)
async def main():
    res = {}; malos = []; casos = 0
    def caso(n, ok, d): nonlocal casos; casos += 1; (malos.append(n) if not ok else None); print(n, json.dumps(dict(ok=ok, **d), ensure_ascii=False))
    from playwright.async_api import async_playwright
    solo = C.SOLO or ['una', 'una_igual', 'varias', 'cerrar', 'modo', 'doble', 'todas', 'pantalla', 'aviso', 'ingles', 'borde']
    quietos_ok = lambda tos: tos.get('q1') is None and tos.get('q2') == 'u' and tos.get('q3') is None and tos.get('q4') is None and tos.get('q5') is None
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=C.CHROME)
        async def abrir(e):
            return await C.abrir(b, e, reloj=RELOJ, carpeta=APPDIR, init=INIT, fijo=True)
        if 'una' in solo:
            ctx, pg, errs = await abrir(e_una(30000))
            t0 = await termina(pg, 30000); r = await guardar(pg, 1); t1 = await termina(pg, 30001)
            fp = [f for f in t1['filas'] if f[0] == 'p']
            await pg.evaluate("()=>{tab='today';render(true)}"); await C.esperar(pg, 600)
            hoy = await pg.evaluate("()=>(document.getElementById('view').innerText||'').replace(/\\s+/g,' ')"); await ctx.close()
            e = e_una(30001); e['payments'][0]['to'] = 'p'
            ctx, pg, errs2 = await C.abrir(b, e, reloj='2026-12-01T10:00:00-06:00', carpeta=APPDIR, init=INIT, fijo=True); t2 = await termina(pg, 30001); await ctx.close()
            pagado = 'próximo pago ₡1 préstamo del banco' in hoy.lower() and '₡30,001' not in hoy
            ok = r['tos'].get('w1') == 'p' and not r['abierta'] and not r['botones'] and r['budget'] == 30001 and t1['t'] == t0['t'] and t1['fin'] == '2027-2' and t2['fin'] == t1['fin'] and fp and fp[0][1] <= 1 and pagado and not (errs + errs2)
            caso('una', ok, dict(tos=r['tos'], abierta=r['abierta'], termina_0=t0['t'], termina_1=[t1['t'], t1['fin']], dic1=t2['fin'], hoy_pagado=pagado, filas=t1['filas'], errs=(errs + errs2)[:3]))
        if 'una_igual' in solo:
            ctx, pg, errs = await abrir(e_una(30001)); r = await guardar(pg)
            caso('una_igual', r['tos'].get('w1') == 'p' and not r['abierta'] and r['budget'] == 30001 and not errs, dict(tos=r['tos'], budget=r['budget'], errs=errs[:3])); await ctx.close()
        if 'varias' in solo:
            ctx, pg, errs = await abrir(e_varias(45000)); r = await guardar(pg)
            h = r['hoja']; forma = all(x in h for x in ('Tu plan', '¿A qué deuda fue?', 'Viejo 1', 'Deuda que quitaste', '₡20,000', '₡10,000', 'pagado el 3', 'pagado el 5'))
            vio = dict(botones=r['botones'], hoja=h, abierta=r['abierta'])
            if r['botones']: await pg.click('#sheet [data-action=k261-to][data-id=t]'); await C.esperar(pg, 900)
            s = await pg.evaluate(ESTADO)
            ok = r['abierta'] and r['botones'] == ['p', 't'] and forma and s['tos']['w1'] == 't' and s['tos']['w2'] == 't' and not s['abierta'] and quietos_ok(s['tos']) and r['budget'] == 45000 and not errs
            caso('varias', ok, dict(vio, forma=forma, despues=s['tos'], cerrada=not s['abierta'], errs=errs[:3])); await ctx.close()
        if 'cerrar' in solo:
            ctx, pg, errs = await abrir(e_varias(45000)); r = await guardar(pg)
            await pg.evaluate("()=>closeSheet()"); await C.esperar(pg, 800); s = await pg.evaluate(ESTADO)
            r2 = await guardar(pg)
            ok = r['botones'] == ['p', 't'] and s['tos']['w1'] is None and s['tos']['w2'] is None and not s['abierta'] and quietos_ok(s['tos']) and r2['botones'] == ['p', 't'] and not errs
            caso('cerrar', ok, dict(primera=r['botones'], tras_cerrar=s['tos'], abierta=s['abierta'], otra_vez=r2['botones'], errs=errs[:3])); await ctx.close()
        if 'modo' in solo:
            ctx, pg, errs = await abrir(e_varias(45000, (30000, 15000)))
            m0 = await pg.evaluate("()=>d1State(S.debts,S.budget).mode"); r = await guardar(pg, 10000); m1 = await pg.evaluate("()=>d1State(S.debts,S.budget).mode")
            await ctx.close()
            ctx, pg, errs2 = await abrir(e_varias(55000, (30000, 15000)))
            n0 = await pg.evaluate("()=>d1State(S.debts,S.budget).mode"); r2 = await guardar(pg, 0); n1 = await pg.evaluate("()=>d1State(S.debts,S.budget).mode")
            ok = m0 == 'covered' and m1 == 'ask' and r['botones'] == ['p', 't'] and n0 == 'ask' and n1 == 'covered' and not r2['botones'] and not r2['abierta'] and r2['tos']['w1'] is None and not (errs + errs2)
            caso('modo', ok, dict(sube=[m0, m1, r['botones']], baja=[n0, n1, r2['botones'], r2['abierta']], errs=(errs + errs2)[:3])); await ctx.close()
        if 'doble' in solo:
            ctx, pg, errs = await abrir(e_varias(45000))
            await pg.evaluate("()=>{tab='debts';render(true);shBudget()}"); await pg.wait_for_selector('#sheet [data-action=budget-save]', state='visible'); await C.esperar(pg, 400)
            await pg.click('#sheet [data-action=budget-save]'); await C.esperar(pg, 150)
            pronto = await pg.evaluate("()=>{const x=document.querySelector('#sheet [data-action=k261-to][data-id=t]');if(!x)return false;x.click();return true}")
            await C.esperar(pg, 300); s1 = await pg.evaluate(ESTADO)
            await C.esperar(pg, 600)
            if s1['botones'] and s1['abierta']: await pg.click('#sheet [data-action=k261-to][data-id=t]'); await C.esperar(pg, 900)
            s2 = await pg.evaluate(ESTADO)
            ok = pronto and s1['tos']['w1'] is None and s1['abierta'] and s1['botones'] == ['p', 't'] and s2['tos']['w1'] == 't' and s2['tos']['w2'] == 't' and not s2['abierta'] and not errs
            caso('doble', ok, dict(pronto=pronto, a_150ms=[s1['tos']['w1'], s1['abierta'], s1['botones']], despues=[s2['tos']['w1'], s2['abierta']], errs=errs[:3])); await ctx.close()
        if 'todas' in solo:
            ctx, pg, errs = await abrir(e_varias(45000, (3000, 2000)))
            r = await guardar(pg, 500000); mo = await pg.evaluate("()=>d1State(S.debts,S.budget).mode")
            ok = mo == 'share' and not r['botones'] and not r['abierta'] and any('pagás todas tus deudas de una vez' in x for x in r['toasts']) and not errs
            caso('todas', ok, dict(modo=mo, toasts=r['toasts'], abierta=r['abierta'], budget=r['budget'], errs=errs[:3])); await ctx.close()
        if 'pantalla' in solo:
            # H3 de Revisión 3 (revision/2026-12-01-k261-codigo/, casos r3_*): Deudas detrás de la pregunta; se cierra sin contestar por pantalla
            # (fondo, atrás, Esc) y se lee «TU PLAN» antes de cambiar de pestaña: tiene que decir lo guardado (₡52,000), no el pago de antes
            PLAN = "()=>{const m=(document.getElementById('view').innerText||'').replace(/\\s+/g,' ').match(/TU PLAN (\\S+) al mes/);return m?m[1]:null}"
            vis = {}; bien = True; ee = []
            for modo in ('fondo', 'atras', 'esc'):
                ctx, pg, errs = await abrir(C.estado([P(), T()], [pre('w1', 'x1', 25000, '2026-11-03')], budget=50000))
                await pg.evaluate("()=>{tab='debts';render(true)}"); await C.esperar(pg, 500)
                await pg.click('[data-action=budget]'); await pg.wait_for_selector('#sheet [data-action=budget-save]', state='visible'); await C.esperar(pg, 400)
                await C.llenar(pg, '#bAmt', '12000'); await C.esperar(pg, 200); await pg.click('#sheet [data-action=budget-save]'); await C.esperar(pg, 1200)
                r = await pg.evaluate(ESTADO)
                if modo == 'fondo': await pg.mouse.click(200, 20)
                elif modo == 'atras': await pg.evaluate("()=>history.back()")
                else: await pg.keyboard.press('Escape')
                await C.esperar(pg, 900); s = await pg.evaluate(ESTADO); plan = await pg.evaluate(PLAN)
                vis[modo] = dict(pregunta=r['botones'], guardado=s['budget'], abierta=s['abierta'], tos=s['tos'], plan=plan)
                bien = bien and r['botones'] == ['p', 't'] and s['budget'] == 52000 and not s['abierta'] and s['tos'].get('w1') is None and plan == '₡52,000'
                ee += errs[:3]; await ctx.close()
            caso('pantalla', bien and not ee, dict(vis, errs=ee[:3]))
        if 'aviso' in solo:
            # H4 (m4 de Revisión 3): con «pagás todas» y la pregunta abierta, el aviso no sale antes de contestar (punto 5); sale al contestar
            ctx, pg, errs = await abrir(C.estado([C.deuda('p', 'Préstamo', 'loan', 20000.0, 30000.0, 15, apr=20), C.deuda('t', 'Tarjeta', 'card', 3000.0, 5000.0, 20, apr=36)],
                                                 [pre('w1', 'x1', 15000, '2026-11-03')], budget=23500))
            r = await guardar(pg, 10000)
            if r['botones']: await pg.click('#sheet [data-action=k261-to][data-id=p]'); await C.esperar(pg, 900)
            s = await pg.evaluate(ESTADO); todas = 'Con ese monto pagás todas tus deudas de una vez.'
            ok = r['abierta'] and r['botones'] == ['p', 't'] and todas not in r['toasts'] and todas in s['toasts'] and not errs
            caso('aviso', ok, dict(pregunta=r['botones'], antes=r['toasts'], despues=s['toasts'], errs=errs[:3])); await ctx.close()
        if 'ingles' in solo:
            # H4 (m10 de Revisión 3): la pregunta en inglés, con las claves del diccionario (wz5_eb y f_extra_to)
            e = e_varias(45000); e['lang'] = 'en'
            ctx, pg, errs = await C.abrir(b, e, reloj=RELOJ, carpeta=APPDIR, init=INIT, fijo=True, lang='en'); r = await guardar(pg)
            h = r['hoja']; ok = r['botones'] == ['p', 't'] and 'Your plan' in h and 'Which debt did it go to?' in h and '¿A qué deuda fue?' not in h and 'Tu plan' not in h and not errs
            caso('ingles', ok, dict(hoja=h[:200], botones=r['botones'], errs=errs[:3])); await ctx.close()
        if 'borde' in solo:
            # punto 9 (H1 de Revisión 3 con una sola deuda posible): «pagás todas» se decide con la respuesta que quedaría guardada con cada monto
            BORDE = lambda: C.estado([C.deuda('t', 'Tarjeta', 'card', 16400.0, 20500.0, 20, apr=0)], [pre('w1', 'onb', 15000, '2026-11-05')], budget=16400)
            vis = {}; bien = True; ee = []
            for mas, quiero in ((33000, (31400, 0, True, '₡16,400')), (0, (16400, 1, False, '₡5,500'))):
                ctx, pg, errs = await abrir(BORDE()); r = await guardar(pg, mas); t1 = await termina(pg, r['budget'])
                await pg.evaluate("()=>{closeSheet(true);tab='today';render(true)}"); await C.esperar(pg, 600)
                hoy = await pg.evaluate("()=>(document.getElementById('view').innerText||'').replace(/\\s+/g,' ')")
                pide = (hoy.split('TU PRÓXIMO PAGO ')[1].split(' ')[0]) if 'TU PRÓXIMO PAGO ' in hoy else None
                todas = any('pagás todas tus deudas de una vez' in x for x in r['toasts'])
                vis[str(mas)] = dict(budget=r['budget'], termina=t1['t'], aviso=todas, hoy=pide, tos=r['tos'])
                bien = bien and (r['budget'], t1['t'], todas, pide) == quiero and not r['abierta']
                ee += errs[:3]; await ctx.close()
            caso('borde', bien and not ee, dict(vis, errs=ee[:3]))
        await b.close()
    print(f'k261: {casos - len(malos)} de {casos} casos' + (' · fallan ' + ', '.join(malos) if malos else ''))
    sys.exit(1 if malos else 0)
asyncio.run(main())
