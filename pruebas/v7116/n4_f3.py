"""n4_f3.py · N4 (spec 6by, v7.116): completar el pago de una deuda N2 ya no adelanta «Terminás» (F3). Casos de 6by.4, con assert.

Regla 12: lo escribió un agente que no escribió el spec ni el código. Lo esperado sale de 6by (las cifras de 6by.1, 6by.2 y 6by.4) y de un modelo
aparte del mes 1 escrito aquí desde 6by.2 (`fin_mes1`), no de la app. De la app se usa solo lo que ya existía en la v7.115 para LLEGAR (el estado en
localStorage; «Ya pagué» con shPay() y sus campos #pInt/#pIns y su botón; «¿Era todo?» con sus botones pay-all; «Me cayó plata extra» con shExtra(),
#xDebt, #xAmt) y para LEER (planEndQ(...): «Terminás» `.m`, el final del mes 1 `.F.bal`, su interés `.F.int`, los intereses del plan `.R.interest`;
monthPayments() para el monto de la fila; S.payments para ver lo que anotó la hoja).

Reloj fijo: 14 oct 2026, 10:00 en Costa Rica (el 3 nov para F4); 390 px. La app: APPDIR=carpeta o el primer argumento (sin nada, ../../app).
La v7.115 congelada (control 10 y el barrido): app/ del commit a6787f8f con git archive, o V115=carpeta.

FALLAN con la v7.115 (6by.4 puntos 1 a 5): caso14, t2_entero, nopf_poliza, sie_todo, barrido.
CONTROLES (pasan con la v7.115; 6by.4 puntos 6 a 10): c6_interes_bajo, c7_poliza_cero, c8_cero_interes0, c8_cero_n2_extra (c5p_ne de la Revisión),
c9a_centimos, c9b_centimos_n2, c10_nada_anotado. El punto 11 (mathcheck.py, v725test.py, rev761/ronda2/ronda2test.py) se corre aparte.
El barrido corre pruebas/rev761/ronda3/extras_azar.py (SEMILLA=1, N=60) con la app y con la v7.115 (unos 10 minutos); SOLO= sin «barrido» lo salta.
Desde K257 (spec 6v8.121 puntos 3 y 10) el barrido perdona solo los céntimos de redondeo que K257 ya no suma: menos de ₡0.50 (tope ₡0.495) por número
en el interés y el saldo del fin del mes 1 (₡1 en el interés total), todo lo demás igual, y solo si la app con window.__k257 = false da en ese caso lo
mismo que la v7.115 (otra corrida de extras_azar.py, ~5 min más); hoy es el caso 36 (₡0.40). ok_tope_0495 falla si se perdona ₡0.50.
Cada caso imprime un JSON; ok_* tienen que ser verdaderos; info_* solo se leen. Solo Chromium; no comprobado en iPhone.
"""
import asyncio, atexit, functools, json, os, shutil, subprocess, sys, tempfile, threading, traceback
from decimal import Decimal as D, ROUND_HALF_UP
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..'))
_arg = sys.argv[1] if len(sys.argv) > 1 and os.path.exists(sys.argv[1]) else None
APPDIR = os.path.abspath(os.environ.get('APPDIR') or _arg or os.path.join(RAIZ, 'app'))
if APPDIR.endswith('.html'):
    APPDIR = os.path.dirname(APPDIR)
_CH = '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
CHROME = os.environ.get('CHROME') or (_CH if os.path.exists(_CH) else None)
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
KEY = 'homecoming.v7.proto'
V115_REV = 'a6787f8f'
OCT, NOV = '2026-10-14', '2026-11-03'


class _H(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


_SRV = {}


def base_de(carpeta):
    carpeta = os.path.abspath(carpeta)
    if carpeta not in _SRV:
        srv = ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(_H, directory=carpeta))
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        _SRV[carpeta] = f'http://127.0.0.1:{srv.server_address[1]}'
    return _SRV[carpeta]


_V115 = {}


def v115():
    if 'p' not in _V115:
        p = os.environ.get('V115')
        if p:
            _V115['p'] = os.path.abspath(p)
        else:
            tmp = tempfile.mkdtemp(prefix='n4-v115-')
            atexit.register(shutil.rmtree, tmp, True)
            a = subprocess.run(['git', '-C', RAIZ, 'archive', V115_REV, 'app/'], capture_output=True, check=True).stdout
            subprocess.run(['tar', '-x', '-C', tmp], input=a, check=True)
            _V115['p'] = os.path.join(tmp, 'app')
    return _V115['p']


# ---------------------------------------------------------------- estado escrito a mano (forma de lista6l/_comun.py)
def deuda(i, nombre, tipo, bal, apr, mn, ins=0):
    return dict(id=i, onb=False, name=nombre, type=tipo, balance=bal, apr=apr, min=mn, due=15, ins=ins)


def estado(debts, pays, bud, met):
    return {'lang': 'es', 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 900000, 'hours': 173,
            'essentials': 400000, 'payday': 30, 'budget': bud, 'method': met, 'planDone': True, 'debts': debts, 'fund': {'balance': 0, 'monthly': 0},
            'yearly': [], 'aguinaldo': 0, 'payments': pays, 'toured': True, 'tips': {'today': True, 'debts': True, 'money': True, 'progress': True}}


# ---------------------------------------------------------------- el modelo del mes 1 (6by.2, escrito desde el texto)
def cents(x):
    return D(str(x)).quantize(D('0.01'), rounding=ROUND_HALF_UP)


