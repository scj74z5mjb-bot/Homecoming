"""k064_nombres.py · v7.116, spec 6bv (arreglo de K064): «Lo de más va a» nombra a todas las del mes 2 cuando lo de las deudas quitadas deja el
mes 1 en los mínimos. Usa assert.

Regla 12: lo escribió un agente que NO escribió el spec ni escribe el código, desde 6bv.1 a 6bv.4 (y el informe que cita,
/mnt/project-files/revision/2026-11-13-rev761-rojas-v7115.md, «El bloqueante»). pruebas/rev761/ no se toca.

Los estados: se sacaron UNA vez del generador de pruebas/rev761/ronda5/quitadas_azar.py (`generar`, leído sin cambiarlo, con su modelo.py),
semilla 1 casos 46 y 114, semilla 2 caso 92, y están en k064_estados.json. Único cambio: la primera deuda, que tenía un nombre de
marca, se llama «Tarjeta Roja» (datos sin nombres de marca); la frase esperada cambia igual. Reloj fijo: 14 oct 2026, 10:00 de Costa Rica (YM = 2026-10, el de quitadas_azar.py).

Casos (SOLO=caso):
 Fallan con la v7.115:
  frase_46 / frase_114 / frase_92   1 · primero, que siga siendo el caso del error (en la página: more0 verdadero y, de la lista del mes 1 de
        `simulate`, una sola deuda que se puede nombrar con liveName); después, Tu plan dice exactamente la frase de la columna v7.116 de 6bv.3:
          46  «Lo de más va a Tarjeta Roja, Casa Gris y Banco Azul.»   (v7.115: «Lo de más va a Tarjeta Roja.»)
          114 «Lo de más va a Casa Gris y Banco Azul.»                 (v7.115: «Lo de más va a Casa Gris.»)
          92  «Lo de más va a Banco Azul y Moto Verde.»                (v7.115: «Lo de más va a Banco Azul.»)
        y, como control, la v7.115 congelada dice la de la otra columna y c1423d0d (el commit de antes de K064) los mismos nombres que la v7.116.
 Controles (pasan con la v7.115):
  igual_46 / igual_114 / igual_92   2 · ninguna cifra cambia: Tu plan (sin esa frase), Hoy, el paso 5 de Armá tu plan y ¿Y si…? («Pongo un pago
        extra» con el monto del generador) dicen las mismas cifras en la app y en la v7.115; la primera deuda de targetDebt(), «Empezás
        por» del paso 5 y la sugerida de «Me cayó plata extra» también. Desde el 29 nov (K175, la v8): Hoy, los montos y las horas como
        multiconjunto; Tu plan, el pago al mes, «Tus pagos», «Lo de más» y «Terminás…»; el paso 5 letra por letra sin mayúsculas; ¿Y si…?
        abierto con shWhatIf('extra') en las dos apps, la respuesta (#wRes) letra por letra.
  sin_more0   3 · sin deudas quitadas: lo de más del mes 1 termina la Tarjeta Chica y sobra para el Préstamo Grande (la lista del mes 1 tiene dos,
        la del mes 2 una). Tu plan sigue diciendo «Lo de más va a Tarjeta Chica y Préstamo Grande.», igual que la v7.115.
        Mutante que mata: moreTo que salta la lista del mes 1 siempre (no solo con more0) → «Lo de más va a Préstamo Grande.».
  rondas_2a5  4 · rev761/ronda2…5/quitadas_azar.py, sin tocarlas, con SOLO=12,18,45,46,56,114: 46 y 114 en verde. Los demás rojos que dio el
        informe el 13 nov (ronda 2: 12, 18, 45, 56; ronda 3: 45, 56; ronda 4: 56) son del modelo viejo de cada ronda y cambian con el día (el 14 nov,
        con la v7.115, ya no salen): se guardan en info_, no se comprueban. Con la v7.115 falla (46 y 114 rojos): no es control.
 Falla con la v7.115 (v7.116 · 116-Q41, 14 nov):
  barrido     5 · los 240 estados de las semillas 1 y 2 de quitadas_azar.py (k064_barrido.json), los 163 con more0 en la página: «Lo de más va a» de
        Tu plan, targetDebt(), «Empezás por» del paso 5, «Me cayó plata extra» y ¿Y si…? (₡1,000) contra una referencia de H3 escrita desde el spec
        (el final del mes 1 de planEndQ, de ahí `simulate`, la primera lista con alguna deuda que pasa liveName) y contra modelo.py (Python);
        además, que todas nombren la misma primera deuda. Con la v7.115 fallan 12 estados (s1: 32, 40, 46, 113, 114; s2: 6, 10, 23, 54, 86, 92,
        114); en s2_10 y s2_23 cambia la primera deuda. Lee rev761/ronda5/modelo.py sin cambiarlo.
 Lo que pide 6bv.4 punto 5 (nombres.py con ₡0 de más, ronda5/centimos_azar.py y mathcheck.py en verde) se corre aparte: son pruebas que ya existen.

Uso (desde pruebas/):  CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v7116/k064_nombres.py   (APPDIR=copia; V115=carpeta)
Solo Chromium; no comprobado en iPhone.
"""
import asyncio, atexit, json, os, re, shutil, subprocess, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _c116 as C  # noqa: E402

