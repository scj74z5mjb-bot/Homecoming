"""spec 6v8.120 (K252; Wil 1 dic 07:32:25Z, «1. Mes del día 1, sin comparar»): donde actúa 6v8.115 punto 6 (un adelanto de este mes y con
balAdv el plan no termina), «Terminás» es el mes que la app dirá el día 1 del mes que viene, y «Tus intereses» no compara.
Todo estado entra como al abrir la app: localStorage con la clave, load(), bgBoot(), capTexts() y dropOnb() (K265; Revisión 3, punto 7 de su
referencia revision/2026-12-01-k252-ref/INFORME.md: escrito directo en S, la deuda de la bienvenida y los saldos de menos de ₡1 dan otra cosa).
Los 535 estados son de Revisión 2 (revision/2026-12-01-k252-k253/guiones/portatil/casos_h2_535.json, md5 beb9667a), copiados en v8/k252/ con solo
j, b, dic1 y estado; v8/k252/gen_r9.json son los 600 del generador de la medida (constructor/2026-12-01-k252-dia1/sonda_dia1.py, semillas 2486 y
2487, md5 92d4d0f3). Reloj 13 nov 2026. Casos (entre paréntesis, el punto de la referencia de Revisión 3):
  carga       (7) 42 de los 535: el estado puesto así en la página es igual que abriendo la app con él.
  dia1        (1, 2, 3, 4, 8) en los 535 con su pago al mes: el punto 6 actúa; el 13 nov el mes (meses de calendario, con sh + 1) es el que la
              misma app dice con el reloj en el 1 dic, y minVsPlan() da null; el 1 dic, igual con y sin 6v8.120. Dice además cuántos coinciden
              con el dic1 del archivo (escrito sin load(): no se exige).
  pantallas   (3, 8, 9, 12) el caso de infinito de v8/k248.py (préstamo ₡10,700 al 24 %, cuota ₡20,000, pagó noviembre y adelantó ₡5,000),
              ES y EN, ₡10,914 y ₡16,013: Tu plan plan_end_one, el paso 5 (por los toques) «dic.»/«Dec» y tlIn(1), «Tus intereses» y su hoja sin
              comparar; con ₡16,014 compara como antes (control). Sin «Infinity», «NaN» ni «undefined».
  fuera       (2) en los 535 con otros pagos al mes: donde el punto 6 no actúa, mes y minVsPlan iguales con y sin 6v8.120. Al menos 100 pares.
  h3          (5) el caso H3 de Revisión 2, ₡20,914 y ₡24,000: el adelanto de la compra no mueve el mes.
  dia1_real   (1, 4) 40 de los 535 y H3: el 13 nov el mismo mes que el 1 dic; el 1 dic compara como antes.
  otra_debe   (11) las variantes de los 535 con otra deuda sin pagar noviembre: el mes nunca es antes que el de la app el 1 dic con noviembre
              pagado (6v8.120 punto 4). Al menos 100 pares.
  regla9      (5) en los 600 del generador, quitando cada adelanto: «Terminás» se queda o pasa a un mes antes, nunca después; y se mueven
              solo los 2 pares de 6v8.120 punto 5 (g2486-62 y g2486-209; con window.__k252d1 = false, 24 de 78; punto 10 c).
  filas       (6v8.120 punto 10 a) en los 535, sus variantes 535v y el generador: cada fila de Tu lista el 13 nov es la del 1 dic y la última es
              «Terminás»; en el paso 5 por los toques, la cajita «{name} queda en cero en …» dice el mes de su fila. Con 512e53e8: 160 de 315,
              416 de 528 y la cajita 22 de 45.
  ysi         (6v8.120 punto 10 b) «Pongo un pago extra» por la hoja, en los primeros 150 casos de los 535 donde actúa, con 5, 20 y 50 %: la
              cifra es la resta de las dos cuentas de planEndQ si son de la misma clase y, si no, la de simulate. La clase se mide sin los campos
              nuevos de la app: la cuenta del día 1 es la de la app el 1 dic con esas deudas. Los 9 de la tabla de la revisión de matemática
              dicen «Menos intereses». Con ff4fadd1 falla (16 de 333); con 512e53e8 (ya con K264) no hay estado con B en 1,078 lecturas de
              los 535 y 535v (YSI_N=100000 YSI_V=1), así que K252DM=0 la hace fallar solo en `filas`.
              K278 (1): los 9 de la tabla se leen otra vez con window.__k264=false, sin K264 que tape el arreglo; así K252DM=0 hace
              fallar ysi (16 distintos de 342 lecturas el 2 dic, entre ellos «Más intereses» en 415-7226 y 2136-17278).
Excepción de 6v8.124 punto 4 (K264, Wil 1 dic 09:30:16Z «1. Manda K264»): donde el plan desde la base no termina y la cuenta de pagar lo
que pide Hoy y después el pago al mes sí termina, manda esa cuenta y no la del día 1. En los pagos al mes de esta prueba no cambia ningún caso;
regla9 dice cuántos pares salen por K264 (con el adelanto). De los 183 pares en que antes actuaba la cuenta del día 1 y ahora actúa K264, los 63 en que actúa en su lugar y
los 43 de ellos con otro mes que el del 1 dic los mide v8/k264.py.
  caida       (10) se fuerza que la cuenta del día 1 no termine (simulate da ok:false con HOY0): el mes es el de window.__k252d1 = false y
              no compara.
Mutantes: K252D1=0 (window.__k252d1 = false), K252SC=0 (window.__k252sc = false) y K252DM=0 (window.__k252dm = false) tienen que fallar. El punto 13 de Revisión 3 es control de su
propio modelo y no va aquí. Uso (desde pruebas/): CHROME=… python3 v8/k252.py (APPDIR=carpeta de la app; SOLO=dia1,regla9). Usa assert; solo
Chromium; no comprobado en iPhone.
"""
import asyncio, json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__)); PR = os.path.dirname(AQUI)
sys.path.insert(0, os.path.join(PR, 'v7116'))
import _c116 as C  # noqa: E402

