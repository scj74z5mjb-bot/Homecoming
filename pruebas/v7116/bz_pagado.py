"""bz_pagado.py · v7.116, spec «6bz, v7.116» (14 nov): con el pago del mes ya anotado, la fila de Deudas y la de «Tus cuotas» dicen «pagado el …»
y no «toca pagar el {day}». Usa assert.

Regla 12: lo escribió un agente que NO construye el arreglo, desde el texto de 6bz.1 a 6bz.3 (y de 6bt.1 para «pagado el 28 oct.», de 6bo.6 y 6bo.7
para cómo se anota y se guarda un adelanto), antes de que exista el código. Los textos esperados están escritos a mano aquí, copiados del spec;
no se leen del diccionario de la app. De la app se usa lo que ya existía en la v7.115 para LLEGAR y LEER: «Datos de ejemplo» de Ajustes,
shMonth() (la hoja «Pagos de este mes», como las pruebas de 6bo y 6bt), .mp-pick, #mpPay, #pTotal, [data-action=pay-confirm], la tarjeta
«¿Ya pagaste?» (#ypCard, [data-action=yp-yes]), las pestañas, #dList, #cuoGroup, #cuoList, .cuo-blk y #splitCard.

Lo que se lee (la parte que cambia es la última de la línea chica, después del último « · »):
  · «Tus cuotas»: #sheet #cuoList .row-btn[data-id=…] .name small     («₡40,000 al mes · faltan 13 · pagado el 3»)
  · Deudas, v7:  #view #dList .row-btn[data-id=…] .name small        («mínimo ₡60,000 · 36% · pagado el 3»)
  · Deudas, v8:  #view .rc-ruta #dList .row-btn[data-id=…] .name small.rc-linea-chica, visible («Este mes ₡60,000 · pagado el 3», 6v8.1 fila 31)
  · una sola compra a cuotas: #view .cuo-blk .row-btn[data-id=…] .name small (6bz.2 punto 4)
  · «Cuánto va a cada deuda este mes»: #view #splitCard .wz-row[data-id=…] small (6bz.2: «la misma condición y la misma fecha»)
Las deudas se buscan por su id (k1 a k5 en los datos de ejemplo «cuotas»: k1 la tarjeta, vence el 15; k2 y k3 compras que vencen el 5; k4 el 28;
k5 el 20), nunca por el nombre (P130: los ejemplos pueden traer nombres viejos). El informe no imprime nombres.

Textos (6bz.2 y 6bt.1, a mano):
  pagado hoy, 3 nov   ES «pagado el 3»        EN «paid on the 3rd»
  adelanto del 28 oct ES «pagado el 28 oct.»  EN «paid on Oct 28»
  sin pagar           ES «toca pagar el 5»    EN «due the 5th»   (y el 15, el 20, el 28)
«El resto de la fila no cambia» (6bz.2): lo de antes del último « · » es, en «Tus cuotas», «{cuota} al mes · faltan {n}» con la cuota y el
{n} que ya da la app (minUp, cuoLeft: lo que usa la fila hoy), y en Deudas «mínimo ₡… · 36%» / «minimum ₡… · 36%». En la parada de la v8,
el prefijo aprobado es «Este mes ₡…» / «This month ₡…»; el inglés sin pagar usa «due the…» desde 6v8.11 a.

Reloj fijo: martes 3 nov 2026, 10:00 en Costa Rica, salvo donde el caso dice otro. Anchos: 320×568, 390×844, 440×956.

Casos (SOLO=caso, o varios con coma):
 Fallan con la v7.115 (6bz.3):
  pagado_<es|en>_<320|390|440>   ejemplo «cuotas», «Ya pagué» con la hoja sin tocar a k2 (cuota de ₡40,000, vence el 5) y a k1 (la tarjeta):
                                 k2 en «Tus cuotas» y k1 en Deudas dicen «pagado el 3»; k3 (también vence el 5), k4 y k5 siguen con «toca
                                 pagar»; cada fila dice lo mismo que «Cuánto va»; medidas de las dos filas pagadas.
  adelanto_<es|en>_<320|390|440> el 28 oct (te pagan el 25), con la tarjeta «¿Ya pagaste?» › «Sí» › la fila de noviembre de k2 y de k1 › «Ya pagué»;
                                 el reloj pasa al 3 nov: las dos dicen «pagado el 28 oct.» / «paid on Oct 28»; lo mismo que «Cuánto va»; medidas.
                                 (La tarjeta no sale con «Datos de ejemplo», 6bo.2 e: aquí el estado va escrito a mano, con los mismos ids y montos.)
  una_cuota_es                   una tarjeta y una sola compra a cuotas (.cuo-blk debajo de Deudas): la compra pagada dice «pagado el 3» (6bz.2 punto 4).
  faltan_anotar_es               la deuda de la bienvenida («Faltan de anotar», onb) con su fila del mes pagada dice «pagado el 3» (6bz.2 punto 4).
  completa_es                    k2 a medias el 3 nov (₡20,000) y completada el 4 nov: la fila dice «pagado el …» con la MISMA fecha que «Cuánto va».
  mes_siguiente_<es|en>          lo de pagado_, mirado en noviembre (nov_*: «pagado el 3»), y el reloj al 2 dic 2026 (dic_*): vuelven «toca pagar
                                 el 5» y «toca pagar el 15». Con la v7.115 fallan las nov_*; las dic_* pasan.
 Controles (pasan también con la v7.115; cazan un arreglo que se pasa de la raya):
  antes_<es|en>                  sin pagos del mes, todas dicen «toca pagar el {day}», como «Cuánto va».
  medias_<es|en>                 un pago a medias (k2 ₡20,000 de ₡40,000; k1 ₡30,000): siguen «toca pagar el 5» / «toca pagar el 15».

Cómo se ve fallar (medido el 14 nov 2026, Chromium 1243, con la letra del contenedor; mutantes construidos a mano sobre la app de proto/v7116-z,
sin commit; el bueno pone en cuoRow y en la fila de Deudas `x.paid ? paidOn(x.paid.date) : t('due_day',…)`, con x la fila de esa deuda en
monthPayments(), lo mismo que «Cuánto va»):
  · bueno: pasan los 21.
  · v7.115 (204a454a): fallan pagado_* (6), adelanto_* (6), una_cuota_es, faltan_anotar_es, completa_es y las nov_* de mes_siguiente_*
    (… _dice, … _no_dice_toca_pagar / _no_dice_due_on, … _igual_que_cuanto_va); pasan antes_* y medias_*.
  · solo en «Tus cuotas» (cuoRow): k1_* de pagado_* y adelanto_*, o_* de faltan_anotar_es (y nov_k1_* de mes_siguiente_*).
  · solo en Deudas (la fila de debtsBlock): k2_* de pagado_* y adelanto_*, una_cuota_es, completa_es (y nov_k2_*).
  · t('paid_on') con el día en vez de paidOn(): solo adelanto_* (k1_dice, k2_dice: «pagado el 28» / «paid on the 28th»).
  · se acuerda de la fecha y no la suelta al cambiar de mes: solo dic_k1_* y dic_k2_* de mes_siguiente_* («pagado el 3 nov.»).
  · las medidas: con un CSS de prueba (V764_INIT) que corre la línea chica 120 px a la derecha, fallan …_texto_en_pantalla, …_no_tapa_el_monto
    y …_pagina_no_se_desliza. Los renglones solo se informan (6bz.3 no pone tope; a 320 la fila de Deudas ya va en 3 o 4).

Uso (desde pruebas/):  CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v7116/bz_pagado.py [carpeta-de-la-app]   (o APP=carpeta)
Correr también con FONTCONFIG_FILE=$PWD/letra-angosta.conf. Solo Chromium; no comprobado en iPhone.
"""
import asyncio, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v7114', 'p006'))
from _p006 import (abrir, mover, est, deuda, pago_mes, esperar, cerrar_hoja, ir, correr_casos, JS_N, sin_errores, hoja_abierta)  # noqa: E402
from _v764 import cargar_ejemplo  # noqa: E402

