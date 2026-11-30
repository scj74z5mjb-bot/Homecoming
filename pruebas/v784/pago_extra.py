"""pago_extra.py · prueba de la v7.84, spec 6aa «El pago extra que se pasa de la deuda pasa lo que sobra a otra».
Escrita desde el texto de «## 6aa» (6aa.1 a 6aa.4) por otro agente, sin mirar cómo está hecho el cambio: del código solo saqué ids y
selectores (#extraCard .door, #xAmt, #xDebt, #xRest, #xRestW, #xPrev, [data-action=extra-confirm], #xB/#xH .num, #nav [data-tab], #paysCard [data-action=undo-pay] (desde la v7.111, spec 6cb: #paysRow [data-action=pays] → la hoja
#paysList y su [data-action=undo-pay]), [data-action=dhist], #confirmText/#confirmYes, #toast), llaves de textos que ya existían (pay_toast, confirm_extra, undo_confirm, dh_row_extra)
y cómo leer el estado (S.debts, S.payments, S.earned, S.salary, S.hours). No leí extraRest, extraParts, extraWarn ni extraConfirm.
El orden del plan se le pide a la app con wiOrder() (6aa no lo define); la sugerida y las partes se calculan aquí desde el spec.

MODELO (escrito desde 6aa.1 y 6aa.2, no desde la app):
  · se pasa  = monto > saldo de la elegida + 0,50.
  · otras    = las deudas con saldo (> ₡0,005) que no son la elegida, en el orden de wiOrder(); la sugerida es la primera.
  · sin otras → no se anota, aviso «{name} debe {balance}.» (extra_over_one).
  · monto > saldo de la elegida + suma de las otras + 0,50 → no se anota, aviso «Tus deudas suman {total}. Anotá hasta esa cantidad.»
  · partes: 1) la elegida, su saldo entero; 2) la del campo, lo que sobra hasta su saldo; 3) las demás en el orden de wiOrder(), cada una
    hasta su saldo, hasta que no quede nada. En céntimos. Lo que sobra al final (≤ ₡0,50) no se anota. Una parte puede ser de céntimos.
  · cada parte: extra:true, interest 0, ins 0, la misma fecha (la de la hoja, hoy); si deja la deuda con 0 < saldo < ₡1, queda en 0 y
    el pago guarda `cero` con esos céntimos (6y.2). Todas con el mismo grp (no vacío).
  · aviso al guardar: una parte, pay_toast; dos o más, «Pago anotado en {n} deudas. {hours} horas a casa.»; las horas son las de todas
    las partes juntas: piso(capital pagado después ÷ (salario ÷ 173)) − piso(antes), como las horas a casa de la app (§ Qué es).
  · «Deshacer el último pago» deshace todas las partes juntas, la pregunta dice el monto total, cada saldo vuelve exacto.
  · un pago repartido cuenta como UN pago extra (extraCount) y no gana «Dos pagos el mismo día» solo.
Los textos nuevos de 6aa se escriben aquí tal como están en el spec (ES en 6aa.1, EN en 6aa.3), no con t(). Los montos van como la app
los muestra en todos lados: «₡» + entero redondeado (medio hacia arriba) con comas (plata()); el spec escribe «₡1,400» así.

CASOS (6aa.4; SOLO=<caso> corre uno):
  campo_sugerida (320, ES)  cambiar la deuda en la hoja: el campo trae la sugerida de la nueva; si la persona ya eligió una y sigue en la
                            lista, se queda (B1); si no sigue, vuelve a la sugerida; las opciones van en el orden del plan; a 320 px el
                            campo, su etiqueta y el botón caben; si deja de pasarse, el campo se esconde y el botón vuelve a confirm_extra.
  justo          (390, ES)  el monto justo al saldo: una parte, como hoy, sin campo; la tolerancia de ₡0,50 (saldo + 0,50 no se pasa,
                            + 0,51 sí); pay_toast de una parte.
  dos_partes     (390, ES)  ₡1,400 de más: extra_pass con la sugerida, en letra normal (no el rojo de los errores), cajitas con la suma,
                            botón confirm_extra_pass, dos pagos con el mismo grp, saldos, aviso con {n}=2, el historial de la deuda
                            muestra la parte como pago extra, deshacer deja todo como estaba; con 3 pagos extra anteriores el repartido
                            es el cuarto, no el quinto (extraCount), y no gana s_double.
  tres_partes    (440, ES)  más que la sugerida: tres partes en el orden del plan, extra_pass_n con «{amount} a {name} y {amount} a {name}»,
                            aviso con {n}=3, deshacer.
  otra_en_campo  (390, ES)  otra deuda elegida en el campo: parte 2 a esa, parte 3 a la que queda; una parte deja ₡0,40 → saldo 0 y
                            cero:0.40; deshacer vuelve exacto (con su cero).
  otra_en_campo_dos (390, ES) ₡1,400 de más con otra deuda elegida en el campo: extra_pass nombra la del campo ({next}) y la parte 2 va a esa.
  mas_que_todo   (390, ES)  más que todo: extra_over_all en rojo y no se anota; justo todo + ₡0,50 sí se anota, sin parte de céntimos.
  centimos       (390, ES)  lo que sobra es ₡0,60: la tercera parte es de céntimos y se anota. Desde la v7.104 (spec 6bd.3) el aviso dice
                            «los otros ₡120,001 así: ₡120,000 a … y ₡1 a …» (las partes suman el {rest}); antes, ₡120,001 + ₡1.
  una_deuda      (320, ES)  una sola deuda, y tres con dos en ₡0: extra_over_one, sin campo, no se anota.
  ingles         (390, EN)  dos partes en inglés: extra_pass, f_extra_rest, confirm_extra_pass y pay_toast_n de 6aa.3.

Supuestos y dudas:
  · Las partes se guardan en S.payments en el orden parte 1, 2, 3 (el spec las numera así).
  · Con 3 partes el {parts} del aviso lleva 2 piezas: «A y B» (list_and «{a} y {b}»); con más piezas el spec no dice cómo se encadenan y
    no se prueba.
  · «Letra normal» = el color de #xPrev es el de la letra de los hints o etiquetas de la hoja, y distinto del color que tiene el mismo
    párrafo con un error (extra_over_all / extra_over).
  · {rest} del aviso = monto − saldo de la elegida (lo que la persona escribió de más), aunque al final sobren ≤ ₡0,50 que no se anotan.
  · No comprobado en iPhone; solo Chromium. setTimeout corre con el reloj de verdad (el reloj fijo solo fija la fecha).
  · APP_DIR elige la app (por defecto ../../app, desde pruebas/v784/); CHROME elige el navegador. Sin service worker.

Falla con la v7.83.1 (no hay campo, el aviso es extra_over en rojo y el pago no se anota): todas las ok_ de partes, textos, campo,
botón, aviso con {n} y deshacer; las ok_control_ pasan con las dos.

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  APP_DIR=/ruta/a/app python v784/pago_extra.py          # SOLO=dos_partes para un caso
"""
import asyncio, functools, http.server, json, math, os, threading