RELOJ = '2026-10-14T10:00:00-06:00'
EST = json.load(open(os.path.join(C.AQUI, 'k064_estados.json'), encoding='utf-8'))
CASOS_K = {
    '46': ('s1_46', 'Lo de más va a Tarjeta Roja, Casa Gris y Banco Azul.', 'Lo de más va a Tarjeta Roja.'),
    '114': ('s1_114', 'Lo de más va a Casa Gris y Banco Azul.', 'Lo de más va a Casa Gris.'),
    '92': ('s2_92', 'Lo de más va a Banco Azul y Moto Verde.', 'Lo de más va a Banco Azul.'),
}
PRE_K064 = 'c1423d0d'


def estado_de(c, lang='es'):
    return C.estado(c['hoy'], c['ps'], budget=c['bud'], method=c['met'], lang=lang, salary=900000, essentials=400000, payday=30)


_PRE = {}


def carpeta_pre():
    if 'p' in _PRE:
        return _PRE['p']
    tmp = tempfile.mkdtemp(prefix='k064-pre-')
    try:
        a = subprocess.run(['git', '-C', C.RAIZ, 'archive', PRE_K064, 'app/index.html', 'app/sw.js', 'app/manifest.webmanifest'], capture_output=True, check=True).stdout
        subprocess.run(['tar', '-x', '-C', tmp], input=a, check=True)
        _PRE['p'] = os.path.join(tmp, 'app'); atexit.register(shutil.rmtree, tmp, True)
    except Exception:
        shutil.rmtree(tmp, True)
        incluida = os.path.join(C.RAIZ, 'tanda4', 'refs-app', PRE_K064, 'app')
        _PRE['p'] = incluida if os.path.isdir(incluida) else None
    return _PRE['p']


PRECOND = r"""()=>{const ds=S.debts,budget=S.budget,method=S.method,h=[],g=goneSum(ds,budget);const E=f5Base(ds,budget,method,g),D=d1State(ds,budget);
  simulate(E,budget,method,{hits:h,firstLess:g,int1:recInt(ds),first:D.mode==='covered'||D.att.length?null:monthEnd(ds,budget,method,undefined,E,g)});
  const nm=L=>(L||[]).filter(i=>ds[i]&&liveName(ds[i])).map(i=>ds[i].name);
  return {more0:more0(E,budget,g),g,mes1:(h[0]||[]).map(i=>ds[i]&&ds[i].name),mes1_nombrables:nm(h[0]),mes2_nombrables:nm(h[1])}}"""
