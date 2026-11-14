"""v793/pagodemas.py · prueba independiente de 6ak.1 (v7.93, K039 A): lo pagado de más a una deuda sale de «Lo que te queda».

Regla 12: la escribió un agente que NO construyó la v7.93, desde el texto de 6ak.1 y 6ak.4 (y 6t.1, 6y.1, 6q.2 N6 y N8 para el contexto), con la
técnica de la Revisión xhigh del 2 nov (/mnt/project-files/revision/k039-6ak1-revision-2026-11-02.md y sus sondas). No se leyó el código de la
v7.93 para decidir lo esperado. De la app solo se usa lo que ya existía en la v7.92 para LLEGAR (el estado en localStorage, S, tab, render, «Ya pagué»
de Hoy) y para LEER: la pantalla («Tu mes» en Tu plata, la cajita «Hasta tu día de pago» y la tarjeta del pago de Hoy, las cajitas y la hoja de la
quincena del PRO) y, como la sonda de Revisión, `monthPayments()` (los campos `plan`, `amount`, `paid`, `all`, `rest` que nombra el spec),
`dueThisMonth` y `d1State` (para saber que el montaje es «cubierto»). Lo pagado a cada deuda este mes (`paidR`) lo calcula la prueba desde los
pagos que ella misma escribe.

La regla (6ak.1): con deudas con saldo, D = Σ por fila de «Pagos de este mes» de máx(plan, lo pagado a esa deuda este mes) − Σ rest (filas con
marca). «Tus deudas» en dos filas (6t.1): «Pagado ✓» −round(p) y «Por pagar» −(D − round(p)), p = mín(P, D). «Lo que te queda» = lo que te llega −
lo básico − gastos del año − ahorro − D. La quincena del PRO: «Del 1 al 15» suma de las filas vivas con día 1–15 máx(plan, lo pagado) (sin marca) o
lo pagado (con marca o quitadas); «Del 16…» es D menos eso.

El ejemplo del spec (6ak.1): te llegan ₡1,000,000, lo básico ₡400,000, gastos del año ₡28,708 (uno de ₡344,496, que da round(344,496 ÷ 12) =
₡28,708), sin ahorro al mes, pago al mes ₡30,000 = los mínimos (Tarjeta A ₡10,000 el 5, Tarjeta B ₡20,000 el 20; las dos al 24 %), día de pago 24.
Reloj fijo: 10 nov 2026, 10:00 (el de la sonda de Revisión). Los pagos se anotan como una persona: Hoy › «Ya pagué» (el monto escrito o el que
propone, el interés que propone).

Casos (SOLO=ej25,ej40,todo,quincena,cubierto,azar):
  ej25      ₡25,000 a la Tarjeta A: «Tu mes» «Pagado ✓ −₡25,000» (con ✓) y «Por pagar −₡20,000»; «Lo que te queda» ₡526,292; Hoy «Hasta tu día de
            pago» ₡526,292. ES a 390 y EN a 320 (las etiquetas son las de la v7.92, yv_row_paid y mp_to_pay; los montos, los mismos).
  ej40      ₡40,000 a la Tarjeta A: «Pagado ✓ −₡40,000» y «Por pagar −₡20,000» (antes una sola fila −₡30,000); ₡511,292; Hoy igual.
  todo      las dos pagadas, una de más (A ₡25,000 y B lo que propone; A lo que propone y B ₡50,000): una fila «Pagadas este mes ✓» con −lo pagado;
            la tarjeta del pago de Hoy dice «{total} en total» y «Lo que te queda» = 1,000,000 − 400,000 − ese total − 28,708 = Hoy.
  quincena  PRO con «Por quincena» (₡500,000 del 1 al 15): con ₡25,000 a A, en la hoja «Del 1 al 15» las deudas son ₡25,000 y «Del 16 al fin de
            mes» ₡20,000 (Sale − lo básico de esa mitad − gastos del año de esa mitad); las cajitas suman «Lo que te queda». Con ₡40,000: 40,000 y
            20,000. Con B pagada de más (₡50,000): 10,000 y 50,000. Con A a medias y la marca «Sí, era todo» (₡6,000, escrito en el estado): 6,000 y
            20,000 (control: igual en la v7.92).
  cubierto  modo «cubierto» (6y.1): un pago de la bienvenida de ₡15,000 antes del plan, sin deuda, con la Tarjeta A (mínimo ₡10,000, el 20) y pago
            al mes ₡10,000; la Tarjeta A está cubierta. Un pago de ₡12,000 a la Tarjeta A (la saca de `cov`, recibe su fila): D = 15,000 +
            máx(10,000, 12,000) = 27,000, «Lo que te queda» ₡544,292 (la v7.92: ₡546,292). Controles: sin ese pago, ₡556,292 y «cubierto»; con un
            pago de ₡5,000, D = 25,000 en las dos versiones («Pagado ✓ −₡20,000», «Por pagar −₡5,000», ₡546,292).
  azar      estados al azar (semilla 793; 3, 10, 20 y 30 nov) con pagos de más, a medias, con marca, deudas quitadas, pagos «extra», pagos de la
            bienvenida, compras a cuotas y deudas terminadas: con deudas con saldo, la suma de las filas «Tus deudas» = D de 6ak.1 con 6bh.3 (una
            fila pendiente cuenta lo pagado al colón + lo que falta), «Lo que te queda» = 600,000 − D, «Por pagar» = lo que falta en «Pagos de
            este mes» (Σ round(amount) de las filas sin pagar, N1 de la Revisión), y con el PRO la cajita «Primera» = a1 − e1 − dA; todo exacto,
            sin ±₡1 (K075). En los estados que modela pruebas/ref6bh.py (referencia aparte de 6bh, sin leer la app): T, las filas de «Tus deudas»,
            «Lo que te queda» y «Por pagar» iguales a ella, al colón. Sin pagos de más (controles), «Tu mes», Hoy y las cajitas dicen lo mismo que
            la v7.92, número por número, salvo los estados que cambia 6bh.3 (v7.109: una parte o un «Faltan» con céntimos hacia arriba), que se
            cuentan aparte; Hoy = «Lo que te queda» siempre.

Cada caso imprime un JSON con ok_* (lo nuevo: falla con la v7.92) y ok_control_* (pasan con la v7.92 y con la v7.93). Termina con assert.
La copia de la v7.92 para comparar (los controles de «no cambia») sale de `git archive 02062f67 app` (V792=<carpeta> para otra).
Uso:  cd pruebas && CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v793/pagodemas.py [carpeta de la app]   (por defecto ../app)
      FONTCONFIG_FILE=$PWD/letra-angosta.conf python v793/pagodemas.py     (la otra letra; esta prueba no mide anchos, pero se corre igual)
"""
import asyncio, atexit, json, os, random, re, shutil, subprocess, sys, tempfile, traceback

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v790'))
from _v790 import abrir, esperar, cerrar_recorrido, ok, resultado, es_control, async_playwright, CHROME, SOLO, FUENTE, LETRA, KEY_POR_DEFECTO  # noqa: E402,F401
from _comun import deuda, estado, pago  # noqa: E402
sys.path.insert(0, os.path.join(AQUI, '..'))
import ref6bh  # noqa: E402  (referencia aparte de 6bh, escrita desde el spec sin leer la app)