from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
APP_DIR = os.path.abspath(os.environ.get('APP_DIR') or os.path.join(AQUI, '..', '..', 'app'))
CHROME = os.environ.get('CHROME') or next((p for p in ('/opt/pw-browsers/chromium-1243/chrome-linux64/chrome', '/opt/pw-browsers/chromium') if os.path.exists(p)), None)
SOLO = os.environ.get('SOLO')
RELOJ = '2026-10-31T10:00:00-06:00'
HOY = '2026-10-31'
BTN = '#sheet [data-action="extra-confirm"]'   # el botón de la hoja (en la v7.83.1 no tiene id)
H = 844
TOL = .5          # ₡0,50 (6aa.1 punto 1 y 5, 6aa.2)
UNO = 1.0         # DEUDA_EN_CERO de 6y.2: menos de ₡1 queda en 0
SALARIO, HORAS_MES = 1450000, 173

# ---------------------------------------------------------------- textos de 6aa, copiados del spec (no de la app)
TX = {
    'es': {'extra_pass': '{name} debe {balance}. Te sugiero pasar los otros {rest} a {next}.',
           'extra_pass_n': '{name} debe {balance}. Te sugiero repartir los otros {rest} así: {parts}.',
           'wi_part': '{amount} a {name}', 'list_and': '{a} y {b}',
           'extra_over_one': '{name} debe {balance}.', 'extra_over_all': 'Tus deudas suman {total}. Anotá hasta esa cantidad.',
           'f_extra_rest': '¿A dónde va lo que sobra?', 'confirm_extra_pass': 'Anotar y pasar lo que sobra',
           'pay_toast_n': 'Pago anotado en {n} deudas. {hours} horas a casa.'},
    'en': {'extra_pass': '{name} owes {balance}. I suggest moving the other {rest} to {next}.',
           'extra_pass_n': '{name} owes {balance}. I suggest splitting the other {rest} like this: {parts}.',
           'wi_part': '{amount} to {name}', 'list_and': '{a} and {b}',
           'extra_over_one': '{name} owes {balance}.', 'extra_over_all': 'Your debts add up to {total}. Log up to that amount.',
           'f_extra_rest': 'Where does the rest go?', 'confirm_extra_pass': 'Save and move the rest',
           'pay_toast_n': 'Payment saved on {n} debts. {hours} hours home.'},
}


def tx(lang, k, **kw):
    s = TX[lang][k]
    for a, b in kw.items():
        s = s.replace('{' + a + '}', str(b))
    return s


def cents(n):
    return math.floor(n * 100 + .5 + 1e-7) / 100 if n >= 0 else -cents(-n)


def plata(n):
    return '₡' + f'{int(math.floor(n + .5)):,}'


def miles(n):
    return f'{int(math.floor(n + .5)):,}'


# ---------------------------------------------------------------- el modelo del reparto (6aa.1 y 6aa.2)
def otras(elegida, orden, saldos):
    return [i for i in orden if i != elegida and saldos[i] > .005]


def reparto(elegida, campo, orden, saldos, monto):
    """→ {'tipo': 'una'|'partes'|'over_one'|'over_all', 'partes': [(id, monto, cero)], 'rest': …, 'total': …}"""
    b = saldos[elegida]
    if not monto > b + TOL:
        return {'tipo': 'una', 'partes': [(elegida, cents(monto), None)]}
    O = otras(elegida, orden, saldos)
    if not O:
        return {'tipo': 'over_one'}
    total = cents(b + sum(saldos[i] for i in O))
    if monto > total + TOL:
        return {'tipo': 'over_all', 'total': total}
    campo = campo if campo in O else O[0]      # sin elección de la persona, la del campo es la sugerida
    cola = [campo] + [i for i in O if i != campo]
    P, resto = [(elegida, cents(b))], cents(monto - b)
    for i in cola:
        if resto <= 0:
            break
        k = cents(min(resto, saldos[i]))
        P.append((i, k))
        resto = cents(resto - k)
    out = []
    for i, k in P:
        nb = cents(saldos[i] - k)
        out.append((i, k, nb if 0 < nb < UNO else None))
    return {'tipo': 'partes', 'partes': out, 'rest': cents(monto - b), 'total': total}


def saldos_despues(saldos, partes):
    s = dict(saldos)
    for i, k, cero in partes:
        s[i] = 0 if cero is not None else cents(s[i] - k)
    return s


def piso_horas(capital):
    return math.floor(capital / (SALARIO / HORAS_MES) + 1e-9)


def horas_modelo(E0, rep):
    c0 = capital(E0['pagos'])
    return piso_horas(c0 + sum(k for _, k, _ in rep['partes'])) - piso_horas(c0)