PLAN = r"""()=>{const N=s=>(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();const c=document.getElementById('planCard'),o=document.getElementById('planOrder');
  /* v8 (fila 31, «El camino a casa»; 23 nov): #planOrder solo muestra «Terminás…» y la frase «Lo de más va a…» queda en el texto escondido;
     lo que se ve son las paradas resaltadas (.rc-va). Con el camino se lee la frase de textContent y aparte las paradas a la vista. */
  const ruta=document.querySelector('#view .rc-ruta');
  const va=ruta?[...ruta.querySelectorAll('.rc-va .rc-nombre')].filter(e=>e.getClientRects().length&&getComputedStyle(e).visibility!=='hidden').map(e=>N(e.innerText)):null;
  return {card:c&&c.checkVisibility()?N(c.innerText):'',orden:o&&o.checkVisibility()?N(ruta?o.textContent:o.innerText):'',va}}"""
VISTA = r"""()=>{const N=s=>(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();const v=document.getElementById('view');return N(v?v.innerText:'')}"""
JS_PASO = ("n=>{closeSheet(true);wiz=null;wizOpen();for(let k=0;k<12&&wiz&&wiz.step<n;k++){const s=wiz.step;if(s===4){const c=document.querySelector('.wiz [data-action=wiz-choose][data-m='+S.method+']')"
           "||document.querySelector('.wiz [data-action=wiz-choose]');if(c)c.click();}else wizNext();if(!wiz||wiz.step===s)break;}return wiz&&wiz.step}")


def frase(orden):
    m = re.search(r'Lo de más va a [^.]*\.', orden or '')
    return m.group(0) if m else None


def sin_frase(s):
    return re.sub(r'Lo de más va a [^.]*\. ?', '«F» ', s or '')


async def leer_plan(b, c, carpeta=None):
    ctx, pg, errs = await C.abrir(b, estado_de(c), reloj=RELOJ, carpeta=carpeta, fijo=True)
    pre = await pg.evaluate(PRECOND)
    await C.ir(pg, 'debts')
    p = await pg.evaluate(PLAN)
    await ctx.close()
    return pre, p, errs


async def todo_visible(b, c, carpeta):
    """Lo que 6bv.4 punto 2 compara: Tu plan, Hoy, el paso 5, ¿Y si…? y las tres «primeras deudas»."""
    ctx, pg, errs = await C.abrir(b, estado_de(c), reloj=RELOJ, carpeta=carpeta, fijo=True)
    R = {'hoy': await pg.evaluate(VISTA)}
    R['target'] = await pg.evaluate("()=>{const d=targetDebt();return d?d.name:null}")
    R['extra_sugiere'] = await pg.evaluate("()=>{if(!S.debts.some(d=>d.balance>.005))return null;shExtra();const s=document.querySelector('#xDebt');const v=s?s.options[s.selectedIndex].text:null;closeSheet(true);return v}")
    await C.ir(pg, 'debts')
    R['plan'] = sin_frase((await pg.evaluate(PLAN))['card'])
    # K175 (29 nov): en la v8 ¿Y si…? es otra pantalla (fila 33) y ya no cuelga de #planCard; las dos apps la abren con shWhatIf('extra')
    # y se lee la respuesta (#wRes), que es lo que cambia con el monto
    await pg.evaluate("()=>shWhatIf('extra')"); await C.esperar(pg, 500)
    if await pg.query_selector('#wAmt'):
        await pg.fill('#wAmt', str(c['monto'])); await C.esperar(pg, 400)
    R['ysi'] = C.norm(await pg.evaluate("()=>{const s=document.getElementById('wRes');return s?s.innerText:''}"))
    await pg.evaluate("()=>closeSheet(true)")
    st = await pg.evaluate(JS_PASO, 5); await C.esperar(pg, 350)
    R['paso'] = st
    R['paso5'] = C.norm(await pg.evaluate("()=>{const w=document.querySelector('.wiz');return w?w.innerText:''}"))
    R['empezas'] = await pg.evaluate("()=>{const e=document.querySelector('.wz-starts .wz-v');return e?e.textContent.replace(/\\s+/g,' ').trim():null}")
    await ctx.close()
    return R, errs