APP = os.environ.get('APPDIR') or os.path.join(os.path.dirname(PR), 'app')
CASOS = json.load(open(os.path.join(AQUI, 'k252', 'casos_h2_535.json'), encoding='utf-8'))
INIT = ()
if os.environ.get('K252D1') == '0': INIT += ('window.__k252d1=false',)
if os.environ.get('K252SC') == '0': INIT += ('window.__k252sc=false',)
if os.environ.get('K252DM') == '0': INIT += ('window.__k252dm=false',)
if os.environ.get('K252A2') == '0': INIT += ('window.__k252a2=false',)
SOLO = os.environ.get('SOLO', '')
R13 = '2026-11-13T10:00:00-06:00'; R1 = '2026-12-01T10:00:00-06:00'
MALO = re.compile(r'Infinity|NaN|undefined')

# lo que dice «Terminás» como AAAA-MM (meses de calendario de calN desde el mes de hoy) y lo que da minVsPlan, para el pago al mes b
JS = r"""([e,bs])=>{const fin=(q)=>{if(!q||!Number.isFinite(q.m))return null;const n=calN(q.m,q.sh||0);const [y,mm]=localISO().slice(0,7).split('-').map(Number);const t=y*12+mm-1+n;return Math.floor(t/12)+'-'+String(t%12+1).padStart(2,'0')};
localStorage.setItem(KEY,JSON.stringify(e));load();bgBoot();capTexts();if(S.onboarded&&dropOnb())save(true);const mt=S.method||'snowball'; /* 6v8.120 · el estado entra por load(), como al abrir la app (Revisión 3, punto 7: escrito directo en S, la deuda de la bienvenida y los saldos de menos de ₡1 dan otra cosa en 140 de 535) */
const live=S.debts.filter(d=>!d.gone&&d.balance>.005),mh=live.reduce((t,d)=>t+dueMin(d),0),sb=live.reduce((t,d)=>t+d.balance,0);
const lista=bs==='r9'?(()=>{const ma=live.reduce((t,d)=>t+dueMin({...d,balance:balAdv(d)}),0);return [...new Set([mh,(mh+ma)/2,ma,ma+1,S.budget,1.25*mh,2*mh,mh+.1*sb].map(x=>Math.round(x*100)/100))].filter(x=>x>0)})():bs||[...new Set([mh,mh+1000,2*mh,mh+.1*sb].map(x=>Math.round(x*100)/100))].filter(x=>x>0);
const uno=(b)=>{S.budget=b;const P=simulate(S.debts,b,mt);if(!P.ok)return{b,sim:false};const mp=monthPayments(S.debts,b,mt);
 const k=window.__k248h;window.__k248h=false;let o;try{o=planEndQ(S.debts,b,mt,P,mp)}finally{window.__k248h=k}
 const q=planEndQ(S.debts,b,mt,P,mp);let mv;try{const v=minVsPlan();mv=v?(v.never&&v.never.length?'never':Math.round(v.A)+'/'+Math.round(v.B)):null}catch(x){mv='error: '+x.message}
 return{b,sim:true,p6:!Number.isFinite(o.m)&&Number.isFinite(q.m),m:fin(q),mv,k264:!!q.k264}};
const out=lista.map(b=>{const r=uno(b);const k1=window.__k252d1,k2=window.__k252sc;window.__k252d1=false;window.__k252sc=false;let a;try{a=uno(b)}finally{window.__k252d1=k1;window.__k252sc=k2}r.antes=a;return r});
S.budget=e.budget;return out}"""


def h3(despues):
    A = C.deuda('p', 'Préstamo', 'loan', 10700.0, 20000.0, 15, apr=24)
    B = C.deuda('c', 'Compra', 'cuotas', 20000.0 if despues else 30000.0, 10000.0, 20, apr=0)
    ps = [C.pago('n1', 'p', '2026-11-02', 20000.0, interest=700.0), C.pago('a1', 'p', '2026-11-09', 5000.0, interest=0, mes='2026-12'),
          C.pago('c1', 'c', '2026-11-05', 10000.0)]
    if despues: ps.append(C.pago('c2', 'c', '2026-11-13', 10000.0, mes='2026-12'))
    e = C.estado([A, B], ps, budget=20914, salary=900000, essentials=300000); e['startAt'] = '2026-10-01'
    return e


def inf_est(bud):   # el de v8/k248.py (caso infinito), con planDone
    ds = [C.deuda('p', 'Préstamo', 'loan', 10700.0, 20000.0, 15, apr=24)]
    ps = [C.pago('n1', 'p', '2026-11-02', 20000.0, interest=700.0), C.pago('a1', 'p', '2026-11-09', 5000.0, interest=0, mes='2026-12')]
    e = C.estado(ds, ps, budget=bud, salary=900000, essentials=300000, lang='es'); e['startAt'] = '2026-10-01'; e['planDone'] = True
    return e


async def pagina(b, reloj=R13):
    return await C.abrir(b, CASOS[0]['estado'], reloj=reloj, carpeta=APP, fijo=True, init=INIT)