def repartir_6bd3(partes, T):
    """Spec 6bd.3 (v7.104), en céntimos enteros: cada parte con su parte entera; los colones que faltan para T, de a uno, primero a las que
    mostrarían ₡0 teniendo céntimos, después a las de mayor fracción, en empate la que va primero; si sobran, se quitan desde la última."""
    c = [int(math.floor(x * 100 + .5 + 1e-7)) for x in partes]
    o = [x // 100 for x in c]
    d = T - sum(o)
    cand = sorted((i for i, x in enumerate(c) if x > 0), key=lambda i: (0 if o[i] == 0 else 1, -(c[i] % 100), i))
    k = 0
    while d > 0 and cand:
        o[cand[k % len(cand)]] += 1; d -= 1; k += 1
    i = len(o) - 1
    while d < 0 and any(o):
        if o[i] > 0:
            o[i] -= 1; d += 1
        i = (i - 1) % len(o)
    return o


def aviso_esperado(lang, nombres, elegida, rep, monto):
    """Desde la v7.104 (spec 6bd.3, P074): {rest} es lo que se anota en las otras deudas (lo que sobra hasta ₡0,50 no se anota) y las partes
    que se muestran suman ese {rest} redondeado (repartir_6bd3). Antes (v7.84–v7.103): {rest} = monto − saldo y cada parte redondeada sola."""
    P = rep['partes']
    rest = cents(sum(k for _, k, _ in P[1:]))
    kw = dict(name=nombres[elegida], balance=plata(P[0][1]), rest=plata(rest))
    if len(P) == 2:
        return tx(lang, 'extra_pass', next=nombres[P[1][0]], **kw)
    vis = repartir_6bd3([k for _, k, _ in P[1:]], int(math.floor(rest + .5 + 1e-7)))
    piezas = [tx(lang, 'wi_part', amount=f'₡{a:,}', name=nombres[i]) for (i, _, _), a in zip(P[1:], vis)]
    partes = piezas[0] if len(piezas) == 1 else tx(lang, 'list_and', a=', '.join(piezas[:-1]), b=piezas[-1])
    return tx(lang, 'extra_pass_n', parts=partes, **kw)


# ---------------------------------------------------------------- las deudas de la prueba
def deudas(b1=50000, b2=120000.75, b3=300000):
    return [{'id': 'd1', 'name': 'Tarjeta BAC', 'type': 'card', 'balance': b1, 'apr': 36, 'min': 5500, 'due': 5, 'ins': 0},
            {'id': 'd2', 'name': 'Préstamo del banco', 'type': 'loan', 'balance': b2, 'apr': 18, 'min': 16500, 'due': 15, 'ins': 0},
            {'id': 'd3', 'name': 'Carro', 'type': 'loan', 'balance': b3, 'apr': 11.5, 'min': 21500, 'due': 20, 'ins': 0}]


EXTRAS_PREVIOS = [{'id': 'px1', 'debt': 'd3', 'date': '2026-08-10', 'total': 1000, 'interest': 0, 'ins': 0, 'extra': True},
                  {'id': 'px2', 'debt': 'd3', 'date': '2026-09-10', 'total': 1000, 'interest': 0, 'ins': 0, 'extra': True},
                  {'id': 'px3', 'debt': 'd3', 'date': '2026-10-10', 'total': 1000, 'interest': 0, 'ins': 0, 'extra': True}]


class _Callado(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def servir():
    h = functools.partial(_Callado, directory=APP_DIR)
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f'http://127.0.0.1:{srv.server_address[1]}/'


MONTAR = """(a)=>{loadDemo('base');S.lang=a.lang;S.theme='light';S.onboarded=true;S.toured=true;S.nameAsked=true;S.planDone=true;
  S.tips={today:true,debts:true,money:true,savings:true,progress:true};S.cur='₡';S.salary=a.salary;S.hours=a.hours;S.budget=100000;
  S.method='snowball';S.debts=a.debts;S.payments=a.payments;S.earned=[];save(true);try{applyTheme()}catch(e){}
  try{if(sheetOpen())closeSheet(true)}catch(e){}tab='today';render();window.scrollTo(0,0);return true}"""

ESTADO = """()=>({debts:S.debts.map(d=>({id:d.id,name:d.name,balance:d.balance})),
  pagos:S.payments.map(p=>({id:p.id,debt:p.debt,total:p.total,interest:p.interest,ins:p.ins,extra:p.extra===true,date:p.date,grp:p.grp,cero:p.cero})),
  earned:(S.earned||[]).slice(),hoja:sheetOpen(),tab,aviso:document.getElementById('toast').classList.contains('on'),
  orden:(()=>{try{return wiOrder().map(i=>S.debts[i].id)}catch(e){return null}})(),
  pay_toast:t('pay_toast',{hours:'\\u0001'}),confirm_extra:t('confirm_extra'),undo_confirm:t('undo_confirm',{amount:'\\u0001'}),dh_row_extra:t('dh_row_extra')})"""

HOJA = """()=>{const q=s=>document.querySelector(s),vis=e=>{if(!e)return false;const r=e.getBoundingClientRect(),cs=getComputedStyle(e);
  return r.width>0&&r.height>0&&cs.display!=='none'&&cs.visibility!=='hidden'&&!!e.closest('#sheet')&&!(e.closest('#xRestW')&&getComputedStyle(e.closest('#xRestW')).display==='none')};
  const rect=e=>{if(!e)return null;const r=e.getBoundingClientRect();return {l:r.left,r:r.right,t:r.top,b:r.bottom,w:r.width,sw:e.scrollWidth,cw:e.clientWidth}};
  const rest=q('#xRest'),lab=q('label[for=xRest]'),btn=q('#sheet [data-action="extra-confirm"]'),prev=q('#xPrev'),hint=q('#sheet p.hint'),labDebt=q('label[for=xDebt]');
  return {campo_visible:vis(rest),etiqueta:lab?lab.textContent:null,etiqueta_visible:vis(lab),
    opciones:rest?[...rest.options].map(o=>({v:o.value,t:o.textContent,sel:o.selected})):null,
    elegida_campo:rest&&rest.selectedOptions[0]?rest.selectedOptions[0].textContent:null,
    deuda:(()=>{const s=q('#xDebt');return s&&s.selectedOptions[0]?{v:s.value,t:s.selectedOptions[0].textContent}:null})(),
    boton:btn?btn.textContent.trim():null,aviso:prev?prev.textContent.trim():null,
    color_aviso:prev?getComputedStyle(prev).color:null,color_hint:hint?getComputedStyle(hint).color:null,color_etiqueta:labDebt?getComputedStyle(labDebt).color:null,
    cajita_bajo:(q('#xB .num')||{}).textContent||null,cajita_horas:(q('#xH .num')||{}).textContent||null,
    r_campo:rect(rest),r_etiqueta:rect(lab),r_boton:rect(btn),ancho:innerWidth,
    hoja_sw:(q('#sheet')||{}).scrollWidth,hoja_cw:(q('#sheet')||{}).clientWidth,doc_sw:document.documentElement.scrollWidth}}"""

GRABAR = """()=>{const e=document.getElementById('toast');const L=[];window.__T=L;const st=()=>{if(e.classList.contains('on')){const x=e.textContent;if(!L.length||L[L.length-1]!==x)L.push(x)}};st();
  new MutationObserver(st).observe(e,{attributes:true,childList:true,characterData:true,subtree:true});return true}"""


async def nueva(b, URL, errs, w, lang, debts, payments):
    ctx = await b.new_context(viewport={'width': w, 'height': H}, device_scale_factor=1, is_mobile=True, has_touch=True,
                              locale='es-CR' if lang == 'es' else 'en-US', timezone_id='America/Costa_Rica', service_workers='block', color_scheme='light')
    ctx.set_default_timeout(8000); ctx.set_default_navigation_timeout(60000)
    pg = await ctx.new_page()
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)[:300]))
    pg.on('console', lambda m: errs.append('console: ' + m.text[:300]) if m.type == 'error' and not m.location.get('url', '').endswith('/favicon.ico') else None)
    await pg.clock.set_fixed_time(RELOJ)
    await pg.goto(URL + 'index.html')
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await pg.wait_for_timeout(300)
    await pg.evaluate(MONTAR, {'lang': lang, 'debts': debts, 'payments': payments, 'salary': SALARIO, 'hours': HORAS_MES})
    await pg.wait_for_timeout(1200)
    await aviso_fuera(pg)
    return ctx, pg