def c_frase(k):
    async def f(b):
        R = {}
        clave, nueva, vieja = CASOS_K[k]
        c = EST[clave]
        pre, p, errs = await leer_plan(b, c)
        R['info_precondicion'] = pre
        C.ok(R, 'control_sigue_siendo_el_caso_more0_y_una_sola_nombrable_en_el_mes_1', pre['more0'] is True and len(pre['mes1_nombrables']) == 1, pre)
        C.ok(R, f'tu_plan_dice_{nueva}', frase(p['orden']) == nueva, p['orden'])
        if p['va'] is not None:   # v8: las paradas resaltadas del camino son las mismas que nombra la frase
            quiere = re.split(r', | y ', nueva[len('Lo de más va a '):-1])
            C.ok(R, 'v8_las_paradas_resaltadas_son_' + ', '.join(quiere), sorted(p['va']) == sorted(quiere), p['va'])
        R['errores'] = errs
        pv, ppv, ev = await leer_plan(b, c, C.v115())
        C.ok(R, 'control_la_v7115_dice_la_otra_columna', frase(ppv['orden']) == vieja, ppv['orden'])
        R['errores_v115'] = ev
        pp = carpeta_pre()
        if pp:
            ctx, pg, ep = await C.abrir(b, estado_de(c), reloj=RELOJ, carpeta=pp, fijo=True)
            await C.ir(pg, 'debts'); o = (await pg.evaluate(PLAN))['orden']; await ctx.close()
            C.ok(R, f'control_{PRE_K064}_nombra_lo_mismo_que_la_v7116', frase(o) == nueva, o)
        else:
            C.ok(R, f'control_{PRE_K064}_se_pudo_sacar_con_git', False)
        return R
    return f


# K175 (29 nov; Revisión, revision/2026-11-29-v8-tanda4-sin-mate/INFORME.md, K100): en la v8 Hoy tiene los mismos montos en otro orden y
# con títulos en mayúscula, el paso 5 cambia solo «TU PLAN» en mayúscula y Tu plan es el camino de la fila 31. Lo que se compara con la
# v7.115 son las cifras, no las letras: Hoy, los montos y las horas (como multiconjunto); Tu plan, el pago al mes, «Tus pagos», «Lo de más»
# y la frase «Terminás…»; el paso 5 y ¿Y si…?, el texto entero (el paso 5 sin mayúsculas).
_MONTO = re.compile(r'[₡$][\d,]+(?:\.\d+)?|\d[\d,]* h\b')


def _plan(s):
    s = (s or '').casefold()
    m = lambda rx: (re.search(rx, s) or [None])[0]
    return [m(r'^tu plan ([₡$][\d,.]+) al mes'), m(r'tus pagos ([₡$][\d,.]+)'), m(r'lo de más ([₡$][\d,.]+)'), m(r'terminás[^.]*\.')] if s else []


CIFRAS = {'hoy': lambda s: sorted(_MONTO.findall(s or '')), 'plan': _plan, 'paso5': lambda s: (s or '').casefold(), 'ysi': lambda s: s or ''}


