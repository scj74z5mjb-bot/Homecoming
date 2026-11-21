"""_p006.py · lo que comparten las pruebas de «¿Ya pagaste?» (spec «6bo, v7.114», P006). No es una prueba.

Regla 12: lo escribió un agente que NO construye la tarjeta, desde el texto de 6bo (y de lo que 6bo cita: F1, 6ak.2, 6bh.2, 6t.4, 6l R6 a), antes
de que exista el código. De la app solo se usa lo que ya existía en la v7.114 sin P006 para LLEGAR y para LEER (S, save(), shMonth(), closeSheet,
.mp-row, #mpPay, [data-action=pay-confirm], paydays(), I18N, la bienvenida). Lo nuevo (la tarjeta, la hoja «Pagos hasta el {date}», el campo del
día de pago, S.nudge.yp/ypR/ypP/ypS, `mes` en los pagos, S.diaOk) se busca como lo dice CONTRATO.md; si no está, el caso FALLA (no explota).

Cómo se ponen y se mueven los estados:
  · el estado se escribe a mano (como pruebas/lista6l/_comun.py) y se pone en localStorage desde una página del mismo origen que no es la app;
  · reloj fijo en Costa Rica (-06:00) con pg.clock; `mover(pg, iso)` cambia el día y recarga (como cuando la persona abre la app otro día);
  · el ORÁCULO de los montos del mes siguiente (6bo.13 punto 6): en una página aparte, anotar cada fila sin pagar del mes de hoy con «Ya pagué» con la
    hoja sin tocar, mover el reloj al día 1 del mes siguiente y leer «Pagos de este mes». No se reimplementa el motor.
Usa los casos con el nombre `ctrl_…` como CONTROLES: no dependen de P006 y tienen que pasar también con la app sin tarjeta.
"""
import asyncio, datetime, json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, '..', '..', 'v764'))
from _v764 import (async_playwright, CHROME, correr_casos, hacer_nueva, vigilar, EXTRA_INIT, SOLO, resultado)  # noqa: E402,F401
from _comun import (APP, BASE, FUENTE, KEY_POR_DEFECTO, estado, deuda, pago, esperar, cerrar_hoja, cerrar_recorrido, ir)  # noqa: E402,F401
import ref_p006 as REF  # noqa: E402,F401

HOY_TIPS = {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}
MESES_ES = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'setiembre', 'octubre', 'noviembre', 'diciembre']
MESES_EN = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
ES_TEXTOS = {'yp_yes': 'Sí', 'yp_later': 'Recordame', 'yp_still': 'Todavía no'}   # spec 6bo.1 punto 3, 6bo.5 punto 3, texto 5; la hoja y el título: ver CONTRATO


def fecha(s):
    return datetime.date.fromisoformat(s)


def reloj(iso, hh='10:00'):
    return f'{iso}T{hh}:00-06:00'


def dm(d, lang='es'):
    """`date_dm` de la app (ES «20 de octubre», EN «October 20»)."""
    return f'{d.day} de {MESES_ES[d.month - 1]}' if lang == 'es' else f'{MESES_EN[d.month - 1]} {d.day}'


def money(n, cur='₡'):
    r = int(n + 0.5) if n >= 0 else -int(-n + 0.5)
    return cur + f'{r:,}'


def monto(txt):
    """Un monto en pantalla («₡12,345», «$1,234.50») → número."""
    m = re.search(r'[\d][\d,]*(?:\.\d+)?', (txt or '').replace(' ', ' '))
    return float(m.group(0).replace(',', '')) if m else None


def est(debts, payments=(), payday=30, budget=None, method='snowball', **k):
    """Estado de prueba: plan hecho, con nombre, sin recorrido, PRO apagado, sin aviso del día 1 a menos que el caso lo arme."""
    b = budget if budget is not None else sum(d['min'] for d in debts) + 40000
    e = estado(debts, payments, payday=payday, budget=b, method=method, salary=1200000, essentials=400000, hours=173,
               fund={'balance': 0, 'monthly': 0}, name='Ana', nameAsked=True, tips=dict(HOY_TIPS), toured=True, diaOk=True, planDone=True)
    e.update(k)
    return e