def fin_mes1(d, pagos, ym='2026-10'):
    """El final del mes 1 de una deuda con su fila de «Cuánto va» PAGADA (6by.2). Devuelve (saldo, interés del mes de esa deuda, se_activa).
    Saldo de hoy b0; pagos normales del mes (no extra); capital de un pago = total − interés − póliza, sin bajar de 0 (F1). «N2 este mes»: la suma
    de capital de los pagos normales ≤ ₡0.005. pi = interés del mes de su base (saldo al empezar el mes: saldo de hoy + todo el capital anotado este
    mes, normal y extra) en céntimos, menos el anotado, sin bajar de 0; pf = póliza − la anotada, sin bajar de 0. Se activa si además b0 > ₡0.005 y
    pi + pf ≥ ₡1; entonces termina en b0 + pi + pf (y su interés del mes es el anotado + pi). Si no, en b0 (como la v7.115)."""
    mes = [p for p in pagos if p['debt'] == d['id'] and str(p.get('date', '')).startswith(ym)]
    reg = [p for p in mes if not p.get('extra')]
    cap = lambda p: max(D(0), D(str(p['total'])) - D(str(p.get('interest', 0) or 0)) - D(str(p.get('ins', 0) or 0)))
    b0 = D(str(d['balance']))
    base = b0 + sum((cap(p) for p in mes), D(0))
    rec = cents(sum((D(str(p.get('interest', 0) or 0)) for p in reg), D(0)))
    pi = max(D(0), cents(base * D(str(d['apr'])) / 1200) - rec)
    pf = max(D(0), D(str(d.get('ins', 0))) - sum((D(str(p.get('ins', 0) or 0)) for p in reg), D(0)))
    n2 = sum((cap(p) for p in reg), D(0)) <= D('0.005')
    act = n2 and b0 > D('0.005') and pi + pf >= 1
    return (float(cents(b0 + pi + pf)) if act else float(b0)), float(rec + (pi if act else 0)), act


# ---------------------------------------------------------------- la app
NUMS = """()=>{const P=plan(),e=planEndQ(S.debts,S.budget,S.method,P,monthPayments());
 return {m:e.m,sh:e.sh,q:!!e.q,int:e.R&&e.R.interest!=null?Math.round(e.R.interest*100)/100:null,
   F:e.F?{bal:e.F.bal,int:e.F.int,ii:e.F.ii}:null,ids:S.debts.map(d=>d.id),saldo:S.debts.map(d=>d.balance)}}"""


async def abrir(b, carpeta, st, cuando):
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica', locale='es-CR',
                              reduced_motion='reduce')
    pg = await ctx.new_page()
    pg.errs = []
    pg.on('pageerror', lambda e: pg.errs.append('pageerror: ' + str(e)[:200]))
    pg.on('console', lambda m: pg.errs.append('console: ' + m.text[:200] + ' ' + (m.location or {}).get('url', ''))
          if m.type == 'error' and not (m.location or {}).get('url', '').endswith('/favicon.ico') else None)
    base = base_de(carpeta)
    await pg.clock.install(time=cuando + 'T10:00:00-06:00')
    await pg.goto(base + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(st)])
    await pg.goto(base + '/index.html')
    await pg.wait_for_function("()=>typeof planEndQ==='function'&&typeof S==='object'&&document.getElementById('view').children.length>0")
    await pg.wait_for_timeout(300)
    return ctx, pg


async def fila(pg, did):
    return await pg.evaluate("i=>{const x=monthPayments().find(r=>r.d.id===i);return x?{amount:x.amount,paid:!!x.paid,paidTotal:x.paidTotal}:null}", did)


async def pagar(pg, did, monto, interes=None, poliza=None, era_todo=None):
    """«Ya pagué» con la hoja de la app: el monto, y el interés o la póliza solo si el caso dice que se escriben; si la app pregunta «¿Era todo?»,
    contesta con era_todo (True: «Sí, era todo»; False: «No»; None: el caso no espera la pregunta y la cierra sin contestar). Devuelve lo que hizo."""
    await pg.evaluate("([i,a])=>{closeSheet(true);shPay(i,a)}", [did, monto])
    await pg.wait_for_timeout(150)
    hoja = await pg.evaluate("()=>({abierta:!!document.querySelector('#sheet.open'),amt:(document.getElementById('pAmt')||{}).value,"
                             "int:(document.getElementById('pInt')||{}).value,ins:(document.getElementById('pIns')||{}).value})")
    for k, v in (('pIns', poliza), ('pInt', interes)):
        if v is not None:
            await pg.evaluate("([k,v])=>{const e=document.getElementById(k);e.value=String(v);e.dispatchEvent(new Event('input',{bubbles:true}))}", [k, v])
    n0 = await pg.evaluate("()=>S.payments.length")
    await pg.evaluate("()=>document.querySelector('#sheet.open [data-action=pay-confirm]').click()")
    await pg.wait_for_timeout(850)
    preg = await pg.evaluate("()=>{const b=[...document.querySelectorAll('#sheet.open [data-action=pay-all]')];return b.map(x=>[x.dataset.v,x.innerText.trim()])}")
    if preg and era_todo is not None:
        await pg.evaluate("v=>document.querySelector(`#sheet.open [data-action=pay-all][data-v='${v}']`).click()", '1' if era_todo else '0')
        await pg.wait_for_timeout(200)
    await pg.evaluate("()=>closeSheet(true)")
    await pg.wait_for_timeout(100)
    nuevo = await pg.evaluate("n=>S.payments.slice(n).map(p=>({debt:p.debt,total:p.total,interest:p.interest,ins:p.ins,extra:!!p.extra,all:!!p.all}))", n0)
    return dict(hoja=hoja, pregunta=preg, anotado=nuevo)