def c_igual(k):
    async def f(b):
        R = {}
        c = EST[CASOS_K[k][0]]
        a, ea = await todo_visible(b, c, C.APPDIR)
        v, ev = await todo_visible(b, c, C.v115())
        for x in ('hoy', 'plan', 'paso5', 'ysi'):
            A, V = CIFRAS[x](a[x]), CIFRAS[x](v[x])
            C.ok(R, f'control_{x}_igual_a_la_v7115_sin_la_frase', A == V and bool(A) and (not isinstance(A, list) or None not in A), {'app': A, 'v115': V})
        C.ok(R, 'control_paso_5_llega', a['paso'] == 5, a['paso'])
        for x in ('target', 'empezas', 'extra_sugiere'):
            C.ok(R, f'control_{x}_la_misma_deuda', a[x] == v[x] and a[x], {'app': a[x], 'v115': v[x]})
        R['errores'] = ea; R['errores_v115'] = ev
        return R
    return f


def est_sin_more0():
    return {'hoy': [C.deuda('a', 'Tarjeta Chica', 'card', 10000, 5000, 15, apr=24), C.deuda('b', 'Préstamo Grande', 'loan', 500000, 20000, 15, apr=18)],
            'ps': [], 'bud': 100000, 'met': 'snowball', 'monto': 15000}


async def c_sin_more0(b):
    R = {}
    c = est_sin_more0()
    quiero = 'Lo de más va a Tarjeta Chica y Préstamo Grande.'
    pre, p, errs = await leer_plan(b, c)
    R['info_precondicion'] = pre
    C.ok(R, 'control_sin_more0_mes1_dos_mes2_una', pre['more0'] is False and pre['mes1_nombrables'] == ['Tarjeta Chica', 'Préstamo Grande'] and pre['mes2_nombrables'] == ['Préstamo Grande'], pre)
    C.ok(R, 'control_tu_plan_nombra_las_dos_del_mes_1', frase(p['orden']) == quiero, p['orden'])
    pv, ppv, ev = await leer_plan(b, c, C.v115())
    C.ok(R, 'control_la_v7115_dice_lo_mismo', frase(ppv['orden']) == quiero, ppv['orden'])
    R['errores'] = errs; R['errores_v115'] = ev
    return R


ROJOS_DEL_MODELO = {'ronda2': {12, 18, 45, 56}, 'ronda3': {45, 56}, 'ronda4': {56}, 'ronda5': set()}


async def c_rondas(b):
    R = {}
    for r, quiero in ROJOS_DEL_MODELO.items():
        pz = os.path.join(C.RAIZ, 'pruebas', 'rev761', r, 'quitadas_azar.py')
        fa = tempfile.mktemp(prefix=f'k064-{r}-', suffix='.json')
        env = dict(os.environ, APP=os.path.join(C.APPDIR, 'index.html'), SEMILLA='1', N='120', SOLO='12,18,45,46,56,114', FALLAS=fa, CHROME=C.CHROME or '')
        pr = await asyncio.create_subprocess_exec(sys.executable, pz, env=env, stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE)
        out, err = await pr.communicate()
        try:
            fallas = json.load(open(fa, encoding='utf-8')); os.remove(fa)
        except Exception as ex:
            fallas = None; R[f'info_{r}_stderr'] = err.decode()[-400:]
        rojos = {x['k'] for x in fallas} if fallas is not None else None
        R[f'info_{r}_rojos'] = sorted(rojos) if rojos is not None else None
        if fallas:
            R[f'info_{r}_mensajes'] = {x['k']: x['fallas'] for x in fallas}
        C.ok(R, f'{r}_46_y_114_en_verde', rojos is not None and not ({46, 114} & rojos), R[f'info_{r}_rojos'])
        R[f'info_{r}_otros_rojos_del_modelo_el_13_nov'] = sorted(quiero)   # dependen del día (el modelo viejo de cada ronda): no se comprueban
    return R


