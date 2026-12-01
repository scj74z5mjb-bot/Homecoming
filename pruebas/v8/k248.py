"""v7.116 · spec 6v8.115 (K248; Wil 1 dic 02:27:14Z, «Sí, antes de la beta»): la nota del paso 2 de Armá tu plan («Con eso terminás unos
{n} meses antes…» wz2_sooner, o «…casi en la misma fecha» wz2_same) sale de la misma cuenta que «Terminás» de Tu plan: n = meses de Tu plan con
los mínimos − meses con lo escrito (meses de calendario, planEndQ).

Casos (reloj 15 nov 2026):
  fijo     el caso de Revisión 2 (revision/2026-11-30-k236/guiones/sonda_h1rev.py): Tarjeta Azul ₡40,000 al 36 %, mínimo ₡10,000, ₡4,000
           anotados; Préstamo Dos ₡25,000 al 0 %, cuota ₡12,000 pagada; ₡70,000 en la bienvenida. Con ₡1,000, ₡2,000 y ₡5,000 de más la
           nota es wz2_same, letra por letra (ES y EN), y Tu plan dice los mismos meses con los mínimos y con lo escrito. Antes: «1 mes antes».
  barrido  la referencia aparte de Revisión 2 para K236 (v8/k248/ref236.py, copiada sin cambios, md5 9f52f833), semilla 236, 40 escenarios,
           tres montos y uno más por escenario (como revision/2026-11-30-k236/guiones/nota236.py): cada nota dice n = lo que baja Tu plan
           (0 si es wz2_same). Se exige 0 distintas y al menos 100 notas leídas.
Mutante: K248=0 (window.__k248 = false) hace fallar los dos casos. Con la punta af5d1e2c (app 09148cf4) fallan los dos.
Spec 6v8.117 (K253, Wil 1 dic 04:10:59Z, opción 1):
  sin_interes  el caso de la tarjeta (revision/2026-12-01-k248, anexo de H2; reloj 13 nov, sin pagar noviembre): préstamo al 0 %, saldo ₡90,000,
               cuota ₡30,000, ₡5,000 de más. La nota es wz2_ends con la cuenta de Tu plan: «Con eso terminás en 2 meses (enero de 2027).» y
               «With that you finish in 2 months (January 2027).»; Tu plan dice los mismos meses con ₡30,000 y con ₡35,000. El caso fijo de arriba
               (el interés baja) es el control: sigue con wz2_same.
Mutante: K253=0 (window.__k253 = false) hace fallar sin_interes. Con la punta f14bbb74 (app 3b4379c0) falla sin_interes.
Spec 6v8.115 punto 6 (H1 de la Revisión 2 de K248, «Infinity» con un adelanto):
  infinito          el caso de Revisión 2 (revision/2026-12-01-k248/guiones/caso_fijo_inf.py, reloj 13 nov): préstamo ₡10,700 al 24 %, cuota ₡20,000,
                    pagó la de noviembre y adelantó ₡5,000 de la de diciembre. Paso 2 con ₡6,000 de más: wz2_ends (el interés no baja, 6v8.117)
                    «Con eso terminás en 1 mes (diciembre de 2026).»; con ₡0: «Pagando ₡10,914 al mes, terminás en 1 mes (diciembre de 2026).»; Tu plan con ₡10,914: «Terminás todo en 1 mes.». En ninguna «Infinity», «NaN» ni «undefined».
  infinito_barrido  300 estados al azar (semilla 2486) con préstamos y tarjetas, pagos de este mes y adelantos, cuatro pagos al mes por estado
                    (los mínimos, más un poco, el guardado y uno grande): planEndQ con y sin el arreglo (window.__k248h). Donde sin el arreglo da un
                    número, con el arreglo da el mismo (meses y corrimiento); donde daba Infinity y simulate termina, da un número. Se exige al menos
                    un Infinity de antes.
Mutante: K248H=0 (window.__k248h = false) hace fallar infinito e infinito_barrido. Con la punta c0d090d9 (app 9e089131) falla infinito; con 007e1ebc también.
Spec 6v8.115 punto 7 (K252 b, hallazgo de Revisión 2 sobre K252, 1 dic):
  infinito_intereses  el caso de infinito con ₡10,914, ₡12,000 y ₡15,000 al mes, en Progreso por la pantalla (tarjeta «Tus intereses» y su hoja):
                      «Con tu plan» y «Solo el mínimo» con la misma base (₡214 y ₡214), sin «Con tu plan te ahorrás» en la tarjeta ni monto
                      de ahorro en la hoja. Antes: «te ahorrás ₡100» (₡214 contra ₡314).
  infinito_barrido    mide además, donde el punto 6 actúa (Infinity sin el arreglo, número con él), que minVsPlan().B es «solo el mínimo» desde
                      el saldo de hoy (simulate de cada deuda con soloMin), y exige que el punto 6 actúe al menos una vez.
Mutante: K252B=0 (window.__k252b = false) hace fallar los dos. Con la punta c8d3ba49 (app 8711a4a6) fallan los dos.
Desde 6v8.120 (K252, Wil 1 dic 07:32:25Z, «1. Mes del día 1, sin comparar»; deja sin efecto el punto 7): donde actúa el punto 6, «Tus intereses»
no compara. infinito_intereses pide minVsPlan() = null y una tarjeta y una hoja sin «Con tu plan», «Solo el mínimo» ni «te ahorrás»;
infinito_barrido pide minVsPlan() = null donde actúa el punto 6. Mutante: K252SC=0 (window.__k252sc = false) hace fallar los dos.
Uso (desde pruebas/): CHROME=… python v8/k248.py   (APPDIR=carpeta de la app; SOLO=fijo|barrido|sin_interes|infinito|infinito_intereses|infinito_barrido). Usa assert; solo Chromium;
tarda unos 6 min; no comprobado en iPhone.
"""
import asyncio, json, os, random, re, sys, types

