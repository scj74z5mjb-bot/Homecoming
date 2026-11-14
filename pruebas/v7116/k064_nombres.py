"""k064_nombres.py · v7.116, spec 6bv (arreglo de K064): «Lo de más va a» nombra a todas las del mes 2 cuando lo de las deudas quitadas deja el
mes 1 en los mínimos. Usa assert.

Regla 12: lo escribió un agente que NO escribió el spec ni escribe el código, desde 6bv.1 a 6bv.4 (y el informe que cita,
/mnt/project-files/revision/2026-11-13-rev761-rojas-v7115.md, «El bloqueante»). pruebas/rev761/ no se toca.

Los estados: se sacaron UNA vez del generador de pruebas/rev761/ronda5/quitadas_azar.py (`generar`, leído sin cambiarlo, con su modelo.py),
semilla 1 casos 46 y 114, semilla 2 caso 92, y están en k064_estados.json. Único cambio: «Visa Roja» se llama «Tarjeta Roja» (datos sin nombres de
marca); la frase esperada cambia igual. Reloj fijo: 14 oct 2026, 10:00 de Costa Rica (YM = 2026-10, el de quitadas_azar.py).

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
        extra» con el monto del generador) son iguales carácter por carácter en la app y en la v7.115; la primera deuda de targetDebt(), «Empezás
        por» del paso 5 y la sugerida de «Me cayó plata extra» también.
  sin_more0   3 · sin deudas quitadas: lo de más del mes 1 termina la Tarjeta Chica y sobra para el Préstamo Grande (la lista del mes 1 tiene dos,
        la del mes 2 una). Tu plan sigue diciendo «Lo de más va a Tarjeta Chica y Préstamo Grande.», igual que la v7.115.
        Mutante que mata: moreTo que salta la lista del mes 1 siempre (no solo con more0) → «Lo de más va a Préstamo Grande.».
  rondas_2a5  4 · rev761/ronda2…5/quitadas_azar.py, sin tocarlas, con SOLO=12,18,45,46,56,114: 46 y 114 en verde. Los demás rojos que dio el
        informe el 13 nov (ronda 2: 12, 18, 45, 56; ronda 3: 45, 56; ronda 4: 56) son del modelo viejo de cada ronda y cambian con el día (el 14 nov,
        con la v7.115, ya no salen): se guardan en info_, no se comprueban. Con la v7.115 falla (46 y 114 rojos): no es control.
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
        shutil.rmtree(tmp, True); _PRE['p'] = None
    return _PRE['p']


PRECOND = r"""()=>{const ds=S.debts,budget=S.budget,method=S.method,h=[],g=goneSum(ds,budget);const E=f5Base(ds,budget,method,g),D=d1State(ds,budget);
  simulate(E,budget,method,{hits:h,firstLess:g,int1:recInt(ds),first:D.mode==='covered'||D.att.length?null:monthEnd(ds,budget,method,undefined,E,g)});
  const nm=L=>(L||[]).filter(i=>ds[i]&&liveName(ds[i])).map(i=>ds[i].name);
  return {more0:more0(E,budget,g),g,mes1:(h[0]||[]).map(i=>ds[i]&&ds[i].name),mes1_nombrables:nm(h[0]),mes2_nombrables:nm(h[1])}}"""
PLAN = r"""()=>{const N=s=>(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();const c=document.getElementById('planCard'),o=document.getElementById('planOrder');
  return {card:N(c?c.innerText:''),orden:N(o?o.innerText:'')}}"""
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
    R['ysi'] = None
    if await pg.query_selector('#planCard [data-action=whatif]'):
        await pg.click('#planCard [data-action=whatif]'); await C.esperar(pg, 350)
        ch = await pg.evaluate("()=>[...document.querySelectorAll('[data-action=whatif][data-k]')].map(b=>b.dataset.k)")
        if 'extra' in ch:
            await pg.fill('#wAmt', str(c['monto'])); await C.esperar(pg, 300)
        R['ysi'] = C.norm(await pg.evaluate("()=>{const s=document.getElementById('sheet');return s?s.innerText:''}"))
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


def c_igual(k):
    async def f(b):
        R = {}
        c = EST[CASOS_K[k][0]]
        a, ea = await todo_visible(b, c, C.APPDIR)
        v, ev = await todo_visible(b, c, C.v115())
        for x in ('hoy', 'plan', 'paso5', 'ysi'):
            C.ok(R, f'control_{x}_igual_a_la_v7115_sin_la_frase', a[x] == v[x] and a[x], {'app': a[x], 'v115': v[x]})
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


CASOS = [(f'frase_{k}', c_frase(k)) for k in CASOS_K] + [(f'igual_{k}', c_igual(k)) for k in CASOS_K] + [('sin_more0', c_sin_more0), ('rondas_2a5', c_rondas)]

if __name__ == '__main__':
    C.correr(CASOS, 'v7116/k064_nombres.py (K064, spec 6bv)')
