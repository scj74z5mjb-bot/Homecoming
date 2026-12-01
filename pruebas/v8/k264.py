"""spec 6v8.124 (K264; Wil 1 dic 09:16:25Z «1. Arreglarlo antes de la beta» y 09:30:16Z «1. Manda K264»): si el plan desde la base del mes
no termina, «Terminás» es el mes en que se termina pagando este mes lo que pide Hoy (monthEnd) y después el pago al mes; si esa cuenta no
termina, el arreglo de antes. Todo estado entra como al abrir la app (localStorage con la clave, load(), bgBoot(), capTexts() y dropOnb()).
Estados: v8/k264/estados264.json (los 398 de Revisión 3, revision/2026-12-01-k264/salidas/, semilla 264, con sus pagos al mes),
v8/k252/casos_h2_535.json (los 535 de Revisión 2) y v8/k252/gen_r9.json (los 600 del generador de K252). A los pagos de cada estado se les
suman tres de la ventana (mínimos de la base − ₡0.50, − ₡0.26 y − ₡0.01). «Real» = el fin del mes de monthEnd y después simulate con el
pago al mes, desde esos saldos. Casos:
  caso      el de Revisión 3 armado por toques (revision/2026-12-01-k264/guiones/toques264.py, guardado en v8/k264/caso.json y control.json):
            Tarjeta Azul ₡52,160.05, «Ya pagué» ₡13,800.22, ₡38,360 al mes. Deudas dice «Terminás todo en 1 mes.» (antes «este mes»), igual
            que el control (₡52,160 y ₡13,800.17); Hoy sigue pidiendo ₡32,200. ES, 440 × 956, reloj 13 nov.
  barrido   398 (13 nov), 535 y 600 (13 nov y 1 dic): donde hay mes real, «Terminás» es ese mes en todos los pares; lo que cambia contra
            window.__k264 = false cambia solo con el pago debajo de los mínimos de la base; ninguna fecha que ya era la real cambia; con el
            pago guardado, el 1 dic cambian los 10 de 535 de Revisión 3 y en los 398, 1.
            Además, en cada par: si «Terminás» cambia, es por K264 (si no, igual que window.__k264 = false); lo que pide Hoy (monthPayments) es
            igual fila por fila; con el pago ₡1 bajo los mínimos de hoy no hay plan (C6); a un mes antes solo al mes real, nunca con el pago
            guardado y, fuera de la cuenta del día 1, solo en la ventana de ₡1 (punto 5: 15, 9 y 6 pares; ANTES=archivo guarda la lista).
            F2 de la bienvenida (punto 1): un estado «cubierto» y uno con el pago asignado y window.__k179 = false (f2estado): sin cambio.
  k252      excepción a 6v8.120 (punto 4): en los 600, 13 nov, donde con window.__k264 = false actuaba la cuenta del día 1 y ahora actúa
            K264 (medido: 183 pares): si actúa dentro de la cuenta del día 1 (120), el mes es el del 1 dic; si actúa en su lugar (63), el mes
            es el real, y se cuentan los que difieren del 1 dic (medido: 43 de 63).
Mutantes: K264=0 (window.__k264 = false) y MUTANTE=L (6v8.124 punto 2, R1 de Revisión 3: el mes 2 desde los saldos sin el capital del
adelanto, en una copia de la app) tienen que fallar, y la app de antes también. Uso (desde pruebas/): CHROME=… python3 v8/k264.py
(APPDIR=carpeta de la app; SOLO=caso,barrido,k252). Usa assert; solo Chromium; no comprobado en iPhone.
"""
import asyncio, json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__)); PR = os.path.dirname(AQUI)
sys.path.insert(0, os.path.join(PR, 'v7116'))
import _c116 as C  # noqa: E402