async def dia1(b):
    """Puntos 1 a 4 y 8 de la referencia de Revisión 3: donde actúa el punto 6, el 13 nov el mes (meses de calendario, sh + 1) es el que la
    misma app dice el 1 dic con los mismos datos, y minVsPlan() da null; el 1 dic, con y sin 6v8.120, lo mismo (punto 4 de 6v8.120 punto 6)."""
    ctx, pg, errs = await pagina(b); malos = []; hoy = []
    est = [c['estado'] | {'budget': c['b']} for c in CASOS]
    for e, c in zip(est, CASOS): hoy.append((await pg.evaluate(JS, [e, [c['b']]]))[0])
    await pg.clock.set_fixed_time(R1); act = igual = nulo = arch = dic1_igual = 0
    for e, c, h in zip(est, CASOS, hoy):
        d = (await pg.evaluate(JS, [e, [c['b']]]))[0]
        if (d.get('m'), d.get('mv')) != (d['antes'].get('m'), d['antes'].get('mv')): malos.append((c['j'], 'el 1 dic cambió con 6v8.120', d))
        else: dic1_igual += 1
        if not h['sim'] or not h['p6']: continue
        act += 1; igual += h['m'] == d.get('m'); nulo += h['mv'] is None; arch += h['m'] == c['dic1']
        if h['m'] is None or h['m'] != d.get('m') or h['mv'] is not None: malos.append((c['j'], 'el 13 nov', h['m'], h['mv'], 'el 1 dic', d.get('m')))
    assert not errs, errs[:3]
    await ctx.close()
    print(f'dia1: con load() el punto 6 actúa en {act} de {len(CASOS)}; ahí el 13 nov dice el mes del 1 dic en {igual} de {act} y «Tus intereses» no compara en {nulo} de {act}; '
          f'el 1 dic, igual con y sin 6v8.120 en {dic1_igual} de {len(CASOS)} (dato: igual al dic1 del archivo, escrito sin load(), en {arch} de {act})', flush=True)
    for x in malos[:5]: print('MAL', json.dumps(x, ensure_ascii=False))
    assert act >= 300, f'el punto 6 actúa solo en {act}'
    assert not malos, f'{len(malos)} distintos'


def sin_uno(e, pid):   # quitar un pago y devolverle su capital a la deuda (como Deshacer); de constructor/2026-12-01-k252-dia1/sonda_dia1.py
    e = json.loads(json.dumps(e)); keep = []
    for p in e['payments']:
        if p['id'] == pid:
            for d in e['debts']:
                if d['id'] == p['debt']: d['balance'] = round(d['balance'] + p['total'] - p.get('interest', 0) - p.get('ins', 0), 2)
        else: keep.append(p)
    e['payments'] = keep; return e


def variante(e):   # las otras deudas sin el pago de noviembre (de constructor/2026-12-01-k252-formas/sonda_formas.py)
    e = json.loads(json.dumps(e)); adv = {p['debt'] for p in e['payments'] if p.get('mes', '') > '2026-11'}; keep = []; quit = 0
    for p in e['payments']:
        if p['id'].startswith('nov') and p['debt'] not in adv:
            for d in e['debts']:
                if d['id'] == p['debt']: d['balance'] = round(d['balance'] + p['total'] - p.get('interest', 0) - p.get('ins', 0), 2)
            quit += 1
        else: keep.append(p)
    e['payments'] = keep; return e, quit


async def otra_debe(b):
    """Punto 11 (6v8.120 punto 4): si otra deuda todavía debe noviembre, el mes puede salir uno más tarde que pagándola, nunca uno antes.
    Se compara con la app el 1 dic con noviembre pagado en esas deudas (el estado original), con load()."""
    ctx, pg, errs = await pagina(b); V = [(c,) + variante(c['estado']) for c in CASOS]; V = [x for x in V if x[2]]
    hoy = [(await pg.evaluate(JS, [v | {'budget': c['b']}, [c['b']]]))[0] for c, v, q in V]
    await pg.clock.set_fixed_time(R1); n = igual = tarde = 0; malos = []
    for (c, v, q), h in zip(V, hoy):
        if not h['sim'] or not h['p6']: continue
        d = (await pg.evaluate(JS, [c['estado'] | {'budget': c['b']}, [c['b']]]))[0]; n += 1
        if h['m'] is None or d.get('m') is None: malos.append((c['j'], h['m'], d.get('m'))); continue
        igual += h['m'] == d['m']; tarde += h['m'] > d['m']
        if h['m'] < d['m']: malos.append((c['j'], 'un mes antes', h['m'], d['m']))
    assert not errs, errs[:3]
    await ctx.close()
    print(f'otra_debe: {n} pares (de {len(V)} variantes); igual {igual}, más tarde {tarde}, antes {n - igual - tarde}', flush=True)
    for x in malos[:5]: print('MAL', json.dumps(x, ensure_ascii=False))
    assert n >= 100, f'solo {n} pares'
    assert not malos, f'{len(malos)} malos'


GEN = json.load(open(os.path.join(AQUI, 'k252', 'gen_r9.json'), encoding='utf-8'))   # 600 estados del generador de la medida (semillas 2486 y 2487, 300 cada una)

R9_MUEVEN = [(2486, 62, 'a2', 32449), (2486, 209, 'a0', 43382.5)]   # g2486-62 y g2486-209 (6v8.120 punto 5)