async def aviso_fuera(pg):
    try:
        await pg.wait_for_function("()=>!document.getElementById('toast').classList.contains('on')", timeout=12000)
    except Exception:
        pass
    await pg.wait_for_timeout(400)


async def abrir_hoja(pg):
    await pg.click('nav [data-lg-anotar]')
    await pg.click('#sheet.open .an-fila[data-an=extra]')
    await pg.wait_for_selector('#xAmt', state='visible')
    await pg.wait_for_timeout(450)
    # 6v8.78 (P210): la hoja pregunta de dónde viene la plata y, hasta contestar, las cajitas dicen «—» y no hay aviso ni campo para lo que
    # sobra (votos «Raya hasta contestar», Wil 25 nov 02:32:33Z, y «Aviso hasta contestar», 04:44:44Z). Esta prueba mide el pago extra de
    # siempre: contesta «De otro lado» al abrir, antes de medir (como la copia de Revisión 2, 30 nov). Sin la pregunta, no hace nada.
    await pg.evaluate("()=>{const b=document.querySelector('#sheet.open #xFromSeg [data-v=otro]');if(b)b.click();}")


async def escribir(pg, monto):
    await pg.fill('#xAmt', str(monto))
    await pg.wait_for_timeout(200)
    return await pg.evaluate(HOJA)


async def elegir_deuda(pg, did):
    await pg.select_option('#xDebt', did)
    await pg.wait_for_timeout(200)
    return await pg.evaluate(HOJA)


async def elegir_campo(pg, did):
    if await pg.query_selector('#xRest'):        # en la v7.83.1 el campo no existe: se mide la hoja tal cual y las ok_ fallan solas
        await pg.select_option('#xRest', did)
    await pg.wait_for_timeout(200)
    return await pg.evaluate(HOJA)


async def confirmar(pg):
    await pg.evaluate(GRABAR)
    await pg.evaluate("()=>{const b=document.querySelector('#sheet.open #xFromSeg [data-v=otro]');if(b)b.click();}")  # 6v8.78 (P210): «De otro lado», el pago extra de siempre (K175)
    await pg.click(BTN)
    try:
        await pg.wait_for_function("()=>window.__T.length>0", timeout=4000)
    except Exception:
        pass
    await pg.wait_for_timeout(900)
    T = await pg.evaluate("()=>window.__T.slice()")
    E = await pg.evaluate(ESTADO)
    return T, E


async def abrir_historial(pg):
    """v7.111 · spec 6cb (Y): la tarjeta del historial de Progreso pasa a una fila «Historial de pagos ›» que abre la hoja de todos los pagos (shPays)."""
    await aviso_fuera(pg)
    if await pg.evaluate("()=>tab") != 'progress':
        await pg.click('#nav [data-tab="progress"]')
        await pg.wait_for_timeout(400)
    await pg.click('#paysRow [data-action="pays"]')
    await pg.wait_for_selector('#sheet #paysList', state='visible')
    await pg.wait_for_timeout(400)


async def deshacer(pg):
    """Progreso → «Historial de pagos ›» → «Deshacer el último pago» (al final de la hoja, spec 6cb: «con el mismo botón y la misma
    confirmación») → la pregunta → Sí. Devuelve (texto de la pregunta, estado después)."""
    await abrir_historial(pg)
    await pg.locator('#sheet [data-action="undo-pay"]').scroll_into_view_if_needed()
    await pg.wait_for_timeout(200)
    await pg.click('#sheet [data-action="undo-pay"]')
    await pg.wait_for_selector('#confirm.open', state='visible')
    await pg.wait_for_timeout(200)
    preg = await pg.evaluate("()=>document.getElementById('confirmText').textContent")
    await pg.click('#confirmYes')
    await pg.wait_for_timeout(700)
    return preg, await pg.evaluate(ESTADO)