AQUI = os.path.dirname(os.path.abspath(__file__)); PR = os.path.dirname(AQUI)
os.environ['PRUEBAS'] = PR
APP = os.environ.get('APPDIR') or os.path.join(os.path.dirname(PR), 'app')
REF = os.path.join(AQUI, 'k248', 'ref236.py')
sys.argv = [REF, APP, '/dev/null']
_src = open(REF, encoding='utf-8').read(); _src = _src[:_src.index('\nasync def main')]
M = types.ModuleType('ref236'); M.__file__ = REF; exec(compile(_src, REF, 'exec'), M.__dict__)
C = M.C
INIT = ('window.__k248=false',) if os.environ.get('K248') == '0' else ()
if os.environ.get('K253') == '0':
    INIT = INIT + ('window.__k253=false',)
if os.environ.get('K248H') == '0':
    INIT = INIT + ('window.__k248h=false',)
if os.environ.get('K252B') == '0':
    INIT = INIT + ('window.__k252b=false',)
if os.environ.get('K252SC') == '0':
    INIT = INIT + ('window.__k252sc=false',)
SOLO = os.environ.get('SOLO', '')
RELOJ = '2026-11-15T10:00:00-06:00'
RX_N = re.compile(r'(?:terminás|you finish about) (\d+) (?:mes|meses|month|months) (?:antes|sooner)')
SAME = {'es': 'Con eso pagás menos intereses, aunque terminás casi en la misma fecha.',
        'en': 'With that you pay less interest, though you finish around the same date.'}
TXT = "()=>((document.querySelector('#view')||{}).innerText||'').replace(/\\s+/g,' ')"


async def paso2(pg, est, mas=None, X=None):
    """Armá tu plan por los botones hasta el paso 2; lo de más con fill; devuelve (mínimos, texto de la nota)."""
    e = json.loads(json.dumps(est)); e['planDone'] = False
    await pg.evaluate("(e)=>{try{closeSheet(true)}catch(_){};wiz=null;S=JSON.parse(JSON.stringify(e));save(true);wizOpen()}", e)
    await C.esperar(pg, 300)
    for _ in range(10):
        if await pg.evaluate("()=>wiz&&wiz.step") == 2 and await pg.locator('#wBudget').count():
            break
        await pg.locator('.wiz [data-action=wiz-next]').first.click(); await C.esperar(pg, 400)
    assert await pg.evaluate("()=>wiz&&wiz.step") == 2, 'no llegó al paso 2'
    mins = await pg.evaluate("()=>wizMins(wizAll())")
    if mas is None:
        mas = max(0, round(X - mins))
    await pg.fill('#wBudget', ''); await C.esperar(pg, 150)
    await pg.fill('#wBudget', str(mas)); await C.esperar(pg, 500)
    nota = await pg.evaluate("()=>((document.querySelector('#wBudgetR')||{}).innerText||'').replace(/\\s+/g,' ').trim()")
    return mins, nota