async def extra(pg, did, monto):
    await pg.evaluate("()=>{closeSheet(true);shExtra()}")
    await pg.wait_for_timeout(150)
    await pg.select_option('#xDebt', did)
    await pg.fill('#xAmt', str(int(monto)))
    await pg.wait_for_timeout(80)
    n0 = await pg.evaluate("()=>S.payments.length")
    await pg.evaluate("()=>{const b=document.querySelector('#sheet.open #xFromSeg [data-v=otro]');if(b)b.click();}")  # 6v8.78 (P210): «¿De dónde salió esta plata?» → «De otro lado», el pago extra de siempre (K175, 29 nov)
    await pg.evaluate("()=>document.querySelector('#sheet.open [data-action=extra-confirm]').click()")
    await pg.wait_for_timeout(200)
    await pg.evaluate("()=>closeSheet(true)")
    return await pg.evaluate("n=>S.payments.slice(n).map(p=>({debt:p.debt,total:p.total,interest:p.interest,ins:p.ins,extra:!!p.extra}))", n0)


async def guardado(pg):
    return json.loads(await pg.evaluate("k=>localStorage.getItem(k)", KEY))


async def el_3_nov(b, carpeta, pg):
    ctx, p2 = await abrir(b, carpeta, await guardado(pg), NOV)
    n = await p2.evaluate(NUMS)
    errs = list(p2.errs)
    await ctx.close()
    return n, errs


def ix(n, did):
    return n['ids'].index(did)


def igual(a, b, tol=0.005):
    return a is not None and b is not None and abs(float(a) - float(b)) <= tol


def anot(r, campos):
    """Lo que anotó la hoja, sin el id: [(total, interés, póliza)] para comparar con lo que dice el spec."""
    return [tuple(round(float(p[c] or 0), 2) for c in campos) for p in r['anotado']]


def con_modelo(R, n, st, did, tag):
    d = next(x for x in st['debts'] if x['id'] == did)
    bal, ii, act = fin_mes1(d, st['payments'])
    R['info_modelo_' + tag] = {'fin_mes1': bal, 'interes_mes': ii, 'se_activa': act}
    i = ix(n, did)
    R['ok_' + tag + '_fin_mes1_igual_al_modelo'] = bool(n['F']) and igual(n['F']['bal'][i], bal)
    R['ok_' + tag + '_interes_de_la_deuda_igual_al_modelo'] = bool(n['F']) and igual(n['F']['ii'][i], ii)


# ---------------------------------------------------------------- 1 a 5: fallan con la v7.115
async def caso14(b, A):
    """6by.1 y 6by.4 punto 1: Tarjeta Roja N2 (préstamo ₡607,000 al 36 %, cuota ₡18,000, póliza ₡1,500), pago a medias ₡9,000 y después lo que falta."""
    ds = [deuda('d0', 'Tarjeta Roja', 'loan', 607000, 36, 18000, 1500), deuda('d1', 'Banco Azul', 'card', 76000, 24, 5000)]
    gone = [dict(id='g0', debt='q0', name='Quitada', date='2026-10-04', total=200000, interest=0, ins=0, extra=False)]
    ctx, pg = await abrir(b, A, estado(ds, gone, 23000, 'snowball'), OCT)
    R = {}
    await pagar(pg, 'd1', 5000)
    await extra(pg, 'd1', 5000)
    f0 = await fila(pg, 'd0')
    R['info_fila_visa_antes'] = f0
    r1 = await pagar(pg, 'd0', 9000)
    R['ok_pre_medias_9000_interes_7500_poliza_1500'] = anot(r1, ('total', 'interest', 'ins')) == [(9000, 7500, 1500)]
    a = await pg.evaluate(NUMS)
    f = await fila(pg, 'd0')
    R['info_antes'] = a
    R['ok_pre_falta_9000_de_la_fila'] = bool(f) and not f['paid'] and igual(f['amount'] - (f['paidTotal'] or 0), 9000, .5)
    R['ok_pre_antes_95_meses'] = a['m'] == 95
    R['ok_pre_antes_fin_mes1_608710'] = bool(a['F']) and igual(a['F']['bal'][0], 608710)
    r2 = await pagar(pg, 'd0', 9000)
    R['ok_pre_completa_9000_todo_interes'] = anot(r2, ('total', 'interest', 'ins')) == [(9000, 9000, 0)]
    R['ok_pre_fila_pagada'] = ((await fila(pg, 'd0')) or {}).get('paid') is True
    n = await pg.evaluate(NUMS)
    st = await guardado(pg)
    R['info_despues'] = n
    R['ok_saldo_no_sube_607000'] = igual(n['saldo'][0], 607000)
    R['ok_terminas_sigue_en_95'] = n['m'] == 95                  # v7.115: 94 (ago. 2034 → jul. 2034)
    R['ok_fin_mes1_608710'] = bool(n['F']) and igual(n['F']['bal'][0], 608710)
    R['ok_intereses_del_plan_1349370_65'] = igual(n['int'], 1349370.65)   # c_noint/m_noint: 1,347,660.65
    R['ok_F_int_19730'] = bool(n['F']) and igual(n['F']['int'], 19730)    # c_noint/m_noint: 18,020
    con_modelo(R, n, st, 'd0', 'visa')
    nv, e2 = await el_3_nov(b, A, pg)
    R['info_3_nov'] = nv
    R['ok_3_nov_jul_2034_excepcion_N2_de_F4'] = nv['m'] == 93   # 3 nov + 93 − 1 meses = jul. 2034
    R['errores'] = pg.errs + e2
    await ctx.close()
    return R