async def regla9(b):
    """Punto 5 (6v8.120 punto 5): en los estados del generador (los 535 no sirven: sin el adelanto el plan no alcanza), con los pagos al mes de
    la medida, quitando cada adelanto (como si no se hubiera hecho), «Terminás» se queda o pasa a un mes antes; nunca después."""
    ctx, pg, errs = await pagina(b); pares = mueve = k264 = 0; malos = []; movidos = []
    for g in GEN:
        e = g['estado']
        for con in await pg.evaluate(JS, [e, 'r9']):
            if con['sim'] and con.get('k264'): k264 += 1
            if not con['sim'] or not con['p6'] or not con.get('m'): continue
            for pa in [q for q in e['payments'] if q.get('mes', '') > '2026-11' and not q.get('extra')]:
                sin = (await pg.evaluate(JS, [sin_uno(e, pa['id']), [con['b']]]))[0]
                if not sin['sim'] or not sin.get('m'): continue
                pares += 1
                if con['m'] != sin['m']:
                    mueve += 1; movidos.append((g['semilla'], g['k'], pa['id'], con['b']))
                    if con['m'] > sin['m']: malos.append((g['semilla'], g['k'], pa['id'], con['b'], 'con el adelanto', con['m'], 'sin', sin['m']))
    assert not errs, errs[:3]
    await ctx.close()
    print(f'regla9: el adelanto mueve «Terminás» en {mueve} de {pares} pares; después en {len(malos)} (pares que salen por K264, 6v8.124 punto 4: {k264})', flush=True)
    for x in malos[:5]: print('MAL', json.dumps(x, ensure_ascii=False))
    print(f'regla9: se mueven {json.dumps(movidos)}', flush=True)
    assert pares >= 50, f'solo {pares} pares'
    assert not malos, f'{len(malos)} después'
    # 6v8.120 punto 5 y punto 10 c: los 2 de 85 que se mueven son estos dos y no más (con la forma de 6v8.115 punto 6 eran 26; revisión de matemática §7)
    assert sorted(movidos) == sorted(R9_MUEVEN), f'se mueven {len(movidos)} y tienen que ser los 2 de 6v8.120 punto 5'


async def caida(b):
    """Punto 10 (6v8.120 punto 2, «si esa cuenta no da número, queda la de 6v8.115 punto 6»): se fuerza que la cuenta del día 1 no termine
    (simulate da ok:false mientras today() es el día 1); el mes es el de window.__k252d1 = false, y «Tus intereses» no compara."""
    ctx, pg, errs = await pagina(b); n = 0; malos = []
    await pg.evaluate("()=>{const o=simulate;simulate=function(){if(typeof HOY0!=='undefined'&&HOY0)return {ok:false,months:Infinity};return o.apply(this,arguments)}}")
    for c in CASOS[::5][:60]:
        r = (await pg.evaluate(JS, [c['estado'] | {'budget': c['b']}, [c['b']]]))[0]
        if not r['sim'] or not r['p6']: continue
        n += 1
        await pg.evaluate("()=>{window.__k252d1=false}"); a = (await pg.evaluate(JS, [c['estado'] | {'budget': c['b']}, [c['b']]]))[0]; await pg.evaluate("()=>{delete window.__k252d1}")
        if r['m'] is None or r['m'] != a['m'] or r['mv'] is not None: malos.append((c['j'], r['m'], a['m'], r['mv']))
    assert not errs, errs[:3]
    await ctx.close()
    print(f'caida: {n - len(malos)} de {n} con la cuenta del día 1 sin número dan el mes de 6v8.115 punto 6 y no comparan', flush=True)
    for x in malos[:5]: print('MAL', json.dumps(x, ensure_ascii=False))
    assert n >= 20, f'solo {n}'
    assert not malos, malos[:3]


async def carga(b):
    """Punto 7: el estado puesto con load() en la página es el mismo que abriendo la app con ese estado (42 de los 535)."""
    ctx0, pg0, errs0 = await pagina(b); n = igual = 0; malos = []
    LEE = "()=>JSON.stringify({d:S.debts,p:S.payments,b:S.budget,m:S.method})"
    for c in CASOS[::13][:42]:
        e = c['estado'] | {'budget': c['b'], 'lang': 'es', 'theme': 'light'}
        ctx, pg, errs = await C.abrir(b, e, reloj=R13, carpeta=APP, fijo=True, init=INIT); a = await pg.evaluate(LEE); await ctx.close()
        bb = await pg0.evaluate("(e)=>{localStorage.setItem(KEY,JSON.stringify(e));load();bgBoot();capTexts();if(S.onboarded&&dropOnb())save(true);return JSON.stringify({d:S.debts,p:S.payments,b:S.budget,m:S.method})}", e)
        n += 1; igual += a == bb
        if a != bb: malos.append((c['j'], a[:200], bb[:200]))
    assert not errs0, errs0[:3]
    await ctx0.close()
    print(f'carga: {igual} de {n} iguales abriendo la app y con load() en la página', flush=True)
    assert not malos, malos[:2]


INT = r"""()=>{const V=minVsPlan();return {V:V?{A:V.A,B:V.B}:null,card:((document.getElementById('intCard')||{}).innerText||'').replace(/\s+/g,' ')}}"""


async def paso5_top(pg):
    """Deudas › Armá tu plan › «Siguiente» hasta el paso 5; devuelve la cajita «Terminás» (.wz-v, .wz-h), tlIn(1) y el texto del paso."""
    await C.ir(pg, 'debts'); await C.esperar(pg, 400)
    await pg.locator('[data-action=wiz-open]').first.click(); await C.esperar(pg, 600)
    for _ in range(10):
        if await pg.evaluate("()=>typeof wiz==='object'&&wiz&&wiz.step") == 5: break
        bt = pg.locator('.wiz [data-action=wiz-next], .wiz [data-action=wiz-choose]'); vis = [k for k in range(await bt.count()) if await bt.nth(k).is_visible()]
        if not vis: break
        await bt.nth(vis[0]).click(); await C.esperar(pg, 700)
    return await pg.evaluate("""()=>{const c=document.querySelectorAll('.wiz .wz-top .wz-stat')[1],N=x=>((x||{}).textContent||'').replace(/\\s+/g,' ').trim();
      return {step:wiz&&wiz.step,v:N(c&&c.querySelector('.wz-v')),h:N(c&&c.querySelector('.wz-h')),uno:tlIn(1),todo:N(document.querySelector('.wiz'))}}""")