HOY = '2026-11-03'
TAM = {320: (320, 568), 390: (390, 844), 440: (440, 956)}
DIA = {5: {'es': 'toca pagar el 5', 'en': 'due the 5th'}, 15: {'es': 'toca pagar el 15', 'en': 'due the 15th'},
       20: {'es': 'toca pagar el 20', 'en': 'due the 20th'}, 28: {'es': 'toca pagar el 28', 'en': 'due the 28th'}}
PAGADO = {'hoy': {'es': 'pagado el 3', 'en': 'paid on the 3rd'}, 'adelanto': {'es': 'pagado el 28 oct.', 'en': 'paid on Oct 28'}}
NO_DICE = {'es': 'toca pagar', 'en': 'due'}
DUE = {'k1': 15, 'k2': 5, 'k3': 5, 'k4': 28, 'k5': 20}
CUOTAS = ['k2', 'k3', 'k4', 'k5']


# ---------------------------------------------------------------- estados
def inicio(lang):
    """Una persona con su plan hecho; de aquí carga «Datos de ejemplo» › «Compras a cuotas» desde Ajustes."""
    return est([deuda('a', 'Una deuda', 'card', 100000, 10000, 10, apr=30)], payday=30, budget=10000, lang=lang)


def cinco(lang, payday=25):
    """Los montos y los ids del ejemplo «cuotas», con nombres que no son marcas, escrito a mano (para el adelanto: la tarjeta «¿Ya pagaste?» no sale
    con «Datos de ejemplo»). Saldos de HOY (28 oct), con octubre ya anotado en k1, k2, k3 y k5; k4 vence el 28 y está en la ventana."""
    ds = [deuda('k1', 'Tarjeta', 'card', 1200000, 60000, 15, apr=36), deuda('k2', 'Celular', 'cuotas', 520000, 40000, 5),
          deuda('k3', 'Refri', 'cuotas', 385000, 35000, 5), deuda('k4', 'Zapatos', 'cuotas', 15000, 15000, 28),
          deuda('k5', 'Lentes', 'cuotas', 175000, 25000, 20)]
    pagos = [pago_mes('o2', 'k2', '2026-10-05', 40000), pago_mes('o3', 'k3', '2026-10-05', 35000),
             pago_mes('o1', 'k1', '2026-10-15', 100000, interest=37000), pago_mes('o5', 'k5', '2026-10-20', 25000)]
    return est(ds, pagos, payday=payday, budget=195000, lang=lang)