RELOJ = '2026-11-10T10:00:00-06:00'
V792_COMMIT = '02062f67'
SAL, ESS, YR = 1000000, 400000, 28708
YEARLY = [{'id': 'y1', 'name': 'Marchamo', 'amount': 344496, 'month': 6}]   # round(344,496 / 12) = 28,708


def R(x):
    return int(x + 0.5) if x >= 0 else -int(-x + 0.5)


def queda(D, yr=YR, fund=0):
    return SAL - ESS - yr - fund - D


# ---------------------------------------------------------------- la v7.92 congelada
_V792 = {}


def v792():
    if 'p' in _V792:
        return _V792['p']
    p = os.environ.get('V792')
    if p:
        _V792['p'] = os.path.abspath(p) if os.path.isfile(os.path.join(p, 'index.html')) else None
        return _V792['p']
    repo = os.path.abspath(os.path.join(AQUI, '..', '..'))
    tmp = tempfile.mkdtemp(prefix='v793pm-v792-')
    try:
        a = subprocess.run(['git', '-C', repo, 'archive', V792_COMMIT, 'app'], capture_output=True, check=True).stdout
        subprocess.run(['tar', '-x', '-C', tmp], input=a, check=True)
        _V792['p'] = os.path.join(tmp, 'app') if os.path.isfile(os.path.join(tmp, 'app', 'index.html')) else None
    except Exception:
        _V792['p'] = None
    if _V792['p'] is None:
        shutil.rmtree(tmp, True)
    else:
        atexit.register(shutil.rmtree, tmp, True)
    return _V792['p']


# ---------------------------------------------------------------- estados
def ejemplo(**k):
    A = deuda('a', 'Tarjeta A', 'card', 500000, 10000, 5, apr=24)
    B = deuda('b', 'Tarjeta B', 'card', 1000000, 20000, 20, apr=24)
    e = estado([A, B], [], salary=SAL, essentials=ESS, payday=24, budget=30000, method='avalanche', yearly=[dict(y) for y in YEARLY],
               fund={'balance': 0, 'monthly': 0}, name='Ana')
    e.update(k)
    return e


def pro_quincena(a=500000):
    return {'on': True, 'g': [], 'q': {'on': True, 'a': a}}


# ---------------------------------------------------------------- leer
N_JS = "const n=s=>String(s==null?'':s).replace(/[\\u00a0\\u202f\\u2009]/g,' ').replace(/\\s+/g,' ').trim();"

TU_MES_JS = "()=>{" + N_JS + r"""
 const rows=[...document.querySelectorAll('#payOrder .row-btn')].map(b=>{const nm=b.querySelector('.name');const sm=nm&&nm.querySelector('small');
   return {nombre:nm?n([...nm.childNodes].filter(x=>x.nodeType===3).map(x=>x.textContent).join('')):'',chica:sm?n(sm.textContent):'',monto:n((b.querySelector('.amt')||{}).textContent),ok:b.classList.contains('ok')}});
 const tot=document.querySelector('#mnTot');
 const L=I18N[S.lang]||I18N.es;
 return {filas:rows,total:tot?n(tot.textContent):null,etq:{deudas:n(L.mn_o_debts||''),pagado:n(L.yv_row_paid||''),por_pagar:n(L.mp_to_pay||'')}}}"""

HOY_JS = "()=>{" + N_JS + r"""
 const c=document.getElementById('untilCard');const d=c&&(c.querySelector('.dato')||c);
 const f=document.querySelector('#view .focus-card');
 return {hasta:d?n(d.textContent):null,foco:f?n(f.innerText).slice(0,400):null}}"""

# v7.95 · spec 6an: afuera hay una sola cajita (#pfQNow); las dos quincenas (antes #pfQ1 y #pfQ2) se leen en la hoja que abre: el «Queda» de cada caja (#pfQB1, #pfQB2).
# Sin #pfQNow (la copia de la v7.92 con la que se compara «igual_v792_sin_de_mas») se leen las cajitas de antes, que ahí sí existen.
CAJITAS_JS = "()=>{" + N_JS + "if(!document.getElementById('pfQNow'))return ['#pfQ1 .num','#pfQ2 .num'].map(s=>{const e=document.querySelector(s);return e?n(e.textContent):null});const abrio=!sheetOpen();if(abrio)shQuin();const r=[1,2].map(k=>{const b=document.getElementById('pfQB'+k);const st=b?[...b.querySelectorAll('.runway strong')]:[];return st.length?n(st[st.length-1].textContent):null});if(abrio)closeSheet(true);return r}"

# la hoja de la quincena (6q.2 N8): dos cajas («Del 1 al 15» y «Del 16 al fin de mes», pp_q1/pp_q2) con Entra, Sale y Queda (pp_in, pp_out, pp_rest)
QUIN_HOJA_JS = "()=>{" + N_JS + r"""
 const L=I18N[S.lang]||I18N.es,c=s=>n(String(s||'').replace(/<[^>]+>/g,''));const lab={entra:c(L.pp_in),sale:c(L.pp_out),queda:c(L.pp_rest)};
 return [1,2].map(k=>{const b=document.getElementById('pfQB'+k);if(!b)return null;const o={rotulo:n(b.innerText).slice(0,60)};
   for(const r of b.querySelectorAll('.runway')){const s=n((r.querySelector('span')||{}).textContent),v=n((r.querySelector('strong')||{}).textContent);
     for(const [x,l] of Object.entries(lab))if(s===l)o[x]=v;}return o})}"""