async def pantallas(b):
    """Puntos 3, 8, 9 y 12: el caso de infinito por la pantalla, en español y en inglés. Donde actúa (₡10,914 y ₡16,013): Tu plan con
    plan_end_one («Terminás todo en 1 mes.»), el paso 5 con «dic.»/«Dec» y tlIn(1), y «Tus intereses» sin comparar; con ₡16,014 compara (control)."""
    malos = []; n = 0
    for lang in ('es', 'en'):
        for bud, compara in ((10914, False), (16013, False), (16014, True)):
            ctx, pg, errs = await C.abrir(b, inf_est(bud) | {'lang': lang}, reloj=R13, lang=lang, carpeta=APP, fijo=True, init=INIT, W=440, H=956)
            uno = await pg.evaluate("()=>t('plan_end_one')"); n += 1
            await C.ir(pg, 'debts'); await C.esperar(pg, 500)
            v = (await pg.evaluate("()=>((document.querySelector('#view')||{}).innerText||'').replace(/\\s+/g,' ')"))
            await C.ir(pg, 'progress'); await C.esperar(pg, 500)
            r = await pg.evaluate(INT); hoja = ''
            loc = pg.locator('#intCard [data-action], #intCard button, #intCard .door')
            if await loc.count():
                await loc.last.scroll_into_view_if_needed(); await loc.last.click(); await C.esperar(pg, 600)
                hoja = (await pg.evaluate("()=>(document.getElementById('sheet')||{}).innerText||''")).replace('\n', ' | ')
                await pg.evaluate("()=>closeSheet(true)"); await C.esperar(pg, 400)
            p5 = await paso5_top(pg)
            pal = ('Con tu plan', 'Solo el mínimo', 'te ahorrás') if lang == 'es' else ('With your plan', 'Only the minimum', 'saves you')
            print(f'pantallas {lang} ₡{bud}: Tu plan {"sí" if uno in v else "no"} «{uno}» · minVsPlan {r["V"]} · tarjeta «{r["card"][:100]}» · hoja «{hoja[:200]}» · paso 5 «{p5["v"]}» «{p5["h"]}»', flush=True)
            hay = bool(r['V']) or any(w in r['card'] or w in hoja for w in pal)
            if hay != compara: malos.append((lang, bud, 'compara' if hay else 'no compara', r['V'], r['card'][:100], hoja[:160]))
            if not compara:
                if uno not in v: malos.append((lang, bud, 'Tu plan sin', uno))
                if p5['step'] != 5 or p5['h'] != p5['uno'] or not re.search(r'dic|Dec', p5['v']): malos.append((lang, bud, 'paso 5', p5['v'], p5['h'], p5['uno']))
            for x in (v, r['card'], hoja, p5['todo']):
                if MALO.search(x): malos.append((lang, bud, 'Infinity/NaN', MALO.search(x).group(0)))
            assert not errs, errs[:3]
            await ctx.close()
    assert not malos, malos
    print(f'pantallas: {n} de {n} (₡10,914 y ₡16,013 sin comparar, Tu plan y paso 5 en 1 mes, diciembre; ₡16,014 compara como antes; ES y EN)')


async def fuera(b):
    ctx, pg, errs = await pagina(b); pares = 0; malos = []
    for c in CASOS:
        for r in await pg.evaluate(JS, [c['estado'], None]):
            if not r['sim'] or r['p6'] or r['antes']['p6']: continue
            pares += 1
            if (r['m'], r['mv']) != (r['antes']['m'], r['antes']['mv']): malos.append((c['j'], r))
    assert not errs, errs[:3]
    await ctx.close()
    print(f'fuera: {pares - len(malos)} de {pares} pares sin el punto 6 iguales con y sin 6v8.120', flush=True)
    for x in malos[:5]: print('MAL', json.dumps(x, ensure_ascii=False))
    assert pares >= 100, f'solo {pares} pares'
    assert not malos, f'{len(malos)} distintos'


async def h3_caso(b):
    ctx, pg, errs = await pagina(b); malos = []
    for bud in (20914, 24000):
        a = (await pg.evaluate(JS, [h3(False), [bud]]))[0]; d = (await pg.evaluate(JS, [h3(True), [bud]]))[0]
        print(f'h3 ₡{bud}: antes del adelanto {a["m"]} · después {d["m"]} · (sin 6v8.120: {a["antes"]["m"]} y {d["antes"]["m"]})', flush=True)
        if not a['m'] or a['m'] != d['m']: malos.append((bud, a['m'], d['m']))
    assert not errs, errs[:3]
    await ctx.close()
    assert not malos, malos
    print('h3: 2 de 2 (el adelanto de la compra no mueve «Terminás»)')


async def dia1_real(b):
    est = [(c['estado'] | {'budget': c['b']}, c['b']) for c in CASOS[::13][:40]] + [(h3(False), 20914), (h3(True), 20914)]
    ctx, pg, errs = await pagina(b); hoy = []
    for e, bb in est: hoy.append((await pg.evaluate(JS, [e, [bb]]))[0])
    await pg.clock.set_fixed_time(R1); malos = []; n = 0
    for (e, bb), h in zip(est, hoy):
        d = (await pg.evaluate(JS, [e, [bb]]))[0]; n += 1
        if h['m'] != d['m']: malos.append((bb, 'mes', h['m'], d['m']))
        if (d['m'], d['mv']) != (d['antes']['m'], d['antes']['mv']): malos.append((bb, 'el 1 dic cambió', d))
    assert not errs, errs[:3]
    await ctx.close()
    print(f'dia1_real: {n - len(malos)} de {n} (el 13 nov el mismo mes que el 1 dic; el 1 dic como antes)', flush=True)
    for x in malos[:5]: print('MAL', json.dumps(x, ensure_ascii=False))
    assert not malos, f'{len(malos)} distintos'