# ---------------------------------------------------------------- anotar con «Ya pagué»
async def anotar(pg, did, monto=None):
    """«Pagos de este mes» › tocar la fila › «Ya pagué» › (monto) › «Anotar el pago». Con monto, a medias: si pregunta «¿Pagaste todo?», «No».
    Devuelve lo que pasó."""
    await cerrar_hoja(pg)
    await pg.evaluate("()=>shMonth()"); await esperar(pg, 500)
    pick = pg.locator(f'#sheet .mp-row[data-id="{did}"] .mp-pick')
    if not await pick.count():
        return {'ok': False, 'por': 'sin fila en «Pagos de este mes»'}
    if not await pick.first.is_disabled() and await pick.first.get_attribute('aria-pressed') != 'true':
        await pick.first.click(position={'x': 6, 'y': 6}); await esperar(pg, 350)   # en una esquina: en el centro está «›» (mp-open) de nombres cortos
    b = pg.locator('#sheet #mpPay')
    if not await b.count() or await b.first.get_attribute('data-id') != did:
        return {'ok': False, 'por': '«Ya pagué» no es de esa fila'}
    return await _hoja_pago(pg, b, monto)


async def _hoja_pago(pg, b, monto):
    fila = await b.first.get_attribute('data-amount')
    await b.first.click(); await esperar(pg, 500)
    if not await pg.locator('#sheet #pTotal').count():
        return {'ok': False, 'por': 'no abrió la hoja del pago'}
    if monto is not None:
        await pg.fill('#sheet #pTotal', str(monto)); await esperar(pg, 250)
    await pg.locator('#sheet [data-action=pay-confirm]').first.click(); await esperar(pg, 800)
    pa = pg.locator('#sheet [data-action=pay-all]')
    pregunto = await pa.count() > 0
    if pregunto:
        await pg.locator(f'#sheet [data-action=pay-all][data-v="{0 if monto is not None else 1}"]').first.click(); await esperar(pg, 800)
    await cerrar_hoja(pg)
    return {'ok': True, 'monto_de_la_fila': fila, 'anotado': monto if monto is not None else fila, 'pregunto_pagaste_todo': pregunto}