async def t2_entero(b, A):
    """6by.4 punto 2 (prueba 2 de la Revisión): la fila entera de Tarjeta Roja (₡18,000, todo interés)."""
    ds = [deuda('d0', 'Banco Azul', 'card', 50000, 24, 5000), deuda('n2', 'Tarjeta Roja', 'card', 616500, 36, 18000)]
    ctx, pg = await abrir(b, A, estado(ds, [], 30000, 'snowball'), OCT)
    R = {}
    await pagar(pg, 'd0', 12000)
    a = await pg.evaluate(NUMS)
    f = await fila(pg, 'n2')
    R['info_antes'] = a
    R['ok_pre_antes_38'] = a['m'] == 38
    R['ok_pre_fila_18000'] = bool(f) and not f['paid'] and igual(f['amount'], 18000, .5)
    r = await pagar(pg, 'n2', 18000)
    R['ok_pre_anota_18000_todo_interes'] = anot(r, ('total', 'interest', 'ins')) == [(18000, 18000, 0)]
    n = await pg.evaluate(NUMS)
    st = await guardado(pg)
    R['info_despues'] = n
    R['ok_terminas_sigue_en_38'] = n['m'] == 38                 # v7.115: 37
    R['ok_intereses_del_plan_444085_14'] = igual(n['int'], 444085.14)     # c_noint: 443,590.14
    con_modelo(R, n, st, 'n2', 'tarjeta')
    nv, e2 = await el_3_nov(b, A, pg)
    R['info_3_nov'] = nv
    R['ok_3_nov_36_excepcion_N2_de_F4'] = nv['m'] == 36
    R['errores'] = pg.errs + e2
    await ctx.close()
    return R


async def nopf_poliza(b, A):
    """6by.4 punto 3: préstamo N2 con la póliza escrita ₡0 y el interés ₡18,000 (capital ₡0)."""
    ds = [deuda('d0', 'Préstamo Rojo', 'loan', 607000, 36, 18000, 1500), deuda('d1', 'Banco Azul', 'card', 76000, 24, 5000)]
    ctx, pg = await abrir(b, A, estado(ds, [], 23000, 'snowball'), OCT)
    R = {}
    await pagar(pg, 'd1', 5000)
    f = await fila(pg, 'd0')
    R['ok_pre_fila_18000'] = bool(f) and not f['paid'] and igual(f['amount'], 18000, .5)
    r = await pagar(pg, 'd0', 18000, interes=18000, poliza=0)
    R['ok_pre_anota_18000_interes_18000_poliza_0'] = anot(r, ('total', 'interest', 'ins')) == [(18000, 18000, 0)]
    n = await pg.evaluate(NUMS)
    st = await guardado(pg)
    R['info_despues'] = n
    R['ok_terminas_98'] = n['m'] == 98                          # v7.115 y c_nopf: 97
    R['ok_fin_mes1_608710'] = bool(n['F']) and igual(n['F']['bal'][0], 608710)   # v7.115: 607,000; c_nopf: 607,210
    con_modelo(R, n, st, 'd0', 'prestamo')
    R['errores'] = pg.errs
    await ctx.close()
    return R


async def _sie(b, A, si):
    ds = [deuda('d0', 'Tarjeta Roja', 'card', 700000, 36, 18000), deuda('d1', 'Banco Azul', 'card', 900000, 12, 20000)]
    ctx, pg = await abrir(b, A, estado(ds, [], 50000, 'snowball'), OCT)
    R = {}
    await pagar(pg, 'd1', 20000)
    f = await fila(pg, 'd0')
    R['info_fila'] = f
    R['ok_pre_la_fila_pide_mas_de_18000'] = bool(f) and f['amount'] > 18000.5
    r = await pagar(pg, 'd0', 18000, era_todo=si)
    R['info_pregunta'] = r['pregunta']
    R['ok_pre_pregunta_era_todo'] = [v for v, _ in r['pregunta']] == ['1', '0'] and r['pregunta'][0][1].startswith('Sí')
    R['ok_pre_anota_18000_todo_interes'] = anot(r, ('total', 'interest', 'ins')) == [(18000, 18000, 0)]
    n = await pg.evaluate(NUMS)
    st = await guardado(pg)
    R['info_despues'] = n
    R['ok_terminas_49'] = n['m'] == 49
    return ctx, pg, R, n, st


async def sie_todo(b, A):
    """6by.2 y 6by.4 punto 4: «Sí, era todo» con ₡18,000 (menos que el interés ₡21,000): el mes 1 sube a ₡703,000; con «No», ₡691,000."""
    ctx, pg, R, n, st = await _sie(b, A, True)
    R['ok_pre_fila_pagada'] = ((await fila(pg, 'd0')) or {}).get('paid') is True
    R['ok_fin_mes1_703000'] = bool(n['F']) and igual(n['F']['bal'][0], 703000)     # v7.115: 700,000
    R['ok_F_int_30000'] = bool(n['F']) and igual(n['F']['int'], 30000)             # v7.115: 27,000
    R['ok_intereses_del_plan_832717_75'] = igual(n['int'], 832717.75)              # v7.115: 821,866.21
    con_modelo(R, n, st, 'd0', 'tarjeta')
    errs = list(pg.errs)
    await ctx.close()
    ctx, pg, R2, n2, _ = await _sie(b, A, False)
    for k, v in R2.items():
        R[k.replace('ok_', 'ok_no_', 1) if k.startswith('ok_') else k.replace('info_', 'info_no_', 1)] = v
    R['ok_no_fin_mes1_691000_como_la_v7115'] = bool(n2['F']) and igual(n2['F']['bal'][0], 691000)
    R['errores'] = errs + pg.errs
    await ctx.close()
    return R