APP = os.environ.get('APPDIR') or os.path.join(os.path.dirname(PR), 'app')
MUT = os.environ.get('MUTANTE', '')
if MUT == 'L':  # R1 de Revisión 3: el mes 2 desde los saldos del fin del mes 1 sin el capital del adelanto (el adelanto contado dos veces)
    import shutil, tempfile
    _d = tempfile.mkdtemp(prefix='k264L', dir='/tmp/claude-0'); shutil.copytree(APP, os.path.join(_d, 'app')); _h = os.path.join(_d, 'app', 'index.html')
    _s = open(_h, encoding='utf-8').read(); _a = 'const h4=[],Q4=simulate(ds,budget,method,{first:F,hits:h4})'
    assert _s.count(_a) == 1, 'MUTANTE=L: no está el código de K264'
    _s = _s.replace(_a, 'const h4=[],FL={...F,bal:F.bal.map((b,i)=>Math.max(0,cents(b-advP(ds[i],localISO().slice(0,7)))))},Q4=simulate(ds,budget,method,{first:FL,hits:h4})')
    open(_h, 'w', encoding='utf-8').write(_s); APP = os.path.join(_d, 'app')
INIT = ('window.__k264=false',) if os.environ.get('K264') == '0' else ()
if os.environ.get('K264H1') == '0': INIT += ('window.__k264h1=false',)   # 6v8.124 punto 9: con esto, el caso cero y el barrido fallan
SOLO = os.environ.get('SOLO', '')
R13 = '2026-11-13T10:00:00-06:00'; R1 = '2026-12-01T10:00:00-06:00'
def carga(n): return json.load(open(os.path.join(AQUI, *n), encoding='utf-8'))

# por cada pago al mes: «Terminás» como AAAA-MM con la regla puesta (m) y con window.__k264 = false (m0), por dónde salió y el mes real
JS = r"""([e,bs])=>{const fin=(n)=>{const [y,mm]=localISO().slice(0,7).split('-').map(Number);const t=y*12+mm-1+n;return Math.floor(t/12)+'-'+String(t%12+1).padStart(2,'0')};const finq=(q)=>(!q||!Number.isFinite(q.m))?null:fin(calN(q.m,q.sh||0));
localStorage.setItem(KEY,JSON.stringify(e));load();bgBoot();capTexts();if(S.onboarded&&dropOnb())save(true);const mt=S.method||'snowball',ds=S.debts;
const live=ds.filter(d=>!d.gone&&d.balance>.005);const mh=live.reduce((t,d)=>t+dueMin(d),0),sb=live.reduce((t,d)=>t+d.balance,0),mb=monthBase(ds).filter(d=>!d.gone&&d.balance>.005).reduce((t,d)=>t+dueMin(d),0);
const lista=[...new Set([...(bs||[]),mh,mh+1000,2*mh,mh+.1*sb,mb-.5,mb-.26,mb-.01,mb,S.budget].map(x=>Math.round(x*100)/100))].filter(x=>x>0);const out=[],k0=window.__k264;
const D2=(b)=>{const D=d1State(ds,b);return !!((D.mode==='covered'&&D.A.length)||(D.att.length&&window.__k179===false))};const pe=(b,R,mp,off)=>{window.__k264=off?false:k0;try{return planEndQ(ds,b,mt,R,mp)}finally{window.__k264=k0}};
const c6=mh-1>0?mh-1:null;if(c6){S.budget=c6;out.push({c6:true,plan:!!plan().ok});}
for(const b of lista){S.budget=b;const R=simulate(ds,b,mt);if(!R.ok)continue;const mp=monthPayments(ds,b,mt),q=pe(b,R,mp,false),q0=pe(b,R,mp,true);window.__k264=false;const mp0=monthPayments(ds,b,mt);window.__k264=k0;const hoy=JSON.stringify(mp)===JSON.stringify(mp0);
 let real=null;const g=goneSum(ds,b),E=f5Base(ds,b,mt,g),F=monthEnd(ds,b,mt,undefined,E,g);if(F&&F.bal){const tot=F.bal.reduce((t,x)=>t+Math.max(0,x),0);if(tot<=.005)real=fin(calN(1,0));else{const r=simulate(ds.map((d,i)=>({...d,balance:Math.max(0,F.bal[i])})),b,mt);if(r.ok)real=fin(calN(1+r.months,0));}}
 out.push({b,mq:q&&Number.isFinite(q.m)?q.m:null,vivas:live.length,orig:(bs||[]).some(x=>Math.abs(x-b)<.001),ven:b<mb-.001,m:finq(q),m0:finq(q0),k264:!!(q&&q.k264),k252:!!(q&&q.k252),k252_0:!!(q0&&q0.k252),real,hoy,f2:D2(b),dist:Math.round((mb-b)*100)/100});}
return out}"""