async def adelantar(pg, ids):
    """Hoy: la tarjeta «¿Ya pagaste?» › «Sí» › en «Pagos hasta el…», la fila del mes siguiente de cada id › «Ya pagué» con la hoja sin tocar."""
    R = {}
    si = pg.locator('#view #ypCard [data-action=yp-yes]')
    for _ in range(6):
        if await si.count():
            break
        await esperar(pg, 300)
    R['sale_la_tarjeta'] = await si.count() > 0
    if not R['sale_la_tarjeta']:
        return R
    await si.first.click(); await esperar(pg, 800)
    R['anotados'] = []
    for did in ids:
        if not await hoja_abierta(pg):
            await pg.evaluate("()=>shYp()"); await esperar(pg, 500)   # la misma hoja (6bo.6): si se cerró sola después del pago anterior
        pick = pg.locator(f'#sheet .mp-row[data-id="{did}"][data-mes="2026-11"] .mp-pick')
        if not await pick.count():
            R['anotados'].append({did: 'sin fila de noviembre'}); continue
        if not await pick.first.is_disabled() and await pick.first.get_attribute('aria-pressed') != 'true':
            await pick.first.click(position={'x': 6, 'y': 6}); await esperar(pg, 350)   # en una esquina: en el centro está «›» (mp-open) de nombres cortos
        b = pg.locator('#sheet #mpPay')
        if not await b.count() or await b.first.get_attribute('data-id') != did or await b.first.get_attribute('data-mes') != '2026-11':
            R['anotados'].append({did: '«Ya pagué» no es de esa fila'}); continue
        r = await _hoja_pago(pg, b, None)
        R['anotados'].append({did: r})
    await cerrar_hoja(pg)
    s = await pg.evaluate("()=>S.payments.filter(p=>p.mes).map(p=>({debt:p.debt,date:p.date,mes:p.mes}))")
    R['guardados_con_mes'] = s
    R['ok'] = sorted(x['debt'] for x in s) == sorted(ids) and all(x['date'] == '2026-10-28' and x['mes'] == '2026-11' for x in s)
    return R


# ---------------------------------------------------------------- leer
LEER = "(a)=>{" + JS_N + r"""
 const row=document.querySelector(a.sel);if(!row)return null;row.scrollIntoView({block:'center'});
 const sm=row.querySelector(a.st),am=row.querySelector(a.sa);if(!sm)return {falta:true};
 const cajas=e=>{const r=document.createRange();r.selectNodeContents(e);return [...r.getClientRects()].filter(q=>q.width>0&&q.height>0).map(q=>[q.left,q.top,q.right,q.bottom])};
 const R=e=>{const q=e.getBoundingClientRect();return [q.left,q.top,q.right,q.bottom]};
 const T=cajas(sm),A=am?cajas(am):[],q=getComputedStyle(sm),tops=[];T.forEach(c=>{if(!tops.some(t=>Math.abs(t-c[1])<3))tops.push(c[1])});
 const sh=row.closest('#sheet');
 return {texto:n(sm.innerText),monto:am?n(am.innerText):null,T,A,fila:R(row),renglones:tops.length,W:innerWidth,hoja:sh?R(sh):null,camino:!!row.closest('.rc-ruta'),
   cortado:sm.scrollWidth>sm.clientWidth+1,se_ve:q.visibility!=='hidden'&&q.display!=='none'&&parseFloat(q.opacity)>0&&T.length>0,
   pagina_se_desliza:document.documentElement.scrollWidth>innerWidth+1};
}"""
DONDE = {
    'deudas': ('#view #dList .row-btn[data-id="{id}"]', '.name small', '.amt'),
    'camino': ('#view .rc-ruta #dList .row-btn[data-id="{id}"]', '.name small.rc-linea-chica', '.amt'),
    'una': ('#view .cuo-blk .row-btn[data-id="{id}"]', '.name small', '.amt'),
    'cuotas': ('#sheet #cuoList .row-btn[data-id="{id}"]', '.name small', '.amt'),
    'cuanto': ('#view #splitCard .wz-row[data-id="{id}"]', 'small', 'strong'),
}


async def leer(pg, donde, did):
    if donde == 'deudas' and await pg.locator('#view .rc-ruta').count():
        donde = 'camino'
    s, st, sa = DONDE[donde]
    return await pg.evaluate(LEER, {'sel': s.replace('{id}', did), 'st': st, 'sa': sa})


def partes(texto):
    """(lo de antes, la última parte) de la línea chica."""
    if texto is None:
        return None, None
    L = texto.split(' · ')
    return ' · '.join(L[:-1]), L[-1]