# «Pagos de este mes» (monthPayments): solo los campos que nombra el spec
FILAS_JS = r"""()=>{const r2=x=>Math.round((+x||0)*100)/100;let mp=[];try{mp=monthPayments();}catch(e){return {err:String(e)}}
 return {filas:mp.map(x=>({id:x.d&&x.d.id,nombre:x.d&&x.d.name,gone:!!(x.d&&x.d.gone),plan:r2(x.plan),amount:r2(x.amount),paid:!!x.paid,
   paidTotal:r2(x.paidTotal),all:!!x.all,rest:x.rest==null?0:r2(x.rest),dia:(()=>{try{return dueThisMonth(x.d)}catch(e){return null}})()})),
   cov:[...(mp.covered||[])],hoy:localISO()}}"""


def dinero(s):
    """'−₡30,633' → -30633 ; '₡469,367' → 469367 ; None si no hay número."""
    if s is None:
        return None
    s = str(s).replace('−', '-')
    m = re.search(r'(-?)\s*[₡$]?\s*(\d[\d,]*(?:\.\d+)?)', s)
    if not m:
        return None
    v = float(m.group(2).replace(',', ''))
    return -v if m.group(1) else v


def con_signo(total_txt):
    v = dinero(total_txt)
    if total_txt and v is not None and re.search(r'no alcanza|short by', total_txt, re.I):
        v = -abs(v)
    return v


async def cerrar_hoja(pg):
    for _ in range(6):
        st = await pg.evaluate("""()=>{const s=document.getElementById('sheet'),c=document.getElementById('confirm');
          return {abierta:!!s&&s.classList.contains('open'),full:!!s&&s.classList.contains('full'),pregunta:!!c&&c.classList.contains('open')}}""")
        if not st['abierta']:
            break
        if st['full'] and not st['pregunta'] and await pg.locator('#fullBar button').count():
            await pg.click('#fullBar button')
        else:
            await pg.click('#shade', position={'x': 100, 'y': 8}, force=True)
        await esperar(pg, 450)


async def ir(pg, t_):
    await cerrar_hoja(pg)
    await pg.click(f'.tabs [data-tab={t_}]'); await esperar(pg, 550)
    await pg.evaluate("()=>window.scrollTo(0,0)"); await esperar(pg, 150)


def deudas_de(tm):
    et = tm['etq']['deudas']
    filas = [r for r in tm['filas'] if r['nombre'] in (et, 'Tus deudas', 'Your debts')]
    return filas


async def tu_mes(pg):
    await ir(pg, 'savings')
    o = await pg.evaluate(TU_MES_JS)
    f = deudas_de(o)
    o['deudas'] = [(r['chica'] + ' ' + r['monto']).strip() for r in f]
    o['deudas_ok'] = [r['ok'] for r in f]
    o['queda'] = con_signo(o['total'])
    del o['filas']
    return o


async def hoy(pg):
    await ir(pg, 'today')
    o = await pg.evaluate(HOY_JS)
    o['queda'] = con_signo(o['hasta'])
    return o


async def quincena(pg):
    await ir(pg, 'savings')
    caj = await pg.evaluate(CAJITAS_JS)
    hoja_ = None
    if await pg.locator('#pfQNow').count():   # v7.95 · spec 6an: la cajita de hoy abre la hoja con las dos cajas
        await pg.locator('#pfQNow').scroll_into_view_if_needed(); await pg.click('#pfQNow'); await esperar(pg, 650)
        hoja_ = await pg.evaluate(QUIN_HOJA_JS)
        await cerrar_hoja(pg)
    return caj, hoja_


async def cerrar_avisos(pg):
    for _ in range(4):
        if not await pg.evaluate("()=>{const s=document.getElementById('sheet');return !!s&&s.classList.contains('open')}"):
            break
        await cerrar_hoja(pg)


async def hoja_texto(pg):
    return await pg.evaluate("()=>{const s=document.getElementById('sheet'),b=document.getElementById('sheetBody');" + N_JS +
                             "return s&&s.classList.contains('open')&&b?n(b.innerText):''}")


async def pagar(pg, nombre, monto=None, era_todo=None):
    """Hoy › «Ya pagué» (la primera fila pendiente): la hoja es de `nombre`; el monto escrito (o el que propone), el interés que propone,
    «Anotar el pago». Si la app pregunta «¿Pagaste todo…?», «Sí, era todo» (era_todo=True) o «No, me falta pagar»."""
    await ir(pg, 'today')
    await pg.click('#view [data-action=pay]'); await esperar(pg, 700)
    h = await hoja_texto(pg)
    o = {'deuda': nombre, 'hoja_de_la_deuda': nombre in h}
    if monto is not None:
        await pg.fill('#pTotal', str(monto)); await esperar(pg, 250)
    o['total'] = await pg.input_value('#pTotal')
    await pg.click('#sheet [data-action=pay-confirm]'); await esperar(pg, 800)
    if await pg.locator('#sheet [data-action=pay-all]').count():
        txt = 'Sí, era todo' if era_todo else 'No, me falta pagar'
        o['pregunta'] = txt
        await pg.click(f'#sheet [data-action=pay-all]:has-text("{txt}")'); await esperar(pg, 900)
    await esperar(pg, 500)
    await cerrar_avisos(pg)
    return o



async def pagos_guardados(pg):
    return await pg.evaluate("()=>S.payments.map(p=>({debt:p.debt,total:p.total,date:p.date,extra:!!p.extra,all:!!p.all}))")


def num(s):
    return abs(dinero(s)) if dinero(s) is not None else None