# ---------------------------------------------------------------- 6 a 10: controles (iguales a la v7.115)
async def _typed(b, A, modo):
    if modo == 'i':
        ds = [deuda('d0', 'Tarjeta Roja', 'card', 300000, 36, 15000), deuda('d1', 'Banco Azul', 'card', 50000, 24, 5000)]
    else:
        ds = [deuda('d0', 'Préstamo Rojo', 'loan', 300000, 36, 15000, 1500), deuda('d1', 'Banco Azul', 'card', 50000, 24, 5000)]
    ctx, pg = await abrir(b, A, estado(ds, [], 20000, 'avalanche'), OCT)
    R = {}
    await pagar(pg, 'd1', 5000)
    f = await fila(pg, 'd0')
    R['ok_pre_fila_15000'] = bool(f) and not f['paid'] and igual(f['amount'], 15000, .5)
    r = await pagar(pg, 'd0', 15000, interes=5000 if modo == 'i' else None, poliza=0 if modo == 'p' else None)
    R['info_anotado'] = r['anotado']
    n = await pg.evaluate(NUMS)
    st = await guardado(pg)
    R['info_despues'] = n
    return ctx, pg, R, n, st, r


async def c6_interes_bajo(b, A):
    """6by.4 punto 6: interés escrito ₡5,000 (la hoja traía ₡9,000): el capital bajó ₡10,000, no es N2. Sin la condición daría ₡294,000."""
    ctx, pg, R, n, st, r = await _typed(b, A, 'i')
    R['ok_pre_anota_15000_interes_5000'] = anot(r, ('total', 'interest', 'ins')) == [(15000, 5000, 0)]
    R['ok_fin_mes1_290000'] = bool(n['F']) and igual(n['F']['bal'][0], 290000)
    R['ok_F_int_6000'] = bool(n['F']) and igual(n['F']['int'], 6000)
    R['ok_terminas_25'] = n['m'] == 25
    con_modelo(R, n, st, 'd0', 'tarjeta')
    R['errores'] = pg.errs
    await ctx.close()
    return R


async def c7_poliza_cero(b, A):
    """6by.4 punto 7: préstamo con póliza ₡1,500, la póliza escrita ₡0: no es N2. ₡294,000 y 28 meses; el 3 nov, 27. Sin la condición, ₡295,500 y 29."""
    ctx, pg, R, n, st, r = await _typed(b, A, 'p')
    R['ok_pre_anota_15000_interes_9000_poliza_0'] = anot(r, ('total', 'interest', 'ins')) == [(15000, 9000, 0)]
    R['ok_fin_mes1_294000'] = bool(n['F']) and igual(n['F']['bal'][0], 294000)
    R['ok_terminas_28'] = n['m'] == 28
    con_modelo(R, n, st, 'd0', 'prestamo')
    nv, e2 = await el_3_nov(b, A, pg)
    R['info_3_nov'] = nv
    R['ok_3_nov_27'] = nv['m'] == 27
    R['errores'] = pg.errs + e2
    await ctx.close()
    return R


async def c8_cero_interes0(b, A):
    """6by.4 punto 8: Banco Azul ₡50,123 pagada con ₡50,123 e interés ₡0: termina el mes en ₡0 (m_cero: ₡1,002.46)."""
    ds = [deuda('d0', 'Banco Azul', 'card', 50123, 24, 5000), deuda('d1', 'Tarjeta Roja', 'card', 300000, 36, 15000)]
    ctx, pg = await abrir(b, A, estado(ds, [], 20000, 'snowball'), OCT)
    R = {}
    r = await pagar(pg, 'd0', 50123, interes=0)
    R['ok_pre_anota_50123_interes_0'] = anot(r, ('total', 'interest', 'ins')) == [(50123, 0, 0)]
    n = await pg.evaluate(NUMS)
    st = await guardado(pg)
    R['info_despues'] = n
    R['ok_pre_saldo_0'] = igual(n['saldo'][0], 0)
    R['ok_fin_mes1_0'] = bool(n['F']) and igual(n['F']['bal'][0], 0)
    con_modelo(R, n, st, 'd0', 'banco')
    R['errores'] = pg.errs
    await ctx.close()
    return R


async def c8_cero_n2_extra(b, A):
    """6by.4 punto 8, la guarda de cero (c5p_ne de la Revisión): préstamo ₡50,000 con póliza ₡1,500; «Ya pagué» ₡1,000 con interés ₡1,000 y póliza ₡0
    (capital ₡0); después «Me cayó plata extra» ₡50,000 (saldo ₡0). Termina en ₡0 e intereses ₡105,558.66; sin la guarda, ₡1,500 y ₡107,871.78."""
    ds = [deuda('d0', 'Préstamo Azul', 'loan', 50000, 24, 5000, 1500), deuda('d1', 'Tarjeta Roja', 'card', 300000, 36, 15000)]
    ctx, pg = await abrir(b, A, estado(ds, [], 20000, 'snowball'), OCT)
    R = {}
    r = await pagar(pg, 'd0', 1000, interes=1000, poliza=0)
    R['ok_pre_anota_1000_interes_1000_poliza_0'] = anot(r, ('total', 'interest', 'ins')) == [(1000, 1000, 0)]
    x = await extra(pg, 'd0', 50000)
    R['ok_pre_extra_50000'] = [(p['total'], p['extra']) for p in x] == [(50000, True)]
    n = await pg.evaluate(NUMS)
    st = await guardado(pg)
    R['info_despues'] = n
    R['ok_pre_saldo_0'] = igual(n['saldo'][0], 0)
    R['ok_pre_fila_pagada'] = ((await fila(pg, 'd0')) or {}).get('paid') is True
    R['ok_fin_mes1_0'] = bool(n['F']) and igual(n['F']['bal'][0], 0)
    R['ok_intereses_del_plan_105558_66'] = igual(n['int'], 105558.66)
    con_modelo(R, n, st, 'd0', 'prestamo')
    R['errores'] = pg.errs
    await ctx.close()
    return R