def n_de(nota, lang='es'):
    m = RX_N.search(nota or '')
    if m:
        return int(m.group(1))
    if SAME[lang] in (nota or ''):
        return 0
    if (nota or '').startswith(('Con eso terminás ', 'With that you finish ')):   # wz2_ends: con los mínimos no termina, o (6v8.117, K253) misma fecha sin bajar el interés
        return 'ends'
    return None


def fijo_est():
    ds = [C.deuda('T', 'Tarjeta Azul', 'card', 40000, 10000, 10, apr=36), C.deuda('L', 'Préstamo Dos', 'loan', 25000, 12000, 12, apr=0)]
    ps = [C.pago('a', 'T', '2026-11-10', 4000), C.pago('b', 'L', '2026-11-12', 12000), dict(C.pago('w', 'onb', '2026-11-03', 70000), pre=1)]
    e = C.estado(ds, ps, budget=0, salary=900000); e['planDone'] = False
    return e


async def fijo(b):
    est = fijo_est(); malos = []
    for lang in ('es', 'en'):
        e = dict(est, lang=lang)
        ctx, pg, errs = await C.abrir(b, e, reloj=RELOJ, lang=lang, carpeta=APP, fijo=True, init=INIT)
        r0 = await M.tu_plan(pg, e, 22000); m0 = M.meses_de(M.RX_PLAN.search(r0['v'])) if lang == 'es' else None
        for mas in (1000, 2000, 5000):
            mins, nota = await paso2(pg, e, mas=mas)
            ok = mins == 22000 and nota == SAME[lang]
            if lang == 'es':
                rx = await M.tu_plan(pg, e, 22000 + mas); mx = M.meses_de(M.RX_PLAN.search(rx['v']))
                ok = ok and m0 is not None and m0 == mx
            print(f'fijo {lang} +{mas}: mínimos {mins} · nota «{nota}»' + (f' · Tu plan {m0} y {mx} meses' if lang == 'es' else ''), 'OK' if ok else 'FALLA', flush=True)
            if not ok:
                malos.append((lang, mas, nota))
        assert not errs, errs[:3]
        await ctx.close()
    assert not malos, malos
    print('fijo: 6 de 6')


async def barrido(b):
    rnd = random.Random(236); casos = [M.escenario(rnd, i) for i in range(40)]
    cuenta = dict(notas=0, igual=0, distinta=0, sin_nota=0); malos = []
    ctx, pg, errs = await C.abrir(b, casos[0]['est'], reloj=M.RELOJ, carpeta=APP, fijo=True, init=INIT)
    for c in casos:
        est = c['est']
        r0 = await M.tu_plan(pg, est, c['mins']); m0 = M.meses_de(M.RX_PLAN.search(r0['v']))
        for X in sorted({round(c['mins'] + (c['W'] - c['mins']) * f) for f in (.25, .5, 1)} | {c['W'] + 1}):
            if X <= c['mins']:
                continue
            _, nota = await paso2(pg, est, X=X)
            n = n_de(nota)
            if n in (0, 'ends') and m0 is not None:   # 6v8.117 (K253): «pagás menos intereses» solo si el interés baja ₡1 o más
                baja = await pg.evaluate("(X)=>{const W=wizAll(),m=wizMins(W),mt=wiz.method||'snowball';return Math.round(simulate(W,m,mt).interest-simulate(W,X,mt).interest)}", X)
                if (n == 0) != (baja >= 1):
                    cuenta['interes_mal'] = cuenta.get('interes_mal', 0) + 1
                    malos.append(dict(i=c['i'], X=X, k253='same sin bajar' if n == 0 else 'ends bajando', baja=baja, txt=nota[:120]))
                else:
                    cuenta['interes_bien'] = cuenta.get('interes_bien', 0) + 1
            if n is None or (n == 'ends' and m0 is None):
                cuenta['sin_nota'] += 1; continue
            if n == 'ends':
                n = 0; cuenta['ends'] = cuenta.get('ends', 0) + 1
            r = await M.tu_plan(pg, est, X); mx = M.meses_de(M.RX_PLAN.search(r['v']))
            cuenta['notas'] += 1
            if m0 is not None and mx is not None and n == max(0, m0 - mx) and m0 - mx >= 0:
                cuenta['igual'] += 1
            else:
                cuenta['distinta'] += 1
                malos.append(dict(i=c['i'], X=X, modo=r.get('modo'), nota=n, baja_tu_plan=None if None in (m0, mx) else m0 - mx, txt=nota[:120]))
    assert not errs, errs[:3]
    await ctx.close()
    print('barrido', json.dumps(cuenta, ensure_ascii=False))
    for x in malos[:6]:
        print('MAL', json.dumps(x, ensure_ascii=False))
    assert cuenta['notas'] >= 100, cuenta
    assert cuenta['distinta'] == 0, f"{cuenta['distinta']} de {cuenta['notas']} notas distintas de Tu plan"
    assert cuenta.get('interes_mal', 0) == 0, f"{cuenta.get('interes_mal')} notas con la regla del interés al revés (6v8.117)"
    print(f"barrido: {cuenta['igual']} de {cuenta['notas']} notas iguales a Tu plan")


