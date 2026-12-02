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
  aviso       (H4, m4 de Revisión 3, punto 5) con la pregunta abierta el aviso no sale antes de contestar; desde K298 (punto 10 b) tampoco al
              contestar «Préstamo»: con lo escrito (₡33,424) «Terminás» dice el mes que viene; antes guardaba ₡23,424 con el aviso y
              «en 1 mes» (falso); ahora queda lo escrito, sin aviso.
  ingles      (H4, m10 de Revisión 3) la pregunta en inglés: «Your plan», «Which debt did it go to?», nada en español.
  borde       (punto 9, H1 de Revisión 3 con una deuda) tarjeta ₡16,400 al 0 %, mínimo ₡20,500, ₡15,000 de la bienvenida: con ₡33,000 de más
              guarda ₡31,400, «pagás todas», «Terminás» este mes y Hoy pide ₡16,400; con ₡0 de más, como antes (₡16,400, el mes que viene, ₡5,500).
              UNA=0 (window.__k261una=false) tiene que fallar.
  viejo       (K301, punto 9 con un `to` viejo) el borde con el pago contestado «Celular» y el Celular quitado por su hoja: ₡31,400, «pagás todas»,
              este mes, Hoy ₡16,400. VIEJO=0 (window.__k261viejo=false) tiene que fallar.
  m13         (K300) préstamo ₡100,000 al 36 %, póliza ₡6,000, cuota ₡27,000, ₡20,000 de la bienvenida, ₡150,000 escritos: ₡129,000 con el aviso y
              «Terminás» este mes (el mutante m13 de Revisión 3, sin mirar el modo, guardaba ₡120,001 y decía «en 1 mes»).
  tramos      (K302, H5 de Revisión 3; 6v8.108, viñeta de «Cuánto pago al mes») una sola deuda posible: el caso del spec (préstamo ₡24,000 al 36 %,
              póliza ₡6,000, cuota ₡27,000, ₡20,000 de la bienvenida) con ₡48,000 y ₡80,000 escritos guarda ₡44,000 con el aviso y este mes; el peor
              caso (₡65,800 al 21 %, póliza ₡4,700, cuota ₡68,200, ₡27,700 el 10 nov) con ₡110,200 guarda ₡93,501 o menos; en cada uno, con ₡1 menos
              escrito no hay aviso y «Terminás» no dice este mes. K302=0 (window.__k302=false) tiene que fallar.
  varias_todas, varias_cerrar, varias_reparte  (punto 10, K298) ver cada caso; VARIAS=0 (window.__k261varias=false) tiene que fallar en los tres.
  rehacer_vigente, rehacer_mezcla, rehacer_cuotas  (K306, hueco de Revisión 3, cuarta vuelta, revision/2026-12-02-k261-cuarta/, casos B, C y D del revisor):
              «Rehacer el plan» deja quieto un `to` a una deuda que sigue en la lista (Celular: «en 1 mes», Hoy ₡20,000) y reescribe uno a una compra a
              cuotas; con el mutante M7 (K306 pisa todo `to`) fallan vigente y mezcla, con M10 (sin la excepción de cuotas) falla cuotas (APPDIR= la copia mutada).