async def _c9(b, A, mn, bud):
    ds = [deuda('d0', 'Banco Azul', 'card', 50123, 24, mn), deuda('d1', 'Tarjeta Roja', 'card', 300000, 36, 15000)]
    ctx, pg = await abrir(b, A, estado(ds, [], bud, 'snowball'), OCT)
    R = {}
    f = await fila(pg, 'd0')
    R['info_fila'] = f
    r = await pagar(pg, 'd0', int(round(f['amount'])))
    R['info_anotado'] = r['anotado']
    n = await pg.evaluate(NUMS)
    st = await guardado(pg)
    R['info_despues'] = n
    return ctx, pg, R, n, st, r, f


async def c9a_centimos(b, A):
    """6by.4 punto 9 a: no N2, interés ₡1,002.46 (la hoja trae ₡1,002): ₡36,125 e intereses ₡85,688.13 (m_umbral: ₡36,125.46 y ₡85,688.81)."""
    ctx, pg, R, n, st, r, f = await _c9(b, A, 5000, 30000)
    R['ok_pre_anota_la_fila_con_interes_1002'] = anot(r, ('total', 'interest')) == [(round(f['amount']), 1002)]
    R['ok_fin_mes1_36125'] = bool(n['F']) and igual(n['F']['bal'][0], 36125)
    R['ok_intereses_del_plan_85688_13'] = igual(n['int'], 85688.13)
    con_modelo(R, n, st, 'd0', 'banco')
    R['errores'] = pg.errs
    await ctx.close()
    return R


async def c9b_centimos_n2(b, A):
    """6by.4 punto 9 b: N2 por céntimos (mínimo ₡1,002, faltan ₡0.46): ₡50,123 e intereses ₡198,250.63 (c_umbral: ₡50,123.46 y ₡198,251.54)."""
    ctx, pg, R, n, st, r, f = await _c9(b, A, 1002, 16002)
    R['ok_pre_anota_1002_todo_interes'] = anot(r, ('total', 'interest', 'ins')) == [(1002, 1002, 0)]
    R['ok_fin_mes1_50123'] = bool(n['F']) and igual(n['F']['bal'][0], 50123)
    R['ok_intereses_del_plan_198250_63'] = igual(n['int'], 198250.63)
    con_modelo(R, n, st, 'd0', 'banco')
    R['errores'] = pg.errs
    await ctx.close()
    return R


async def c10_nada_anotado(b, A):
    """6by.4 punto 10: con nada anotado este mes no cambia nada (monthEnd da null): F es null y «Terminás» e intereses iguales a la v7.115."""
    R = {}
    out = {}
    for nom, carpeta in (('app', A), ('v7115', v115())):
        res = []
        for ds, bud, met in (([deuda('d0', 'Tarjeta Roja', 'loan', 607000, 36, 18000, 1500), deuda('d1', 'Banco Azul', 'card', 76000, 24, 5000)], 23000, 'snowball'),
                             ([deuda('d0', 'Banco Azul', 'card', 50000, 24, 5000), deuda('n2', 'Tarjeta Roja', 'card', 616500, 36, 18000)], 30000, 'snowball')):
            ctx, pg = await abrir(b, carpeta, estado(ds, [], bud, met), OCT)
            n = await pg.evaluate(NUMS)
            res.append(dict(m=n['m'], int=n['int'], F=n['F'], errs=list(pg.errs)))
            await ctx.close()
        out[nom] = res
    R['info'] = out
    R['ok_F_null_sin_pagos'] = all(x['F'] is None for x in out['app'])
    R['ok_igual_a_la_v7115'] = [(x['m'], x['int']) for x in out['app']] == [(x['m'], x['int']) for x in out['v7115']]
    R['errores'] = [e for x in out['app'] for e in x['errs']]
    return R


# ---------------------------------------------------------------- 5: el barrido (extras_azar.py de la ronda 3, puesto al día)
def _correr_extras(carpeta):
    tmp = tempfile.mkdtemp(prefix='n4-ext-')
    try:
        env = dict(os.environ, APP=os.path.join(carpeta, 'index.html'), N='60', SEMILLA='1', CHROME=CHROME or '', TMPDIR=tmp)
        env.pop('SOLO', None)
        r = subprocess.run([sys.executable, os.path.join(RAIZ, 'pruebas', 'rev761', 'ronda3', 'extras_azar.py')], env=env, capture_output=True, text=True,
                           timeout=3000)
    finally:
        shutil.rmtree(tmp, True)
    casos, resumen = {}, None
    for l in r.stdout.splitlines():
        if l.startswith('{'):
            o = json.loads(l)
            casos[o['k']] = o
        elif l.startswith('RESUMEN'):
            resumen = json.loads(l.split(' ', 1)[1])
    return r.returncode, casos, resumen, r.stderr.strip()[-300:]