ENDS = {'es': 'Con eso terminás en 2 meses (enero de 2027).', 'en': 'With that you finish in 2 months (January 2027).'}


async def sin_interes(b):
    malos = []
    for lang in ('es', 'en'):
        e = C.estado([C.deuda('p', 'Préstamo', 'loan', 90000, 30000, 20, apr=0)], [], budget=30000, salary=900000, lang=lang)
        ctx, pg, errs = await C.abrir(b, e, reloj='2026-11-13T10:00:00-06:00', lang=lang, carpeta=APP, fijo=True, init=INIT)
        mins, nota = await paso2(pg, e, mas=5000)
        I = await pg.evaluate("()=>{const W=wizAll(),m=wizMins(W),mt=wiz.method||'snowball';return [simulate(W,m,mt).interest,simulate(W,m+5000,mt).interest]}")
        ok = mins == 30000 and nota == ENDS[lang] and I == [0, 0]
        if lang == 'es':
            r0 = await M.tu_plan(pg, e, 30000); r1 = await M.tu_plan(pg, e, 35000)
            m0, m1 = M.meses_de(M.RX_PLAN.search(r0['v'])), M.meses_de(M.RX_PLAN.search(r1['v']))
            ok = ok and m0 == m1 == 2
        print(f'sin_interes {lang}: mínimos {mins} · intereses {I} · nota «{nota}»' + (f' · Tu plan {m0} y {m1} meses' if lang == 'es' else ''), 'OK' if ok else 'FALLA', flush=True)
        if not ok:
            malos.append((lang, nota))
        assert not errs, errs[:3]
        await ctx.close()
    assert not malos, malos
    print('sin_interes: 2 de 2')
def inf_est(lang='es'):
    ds = [C.deuda('p', 'Préstamo', 'loan', 10700.0, 20000.0, 15, apr=24)]
    ps = [C.pago('n1', 'p', '2026-11-02', 20000.0, interest=700.0), C.pago('a1', 'p', '2026-11-09', 5000.0, interest=0, mes='2026-12')]
    e = C.estado(ds, ps, budget=20000, salary=900000, essentials=300000, lang=lang); e['startAt'] = '2026-10-01'
    return e


MALO = re.compile(r'Infinity|NaN|undefined')


async def infinito(b):
    est = inf_est(); malos = []
    ctx, pg, errs = await C.abrir(b, est, reloj='2026-11-13T10:00:00-06:00', lang='es', carpeta=APP, fijo=True, init=INIT)
    mins, nota6 = await paso2(pg, est, mas=6000)
    _, nota0 = await paso2(pg, est, mas=0)
    r = await M.tu_plan(pg, est, 10914); v = r['v']; m = M.meses_de(M.RX_PLAN.search(v))
    i = v.find('Terminás'); tp = v[i:i + 60] if i >= 0 else v[:120]
    print(f'infinito: mínimos {mins} · +6,000 «{nota6}» · +0 «{nota0}» · Tu plan «{tp}»', flush=True)
    if mins != 10914: malos.append(('mínimos', mins))
    if nota6 != 'Con eso terminás en 1 mes (diciembre de 2026).': malos.append(('nota +6000', nota6))   # wz2_ends: el interés no baja (6v8.117, K253)
    if nota0 != 'Pagando ₡10,914 al mes, terminás en 1 mes (diciembre de 2026).': malos.append(('nota +0', nota0))
    if m != 1: malos.append(('Tu plan', tp))
    for x in (nota6, nota0, v):
        if MALO.search(x): malos.append(('Infinity/NaN', MALO.search(x).group(0)))
    assert not errs, errs[:3]
    await ctx.close()
    assert not malos, malos
    print('infinito: 4 de 4 (paso 2 con ₡6,000 y con ₡0, Tu plan, sin Infinity)')