async def pagina(b, reloj):
    ctx, pg, errs = await C.abrir(b, None, reloj=reloj, carpeta=APP, fijo=True, init=INIT)
    return ctx, pg, errs


async def correr(pg, estados):
    res = []
    for e, bs in estados:
        e = dict(e); e['lang'] = 'es'; e['theme'] = 'light'
        res.append(await pg.evaluate(JS, [e, bs]))
    return res


def conjuntos():
    E264 = carga(('k264', 'estados264.json')); C535 = carga(('k252', 'casos_h2_535.json')); GEN = carga(('k252', 'gen_r9.json'))
    return [('398 (13 nov)', R13, [(c['estado'], c['bs']) for c in E264]),
            ('535 (13 nov)', R13, [(c['estado'] | {'budget': c['b']}, [c['b']]) for c in C535]),
            ('535 (1 dic)', R1, [(c['estado'] | {'budget': c['b']}, [c['b']]) for c in C535]),
            ('600 (13 nov)', R13, [(g['estado'], None) for g in GEN]),
            ('600 (1 dic)', R1, [(g['estado'], None) for g in GEN]),
            ('F2 cubierto (13 nov)', R13, [(f2estado(False), None)]),
            ('F2 asignado, K179 apagado (13 nov)', R13, [(f2estado(True), None)], ('window.__k179=false',))]


def f2estado(to):
    # 6v8.124 punto 1: los dos casos de F2 con el pago de la bienvenida siguen con el arreglo de antes. El caso de Revisión 3 (Tarjeta Azul
    # con «Ya pagué» ₡13,800.22) más una tarjeta sin pagos este mes y el pago de la bienvenida de una deuda que ya no está (pre), sin «to»
    # («cubierto» cuando el pago al mes no pasa de él) o con «to» a la tarjeta (asignado; F2 solo con K179 apagado).
    ds = [C.deuda('d0', 'Tarjeta Azul', 'card', 38359.83, 46000, 15, apr=0), C.deuda('d1', 'Tarjeta', 'card', 50000, 5000, 20, apr=30)]
    ps = [C.pago('p1', 'd0', '2026-11-13', 13800.22), C.pago('pw', 'onbk', '2026-11-05', 60000, pre=1, **({'to': 'd1'} if to else {}))]
    return C.estado(ds, ps, budget=43360, startAt='2026-10-01')


async def caso(b):
    out = {}
    for nom, lang in (('caso', 'es'), ('control', 'es'), ('caso_en', 'en'), ('control_en', 'en')):
        e = dict(carga(('k264', nom.replace('_en', '') + '.json'))); e['lang'] = lang
        ctx, pg, errs = await C.abrir(b, e, reloj=R13, lang=lang, carpeta=APP, fijo=True, W=440, H=956, init=INIT)
        await C.ir(pg, 'debts'); await C.esperar(pg, 900)
        deudas = await pg.evaluate("()=>document.getElementById('view').innerText.replace(/\\s+/g,' ')")
        await C.ir(pg, 'today'); await C.esperar(pg, 900)
        hoy = await pg.evaluate("()=>document.getElementById('view').innerText.replace(/\\s+/g,' ')")
        out[nom] = dict(terminas=re.findall(r'Terminás todo [^.]*\.|Everything is paid [^.]*\.', deudas), pide=bool(re.search(r'₡32,200', hoy)), errs=errs[:3])
        await ctx.close()
    print('caso', json.dumps(out, ensure_ascii=False), flush=True)
    ok = (all(out[n]['terminas'] == ['Terminás todo en 1 mes.'] for n in ('caso', 'control'))
          and all(out[n]['terminas'] == ['Everything is paid in 1 month.'] for n in ('caso_en', 'control_en'))
          and all(out[n]['pide'] and not out[n]['errs'] for n in out))
    return ok