def D3(due1=20, due2=10, due3=25):
    """Las tres deudas de los ejemplos: Visa, Préstamo, Carro."""
    return [deuda('v', 'Visa', 'card', 300000, 25000, due1, apr=36), deuda('p', 'Préstamo', 'loan', 1200000, 60000, due2, apr=20),
            deuda('c', 'Carro', 'loan', 4000000, 90000, due3, apr=12)]


def pago_mes(id, debt, iso, total=500000, **k):
    p = pago(id, debt, iso, total, 0)
    p.update(k)
    return p


# ---------------------------------------------------------------- abrir y mover
NUEVA = [None]          # la fábrica de páginas del caso en curso (la usa el oráculo)
ORAC_CACHE = {}


async def abrir(nueva, e, iso, W=390, H=844, tema=None, hh='10:00', init=()):
    """Página nueva con el estado `e` y el reloj en `iso` (10:00 en Costa Rica). Devuelve (ctx, pg, errs)."""
    NUEVA[0] = nueva
    return await nueva(W=W, H=H, est=e, reloj=reloj(iso, hh), tema=tema, init=list(init))


async def mover(pg, iso, hh='10:00', espera=900):
    """Cambia el día y abre la app otra vez (recarga). El estado guardado se queda."""
    await pg.clock.set_system_time(reloj(iso, hh))
    await pg.reload()
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await esperar(pg, espera)
    await cerrar_recorrido(pg)


async def recargar(pg, espera=900):
    await pg.reload()
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await esperar(pg, espera)
    await cerrar_recorrido(pg)


async def hoy_de_la_app(pg):
    return await pg.evaluate("()=>{const d=new Date();return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')}")


async def estado_app(pg):
    return await pg.evaluate("()=>JSON.parse(JSON.stringify(S))")


async def nudge(pg):
    s = await estado_app(pg)
    return s.get('nudge') or {}


async def poner_estado(pg, mutar_js, arg=None):
    """Cambia S desde dentro de la página (preparar un caso: agregar pagos, apagar el recorrido…) y guarda. NO es lo que se prueba."""
    await pg.evaluate("([f,a])=>{const g=new Function('S','a',f);g(S,a);save(true)}", [mutar_js, arg])


async def agregar_pagos(pg, pagos):
    await pg.evaluate("(L)=>{L.forEach(p=>S.payments.push(p));save(true)}", pagos)


# ---------------------------------------------------------------- leer la tarjeta
JS_N = "const n=s=>String(s==null?'':s).replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim();"
JS_VIS = "const vis=e=>{const r=e.getBoundingClientRect(),q=getComputedStyle(e);return r.width>0&&r.height>0&&q.visibility!=='hidden'&&q.display!=='none'};"

LEER_TARJETA = "()=>{" + JS_N + JS_VIS + r"""
 let L='es';try{L=S.lang}catch(e){}
 const D=(typeof I18N!=='undefined'&&I18N[L])||{};
 const heads=['yp_t','yp_tU'].map(k=>D[k]).filter(Boolean).map(s=>n(String(s).replace(/<[^>]+>/g,'').split('{')[0]));
 const cards=[...document.querySelectorAll('#view .card.nudge')].filter(vis);
 for(const c of cards){
   const tx=n(c.innerText);
   if(!heads.length||!heads.some(h=>h&&tx.startsWith(h)))continue;
   const g=(r,s)=>{const e=r.querySelector(s);return e?n(e.innerText):null};
   const rows=[...c.querySelectorAll('[data-yp-row]')].map(r=>{const b=r.getBoundingClientRect(),a=r.querySelector('[data-yp-a]'),ar=a?a.getBoundingClientRect():null;
     return {id:r.getAttribute('data-yp-row'),mes:r.getAttribute('data-mes'),name:g(r,'[data-yp-n]'),date:g(r,'[data-yp-d]'),amt:g(r,'[data-yp-a]'),
             rect:[b.left,b.top,b.right,b.bottom],ar:ar?[ar.left,ar.top,ar.right,ar.bottom]:null,html:r.innerHTML.length}});
   const bs=[...c.querySelectorAll('button')].filter(vis).map(b=>n(b.innerText));
   const t=c.querySelector('[data-yp-t]')||c.querySelector('.nudge-q');
   const r=c.getBoundingClientRect();
   return {title:t?n(t.innerText):tx,text:tx,rows,buttons:bs,id:c.id||null,rect:[r.left,r.top,r.right,r.bottom],
           scrollW:document.documentElement.scrollWidth,innerW:innerWidth,overflow:c.scrollWidth>c.clientWidth+1};
 }
 return null;
}"""