INT = r"""()=>{const V=minVsPlan();return {V:V?{A:V.A,B:V.B,save:V.save,never:V.never}:null,card:((document.getElementById('intCard')||{}).innerText||'').replace(/\s+/g,' ')}}"""


async def infinito_intereses(b):
    malos = []; vistos = []
    for bud in (10914, 12000, 15000):
        est = inf_est(); est['budget'] = bud; est['planDone'] = True
        ctx, pg, errs = await C.abrir(b, est, reloj='2026-11-13T10:00:00-06:00', lang='es', carpeta=APP, fijo=True, init=INIT, W=440, H=956)
        await C.ir(pg, 'progress'); await C.esperar(pg, 400)
        r = await pg.evaluate(INT); hoja = ''
        loc = pg.locator('#intCard [data-action], #intCard button, #intCard .door')
        if await loc.count():
            await loc.last.scroll_into_view_if_needed(); await loc.last.click(); await C.esperar(pg, 600)
            hoja = (await pg.evaluate("()=>(document.getElementById('sheet')||{}).innerText||''")).replace('\n', ' | ')
        V = r['V']; vistos.append((bud, V, r['card'][:120], hoja[:400]))
        print(f'infinito_intereses ₡{bud}: minVsPlan {V} · tarjeta «{r["card"][:120]}» · hoja «{hoja[:400]}»', flush=True)
        if V is not None: malos.append((bud, 'minVsPlan (6v8.120 punto 3: no compara)', V))
        if 'te ahorrás' in r['card'] or 'Con tu plan' in r['card']: malos.append((bud, 'tarjeta', r['card'][:120]))
        if 'Con tu plan' in hoja or 'Solo el mínimo' in hoja or 'te ahorrás' in hoja: malos.append((bud, 'hoja', hoja[:200]))
        for x in (r['card'], hoja):
            if MALO.search(x): malos.append((bud, 'Infinity/NaN', MALO.search(x).group(0)))
        assert not errs, errs[:3]
        await ctx.close()
    assert not malos, malos
    print('infinito_intereses: 3 de 3 (₡10,914, ₡12,000 y ₡15,000: «Tus intereses» no compara, 6v8.120)')