async def historial(pg, pid):
    """Progreso → «Historial de pagos ›» (la hoja, spec 6cb) → la fila del pago pid → la hoja de esa deuda. Devuelve la fila marcada."""
    await abrir_historial(pg)
    sel = f'#paysList [data-action="dhist"][data-p="{pid}"]'
    if not await pg.query_selector(sel):
        return None
    await pg.click(sel)
    await pg.wait_for_selector('#sheet .dh-on', state='visible')
    await pg.wait_for_timeout(200)
    fila = await pg.evaluate("()=>{const r=document.querySelector('#sheet .dh-on');return {small:r.querySelector('.name small').textContent,amt:r.querySelector('.amt').textContent}}")
    await pg.evaluate("()=>closeSheet(true)")
    await pg.wait_for_timeout(300)
    return fila


def nombres_de(E):
    return {d['id']: d['name'] for d in E['debts']}


def saldos_de(E):
    return {d['id']: d['balance'] for d in E['debts']}


def capital(pagos):
    return sum(max(0, p['total'] - (p['interest'] or 0) - (p['ins'] or 0)) for p in pagos)


def nuevos(E0, E1):
    v = {p['id'] for p in E0['pagos']}
    return [p for p in E1['pagos'] if p['id'] not in v]


def cuadra_partes(R, n, E0, E1, rep):
    """los pagos nuevos son las partes del modelo, en orden, extra, sin intereses, de hoy, mismo grp; los saldos cuadran (con cero)."""
    N = nuevos(E0, E1)
    P = rep['partes']
    R[f'ok_{n}_cantidad_de_partes'] = len(N) == len(P)
    R[f'ok_{n}_partes_deuda_y_monto'] = [(p['debt'], cents(p['total'])) for p in N] == [(i, k) for i, k, _ in P]
    R[f'ok_{n}_partes_extra_sin_interes_hoy'] = bool(N) and all(p['extra'] and (p['interest'] or 0) == 0 and (p['ins'] or 0) == 0 and p['date'] == HOY for p in N)
    if len(P) > 1:
        R[f'ok_{n}_mismo_grp'] = bool(N) and all(isinstance(p['grp'], str) and p['grp'] and p['grp'] == N[0]['grp'] for p in N) and \
            all(p.get('grp') != N[0]['grp'] for p in E0['pagos'])
    esperados = saldos_despues(saldos_de(E0), P)
    R[f'ok_{n}_saldos_despues'] = all(abs(saldos_de(E1)[i] - esperados[i]) < 1e-6 for i in esperados)
    R[f'ok_{n}_cero_en_el_pago'] = [(p['debt'], None if p['cero'] is None else cents(p['cero'])) for p in N] == [(i, c) for i, _, c in P]
    return N


def cuadra_aviso(R, n, lang, E0, E1, T, rep):
    h = piso_horas(capital(E1['pagos'])) - piso_horas(capital(E0['pagos']))
    P = rep['partes']
    esp = E0['pay_toast'].replace('\u0001', miles(h)) if len(P) == 1 else tx(lang, 'pay_toast_n', n=len(P), hours=miles(h))
    R[f'ok_{n}_aviso_al_guardar'] = bool(T) and T[0] == esp
    return esp, h


def cuadra_deshacer(R, n, E0, E1, E2, preg, total):
    R[f'ok_{n}_deshacer_pregunta_monto_total'] = preg == E0['undo_confirm'].replace('\u0001', plata(total))
    R[f'ok_{n}_deshacer_quita_todas_las_partes'] = len(E2['pagos']) == len(E0['pagos']) and [p['id'] for p in E2['pagos']] == [p['id'] for p in E0['pagos']]
    R[f'ok_{n}_deshacer_saldos_exactos'] = all(abs(saldos_de(E2)[i] - saldos_de(E0)[i]) < 1e-6 for i in saldos_de(E0))
    R[f'ok_control_{n}_deshacer_cambio_algo'] = len(E1['pagos']) > len(E0['pagos']) and saldos_de(E1) != saldos_de(E0)


def cabe(h, k):
    W = h['ancho']
    def dentro(r):
        return bool(r) and r['w'] > 0 and r['l'] >= -0.5 and r['r'] <= W + 0.5
    return {f'ok_{k}_campo_cabe': h['campo_visible'] and dentro(h['r_campo']),
            f'ok_{k}_etiqueta_cabe': h['etiqueta_visible'] and dentro(h['r_etiqueta']),
            f'ok_{k}_boton_cabe': dentro(h['r_boton']) and h['r_boton']['sw'] <= h['r_boton']['cw'] + 1,
            f'ok_{k}_hoja_sin_desborde': (h['hoja_sw'] or 0) <= (h['hoja_cw'] or 0) + 1 and h['doc_sw'] <= W + 1}