def _barrido_sync(A):
    R = {}
    rc, a, ra, ea = _correr_extras(A)
    rc5, v, rv, ev = _correr_extras(v115())
    R['info_resumen_app'] = ra
    R['info_resumen_v7115'] = rv
    R['info_codigo_app'] = rc
    if ea and rc:
        R['info_stderr_app'] = ea
    R['ok_59_casos'] = bool(ra) and ra.get('casos') == 59 and len(a) == 59
    R['ok_F3_0_fallas'] = bool(ra) and ra.get('f3') == 0
    R['ok_sin_fallas'] = bool(ra) and ra.get('fallas') == 0 and rc == 0
    R['info_fallas_app'] = {k: o['fallas'] for k, o in a.items() if o['fallas']}
    c14 = a.get(14) or {}
    R['ok_caso14_ago_ago_jul'] = c14.get('fechas') == ['2034-08', '2034-08', '2034-07']
    R['ok_caso14_excepcion_N2_de_F4'] = 'excepcion' in c14 and not c14.get('fallas')

    def n0(o, i=0):
        return ((o or {}).get('nums') or [{}])[i] or {}
    tabla = {2: (74607.02, 600708.6, '₡38,661'), 39: (174474.62, 225125, '₡76,614')}
    for k, (it, fb, ys) in tabla.items():
        o = a.get(k) or {}
        x = n0(o)
        R[f'info_caso{k}'] = {'nums': o.get('nums'), 'ysi': o.get('ysi'), 'v7115': {'nums': (v.get(k) or {}).get('nums'), 'ysi': (v.get(k) or {}).get('ysi')}}
        R[f'ok_caso{k}_intereses_{it}'] = igual(x.get('int'), it)
        R[f'ok_caso{k}_fin_mes1_N2_{fb}'] = bool(x.get('F')) and any(igual(y, fb) for y in x['F']['bal'])
        R[f'ok_caso{k}_ysi_menos_intereses_{ys}'] = ys in (o.get('ysi') or '')
        R[f'ok_caso{k}_fechas_como_la_v7115'] = o.get('fechas') == (v.get(k) or {}).get('fechas')
    otros = [k for k in sorted(set(a) | set(v)) if k not in (2, 14, 39)]

    # 6v8.94 (B090, Wil 29 nov 05:55:37Z, «Queda en cero»): la v8 dice «queda en cero» / «Quedan en cero» donde la v7.115
    # dice «queda pagada» / «Quedan pagadas»; ninguna cifra cambia. Se pasa el texto de la app a las palabras de la v7.115
    # y, como extras_azar.py corta la frase a un largo fijo, se comparan las dos hasta el largo de la más corta (K175, 29 nov).
    def b090(t):
        return t.replace('queda en cero', 'queda pagada').replace('Quedan en cero', 'Quedan pagadas') if isinstance(t, str) else t

    def mismo(c, x, y):
        if c == 'ysi' and isinstance(x, str) and isinstance(y, str):
            x, y = [x], [y]
        if c != 'ysi' or not isinstance(x, list) or not isinstance(y, list) or len(x) != len(y):
            return x == y
        for p, q in zip(x, y):
            p = b090(p)
            if isinstance(p, str) and isinstance(q, str):
                n = min(len(p), len(q))
                if p[:n] != q[:n]:
                    return False
            elif p != q:
                return False
        return True
    dif = [k for k in otros if not a.get(k) or not v.get(k) or any(not mismo(c, a[k].get(c), v[k].get(c)) for c in ('fechas', 'N', 'nums', 'ysi'))]
    R['info_otros'] = len(otros)
    R['info_otros_distintos'] = {k: {c: [(a.get(k) or {}).get(c), (v.get(k) or {}).get(c)] for c in ('fechas', 'N', 'nums', 'ysi')
                                     if not mismo(c, (a.get(k) or {}).get(c), (v.get(k) or {}).get(c))} for k in dif[:5]}
    # spec 6v8.121 punto 3 (K257, 1 dic): con el interés que propone la app, `pi` ya era 0 salvo céntimos de redondeo (₡0.48 lo más en la
    # medida); con K257 esos céntimos ya no se suman. Se perdona solo eso: mismas fechas, N, ysi y meses; en cada número el fin del mes 1 de la
    # app tiene el mismo cargo y a lo sumo ₡0.48 menos de interés y de saldo por deuda (nunca más), y el interés total a lo sumo ₡1 menos.
    def k257c(x, y, tope=.495):
        if not isinstance(x, list) or not isinstance(y, list) or len(x) != len(y):
            return False
        for p, q in zip(x, y):
            if p == q:
                continue
            P, Q = p.get('F'), q.get('F')
            if p.get('m') != q.get('m') or p.get('q') != q.get('q') or not P or not Q or P.get('fee') != Q.get('fee') or len(P['bal']) != len(Q['bal']):
                return False
            di = Q['int'] - P['int']; dt = q['int'] - p['int']; db = [w - u for u, w in zip(P['bal'], Q['bal'])]
            if not (0 <= di <= tope + 1e-9 and all(0 <= z <= tope + 1e-9 for z in db) and 0 <= dt <= 1 + 1e-9):
                return False
        return True
    perd = [k for k in dif if a.get(k) and v.get(k) and all(mismo(c, a[k].get(c), v[k].get(c)) for c in ('fechas', 'N', 'ysi')) and k257c(a[k].get('nums'), v[k].get('nums'))]
    # R4 de Revisión 3 (1 dic 16:08Z): solo se perdona lo que viene de K257. La misma app con window.__k257 = false (de nacimiento) tiene que dar,
    # en ese caso, lo mismo que la v7.115; si no, la diferencia no es de K257 y no se perdona
    if perd:
        off = tempfile.mkdtemp(prefix='n4-off-'); atexit.register(shutil.rmtree, off, True)
        for f in os.listdir(A):
            if f != 'index.html': os.symlink(os.path.join(A, f), os.path.join(off, f))
        h = open(os.path.join(A, 'index.html'), encoding='utf-8').read(); assert h.count('<head>') == 1
        open(os.path.join(off, 'index.html'), 'w', encoding='utf-8').write(h.replace('<head>', '<head><script>window.__k257=false</script>', 1))
        rco, ao, rao, eao = _correr_extras(off)
        R['info_k257_apagado_resumen'] = rao
        perd = [k for k in perd if ao.get(k) and all(mismo(c, ao[k].get(c), v[k].get(c)) for c in ('fechas', 'N', 'nums', 'ysi'))]
    R['info_k257_centimos_perdonados'] = perd
    # el mutante del tope (6v8.121 punto 10): ₡0.49 se perdona y ₡0.50 no; al revés (la app con más interés) tampoco
    mal = [{'m': 12, 'q': True, 'int': 100.0, 'F': {'bal': [10.0], 'int': 5.0, 'fee': 0}}]
    bien = [{'m': 12, 'q': True, 'int': 100.49, 'F': {'bal': [10.49], 'int': 5.49, 'fee': 0}}]
    peor = [{'m': 12, 'q': True, 'int': 100.5, 'F': {'bal': [10.5], 'int': 5.5, 'fee': 0}}]
    R['ok_tope_0495_perdona_049_y_no_050'] = k257c(mal, bien) and not k257c(mal, peor) and not k257c(bien, mal)
    dif = [k for k in dif if k not in perd]
    R['ok_los_otros_56_igual_que_la_v7115'] = len(otros) == 56 and not dif
    return R