# spec 6v8.120 punto 10 a: Tu lista y la cajita del paso 5 con la cuenta del día 1. Cada fila como AAAA-MM (meses de calendario desde hoy, m − 1 + sh)
TL = r"""([e,bs])=>{const ym=n=>{const [y,mm]=localISO().slice(0,7).split('-').map(Number);const t=y*12+mm-1+n;return Math.floor(t/12)+'-'+String(t%12+1).padStart(2,'0')};
localStorage.setItem(KEY,JSON.stringify(e));load();bgBoot();capTexts();if(S.onboarded&&dropOnb())save(true);const mt=S.method||'snowball';
const live=S.debts.filter(d=>!d.gone&&d.balance>.005),mh=live.reduce((t,d)=>t+dueMin(d),0),ma=live.reduce((t,d)=>t+dueMin({...d,balance:balAdv(d)}),0),sb=live.reduce((t,d)=>t+d.balance,0);
const lista=bs||[...new Set([mh,(mh+ma)/2,ma,ma+1,S.budget,1.25*mh,2*mh,mh+.1*sb].map(x=>Math.round(x*100)/100))].filter(x=>x>0);
const out=lista.map(b=>{S.budget=b;const P=simulate(S.debts,b,mt);if(!P.ok)return{b,sim:false};const q=planEndQ(S.debts,b,mt,P,monthPayments(S.debts,b,mt));
 const T=tlData();return{b,sim:true,k252:!!q.k252,m:Number.isFinite(q.m)?ym(calN(q.m,q.sh||0)):null,
  filas:T?T.live.filter(x=>x.m>0).map(x=>[x.d.id,x.d.name,ym(x.m-1+(x.sh||0)),monthDate(x.m,x.sh||0)]):[]}});
S.budget=e.budget;return out}"""


def v535():   # las variantes de los 535 sin el pago de noviembre de las otras deudas (las de otra_debe)
    return [(f"535v-{c['j']}", v | {'budget': c['b']}, [c['b']]) for c in CASOS for v, q in [variante(c['estado'])] if q]


async def filas(b):
    """Punto 10 a: donde «Terminás» sale de la cuenta del día 1, cada fila de Tu lista el 13 nov es la que la app dice el 1 dic con los mismos
    datos, y la última es el mes de «Terminás»; en los 535 (con su pago), sus variantes 535v y los 600 del generador (con la lista de pagos de
    regla9). Hallazgo A de la revisión de matemática: con 512e53e8, 165 de 328 (535v) y 464 de 625 (generador); la última, 82 de 145 y 211 de 285.
    Además, en el paso 5 por los toques (estados de los 535 con dos deudas o más), la cajita «{name} queda en cero en …» dice el mes de la fila
    de esa deuda en Tu lista (antes 24 de 41), y (punto 10 d, A2) nombra la primera de Tu lista, «La próxima» (antes del arreglo: otra deuda en 17 de 142 páginas
    de la revisión). K252A2=0 (window.__k252a2=false) tiene que fallar."""
    fuentes = {'535': [(f"535-{c['j']}", c['estado'] | {'budget': c['b']}, [c['b']]) for c in CASOS], '535v': v535(),
               'gen': [(f"g{g['semilla']}-{g['k']}", g['estado'], None) for g in GEN]}
    ctx, pg, errs = await pagina(b); malos = []; cuenta = {}
    for fu, L in fuentes.items():
        await pg.clock.set_fixed_time(R13); hoy = [await pg.evaluate(TL, [e, bs]) for nom, e, bs in L]
        await pg.clock.set_fixed_time(R1); n = ig = u = ui = 0
        for (nom, e, bs), H in zip(L, hoy):
            K = [h for h in H if h['sim'] and h['k252'] and h['m']]
            if not K: continue
            D = {d['b']: d for d in await pg.evaluate(TL, [e, [h['b'] for h in K]])}
            for h in K:
                d1 = {f[0]: f[2] for f in D[h['b']]['filas']}
                for f in h['filas']:
                    n += 1; ok = d1.get(f[0]) == f[2]; ig += ok
                    if not ok: malos.append((nom, h['b'], f[1], '13 nov', f[2], '1 dic', d1.get(f[0])))
                if h['filas']:
                    u += 1; last = max(f[2] for f in h['filas']); ui += last == h['m']
                    if last != h['m']: malos.append((nom, h['b'], 'última fila', last, 'Terminás', h['m']))
        cuenta[fu] = (ig, n, ui, u)
    await pg.clock.set_fixed_time(R13)
    print('filas: ' + ' · '.join(f'{fu}: filas = 1 dic {a} de {n}, última = «Terminás» {c} de {d}' for fu, (a, n, c, d) in cuenta.items()), flush=True)
    # la cajita del paso 5, por los toques
    p5 = [(nom, e, bs[0]) for nom, e, bs in fuentes['535'] if len([d for d in e['debts'] if not d.get('gone') and d['balance'] > .005]) >= 2]
    n5 = i5 = n5p = p5p = 0
    for nom, e, bud in p5:
        h = (await pg.evaluate(TL, [e, [bud]]))[0]
        if not h['sim'] or not h['k252'] or len(h['filas']) < 2: continue
        await pg.evaluate("()=>{wiz=null;try{closeSheet(true)}catch(_){};render()}")
        await pg.evaluate("()=>{try{closeSheet(true)}catch(_){};wiz=null;wizOpen()}"); await C.esperar(pg, 250)
        for _ in range(10):
            st = await pg.evaluate("()=>wiz&&wiz.step")
            if st is None or st >= 5: break
            m = await pg.evaluate('()=>S.method')
            bt = pg.locator(f'.wiz [data-action=wiz-next], .wiz [data-action=wiz-choose][data-m={m}], .wiz [data-action=wiz-pre]')
            vis = [k for k in range(await bt.count()) if await bt.nth(k).is_visible()]
            if not vis: break
            await bt.nth(vis[0]).click(); await C.esperar(pg, 250)
        caj = await pg.evaluate("()=>wiz&&wiz.step===5&&Math.abs(wiz.budget-S.budget)<.005?((document.querySelector('.wiz .wz-zero .wz-k')||{}).textContent||'').replace(/\\s+/g,' ').trim():null")
        if caj:
            esp = [await pg.evaluate("([n,d])=>t('wz5_zero',{name:n,date:d})", [f[1], f[3]]) for f in h['filas']]
            mio = [x for x, f in zip(esp, h['filas']) if caj.startswith(f[1] + ' ')]
            if mio:
                n5 += 1; i5 += caj in mio
                if caj not in mio: malos.append((nom, bud, 'cajita', caj, 'Tu lista', mio))
            n5p += 1; p5p += caj == esp[0]   # punto 10 d (A2): la cajita nombra la primera de Tu lista, «La próxima»
            if caj != esp[0]: malos.append((nom, bud, 'cajita', caj, 'La próxima', esp[0]))
        await pg.evaluate("()=>{wiz=null;try{closeSheet(true)}catch(_){};render()}")
        if n5 >= 45: break
    assert not errs, errs[:3]
    await ctx.close()
    print(f'filas: paso 5, la cajita dice el mes de su fila de Tu lista en {i5} de {n5}; nombra «La próxima» en {p5p} de {n5p}', flush=True)
    for x in malos[:6]: print('MAL', json.dumps(x, ensure_ascii=False))
    assert cuenta['535v'][1] >= 300 and cuenta['gen'][1] >= 500 and n5 >= 40, (cuenta, n5)
    assert not malos, f'{len(malos)} distintos'