async def cero(b):
    """6v8.124 punto 9 (H1 del revisor de Revisión 3): el caso 2113 de los 535 (todo en $0 al abrirlo, un adelanto de diciembre), con $7, $7.50
    y $7.99 al mes, reloj 13 nov: «Terminás» sale por K264 y es diciembre (m = 2: el mes 1 y el plan desde F.bal), nunca antes de este mes; con
    window.__k264h1 = false sale m = 0, el mes pasado."""
    c = [x for x in carga(('k252', 'casos_h2_535.json')) if x['j'] == 2113][0]
    ctx, pg, errs = await pagina(b, R13); malos = []; n = 0
    for bud in (7, 7.5, 7.99):
        for x in await pg.evaluate(JS, [dict(c['estado'], budget=bud, lang='es', theme='light'), [bud]]):
            if x.get('c6') or abs(x['b'] - bud) > .001: continue
            n += 1; print('cero', json.dumps({k: x[k] for k in ('b', 'mq', 'm', 'm0', 'real', 'k264', 'vivas')}), flush=True)
            if not x['k264'] or x['mq'] is None or x['mq'] < 1 or x['m'] != '2026-12' or x['m'] != x['real']: malos.append(x['b'])
    assert not errs, errs[:3]
    await ctx.close()
    return n == 3 and not malos