async def barrido(b, A):
    return await asyncio.get_running_loop().run_in_executor(None, _barrido_sync, A)


async def adelanto_n2(b, A):
    """6by-1: una fila N2 pagada y después un adelanto de noviembre; la fecha no se mueve."""
    ds = [deuda('d0', 'Banco Azul', 'card', 50000, 24, 5000), deuda('n2', 'Tarjeta Roja', 'card', 616500, 36, 18000)]
    ctx, pg = await abrir(b, A, estado(ds, [], 30000, 'snowball'), OCT)
    R = {}
    try:
        await pagar(pg, 'd0', 12000)
        r = await pagar(pg, 'n2', 18000)
        R['info_pago_N2'] = anot(r, ('total', 'interest', 'ins'))
        R['ok_anota_N2_sin_capital'] = anot(r, ('total', 'interest', 'ins')) == [(18000, 18000, 0)]
        antes = await pg.evaluate(NUMS)
        n0 = await pg.evaluate('()=>S.payments.length')
        await pg.evaluate("([i,a])=>{closeSheet(true);shPay(i,a,'2026-11')}", ['n2', 60000])
        await pg.wait_for_timeout(150)
        await pg.evaluate("()=>document.querySelector('#sheet.open [data-action=pay-confirm]').click()")
        await pg.wait_for_timeout(900)
        nuevo = await pg.evaluate("n=>S.payments.slice(n).map(p=>({total:p.total,interest:p.interest,ins:p.ins,mes:p.mes||null,date:p.date}))", n0)
        await pg.evaluate('()=>closeSheet(true)')
        despues = await pg.evaluate(NUMS)
        R['info_antes'] = {'m': antes['m'], 'F': antes['F']}
        R['info_despues'] = {'m': despues['m'], 'F': despues['F']}
        R['info_adelanto'] = nuevo
        R['ok_adelanto_de_noviembre_anotado'] = len(nuevo) == 1 and nuevo[0]['mes'] == '2026-11' and nuevo[0]['total'] == 60000
        R['ok_terminas_38_antes_y_despues'] = antes['m'] == 38 and despues['m'] == 38
        R['errores'] = pg.errs
    finally:
        await ctx.close()
    return R


CASOS = [('caso14', caso14), ('t2_entero', t2_entero), ('nopf_poliza', nopf_poliza), ('sie_todo', sie_todo),
         ('c6_interes_bajo', c6_interes_bajo), ('c7_poliza_cero', c7_poliza_cero), ('c8_cero_interes0', c8_cero_interes0),
         ('c8_cero_n2_extra', c8_cero_n2_extra), ('c9a_centimos', c9a_centimos), ('c9b_centimos_n2', c9b_centimos_n2),
         ('c10_nada_anotado', c10_nada_anotado), ('adelanto_n2', adelanto_n2), ('barrido', barrido)]


def malos_de(R):
    m = [k for k, v in R.items() if k.startswith('ok_') and not v]
    if 'excepcion' in R:
        m.append('excepcion')
    if R.get('errores'):
        m.append('errores de consola')
    return m


async def main():
    fallan = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for nombre, fn in CASOS:
            if SOLO and nombre not in SOLO:
                continue
            try:
                R = await fn(b, APPDIR)
            except Exception as ex:
                R = {'excepcion': (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:300],
                     'traza': [l.strip() for l in traceback.format_exc().splitlines() if 'n4_f3' in l][-3:]}
            m = malos_de(R)
            R['_resultado'] = 'PASA' if not m else 'FALLA: ' + ', '.join(m)
            print(json.dumps({'caso': nombre, 'app': APPDIR, **R}, ensure_ascii=False, indent=1, default=str))
            sys.stdout.flush()
            if m:
                fallan.append(nombre)
        await b.close()
    print(json.dumps({'resumen': 'n4_f3', 'fallan': fallan}, ensure_ascii=False))
    assert not fallan, 'n4_f3 falla: ' + ', '.join(fallan)


if __name__ == '__main__':
    asyncio.run(main())