YSI = r"""async ([e,b,amt])=>{localStorage.setItem(KEY,JSON.stringify(e));load();bgBoot();capTexts();if(S.onboarded&&dropOnb())save(true);S.budget=b;
 if(!window.__pqW){window.__pqW=1;window.__pqL=[];let hondo=0;const f=window.planEndQ;window.planEndQ=function(...a){hondo++;let r;try{r=f.apply(this,a)}finally{hondo--}
  if(!hondo)window.__pqL.push({mismo:a[0]===S.debts,ds:JSON.parse(JSON.stringify(a[0])),Q:a[3]&&a[3].interest,k252:!!r.k252,q:!!r.q,fin:Number.isFinite(r.m),i:r.R&&r.R.interest});return r}}
 try{closeSheet(true)}catch(_){};shWhatIf('extra');await new Promise(r=>setTimeout(r,60));const el=document.getElementById('wAmt');if(!el)return{err:'sin campo'};
 window.__pqL.length=0;el.value=String(amt);el.dispatchEvent(new Event('input',{bubbles:true}));await new Promise(r=>setTimeout(r,120));
 const res=document.getElementById('wRes'),L=window.__pqL.slice();let k=-1;for(let i=L.length-2;i>=0;i--)if(L[i].mismo&&!L[i+1].mismo){k=i;break}
 const r={txt:res?(res.innerText||'').replace(/\s+/g,' ').trim():'',e0:k<0?null:L[k],e1:k<0?null:L[k+1],deben:S.debts.filter(d=>!d.gone&&d.balance>.005).length};try{closeSheet(true)}catch(_){};return r}"""
NUM = re.compile(r'(Menos intereses|Más intereses|Less interest|More interest)\s*₡\s*([\d,]+)')
TABLA = {(2964, 10594): [524, 2098, 5244], (2136, 17278): [846, 3384, 8460], (415, 7226): [364, 1457, 3642]}   # revisión de matemática, §6