def partes_visibles(m, ultima):
    """En la parada v8 el «·» se oculta cuando la parte siguiente baja de renglón (K101)."""
    texto = (m or {}).get('texto')
    if m and m.get('camino') and texto and texto.endswith(ultima):
        resto = texto[:-len(ultima)].strip()
        if resto.endswith('·'):
            resto = resto[:-1].strip()
        return resto, ultima
    return partes(texto)


async def deudas(pg):
    await cerrar_hoja(pg)
    await ir(pg, 'debts')
    await pg.evaluate("()=>window.scrollTo(0,0)"); await esperar(pg, 400)


async def abrir_cuotas(pg):
    """Deudas › «Tus cuotas ›» (la puerta #cuoGroup). True si abrió la hoja."""
    await deudas(pg)
    g = pg.locator('#view #cuoGroup')
    if not await g.count():
        return False
    await g.first.scroll_into_view_if_needed(); await g.first.click(); await esperar(pg, 700)
    return await pg.locator('#sheet #cuoList').count() > 0


async def resto_esperado(pg, did, lang):
    """Lo de antes de la última parte, como lo arma la fila hoy (las funciones que ya usa la v7.115: minUp, cuoLeft, money)."""
    return await pg.evaluate("(id)=>{" + JS_N + "const d=S.debts.find(x=>x.id===id);if(!d)return null;"
                             "if(d.type==='cuotas')return n(t('cuo_row',{cuota:money(minUp(d)),n:cuoLeft(d)}));return null}", did)


def ok_resto_tarjeta(resto, lang):
    import re
    pat = r'^mínimo ₡[\d,]+ · 36%$' if lang == 'es' else r'^minimum ₡[\d,]+ · 36%$'
    return bool(resto) and re.match(pat, resto) is not None


def se_tocan(a, b, h=0.5):
    return a[0] < b[2] - h and b[0] < a[2] - h and a[1] < b[3] - h and b[1] < a[3] - h


def medidas(R, m, pre):
    """6bz.3: a 320, 390 y 440 px la fila no se sale de la pantalla ni tapa el monto."""
    if not m or m.get('falta'):
        R[f'ok_{pre}_medible'] = False
        return
    W = m['W']
    lim_d = min(W, m['hoja'][2] if m['hoja'] else W, m['fila'][2]) + 0.5
    lim_i = max(0, m['hoja'][0] if m['hoja'] else 0, m['fila'][0]) - 0.5
    R[f'ok_{pre}_se_ve'] = m['se_ve'] and len(m['A']) > 0
    R[f'ok_{pre}_texto_en_pantalla'] = all(c[0] >= lim_i and c[2] <= lim_d for c in m['T']) and not m['cortado']
    R[f'ok_{pre}_monto_en_pantalla'] = all(c[0] >= lim_i and c[2] <= lim_d for c in m['A'])
    R[f'ok_{pre}_no_tapa_el_monto'] = not any(se_tocan(t, a) for t in m['T'] for a in m['A'])
    # los renglones solo se informan: 6bz.3 no pone tope (a 320, en la v7.115, la fila de Deudas ya iba en 4 renglones con «toca pagar el 15»)
    R[f'ok_{pre}_pagina_no_se_desliza'] = not m['pagina_se_desliza']
    R[f'info_{pre}_medidas'] = {'renglones': m['renglones'], 'ancho': W,
                                'texto_der': round(max(c[2] for c in m['T']), 1) if m['T'] else None,
                                'monto_izq': round(min(c[0] for c in m['A']), 1) if m['A'] else None}