# ================================================================ ej25 / ej40
async def caso_ejemplo(b, monto, esperado_filas, esperado_queda):
    Rr = {}
    for (W, H, lang) in [(390, 844, 'es'), (320, 568, 'en')]:
        pref = f'{lang}{W}'
        ctx, pg, errs = await abrir(b, W=W, H=H, est_=ejemplo(lang=lang), tema='light', lang=lang, reloj=RELOJ)
        try:
            antes = await tu_mes(pg); hoy0 = await hoy(pg)
            p = await pagar(pg, 'Tarjeta A', monto)
            guardados = await pagos_guardados(pg)
            tm = await tu_mes(pg); hh = await hoy(pg)
            filas = await pg.evaluate(FILAS_JS)
            Rr[f'errores_{pref}'] = errs
        finally:
            await ctx.close()
        et = tm['etq']
        esp = [f"{et['pagado'] if k == 'pagado' else et['por_pagar']} −₡{v:,}" for k, v in esperado_filas]
        info = {'antes': antes, 'pago': p, 'guardados': guardados, 'tu_mes': tm, 'hoy': hh, 'filas': filas}
        ok(Rr, f'control_{pref}_antes_por_pagar_30000', antes['deudas'] == [f"{et['por_pagar']} −₡30,000"] and antes['queda'] == 541292
           and hoy0['queda'] == 541292, info)
        ok(Rr, f'control_{pref}_pago_anotado', p['hoja_de_la_deuda'] and [(g['debt'], g['total']) for g in guardados] == [('a', monto)], info)
        ok(Rr, f'control_{pref}_plan_A10000_B20000', [(f['id'], f['plan']) for f in filas.get('filas', [])] == [('a', 10000), ('b', 20000)], info)
        ok(Rr, f'{pref}_filas_tus_deudas', tm['deudas'] == esp and tm['deudas_ok'] == [k == 'pagado' for k, _ in esperado_filas],
           {'esperado': esp, 'visto': tm['deudas'], 'ok': tm['deudas_ok']})
        ok(Rr, f'{pref}_lo_que_te_queda', tm['queda'] == esperado_queda, {'esperado': esperado_queda, 'visto': tm['total']})
        ok(Rr, f'{pref}_hoy_hasta_tu_dia_de_pago', hh['queda'] == esperado_queda, {'esperado': esperado_queda, 'visto': hh['hasta']})
        ok(Rr, f'control_{pref}_hoy_igual_a_tu_mes', hh['queda'] == tm['queda'], {'hoy': hh['hasta'], 'tu_mes': tm['total']})
    # 6ak.1 «No cambia»: la lista «Pagos de este mes» (sus filas), igual que en la v7.92 con el mismo pago
    ref = v792()
    if ref:
        res = []
        for carpeta in (None, ref):
            ctx, pg, errs = await abrir(b, W=390, H=844, est_=ejemplo(), tema='light', lang='es', reloj=RELOJ, carpeta=carpeta)
            try:
                await pagar(pg, 'Tarjeta A', monto)
                res.append(await pg.evaluate(FILAS_JS))
            finally:
                await ctx.close()
        ok(Rr, 'control_lista_del_mes_igual_v792', res[0] == res[1], {'app': res[0], 'v792': res[1]})
    else:
        ok(Rr, 'control_hay_copia_v792', False, 'sin copia de la v7.92')
    return Rr


async def caso_ej25(b):
    return await caso_ejemplo(b, 25000, [('pagado', 25000), ('por_pagar', 20000)], 526292)


async def caso_ej40(b):
    return await caso_ejemplo(b, 40000, [('pagado', 40000), ('por_pagar', 20000)], 511292)


# ================================================================ todo
async def caso_todo(b):
    Rr = {}
    for clave, mA, mB, total in [('a_de_mas', 25000, None, 45000), ('b_de_mas', None, 50000, 60000)]:
        ctx, pg, errs = await abrir(b, W=390, H=844, est_=ejemplo(), tema='light', lang='es', reloj=RELOJ)
        try:
            pa = await pagar(pg, 'Tarjeta A', mA)
            pb = await pagar(pg, 'Tarjeta B', mB)
            g = await pagos_guardados(pg)
            tm = await tu_mes(pg); hh = await hoy(pg)
            Rr[f'errores_{clave}'] = errs
        finally:
            await ctx.close()
        info = {'pagos': [pa, pb], 'guardados': g, 'tu_mes': tm, 'hoy': hh}
        suma = sum(x['total'] for x in g)
        ok(Rr, f'control_{clave}_pagos_anotados', pa['hoja_de_la_deuda'] and pb['hoja_de_la_deuda'] and suma == total and len(g) == 2, info)
        m = re.search(r'(₡[\d,]+) en total', hh['foco'] or '')
        en_total = num(m.group(1)) if m else None
        ok(Rr, f'control_{clave}_tarjeta_dice_en_total', en_total == total, info)
        esperado = SAL - ESS - total - YR
        ok(Rr, f'{clave}_tu_mes_una_fila_pagadas', tm['deudas'] == [f'Pagadas ✓ −₡{total:,}'] and tm['deudas_ok'] == [True],   # v7.116 · 6bw.4 (opción 13): «Pagadas ✓»
           {'esperado': f'Pagadas ✓ −₡{total:,}', 'visto': tm['deudas']})
        ok(Rr, f'{clave}_lo_que_te_queda_resta_lo_pagado', tm['queda'] == esperado, {'esperado': esperado, 'visto': tm['total']})
        ok(Rr, f'{clave}_hoy_en_total_y_lo_que_te_queda_cuadran', en_total is not None and hh['queda'] == SAL - ESS - en_total - YR,
           {'en_total': en_total, 'hoy': hh['hasta']})
        ok(Rr, f'control_{clave}_hoy_igual_a_tu_mes', hh['queda'] == tm['queda'], {'hoy': hh['hasta'], 'tu_mes': tm['total']})
    return Rr