async def ysi(b):
    """Punto 10 b: donde actúa la cuenta del día 1, «Pongo un pago extra» resta los intereses de las dos cuentas de planEndQ solo si son de la
    misma clase (fecha quieta o no y, si alguna es de la cuenta del día 1, las dos de esa cuenta con la misma clase adentro: kq); si no, los de
    simulate. Se lee la hoja como la persona (shWhatIf('extra'), el monto escrito y el evento input), en los primeros 150 casos de los 535 donde
    actúa, con 5 %, 20 % y 50 % de lo que se debe, y se compara la cifra con la resta que pide la regla (las dos cuentas, anotadas con un envoltorio
    de planEndQ). Los 9 de la tabla de la revisión (§6) dicen «Menos intereses» (con 512e53e8, 7 dicen «Más intereses»); 535-2964 es de una deuda."""
    ctx, pg, errs = await pagina(b); malos = []; n = dist = 0; tabla = 0; lect = []
    act = []; TOPE = int(os.environ.get('YSI_N', '150'))
    for c in CASOS + ([dict(c, estado=v, j=f"v{c['j']}") for c in CASOS for v, q in [variante(c['estado'])] if q] if os.environ.get('YSI_V') else []):
        r = (await pg.evaluate(JS, [c['estado'] | {'budget': c['b']}, [c['b']]]))[0]
        if r['sim'] and r['p6']: act.append(c)
        if len(act) >= TOPE: break
    for c in act + [c for c in CASOS if (c['j'], c['b']) in TABLA and c not in act]:
        e = c['estado'] | {'budget': c['b']}
        deb = await pg.evaluate("(e)=>{localStorage.setItem(KEY,JSON.stringify(e));load();bgBoot();capTexts();if(S.onboarded&&dropOnb())save(true);return S.debts.filter(d=>!d.gone&&d.balance>.005).reduce((t,d)=>t+d.balance,0)}", e)
        amts = [max(1, round(deb * pc / 100)) for pc in (5, 20, 50)]
        tb = (c['j'], c['b']) in TABLA
        if tb: assert all(abs(x - y) <= 1 for x, y in zip(TABLA[(c['j'], c['b'])], amts)), (c['j'], c['b'], amts); amts = TABLA[(c['j'], c['b'])] if tb else amts
        for amt in amts:
            r = await pg.evaluate(YSI, [e, c['b'], amt]); mm = NUM.search(r['txt'] or '')
            if not mm or not r['e0']: continue
            vis = int(mm.group(2).replace(',', '')) * (-1 if mm.group(1) in ('Más intereses', 'More interest') else 1)
            lect.append((c, e, amt, tb, vis, r, False))
    # K278 (1): los 9 de la tabla también con window.__k264=false, para que la prueba vea el arreglo de K273 (punto 10 b) aunque K264 no lo tape
    await pg.evaluate("()=>{window.__k264=false}")
    for c in [c for c in CASOS if (c['j'], c['b']) in TABLA]:
        e = c['estado'] | {'budget': c['b']}
        for amt in TABLA[(c['j'], c['b'])]:
            r = await pg.evaluate(YSI, [e, c['b'], amt]); mm = NUM.search(r['txt'] or '')
            if not mm or not r['e0']: malos.append((c['j'], c['b'], amt, 'sin K264: sin lectura')); continue
            vis = int(mm.group(2).replace(',', '')) * (-1 if mm.group(1) in ('Más intereses', 'More interest') else 1)
            lect.append((c, e, amt, True, vis, r, True))
    await pg.evaluate("()=>{delete window.__k264}")
    # la clase de cada cuenta, sin los campos nuevos de la app: con la marca k252, la cuenta del día 1 es la que la app hace el 1 dic con esas
    # mismas deudas y ese pago al mes (6v8.120 punto 2); su fecha quieta (q) es la clase de adentro. Si el 1 dic no da número, es la del saldo de hoy.
    await pg.clock.set_fixed_time(R1)
    D1 = "([e,b,ds])=>{localStorage.setItem(KEY,JSON.stringify(e));load();bgBoot();capTexts();if(S.onboarded&&dropOnb())save(true);const mt=S.method||'snowball';S.budget=b;const P=simulate(ds,b,mt);if(!P.ok)return null;const q=planEndQ(ds,b,mt,P,monthPayments(ds,b,mt));return Number.isFinite(q.m)?(q.q?'q':'h'):null}"
    async def cls(x, e, bud):
        if x['q']: return 'q'
        if not x['k252']: return 'h'
        d = await pg.evaluate(D1, [e, bud, x['ds']])
        return 'd' + d if d else 'h'
    tabla0 = 0
    for c, e, amt, tb, vis, r, sin264 in lect:
        await pg.evaluate("(x)=>{if(x)window.__k264=false;else delete window.__k264}", sin264)
        e0, e1 = r['e0'], r['e1']; k0, k1 = await cls(e0, e, c['b']), await cls(e1, e, c['b']); mismo = k0 == k1; n += 1; dist += not mismo
        tabla0 += sin264
        esp = round(e0['i'] - e1['i']) if mismo else round(e0['Q'] - e1['Q'])
        if abs(vis - esp) > 1: malos.append((c['j'], c['b'], amt, r['txt'][:90], 'clases', k0, k1, 'pide', esp))
        if tb and not sin264:
            tabla += 1
        if tb:
            if vis < 0: malos.append((c['j'], c['b'], amt, 'tabla: «Más intereses»', r['txt'][:90]))
            if c['j'] == 2964 and r['deben'] != 1: malos.append((c['j'], 'no es de una deuda'))
    assert not errs, errs[:3]
    await ctx.close()
    print(f'ysi: {n - len(malos)} de {n} lecturas con la resta de la regla ({dist} con las dos cuentas de clase distinta); la tabla de la revisión {tabla} de 9 leídas, y {tabla0} de 9 con window.__k264=false (K278)', flush=True)
    for x in malos[:6]: print('MAL', json.dumps(x, ensure_ascii=False))
    assert n >= 300 and tabla == 9 and tabla0 == 9, (n, tabla, tabla0)
    assert not malos, f'{len(malos)} distintos'


async def main():
    from playwright.async_api import async_playwright
    casos = [('carga', carga), ('dia1', dia1), ('pantallas', pantallas), ('fuera', fuera), ('h3', h3_caso), ('dia1_real', dia1_real), ('otra_debe', otra_debe), ('regla9', regla9), ('caida', caida), ('filas', filas), ('ysi', ysi)]
    if SOLO: casos = [c for c in casos if c[0] in SOLO.split(',')]
    fallas = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=C.CHROME)
        for nom, fn in casos:
            try: await fn(b); print(f'{nom}: PASA', flush=True)
            except Exception as x: fallas.append(nom); print(f'{nom}: FALLA {str(x)[:300]}', flush=True)
        await b.close()
    print(f'k252: {len(casos) - len(fallas)} de {len(casos)} casos' + (f' · fallan {", ".join(fallas)}' if fallas else ''))
    assert not fallas, fallas

asyncio.run(main())