async def revisar(pg, R, lang, espera, medir=(), tag=''):
    """espera = {id: texto de la última parte}. Lee cada fila donde está (k1 en Deudas, k2–k5 en «Tus cuotas»), y la de «Cuánto va»."""
    cuanto, propia = {}, {}
    await deudas(pg)
    R[f'ok_{tag}cuanto_va_sale'] = await pg.locator('#view #splitCard').count() > 0
    for did in espera:
        cuanto[did] = await leer(pg, 'cuanto', did)
    for did in [d for d in espera if d not in CUOTAS]:
        propia[did] = (await leer(pg, 'deudas', did), 'deudas')
    if [d for d in espera if d in CUOTAS]:
        R[f'ok_{tag}abre_tus_cuotas'] = await abrir_cuotas(pg)
        for did in [d for d in espera if d in CUOTAS]:
            propia[did] = (await leer(pg, 'cuotas', did), 'cuotas')
    for did, want in espera.items():
        m, donde = propia[did]
        pre = f'{tag}{did}'
        R[f'ok_{pre}_fila_esta'] = bool(m) and not m.get('falta')
        if not R[f'ok_{pre}_fila_esta']:
            continue
        resto, ult = partes_visibles(m, want)
        R[f'info_{pre}'] = {'donde': donde, 'dice': m['texto'], 'spec': want, 'monto': m['monto']}
        R[f'ok_{pre}_dice'] = ult == want
        if want.startswith(('pagado', 'paid')):
            R[f'ok_{pre}_no_dice_{NO_DICE[lang].replace(" ", "_")}'] = NO_DICE[lang] not in m['texto']
        c = cuanto.get(did)
        if did in CUOTAS:
            r0 = await resto_esperado(pg, did, lang)
            R[f'ok_{pre}_resto_igual'] = resto == r0
            if resto != r0:
                R[f'dif_{pre}_resto'] = {'lee': resto, 'espera': r0}
        elif m.get('camino'):
            resto_cu = partes(c['texto'])[0] if c and not c.get('falta') else None
            # spec 6v8.80 (punto 5, 24 nov): la fila del camino ya no trae la suma («mínimo ₡X + ₡Y», «cuota … + …», «… + …») ni la palabra sola
            # («mínimo», «cuota»); «Cuánto va a cada deuda este mes» (escondido) sí. El resto se compara sin ese pedazo
            if resto_cu:
                import re
                suma = re.compile(r'^((mínimo|cuota|minimum|installment) )?[₡$][\d,.]+ \+ [₡$][\d,.]+$|^(mínimo|cuota|minimum|installment)$')
                resto_cu = ' · '.join(x for x in resto_cu.split(' · ') if not suma.match(x.strip()))
            esperado = None if not c or resto_cu is None else ('Este mes' if lang == 'es' else 'This month') + ' ' + c['monto'] + ((' ' + resto_cu) if resto_cu else '')
            R[f'ok_{pre}_resto_igual'] = resto == esperado
            if resto != esperado:
                R[f'dif_{pre}_resto'] = {'lee': resto, 'espera': esperado}
        else:
            R[f'ok_{pre}_resto_igual'] = ok_resto_tarjeta(resto, lang)
        cu = partes(c['texto'])[1] if c and not c.get('falta') else None
        R[f'ok_{pre}_igual_que_cuanto_va'] = cu is not None and cu == ult
        if cu != ult:
            R[f'dif_{pre}_cuanto_va'] = {'fila': ult, 'cuanto_va': cu}
        if did in medir:
            if donde == 'deudas':
                await cerrar_hoja(pg); await deudas(pg)
            elif not await pg.locator('#sheet #cuoList').count():
                await abrir_cuotas(pg)
            medidas(R, await leer(pg, donde, did), pre)
    await cerrar_hoja(pg)


async def ejemplo(nueva, lang, W=390, hoy=HOY):
    ctx, pg, errs = await abrir(nueva, inicio(lang), hoy, W=W, H=TAM[W][1])
    await cargar_ejemplo(pg, 'cuotas')
    ok = await pg.evaluate("()=>S.demo==='cuotas'&&['k1','k2','k3','k4','k5'].every(i=>S.debts.some(d=>d.id===i))")
    return ctx, pg, errs, ok


def todos(lang, pagados, cual='hoy'):
    return {d: (PAGADO[cual][lang] if d in pagados else DIA[DUE[d]][lang]) for d in ['k1', 'k2', 'k3', 'k4', 'k5']}


# ---------------------------------------------------------------- casos
def caso_antes(lang):
    async def f(nueva):
        R = {}
        ctx, pg, errs, R['ok_ejemplo'] = await ejemplo(nueva, lang)
        try:
            await revisar(pg, R, lang, todos(lang, []))
            R['errores'] = sin_errores(errs)
        finally:
            await ctx.close()
        return R
    return f