# ---------------------------------------------------------------- 5 · barrido contra una referencia de H3 (116-Q41, 14 nov)
# v7.116 · 116-Q41: todos los estados con more0 de las semillas 1 y 2 de quitadas_azar.py (k064_barrido.json, sacados una vez de `generar` de
# rev761/ronda5, leído sin cambiarlo; el nombre de marca de la primera deuda pasa a «Tarjeta Roja»; s1_46, s1_114 y s2_92 son iguales a los de k064_estados.json).
# La referencia sale de 8e.3 H3 y 8e.1 B, no de moreTo: el final del mes 1 del plan de «Terminás» (planEndQ(...).F.bal, el de 6by.2), de ahí el
# plan de siempre con `simulate` (su mes 1 es el mes 2 del plan), y la primera lista de ese plan con alguna deuda que se nombra (liveName de la deuda
# de hoy). Se comparan «Lo de más va a» de Tu plan (todas las de la lista, en orden), targetDebt(), «Empezás por» del paso 5, la deuda que sugiere
# «Me cayó plata extra» y la primera que nombra ¿Y si…? con ₡1,000 (H3: «las cuatro nombran la de F6»), y que todas digan la misma primera deuda.
# «Lo de más va a» sale solo con más de una deuda con saldo y no solo compras a cuotas (plan_more_to, l. ~1245 del spec); si no sale, no se compara.
# Con solo compras a cuotas la referencia no nombra a nadie (C5: lo de más nunca va a una compra a cuotas) y Tu plan no dice la frase.
BARRIDO = json.load(open(os.path.join(C.AQUI, 'k064_barrido.json'), encoding='utf-8'))
# Segunda referencia, en Python y sin la app: modelo.py de rev761/ronda5 (con 6by.2 y H3 desde 116-Q41: nombres_b y more0_b). Tiene que decir lo mismo.
sys.path.insert(0, os.path.join(C.RAIZ, 'pruebas', 'rev761', 'ronda5'))
import modelo as MOD  # noqa: E402
from decimal import Decimal as _D  # noqa: E402


def ref_python(c):
    ids = {d['id'] for d in c['hoy']}; por = {}
    for p in c['ps']:
        if not p['extra'] and p['date'].startswith('2026-10') and p['debt'] not in ids:
            por[p['debt']] = por.get(p['debt'], _D(0)) + _D(str(p['total']))
    g = sum((v.quantize(_D(1), rounding='ROUND_HALF_UP') for v in por.values()), _D(0))   # lo de las quitadas, como g_de de quitadas_azar.py
    ds = [dict(d) for d in c['hoy']]
    return MOD.more0_b(ds, c['ps'], '2026-10', c['bud'], c['met'], gone=g), [ds[i]['name'] for i in MOD.nombres_b(ds, c['ps'], '2026-10', c['bud'], c['met'], gone=g)]
REF_H3 = r"""()=>{const ds=S.debts,g=goneSum(ds,S.budget),E=f5Base(ds,S.budget,S.method,g);const m0=more0(E,S.budget,g);if(!m0)return {more0:false};
  const e=planEndQ(ds,S.budget,S.method,plan(),monthPayments());if(!e||!e.q||!e.F)return {more0:true,q:!!(e&&e.q),ref:null};
  const d2=ds.map((d,i)=>{const x={...d,balance:Math.max(0,e.F.bal[i])};delete x.xc;return x;}),h=[];simulate(d2,S.budget,S.method,{hits:h});
  let ref=[];for(const L of h){const nm=L.filter(i=>ds[i]&&liveName(ds[i]));if(nm.length){ref=nm.map(i=>ds[i].name);break;}}
  const t=targetDebt();let sug=null;if(ds.some(d=>d.balance>.005)){shExtra();const s=document.querySelector('#xDebt');sug=s?s.options[s.selectedIndex].text:null;closeSheet(true);}
  const vivas=ds.filter(d=>d.balance>.005);return {more0:true,q:true,ref,target:t?t.name:null,extra_sugiere:sug,vivas:vivas.length,solo_cuotas:vivas.every(d=>d.type==='cuotas')}}"""


def lista(fr):
    if not fr:
        return []
    return re.split(r' y |, ', fr[len('Lo de más va a '):-1])