# ================================================================ quincena
async def caso_quincena(b):
    Rr = {}
    e1, y1 = ESS // 2, YR // 2
    e2, y2 = ESS - e1, YR - y1
    a1 = 500000; a2 = SAL - a1
    variantes = [  # clave, pagos [(deuda, monto, era_todo)], dA, dB, nuevo (falla con la v7.92)
        ('sin_pagos', [], 10000, 20000, False),
        ('a_25000', [('Tarjeta A', 25000, None)], 25000, 20000, True),
        ('a_40000', [('Tarjeta A', 40000, None)], 40000, 20000, True),
        ('b_50000', [('Tarjeta A', None, None), ('Tarjeta B', 50000, None)], 10000, 50000, True),
        # con la marca «Sí, era todo» (6t.5): la hoja de «Ya pagué» no pregunta con un pago que es todo intereses, así que el pago va escrito
        ('a_marca_6000', 'marca', 6000, 20000, False),
    ]
    for clave, pagos_, dA, dB, nuevo in variantes:
        e = ejemplo(pro=pro_quincena(a1))
        if pagos_ == 'marca':
            pm = pago('m1', 'a', '2026-11-05', 6000, 6000); pm['all'] = 1
            e['payments'] = [pm]; pagos_ = []
        n_pagos = len(pagos_) + len(e['payments'])
        ctx, pg, errs = await abrir(b, W=390, H=844, est_=e, tema='light', lang='es', reloj=RELOJ)
        try:
            hechos = [await pagar(pg, n_, m_, t_) for n_, m_, t_ in pagos_]
            g = await pagos_guardados(pg)
            tm = await tu_mes(pg)
            caj, hj = await quincena(pg)
            Rr[f'errores_{clave}'] = errs
        finally:
            await ctx.close()
        pre = '' if nuevo else 'control_'
        info = {'pagos': hechos, 'guardados': g, 'tu_mes': tm, 'cajitas': caj, 'hoja': hj}
        ok(Rr, f'control_{clave}_preparado', all(h['hoja_de_la_deuda'] for h in hechos) and len(g) == n_pagos
           and hj is not None and len(hj) == 2 and all(hj) and (clave != 'a_marca_6000' or g == [{'debt': 'a', 'total': 6000, 'date': '2026-11-05', 'extra': False, 'all': True}]), info)
        sale = [num((h or {}).get('sale')) for h in (hj or [None, None])]
        vistos = [None if sale[0] is None else sale[0] - e1 - y1, None if sale[1] is None else sale[1] - e2 - y2]
        # en la v7.92 la parte de deudas es siempre 30,000 (10,000 + 20,000): la caja que dice lo mismo que la v7.92 es control
        preA = '' if dA != 10000 else 'control_'
        preB = '' if dB != 20000 else 'control_'
        ok(Rr, f'{preA}{clave}_del_1_al_15_deudas_{dA}', vistos[0] == dA, {'esperado': [dA, dB], 'visto_deudas': vistos, 'hoja': hj})
        ok(Rr, f'{preB}{clave}_del_16_deudas_{dB}', vistos[1] == dB, {'esperado': [dA, dB], 'visto_deudas': vistos, 'hoja': hj})
        q = [dinero(x) for x in caj]
        esp_q = [a1 - e1 - y1 - dA, a2 - e2 - y2 - dB]
        ok(Rr, f'{pre}{clave}_cajitas', q == esp_q, {'esperado': esp_q, 'visto': caj})
        ok(Rr, f'{pre}{clave}_lo_que_te_queda', tm['queda'] == queda(dA + dB), {'esperado': queda(dA + dB), 'visto': tm['total']})
        ok(Rr, f'control_{clave}_cajitas_suman_lo_que_te_queda', None not in q and sum(q) == tm['queda'], {'cajitas': caj, 'tu_mes': tm['total']})
    return Rr


# ================================================================ cubierto
def est_cubierto(pago_a=None):
    A = deuda('a', 'Tarjeta A', 'card', 300000, 10000, 20, apr=24)
    pagos = []
    pp = pago('w1', 'onb1', '2026-11-02', 15000); pp['pre'] = 1; pp['name'] = 'Todas mis deudas'; pagos.append(pp)
    if pago_a:
        tot, it = pago_a
        pagos.append(pago('x1', 'a', '2026-11-08', tot, it))
        A['balance'] = 300000 - (tot - it)
    return estado([A], pagos, salary=SAL, essentials=ESS, payday=24, budget=10000, method='avalanche', yearly=[dict(y) for y in YEARLY],
                  fund={'balance': 0, 'monthly': 0}, name='Ana')


async def caso_cubierto(b):
    Rr = {}
    for clave, pago_a, D, nuevo in [('sin_pago', None, 15000, False), ('a_5000', (5000, 5000), 25000, False), ('a_12000', (12000, 6000), 27000, True)]:
        ctx, pg, errs = await abrir(b, W=390, H=844, est_=est_cubierto(pago_a), tema='light', lang='es', reloj=RELOJ)
        try:
            modo = await pg.evaluate("()=>{try{return d1State(S.debts,S.budget).mode}catch(e){return 'ERR '+e.message}}")
            filas = await pg.evaluate(FILAS_JS)
            tm = await tu_mes(pg); hh = await hoy(pg)
            Rr[f'errores_{clave}'] = errs
        finally:
            await ctx.close()
        pre = '' if nuevo else 'control_'
        info = {'modo': modo, 'filas': filas, 'tu_mes': tm, 'hoy': hh}
        if clave == 'sin_pago':
            ok(Rr, 'control_sin_pago_cubierto_y_A_en_cov', modo == 'covered' and filas.get('cov') == ['a'], info)
        else:
            ok(Rr, f'control_{clave}_A_tiene_su_fila', 'a' not in (filas.get('cov') or []) and any(f['id'] == 'a' for f in filas.get('filas', [])), info)
        ok(Rr, f'{pre}{clave}_lo_que_te_queda', tm['queda'] == queda(D), {'esperado': queda(D), 'visto': tm['total']})
        ok(Rr, f'{pre}{clave}_hoy', hh['queda'] == queda(D), {'esperado': queda(D), 'visto': hh['hasta']})
        suma = sum(num(x.split(' ')[-1]) or 0 for x in tm['deudas'])
        ok(Rr, f'{pre}{clave}_tus_deudas_suman_{D}', suma == D, {'visto': tm['deudas']})
        if clave == 'a_5000':
            ok(Rr, 'control_a_5000_dos_filas', tm['deudas'] == ['Pagado ✓ −₡20,000', 'Por pagar −₡5,000'], {'visto': tm['deudas']})
    return Rr