async def caso_campo_sugerida(b, URL, errs, R, info):
    n, lang, w = 'campo_sugerida', 'es', 320
    ctx, pg = await nueva(b, URL, errs, w, lang, deudas(), [])
    E0 = await pg.evaluate(ESTADO)
    nom, sal, orden = nombres_de(E0), saldos_de(E0), E0['orden']
    R[f'ok_control_{n}_orden_del_plan_tres'] = bool(orden) and len(orden) == 3 and set(orden) == {'d1', 'd2', 'd3'}
    await abrir_hoja(pg)
    monto = 352000     # se pasa de cualquiera de las tres
    await elegir_deuda(pg, 'd1')
    h1 = await escribir(pg, monto)
    sug = lambda e: otras(e, orden, sal)[0]
    R[f'ok_control_{n}_se_pasa'] = monto > sal['d1'] + TOL and monto > sal['d2'] + TOL and monto > sal['d3'] + TOL
    R[f'ok_{n}_campo_sale'] = h1['campo_visible']
    R[f'ok_{n}_campo_etiqueta'] = h1['etiqueta'] == tx(lang, 'f_extra_rest')
    R[f'ok_{n}_sugerida_d1'] = h1['elegida_campo'] == nom[sug('d1')]
    R[f'ok_{n}_opciones_d1_en_orden'] = bool(h1['opciones']) and [o['t'] for o in h1['opciones']] == [nom[i] for i in otras('d1', orden, sal)]
    R[f'ok_{n}_boton_pasar'] = h1['boton'] == tx(lang, 'confirm_extra_pass')
    R.update(cabe(h1, n + '_320'))
    # cambiar la deuda: el campo trae la sugerida de la nueva (la persona no eligió nada en el campo)
    h2 = await elegir_deuda(pg, 'd2')
    R[f'ok_{n}_cambiar_deuda_trae_sugerida_d2'] = h2['campo_visible'] and h2['elegida_campo'] == nom[sug('d2')]
    R[f'ok_{n}_opciones_d2_en_orden'] = bool(h2['opciones']) and [o['t'] for o in h2['opciones']] == [nom[i] for i in otras('d2', orden, sal)]
    R[f'ok_control_{n}_sugeridas_distintas'] = sug('d1') != sug('d2')
    # la persona elige otra en el campo (la que no es la sugerida de d2); al cambiar a d1 esa sigue en la lista → se queda (B1)
    mia = [i for i in otras('d2', orden, sal) if i != sug('d2')][0]
    h3 = await elegir_campo(pg, mia)
    R[f'ok_{n}_eligio_otra_en_el_campo'] = h3['elegida_campo'] == nom[mia] and mia != sug('d2')
    h4 = await elegir_deuda(pg, 'd1')
    R[f'ok_{n}_la_elegida_se_queda_si_sigue_en_la_lista'] = mia in otras('d1', orden, sal) and h4['elegida_campo'] == nom[mia]
    # al cambiar a la deuda que la persona tenía en el campo, esa ya no está → vuelve a la sugerida de la nueva
    h5 = await elegir_deuda(pg, mia)
    R[f'ok_{n}_si_no_sigue_vuelve_a_la_sugerida'] = mia not in otras(mia, orden, sal) and h5['elegida_campo'] == nom[sug(mia)]
    # deja de pasarse: el campo se esconde y el botón vuelve
    h6 = await escribir(pg, 1000)
    R[f'ok_{n}_deja_de_pasarse_campo_se_esconde'] = not h6['campo_visible']
    R[f'ok_{n}_deja_de_pasarse_boton_vuelve'] = h6['boton'] == E0['confirm_extra']
    R[f'ok_{n}_deja_de_pasarse_sin_aviso'] = h6['aviso'] == ''
    info[n] = {'orden': orden, 'h1': {k: h1[k] for k in ('elegida_campo', 'opciones', 'boton', 'aviso', 'r_campo', 'r_boton', 'r_etiqueta')},
               'h2': h2['elegida_campo'], 'h3': h3['elegida_campo'], 'h4': h4['elegida_campo'], 'h5': h5['elegida_campo'], 'mia': mia, 'h6': {'boton': h6['boton'], 'aviso': h6['aviso']}}
    await pg.evaluate("()=>closeSheet(true)")
    E1 = await pg.evaluate(ESTADO)
    R[f'ok_control_{n}_nada_anotado'] = E1['pagos'] == E0['pagos']
    await ctx.close()


async def caso_justo(b, URL, errs, R, info):
    n, lang, w = 'justo', 'es', 390
    ctx, pg = await nueva(b, URL, errs, w, lang, deudas(), [])
    E0 = await pg.evaluate(ESTADO)
    sal = saldos_de(E0)
    await abrir_hoja(pg)
    await elegir_deuda(pg, 'd1')
    ha = await escribir(pg, '50000.5')
    hb = await escribir(pg, '50000.51')
    R[f'ok_{n}_saldo_mas_050_no_se_pasa'] = not ha['campo_visible'] and ha['boton'] == E0['confirm_extra']
    R[f'ok_{n}_saldo_mas_051_si_se_pasa'] = hb['campo_visible'] and hb['boton'] == tx(lang, 'confirm_extra_pass')
    h = await escribir(pg, 50000)
    R[f'ok_control_{n}_monto_es_el_saldo'] = sal['d1'] == 50000
    R[f'ok_{n}_una_parte_sin_campo'] = not h['campo_visible'] and h['boton'] == E0['confirm_extra'] and h['aviso'] == ''
    rep = reparto('d1', None, E0['orden'], sal, 50000)
    T, E1 = await confirmar(pg)
    R[f'ok_control_{n}_modelo_una_parte'] = rep['tipo'] == 'una'
    cuadra_partes(R, n, E0, E1, rep)
    esp, hrs = cuadra_aviso(R, n, lang, E0, E1, T, rep)
    R[f'ok_control_{n}_horas_esperadas_mayores_que_cero'] = horas_modelo(E0, rep) > 0
    info[n] = {'hoja': {k: h[k] for k in ('boton', 'aviso', 'campo_visible', 'cajita_bajo', 'cajita_horas')}, 'avisos': T, 'aviso_esperado': esp, 'nuevos': nuevos(E0, E1)}
    await ctx.close()