def primero(txt, nombres):
    pos = [(txt.find(n), n) for n in nombres if txt and txt.find(n) >= 0]
    return min(pos)[1] if pos else None


async def barrido_uno(b, clave, c):
    ctx, pg, errs = await C.abrir(b, estado_de(c), reloj=RELOJ, fijo=True)
    try:
        r = await pg.evaluate(REF_H3)
        if not r['more0']:
            return None
        nombres = [d['name'] for d in c['hoy']]
        await C.ir(pg, 'debts')
        r['tu_plan'] = lista(frase((await pg.evaluate(PLAN))['orden']))
        r['ysi'] = None
        if await pg.query_selector('#planCard [data-action=whatif]'):
            await pg.click('#planCard [data-action=whatif]'); await C.esperar(pg, 300)
            ch = await pg.evaluate("()=>[...document.querySelectorAll('[data-action=whatif][data-k]')].map(b=>b.dataset.k)")
            if 'extra' in ch:
                await pg.fill('#wAmt', '1000'); await C.esperar(pg, 250)
                r['ysi'] = primero(C.norm(await pg.evaluate("()=>{const e=document.querySelector('#wRes');return e?e.innerText:''}")), nombres)
            await pg.evaluate("()=>closeSheet(true)")
        st = await pg.evaluate(JS_PASO, 5); await C.esperar(pg, 300)
        r['paso'] = st
        r['empezas'] = await pg.evaluate("()=>{const e=document.querySelector('.wz-starts .wz-v');return e?e.textContent.replace(/\\s+/g,' ').trim():null}")
        r['errores'] = list(errs)
        return r
    finally:
        await ctx.close()


async def c_barrido(b):
    R = {}
    sem = asyncio.Semaphore(3)

    async def uno(k):
        async with sem:
            return k, await barrido_uno(b, k, BARRIDO[k])
    res = dict(await asyncio.gather(*[uno(k) for k in BARRIDO]))
    con = {k: v for k, v in res.items() if v is not None}
    malos = {}
    for k, r in con.items():
        m = []
        ref = r.get('ref')
        if ref is None:
            m.append(f'sin el plan de «Terminás» con 8e.1 B (q={r.get("q")})')
        elif not ref:
            if not r['solo_cuotas'] or r['tu_plan']: m.append(f'la referencia no nombra ninguna deuda (solo cuotas: {r["solo_cuotas"]}; Tu plan {r["tu_plan"]})')
        else:
            sale = r['vivas'] > 1 and not r['solo_cuotas']
            if r['tu_plan'] != (ref if sale else []): m.append(f'Tu plan «Lo de más va a» {r["tu_plan"]} y H3 {ref if sale else "sin la frase"} ({r["vivas"]} con saldo)')
            if r['target'] != ref[0]: m.append(f'targetDebt {r["target"]} y H3 {ref[0]}')
            if r['paso'] != 5 or r['empezas'] != ref[0]: m.append(f'paso 5 (llegó al {r["paso"]}) «Empezás por {r["empezas"]}» y H3 {ref[0]}')
            if r['extra_sugiere'] != ref[0]: m.append(f'«Me cayó plata extra» sugiere {r["extra_sugiere"]} y H3 {ref[0]}')
            if r['ysi'] is not None and r['ysi'] != ref[0]: m.append(f'¿Y si…? nombra primero {r["ysi"]} y H3 {ref[0]}')
            m0p, rp = ref_python(BARRIDO[k])
            if not m0p or rp != ref: m.append(f'modelo.py (Python) more0={m0p} nombra {rp} y la referencia en la página {ref}')
            cuatro = {r['target'], r['empezas'], r['extra_sugiere']} | set(r['tu_plan'][:1]) | ({r['ysi']} if r['ysi'] is not None else set())
            if len(cuatro) != 1: m.append(f'las pantallas nombran primeras distintas: {sorted(map(str, cuatro))}')
        if r.get('errores'): m.append(f'errores: {r["errores"][:2]}')
        if m: malos[k] = m
    for k, r in res.items():   # y al revés: donde la app no ve more0, el modelo tampoco
        if r is None and ref_python(BARRIDO[k])[0]: malos[k] = ['modelo.py ve more0 y la app no']
    R['info_estados'] = len(res)
    R['info_con_more0'] = len(con)
    R['info_sin_ysi'] = sorted(k for k, r in con.items() if r.get('ysi') is None)
    R['info_h3_por_estado'] = {k: (r.get('ref') or [])[:4] for k, r in sorted(con.items())}
    # Que el barrido mida algo: los estados donde la Revisión vio que la v7.116 cambia el nombre (6bv.3; s2_10 y s2_23 cambian la primera deuda)
    # tienen que tener more0, y tienen que ser muchos (la Revisión contó 162 de 239).
    hay = {'s1_32', 's1_40', 's1_113', 's2_6', 's2_10', 's2_23', 's2_54', 's2_86', 's1_46', 's1_114', 's2_92'}
    C.ok(R, 'control_el_barrido_tiene_more0_en_los_estados_de_la_revision', hay <= set(con) and len(con) >= 150, sorted(hay - set(con)) or len(con))
    C.ok(R, 'h3_en_todos_los_estados_con_more0', not malos, malos)
    return R