Uso (desde pruebas/): CHROME=/opt/pw-browsers/chromium python3 v8/k261.py · APPDIR= otra app · SOLO=una,varias · K261=0 (window.__k261=false)
tiene que fallar en una, una_igual, varias, cerrar, modo y doble. Imprime JSON por caso y «k261: N de M casos». Sale con 1 si algo falla. No comprobado en iPhone."""
import asyncio, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQUI, '..', 'v7116')); import _c116 as C
APPDIR = os.environ.get('APPDIR') or os.path.join(AQUI, '..', '..', 'app')
RELOJ = '2026-11-13T10:00:00-06:00'
INIT = ('window.__k261=false;',) if os.environ.get('K261') == '0' else () + (('window.__k261doble=false;',) if os.environ.get('DOBLE') == '0' else ()) + (('window.__k261h3=false;',) if os.environ.get('H3') == '0' else ()) + (('window.__k261una=false;',) if os.environ.get('UNA') == '0' else ()) + (('window.__k261varias=false;',) if os.environ.get('VARIAS') == '0' else ()) + (('window.__k261viejo=false;',) if os.environ.get('VIEJO') == '0' else ()) + (('window.__k302=false;',) if os.environ.get('K302') == '0' else ()) + (('window.__k298b=false;',) if os.environ.get('K298B') == '0' else ()) + (('window.__k306=false;',) if os.environ.get('K306') == '0' else ())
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
    solo = C.SOLO or ['una', 'una_igual', 'varias', 'cerrar', 'modo', 'doble', 'todas', 'pantalla', 'aviso', 'ingles', 'borde', 'viejo', 'm13', 'tramos', 'varias_todas', 'varias_cerrar', 'varias_reparte', 'varias_sin_tocar', 'rehacer_viejo', 'rehacer_vigente', 'rehacer_mezcla', 'rehacer_cuotas']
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
            # H4 (m4 de Revisión 3): con la pregunta abierta, el aviso no sale antes de contestar (punto 5); al contestar, solo si termina este mes (punto 10 b)
            ctx, pg, errs = await abrir(C.estado([C.deuda('p', 'Préstamo', 'loan', 20000.0, 30000.0, 15, apr=20), C.deuda('t', 'Tarjeta', 'card', 3000.0, 5000.0, 20, apr=36)],
                                                 [pre('w1', 'x1', 15000, '2026-11-03')], budget=23500))
            r = await guardar(pg, 10000)
            if r['botones']: await pg.click('#sheet [data-action=k261-to][data-id=p]'); await C.esperar(pg, 900)
            s = await pg.evaluate(ESTADO); todas = 'Con ese monto pagás todas tus deudas de una vez.'; tq = await termina(pg, s['budget'])
            # desde K298 (punto 10 b, voto de Wil 2 dic 00:50:36Z «avisa solo si de verdad terminás este mes»): con «Préstamo» y lo escrito (₡33,424)
            # «Terminás» dice el mes que viene, así que el aviso que antes salía al contestar era falso (H1/H2 de Revisión 3); queda lo escrito
            ok = r['abierta'] and r['botones'] == ['p', 't'] and todas not in r['toasts'] and todas not in s['toasts'] and s['budget'] == 33424 and tq['t'] >= 1 and not errs
            caso('aviso', ok, dict(pregunta=r['botones'], antes=r['toasts'], despues=s['toasts'], budget=s['budget'], termina=tq['t'], errs=errs[:3])); await ctx.close()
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
            for mas, quiero, to_q in ((33000, (31400, 0, True, '₡16,400'), None), (0, (16400, 1, False, '₡5,500'), 't')):
                ctx, pg, errs = await abrir(BORDE()); r = await guardar(pg, mas); t1 = await termina(pg, r['budget'])
                await pg.evaluate("()=>{closeSheet(true);tab='today';render(true)}"); await C.esperar(pg, 600)
                hoy = await pg.evaluate("()=>(document.getElementById('view').innerText||'').replace(/\\s+/g,' ')")
                pide = (hoy.split('TU PRÓXIMO PAGO ')[1].split(' ')[0]) if 'TU PRÓXIMO PAGO ' in hoy else None
                todas = any('pagás todas tus deudas de una vez' in x for x in r['toasts'])
                vis[str(mas)] = dict(budget=r['budget'], termina=t1['t'], aviso=todas, hoy=pide, tos=r['tos'])
                bien = bien and (r['budget'], t1['t'], todas, pide) == quiero and not r['abierta'] and r['tos'].get('w1') == to_q  # K305 hueco 2: con ₡31,400 no se guarda `to` (punto 9)
                ee += errs[:3]; await ctx.close()
            caso('borde', bien and not ee, dict(vis, errs=ee[:3]))
        ST = """()=>{const R=plan(),mp=monthPayments(),Q=planEndQ(S.debts,S.budget,S.method,R,mp);return {budget:S.budget,tos:Object.fromEntries(S.payments.map(p=>[p.id,p.to===undefined?null:p.to])),
          t:calN(Q.m,Q.sh),toasts:(window.__toasts||[]).map(x=>x[1]),botones:[...document.querySelectorAll('#sheet [data-action=k261-to]')].map(x=>x.dataset.id),abierta:sheetOpen()}}"""
        TODAS = 'Con ese monto pagás todas tus deudas de una vez.'
        CHICA = lambda: C.estado([C.deuda('a', 'Tarjeta', 'card', 3000.0, 10000.0, 20, apr=24), C.deuda('c', 'Celular', 'card', 2000.0, 5000.0, 25, apr=30)], [pre('w1', 'onb', 5000, '2026-11-05')], budget=5000)
        async def hoy_pide(pg):
            await pg.evaluate("()=>{try{closeSheet(true)}catch(_){};tab='today';render(true)}"); await C.esperar(pg, 600)
            v = await pg.evaluate("()=>(document.getElementById('view').innerText||'').replace(/\\s+/g,' ')")
            return v.split('TU PRÓXIMO PAGO ')[1].split(' ')[0] if 'TU PRÓXIMO PAGO ' in v else None
        async def rehacer_por_toques(e, total, resp):
            """«Rehacer el plan» desde Deudas (wiz-open), el paso 2 con `total` al mes (None: sin tocar), el paso 5 contesta `resp` si pregunta,
            «Listo», recarga. Devuelve lo guardado, «Terminás» (calN) y lo que pide Hoy (como rv4_rehacer.py del revisor de Revisión 3)."""
            ctx, pg, errs = await abrir(e); pregunto = []
            await pg.evaluate("()=>{tab='debts';render(true)}"); await C.esperar(pg, 500)
            await pg.click('#view [data-action=wiz-open]'); await C.esperar(pg, 700); escrito = False
            for _ in range(40):
                st = await pg.evaluate("()=>wiz&&wiz.step")
                if st == 5 and await pg.locator('#view [data-action=wiz-finish]').count() and not await pg.locator('#view [data-action=wiz-pre]').count(): break
                if st == 2 and not escrito and await pg.locator('#wBudget').count():
                    if total is not None:
                        mn = await pg.evaluate("()=>wizMins()"); await C.llenar(pg, '#wBudget', str(round(total - mn))); await C.esperar(pg, 400)
                    escrito = True; await pg.locator('.wiz [data-action=wiz-next]').first.click(); await C.esperar(pg, 500); continue
                if await pg.locator('#view [data-action=wiz-pre]').count():
                    pregunto.append(await pg.evaluate("()=>[...document.querySelectorAll('#view [data-action=wiz-pre]')].map(x=>x.dataset.id)"))
                    await pg.locator(f'#view [data-action=wiz-pre][data-id={resp}]').first.click(); await C.esperar(pg, 500); continue
                if st == 4 and await pg.locator('.wiz [data-action=wiz-choose]').count():
                    await pg.locator('.wiz [data-action=wiz-choose]').first.click(); await C.esperar(pg, 400); continue
                nx = pg.locator('.wiz [data-action=wiz-next]')
                if not await nx.count(): break
                await nx.first.click(); await C.esperar(pg, 400)
            await pg.locator('#view [data-action=wiz-finish]').first.click(); await C.esperar(pg, 900); await C.recargar(pg)
            s1 = await pg.evaluate(ST); modo = await pg.evaluate("()=>d1State(S.debts,S.budget).mode"); pide = await hoy_pide(pg); await ctx.close()
            return dict(pregunto=pregunto, budget=s1['budget'], tos=s1['tos'], termina=s1['t'], modo=modo, hoy=pide), errs
        if 'viejo' in solo:
            # K301 (H-A de Revisión 3, revision/2026-12-02-k261-b010/): el pago se contestó «Celular» y después se quitó el Celular por su hoja;
            # «Cambiar mi pago» con ₡33,000 de más: lo mismo que sin el `to` viejo (₡31,400, «pagás todas», este mes, Hoy ₡16,400). VIEJO=0 falla.
            e = C.estado([C.deuda('t', 'Tarjeta', 'card', 16400.0, 20500.0, 20, apr=0), C.deuda('x', 'Celular', 'card', 5000.0, 2000.0, 25, apr=30)],
                         [pre('w1', 'onb', 15000, '2026-11-05', to='x')], budget=18400)
            ctx, pg, errs = await abrir(e)
            await pg.evaluate("()=>{tab='debts';render(true)}"); await C.esperar(pg, 500)
            await pg.locator('#view [data-action=dhist][data-id=x]').first.click(); await C.esperar(pg, 700)
            await pg.locator('#sheet [data-action=edit][data-id=x]').first.click(); await pg.wait_for_selector('#sheet [data-action=debt-remove]', state='visible'); await C.esperar(pg, 400)
            await pg.click('#sheet [data-action=debt-remove]'); await pg.wait_for_selector('#confirmYes', state='visible'); await C.esperar(pg, 300)
            await pg.click('#confirmYes'); await C.esperar(pg, 900)
            antes = await pg.evaluate("()=>({debts:S.debts.filter(d=>!d.gone).map(d=>d.id),to:S.payments[0].to})")
            r = await guardar(pg, 33000); s1 = await pg.evaluate(ST); pide = await hoy_pide(pg)
            ok = antes['to'] == 'x' and 'x' not in antes['debts'] and s1['budget'] == 31400 and TODAS in s1['toasts'] and s1['t'] == 0 and pide == '₡16,400' and not errs
            caso('viejo', ok, dict(antes=antes, budget=s1['budget'], aviso=TODAS in s1['toasts'], termina=s1['t'], hoy=pide, tos=s1['tos'], errs=errs[:3])); await ctx.close()
        if 'm13' in solo:
            # K300 (m13 de Revisión 3): préstamo ₡100,000 al 36 %, póliza ₡6,000, cuota ₡27,000, ₡20,000 de la bienvenida, ₡150,000 escritos:
            # el aviso sale solo si «Terminás» dice este mes (con el mutante m13 guardaba ₡120,001 y decía «en 1 mes»)
            ctx, pg, errs = await abrir(C.estado([C.deuda('p', 'Préstamo', 'loan', 100000.0, 27000.0, 15, apr=36, ins=6000)], [pre('w1', 'onb', 20000, '2026-11-05')], budget=27000))
            r = await guardar(pg, 123000); s1 = await pg.evaluate(ST)
            ok = TODAS in s1['toasts'] and s1['t'] == 0 and s1['budget'] == 129000 and not errs
            caso('m13', ok, dict(budget=s1['budget'], aviso=TODAS in s1['toasts'], termina=s1['t'], errs=errs[:3])); await ctx.close()
        if 'tramos' in solo:
            # K302 (H5 de Revisión 3, revision/2026-12-02-k302-h5/; spec 6v8.108, viñeta de «Cuánto pago al mes»): con una sola deuda posible, «lo que se
            # debe» es el monto más chico hasta lo escrito, por los tramos de D1 (116-Q56). Para cada monto que se guarda, con ₡1 menos escrito ya no
            # sale el aviso y «Terminás» no dice este mes. K302=0 (window.__k302=false) tiene que fallar.
            SPEC = lambda: C.estado([C.deuda('p', 'Préstamo', 'loan', 24000.0, 27000.0, 15, apr=36, ins=6000)], [pre('w1', 'onb', 20000, '2026-11-05')], budget=27000)
            PEOR = lambda: C.estado([C.deuda('d0', 'Préstamo', 'loan', 65800.0, 68200.0, 20, apr=21, ins=4700)], [pre('w1', 'onb', 27700, '2026-11-10')], budget=68200)
            vis = {}; bien = True; ee = []
            async def una_vez(e, tot):
                ctx, pg, errs = await abrir(e); m = await pg.evaluate("()=>S.budget"); r = await guardar(pg, tot - m); s1 = await pg.evaluate(ST); pide = await hoy_pide(pg)
                await ctx.close(); return dict(escrito=tot, budget=s1['budget'], aviso=TODAS in s1['toasts'], termina=s1['t'], hoy=pide, tos=s1['tos'], abierta=s1['abierta']), errs
            for nom, e, tots, quiero in (('spec', SPEC, (48000, 80000), 44000), ('peor', PEOR, (110200,), None)):
                for tot in tots:
                    d, errs = await una_vez(e(), tot); ee += errs[:3]
                    x = d['budget']; ok = d['aviso'] and d['termina'] == 0 and not d['abierta'] and (x == quiero if quiero else x <= 93501)
                    d1, errs = await una_vez(e(), x - 1); ee += errs[:3]
                    ok = ok and not d1['aviso'] and d1['budget'] == x - 1 and d1['termina'] >= 1
                    vis[f'{nom}_{tot}'] = dict(d, menos_uno=d1); bien = bien and ok
            caso('tramos', bien and not ee, dict(vis, errs=ee[:3]))
        if 'varias_todas' in solo:
            # punto 10 (K298, voto de Wil 2 dic 00:50:36Z): Tarjeta ₡3,000 (mínimo ₡10,000) y Celular ₡2,000 (mínimo ₡5,000), ₡5,000 de la
            # bienvenida sin respuesta, ₡2,000 de más (₡7,110 escritos): se guarda lo escrito y se pregunta, sin aviso; «Tarjeta» recorta a ₡5,110 y
            # avisa (este mes); «Celular» deja ₡7,110 sin aviso («Terminás» el mes que viene). VARIAS=0 falla.
            vis = {}; bien = True; ee = []
            for resp, quiero in (('a', (5110, True, 0)), ('c', (7110, False, 1))):
                ctx, pg, errs = await abrir(CHICA()); r = await guardar(pg, 2000); s0 = await pg.evaluate(ST)
                if s0['botones']: await pg.click(f'#sheet [data-action=k261-to][data-id={resp}]'); await C.esperar(pg, 900)
                s1 = await pg.evaluate(ST)
                vis[resp] = dict(pregunta=s0['botones'], antes=[s0['budget'], s0['toasts']], despues=[s1['budget'], TODAS in s1['toasts'], s1['t'], s1['tos']])
                bien = bien and s0['botones'] == ['a', 'c'] and s0['budget'] == 7110 and not s0['toasts'] and (s1['budget'], TODAS in s1['toasts'], s1['t']) == quiero and s1['tos'].get('w1') == resp and not s1['abierta']
                ee += errs[:3]; await ctx.close()
            caso('varias_todas', bien and not ee, dict(vis, errs=ee[:3]))
        if 'varias_cerrar' in solo:
            # punto 10 c: el mismo estado; se cierra la pregunta con el fondo, atrás y Esc: queda ₡7,110, sin `to`, sin aviso, y Deudas lo dice
            vis = {}; bien = True; ee = []
            for modo in ('fondo', 'atras', 'esc'):
                ctx, pg, errs = await abrir(CHICA())
                await pg.evaluate("()=>{tab='debts';render(true)}"); await C.esperar(pg, 500)
                await pg.click('[data-action=budget]'); await pg.wait_for_selector('#sheet [data-action=budget-save]', state='visible'); await C.esperar(pg, 400)
                await C.llenar(pg, '#bAmt', '2000'); await C.esperar(pg, 200); await pg.click('#sheet [data-action=budget-save]'); await C.esperar(pg, 1200)
                s0 = await pg.evaluate(ST)
                if modo == 'fondo': await pg.mouse.click(200, 20)
                elif modo == 'atras': await pg.evaluate("()=>history.back()")
                else: await pg.keyboard.press('Escape')
                await C.esperar(pg, 900); s1 = await pg.evaluate(ST)
                plan = await pg.evaluate("()=>{const m=(document.getElementById('view').innerText||'').replace(/\\s+/g,' ').match(/TU PLAN (\\S+) al mes/);return m?m[1]:null}")
                vis[modo] = dict(pregunta=s0['botones'], budget=s1['budget'], aviso=TODAS in s1['toasts'], to=s1['tos'].get('w1'), plan=plan)
                bien = bien and s0['botones'] == ['a', 'c'] and s1['budget'] == 7110 and TODAS not in s1['toasts'] and s1['tos'].get('w1') is None and not s1['abierta'] and plan == '₡7,110'
                ee += errs[:3]; await ctx.close()
            caso('varias_cerrar', bien and not ee, dict(vis, errs=ee[:3]))
        if 'varias_reparte' in solo:
            # punto 10 a, camino 2 (la directora 2 dic 03:21:26Z; hallazgo 1 de Revisión 3, revision/2026-12-02-k261-tercera/): Préstamo ₡20,000
            # (cuota ₡30,000) y Tarjeta ₡3,000 (mínimo ₡5,000), ₡15,000 de la bienvenida sin respuesta. Con ₡53,424 escritos D1 «reparte» y lo
            # recortado (₡23,424) «pregunta»: se guarda lo escrito, sin aviso, y sale la pregunta; «Préstamo» recorta a ₡38,090 y «Tarjeta» a
            # ₡38,334, con el aviso y este mes. ₡38,423 (lo escrito pregunta) y ₡38,424 (antes no preguntaba y guardaba ₡23,424) dan lo mismo.
            # Con la primera forma (K298B=0) guardaba ₡23,424 con el aviso sin preguntar, y la respuesta lo desmentía. Cerrar sin contestar deja lo escrito.
            DOS = lambda: C.estado([C.deuda('p', 'Préstamo', 'loan', 20000.0, 30000.0, 15, apr=20), C.deuda('t', 'Tarjeta', 'card', 3000.0, 5000.0, 20, apr=36)],
                                   [pre('w1', 'x1', 15000, '2026-11-03')], budget=23500)
            vis = {}; bien = True; ee = []; QUIERO = {'p': 38090, 't': 38334}
            for tot in (53424, 38424, 38423):
                for resp in ('p', 't', None):
                    if resp is None and tot != 53424: continue
                    ctx, pg, errs = await abrir(DOS()); m = await pg.evaluate("()=>mins()")
                    r = await guardar(pg, tot - m); s0 = await pg.evaluate(ST)
                    if resp and s0['botones']: await pg.click(f'#sheet [data-action=k261-to][data-id={resp}]'); await C.esperar(pg, 900)
                    elif resp is None: await pg.keyboard.press('Escape'); await C.esperar(pg, 900)
                    s1 = await pg.evaluate(ST)
                    ok0 = s0['botones'] == ['p', 't'] and s0['budget'] == tot and TODAS not in s0['toasts'] and s0['tos'].get('w1') is None
                    ok1 = ((s1['budget'], TODAS in s1['toasts'], s1['t'], s1['tos'].get('w1')) == (QUIERO[resp], True, 0, resp)) if resp else \
                          (s1['budget'] == tot and TODAS not in s1['toasts'] and s1['tos'].get('w1') is None)
                    vis[f'{tot}_{resp or "cerrar"}'] = dict(m=m, pregunta=s0['botones'], antes=[s0['budget'], TODAS in s0['toasts']], despues=[s1['budget'], TODAS in s1['toasts'], s1['t'], s1['tos'].get('w1')])
                    bien = bien and ok0 and ok1 and not s1['abierta']; ee += errs[:3]; await ctx.close()
            caso('varias_reparte', bien and not ee, dict(vis, errs=ee[:3]))
        if 'rehacer_viejo' in solo:
            # K306 (hallazgo 2 de Revisión 3; regla 5 de D1, v7.59: «La respuesta se guarda como `to` en todos los pagos huérfanos»): estado de
            # varias_reparte con el pago contestado a una deuda que después se quitó (to='x'); «Rehacer el plan» desde Deudas, ₡33,424 en total,
            # el paso 5 pregunta, «Préstamo», «Listo»: el pago queda con to='p' y todo da lo mismo que sin el `to` viejo («Terminás» el mes que viene,
            # Hoy ₡15,334). K306=0 (window.__k306=false) tiene que fallar (quedaba 'x', este mes y ₡20,334).
            async def rehacer(viejo):
                e = C.estado([C.deuda('p', 'Préstamo', 'loan', 20000.0, 30000.0, 15, apr=20), C.deuda('t', 'Tarjeta', 'card', 3000.0, 5000.0, 20, apr=36)],
                             [pre('w1', 'x1', 15000, '2026-11-03', **(dict(to='x') if viejo else {}))], budget=23500)
                r, errs = await rehacer_por_toques(e, 33424, 'p')
                return dict(pregunto=bool(r['pregunto']), budget=r['budget'], to=r['tos'].get('w1'), termina=r['termina'], hoy=r['hoy']), errs
            v, e1 = await rehacer(True); l, e2 = await rehacer(False)
            ok = v['pregunto'] and l['pregunto'] and v['to'] == 'p' and l['to'] == 'p' and v['budget'] == l['budget'] == 33424 and v['termina'] == l['termina'] == 1 and v['hoy'] == l['hoy'] == '₡15,334' and not e1 and not e2
            caso('rehacer_viejo', ok, dict(viejo=v, limpio=l, errs=(e1 + e2)[:3]))
        P5 = lambda: C.deuda('p', 'Préstamo', 'loan', 20000.0, 30000.0, 15, apr=20)
        T5 = lambda: C.deuda('t', 'Tarjeta', 'card', 3000.0, 5000.0, 20, apr=36)
        U5 = lambda: C.deuda('u', 'Celular', 'card', 20000.0, 5000.0, 25, apr=30)
        if 'rehacer_vigente' in solo:
            # K306, hueco de Revisión 3 (cuarta vuelta, revision/2026-12-02-k261-cuarta/, caso B del revisor): «Un `to` a una deuda que sigue en la lista
            # no se toca». Pago contestado «Celular» (sigue en la lista) y otro sin respuesta; «Rehacer el plan» sin tocar el monto (₡30,000), el paso 5
            # pregunta por el segundo, «Préstamo», «Listo»: Celular se queda, «Terminás» en 1 mes, Hoy ₡20,000. Con M7 (K306 pisa todo `to`) el primero
            # pasa a Préstamo: «en unos 2 meses», Hoy ₡5,000.
            r, errs = await rehacer_por_toques(C.estado([P5(), T5(), U5()], [pre('w1', 'x1', 15000, '2026-11-03', to='u'), pre('w2', 'x2', 10000, '2026-11-05')], budget=30000), None, 'p')
            ok = r['pregunto'] == [['p', 't']] and r['tos'].get('w1') == 'u' and r['tos'].get('w2') == 'p' and r['budget'] == 30000 and r['termina'] == 1 and r['hoy'] == '₡20,000' and not errs
            caso('rehacer_vigente', ok, dict(r, errs=errs[:3]))
        if 'rehacer_mezcla' in solo:
            # caso C del revisor: un `to` viejo (deuda quitada) y uno vigente; «Tarjeta»: el viejo pasa a Tarjeta, el vigente sigue en Celular.
            r, errs = await rehacer_por_toques(C.estado([P5(), T5(), U5()], [pre('w1', 'x1', 15000, '2026-11-03', to='x'), pre('w2', 'x2', 10000, '2026-11-05', to='u')], budget=30000), None, 't')
            ok = r['pregunto'] == [['p', 't']] and r['tos'].get('w1') == 't' and r['tos'].get('w2') == 'u' and r['termina'] == 1 and r['hoy'] == '₡20,334' and not errs
            caso('rehacer_mezcla', ok, dict(r, errs=errs[:3]))
        if 'rehacer_cuotas' in solo:
            # caso D del revisor (M10): un `to` a una compra a cuotas que sigue en la lista: D1 no lo cuenta, el paso 5 pregunta y K306 lo reescribe
            # («Préstamo»): queda 'p' y D1 sale de «pregunta». Con M10 (sin la excepción de cuotas) queda 'k' y D1 en «pregunta».
            K5 = lambda: C.deuda('k', 'Tele a cuotas', 'cuotas', 60000.0, 10000.0, 10, apr=0)
            r, errs = await rehacer_por_toques(C.estado([P5(), T5(), K5()], [pre('w1', 'x1', 15000, '2026-11-03', to='k')], budget=33424), None, 'p')
            ok = r['pregunto'] == [['p', 't']] and r['tos'].get('w1') == 'p' and r['modo'] != 'ask' and r['budget'] == 33424 and r['hoy'] == '₡10,000' and not errs
            caso('rehacer_cuotas', ok, dict(r, errs=errs[:3]))
        if 'varias_sin_tocar' in solo:
            # K305, hueco 1 de Revisión 3: punto 10 b con el campo sin tocar. Estado CHICA, ₡2,000 de más, se cierra la pregunta; «Guardar» otra vez
            # sin tocar el campo y se contesta «Tarjeta»: el monto no se cambió en el campo, así que no se recorta ni se avisa (queda ₡7,110).
            ctx, pg, errs = await abrir(CHICA()); r = await guardar(pg, 2000); await pg.keyboard.press('Escape'); await C.esperar(pg, 900)
            r2 = await guardar(pg); s0 = await pg.evaluate(ST)
            if s0['botones']: await pg.click('#sheet [data-action=k261-to][data-id=a]'); await C.esperar(pg, 900)
            s1 = await pg.evaluate(ST)
            ok = s0['botones'] == ['a', 'c'] and s1['budget'] == 7110 and TODAS not in s1['toasts'] and s1['tos'].get('w1') == 'a' and not s1['abierta'] and not errs
            caso('varias_sin_tocar', ok, dict(pregunta=s0['botones'], budget=s1['budget'], aviso=TODAS in s1['toasts'], to=s1['tos'].get('w1'), errs=errs[:3])); await ctx.close()
        await b.close()
    print(f'k261: {casos - len(malos)} de {casos} casos' + (' · fallan ' + ', '.join(malos) if malos else ''))
    sys.exit(1 if malos else 0)
asyncio.run(main())