def caso_pagado(lang, W, siguiente=False):
    async def f(nueva):
        R = {}
        ctx, pg, errs, R['ok_ejemplo'] = await ejemplo(nueva, lang, W)
        try:
            a2 = await anotar(pg, 'k2'); a1 = await anotar(pg, 'k1')
            R['info_anotado'] = {'k2': a2, 'k1': a1}
            R['ok_anotado'] = a2.get('ok') and a1.get('ok') and a2.get('monto_de_la_fila') == '40000'
            if siguiente:   # primero se miran en noviembre (como una persona que anota y mira), después el reloj pasa al 2 dic y se abre la app otra vez
                await revisar(pg, R, lang, todos(lang, ['k1', 'k2']), tag='nov_')
                await mover(pg, '2026-12-02')
                await revisar(pg, R, lang, todos(lang, []), tag='dic_')
            else:
                await revisar(pg, R, lang, todos(lang, ['k1', 'k2']), medir=('k1', 'k2'))
            R['errores'] = sin_errores(errs)
        finally:
            await ctx.close()
        return R
    return f


def caso_medias(lang):
    async def f(nueva):
        R = {}
        ctx, pg, errs, R['ok_ejemplo'] = await ejemplo(nueva, lang)
        try:
            a2 = await anotar(pg, 'k2', 20000); a1 = await anotar(pg, 'k1', 30000)
            R['info_anotado'] = {'k2': a2, 'k1': a1}
            R['ok_anotado'] = a2.get('ok') and a1.get('ok')
            R['ok_quedan_a_medias'] = await pg.evaluate("()=>{const m=monthPayments();return ['k1','k2'].every(i=>{const x=m.find(y=>y.d.id===i);return x&&!x.paid&&x.part>0})}")
            await revisar(pg, R, lang, todos(lang, []))
            R['errores'] = sin_errores(errs)
        finally:
            await ctx.close()
        return R
    return f


def caso_completa(inverso=False):
    async def f(nueva):
        R = {}
        ctx, pg, errs, R['ok_ejemplo'] = await ejemplo(nueva, 'es')
        dias = (4, 3) if inverso else (3, 4)
        esperado = f'pagado el {dias[0]}'   # 116-Q43: el primer pago de la lista, no la menor fecha ni el último
        try:
            if dias[0] != 3:
                await mover(pg, f'2026-11-{dias[0]:02}')
            a = await anotar(pg, 'k2', 20000)
            await mover(pg, f'2026-11-{dias[1]:02}')
            b = await anotar(pg, 'k2')
            R['info_anotado'] = {f'{dias[0]} nov': a, f'{dias[1]} nov': b}
            R['ok_anotado'] = a.get('ok') and b.get('ok') and b.get('monto_de_la_fila') == '20000'
            orden = await pg.evaluate("()=>S.payments.filter(p=>p.debt==='k2'&&p.date.startsWith('2026-11')).map(p=>p.date)")
            R['ok_orden_de_la_lista'] = orden == [f'2026-11-{dias[0]:02}', f'2026-11-{dias[1]:02}']
            await deudas(pg)
            c = await leer(pg, 'cuanto', 'k2')
            cu = partes((c or {}).get('texto'))[1]
            R['info_cuanto_va'] = cu
            R['ok_cuanto_va_dice_el_primer_pago'] = cu == esperado
            await revisar(pg, R, 'es', {'k2': esperado, 'k3': DIA[5]['es']})
            R['errores'] = sin_errores(errs)
        finally:
            await ctx.close()
        return R
    return f


def caso_adelanto(lang, W):
    async def f(nueva):
        R = {}
        ctx, pg, errs = await abrir(nueva, cinco(lang), '2026-10-28', W=W, H=TAM[W][1])
        try:
            A = await adelantar(pg, ['k2', 'k1'])
            R['info_adelanto'] = A
            R['ok_adelanto_anotado'] = bool(A.get('ok'))
            await mover(pg, HOY)
            esp = todos(lang, ['k1', 'k2'], 'adelanto')
            await revisar(pg, R, lang, {k: esp[k] for k in ('k1', 'k2', 'k3', 'k5')}, medir=('k1', 'k2'))
            R['errores'] = sin_errores(errs)
        finally:
            await ctx.close()
        return R
    return f