async def tarjeta(pg):
    return await pg.evaluate(LEER_TARJETA)


async def tarjeta_espera(pg, ms=1500):
    """La tarjeta, esperando un poco (por si se dibuja con un retardo). None si no sale."""
    t = None
    for _ in range(max(1, ms // 300)):
        t = await tarjeta(pg)
        if t:
            return t
        await esperar(pg, 300)
    return t


async def clic_tarjeta(pg, texto):
    acciones = {'Sí': 'yp-yes', 'Yes': 'yp-yes', 'Anotar': 'yp-log', 'Log': 'yp-log',
                'Recordame': 'yp-later', 'Remind me': 'yp-later', 'Todavía no': 'yp-not', 'Not yet': 'yp-not'}
    if texto in acciones:
        loc = pg.locator(f'#view .card.nudge [data-action={acciones[texto]}]')
    else:
        loc = pg.locator('#view .card.nudge').get_by_role('button', name=texto, exact=True)
    if not await loc.count():
        return False
    await loc.first.scroll_into_view_if_needed()
    await loc.first.click()
    await esperar(pg, 700)
    return True


async def textos_app(pg, *claves):
    """Textos del diccionario en el idioma de la página (None si la clave no existe todavía)."""
    return await pg.evaluate("(ks)=>{let L='es';try{L=S.lang}catch(e){}const D=(typeof I18N!=='undefined'&&I18N[L])||{};return ks.map(k=>D[k]==null?null:String(D[k]))}", list(claves))


async def hay_tarjeta(pg):
    return (await tarjeta(pg)) is not None


# ---------------------------------------------------------------- leer hojas
LEER_HOJA = "()=>{" + JS_N + r"""
 const s=document.getElementById('sheet');if(!s||!s.classList.contains('open'))return null;
 const h=s.querySelector('h3');
 const rows=[...s.querySelectorAll('.mp-row')].map(r=>{const g=q=>{const e=r.querySelector(q);return e?n(e.innerText):null};
   return {id:r.getAttribute('data-id'),mes:r.getAttribute('data-mes'),name:g('.mp-n span'),amt:g('.amt'),done:r.classList.contains('done'),sub:g('.mp-l small'),subr:g('.mp-r small')}});
 const hero=s.querySelector('#mpHero');
 const btns=[...s.querySelectorAll('button')].map(b=>({t:n(b.innerText),a:b.getAttribute('data-action')}));
 return {title:h?n(h.innerText):null,rows,hero:hero?n(hero.innerText):null,buttons:btns,text:n(s.innerText)};
}"""


async def hoja(pg):
    return await pg.evaluate(LEER_HOJA)


async def abrir_mes(pg):
    """«Pagos de este mes» (shMonth: lo que ya existía). Devuelve lo que se lee."""
    await cerrar_hoja(pg)
    await pg.evaluate("()=>shMonth()")
    await esperar(pg, 500)
    return await hoja(pg)


async def cerrar(pg):
    await cerrar_hoja(pg)
    await esperar(pg, 300)


# ---------------------------------------------------------------- el oráculo (6bo.13 punto 6)
async def anotar_filas_sin_pagar(pg, tope=14):
    """Anota cada fila sin pagar de «Pagos de este mes» con «Ya pagué» y la hoja sin tocar. Devuelve cuántas anotó."""
    n = 0
    await pg.evaluate("()=>shMonth()")
    await esperar(pg, 500)
    for _ in range(tope):
        btn = pg.locator('#sheet #mpPay')
        if not await btn.count():
            break
        await btn.first.click()
        await esperar(pg, 450)
        conf = pg.locator('#sheet [data-action=pay-confirm]')
        if not await conf.count():
            break
        await conf.first.click()
        await esperar(pg, 700)
        si = pg.locator('#sheet [data-action=pay-all][data-v="1"]')
        if await si.count():
            await si.first.click()
            await esperar(pg, 700)
        n += 1
        if not await pg.evaluate("()=>{const s=document.getElementById('sheet');return !!s&&s.classList.contains('open')}"):
            await pg.evaluate("()=>shMonth()")
            await esperar(pg, 500)
    await cerrar(pg)
    return n


def mes_siguiente_dia1(hoy):
    y, m = (hoy.year + 1, 1) if hoy.month == 12 else (hoy.year, hoy.month + 1)
    return datetime.date(y, m, 1)


async def oraculo(nueva, e, iso, tema=None):
    """Los montos que «Pagos de este mes» pide el día 1 del mes siguiente si antes se anota cada fila sin pagar de este mes con «Ya pagué» (hoja sin
    tocar). Devuelve {debt_id: texto del monto} de las filas que salen ese día (una deuda sin fila no está) y la lista de filas en orden."""
    ctx, pg, errs = await abrir(nueva, e, iso, tema=tema)
    try:
        await anotar_filas_sin_pagar(pg)
        await mover(pg, mes_siguiente_dia1(fecha(iso)).isoformat())
        h = await abrir_mes(pg)
        filas = (h or {}).get('rows') or []
        return {r['id']: r['amt'] for r in filas}, filas, errs
    finally:
        await ctx.close()


async def filas_mes_de_hoy(pg):
    """Las filas de «Pagos de este mes» hoy: [{id, name, amt, done, sub}]."""
    h = await abrir_mes(pg)
    filas = (h or {}).get('rows') or []
    await cerrar(pg)
    return filas


# ---------------------------------------------------------------- el contexto del modelo, armado desde el estado guardado y lo que la app ya muestra
async def contexto_vivo(pg, orac=None, onb=False, wiz=False, tour=False, anotar_cerrada=False, hoy=None, nudge=None):
    """Un REF.Ctx con el estado guardado AHORA en la app (S: deudas, pagos, S.nudge, día de pago, S.demo, PRO y S.diaOk), el día de la app y las filas
    de «Pagos de este mes» de hoy (6bo.3 regla 5: lo que dice monthPayments()). `orac` = {id: texto} (el oráculo) para las filas del mes siguiente.
    `nudge`: lo que S.nudge DEBE tener según el modelo (el caso lo lleva al día con REF.tras_*); si no se pasa, se usa el de la app. Así un error de la app al
    guardar la marca no se contagia al modelo."""
    s = await estado_app(pg)
    hoy = fecha(hoy or await hoy_de_la_app(pg))
    fh = await filas_mes_de_hoy(pg)
    deudas = [{'id': d['id'], 'name': d['name'], 'due': d['due'], 'balance': d['balance'], 'onb': bool(d.get('onb'))} for d in s['debts']]   # `onb`: 6bo.3 regla 7
    aviso1 = await pg.evaluate("()=>{const e=document.getElementById('k36Card');return !!e&&e.getBoundingClientRect().height>0}")
    pro = isinstance(s.get('pro'), dict) and s['pro'].get('on') is True
    te_pagan = pro and int(s.get('payday') or 0) == 30 and s.get('diaOk') is not True
    return REF.Ctx(hoy=hoy, P=s['payday'], deudas=deudas, filas_hoy={r['id']: {'amt': r['amt'], 'done': r['done']} for r in fh}, filas_sig=dict(orac or {}),
                   nudge=dict(nudge if nudge is not None else (s.get('nudge') or {})), pagos=s.get('payments', []), onb=onb, wiz=wiz, tour=tour, demo=bool(s.get('demo')), aviso1=aviso1,
                   te_pagan=te_pagan, anotar_cerrada=anotar_cerrada)


def esperado_filas(c, forma='normal', lang='es'):
    """Las filas que la tarjeta tiene que mostrar: [(id, mes, texto de la fecha, texto del monto)] en orden de fecha."""
    return [(f['id'], f['ym'], dm(f['fecha'], lang), f['amt']) for f in REF.filas(c, forma)]


def leidas_filas(t):
    return [(r['id'], r['mes'], r['date'], r['amt']) for r in (t or {}).get('rows', [])]


async def botones_de(pg, forma):
    """Los textos de los botones que la tarjeta tiene que traer en cada forma (ES: los del spec; EN: del diccionario)."""
    s = await estado_app(pg)
    if s.get('lang') == 'en':
        y, l, st, an = await textos_app(pg, 'yp_yes', 'yp_later', 'yp_still', 'pp_add')
    else:
        y, l, st, an = ES_TEXTOS['yp_yes'], ES_TEXTOS['yp_later'], ES_TEXTOS['yp_still'], 'Anotar'
    return {'primera': [y, l], 'ultima': [y, st], 'anotar': [an]}[forma]


async def verificar(pg, orac=None, tag='', nudge=None, **flags):
    """Compara lo que la app muestra en Hoy con el modelo. Devuelve (R, c, forma, t): R trae `ok_<tag>sale` (sale o no sale como dice el modelo),
    y si sale: el título, las filas (id, mes, fecha, monto) y los botones de esa forma."""
    if orac is None:
        orac = await oraculo_si_hace_falta(NUEVA[0], pg)
    c = await contexto_vivo(pg, orac, nudge=nudge, **flags)
    forma = REF.forma_tarjeta(c)
    t = await tarjeta_espera(pg, 1500) if forma else await tarjeta(pg)
    lang = (await estado_app(pg)).get('lang', 'es')
    R = {f'ok_{tag}sale' if forma else f'ok_{tag}no_sale': (t is not None) == bool(forma)}
    R[f'info_{tag}modelo'] = forma
    if forma and t:
        esp = esperado_filas(c, 'anotar' if forma == 'anotar' else 'normal', lang)
        R[f'ok_{tag}filas'] = leidas_filas(t) == esp
        if leidas_filas(t) != esp:
            R[f'dif_{tag}filas'] = {'leidas': leidas_filas(t), 'esperadas': esp}
        bs = await botones_de(pg, forma)
        R[f'ok_{tag}botones'] = sorted(t['buttons']) == sorted(bs)
        if sorted(t['buttons']) != sorted(bs):
            R[f'dif_{tag}botones'] = {'leidos': t['buttons'], 'esperados': bs}
        q, u = (await textos_app(pg, 'yp_t', 'yp_tU'))
        tt = t['title']
        okt = False
        if lang == 'es':
            okt = tt in ('¿Ya pagaste?', f'¿Ya pagaste lo que vence hasta el {dm(REF.hasta_el(c), "es")}?')
        else:
            okt = bool(tt) and (tt == (q or '') or tt == (u or '').replace('{date}', dm(REF.hasta_el(c), 'en')))
        R[f'ok_{tag}titulo'] = okt
        if not okt:
            R[f'dif_{tag}titulo'] = tt
    return R, c, forma, t


def sin_errores(errs):
    return [x for x in errs if 'favicon' not in x]


async def estado_guardado(pg):
    """Lo que la app tiene guardado en localStorage (lo que otro teléfono de prueba recibiría igual)."""
    return json.loads(await pg.evaluate("(k)=>localStorage.getItem(k)", KEY_POR_DEFECTO))


async def oraculo_si_hace_falta(nueva, pg, iso=None):
    """El oráculo del día de la app para el estado guardado AHORA, solo si alguna fila del mes siguiente cae en la ventana."""
    iso = iso or await hoy_de_la_app(pg)
    c = await contexto_vivo(pg, hoy=iso, nudge={})
    if not REF.necesita_sig(c):
        return {}
    g = await estado_guardado(pg)
    clave = (iso, json.dumps({k: v for k, v in g.items() if k not in ('nudge', 'bkAt')}, sort_keys=True))
    if clave not in ORAC_CACHE:
        ORAC_CACHE[clave] = (await oraculo(nueva, g, iso))[0]
    return ORAC_CACHE[clave]


# ---------------------------------------------------------------- más ayudas: la hoja de «Sí», las pestañas, los dos mundos
TABS = ['today', 'debts', 'savings', 'progress']     # Hoy, Deudas, Tu plata (savings), Progreso


async def hoja_abierta(pg):
    return await pg.evaluate("()=>{const s=document.getElementById('sheet');return !!s&&s.classList.contains('open')}")


async def anotar_en_hoja_abierta(pg, tope=14, filtro_id=None):
    """Con la hoja de «Pagos hasta el {date}» abierta: anota cada fila sin pagar con «Ya pagué» (hoja sin tocar). Devuelve [(id, mes)] de lo anotado.
    `filtro_id`: anota solo hasta que esa fila (id) quede anotada (para dejar el resto)."""
    hechas = []
    for _ in range(tope):
        btn = pg.locator('#sheet #mpPay')
        if not await btn.count():
            break
        did = await btn.first.get_attribute('data-id')
        mes = await btn.first.get_attribute('data-mes')
        await btn.first.click(); await esperar(pg, 450)
        conf = pg.locator('#sheet [data-action=pay-confirm]')
        if not await conf.count():
            break
        await conf.first.click(); await esperar(pg, 800)
        si = pg.locator('#sheet [data-action=pay-all][data-v="1"]')
        if await si.count():
            await si.first.click(); await esperar(pg, 800)
        hechas.append((did, mes))
        if filtro_id is not None and did == filtro_id:
            break
        if not await hoja_abierta(pg):
            break
    return hechas


async def tocar_si(pg):
    """«Sí» en la tarjeta: devuelve lo que se lee de la hoja que abre (None si no abre)."""
    if not await clic_tarjeta(pg, 'Sí'):
        return None
    await esperar(pg, 300)
    return await hoja(pg)


def sin_fechas(s):
    """Quita fechas y días de un texto para comparar dos pantallas (el adelanto cambia solo la fecha guardada)."""
    s = re.sub(r'\b\d{1,2} de (?:%s)\b' % '|'.join(MESES_ES), 'FECHA', s)
    s = re.sub(r'\b(?:%s)\.? \d{4}\b' % '|'.join(m[:3] for m in MESES_ES + ['sept']), 'MES', s, flags=re.I)
    s = re.sub(r'\b(?:lunes|martes|miércoles|jueves|viernes|sábado|domingo) \d{1,2}\b', 'DIA', s)
    s = re.sub(r'\bpagado el \d{1,2} (?:ene|feb|mar|abr|may|jun|jul|ago|set|sept|oct|nov|dic)\.', 'FECHA', s)   # v7.115 · spec 6bt.1 (V-1): un pago de otro mes dice el mes («pagado el 30 oct.»); el adelanto del 30 oct lo muestra a propósito
    s = re.sub(r'\b(?:pagado el|toca pagar el|vence el|el) \d{1,2}\b', 'FECHA', s)
    return s


async def textos_pestanas(pg, tabs=TABS):
    out = {}
    for tb in tabs:
        await cerrar_hoja(pg)
        await ir(pg, tb)
        await pg.evaluate("()=>window.scrollTo(0,0)"); await esperar(pg, 500)
        # el clon se pone en la página (fuera de pantalla, visible para el motor): el innerText de un nodo suelto es el textContent, sin saltos de línea («primeromar. 2027»)
        out[tb] = await pg.evaluate("()=>{const e=document.getElementById('view').cloneNode(true);e.querySelectorAll('.nudge,#stkCard,.tour,[data-yp-row]').forEach(x=>x.remove());e.removeAttribute('id');e.style.cssText='position:fixed;left:-9999px;top:0;width:390px';document.body.appendChild(e);const t=e.innerText.replace(/[\\u00a0\\u202f]/g,' ');e.remove();return t}")
    await ir(pg, 'today'); await esperar(pg, 400)
    return out


def lineas_plan(texto):
    """Las líneas que hablan de cuándo terminás (ES): «Terminás todo en unos N meses», «en N meses», «mar. 2027»: los números que 6bo.7 regla 9 y F3 dicen que no se mueven."""
    L = [re.sub(r'\s+', ' ', x).strip() for x in texto.split('\n')]
    pat = re.compile(r'Terminás|\ben \d+ (?:mes|meses|año|años)|\b(?:ene|feb|mar|abr|may|jun|jul|ago|set|sep|oct|nov|dic)\.? \d{4}\b|\bunos \d+ meses|Faltan \d+ meses', re.I)
    return [x for x in L if pat.search(x)]


# ---------------------------------------------------------------- los dos mundos del adelanto (6bo.7 regla 8) y la hoja «Ya pagué»
CAMPOS_YA_PAGUE = "()=>{" + JS_N + r"""
 const v=id=>{const e=document.getElementById(id);return e?e.value:null};
 const num=id=>{const e=document.getElementById(id);const x=e&&e.querySelector('.num');return x?n(x.textContent):null};
 const sh=document.getElementById('sheet');
 return {total:v('pTotal'),interes:v('pInt'),poliza:v('pIns'),fecha:v('pDate'),bajo:num('ypB'),horas:num('ypH'),nombre:(sh&&sh.querySelector('.yp-n'))?n(sh.querySelector('.yp-n').innerText):null,
         hint:(document.getElementById('pHint')||{}).innerText||''}}"""


async def campos_ya_pague(pg):
    return await pg.evaluate(CAMPOS_YA_PAGUE)


async def anotar_capturando(pg, tope=14):
    """Como `anotar_en_hoja_abierta`, pero guarda lo que la hoja «Ya pagué» trae en cada fila al abrirse (cifra 5): monto, intereses, póliza, «Bajó la deuda», «Horas a casa»."""
    cap = []
    for _ in range(tope):
        btn = pg.locator('#sheet #mpPay')
        if not await btn.count():
            break
        await btn.first.click(); await esperar(pg, 450)
        conf = pg.locator('#sheet [data-action=pay-confirm]')
        if not await conf.count():
            break
        cap.append(await campos_ya_pague(pg))
        await conf.first.click(); await esperar(pg, 800)
        si = pg.locator('#sheet [data-action=pay-all][data-v="1"]')
        if await si.count():
            await si.first.click(); await esperar(pg, 800)
        if not await hoja_abierta(pg):
            break
    return cap


async def foto(pg):
    """Todo lo que 6bo.7 regla 8 compara entre «anotarlo el 30» y «anotarlo el 1»: saldos, pagos (sin fecha ni `mes`), «Pagos de este mes», el texto de las pestañas sin fechas y los logros."""
    s = await estado_app(pg)
    mes = await abrir_mes(pg); await cerrar(pg)
    logros = await pg.evaluate("()=>ACH.filter(a=>{try{return a.done()}catch(e){return false}}).map(a=>a.id)")
    tx = await textos_pestanas(pg)
    return {'saldos': {d['id']: d['balance'] for d in s['debts']},
            'pagos': sorted((p['debt'], p['total'], p.get('interest', 0), p.get('ins', 0), bool(p.get('extra')), p.get('all')) for p in s['payments']),
            'filas_mes': [(r['id'], r['amt'], r['done']) for r in (mes or {}).get('rows', [])],
            'logros': sorted(logros), 'textos': {k: sin_fechas(v) for k, v in tx.items()}, 'crudo': tx,
            'plan': {k: lineas_plan(v) for k, v in tx.items()}}


def diferencias(a, b, claves=('saldos', 'pagos', 'filas_mes', 'textos', 'plan')):
    out = {}
    for k in claves:
        if a[k] != b[k]:
            if k == 'textos':
                out[k] = {t: [x for x in (set(a[k][t].split('\n')) ^ set(b[k][t].split('\n')))][:6] for t in a[k] if a[k][t] != b[k][t]}
            else:
                out[k] = {'A': a[k], 'B': b[k]}
    return out