async def caso_partes(b, URL, errs, R, info, n, lang, w, monto, campo=None, previos=(), con_historial=False, con_deshacer=True, con_logros=False):
    ctx, pg = await nueva(b, URL, errs, w, lang, deudas(), list(previos))
    E0 = await pg.evaluate(ESTADO)
    nom, sal, orden = nombres_de(E0), saldos_de(E0), E0['orden']
    R[f'ok_control_{n}_estado_antes'] = E0['tab'] == 'today' and not E0['hoja'] and len(E0['pagos']) == len(previos) and \
        not any(p['date'] == HOY for p in E0['pagos']) and bool(orden) and len(orden) == 3
    await abrir_hoja(pg)
    await elegir_deuda(pg, 'd1')
    # control del rojo: un monto más grande que todo da un error en rojo (extra_over_all aquí, extra_over en la v7.83.1)
    herr = await escribir(pg, 9999999)
    h = await escribir(pg, monto)
    if campo:
        h = await elegir_campo(pg, campo)
    campo_real = campo or otras('d1', orden, sal)[0]
    rep = reparto('d1', campo_real, orden, sal, float(monto))
    R[f'ok_control_{n}_modelo_reparte'] = rep['tipo'] == 'partes' and len(rep['partes']) >= 2
    esp_aviso = aviso_esperado(lang, nom, 'd1', rep, float(monto))
    R[f'ok_{n}_campo_sale_con_la_sugerida'] = h['campo_visible'] and (h['elegida_campo'] == nom[campo_real])
    R[f'ok_{n}_campo_etiqueta'] = h['etiqueta'] == tx(lang, 'f_extra_rest')
    R[f'ok_{n}_aviso_texto'] = h['aviso'] == esp_aviso
    R[f'ok_{n}_aviso_letra_normal'] = h['color_aviso'] in (h['color_hint'], h['color_etiqueta']) and h['color_aviso'] != herr['color_aviso']
    R[f'ok_control_{n}_error_en_rojo'] = herr['aviso'] != '' and herr['color_aviso'] not in (herr['color_hint'], herr['color_etiqueta'])
    R[f'ok_{n}_boton_pasar'] = h['boton'] == tx(lang, 'confirm_extra_pass')
    suma = cents(sum(k for _, k, _ in rep['partes']))
    R[f'ok_{n}_cajita_bajo_suma_partes'] = h['cajita_bajo'] == plata(suma)
    h_cj = piso_horas(capital(E0['pagos']) + suma) - piso_horas(capital(E0['pagos']))
    R[f'ok_{n}_cajita_horas_suma_partes'] = h['cajita_horas'] is not None and h['cajita_horas'].split()[0] == miles(h_cj)
    T, E1 = await confirmar(pg)
    N = cuadra_partes(R, n, E0, E1, rep)
    esp_toast, hrs = cuadra_aviso(R, n, lang, E0, E1, T, rep)
    R[f'ok_control_{n}_horas_esperadas_mayores_que_cero'] = horas_modelo(E0, rep) > 0
    R[f'ok_{n}_hoja_cerrada_al_guardar'] = not E1['hoja']
    if con_logros:
        R[f'ok_control_{n}_tres_extras_antes'] = 'extra1' in E0['earned'] and 'extra5' not in E0['earned']
        R[f'ok_{n}_repartido_cuenta_como_un_extra'] = 'extra5' not in E1['earned']
        R[f'ok_{n}_no_gana_dos_el_mismo_dia'] = 's_double' not in E1['earned']
    fila = None
    if con_historial and len(N) >= 2:
        fila = await historial(pg, N[1]['id'])
        R[f'ok_{n}_historial_muestra_la_parte_como_extra'] = bool(fila) and fila['small'] == E0['dh_row_extra'] and fila['amt'].startswith(plata(N[1]['total']))
    info[n] = {'orden': orden, 'hoja': {k: h[k] for k in ('elegida_campo', 'opciones', 'boton', 'aviso', 'color_aviso', 'color_hint', 'cajita_bajo', 'cajita_horas')},
               'error': {'aviso': herr['aviso'], 'color': herr['color_aviso']}, 'aviso_esperado': esp_aviso, 'partes_modelo': rep['partes'],
               'nuevos': N, 'avisos': T, 'toast_esperado': esp_toast, 'saldos_despues': saldos_de(E1), 'historial': fila, 'earned_despues': E1['earned']}
    if con_deshacer and N:
        preg, E2 = await deshacer(pg)
        cuadra_deshacer(R, n, E0, E1, E2, preg, suma)
        info[n]['deshacer'] = {'pregunta': preg, 'saldos': saldos_de(E2), 'n_pagos': len(E2['pagos'])}
    elif con_deshacer:
        for k in ('deshacer_pregunta_monto_total', 'deshacer_quita_todas_las_partes', 'deshacer_saldos_exactos'):
            R[f'ok_{n}_{k}'] = False
        info[n]['deshacer'] = 'sin partes nuevas: no hay nada que deshacer'
    await ctx.close()


async def caso_mas_que_todo(b, URL, errs, R, info):
    n, lang, w = 'mas_que_todo', 'es', 390
    ctx, pg = await nueva(b, URL, errs, w, lang, deudas(), [])
    E0 = await pg.evaluate(ESTADO)
    nom, sal, orden = nombres_de(E0), saldos_de(E0), E0['orden']
    total = cents(sum(sal.values()))
    await abrir_hoja(pg)
    await elegir_deuda(pg, 'd1')
    hok = await escribir(pg, 51400)
    h = await escribir(pg, f'{total + .51:.2f}')
    rep = reparto('d1', None, orden, sal, total + .51)
    R[f'ok_control_{n}_modelo_dice_mas_que_todo'] = rep['tipo'] == 'over_all'
    R[f'ok_{n}_aviso_extra_over_all'] = h['aviso'] == tx(lang, 'extra_over_all', total=plata(total))
    R[f'ok_{n}_aviso_en_rojo'] = h['color_aviso'] not in (h['color_hint'], h['color_etiqueta']) and h['color_aviso'] != hok['color_aviso']
    await pg.evaluate(GRABAR)
    await pg.evaluate("()=>{const b=document.querySelector('#sheet.open #xFromSeg [data-v=otro]');if(b)b.click();}")  # 6v8.78 (P210): «De otro lado», el pago extra de siempre (K175)
    await pg.click(BTN)
    await pg.wait_for_timeout(700)
    E1 = await pg.evaluate(ESTADO)
    R[f'ok_{n}_no_se_anota'] = E1['pagos'] == E0['pagos'] and saldos_de(E1) == sal and E1['hoja']
    # justo todo más ₡0,50: sí se anota, las tres quedan en cero, sin parte de céntimos
    h2 = await escribir(pg, f'{total + .50:.2f}')
    rep2 = reparto('d1', None, orden, sal, total + .50)
    R[f'ok_control_{n}_modelo_reparte_todo'] = rep2['tipo'] == 'partes' and len(rep2['partes']) == 3 and cents(sum(k for _, k, _ in rep2['partes'])) == total
    R[f'ok_{n}_todo_mas_050_se_acepta'] = h2['campo_visible'] and h2['aviso'] == aviso_esperado(lang, nom, 'd1', rep2, total + .50)
    T, E2 = await confirmar(pg)
    N = cuadra_partes(R, n, E0, E2, rep2)
    R[f'ok_{n}_todas_en_cero_sin_centimos_sueltos'] = all(abs(v) < 1e-9 for v in saldos_de(E2).values()) and len(N) == 3 and all(p['total'] >= 1 for p in N)
    esp_toast, _ = cuadra_aviso(R, n, lang, E0, E2, T, rep2)
    info[n] = {'total': total, 'aviso_error': h['aviso'], 'color_error': h['color_aviso'], 'color_ok': hok['color_aviso'], 'aviso_050': h2['aviso'],
               'nuevos': N, 'avisos': T, 'toast_esperado': esp_toast, 'saldos': saldos_de(E2)}
    await ctx.close()