def inf_azar(rnd):
    ds = []; ps = []
    for j in range(rnd.randint(1, 3)):
        ty = rnd.choice(['loan', 'loan', 'card']); cu = rnd.randint(5, 60) * 1000
        bal = float(rnd.choice([rnd.randint(1, 3) * cu // 2, rnd.randint(2, 40) * cu // 3, rnd.randint(1000, cu)]))
        apr = rnd.choice([0, 12, 24, 36]); ins = rnd.choice([0, 0, 2000]) if ty == 'loan' and cu > 4000 else 0
        mn = float(cu if ty == 'loan' else max(3000, round(bal * .05)))
        ds.append(C.deuda(f'd{j}', f'D{j}', ty, bal, mn, rnd.randint(1, 28), apr=apr, ins=ins))
        if rnd.random() < .6:
            ps.append(C.pago(f'r{j}', f'd{j}', '2026-11-0' + str(rnd.randint(1, 9)), mn, interest=round(bal * apr / 1200)))
        if rnd.random() < .6:
            ps.append(C.pago(f'a{j}', f'd{j}', '2026-11-1' + str(rnd.randint(0, 2)), float(rnd.choice([rnd.randint(1, int(mn)), round(mn / 2), mn])), interest=0, mes='2026-12'))
    e = C.estado(ds, ps, budget=sum(d['min'] for d in ds) + rnd.choice([0, 1000, 5000, 20000]), method=rnd.choice(['snowball', 'avalanche']))
    e['startAt'] = '2026-09-01'
    return e


PEQ = """(e)=>{S=JSON.parse(JSON.stringify(e));save(true);const mt=S.method,mins=S.debts.reduce((t,d)=>t+dueMin(d),0),out=[];
 for(const b of [Math.round(mins),Math.round(mins)+1000,Math.round(S.budget),Math.round(mins)*3]){const P=simulate(S.debts,b,mt);if(!P.ok){out.push({b,sim:false});continue;}
  const mp=monthPayments(S.debts,b,mt),k=window.__k248h;window.__k248h=false;let e0;try{e0=planEndQ(S.debts,b,mt,P,mp)}finally{window.__k248h=k}
  const e1=planEndQ(S.debts,b,mt,P,mp);let mv=null;
  if(!isFinite(e0.m)&&isFinite(e1.m)){const bb=S.budget;S.budget=b;let V;try{V=minVsPlan()}finally{S.budget=bb}let Bh=0,nh=0;S.debts.forEach(d=>{if(!(d.balance>.005))return;const r=simulate([{...d,xc:0}],dueMin(d),mt,{soloMin:1});if(r.ok)Bh=cents(Bh+r.interest);else nh++;});
   mv={B:V&&!(V.never&&V.never.length)?V.B:null,A:V?V.A:null,Bh:nh?null:Math.round(Bh),nulo:!V}} /* K252 b (6v8.115 punto 7): «solo el mínimo» desde el saldo de hoy */
  out.push({b,sim:true,m0:isFinite(e0.m)?e0.m:null,sh0:e0.sh||0,m1:isFinite(e1.m)?e1.m:null,sh1:e1.sh||0,mv});}
 return {adv:S.debts.some(d=>advP(d,localISO().slice(0,7))>.005),out}}"""


async def infinito_barrido(b):
    rnd = random.Random(2486); N = int(os.environ.get('N', '300'))
    cuenta = dict(estados=0, con_adelanto=0, pagos=0, numero_antes=0, igual=0, infinito_antes=0, numero_ahora=0, k252_actua=0, base_igual=0); malos = []
    ctx, pg, errs = await C.abrir(b, inf_azar(rnd), reloj='2026-11-13T10:00:00-06:00', carpeta=APP, fijo=True, init=INIT)
    for i in range(N):
        r = await pg.evaluate(PEQ, inf_azar(rnd)); cuenta['estados'] += 1; cuenta['con_adelanto'] += r['adv']
        for x in r['out']:
            if not x['sim']:
                continue
            cuenta['pagos'] += 1
            if x['m0'] is not None:
                cuenta['numero_antes'] += 1
                if (x['m1'], x['sh1']) == (x['m0'], x['sh0']): cuenta['igual'] += 1
                else: malos.append(dict(i=i, **x))
            else:
                cuenta['infinito_antes'] += 1
                if x['m1'] is not None: cuenta['numero_ahora'] += 1
                else: malos.append(dict(i=i, **x))
            if x.get('mv') is not None:
                cuenta['k252_actua'] += 1; mv = x['mv']
                if mv['nulo']: cuenta['base_igual'] += 1   # 6v8.120 punto 3: donde actúa el punto 6, «Tus intereses» no compara
                else: malos.append(dict(i=i, por='minVsPlan', **x))
    assert not errs, errs[:3]
    await ctx.close()
    print('infinito_barrido', json.dumps(cuenta, ensure_ascii=False))
    for x in malos[:6]:
        print('MAL', json.dumps(x, ensure_ascii=False))
    assert cuenta['infinito_antes'] >= 1, 'el azar no dio ningún Infinity de antes'
    assert cuenta['k252_actua'] >= 1, 'el punto 6 no actuó en ningún estado (K252 b no se midió)'
    assert not malos, f'{len(malos)} distintos'
    print(f"infinito_barrido: {cuenta['igual']} de {cuenta['numero_antes']} iguales; {cuenta['numero_ahora']} de {cuenta['infinito_antes']} Infinity ahora con número; «Tus intereses» no compara donde actúa el punto 6 (6v8.120) {cuenta['base_igual']} de {cuenta['k252_actua']}")


async def main():
    from playwright.async_api import async_playwright
    casos = [('fijo', fijo), ('barrido', barrido), ('sin_interes', sin_interes), ('infinito', infinito), ('infinito_intereses', infinito_intereses), ('infinito_barrido', infinito_barrido)]
    res = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=C.CHROME)
        for nom, f in casos:
            if SOLO and nom not in SOLO.split(','):
                continue
            try:
                await f(b); res.append((nom, True))
            except AssertionError as e:
                print(nom, 'FALLA', str(e)[:600], flush=True); res.append((nom, False))
        await b.close()
    ok = sum(1 for _, x in res if x)
    print(f'k248: {ok} de {len(res)} casos pasan' + (' (' + ', '.join(INIT) + ')' if INIT else ''))
    sys.exit(0 if ok == len(res) else 1)

asyncio.run(main())
