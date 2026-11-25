"""_campos.py · cómo se LLEGA a cada campo de monto de la tabla 6bu.3 y cómo se guarda (v7.116, spec 6bu). No es una prueba.

Lo usan bu_pegar.py, bu_topes.py y bu_medidas.py. Cada campo es un dict:
  nombre   el id del campo (y el paso, en la bienvenida)
  est      el estado con que se abre la app (None: la bienvenida de cero)
  ir       async (pg) → deja la pantalla con el campo listo (los demás campos llenos con datos buenos)
  sel      el selector del campo
  guardar  async (pg) → toca «Guardar» (o «Siguiente», «Guardar y agregar otra»…)
  leer     JS que devuelve lo guardado de ese campo (un número), o null
  aviso    dónde sale el aviso (6bu.2 c): 'onbErr', 'wErr', 'dErr', 'fErr' o 'toast'
  mes      True si lleva el tope al mes (6bu.4), 'saldo' si el de saldos y gastos del año, None si no lleva tope
  falta    el valor que la app tiene que guardar con lo de prueba ya escrito: (lo escrito) → número que se lee con `leer`
De la app se usa solo lo que ya existía en la v7.115 para llegar: las funciones de abrir hojas (shSetField, shIng, shEss, shBudget, shYearly,
shPay, shExtra, shFund, shHand, shBgGroup, shDebt, wizOpen), los ids de los campos y los data-action de los botones.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _c116 as C  # noqa: E402

TARJETA = lambda **k: C.deuda('a', 'Tarjeta Roja', 'card', 300000, 15000, 5, apr=36, **k)
PRESTAMO = lambda **k: C.deuda('b', 'Préstamo del banco', 'loan', 900000, 300000, 20, apr=24, ins=2000, **k)


def base(**k):
    e = C.estado([TARJETA(), PRESTAMO()], budget=400000, salary=900000, essentials=400000, aguinaldo=0, **k)
    return e


def base_pro(**k):
    e = base(**k); e['pro'] = {'on': True, 'g': [], 'q': {'on': False, 'a': 0},
                               'grp': [{'id': 'casa', 'n': '', 'a': 200000, 'c': 'dorado'}, {'id': 'comida', 'n': '', 'a': 200000, 'c': 'verde'},
                                       {'id': 'pasajes', 'n': '', 'a': 0, 'c': 'celeste'}, {'id': 'familia', 'n': '', 'a': 0, 'c': 'rosado'},
                                       {'id': 'gustos', 'n': '', 'a': 0, 'c': 'violeta'}]}
    return e


async def clic(pg, sel, ms=450):
    await pg.click(sel); await C.esperar(pg, ms)


async def ev(pg, js, ms=450):
    await pg.evaluate(js); await C.esperar(pg, ms)


# ---------------------------------------------------------------- la bienvenida
async def onb_hasta(pg, paso, debt='500,000', pay='60,000'):
    await clic(pg, '[data-action=onb-next]', 350)
    if await pg.locator('#onbName').count():
        await clic(pg, '[data-action=onb-skip]', 350)
    if paso >= 3:
        await pg.fill('#onbIn', debt); await clic(pg, '[data-action=onb-next]', 350)
    if paso >= 4:
        await pg.fill('#onbIn', pay); await clic(pg, '[data-action=onb-next]', 350)
    if paso == 4 and await pg.locator('#onbDay').count():
        if await pg.evaluate("()=>document.querySelector('#onbDay').tagName==='SELECT'"):
            await pg.select_option('#onbDay', '15')
        else:
            await pg.fill('#onbDay', '15')


async def onb_siguiente(pg, paso):
    """«Siguiente»; si sale el aviso que no frena (ob_warn_pay, «…tocá «Siguiente» otra vez»), se toca otra vez, como haría la persona."""
    await clic(pg, '[data-action=onb-next]', 400)
    if paso == 4 and await pg.evaluate("()=>onbStep===4&&(document.getElementById('onbErr')||{}).textContent===I18N[S.lang||'es'].ob_warn_pay"):
        await clic(pg, '[data-action=onb-next]', 400)


async def pagar_y_contestar(pg):
    """«Anotar el pago»; si sale «¿Pagaste todo…?» (6t.4 B), «No, me falta pagar» (el pago se anota igual)."""
    await clic(pg, '#sheet [data-action=pay-confirm]', 850)
    try:
        await pg.locator('#sheet [data-action=pay-all]').first.wait_for(state='visible', timeout=3000)
    except Exception:
        pass
    if await pg.locator('#sheet [data-action=pay-all]').count():
        await pg.locator('#sheet [data-action=pay-all]').nth(1).click(); await C.esperar(pg, 700)


def onb(paso):
    k = {2: 'debt', 3: 'pay', 4: 'sal'}[paso]
    return dict(nombre=f'onbIn_paso{paso}', est=None, sel='#onbIn', aviso='onbErr', mes={2: 'saldo', 3: True, 4: 'sal'}[paso],
                ir=lambda pg: onb_hasta(pg, paso), guardar=lambda pg: onb_siguiente(pg, paso),
                leer=f"()=>typeof onbStep!=='undefined'&&onbStep>{paso}?onbData.{k}:null")


# ---------------------------------------------------------------- Armá tu plan
async def wiz_paso1(pg, tipo='loan'):
    await ev(pg, "()=>{closeSheet(true);wiz=null;wizOpen()}")
    await clic(pg, '.wiz [data-action=wiz-next]')
    await clic(pg, f'#wType [data-v={tipo}]', 200)
    await pg.fill('#wName', 'Préstamo Nuevo')
    await pg.fill('#wBal', '900,000'); await pg.fill('#wApr', '20'); await pg.fill('#wMin', '300,000')
    if tipo == 'loan' and await pg.locator('#wIns').count():
        await pg.fill('#wIns', '1,000')
    await poner(pg, '#wDue', '10')


async def poner(pg, sel, v):
    tag = await pg.evaluate("(s)=>{const e=document.querySelector(s);return e?e.tagName:null}", sel)
    if tag == 'SELECT':
        await pg.select_option(sel, str(v))
    elif tag:
        await pg.fill(sel, str(v))


LEER_NUEVA = "(k)=>{const d=(wiz&&wiz.debts||[]).find(x=>x.name==='Préstamo Nuevo');return d?d[k]:null}"


def wiz1(campo, k):
    return dict(nombre=campo, est=base(), sel='#' + campo, aviso='wErr', mes='saldo' if campo == 'wBal' else True,
                ir=lambda pg: wiz_paso1(pg), guardar=lambda pg: clic(pg, '.wiz [data-action=wiz-add]'),
                leer="()=>{const d=(wiz&&wiz.debts||[]).find(x=>x.name==='Préstamo Nuevo');return d?d.%s:null}" % k)


async def wiz_al(pg, n):
    await ev(pg, "()=>{closeSheet(true);wiz=null;wizOpen()}")
    for _ in range(8):
        st = await pg.evaluate("()=>wiz&&wiz.step")
        if st == n:
            return
        if st == 4:
            c = pg.locator('.wiz [data-action=wiz-choose]')
            if await c.count():
                await c.first.click(); await C.esperar(pg, 400); continue
        await clic(pg, '.wiz [data-action=wiz-next]')


async def wiz_more5(pg):
    await wiz_al(pg, 5)
    await clic(pg, '.wiz [data-action=wiz-more5]', 350)


async def guardar_extra(pg):
    # spec 6v8.78 (P210): la pregunta «¿De dónde salió esta plata?» sale siempre y sin contestar no guarda; «De otro lado» es lo que hacía antes
    o = pg.locator('#sheet.open #xFromSeg [data-v=otro]')
    if await o.count() and await o.first.is_visible(): await o.first.click(); await pg.wait_for_timeout(200)
    await clic(pg, '#sheet [data-action=extra-confirm]', 700)


FILAS = [
    onb(2), onb(3), onb(4),
    wiz1('wBal', 'balance'), wiz1('wMin', 'min'), wiz1('wIns', 'ins'),
    dict(nombre='wBudget', est=base(), sel='#wBudget', aviso='wErr', mes=True, ir=lambda pg: wiz_al(pg, 2),
         guardar=lambda pg: clic(pg, '.wiz [data-action=wiz-next]'), leer="()=>wiz&&wiz.step===3?wiz.more:null"),
    dict(nombre='wFund', est=base(), sel='#wFund', aviso='toast', mes=True, ir=lambda pg: wiz_al(pg, 3),
         guardar=lambda pg: clic(pg, '.wiz [data-action=wiz-next]'), leer="()=>wiz&&wiz.step>3?wiz.fund:null"),
    dict(nombre='wMore5', est=base(), sel='#wMore5', aviso='toast', mes=True, ir=wiz_more5,
         guardar=lambda pg: pg.press('#wMore5', 'Enter'), leer="()=>wiz?wiz.more:null"),
    dict(nombre='dBal', est=base(), sel='#dBal', aviso='dErr', mes='saldo', ir=lambda pg: ev(pg, "()=>shDebt('b')", 550),
         guardar=lambda pg: clic(pg, '#sheet [data-action=debt-save]', 600), leer="()=>S.debts.find(d=>d.id==='b').balance"),
    dict(nombre='dMin', est=base(), sel='#dMin', aviso='dErr', mes=True, ir=lambda pg: ev(pg, "()=>shDebt('b')", 550),
         guardar=lambda pg: clic(pg, '#sheet [data-action=debt-save]', 600), leer="()=>S.debts.find(d=>d.id==='b').min"),
    dict(nombre='dIns', est=base(), sel='#dIns', aviso='dErr', mes=True, ir=lambda pg: ev(pg, "()=>shDebt('b')", 550),
         guardar=lambda pg: clic(pg, '#sheet [data-action=debt-save]', 600), leer="()=>S.debts.find(d=>d.id==='b').ins"),
    dict(nombre='sSal', est=base(), sel='#sSal', aviso='toast', mes='sal', ir=lambda pg: ev(pg, "()=>shIng(true)", 550),
         guardar=lambda pg: clic(pg, '#sheet [data-action=ing-save]', 600), leer="()=>S.salary"),
    dict(nombre='sAgui', est=base(), sel='#sAgui', aviso='toast', mes=None, ir=lambda pg: ev(pg, "()=>shIng(true)", 550),
         guardar=lambda pg: clic(pg, '#sheet [data-action=ing-save]', 600), leer="()=>S.aguinaldo"),
    dict(nombre='sQ1', est=base(), sel='#sQ1', aviso='toast', mes=None, ir=lambda pg: ev(pg, "()=>{shIng(true);pfQPick('q')}", 550),
         guardar=lambda pg: clic(pg, '#sheet [data-action=ing-save]', 600), leer="()=>S.pro&&S.pro.q?S.pro.q.a:null"),
    dict(nombre='sEss', est=base(), sel='#sEss', aviso='toast', mes=True, ir=lambda pg: ev(pg, "()=>shSetField('ess')", 500),
         guardar=lambda pg: clic(pg, '#sheet [data-action=set-save]', 500), leer="()=>S.essentials"),
    dict(nombre='eEss', est=base(), sel='#eEss', aviso='toast', mes=True, ir=lambda pg: ev(pg, "()=>shEss()", 500),
         guardar=lambda pg: clic(pg, '#sheet [data-action=ess-save]', 500), leer="()=>S.essentials"),
    dict(nombre='sFund', est=base(), sel='#sFund', aviso='toast', mes=True, ir=lambda pg: ev(pg, "()=>shSetField('fund')", 500),
         guardar=lambda pg: clic(pg, '#sheet [data-action=set-save]', 500), leer="()=>S.fund.monthly"),
    dict(nombre='bAmt', est=base(), sel='#bAmt', aviso='toast', mes=True, ir=lambda pg: ev(pg, "()=>shBudget()", 500),
         guardar=lambda pg: clic(pg, '#sheet [data-action=budget-save]', 500), leer="()=>Math.round((S.budget-mins())*100)/100"),
    dict(nombre='yAmt', est=base(), sel='#yAmt', aviso='toast', mes='saldo', ir=lambda pg: ev(pg, "()=>{shYearly('')}", 500),
         guardar=lambda pg: clic(pg, '#sheet [data-action=yearly-save]', 500), leer="()=>{const y=S.yearly.find(x=>x.name==='Marchamo');return y?y.amount:null}"),
    dict(nombre='pTotal', est=base(), sel='#pTotal', aviso='toast', mes=None, ir=lambda pg: ev(pg, "()=>shPay('a')", 600),
         guardar=pagar_y_contestar, leer="()=>{const p=S.payments.filter(x=>x.debt==='a');return p.length?p[p.length-1].total:null}"),
    dict(nombre='pInt', est=base(), sel='#pInt', aviso='toast', mes=None, ir=lambda pg: ev(pg, "()=>{shPay('a');const d=document.querySelector('#sheet details.yp-more');if(d)d.open=true;const t=$('pTotal');t.value='150,000';t.dispatchEvent(new Event('input',{bubbles:true}))}", 600),
         guardar=pagar_y_contestar, leer="()=>{const p=S.payments.filter(x=>x.debt==='a');return p.length?p[p.length-1].interest:null}"),
    dict(nombre='pIns', est=base(), sel='#pIns', aviso='toast', mes=None, ir=lambda pg: ev(pg, "()=>{shPay('b');const d=document.querySelector('#sheet details.yp-more');if(d)d.open=true;const t=$('pTotal');t.value='350,000';t.dispatchEvent(new Event('input',{bubbles:true}))}", 600),
         guardar=pagar_y_contestar, leer="()=>{const p=S.payments.filter(x=>x.debt==='b');return p.length?p[p.length-1].ins:null}"),
    dict(nombre='xAmt', est=base(), sel='#xAmt', aviso='toast', mes=None, ir=lambda pg: ev(pg, "()=>{shExtra();const s=$('xDebt');if(s){s.value='a';s.dispatchEvent(new Event('change',{bubbles:true}))}}", 600),
         guardar=guardar_extra, leer="()=>{const p=S.payments.filter(x=>x.debt==='a'&&x.extra);return p.length?p[p.length-1].total:null}"),
    dict(nombre='fAmt', est=base(), sel='#fAmt', aviso='fErr', mes=None, ir=lambda pg: ev(pg, "()=>shFund('add')", 500),
         guardar=lambda pg: clic(pg, '#sheet [data-action=fund-save]', 600), leer="()=>S.fund.balance"),
    dict(nombre='pfAmt', est=base_pro(), sel='#pfAmt', aviso='toast', mes=None, ir=lambda pg: ev(pg, "()=>{shHand();pfHandPick('comida')}", 500),
         guardar=lambda pg: clic(pg, '#sheet [data-action=pf-hand-add]', 600), leer="()=>{const g=(S.pro&&S.pro.g)||[];return g.length?g[g.length-1].a:null}"),
    dict(nombre='bgAmt', est=base_pro(), sel='#bgAmt', aviso='toast', mes=None, ir=lambda pg: ev(pg, "()=>{shBgGroup('comida')}", 500),
         guardar=lambda pg: clic(pg, "#sheet [data-action=bg-log]", 600), leer="()=>{const g=(S.pro&&S.pro.g)||[];return g.length?g[g.length-1].a:null}"),
]
POR_NOMBRE = {f['nombre']: f for f in FILAS}

# El valor bueno que se escribe antes de pegar, por campo (los demás campos de la hoja ya tienen datos buenos):
ANTES = {'pInt': '1,000', 'pIns': '2,000', 'wIns': '1,000', 'dIns': '1,000', 'sSal': '1,500,000', 'onbIn_paso4': '900,000', 'xAmt': '150,000', 'yAmt': '150,000'}


def antes_de(nombre):
    return ANTES.get(nombre, '150,000')


def numero(s):
    return float(s.replace(',', ''))


async def preparar(b, f, lang='es', W=390, H=844, tema='light', carpeta=None, reloj='2026-11-13T10:00:00-06:00'):
    """Abre la app con el estado de la fila, va al campo y escribe en él el valor bueno de antes (con fill: el campo lo formatea)."""
    ctx, pg, errs = await C.abrir(b, f['est'], lang=lang, W=W, H=H, tema=tema, carpeta=carpeta, reloj=reloj)
    if f['est'] is None and lang != 'es':  # sin estado, abrir() no pone el idioma: la bienvenida arranca en español (spec, primera apertura; D11)
        await clic(pg, '#langPill[data-l=%s]' % lang, 400)  # como la persona: la píldora «English» de la bienvenida (spec 6l A, F2)
    await f['ir'](pg)
    if f['nombre'] == 'yAmt':
        await pg.fill('#yName', 'Marchamo')
    await pg.fill(f['sel'], antes_de(f['nombre'])); await C.esperar(pg, 120)
    return ctx, pg, errs


async def aviso(pg, f, t0):
    """El texto del aviso donde lo dice la columna «Aviso en» (para el toast: todos los que salieron desde t0)."""
    if f['aviso'] == 'toast':
        return await C.toasts(pg, t0)
    return [await C.linea(pg, f['aviso'])]