async def barrido(b):
    ok = True
    for nom, reloj, estados, *ini in conjuntos():
        ctx, pg, errs = await C.abrir(b, None, reloj=reloj, carpeta=APP, fijo=True, init=INIT + (ini[0] if ini else ()))
        t = dict(pares=0, con_real=0, a_real=0, cambia=0, cambia_fuera=0, real_movida=0, cambia_orig_estados=0, directo_despues=0, directo_antes=0,
                 dentro_despues=0, dentro_antes=0, a_sin_mes=0, de_sin_mes=0, sin_k264_cambia=0, hoy_distinto=0, c6=0, c6_con_plan=0, f2=0, f2_cambia=0,
                 antes_orig=0, antes_de_k252=0, antes_real=0, antes_lejos_sin_k252=0, sin_vivas=0, m_bajo=0, m_bajo_sin_k264=0); ej = []
        for i, L in enumerate(await correr(pg, estados)):
            orig = False
            for x in L:
                if x.get('c6'): t['c6'] += 1; t['c6_con_plan'] += x['plan']; continue
                t['pares'] += 1; t['hoy_distinto'] += not x['hoy']; t['sin_vivas'] += not x['vivas']
                if x['mq'] is not None and x['mq'] < 1: t['m_bajo' if x['k264'] else 'm_bajo_sin_k264'] += 1   # 6v8.124 punto 9: nunca antes de este mes
                if x['f2']: t['f2'] += 1; t['f2_cambia'] += x['m'] != x['m0']
                if x['m'] != x['m0']:
                    if not x['k264']: t['sin_k264_cambia'] += 1
                    elif x['m'] is None: t['a_sin_mes'] += 1
                    elif x['m0'] is None: t['de_sin_mes'] += 1
                    else:
                        t[('dentro_' if x['k252'] else 'directo_') + ('despues' if x['m'] > x['m0'] else 'antes')] += 1
                        if x['m'] < x['m0']:
                            t['antes_orig'] += x['orig']; t['antes_de_k252'] += x['k252_0']; t['antes_lejos_sin_k252'] += not x['k252_0'] and x['dist'] >= 1; t['antes_real'] += x['m'] == x['real']
                            ANTES.append(dict(conjunto=nom, **{k: x[k] for k in ('b', 'm0', 'm', 'real', 'k252_0', 'k252', 'orig', 'dist')}, estado=i))
                            if len(ej) < 4: ej.append(dict(i=i, b=x['b'], m=x['m'], m0=x['m0'], real=x['real'], k252=x['k252'], k252_0=x['k252_0'], orig=x['orig']))
                if x['real'] is not None:
                    t['con_real'] += 1; t['a_real'] += x['m'] == x['real']
                    if x['m0'] == x['real'] and x['m'] != x['real']: t['real_movida'] += 1
                if x['m'] != x['m0']:
                    t['cambia'] += 1; t['cambia_fuera'] += not x['ven']; orig = orig or x['orig']
            t['cambia_orig_estados'] += orig
        assert not errs, errs[:3]
        await ctx.close()
        print('barrido', nom, json.dumps(t), flush=True)
        if ej: print('  un mes antes, ejemplos:', json.dumps(ej), flush=True)
        if nom.startswith('F2'):
            ok = ok and t['f2'] > 0 and t['f2_cambia'] == 0; continue
        ok = (ok and t['a_real'] == t['con_real'] and t['cambia_fuera'] == 0 and t['real_movida'] == 0 and t['cambia'] > 0 and t['sin_k264_cambia'] == 0
              and t['hoy_distinto'] == 0 and t['c6_con_plan'] == 0 and t['f2_cambia'] == 0 and t['a_sin_mes'] == 0
              and t['antes_orig'] == 0 and t['antes_lejos_sin_k252'] == 0 and t['m_bajo'] == 0)
        if nom == '535 (1 dic)': ok = ok and t['cambia_orig_estados'] == 10
        if nom == '398 (13 nov)': ok = ok and t['cambia_orig_estados'] == 1
    if os.environ.get('ANTES'):
        json.dump(ANTES, open(os.environ['ANTES'], 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    return ok


ANTES = []


async def k252(b):
    GEN = [(g['estado'], None) for g in carga(('k252', 'gen_r9.json'))]
    res = {}
    for reloj in (R13, R1):
        ctx, pg, errs = await pagina(b, reloj); res[reloj] = await correr(pg, GEN); assert not errs, errs[:3]; await ctx.close()
    t = dict(directo=0, directo_real=0, directo_otro_1dic=0, dentro=0, dentro_1dic=0)
    for L13, L1 in zip(res[R13], res[R1]):
        m1 = {x['b']: x['m'] for x in L1 if not x.get('c6')}
        for x in L13:
            if x.get('c6') or not (x['k252_0'] and x['k264']): continue
            if x['k252']:   # K264 dentro de la cuenta del día 1 (6v8.120 punto 2): el mes es el del 1 dic
                t['dentro'] += 1; t['dentro_1dic'] += m1.get(x['b']) == x['m']
            else:           # K264 en lugar de la cuenta del día 1 (6v8.124 punto 4): el mes real
                t['directo'] += 1; t['directo_real'] += x['m'] == x['real']; t['directo_otro_1dic'] += m1.get(x['b']) != x['m']
    print(f"k252: donde antes actuaba la cuenta del día 1, K264 actúa en {t['dentro'] + t['directo']} pares: dentro de la cuenta del día 1 en "
          f"{t['dentro']} (el mes del 1 dic en {t['dentro_1dic']} de {t['dentro']}) y en su lugar en {t['directo']} (el mes real en "
          f"{t['directo_real']} de {t['directo']}; otro mes que el del 1 dic, la excepción, en {t['directo_otro_1dic']} de {t['directo']})", flush=True)
    return t['directo'] > 0 and t['directo_real'] == t['directo'] and t['dentro_1dic'] == t['dentro']


async def main():
    from playwright.async_api import async_playwright
    casos = [('caso', caso), ('cero', cero), ('barrido', barrido), ('k252', k252)]
    if SOLO: casos = [c for c in casos if c[0] in SOLO.split(',')]
    pasan = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=C.CHROME)
        for nom, f in casos:
            try: r = await f(b)
            except Exception as ex: print(nom, 'ERROR', repr(ex)[:300]); r = False
            print(nom + ':', 'PASA' if r else 'FALLA', flush=True); pasan.append(r)
        await b.close()
    print(f'k264: {sum(pasan)} de {len(pasan)} casos')
    assert all(pasan)

asyncio.run(main())