async def caso_una_deuda(b, URL, errs, R, info):
    n, lang, w = 'una_deuda', 'es', 320
    out = {}
    for sub, D in (('sola', deudas()[:1]), ('tres_dos_en_cero', deudas(b2=0, b3=0))):
        k = f'{n}_{sub}'
        ctx, pg = await nueva(b, URL, errs, w, lang, D, [])
        E0 = await pg.evaluate(ESTADO)
        nom, sal = nombres_de(E0), saldos_de(E0)
        await abrir_hoja(pg)
        hok = await escribir(pg, 40000)
        R[f'ok_control_{k}_una_parte_funciona'] = not hok['campo_visible'] and hok['boton'] == E0['confirm_extra'] and hok['aviso'] == ''
        h = await escribir(pg, 51400)
        rep = reparto('d1', None, E0['orden'] or ['d1'], sal, 51400)
        R[f'ok_control_{k}_modelo_dice_una_deuda'] = rep['tipo'] == 'over_one'
        R[f'ok_{k}_aviso_extra_over_one'] = h['aviso'] == tx(lang, 'extra_over_one', name=nom['d1'], balance=plata(sal['d1']))
        R[f'ok_{k}_sin_campo'] = not h['campo_visible']
        R[f'ok_{k}_aviso_en_rojo'] = h['color_aviso'] not in (h['color_hint'], h['color_etiqueta'])
        await pg.evaluate("()=>{const b=document.querySelector('#sheet.open #xFromSeg [data-v=otro]');if(b)b.click();}")  # 6v8.78 (P210): «De otro lado», el pago extra de siempre (K175)
        await pg.click(BTN)
        await pg.wait_for_timeout(600)
        E1 = await pg.evaluate(ESTADO)
        R[f'ok_{k}_no_se_anota'] = E1['pagos'] == E0['pagos'] and saldos_de(E1) == sal and E1['hoja']
        out[sub] = {'aviso': h['aviso'], 'boton': h['boton'], 'deuda': h['deuda'], 'color': h['color_aviso'], 'color_hint': h['color_hint']}
        await ctx.close()
    info[n] = out


CASOS = {
    'campo_sugerida': caso_campo_sugerida,
    'justo': caso_justo,
    'dos_partes': lambda b, U, e, R, i: caso_partes(b, U, e, R, i, 'dos_partes', 'es', 390, 51400, previos=EXTRAS_PREVIOS, con_historial=True, con_logros=True),
    'tres_partes': lambda b, U, e, R, i: caso_partes(b, U, e, R, i, 'tres_partes', 'es', 440, '171400.75'),
    'otra_en_campo': lambda b, U, e, R, i: caso_partes(b, U, e, R, i, 'otra_en_campo', 'es', 390, '470000.35', campo='d3'),
    'otra_en_campo_dos': lambda b, U, e, R, i: caso_partes(b, U, e, R, i, 'otra_en_campo_dos', 'es', 390, 51400, campo='d3', con_deshacer=False),
    'mas_que_todo': caso_mas_que_todo,
    'centimos': lambda b, U, e, R, i: caso_partes(b, U, e, R, i, 'centimos', 'es', 390, '170001.35'),
    'una_deuda': caso_una_deuda,
    'ingles': lambda b, U, e, R, i: caso_partes(b, U, e, R, i, 'ingles', 'en', 390, 51400, con_deshacer=False),
}


async def main():
    srv, URL = servir()
    R, info, errs = {}, {}, []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for k, f in CASOS.items():
            if SOLO and k != SOLO:
                continue
            e0 = len(errs)
            try:
                await f(b, URL, errs, R, info)
            except Exception as ex:
                R[f'ok_{k}_corrio'] = False
                info[k] = {'excepcion': repr(ex)[:400], **(info.get(k) or {})}
            R[f'ok_control_{k}_sin_errores_de_consola'] = len(errs) == e0
        await b.close()
    srv.shutdown()

    oks = {k: v for k, v in R.items() if k.startswith('ok_')}
    fallan = [k for k, v in oks.items() if v is not True]
    out = dict(R)
    out['errores'] = errs[:10]
    out['info'] = info
    out['app'] = APP_DIR
    out['n_ok'] = len([k for k in oks if not k.startswith('ok_control_')])
    out['n_ok_control'] = len([k for k in oks if k.startswith('ok_control_')])
    out['fallan'] = fallan
    out['_resultado'] = 'PASA' if not fallan else f'FALLA: {len(fallan)} de {len(oks)}'
    print(json.dumps(out, ensure_ascii=False, default=str, indent=1))
    assert oks and all(v is True for v in oks.values()), 'pago_extra.py falla: ' + ', '.join(fallan[:80])


if __name__ == '__main__':
    asyncio.run(main())