def caso_una_cuota():
    async def f(nueva):
        R = {}
        e = est([deuda('k1', 'Tarjeta', 'card', 1200000, 60000, 15, apr=36), deuda('k2', 'Celular', 'cuotas', 560000, 40000, 5)], payday=30, budget=120000)
        ctx, pg, errs = await abrir(nueva, e, HOY)
        try:
            a = await anotar(pg, 'k2')
            R['info_anotado'] = a
            R['ok_anotado'] = a.get('ok')
            await deudas(pg)
            R['ok_hay_una_sola_compra_debajo'] = await pg.locator('#view .cuo-blk .row-btn[data-id="k2"]').count() == 1
            m = await leer(pg, 'una', 'k2')
            c = await leer(pg, 'cuanto', 'k2')
            resto, ult = partes((m or {}).get('texto'))
            R['info_k2'] = {'dice': (m or {}).get('texto'), 'spec': PAGADO['hoy']['es']}
            R['ok_k2_dice'] = ult == PAGADO['hoy']['es']
            R['ok_k2_no_dice_toca_pagar'] = bool(m) and 'toca pagar' not in (m.get('texto') or '')
            R['ok_k2_resto_igual'] = resto == await resto_esperado(pg, 'k2', 'es')
            R['ok_k2_igual_que_cuanto_va'] = bool(c) and partes(c.get('texto'))[1] == ult
            m1 = await leer(pg, 'deudas', 'k1')
            R['ok_k1_sigue_toca_pagar'] = partes_visibles(m1, DIA[15]['es'])[1] == DIA[15]['es']
            R['errores'] = sin_errores(errs)
        finally:
            await ctx.close()
        return R
    return f


def caso_faltan_anotar():
    async def f(nueva):
        R = {}
        # la forma que guarda la app (dropOnb): o0 = el total de la bienvenida, m0 su pago, p0 lo pagado antes; b0 = lo que tenía la deuda tuya al anotarla.
        # Faltan 2,000,000 − 1,200,000 = 800,000, con el pago en proporción (50,000 × 0.4 = 20,000)
        e = est([deuda('o', 'Faltan de anotar', 'card', 800000, 20000, 12, apr=30, onb=True, o0=2000000, m0=50000, p0=0),
                 deuda('k1', 'Tarjeta', 'card', 1200000, 60000, 15, apr=36, b0=1200000)], payday=30, budget=100000)
        ctx, pg, errs = await abrir(nueva, e, HOY)
        try:
            a = await anotar(pg, 'o')
            R['info_anotado'] = a
            R['ok_anotado'] = a.get('ok')
            R['ok_la_de_la_bienvenida_sigue'] = await pg.evaluate("()=>S.debts.some(d=>d.id==='o'&&d.onb===true&&d.balance>0)")
            await deudas(pg)
            m = await leer(pg, 'deudas', 'o')
            c = await leer(pg, 'cuanto', 'o')
            ult = partes_visibles(m, PAGADO['hoy']['es'])[1]
            R['info_o'] = {'dice': (m or {}).get('texto'), 'spec': PAGADO['hoy']['es']}
            R['ok_o_dice'] = ult == PAGADO['hoy']['es']
            R['ok_o_no_dice_toca_pagar'] = bool(m) and 'toca pagar' not in (m.get('texto') or '')
            R['ok_o_igual_que_cuanto_va'] = bool(c) and partes(c.get('texto'))[1] == ult
            m1 = await leer(pg, 'deudas', 'k1')
            R['ok_k1_sigue_toca_pagar'] = partes_visibles(m1, DIA[15]['es'])[1] == DIA[15]['es']
            R['errores'] = sin_errores(errs)
        finally:
            await ctx.close()
        return R
    return f


CASOS = []
for _l in ('es', 'en'):
    for _w in (320, 390, 440):
        CASOS.append((f'pagado_{_l}_{_w}', caso_pagado(_l, _w)))
for _l in ('es', 'en'):
    for _w in (320, 390, 440):
        CASOS.append((f'adelanto_{_l}_{_w}', caso_adelanto(_l, _w)))
CASOS.append(('una_cuota_es', caso_una_cuota()))
CASOS.append(('faltan_anotar_es', caso_faltan_anotar()))
CASOS.append(('completa_es', caso_completa()))
CASOS.append(('completa_inverso_es', caso_completa(True)))
for _l in ('es', 'en'):
    CASOS.append((f'antes_{_l}', caso_antes(_l)))
    CASOS.append((f'medias_{_l}', caso_medias(_l)))
    CASOS.append((f'mes_siguiente_{_l}', caso_pagado(_l, 390, siguiente=True)))

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'bz_pagado'))