# ================================================================ azar
def estado_azar(r, i, hoy_dia):
    ym = '2026-11'
    nombres = ['Tarjeta A', 'Préstamo B', 'Visa C', 'Tele D', 'Tienda E']
    n_ = r.choice([1, 2, 2, 3, 4])
    debts, pagos = [], []
    for j in range(n_):
        ty = r.choice(['card', 'card', 'loan', 'cuotas'])
        if ty == 'cuotas':
            cuota = r.choice([5000, 10000, 15000, 33333.33])
            bal = round(cuota * r.randint(1, 10), 2)
            d = deuda(f'd{j}', nombres[j], ty, bal, cuota, r.randint(1, 31), left=r.randint(1, 10))
        else:
            bal = r.choice([r.randint(3000, 60000), r.randint(60000, 2000000), round(r.uniform(5000, 400000), 2)])
            mn = max(1000, R(bal * r.choice([0.03, 0.05, 0.1])))
            d = deuda(f'd{j}', nombres[j], ty, bal, mn, r.randint(1, 31), apr=r.choice([0, 18, 24, 36.48]))
        debts.append(d)
    mins = sum(d['min'] for d in debts)
    budget = max(1000, R(mins * r.choice([0.8, 1, 1, 1.3, 2])))
    k = 0
    for d in debts:
        if r.random() < 0.3:   # un pago del mes pasado (no cuenta en el mes)
            k += 1; pagos.append(pago(f'p{i}_{k}', d['id'], '2026-10-' + str(r.randint(10, 28)).zfill(2), d['min'], 0))
        for _ in range(r.choice([0, 1, 1, 1, 2])):
            frac = r.choice([0.3, 0.6, 1, 1, 1.5, 2.5, 4])
            tot = max(500, R(d['min'] * frac)) + (r.randint(1, 99) / 100 if r.random() < 0.25 else 0)
            it = 0 if d['type'] == 'cuotas' else min(R(tot * 0.4), R(d['balance'] * d['apr'] / 1200))
            k += 1
            p = pago(f'p{i}_{k}', d['id'], ym + '-' + str(r.randint(1, hoy_dia)).zfill(2), tot, it)
            if frac < 1 and r.random() < 0.4:
                p['all'] = 1
            if r.random() < 0.1:
                p['extra'] = True
            pagos.append(p)
            if not p.get('extra'):
                d['balance'] = max(0, round(d['balance'] - max(0, tot - it), 2))
        if r.random() < 0.12 and any(q['debt'] == d['id'] and q['date'].startswith(ym) and not q.get('extra') for q in pagos):
            d['balance'] = 0   # terminada este mes
    if not any(d['balance'] >= 1 for d in debts):
        debts[0]['balance'] = 25000
    if r.random() < 0.15:
        g = pago(f'g{i}', 'zz', ym + '-' + str(r.randint(1, hoy_dia)).zfill(2), r.choice([20000, 95000])); g['name'] = 'Visa vieja'; pagos.append(g)
    if r.random() < 0.12:
        pp = pago(f'w{i}', 'onb1', ym + '-' + str(r.randint(1, hoy_dia)).zfill(2), r.choice([budget // 2, budget * 2])); pp['pre'] = 1
        pp['name'] = 'Todas mis deudas'; pagos.append(pp)
    pagos.sort(key=lambda p: p['date'])
    e = estado(debts, pagos, salary=SAL, essentials=ESS, budget=budget, method=r.choice(['snowball', 'avalanche']), payday=r.choice([1, 15, 24, 30]),
               fund={'balance': 0, 'monthly': 0}, yearly=[], name='Ana')
    if r.random() < 0.35:
        e['pro'] = pro_quincena(r.choice([300000, 500000, 700000]))
    return e


def toca_6bh3(e, Fa, Fv):
    """¿Algún número de este estado lo cambia 6bh.3 (v7.109, K064)? Sí si una fila tiene otra parte que en la v7.92 (el piso c hacia arriba, o lo
    que falta para terminarla), o si una fila pendiente pide más que su parte menos lo pagado al colón («Faltan» hacia arriba)."""
    pv = {f['id']: f['plan'] for f in Fv.get('filas', [])}
    for f in Fa.get('filas', []):
        if f['id'] in pv and pv[f['id']] != f['plan']:
            return True
        if not f['paid'] and not f['gone'] and f['amount'] > max(0, f['plan'] - paidR(e, f['id'], Fa['hoy'])):
            return True
    return False


def paidR(e, did, hoy_iso):
    ym = hoy_iso[:7]
    return R(sum(p['total'] for p in e['payments'] if p['debt'] == did and not p.get('extra') and p['date'][:7] == ym and p['date'] <= hoy_iso))


def modelo(e, F):
    """D, dA y lo que falta, de 6ak.1, con las filas de «Pagos de este mes» y lo pagado que la prueba calcula desde sus pagos."""
    vivas = {d['id'] for d in e['debts']}
    suma, rest, sobre, sobre_1_15, w = 0.0, 0, False, False, 0.0
    for f in F['filas']:
        if f['id'] in vivas and not f['gone']:
            pr = paidR(e, f['id'], F['hoy'])
            m = max(f['plan'], pr)
            if not f['paid']:   # 6bh.3 (v7.109, K064): una fila pendiente cuenta lo pagado al colón más lo que falta («esa fila cuenta así en T»); puede pasar su parte
                m = pr + f['amount']
            if pr > f['plan'] + 0.5 and not f['all']:
                sobre = True
                if (f['dia'] or 99) <= 15:
                    sobre_1_15 = True
            w_f = f['paidTotal'] if f['all'] else m
        else:
            m = f['plan']; w_f = f['paidTotal']
        suma += m
        rest += f['rest'] if f['all'] else 0
        if (f['dia'] or 99) <= 15:
            w += w_f
    D = R(suma) - rest
    falta = sum(R(f['amount']) for f in F['filas'] if not f['paid'])
    return {'D': D, 'dA': min(D, R(w)), 'falta': falta, 'sobre': sobre, 'sobre_1_15': sobre_1_15}


ESTADO_JS = "(a)=>{S=JSON.parse(a[0]);tab=a[1];render(true);}"


async def leer_estado(pg, st):
    await pg.evaluate(ESTADO_JS, [st, 'savings']); await esperar(pg, 60)
    tm = await pg.evaluate(TU_MES_JS)
    caj = await pg.evaluate(CAJITAS_JS)
    F = await pg.evaluate(FILAS_JS)
    await pg.evaluate(ESTADO_JS, [st, 'today']); await esperar(pg, 60)
    hh = await pg.evaluate(HOY_JS)
    f = deudas_de(tm)
    # 6ak.3 (otra prueba, ak.py) pone el mes en «Toca pagar el {día}»: aquí se quita para comparar con la v7.92 solo lo de 6ak.1
    foco = re.sub(r'((?:Toca pagar el|Due on) [^.]*?)(?: de [a-záéíóúñ]+)?\.', lambda m_: re.sub(r' de [a-záéíóúñ]+$', '', m_.group(1)) + '.', hh['foco'] or '')
    return {'deudas': [(r['chica'] + ' ' + r['monto']).strip() for r in f], 'deudas_ok': [r['ok'] for r in f], 'total': tm['total'],
            'queda': con_signo(tm['total']), 'por_pagar_etq': tm['etq']['por_pagar'], 'cajitas': caj, 'hoy': hh['hasta'], 'hoy_queda': con_signo(hh['hasta']),
            'foco': foco, 'F': F}


async def caso_azar(b):
    Rr = {}
    ref = v792()
    r = random.Random(793)
    cuenta = {'estados': 0, 'con_saldo': 0, 'con_pago_de_mas': 0, 'de_mas_del_1_al_15_con_pro': 0, 'sin_pago_de_mas': 0, 'recargados': 0, 'con_6bh3': 0, 'con_6bh3_en_ref6bh': 0, 'en_ref6bh': 0}
    malos = {'suma_filas_D': [], 'lo_que_te_queda': [], 'por_pagar_falta': [], 'por_pagar_exacto': 0, 'cajita_primera_dA': [],
             'hoy_igual': [], 'igual_v792_sin_de_mas': [], 'cajitas_suman': [], 'D_sin_de_mas': [], 'recargado_distinto': [], 'distinto_ref6bh': []}
    ejemplos = []
    errores = []
    for dia in (3, 10, 20, 30):
        reloj = f'2026-11-{dia:02d}T10:00:00-06:00'
        estados = [estado_azar(r, dia * 1000 + i, dia) for i in range(60)]
        ctx, pg, errs = await abrir(b, W=390, H=844, est_=estados[0], tema='light', lang='es', reloj=reloj)
        bctx = bpg = None
        if ref:
            bctx, bpg, berrs = await abrir(b, W=390, H=844, est_=estados[0], tema='light', lang='es', reloj=reloj, carpeta=ref)
        for i, e in enumerate(estados):
            st = json.dumps(e, ensure_ascii=False)
            a = await leer_estado(pg, st)
            cuenta['estados'] += 1
            if not any(d['balance'] >= 1 for d in e['debts']) or 'err' in a['F']:
                continue
            cuenta['con_saldo'] += 1
            M = modelo(e, a['F'])
            tag = {'dia': dia, 'i': i}
            if M['sobre']:
                cuenta['con_pago_de_mas'] += 1
            else:
                cuenta['sin_pago_de_mas'] += 1
            vistas = sum(abs(dinero(x.split(' ')[-1]) or 0) for x in a['deudas'])
            if vistas != M['D']:
                malos['suma_filas_D'].append(tag)
                if len(ejemplos) < 6:
                    ejemplos.append({**tag, 'modelo': M, 'visto': a['deudas'], 'filas': a['F']['filas'], 'pagos': e['payments']})
            if a['queda'] is None or a['queda'] != SAL - ESS - M['D']:
                malos['lo_que_te_queda'].append(tag)
            # «Por pagar»: el monto de la fila «Por pagar» (0 si no hay) contra lo que falta en «Pagos de este mes»
            pp = [x for x in a['deudas'] if x.startswith(a['por_pagar_etq'])]
            por_pagar = abs(dinero(pp[-1].split(' ')[-1]) or 0) if pp else 0
            if por_pagar != M['falta']:
                malos['por_pagar_falta'].append(tag)
                if len(ejemplos) < 10:
                    ejemplos.append({**tag, 'por_pagar': por_pagar, 'falta': M['falta'], 'visto': a['deudas'], 'filas': a['F']['filas']})
            elif por_pagar != M['falta']:
                malos['por_pagar_exacto'] += 1
            if e.get('pro'):
                a1 = min(R(e['pro']['q']['a']), SAL)
                if M['sobre_1_15']:
                    cuenta['de_mas_del_1_al_15_con_pro'] += 1
                q1 = dinero(a['cajitas'][0])
                if q1 is None or q1 != a1 - ESS // 2 - M['dA']:
                    malos['cajita_primera_dA'].append(tag)
                    if len(ejemplos) < 12:
                        ejemplos.append({**tag, 'cajitas': a['cajitas'], 'esperado_q1': a1 - ESS // 2 - M['dA'], 'modelo': M, 'filas': a['F']['filas']})
                q = [dinero(x) for x in a['cajitas']]
                if None in q or sum(q) != a['queda']:
                    malos['cajitas_suman'].append(tag)
            if a['hoy_queda'] != a['queda']:
                malos['hoy_igual'].append(tag)
            # 6bh.3 / 6ak.1 / 6bg.4: exacto contra ref6bh.py (referencia aparte, escrita desde el spec sin leer la app) en los estados que modela
            R6 = ref6bh.reparto(e, a['F']['hoy'])
            if R6['modelo']:
                cuenta['en_ref6bh'] += 1
                t6 = ref6bh.tu_mes(e, a['F']['hoy'], R6)
                filas6 = [v_ for _, v_ in (t6['deudas'] or [])]
                filas_app = [abs(dinero(x.split(' ')[-1]) or 0) for x in a['deudas']]
                if vistas != R6['T'] or a['queda'] != t6['queda'] or por_pagar != R6['por_pagar'] or filas_app != filas6:
                    malos['distinto_ref6bh'].append({**tag, 'T': [vistas, R6['T']], 'queda': [a['queda'], t6['queda']], 'por_pagar': [por_pagar, R6['por_pagar']],
                                                     'filas': [filas_app, filas6]})
            if not M['sobre']:
                if vistas != M['D']:
                    malos['D_sin_de_mas'].append(tag)
                if bpg is not None:
                    v = await leer_estado(bpg, st)
                    # 6bh.3 (v7.109, K064; aprobado por Wilmer el 6 nov): con céntimos, una parte o un «Faltan» puede cambiar ₡1 contra la v7.92 sin
                    # pago de más. Esos estados no se comparan con la v7.92: los mide exacto la comparación con ref6bh.py (arriba).
                    if toca_6bh3(e, a['F'], v['F']):
                        cuenta['con_6bh3'] += 1
                        cuenta['con_6bh3_en_ref6bh'] += 1 if R6['modelo'] else 0
                    keys = ('deudas', 'deudas_ok', 'total', 'cajitas', 'hoy', 'foco')
                    cf = lambda k_, x: (x[len('tu próximo pago'):] if x[:len('tu próximo pago')].casefold() == 'tu próximo pago' else x) if k_ == 'foco' and isinstance(x, str) else x   # v7.94 · spec 6al.1: solo el rótulo «Tu próximo pago» cambia de mayúsculas (revisor, hallazgo 6: el resto se compara tal cual)
                    # v7.116 · spec 6bw.4 (opción 13, aprobado por Wil): el rótulo de la fila de deudas pagadas pasa de «Pagadas este mes ✓» a «Pagadas ✓».
                    # Solo se pone al día la copia de la v7.92 (y solo ese rótulo, al principio de la fila); lo que dice la app se compara tal cual.
                    al_dia = lambda k_, x: [('Pagadas ✓' + y[len('Pagadas este mes ✓'):]) if isinstance(y, str) and y.startswith('Pagadas este mes ✓') else y for y in x] if k_ == 'deudas' and isinstance(x, list) else x
                    if not toca_6bh3(e, a['F'], v['F']) and (any(cf(k_, a[k_]) != cf(k_, al_dia(k_, v[k_])) for k_ in keys) or a['F']['filas'] != v['F']['filas']):
                        malos['igual_v792_sin_de_mas'].append(tag)
                        if len(ejemplos) < 14:
                            ejemplos.append({**tag, 'app': {k_: a[k_] for k_ in keys}, 'v792': {k_: v[k_] for k_ in keys}})
            # uno de cada 10: con una carga nueva de la página da lo mismo
            if i % 10 == 3:
                cuenta['recargados'] += 1
                c2, p2, e2 = await abrir(b, W=390, H=844, est_=e, tema='light', lang='es', reloj=reloj)
                try:
                    tm2 = await tu_mes(p2); h2 = await hoy(p2)
                finally:
                    await c2.close()
                errores += e2
                if tm2['deudas'] != a['deudas'] or tm2['queda'] != a['queda'] or h2['queda'] != a['queda']:
                    malos['recargado_distinto'].append({**tag, 'recargado': [tm2['deudas'], tm2['total'], h2['hasta']], 'en_pagina': [a['deudas'], a['total']]})
        errores += errs
        await ctx.close()
        if bctx:
            errores += berrs
            await bctx.close()
    Rr['cuenta'] = cuenta
    Rr['fallan'] = {k: (v if isinstance(v, int) else {'n': len(v), 'primeros': v[:6]}) for k, v in malos.items()}
    Rr['ejemplos'] = ejemplos
    Rr['errores'] = errores
    ok(Rr, 'control_hay_copia_v792', ref is not None)
    ok(Rr, 'control_hay_estados_con_pago_de_mas', cuenta['con_pago_de_mas'] >= 40, cuenta)
    ok(Rr, 'control_hay_de_mas_del_1_al_15_con_pro', cuenta['de_mas_del_1_al_15_con_pro'] >= 5, cuenta)
    ok(Rr, 'control_hay_estados_sin_pago_de_mas', cuenta['sin_pago_de_mas'] >= 40, cuenta)
    ok(Rr, 'filas_tus_deudas_suman_D', not malos['suma_filas_D'])
    ok(Rr, 'lo_que_te_queda_600000_menos_D', not malos['lo_que_te_queda'])
    ok(Rr, 'por_pagar_es_lo_que_falta', not malos['por_pagar_falta'])
    ok(Rr, 'quincena_primera_con_dA', not malos['cajita_primera_dA'])
    ok(Rr, 'control_hoy_igual_a_tu_mes', not malos['hoy_igual'])
    ok(Rr, 'control_cajitas_suman_lo_que_te_queda', not malos['cajitas_suman'])
    ok(Rr, 'control_sin_pago_de_mas_D_igual', not malos['D_sin_de_mas'])
    ok(Rr, 'control_sin_pago_de_mas_igual_v792', ref is not None and not malos['igual_v792_sin_de_mas'])
    ok(Rr, 'control_recargando_da_lo_mismo', not malos['recargado_distinto'])
    ok(Rr, 'hay_estados_con_6bh3', cuenta['con_6bh3_en_ref6bh'] >= 4, cuenta)
    ok(Rr, 'control_hay_estados_en_ref6bh', cuenta['en_ref6bh'] >= 100, cuenta)
    ok(Rr, 'igual_ref6bh', not malos['distinto_ref6bh'])
    return Rr


CASOS = [('ej25', caso_ej25), ('ej40', caso_ej40), ('todo', caso_todo), ('quincena', caso_quincena), ('cubierto', caso_cubierto), ('azar', caso_azar)]


async def main():
    fallan, resumen = [], {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for nombre, fn in CASOS:
            if SOLO and nombre not in SOLO:
                continue
            t0 = asyncio.get_event_loop().time()
            try:
                Rr = await fn(b)
            except Exception as ex:
                Rr = {'excepcion': (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:400],
                      'traza': [l.strip() for l in traceback.format_exc().splitlines() if 'pagodemas' in l][-4:]}
            malos = resultado(Rr)
            ctl = [k for k in malos if es_control(k)]
            arr = [k for k in malos if not es_control(k)]
            sal = {k: v for k, v in Rr.items() if not (k.startswith('ok_') and v)}
            sal['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos[:30]) + (f' (y {len(malos) - 30} más)' if len(malos) > 30 else '')
            sal['_controles'] = 'pasan' if not ctl else 'FALLAN: ' + ', '.join(ctl)
            sal['_comprobaciones'] = sum(1 for k in Rr if k.startswith('ok_'))
            sal['_segundos'] = round(asyncio.get_event_loop().time() - t0, 1)
            print(json.dumps({'caso': nombre, 'app': FUENTE, 'letra': LETRA, **sal}, ensure_ascii=False, default=str)); sys.stdout.flush()
            resumen[nombre] = {'arreglo': 'pasa' if not arr else 'falla', 'controles': 'pasan' if not ctl else 'fallan',
                               'errores_consola': 'errores de consola' in malos, 'excepcion': 'excepcion' in Rr}
            if malos:
                fallan.append(nombre)
        await b.close()
    print(json.dumps({'resumen': 'v793/pagodemas', 'app': FUENTE, 'letra': LETRA, 'casos': resumen, 'fallan': fallan}, ensure_ascii=False)); sys.stdout.flush()
    assert not fallan, 'v793/pagodemas falla: ' + ', '.join(fallan)


if __name__ == '__main__':
    asyncio.run(main())