async def c_pago_bienvenida(b):
    R = {}
    ds = [C.deuda('a', 'Tarjeta Roja', 'card', 300000, 15000.45, 15, apr=36),
          C.deuda('b', 'Banco Azul', 'loan', 500000, 20000, 20, apr=24),
          C.deuda('c', 'Casa Gris', 'card', 20000, 5000, 5, apr=30)]
    pago = C.pago('pre0', 'onb', '2026-10-03', 60000, interest=0)
    pago['pre'] = 1
    e = C.estado(ds, [pago], budget=55000, method='snowball', salary=900000, essentials=400000, payday=30)
    ctx, pg, errs = await C.abrir(b, e, reloj=RELOJ, fijo=True)
    pre = await pg.evaluate("()=>{const D=d1State(S.debts,S.budget),g=goneSum(S.debts,S.budget),E=f5Base(S.debts,S.budget,S.method,g);return {modo:D.mode,bienvenida:S.payments.filter(p=>p.pre===1).length,more0:more0(E,S.budget,g),nombres:moreTo(S.debts,S.budget,S.method).map(i=>S.debts[i].name)}}")
    R['info_precondicion'] = pre
    C.ok(R, 'pago_bienvenida_modo_cubierto_y_more0', pre['modo'] == 'covered' and pre['more0'] is True and pre['bienvenida'] == 1, pre)
    C.ok(R, 'pago_bienvenida_nombra_mes2', pre['nombres'] == ['Casa Gris', 'Tarjeta Roja'], pre['nombres'])
    await C.ir(pg, 'debts')
    visibles = await pg.evaluate("()=>[...document.querySelectorAll('#view .rc-ruta .rc-va .rc-nombre')].filter(e=>e.getClientRects().length&&getComputedStyle(e).visibility!=='hidden').map(e=>e.innerText.replace(/\\s+/g,' ').trim())")
    C.ok(R, 'pago_bienvenida_paradas_visibles', sorted(visibles) == ['Casa Gris', 'Tarjeta Roja'], visibles)
    R['errores'] = errs
    await ctx.close()
    return R


CASOS = [(f'frase_{k}', c_frase(k)) for k in CASOS_K] + [(f'igual_{k}', c_igual(k)) for k in CASOS_K] + [('sin_more0', c_sin_more0), ('rondas_2a5', c_rondas),
                                                                                                          ('pago_bienvenida', c_pago_bienvenida), ('barrido', c_barrido)]

if __name__ == '__main__':
    C.correr(CASOS, 'v7116/k064_nombres.py (K064, spec 6bv)')
