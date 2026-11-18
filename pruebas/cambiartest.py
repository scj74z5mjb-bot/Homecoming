#!/usr/bin/env python3
# Prueba de «Cambiar» en el último paso de Armá tu plan (spec 6l, sección L).
# spec 6l N (Wilmer, 3 oct): «Cambiar» de «Lo de más» ya NO lleva al paso 2 con «Volver a tu plan»: el monto se vuelve un campo vacío AHÍ MISMO, en el paso 5;
# se guarda con Intro, «Listo» del teclado o al salir del campo; vacío deja lo que había; Escape no cambia; el paso no cambia. Los casos c01–c04, c08, c10, c13, c16, c17,
# c22 y c28 se actualizaron a eso (comentario «6l N»); c30 espera el nombre cortado en 40 (tope de 6l N). Casos nuevos: c34 en adelante (campo, 320/390, logo).
# Escrita SOLO desde el spec y desde lo que se ve en pantalla (sin leer el diff ni los comentarios del código nuevo).
#
# Los casos c33 en adelante salen de la revisión adversarial del 2 oct (un hallazgo cada uno; falla con 87795a1 y pasa con e65c630):
#   c33  (L1) en el paso 5, tocar la única deuda → «Quitar»: «‹ Atrás», el atrás del navegador y recargar dejan salir de Armá tu plan
#        (llegan al paso 0 con «Ahora no»), sin dibujar la pantalla muchas veces seguidas. c32 prueba lo que el spec pide antes (punto 5).
#
# Uso:   CHROME=/ruta/al/chrome python cambiartest.py [carpeta-de-la-app]      (o APP=carpeta)
#        SOLO=c03 python cambiartest.py        corre los casos cuyo nombre empieza así (varios: SOLO=c01,c05)
# La carpeta se sirve con http.server en un puerto libre (el atrás del navegador necesita http, no file://).
# Sin argumento ni APP: ../app de este repo.
#
# Qué hace con la app (nada de esto cambia archivos del repo):
#   · clics reales en todo lo que el spec nombra (Cambiar, la fila, Guardar cambios, Cancelar, Atrás, Volver a tu plan);
#   · el reloj va fijo (2026-10-02 10:00 -06:00) para que las fechas del plan no se muevan;
#   · el service worker se bloquea (no tiene que ver con esto y deja un caché entre casos).
# Funciones internas que SÍ se llaman, solo para preparar (cada una dice por qué):
#   · onbData / onbStep / render(): saltarse las 5 pantallas de la bienvenida con datos fijos;
#   · S.tips: que los consejos de cada pestaña no tapen el clic siguiente;
#   · S.lang='en' NO se usa: el idioma se cambia con el botón de Ajustes;
#   · I18N: solo se LEE, para comprobar la paridad ES/EN del texto nuevo;
#   · S.debts / S.budget / S.method: solo se LEEN después de «Empezar mi plan», para ver qué quedó guardado.
# Lo que se mira en pantalla (no en variables): en qué paso está (por los botones y campos que hay), el recibo,
# la lista «Este mes pagás», el texto del botón y el error.
import os, sys, re, json, asyncio, threading, http.server, functools, traceback
from playwright.async_api import async_playwright
V8_ENTRAR = "(async()=>{const q=s=>document.querySelector(s),s=q('#view>section.th');if(!s){q('[data-action=onb-finish]').click();return}const g=s.querySelector('[data-action=th-sig]'),f=c=>new Promise(r=>{const k=()=>c()?r():requestAnimationFrame(k);k()});g.click();g.click();await f(()=>__v8Th().prog>=1);s.querySelector('[data-action=onb-finish]').click();await f(()=>!__v8Th().saliendo&&!q('#view>section.onb-reveal'))})()"  # v8 · spec 6v8.1 fila 29: «Tus horas» en dos páginas; «Siguiente» dos veces (deja la cifra y pasa), «Entrar» y la salida hasta Hoy; sin la v8, el clic de antes

HERE = os.path.dirname(os.path.abspath(__file__))
CHROME = os.environ.get('CHROME') or '/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
SOLO = [x for x in (os.environ.get('SOLO') or '').split(',') if x]
CLOCK = '2026-10-02T10:00:00-06:00'


def carpeta_app():
    a = (sys.argv[1] if len(sys.argv) > 1 else None) or os.environ.get('APP') or os.path.join(HERE, '..', 'app')   # sin argumento ni APP: la app de este repo
    a = os.path.abspath(a)
    if a.endswith('.html'):
        a = os.path.dirname(a)
    assert os.path.exists(os.path.join(a, 'index.html')), 'no hay index.html en ' + a
    return a


def servir(carpeta):
    class H(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
        def end_headers(self):
            self.send_header('Cache-Control', 'no-store')
            super().end_headers()
    s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=carpeta))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s, 'http://127.0.0.1:%d/index.html' % s.server_port


def dig(s):
    return int(re.sub(r'[^\d]', '', s or '') or 0)


class Fallo(AssertionError):
    pass


def ok(cond, msg, **ctx):
    if not cond:
        raise Fallo(msg + ((' · ' + json.dumps(ctx, ensure_ascii=False, default=str)) if ctx else ''))


# --- lo que se lee de la pantalla ---------------------------------------------------------------------------
# El paso sale de lo que hay en pantalla: 5 = «Empezar mi plan», 4 = elegir camino, 3 = ahorro, 2 = pago, 1 = deudas, 0 = inicio.
PASO_JS = '''()=>{const v=document.getElementById('view');if(!v||!v.querySelector('.wiz'))return null;const q=s=>!!v.querySelector(s);
 if(q('[data-action=wiz-finish]'))return 5;if(q('[data-action=wiz-choose]'))return 4;if(q('#wFund'))return 3;if(q('#wBudget'))return 2;if(q('#wName'))return 1;return 0;}'''
LEER5_JS = '''()=>{const v=document.getElementById('view');
 const rec=[...v.querySelectorAll('#wSum .brk-row')].map(r=>({l:((r.querySelector('span')||{}).textContent||'').trim(),v:((r.querySelector('strong')||{}).textContent||'').trim()}));
 const alMes=v.querySelector('.wz-top .wz-stat .wz-v');if(alMes)rec.push({l:'Al mes',v:alMes.textContent.trim()});   /* v7.60.2 · la fila «Al mes, en total» del recibo subió a la cajita de arriba «Al mes»: sigue siendo la tercera cuenta de rec */
 const rows=[...v.querySelectorAll('.wz-rows .wz-row')].map(r=>{const sp=r.querySelector('span');const nm=sp&&sp.childNodes[0]?sp.childNodes[0].textContent.trim():'';
  return {name:nm,small:((r.querySelector('small')||{}).textContent||'').trim(),amt:((r.querySelector('strong')||{}).textContent||'').trim(),tag:r.tagName,
   tap:r.tagName==='BUTTON'||r.tagName==='A'||r.hasAttribute('data-action')||r.getAttribute('role')==='button'||r.hasAttribute('tabindex'),
   chevDom:!!r.querySelector('.chev'),chev:(()=>{const c=r.querySelector('.chev');if(!c)return false;const cs=getComputedStyle(c);return cs.visibility!=='hidden'&&cs.display!=='none'&&parseFloat(cs.opacity)>0&&cs.color!=='rgba(0, 0, 0, 0)';})()}});
 return {rec,rows,pagos:rec[0]&&rec[0].v,mas:rec[1]&&rec[1].v,total:rec[2]&&rec[2].v};}'''
ACCIONES_JS = '''()=>[...document.querySelectorAll('#view [data-action]')].filter(e=>e.offsetParent).map(e=>e.dataset.action+':'+e.textContent.trim().replace(/\\s+/g,' ').slice(0,28))'''


SHOTS = os.environ.get('SHOTS')


class Pantalla:
    def __init__(self, pg, errs):
        self.pg, self.errs = pg, errs

    async def paso(self):
        return await self.pg.evaluate(PASO_JS)

    async def espera(self, n, ms=3500):
        """Espera a que la pantalla sea el paso n; devuelve el paso que hay al final (n o lo que haya)."""
        t = 0
        while t < ms:
            p = await self.paso()
            if p == n:
                return p
            await self.pg.wait_for_timeout(100)
            t += 100
        return await self.paso()

    async def quieta(self, ms=450):
        await self.pg.wait_for_timeout(ms)

    async def l5(self):
        r = await self.pg.evaluate(LEER5_JS)
        for x in r['rows']:
            x['n'] = dig(x['amt'])
        r['pagos_n'], r['mas_n'], r['total_n'] = dig(r['pagos']), dig(r['mas']), dig(r['total'])
        return r

    async def acciones(self):
        return await self.pg.evaluate(ACCIONES_JS)

    async def cta2(self):
        return (await self.pg.locator('#view [data-action=wiz-next]').first.inner_text()).strip()

    async def err(self):
        return await self.pg.evaluate("(document.getElementById('wErr')||{}).textContent||''")

    async def campos(self):
        return await self.pg.evaluate("Object.fromEntries([...document.querySelectorAll('#view input')].map(e=>[e.id,e.value]))")

    async def foto(self, nombre):
        if SHOTS:
            os.makedirs(SHOTS, exist_ok=True)
            await self.pg.screenshot(path=os.path.join(SHOTS, nombre + '.png'))

    async def contexto(self):
        return {'paso': await self.paso(), 'acciones': await self.acciones()}


async def nueva(b, W=390, H=844):
    ctx = await b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2, locale='es-CR', service_workers='block')
    pg = await ctx.new_page()
    errs = []
    await pg.clock.install(time=CLOCK)
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    await pg.goto(URL)
    await pg.wait_for_timeout(400)
    return ctx, pg, Pantalla(pg, errs)


async def bienvenida(pg, deuda='1000000'):
    # Preparación (internas): las 5 pantallas de la bienvenida se saltan con datos fijos; el último clic es real.
    await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(300)
    if await pg.locator('#onbName').count():   # 6l N: vuelve la pantalla del nombre; «Saltar» (la versión sin ella sigue pasando)
        await pg.click('[data-action=onb-skip]'); await pg.wait_for_timeout(300)
    for v in (deuda, '180000', '950000'):   # 22 (6l O y P): con 3 500 000, lo anotado en estos casos (3 250 000) deja «Faltan de anotar» (250 000) y sale como fila fija en el paso 5; estos casos son de L, no de K, y esperan solo las dos deudas: van con 1 000 000. c21 va con 3 500 000 (revisión de v7.55, indep 2)
        await pg.fill('#onbIn', v); await pg.select_option('#onbDay', '15') if await pg.locator('#onbDay').count() else None; await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(300)
    await pg.click('[data-action=onb-h-skip]'); await pg.wait_for_timeout(300)   # v7.66 · spec 6o.3 (U6): la pregunta de horas; «No sé» = 40 h (173 al mes, como antes)
    if await pg.evaluate("onbStep===5"): await pg.click('[data-action=onb-h-skip]'); await pg.wait_for_timeout(300)   # U6 5d: con el aviso «por hora», «No sé» otra vez pasa
    await pg.evaluate(V8_ENTRAR)
    await pg.wait_for_timeout(150)
    await pg.click('#tourSkip')
    await pg.wait_for_timeout(300)
    await pg.evaluate("S.tips={debts:true,money:true,progress:true};save()")  # los consejos de cada pestaña no tapan el clic


async def anotar(pg, d):
    ty = d.get('t', 'card')
    await pg.click('#wType [data-v=%s]' % ty)
    await pg.fill('#wName', d['n'])
    if ty == 'cuotas':
        await pg.fill('#wMin', str(d['min']))
        await pg.fill('#wLeft', str(d['left']))
        await pg.select_option('#wDue', str(d.get('due', 10)))
    else:
        await pg.fill('#wBal', str(d['bal']))
        await pg.fill('#wApr', str(d['apr']))
        await pg.fill('#wMin', str(d['min']))
        await pg.select_option('#wDue', str(d.get('due', 10)))
    await pg.click('#view [data-action=wiz-add]')
    await pg.wait_for_timeout(300)


TARJ = {'n': 'Tarjeta BCR', 't': 'card', 'bal': 850000, 'apr': 38, 'min': 60000, 'due': 8}
PREST = {'n': 'Préstamo Coopenae', 't': 'loan', 'bal': 2400000, 'apr': 19, 'min': 85000, 'due': 15}


async def armar(P, deudas=(TARJ, PREST), mas=200000, eleccion=None, desde='today'):
    """De Hoy (o de la pestaña Deudas) hasta el paso 5 con clics reales. eleccion: None = la que sugiere la app; 'otra' = la fila-puerta."""
    pg = P.pg
    if desde != 'today':
        await pg.click('nav [data-tab=%s], [data-action=tab][data-tab=%s]' % (desde, desde))
        await pg.wait_for_timeout(450)
    await pg.click('#view [data-action=wiz-open]')
    await pg.wait_for_timeout(300)
    await pg.click('#view [data-action=wiz-next]')
    await pg.wait_for_timeout(300)
    for d in deudas:
        await anotar(pg, d)
    await pg.click('#view [data-action=wiz-next]')
    await pg.wait_for_timeout(300)
    ok(await P.espera(2) == 2, 'armar: no llegó al paso 2', **await P.contexto())
    await pg.fill('#wBudget', str(mas))
    await pg.click('#view [data-action=wiz-next]')
    await pg.wait_for_timeout(300)
    ok(await P.espera(3) == 3, 'armar: no llegó al paso 3', **await P.contexto())
    await pg.click('#view [data-action=wiz-next]')
    await pg.wait_for_timeout(350)
    p = await P.paso()
    if p == 4:
        # v7.58 · D5: un botón por camino; un toque elige y pasa al paso 5 (el primero es el tuyo o el sugerido; el segundo, el otro camino)
        bs = pg.locator('#view [data-action=wiz-choose]')
        await (bs.nth(1) if eleccion == 'otra' and await bs.count() > 1 else bs.first).click()
        await pg.wait_for_timeout(300)
    ok(await P.espera(5) == 5, 'armar: no llegó al paso 5', **await P.contexto())
    return p == 4   # había elección de camino


async def cambiar(P):
    await P.pg.click('#wSum button')   # el único botón del recibo: «Cambiar» de «Lo de más»
    await P.quieta()


async def cambiar_a(P, valor, como='enter'):
    """6l N: «Cambiar» → el campo vacío de ahí mismo → escribir → guardar con Intro (o saliendo del campo con un toque afuera). Siempre sigue en el paso 5."""
    pg = P.pg
    await cambiar(P)
    ok(await pg.locator('#wMore5').count() == 1, '«Cambiar» no abrió el campo de Lo de más en el paso 5', **await P.contexto())
    await pg.fill('#wMore5', str(valor))
    if como == 'enter':
        await pg.keyboard.press('Enter')
    else:
        await pg.click('#view h1, #view .onb-q')
    await P.quieta(450)
    ok(await P.espera(5) == 5, 'al guardar «Lo de más» se salió del paso 5', **await P.contexto())


async def tocar_fila(P, texto):
    await P.pg.locator('#view .wz-rows .wz-row', has_text=texto).first.click()
    await P.quieta()


async def atras(P):
    await P.pg.click('#view .onb-back')
    await P.quieta()


async def terminar(P):
    await P.pg.click('#view [data-action=wiz-finish]')
    await P.pg.wait_for_timeout(700)
    return await P.pg.evaluate("({wiz:!!wiz,budget:S.budget,method:S.method,debts:S.debts.map(d=>({n:d.name,b:d.balance,min:d.min,type:d.type,onb:!!d.onb}))})")


def sin_errores(P, info):
    ok(not P.errs, 'errores de consola', errores=P.errs)
    info['errores'] = []


CASOS = []


def caso(f):
    CASOS.append(f)
    return f


# ==================================================================================================================
@caso
async def c01_cambiar_lo_de_mas_y_volver(b):
    """6l N: paso 5 → «Cambiar» → el monto es un campo VACÍO ahí mismo (sin ir al paso 2) → escribir y Intro → sigue en el 5 con todo recalculado."""
    ctx, pg, P = await nueva(b); info = {}
    try:
        await bienvenida(pg); hubo4 = await armar(P)
        antes = await P.l5(); info['antes'] = {k: antes[k] for k in ('pagos', 'mas', 'total')}
        ok(antes['mas_n'] == 200000 and antes['total_n'] == 345000, 'punto de partida raro', antes=info['antes'])
        await cambiar(P)
        info['paso_tras_cambiar'] = await P.paso()
        ok(info['paso_tras_cambiar'] == 5, 'Cambiar sacó del paso 5', **await P.contexto())
        ok(await pg.locator('#wBudget').count() == 0, 'Cambiar abrió el paso 2 (campo del paso 2)', **await P.contexto())
        campo = await pg.evaluate("(()=>{const e=document.getElementById('wMore5');return e?{v:e.value,foco:document.activeElement===e,hint:e.getAttribute('enterkeyhint'),modo:e.getAttribute('inputmode')}:null})()")
        info['campo'] = campo
        ok(campo and campo['v'] == '' and campo['foco'], 'el campo no está vacío y con el foco', campo=campo)
        ok(campo['hint'] == 'done', 'el teclado del iPhone no dice «Listo» (enterkeyhint=done)', campo=campo)
        await pg.fill('#wMore5', '300000'); await pg.keyboard.press('Enter'); await P.quieta()
        info['paso_tras_intro'] = await P.paso()
        ok(info['paso_tras_intro'] == 5, 'Intro sacó del paso 5', **await P.contexto())
        ok(await pg.locator('#wMore5').count() == 0 and await pg.locator('#wSum button').count() == 1, 'tras Intro el campo no volvió a ser el monto con su «Cambiar»')
        d = await P.l5(); info['despues'] = {k: d[k] for k in ('pagos', 'mas', 'total')}; info['filas'] = [(r['name'], r['amt']) for r in d['rows']]
        ok(d['mas_n'] == 300000 and d['total_n'] == 445000 and d['pagos_n'] == 145000, 'el recibo no trae el monto nuevo', recibo=info['despues'])
        ok(sorted(r['n'] for r in d['rows']) == [85000, 360000], 'las filas no suman el plan nuevo', filas=info['filas'])
        fin = await terminar(P); info['guardado'] = fin
        ok(fin['budget'] == 445000 and not fin['wiz'], 'lo guardado no es el monto nuevo', fin=fin)
        sin_errores(P, info)
    finally:
        await ctx.close()
    return info


@caso
async def c02_cambiar_y_atras(b):
    """6l N: con el campo abierto, Escape deja todo como estaba y se queda en el paso 5 (antes: «‹ Atrás» volvía del paso 2 al 5)."""
    ctx, pg, P = await nueva(b); info = {}
    try:
        await bienvenida(pg); await armar(P)
        antes = await P.l5()
        await cambiar(P)
        await pg.fill('#wMore5', '300000')
        await pg.keyboard.press('Escape'); await P.quieta()
        info['paso'] = await P.paso()
        ok(info['paso'] == 5, 'Escape sacó del paso 5', **await P.contexto())
        d = await P.l5(); info['recibo'] = {k: d[k] for k in ('pagos', 'mas', 'total')}
        ok((d['pagos'], d['mas'], d['total']) == (antes['pagos'], antes['mas'], antes['total']), 'Escape cambió el monto', antes=antes['rec'], despues=d['rec'])
        ok(await pg.locator('#wMore5').count() == 0 and await pg.locator('#wSum button').count() == 1, 'tras Escape el campo sigue abierto')
        sin_errores(P, info)
    finally:
        await ctx.close()
    return info


@caso
async def c03_cambiar_y_atras_del_navegador(b):
    """6l N: tras cambiar «Lo de más» ahí mismo, el atrás del navegador es el de siempre: del 5 al 4 (no hay un nivel de historial de más)."""
    ctx, pg, P = await nueva(b); info = {}
    try:
        await bienvenida(pg); hubo4 = await armar(P)
        ok(hubo4, 'se esperaba paso 4 en este plan')
        await cambiar_a(P, '300000')
        await pg.wait_for_timeout(500)
        await pg.go_back()
        await pg.wait_for_timeout(500)
        info['paso_tras_atras_nav'] = await P.espera(4)
        ok(info['paso_tras_atras_nav'] == 4, 'el atrás del navegador, tras cambiar Lo de más, no fue del 5 al 4', **await P.contexto())
        sin_errores(P, info)
    finally:
        await ctx.close()
    return info


@caso
async def c04_volver_con_el_boton_y_el_historial_sigue_sano(b):
    """6l N: tras cambiar «Lo de más» ahí mismo, el atrás del navegador baja 5→4→3→2 como siempre y el paso 2 dice «Siguiente»."""
    ctx, pg, P = await nueva(b); info = {}
    try:
        await bienvenida(pg); await armar(P)
        await cambiar_a(P, '250000')
        await pg.wait_for_timeout(600)
        pasos = []
        for _ in range(3):
            await pg.go_back()
            await pg.wait_for_timeout(500)
            pasos.append(await P.paso())
        info['pasos_con_atras_nav'] = pasos
        ok(pasos == [4, 3, 2], 'tras cambiar, el atrás del navegador no baja 4, 3, 2', pasos=pasos)
        info['boton_paso2'] = await P.cta2()
        ok(info['boton_paso2'] == 'Siguiente', 'el paso 2 de entrada normal no dice «Siguiente»', dice=info['boton_paso2'])
        await pg.click('#view [data-action=wiz-next]')
        info['siguiente_lleva_a'] = await P.espera(3)
        ok(info['siguiente_lleva_a'] == 3, '«Siguiente» en el paso 2 normal no lleva al 3', **await P.contexto())
        sin_errores(P, info)
    finally:
        await ctx.close()
    return info


@caso
async def c05_tocar_deuda_y_guardar(b):
    """Una deuda de «Este mes pagás» se toca → abre esa deuda para editar → «Guardar cambios» vuelve al 5 con el cambio."""
    ctx, pg, P = await nueva(b); info = {}
    try:
        await bienvenida(pg); await armar(P)
        antes = await P.l5()
        ok(all(r['tap'] for r in antes['rows']), 'las filas de «Este mes pagás» no son tocables (tag/acción)', filas=antes['rows'])
        info['filas_tocables'] = [(r['name'], r['tag'], r['chev']) for r in antes['rows']]
        await tocar_fila(P, 'Tarjeta BCR')
        info['paso_tras_tocar'] = await P.paso()
        ok(info['paso_tras_tocar'] == 1, 'tocar la fila no abrió la deuda en el paso 1', **await P.contexto())
        c = await P.campos(); info['campos'] = c
        ok(c['wName'] == 'Tarjeta BCR' and dig(c['wBal']) == 850000 and dig(c['wMin']) == 60000, 'abrió otra deuda o vacía', campos=c)
        info['botones'] = await P.acciones()
        txt = await pg.locator('#view [data-action=wiz-add]').first.inner_text()
        ok(txt.strip() == 'Guardar cambios', 'el botón no dice «Guardar cambios»', dice=txt)
        await pg.fill('#wMin', '70000')
        await pg.fill('#wBal', '900000')
        await pg.click('#view [data-action=wiz-add]')
        info['paso_tras_guardar'] = await P.espera(5)
        ok(info['paso_tras_guardar'] == 5, '«Guardar cambios» no volvió al paso 5', **await P.contexto())
        await P.quieta()
        d = await P.l5(); info['despues'] = {'pagos': d['pagos'], 'mas': d['mas'], 'total': d['total'], 'filas': [(r['name'], r['small'], r['amt']) for r in d['rows']]}
        # Lo de más no se mueve (200 000); los pagos suben con el mínimo nuevo
        ok(d['mas_n'] == 200000 and d['pagos_n'] == 70000 + 85000 and d['total_n'] == 355000, 'el recibo no refleja el mínimo nuevo', **info['despues'])
        tj = [r for r in d['rows'] if r['name'] == 'Tarjeta BCR'][0]
        ok(tj['n'] == 270000 and '70,000' in tj['small'], 'la fila de la tarjeta no trae el mínimo nuevo', fila=tj)
        fin = await terminar(P); info['guardado'] = fin
        t = [x for x in fin['debts'] if x['n'] == 'Tarjeta BCR'][0]
        ok(t['b'] == 900000 and t['min'] == 70000 and fin['budget'] == 355000, 'lo guardado no trae el cambio', fin=fin)
        ok(len(fin['debts']) == 2 and not any(x['onb'] for x in fin['debts']), 'quedaron deudas de más o la de la bienvenida', fin=fin)
        sin_errores(P, info)
    finally:
        await ctx.close()
    return info


@caso
async def c06_tocar_deuda_y_cancelar(b):
    """Tocar una deuda, escribir un cambio y «Cancelar» → vuelve al 5 sin cambio."""
    ctx, pg, P = await nueva(b); info = {}
    try:
        await bienvenida(pg); await armar(P)
        antes = await P.l5()
        await tocar_fila(P, 'Préstamo Coopenae')
        ok(await P.paso() == 1, 'tocar la fila no abrió la deuda', **await P.contexto())
        c = await P.campos()
        ok(c['wName'] == 'Préstamo Coopenae' and dig(c['wBal']) == 2400000, 'abrió otra deuda', campos=c)
        await pg.fill('#wBal', '123456')
        await pg.fill('#wMin', '99999')
        await pg.fill('#wName', 'Otro nombre')
        txt = await pg.locator('#view [data-action=wiz-cancel-edit]').first.inner_text()
        info['boton_cancelar'] = txt.strip()
        ok(txt.strip() == 'Cancelar', 'el botón no dice «Cancelar»', dice=txt)
        await pg.click('#view [data-action=wiz-cancel-edit]')
        info['paso'] = await P.espera(5)
        ok(info['paso'] == 5, '«Cancelar» no volvió al paso 5', **await P.contexto())
        await P.quieta()
        despues = await P.l5()
        strip = lambda x: {'rec': x['rec'], 'rows': [(r['name'], r['small'], r['amt']) for r in x['rows']]}
        ok(strip(antes) == strip(despues), '«Cancelar» cambió el plan', antes=strip(antes), despues=strip(despues))
        fin = await terminar(P); info['guardado'] = fin
        p = [x for x in fin['debts'] if x['n'] == 'Préstamo Coopenae']
        ok(len(p) == 1 and p[0]['b'] == 2400000 and p[0]['min'] == 85000 and not any(x['n'] == 'Otro nombre' for x in fin['debts']), 'lo escrito antes de cancelar se guardó', fin=fin)
        sin_errores(P, info)
    finally:
        await ctx.close()
    return info


@caso
async def c07_dos_deudas_con_el_mismo_nombre(b):
    """Dos deudas con el mismo nombre: tocar la segunda abre la segunda y guardar no toca la primera."""
    ctx, pg, P = await nueva(b); info = {}
    try:
        await bienvenida(pg)
        a = dict(TARJ, n='Tarjeta', bal=850000, min=60000)
        c = dict(TARJ, n='Tarjeta', bal=400000, min=30000, apr=25)
        await armar(P, deudas=(a, c))
        d = await P.l5(); info['filas'] = [(r['name'], r['small'], r['amt']) for r in d['rows']]
        ok(len(d['rows']) == 2, 'se esperaban dos filas', filas=info['filas'])
        await tocar_fila(P, '30,000')   # la fila de la deuda de 400 000 (mínimo 30 000)
        ok(await P.paso() == 1, 'no abrió la deuda', **await P.contexto())
        cm = await P.campos(); info['campos'] = cm
        ok(dig(cm['wBal']) == 400000 and dig(cm['wMin']) == 30000, 'abrió la deuda equivocada', campos=cm)
        await pg.fill('#wBal', '410000')
        await pg.click('#view [data-action=wiz-add]')
        ok(await P.espera(5) == 5, 'no volvió al 5', **await P.contexto())
        fin = await terminar(P); info['guardado'] = fin
        ok(sorted(x['b'] for x in fin['debts']) == [410000, 850000], 'se cambió la deuda equivocada o se duplicó', fin=fin)
        sin_errores(P, info)
    finally:
        await ctx.close()
    return info


@caso
async def c08_recargar_en_el_paso_2(b):
    """6l N: recargar con el campo de «Lo de más» abierto no saca de Armá tu plan: se queda en el paso 5 con un recibo que cuadra y se puede seguir (antes: recargar en el paso 2)."""
    ctx, pg, P = await nueva(b); info = {}
    try:
        await bienvenida(pg); await armar(P)
        await cambiar(P)
        await pg.fill('#wMore5', '220000')
        await pg.wait_for_timeout(400)
        await pg.reload()
        await pg.wait_for_timeout(900)
        info['paso_tras_recargar'] = await P.espera(5)
        ok(info['paso_tras_recargar'] == 5, 'recargar con el campo abierto sacó de Armá tu plan o lo movió de paso', **await P.contexto())
        d = await P.l5(); info['recibo'] = (d['pagos'], d['mas'], d['total'])
        ok(d['total_n'] == d['pagos_n'] + d['mas_n'] and d['mas_n'] in (200000, 220000) and 'NaN' not in await pg.evaluate("document.getElementById('view').innerText"), 'el recibo no cuadra tras recargar', recibo=info['recibo'])
        await cambiar_a(P, '260000')
        d = await P.l5()
        ok(d['mas_n'] == 260000 and d['total_n'] == 405000, 'el monto nuevo no llegó al recibo tras recargar', recibo=(d['pagos'], d['mas'], d['total']))
        fin = await terminar(P); info['guardado'] = fin
        ok(fin['budget'] == 405000, 'lo guardado no es el plan nuevo', fin=fin)
        sin_errores(P, info)
    finally:
        await ctx.close()
    return info


@caso
async def c09_recargar_con_una_deuda_abierta_desde_el_5(b):
    """Recargar mientras se edita una deuda abierta desde el 5: la deuda sigue abierta y «Guardar cambios» vuelve al 5."""
    ctx, pg, P = await nueva(b); info = {}
    try:
        await bienvenida(pg); await armar(P)
        await tocar_fila(P, 'Tarjeta BCR')
        ok(await P.paso() == 1, 'no abrió la deuda', **await P.contexto())
        await pg.wait_for_timeout(400)
        await pg.reload()
        await pg.wait_for_timeout(900)
        info['paso_tras_recargar'] = await P.espera(1)
        ok(info['paso_tras_recargar'] == 1, 'recargar sacó de Armá tu plan', **await P.contexto())
        c = await P.campos(); info['campos'] = c
        info['botones'] = await P.acciones()
        ok(c.get('wName') == 'Tarjeta BCR' and dig(c.get('wBal')) == 850000, 'recargar no dejó la deuda abierta con sus datos', campos=c)
        await pg.fill('#wMin', '65000')
        await pg.click('#view [data-action=wiz-add]')
        info['paso_final'] = await P.espera(5)
        ok(info['paso_final'] == 5, 'tras recargar, «Guardar cambios» no volvió al paso 5', **await P.contexto())
        d = await P.l5()
        ok(d['pagos_n'] == 65000 + 85000, 'el mínimo nuevo no llegó al recibo', recibo=(d['pagos'], d['mas'], d['total']))
        sin_errores(P, info)
    finally:
        await ctx.close()
    return info


@caso
async def c10_ingles(b):
    """6l N: en inglés «Cambiar» abre el campo ahí mismo (etiqueta y botones en inglés, sin español suelto), Intro guarda y la fila y Cancelar siguen igual."""
    ctx, pg, P = await nueva(b); info = {}
    try:
        await bienvenida(pg)
        # el idioma se cambia con el botón de Ajustes (no con S.lang)
        await pg.click('[data-action=settings]')
        await pg.wait_for_timeout(400)
        await pg.evaluate("(()=>{const b=document.querySelector('#view .aj-grupo[data-g=app] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla app (fila 45, 6v8.40)');b.click()})()"); await pg.click('#sheet.open .door[data-k=lang]')   # 16a (6l Q): Ajustes tiene una fila por dato; Idioma abre su hoja chica
        await pg.wait_for_timeout(450)
        await pg.click('#sheet [data-action=lang]:has-text("English")')
        await pg.wait_for_timeout(250)
        # se cierra la hoja de Idioma tocando lo oscuro y Ajustes con su «‹ Atrás» (spec 6l T4d: Ajustes es una pantalla)
        await pg.click('#shade', position={'x': 195, 'y': 8}); await pg.wait_for_timeout(450)
        await pg.click('#sheet.open .set-back [data-action=sheet-back]'); await pg.wait_for_timeout(450)   # fila 45 (6v8.40): la hoja vuelve a «Preferencias»; su «Atrás», a Ajustes
        await pg.click('[data-action=set-close]'); await pg.wait_for_timeout(450)
        info['html_lang'] = await pg.evaluate("document.documentElement.lang")
        await armar(P, deudas=(TARJ, PREST))
        await cambiar(P)
        ok(await P.paso() == 5 and await pg.locator('#wMore5').count() == 1, 'en inglés Cambiar no abrió el campo en el paso 5', **await P.contexto())
        info['aria'] = await pg.evaluate("document.getElementById('wMore5').getAttribute('aria-label')")
        ok(not re.search(r'[áéíóúñ¿¡]|Lo de más', info['aria'] or 'x'), 'el campo tiene etiqueta en español en la app en inglés', aria=info['aria'])
        cuerpo = await pg.evaluate("document.body.innerText")
        ok('Volver a tu plan' not in cuerpo and 'Lo de más' not in cuerpo, 'quedó español en la pantalla en inglés')
        await pg.fill('#wMore5', '260000'); await pg.keyboard.press('Enter')
        ok(await P.espera(5) == 5, 'en inglés Intro no dejó en el 5', **await P.contexto())
        await P.quieta()
        d = await P.l5(); info['filas'] = [(r['name'], r['small'], r['amt']) for r in d['rows']]
        ok(d['mas_n'] == 260000, 'el monto nuevo no llegó', recibo=(d['pagos'], d['mas'], d['total']))
        await tocar_fila(P, 'Tarjeta BCR')
        ok(await P.paso() == 1, 'en inglés tocar la fila no abrió la deuda', **await P.contexto())
        info['botones_edicion'] = [(await pg.locator('#view [data-action=wiz-add]').first.inner_text()).strip(),
                                   (await pg.locator('#view [data-action=wiz-cancel-edit]').first.inner_text()).strip()]
        ok(not re.search(r'Guardar cambios|Cancelar', await pg.evaluate("document.getElementById('view').innerText")), 'quedó español en la hoja de la deuda', botones=info['botones_edicion'])
        await pg.click('#view [data-action=wiz-cancel-edit]')
        ok(await P.espera(5) == 5, 'en inglés Cancelar no volvió al 5', **await P.contexto())
        sin_errores(P, info)
    finally:
        await ctx.close()
    return info


async def a_cuotas(P):
    """Paso 5 con una tarjeta y una compra a cuotas: no hay elección de camino (solo una deuda con interés)."""
    cuotas = {'n': 'Compra TV', 't': 'cuotas', 'min': 25000, 'left': 10, 'due': 12}
    hubo4 = await armar(P, deudas=(TARJ, cuotas))
    ok(not hubo4, 'con una tarjeta y una compra a cuotas no debería haber elección de camino (paso 4)')


@caso
async def c11_si_aparece_la_eleccion_de_camino_se_pasa_por_el_4(b):
    """Una compra a cuotas pasa a tarjeta desde el paso 5: aparece la elección de camino → hay que pasar por el 4 antes del 5."""
    ctx, pg, P = await nueva(b); info = {}
    try:
        await bienvenida(pg); await a_cuotas(P)
        await tocar_fila(P, 'Compra TV')
        ok(await P.paso() == 1, 'tocar la fila no abrió la deuda', **await P.contexto())
        await pg.click('#wType [data-v=card]')
        await pg.fill('#wBal', '250000')
        await pg.fill('#wApr', '30')
        await pg.fill('#wMin', '20000')
        await pg.select_option('#wDue', '12')
        await pg.click('#view [data-action=wiz-add]')
        await P.quieta(600)
        info['paso_tras_guardar'] = await P.paso()
        ok(info['paso_tras_guardar'] == 4, 'aparece la elección de camino y no se pasó por el paso 4', **await P.contexto())
        m = await pg.evaluate("document.querySelector('#view [data-action=wiz-choose]').dataset.m")
        info['camino_ofrecido'] = m
        await pg.click('#view [data-action=wiz-choose]')
        info['paso_tras_elegir'] = await P.espera(5)
        ok(info['paso_tras_elegir'] == 5, 'elegir el camino no llevó al 5', **await P.contexto())
        d = await P.l5(); info['filas'] = [(r['name'], r['small'], r['amt']) for r in d['rows']]
        fin = await terminar(P); info['guardado'] = fin
        ok(fin['method'] == m, 'el camino guardado no es el que se eligió en el paso 4', fin=fin, ofrecido=m)
        ok(all(x['type'] != 'cuotas' for x in fin['debts']), 'la compra a cuotas no pasó a tarjeta', fin=fin)
        sin_errores(P, info)
    finally:
        await ctx.close()
    return info


@caso
async def c12_si_desaparece_la_eleccion_de_camino(b):
    """Una de dos tarjetas pasa a compra a cuotas desde el 5: la elección de camino desaparece; se llega al 5 sin quedar trabado."""
    ctx, pg, P = await nueva(b); info = {}
    try:
        await bienvenida(pg)
        ok(await armar(P, deudas=(TARJ, dict(TARJ, n='Tarjeta tienda', bal=300000, apr=28, min=30000, due=20))), 'se esperaba paso 4 con dos tarjetas')
        await tocar_fila(P, 'Tarjeta tienda')
        ok(await P.paso() == 1, 'no abrió la deuda', **await P.contexto())
        await pg.click('#wType [data-v=cuotas]')
        await pg.fill('#wMin', '30000')
        await pg.fill('#wLeft', '10')
        await pg.select_option('#wDue', '20')
        await pg.click('#view [data-action=wiz-add]')
        await P.quieta(600)
        info['paso_tras_guardar'] = await P.paso()
        # el spec dice «se pasa por el paso 4» cuando aparece o desaparece; si desaparece no hay nada que elegir: se acepta 4 o 5, pero no quedarse en otro lado
        ok(info['paso_tras_guardar'] in (4, 5), 'tras guardar no quedó en 4 ni en 5', **await P.contexto())
        if info['paso_tras_guardar'] == 4:
            await pg.click('#view [data-action=wiz-choose]')
        info['paso_final'] = await P.espera(5)
        ok(info['paso_final'] == 5, 'no llegó al 5', **await P.contexto())
        fin = await terminar(P); info['guardado'] = fin
        ok(any(x['type'] == 'cuotas' for x in fin['debts']), 'el cambio a cuotas no se guardó', fin=fin)
        sin_errores(P, info)
    finally:
        await ctx.close()
    return info


@caso
async def c13_el_camino_elegido_no_se_pierde(b):
    """Se elige la OTRA deuda en el paso 4; después de «Cambiar» o de editar una deuda, el camino elegido sigue siendo el mismo."""
    ctx, pg, P = await nueva(b); info = {}
    try:
        await bienvenida(pg)
        # bola de nieve apunta a la más pequeña (tienda, 20 %), avalancha a la de mayor tasa (banco, 45 %)
        tienda = {'n': 'Tarjeta tienda', 't': 'card', 'bal': 300000, 'apr': 20, 'min': 20000, 'due': 5}
        banco = {'n': 'Tarjeta banco', 't': 'card', 'bal': 1200000, 'apr': 45, 'min': 50000, 'due': 9}
        await pg.click('#view [data-action=wiz-open]'); await pg.wait_for_timeout(300)
        await pg.click('#view [data-action=wiz-next]'); await pg.wait_for_timeout(300)
        for d in (tienda, banco):
            await anotar(pg, d)
        await pg.click('#view [data-action=wiz-next]'); await pg.wait_for_timeout(300)
        await pg.fill('#wBudget', '100000'); await pg.click('#view [data-action=wiz-next]'); await pg.wait_for_timeout(300)
        await pg.click('#view [data-action=wiz-next]'); await pg.wait_for_timeout(400)
        ok(await P.paso() == 4, 'no hay elección de camino', **await P.contexto())
        sugerido = await pg.evaluate("document.querySelector('#view [data-action=wiz-choose]').dataset.m")
        botones = await pg.locator('#view [data-action=wiz-choose]').count()
        info['sugerido'] = sugerido; info['botones'] = botones
        ok(botones == 2, 'con estos dos órdenes distintos tiene que haber un botón por camino (v7.58, D5)', botones=botones)
        elegido = await pg.evaluate("document.querySelectorAll('#view [data-action=wiz-choose]')[1].dataset.m")
        info['elegido'] = elegido
        ok(elegido != sugerido, 'el segundo botón no es el otro camino', sugerido=sugerido, elegido=elegido)
        await pg.locator('#view [data-action=wiz-choose]').nth(1).click(); await pg.wait_for_timeout(350)
        ok(await P.espera(5) == 5, 'no llegó al 5', **await P.contexto())
        base = await P.l5(); info['filas_base'] = [(r['name'], r['amt']) for r in base['rows']]
        await cambiar_a(P, '150000')      # 6l N: ahí mismo, en el 5
        await tocar_fila(P, 'Tarjeta tienda')
        await pg.fill('#wMin', '25000'); await pg.click('#view [data-action=wiz-add]')
        ok(await P.espera(5) == 5, 'Guardar cambios no llegó al 5 con la elección ya hecha', **await P.contexto())
        d = await P.l5(); info['filas_final'] = [(r['name'], r['amt']) for r in d['rows']]
        fin = await terminar(P); info['guardado'] = fin
        ok(fin['method'] == elegido, 'el camino elegido se perdió tras volver al 5', fin=fin, elegido=elegido)
        sin_errores(P, info)
    finally:
        await ctx.close()
    return info


@caso
async def c14_quitar_todas_las_deudas_desde_ahi(b):
    """Desde la deuda abierta en el 5, quitar todas → error «anotá al menos una deuda» y no vuelve al paso 5."""
    ctx, pg, P = await nueva(b); info = {}
    try:
        await bienvenida(pg); await armar(P)
        await tocar_fila(P, 'Tarjeta BCR')
        ok(await P.paso() == 1, 'no abrió la deuda', **await P.contexto())
        quitadas = 0
        while await pg.locator('#view [data-action=wiz-rm]').count() and quitadas < 6:
            await pg.locator('#view [data-action=wiz-rm]').first.click()
            await P.quieta(300)
            quitadas += 1
        info['quitadas'] = quitadas
        ok(quitadas == 2, 'no se pudieron quitar las dos deudas', quitadas=quitadas, **await P.contexto())
        info['paso_tras_quitar'] = await P.paso()
        info['botones_tras_quitar'] = await P.acciones()
        # el botón que sigue (el mismo de siempre del paso 1); si solo queda el de guardar, también se prueba
        for acc in ('wiz-next', 'wiz-add'):
            if await pg.locator('#view [data-action=%s]' % acc).count():
                info['boton_usado'] = acc
                info['texto_boton'] = (await pg.locator('#view [data-action=%s]' % acc).first.inner_text()).strip()
                await pg.click('#view [data-action=%s]' % acc)
                break
        await P.quieta(500)
        info['paso_tras_boton'] = await P.paso(); info['error'] = (await P.err()).strip()
        ok(info['paso_tras_boton'] == 1, 'sin deudas se salió del paso 1 (¿volvió al 5?)', **await P.contexto())
        ok(re.search(r'al menos una deuda', info['error'], re.I), 'no salió el error «anotá al menos una deuda»', error=info['error'], boton=info.get('boton_usado'))
        ok(not await pg.locator('#view [data-action=wiz-finish]').count(), 'quedó a la vista «Empezar mi plan» sin deudas')
        # Atrás/salir no deja cambios (Armá tu plan no cambia nada hasta el final): la deuda de la bienvenida sigue
        sin_errores(P, info)
    finally:
        await ctx.close()
    return info


@caso
async def c15_la_entrada_normal_no_cambia(b):
    """Entrando por «‹ Atrás» desde el 5 todo sigue igual: 4 → 3 → 2 con «Siguiente» → 3 (no al 5), y el paso 1 normal sigue a 2."""
    ctx, pg, P = await nueva(b); info = {}
    try:
        await bienvenida(pg); await armar(P)
        pasos = []
        for _ in range(3):
            await atras(P)
            pasos.append(await P.espera(pasos and pasos[-1] - 1 or 4))
        info['pasos_atras'] = pasos
        ok(pasos == [4, 3, 2], 'los «Atrás» normales no bajan 4, 3, 2', pasos=pasos)
        info['boton_paso2'] = await P.cta2()
        ok(info['boton_paso2'] != 'Volver a tu plan', 'entrando por Atrás el paso 2 dice «Volver a tu plan»')
        await pg.click('#view [data-action=wiz-next]')
        info['siguiente_desde_2'] = await P.espera(3)
        ok(info['siguiente_desde_2'] == 3, '«Siguiente» en el 2 no lleva al 3', **await P.contexto())
        await pg.click('#view [data-action=wiz-next]')
        info['siguiente_desde_3'] = await P.espera(4)
        ok(info['siguiente_desde_3'] == 4, '«Siguiente» en el 3 no lleva al 4 (con elección)', **await P.contexto())
        # y bajando hasta el 1: formulario de deuda nueva, no de edición
        await atras(P); await atras(P); await atras(P)
        info['paso_abajo'] = await P.espera(1)
        ok(info['paso_abajo'] == 1, 'Atrás ×3 no llegó al paso 1', **await P.contexto())
        info['botones_paso1'] = await P.acciones()
        txt = (await pg.locator('#view [data-action=wiz-add]').first.inner_text()).strip()
        info['texto_agregar'] = txt
        ok(txt != 'Guardar cambios', 'el paso 1 de entrada normal quedó en modo de edición', dice=txt)
        ok('wiz-cancel-edit' not in ' '.join(info['botones_paso1']), 'el paso 1 de entrada normal muestra «Cancelar» de edición')
        nx = (await pg.locator('#view [data-action=wiz-next]').first.inner_text()).strip()
        info['texto_siguiente_paso1'] = nx
        ok(nx != 'Volver a tu plan', 'el paso 1 normal dice «Volver a tu plan»')
        await pg.click('#view [data-action=wiz-next]')
        info['paso_tras_ya_anote'] = await P.espera(2)
        ok(info['paso_tras_ya_anote'] == 2, '«Ya anoté todas» del paso 1 normal no lleva al paso 2', **await P.contexto())
        sin_errores(P, info)
    finally:
        await ctx.close()
    return info


@caso
async def c16_la_bandera_no_se_queda_pegada(b):
    """Después de volver al 5 (con Cambiar, con Guardar cambios o con Cancelar), bajar con Atrás es el camino normal."""
    ctx, pg, P = await nueva(b); info = {}
    try:
        await bienvenida(pg); await armar(P)
        await cambiar_a(P, '230000')      # 6l N: ahí mismo, en el 5
        await tocar_fila(P, 'Préstamo Coopenae'); await pg.fill('#wMin', '90000'); await pg.click('#view [data-action=wiz-add]')
        ok(await P.espera(5) == 5, 'Guardar cambios no llegó al 5', **await P.contexto())
        await tocar_fila(P, 'Tarjeta BCR'); await pg.fill('#wMin', '77777'); await pg.click('#view [data-action=wiz-cancel-edit]')
        ok(await P.espera(5) == 5, 'Cancelar no llegó al 5', **await P.contexto())
        d = await P.l5(); info['recibo'] = (d['pagos'], d['mas'], d['total'])
        ok(d['pagos_n'] == 60000 + 90000 and d['mas_n'] == 230000, 'los tres cambios no quedaron como se esperaba', recibo=info['recibo'])
        pasos = []
        for esperado in (4, 3, 2):
            await atras(P); pasos.append(await P.espera(esperado))
        info['pasos'] = pasos
        ok(pasos == [4, 3, 2], 'después de volver al 5, los Atrás no bajan 4, 3, 2', pasos=pasos)
        info['boton_paso2'] = await P.cta2()
        ok(info['boton_paso2'] != 'Volver a tu plan', 'la bandera quedó pegada: el paso 2 dice «Volver a tu plan»')
        await pg.click('#view [data-action=wiz-next]')
        ok(await P.espera(3) == 3, '«Siguiente» en el 2 no llevó al 3 (bandera pegada)', **await P.contexto())
        await atras(P); await atras(P)
        ok(await P.espera(1) == 1, 'no llegó al paso 1', **await P.contexto())
        txt = (await pg.locator('#view [data-action=wiz-add]').first.inner_text()).strip()
        ok(txt != 'Guardar cambios' and not await pg.locator('#view [data-action=wiz-cancel-edit]').count(), 'el paso 1 quedó en modo de edición', dice=txt)
        await pg.click('#view [data-action=wiz-next]')
        ok(await P.espera(2) == 2, '«Ya anoté todas» no llevó al 2 (llevó al 5 por bandera pegada)', **await P.contexto())
        sin_errores(P, info)
    finally:
        await ctx.close()
    return info


@caso
async def c17_cambiar_varias_veces_seguidas(b):
    """6l N: Cambiar varias veces seguidas: escribir 300 000; escribir 0 (nada por ahora); dejar VACÍO (deja lo que había); escribir 180 000. Siempre en el 5, sin NaN."""
    ctx, pg, P = await nueva(b); info = {}
    try:
        await bienvenida(pg); await armar(P)
        previo = 200000
        for monto, via in (('300000', 'escribir'), ('0', 'cero'), ('', 'vacio'), ('180000', 'escribir')):
            await cambiar(P)
            ok(await P.paso() == 5 and await pg.locator('#wMore5').count() == 1, 'Cambiar no abrió el campo en el 5', via=via, **await P.contexto())
            ok(await pg.evaluate("document.getElementById('wMore5').value") == '', 'el campo no abre vacío', via=via)
            if monto != '':
                await pg.fill('#wMore5', monto)
            await pg.keyboard.press('Enter')
            p = await P.espera(5)
            ok(p == 5, 'no se quedó en el 5', via=via, paso_actual=p, acciones=await P.acciones())
            await P.quieta(350)
            d = await P.l5()
            esperado = int(monto) if monto != '' else previo     # vacío deja lo que había (spec 6l N)
            previo = esperado
            info[via + '_' + (monto or 'vacio')] = (d['pagos'], d['mas'], d['total'])
            ok(d['mas_n'] == esperado and d['total_n'] == 145000 + esperado, 'el recibo no cuadra', via=via, esperado=esperado, recibo=(d['pagos'], d['mas'], d['total']))
            ok('NaN' not in await pg.evaluate("document.getElementById('view').innerText"), 'NaN en pantalla', via=via)
        fin = await terminar(P); info['guardado'] = fin
        ok(fin['budget'] == 145000 + 180000, 'lo guardado no es el último monto', fin=fin)
        sin_errores(P, info)
    finally:
        await ctx.close()
    return info


async def con_deuda_quitada_con_pago(P):
    """Bienvenida, «Ya pagué» a «Todas mis deudas» (con clics), y después Armá tu plan hasta el 5."""
    pg = P.pg
    await pg.click('#view [data-action=pay]')
    await pg.wait_for_timeout(500)
    await pg.fill('#pTotal', '150000')
    await pg.click('#sheet [data-action=pay-confirm]')
    await pg.wait_for_timeout(900)
    await armar(P)


@caso
async def c18_deuda_quitada_con_pago_no_se_toca(b):
    """«Ya pagué» a «Todas mis deudas» antes de armar el plan: aparece en la lista del 5, pero no se puede tocar; las demás sí."""
    ctx, pg, P = await nueva(b); info = {}
    try:
        await bienvenida(pg)
        await con_deuda_quitada_con_pago(P)
        d = await P.l5(); info['filas'] = [(r['name'], r['small'], r['amt'], r['tag'], r['tap'], r['chev'], r['chevDom']) for r in d['rows']]
        await P.foto('c18-paso5')
        quit_ = [r for r in d['rows'] if r['name'] == 'Todas mis deudas']
        ok(len(quit_) == 1, 'la deuda de la bienvenida con pago de este mes no aparece en la lista del 5', filas=info['filas'])
        ok(not quit_[0]['tap'] and quit_[0]['tag'] != 'BUTTON' and not quit_[0]['chev'], 'la fila de la deuda quitada parece tocable', fila=quit_[0])
        otras = [r for r in d['rows'] if r['name'] != 'Todas mis deudas']
        ok(len(otras) == 2 and all(r['tap'] for r in otras), 'las otras filas no son tocables', filas=info['filas'])
        # tocarla de verdad no hace nada
        antes = (await P.l5(), await P.paso())
        await pg.locator('#view .wz-rows .wz-row', has_text='Todas mis deudas').first.click()
        await P.quieta(500)
        ok(await P.paso() == 5 and not await pg.locator('#wName').count(), 'tocar la fila quitada abrió algo', **await P.contexto())
        # las otras siguen funcionando junto a ella
        await tocar_fila(P, 'Tarjeta BCR')
        ok(await P.paso() == 1 and (await P.campos())['wName'] == 'Tarjeta BCR', 'la fila de la tarjeta no abrió', **await P.contexto())
        await pg.click('#view [data-action=wiz-cancel-edit]')
        ok(await P.espera(5) == 5, 'Cancelar no volvió al 5', **await P.contexto())
        d2 = await P.l5()
        ok([r['name'] for r in d2['rows']] == [r['name'] for r in d['rows']], 'la lista cambió tras abrir y cancelar', antes=info['filas'], despues=[r['name'] for r in d2['rows']])
        sin_errores(P, info)
    finally:
        await ctx.close()
    return info


@caso
async def c19_columna_de_montos_con_la_fila_quitada(b):
    """Los montos de todas las filas (tocables o no) terminan en el mismo borde derecho de la columna."""
    ctx, pg, P = await nueva(b, W=390); info = {}
    try:
        await bienvenida(pg)
        await con_deuda_quitada_con_pago(P)
        r = await pg.evaluate('''()=>[...document.querySelectorAll('#view .wz-rows .wz-row')].map(r=>{const s=r.querySelector('strong').getBoundingClientRect(),q=r.getBoundingClientRect();return {name:(r.querySelector('span').childNodes[0]||{}).textContent,right:Math.round(s.right*10)/10,rowRight:Math.round(q.right*10)/10}})''')
        info['filas'] = r
        rights = sorted(set(x['right'] for x in r))
        ok(len(r) == 3, 'se esperaban 3 filas', filas=r)
        ok(rights[-1] - rights[0] <= 1.5, 'los montos de las filas no calzan en la misma columna', rights=rights, filas=r)
        sin_errores(P, info)
    finally:
        await ctx.close()
    return info


MEDIR_JS = '''(W)=>{const out=[];const v=document.getElementById('view');
 document.querySelectorAll('#view .wz-rows .wz-row').forEach(r=>{r.scrollIntoView({block:'center'});const q=r.getBoundingClientRect();
  const kids=[...r.children].map(k=>{const b=k.getBoundingClientRect();return {c:(k.className||k.tagName)+'',l:Math.round(b.left*10)/10,r:Math.round(b.right*10)/10,h:Math.round(b.height)}});
  const sp=r.querySelector('span'),st=r.querySelector('strong');
  const cx=q.left+q.width/2,cy=q.top+q.height/2,el=document.elementFromPoint(cx,cy);
  out.push({name:((sp&&sp.childNodes[0])||{}).textContent,l:Math.round(q.left*10)/10,r:Math.round(q.right*10)/10,h:Math.round(q.height),
   hijosFuera:kids.filter(k=>k.l<q.left-.6||k.r>q.right+.6).map(k=>k.c),
   textoCortado:sp?sp.scrollWidth>sp.clientWidth+1:false,montoCortado:st?st.scrollWidth>st.clientWidth+1:false,
   golpeaLaFila:!!(el&&r.contains(el)),tap:r.tagName==='BUTTON'||r.hasAttribute('data-action')});});
 return {out,docW:document.documentElement.scrollWidth,bodyW:document.body.scrollWidth,W};}'''


@caso
async def c20_filas_tocables_a_320_360_390(b):
    """A 320, 360 y 390 px las filas tocables (con nombres largos, sin espacios y montos grandes) no se salen ni se cortan, y se pueden tocar."""
    info = {}
    largos = ('Tarjeta de credito del Banco Nacional de Costa Rica clasica oro internacional',
              'TarjetaDeCreditoBancoNacionalCostaRicaClasicaOroInternacionalPlus')
    for W in (320, 360, 390):
        ctx, pg, P = await nueva(b, W=W)
        try:
            await bienvenida(pg)
            d1 = {'n': largos[0][:48], 't': 'card', 'bal': 12345678, 'apr': 38, 'min': 654321, 'due': 8}
            d2 = {'n': largos[1][:48], 't': 'loan', 'bal': 98765432, 'apr': 19, 'min': 1234567, 'due': 15}
            await armar(P, deudas=(d1, d2), mas=1500000)
            m = await pg.evaluate(MEDIR_JS, W); info['W%d' % W] = m
            await P.foto('c20-W%d-paso5' % W)
            ok(m['docW'] <= W and m['bodyW'] <= W, 'la página se ensancha', W=W, docW=m['docW'])
            ok(len(m['out']) == 2, 'se esperaban 2 filas', W=W, filas=len(m['out']))
            for f in m['out']:
                ok(f['l'] >= 0 and f['r'] <= W, 'una fila se sale de la pantalla', W=W, fila=f)
                ok(not f['hijosFuera'], 'algo de la fila se sale de ella', W=W, fila=f)
                ok(not f['textoCortado'] and not f['montoCortado'], 'nombre o monto cortado', W=W, fila=f)
                ok(f['golpeaLaFila'], 'el centro de la fila no recibe el toque (algo encima)', W=W, fila=f)
                ok(f['tap'], 'la fila no es tocable', W=W, fila=f)
            info['W%d_alto_fila' % W] = [f['h'] for f in m['out']]
            # tocarla de verdad a este ancho; la hoja de la deuda y su paso 2 también caben
            await pg.locator('#view .wz-rows .wz-row').first.click(); await P.quieta()
            ok(await P.paso() == 1, 'a %d px tocar la fila no abrió la deuda' % W, **await P.contexto())
            f = await pg.evaluate('''(W)=>[...document.querySelectorAll('#view input,#view button')].filter(e=>e.offsetParent).map(e=>{const q=e.getBoundingClientRect();return [e.id||e.dataset.action||e.className,Math.round(q.left),Math.round(q.right)]}).filter(x=>x[1]<-1||x[2]>W+1)''', W)
            ok(not f, 'a %d px algo de la deuda abierta se sale' % W, fuera=f)
            await pg.click('#view [data-action=wiz-cancel-edit]')
            ok(await P.espera(5) == 5, 'Cancelar no volvió al 5', W=W, **await P.contexto())
            await cambiar(P)
            f = await pg.evaluate('''(W)=>[...document.querySelectorAll('#view input,#view button')].filter(e=>e.offsetParent).map(e=>{const q=e.getBoundingClientRect();return [e.id||e.dataset.action||e.className,Math.round(q.left),Math.round(q.right)]}).filter(x=>x[1]<-1||x[2]>W+1)''', W)
            ok(not f, 'a %d px algo del paso 2 (Volver a tu plan) se sale' % W, fuera=f)
            sin_errores(P, info)
        finally:
            await ctx.close()
    return info


@caso
async def c21_sin_cambios_el_plan_termina_igual_que_antes(b):
    """Armar el plan sin tocar nada de lo nuevo termina como siempre: Empezar mi plan guarda lo mostrado.
       Bienvenida de 3 500 000 (como hasta a74c4c9; revisión de v7.55, indep 2): lo anotado (3 250 000) no la alcanza y «Faltan de anotar» se queda con
       250 000 y su pago en proporción (180 000 × 250 000 ÷ 3 500 000 = 12 857). El paso 5 la cuenta (spec 6l Q, arreglos de la revisión de v7.55):
       60 000 + 85 000 + 12 857 de pagos + 200 000 de más = 357 857, y eso es lo que se guarda."""
    ctx, pg, P = await nueva(b); info = {}
    try:
        await bienvenida(pg, '3500000'); await armar(P)
        d = await P.l5(); info['recibo'] = (d['pagos'], d['mas'], d['total'])
        fin = await terminar(P); info['guardado'] = fin
        ok(fin['budget'] == d['total_n'] == 357857, 'lo guardado no es lo que mostraba el 5', fin=fin, total=d['total'])
        ok(sorted(x['n'] for x in fin['debts']) == ['Faltan de anotar', 'Préstamo Coopenae', 'Tarjeta BCR'], 'deudas guardadas raras', fin=fin)
        sin_errores(P, info)
    finally:
        await ctx.close()
    return info


@caso
async def c22_recargar_en_el_5_despues_de_volver(b):
    """Después de «Volver a tu plan», recargar deja en el paso 5 con el mismo recibo."""
    ctx, pg, P = await nueva(b); info = {}
    try:
        await bienvenida(pg); await armar(P)
        await cambiar_a(P, '280000')      # 6l N: ahí mismo, en el 5
        antes = await P.l5()
        await pg.wait_for_timeout(400); await pg.reload(); await pg.wait_for_timeout(900)
        info['paso_tras_recargar'] = await P.espera(5)
        ok(info['paso_tras_recargar'] == 5, 'recargar en el 5 sacó del paso 5', **await P.contexto())
        despues = await P.l5()
        ok((antes['pagos'], antes['mas'], antes['total']) == (despues['pagos'], despues['mas'], despues['total']), 'el recibo cambió al recargar', antes=antes['rec'], despues=despues['rec'])
        ok(all(r['tap'] for r in despues['rows']), 'tras recargar las filas dejaron de ser tocables', filas=despues['rows'])
        sin_errores(P, info)
    finally:
        await ctx.close()
    return info


@caso
async def c23_atras_desde_la_deuda_abierta_en_el_5(b):
    """Con una deuda abierta desde el 5, «‹ Atrás» y el atrás del navegador cierran la deuda y dejan en el 5, sin cambiarla."""
    ctx, pg, P = await nueva(b); info = {}
    try:
        await bienvenida(pg); await armar(P)
        antes = await P.l5()
        strip = lambda x: [(r['name'], r['small'], r['amt']) for r in x['rows']] + [(r['l'], r['v']) for r in x['rec']]
        for via in ('boton', 'navegador'):
            await tocar_fila(P, 'Tarjeta BCR')
            ok(await P.paso() == 1, 'no abrió la deuda', via=via, **await P.contexto())
            await pg.fill('#wMin', '11111')
            if via == 'boton':
                await atras(P)
            else:
                await pg.wait_for_timeout(500); await pg.go_back(); await pg.wait_for_timeout(600)
            info['paso_' + via] = await P.espera(5)
            ok(info['paso_' + via] == 5, 'el atrás (%s) desde la deuda abierta no dejó en el paso 5' % via, **await P.contexto())
            ok(strip(await P.l5()) == strip(antes), 'el atrás (%s) cambió el plan' % via, antes=strip(antes), despues=strip(await P.l5()))
        sin_errores(P, info)
    finally:
        await ctx.close()
    return info


@caso
async def c24_cambiar_de_deuda_dentro_de_la_hoja_abierta_desde_el_5(b):
    """Abierta una deuda desde el 5, tocar otra en «Ya anotaste» y guardar también vuelve al 5."""
    ctx, pg, P = await nueva(b); info = {}
    try:
        await bienvenida(pg); await armar(P)
        await tocar_fila(P, 'Tarjeta BCR')
        ok(await P.paso() == 1, 'no abrió la deuda', **await P.contexto())
        await pg.locator('#view [data-action=wiz-edit]', has_text='Préstamo').first.click(); await P.quieta(350)
        c = await P.campos(); info['campos'] = c
        ok(c['wName'] == 'Préstamo Coopenae', 'no abrió la otra deuda', campos=c)
        await pg.fill('#wMin', '90000'); await pg.click('#view [data-action=wiz-add]')
        info['paso'] = await P.espera(5)
        ok(info['paso'] == 5, 'guardar la otra deuda no volvió al 5', **await P.contexto())
        d = await P.l5()
        ok(d['pagos_n'] == 60000 + 90000, 'el cambio no llegó al recibo', recibo=(d['pagos'], d['mas'], d['total']))
        sin_errores(P, info)
    finally:
        await ctx.close()
    return info


@caso
async def c25_quitar_una_y_ya_anote_vuelve_al_plan(b):
    """Desde el 5, quitar una de dos deudas y tocar «Ya anoté todas» vuelve al 5 (inferido del punto 1: lo abierto desde el 5 vuelve al 5)."""
    ctx, pg, P = await nueva(b); info = {}
    try:
        await bienvenida(pg); await armar(P)
        await tocar_fila(P, 'Tarjeta BCR')
        ok(await P.paso() == 1, 'no abrió la deuda', **await P.contexto())
        await pg.locator('#view [data-action=wiz-rm]').first.click(); await P.quieta(350)
        await pg.click('#view [data-action=wiz-next]'); await P.quieta(500)
        info['paso'] = await P.espera(5)
        ok(info['paso'] == 5, '«Ya anoté todas» tras quitar una deuda no volvió al 5', **await P.contexto())
        d = await P.l5(); info['filas'] = [(r['name'], r['small'], r['amt']) for r in d['rows']]
        ok(len(d['rows']) == 1 and d['rows'][0]['name'] == 'Préstamo Coopenae', 'la deuda quitada sigue en la lista', filas=info['filas'])
        fin = await terminar(P); info['guardado'] = fin
        ok([x['n'] for x in fin['debts']] == ['Préstamo Coopenae'], 'lo guardado no es solo la deuda que quedó', fin=fin)
        sin_errores(P, info)
    finally:
        await ctx.close()
    return info


@caso
async def c26_agregar_desde_el_5_hace_aparecer_la_eleccion(b):
    """Desde el 5 se quita una deuda y se anotan dos tarjetas nuevas: aparece la elección de camino y se pasa por el 4."""
    ctx, pg, P = await nueva(b); info = {}
    try:
        await bienvenida(pg); await a_cuotas(P)
        await tocar_fila(P, 'Tarjeta BCR')
        ok(await P.paso() == 1, 'no abrió la deuda', **await P.contexto())
        await pg.locator('#view [data-action=wiz-rm]', has_text='').first.click(); await P.quieta(350)   # quita la tarjeta (la primera de la lista)
        await anotar(pg, dict(TARJ, n='Tarjeta nueva A', bal=500000, min=30000, apr=30))
        await anotar(pg, dict(TARJ, n='Tarjeta nueva B', bal=700000, min=40000, apr=35))
        info['botones'] = await P.acciones()
        await pg.click('#view [data-action=wiz-next]'); await P.quieta(600)
        info['paso_tras_ya_anote'] = await P.paso()
        ok(info['paso_tras_ya_anote'] == 4, 'aparece la elección de camino y no se pasó por el paso 4', **await P.contexto())
        await pg.click('#view [data-action=wiz-choose]')
        ok(await P.espera(5) == 5, 'no llegó al 5', **await P.contexto())
        fin = await terminar(P); info['guardado'] = fin
        ok(sorted(x['n'] for x in fin['debts']) == ['Compra TV', 'Tarjeta nueva A', 'Tarjeta nueva B'], 'deudas guardadas raras', fin=fin)
        sin_errores(P, info)
    finally:
        await ctx.close()
    return info


@caso
async def c27_el_historial_sigue_sano_tras_guardar_una_deuda(b):
    """Tocar una deuda, guardar, y el atrás del navegador es el de siempre: 5 → 4 → 3."""
    ctx, pg, P = await nueva(b); info = {}
    try:
        await bienvenida(pg); await armar(P)
        await tocar_fila(P, 'Tarjeta BCR')
        ok(await P.paso() == 1, 'no abrió la deuda', **await P.contexto())
        await pg.fill('#wMin', '66000'); await pg.click('#view [data-action=wiz-add]')
        ok(await P.espera(5) == 5, 'Guardar cambios no volvió al 5', **await P.contexto())
        await pg.wait_for_timeout(600)
        pasos = []
        for _ in range(2):
            await pg.go_back(); await pg.wait_for_timeout(500); pasos.append(await P.paso())
        info['pasos'] = pasos
        ok(pasos == [4, 3], 'tras guardar una deuda, el atrás del navegador no baja 4, 3', pasos=pasos)
        sin_errores(P, info)
    finally:
        await ctx.close()
    return info


@caso
async def c28_atras_del_navegador_abriendo_desde_deudas(b):
    """Armá tu plan abierto desde la pestaña Deudas (un nivel de historial más): Cambiar → atrás del navegador → 5; Volver con el botón → 5."""
    ctx, pg, P = await nueva(b); info = {}
    try:
        await bienvenida(pg); await armar(P, desde='debts')
        await cambiar_a(P, '215000')      # 6l N: ahí mismo, en el 5; no suma un nivel de historial
        await pg.wait_for_timeout(500); await pg.go_back(); await pg.wait_for_timeout(600)
        info['tras_atras_nav'] = await P.espera(4)
        ok(info['tras_atras_nav'] == 4, 'desde Deudas, el atrás del navegador, tras cambiar Lo de más, no fue del 5 al 4', **await P.contexto())
        # y con el botón: ir al 5 otra vez, Cambiar, Volver
        await pg.click('#view [data-action=wiz-choose]'); ok(await P.espera(5) == 5, 'no llegó al 5', **await P.contexto())
        await cambiar_a(P, '210000')
        info['con_boton'] = await P.paso()
        ok(info['con_boton'] == 5, 'desde Deudas, cambiar Lo de más no dejó en el 5', **await P.contexto())
        fin = await terminar(P); info['guardado'] = fin
        ok(fin['budget'] == 145000 + 210000, 'lo guardado no es el monto nuevo', fin=fin)
        info['pestana_al_terminar'] = await pg.evaluate("tab")
        sin_errores(P, info)
    finally:
        await ctx.close()
    return info


@caso
async def c29_teclado_y_lector_de_pantalla(b):
    """Las filas tocables son botones con nombre (teclado y lector); la fila de la deuda quitada no es un botón."""
    ctx, pg, P = await nueva(b); info = {}
    try:
        await bienvenida(pg)
        await con_deuda_quitada_con_pago(P)
        for nm in ('Tarjeta BCR', 'Préstamo Coopenae'):
            n = await pg.get_by_role('button', name=re.compile(nm)).count()
            info['botones_' + nm] = n
            ok(n == 1, 'la fila de %s no es un botón con nombre (lector de pantalla)' % nm, cuantos=n)
        q = await pg.get_by_role('button', name=re.compile('Todas mis deudas')).count()
        info['botones_Todas mis deudas'] = q
        ok(q == 0, 'la fila de la deuda quitada es un botón para el lector de pantalla', cuantos=q)
        # teclado: enfocar la fila y Enter abre esa deuda; Escape/Atrás no hace falta
        await pg.get_by_role('button', name=re.compile('Préstamo Coopenae')).focus()
        await pg.keyboard.press('Enter'); await P.quieta(450)
        ok(await P.paso() == 1 and (await P.campos())['wName'] == 'Préstamo Coopenae', 'Enter sobre la fila no abrió la deuda', **await P.contexto())
        await pg.click('#view [data-action=wiz-cancel-edit]')
        ok(await P.espera(5) == 5, 'Cancelar no volvió al 5', **await P.contexto())
        # el orden de tabulación no se salta la fila quitada ni se queda atrapado: se recorre con Tab hasta «Empezar mi plan»
        await pg.evaluate("document.activeElement&&document.activeElement.blur();window.scrollTo(0,0)")
        vistos = []
        for _ in range(14):
            await pg.keyboard.press('Tab')
            vistos.append(await pg.evaluate("(document.activeElement.dataset.action||document.activeElement.tagName)+':'+(document.activeElement.textContent||'').trim().replace(/\\s+/g,' ').slice(0,18)"))
            if vistos[-1].startswith('wiz-finish'):
                break
        info['tab'] = vistos
        ok(any(v.startswith('wiz-finish') for v in vistos), 'con Tab no se llega a «Empezar mi plan»', vistos=vistos)
        ok(sum(1 for v in vistos if v.startswith('wiz-edit5')) == 2, 'con Tab deberían pasar exactamente las dos filas tocables', vistos=vistos)
        sin_errores(P, info)
    finally:
        await ctx.close()
    return info


@caso
async def c30_un_nombre_con_html_se_ve_como_texto(b):
    """Un nombre con HTML (regla 6: esc()) sale como texto en la fila nueva, no se ejecuta, y la fila abre esa deuda con el nombre intacto."""
    ctx, pg, P = await nueva(b); info = {}
    try:
        await bienvenida(pg)
        raro = '<b>x</b><img src=x onerror=window.__pwn=1>'
        await armar(P, deudas=(dict(TARJ, n=raro), PREST))
        await pg.wait_for_timeout(400)
        r = await pg.evaluate("""()=>{const rs=[...document.querySelectorAll('#view .wz-rows .wz-row')];return {pwn:typeof window.__pwn,imgs:document.querySelectorAll('#view .wz-rows img').length,bolds:document.querySelectorAll('#view .wz-rows b').length,
          nombres:rs.map(r=>r.querySelector('span').childNodes[0].textContent.trim()),ids:rs.map(r=>r.dataset.id||null)}}""")
        info['r'] = r
        ok(r['pwn'] == 'undefined' and r['imgs'] == 0 and r['bolds'] == 0, 'el nombre se ejecutó como HTML en la fila', r=r)
        ok(raro[:40] in r['nombres'], 'el nombre (cortado en 40, tope de 6l N) no se ve como texto literal en la fila', r=r)
        await pg.locator('#view .wz-rows .wz-row').first.click(); await P.quieta()
        ok(await P.paso() == 1 and (await P.campos())['wName'] == raro[:40], 'la fila no abrió la deuda con su nombre exacto (cortado en 40)', **await P.contexto(), campos=await P.campos())
        await pg.click('#view [data-action=wiz-add]')
        ok(await P.espera(5) == 5, 'Guardar cambios no volvió al 5', **await P.contexto())
        fin = await terminar(P); info['guardado'] = fin
        ok(any(x['n'] == raro[:40] for x in fin['debts']), 'el nombre guardado cambió', fin=fin)
        ok(await pg.evaluate("typeof window.__pwn") == 'undefined', 'el nombre se ejecutó al terminar')
        sin_errores(P, info)
    finally:
        await ctx.close()
    return info


@caso
async def c31_noche_y_estilo_igual_al_de_tu_plan(b):
    """De noche (con el botón de Ajustes) las filas tocables se leen; se mide el contraste y el estilo contra la fila tocable de Tu plan (solo se informa)."""
    ctx, pg, P = await nueva(b); info = {}
    try:
        await bienvenida(pg)
        await pg.click('[data-action=settings]'); await pg.wait_for_timeout(400)
        await pg.evaluate("(()=>{const b=document.querySelector('#view .aj-grupo[data-g=app] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla app (fila 45, 6v8.40)');b.click()})()"); await pg.click('#sheet.open .door[data-k=theme]'); await pg.wait_for_timeout(450)   # 16a (6l Q): Tema abre su hoja chica
        await pg.click('#sheet [data-action=theme-set]:has-text("Oscuro")'); await pg.wait_for_timeout(250)
        await pg.click('#shade', position={'x': 195, 'y': 8}); await pg.wait_for_timeout(450)
        await pg.click('#sheet.open .set-back [data-action=sheet-back]'); await pg.wait_for_timeout(450)   # fila 45 (6v8.40): la hoja vuelve a «Preferencias»; su «Atrás», a Ajustes
        await pg.click('[data-action=set-close]'); await pg.wait_for_timeout(450)   # spec 6l T4d: Ajustes es una pantalla; se sale con «‹ Atrás»
        info['fondo_pagina'] = await pg.evaluate("getComputedStyle(document.body).backgroundColor")
        _m = [int(x) for x in re.findall(r'\d+', info['fondo_pagina'])[:3]]
        ok(sum(_m) / 3 < 90, 'el tema oscuro no se aplicó (la página sigue clara)', fondo=info['fondo_pagina'])
        await armar(P)
        await P.foto('c31-noche-paso5')
        JS = """(sel)=>{const lum=c=>{const m=c.match(/[\\d.]+/g).map(Number);const f=v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)};return .2126*f(m[0])+.7152*f(m[1])+.0722*f(m[2])};
          const bg=e=>{while(e){const c=getComputedStyle(e).backgroundColor;const m=c.match(/[\\d.]+/g);if(m&&(m.length<4||+m[3]>.5))return c;e=e.parentElement}return 'rgb(0,0,0)'};
          const rat=(a,b)=>{const x=lum(a),y=lum(b);return Math.round((Math.max(x,y)+.05)/(Math.min(x,y)+.05)*100)/100};
          const r=document.querySelector(sel);if(!r)return null;const ch=r.querySelector('.chev')||r.querySelector('[aria-hidden]');const nm=r.querySelector('span'),st=r.querySelector('strong');
          const B=bg(r);const cs=ch?getComputedStyle(ch):null;
          return {fondo:B,nombre:rat(getComputedStyle(nm).color,B),monto:rat(getComputedStyle(st).color,B),chev:ch?rat(cs.color,B):null,chevFont:cs?cs.fontSize:null,cursor:getComputedStyle(r).cursor,alto:Math.round(r.getBoundingClientRect().height),glifo:ch?ch.textContent.trim():null,radio:getComputedStyle(r).borderRadius}}"""
        paso5 = await pg.evaluate(JS, '#view .wz-rows .wz-row')
        info['paso5_noche'] = paso5
        ok(paso5 and paso5['nombre'] >= 4.5 and paso5['monto'] >= 4.5, 'de noche el nombre o el monto de la fila no se lee (contraste < 4.5)', fila=paso5)
        ok(paso5['chev'] is not None and paso5['chev'] >= 3, 'de noche el chevrón de la fila no se ve (contraste < 3)', fila=paso5)
        # la fila tocable de Tu plan (Deudas → «Cuánto va a cada deuda»): mismo glifo y mismo cursor (solo se informa si cambia)
        fin = await terminar(P)
        await pg.click('[data-tab=debts]'); await pg.wait_for_timeout(500)
        # v7.64 · spec 6m.4 g: «Cuánto va a cada deuda este mes» es su propia tarjeta (#splitCard); '#view [data-action=dhist]' ya cae en la tarjeta del carrusel (sin monto en <strong>)
        tuplan = await pg.evaluate(JS, '#view #splitCard .wz-row[data-action=dhist]')
        info['tu_plan_noche'] = tuplan
        ok(tuplan, 'no hay fila tocable en «Cuánto va a cada deuda este mes» (#splitCard)')
        info['avisos'] = []
        if tuplan:
            for k in ('glifo', 'cursor', 'chevFont'):
                if tuplan.get(k) != paso5.get(k):
                    info['avisos'].append('%s: paso 5 = %r, Tu plan = %r' % (k, paso5.get(k), tuplan.get(k)))
        sin_errores(P, info)
    finally:
        await ctx.close()
    return info


@caso
async def c32_sin_deudas_ninguna_salida_lleva_al_5(b):
    """Con todas las deudas quitadas desde la hoja abierta en el 5, ni «‹ Atrás» ni el atrás del navegador llevan al 5 (sale el error y nada se guarda).
    Además se informa (sin fallar) si queda alguna salida: el spec no la pide, pero una persona sin deudas en el formulario tiene que poder irse."""
    info = {'avisos': []}
    for via in ('boton', 'navegador', 'logo'):
        ctx, pg, P = await nueva(b)
        try:
            await bienvenida(pg); await armar(P)
            await tocar_fila(P, 'Tarjeta BCR')
            ok(await P.paso() == 1, 'no abrió la deuda', **await P.contexto())
            n = 0
            while await pg.locator('#view [data-action=wiz-rm]').count() and n < 6:
                await pg.locator('#view [data-action=wiz-rm]').first.click(); await P.quieta(300); n += 1
            ok(n == 2, 'no se quitaron las dos deudas', quitadas=n)
            if via == 'boton':
                await atras(P)
            elif via == 'navegador':
                await pg.wait_for_timeout(500); await pg.go_back(); await pg.wait_for_timeout(600)
            else:
                await pg.click('[data-action=home]'); await pg.wait_for_timeout(600)
            p = await P.paso()
            en_plan = await pg.locator('#view [data-action=wiz-finish]').count()
            err = (await P.err()).strip()
            info[via] = {'paso': p, 'error': err, 'sigue_en_armar_tu_plan': p is not None}
            if via != 'logo':
                ok(p != 5 and not en_plan, 'sin deudas, «%s» llevó al paso 5 (plan vacío)' % via, **await P.contexto())
                ok(p == 1 and re.search(r'al menos una deuda', err, re.I), 'sin deudas, «%s» no mostró el error de siempre' % via, paso=p, error=err)
            # armar el plan no cambia nada hasta el final: la deuda de la bienvenida sigue ahí
            info[via]['deudas_guardadas'] = await pg.evaluate("S.debts.map(d=>d.name)")
            ok(info[via]['deudas_guardadas'] == ['Todas mis deudas'], 'quitar deudas en Armá tu plan cambió lo guardado', guardado=info[via]['deudas_guardadas'])
            if p is not None:
                info['avisos'].append('«%s» deja en Armá tu plan (paso %s) sin deudas: no hay salida salvo anotar una deuda' % (via, p))
            sin_errores(P, info)
        finally:
            await ctx.close()
    return info


CUENTA_JS = """()=>{window.__r=0;const o=renderWiz;renderWiz=function(){window.__r++;return o.apply(this,arguments)};return 1}"""   # solo CUENTA cuántas veces se dibuja; no cambia nada


@caso
async def c33_quitar_la_unica_deuda_desde_el_5_deja_salir(b):
    """(L1, revisión del 2 oct) Con UNA deuda: paso 5 → tocarla → «Quitar». Spec L.5: sale «Anotá al menos una deuda.» y no vuelve al 5 (c32).
    Pero la persona tiene que poder SALIR de Armá tu plan por las tres vías: «‹ Atrás» (llega al paso 0, donde está «Ahora no»), el atrás del
    navegador y recargar (y de ahí Atrás). Antes del arreglo cada vía devolvía al paso 1 con el mismo error, sin salida, y cada atrás del
    navegador dibujaba la pantalla 12 veces seguidas (aquí se cuentan las llamadas a renderWiz)."""
    info = {}; fallos = []   # cada vía se prueba aparte: si una falla, las otras se corren igual y el fallo las nombra a todas
    MAX_DIBUJOS = 4   # una vuelta de pantalla debería dibujar 1 vez (a veces 2: el historial y la pantalla); 12 era el error

    async def hasta_quitar():
        ctx, pg, P = await nueva(b)
        await bienvenida(pg); await armar(P, deudas=(TARJ,), mas=20000)
        ok(await P.paso() == 5, 'con una sola deuda no llegó al paso 5', **await P.contexto())
        await tocar_fila(P, 'Tarjeta BCR')
        ok(await P.paso() == 1, 'tocar la deuda no la abrió en el paso 1', **await P.contexto())
        await pg.click('#view [data-action=wiz-rm]'); await P.quieta(400)
        ok(await P.paso() == 1 and not await pg.locator('#view [data-action=wiz-rm]').count(), 'Quitar no dejó el paso 1 sin deudas', **await P.contexto())
        await pg.evaluate(CUENTA_JS)
        return ctx, pg, P

    async def dibujos(pg):
        return await pg.evaluate('window.__r')

    async def sale_por_ahora_no(P, via):
        ok('wiz-exit:Ahora no' in await P.acciones(), '«%s»: en el paso 0 no está «Ahora no»' % via, **await P.contexto())
        await P.pg.click('#view [data-action=wiz-exit]'); await P.quieta(600)
        ok(await P.paso() is None, '«%s»: «Ahora no» no sacó de Armá tu plan' % via, **await P.contexto())
        ok(await P.pg.evaluate("S.debts.map(d=>d.name)") == ['Todas mis deudas'], '«%s»: salir cambió lo guardado' % via)

    # (a) el botón «‹ Atrás»
    ctx, pg, P = await hasta_quitar()
    try:
        await atras(P)
        e = (await P.err()).strip()
        info['boton_1'] = {'paso': await P.paso(), 'error': e}
        ok(info['boton_1']['paso'] == 1 and re.search(r'al menos una deuda', e, re.I), 'botón: el primer Atrás sin deudas no mostró el error del spec', **info['boton_1'])
        await atras(P)
        info['boton_2'] = {'paso': await P.paso(), 'acciones': await P.acciones()}
        ok(info['boton_2']['paso'] == 0, 'botón: el segundo «‹ Atrás» no llegó al paso 0 (sin salida de Armá tu plan)', **info['boton_2'])
        info['boton_dibujos'] = await dibujos(pg)
        ok(info['boton_dibujos'] <= MAX_DIBUJOS, 'botón: dibujó la pantalla demasiadas veces', dibujos=info['boton_dibujos'])
        await sale_por_ahora_no(P, 'botón')
        sin_errores(P, info)
    except Fallo as e:
        fallos.append(str(e))
    finally:
        await ctx.close()

    # (b) el atrás del navegador
    ctx, pg, P = await hasta_quitar()
    try:
        await pg.go_back(); await pg.wait_for_timeout(700)
        info['nav_1'] = {'paso': await P.paso(), 'error': (await P.err()).strip(), 'dibujos': await dibujos(pg)}
        ok(info['nav_1']['paso'] == 1 and re.search(r'al menos una deuda', info['nav_1']['error'], re.I), 'navegador: el primer atrás sin deudas no mostró el error del spec', **info['nav_1'])
        ok(info['nav_1']['dibujos'] <= MAX_DIBUJOS, 'navegador: un solo atrás dibujó la pantalla %d veces seguidas' % info['nav_1']['dibujos'], **info['nav_1'])
        await pg.go_back(); await pg.wait_for_timeout(700)
        info['nav_2'] = {'paso': await P.paso(), 'dibujos': await dibujos(pg)}
        ok(info['nav_2']['paso'] == 0, 'navegador: el segundo atrás no llegó al paso 0 (sin salida)', **info['nav_2'], **{'acc': await P.acciones()})
        ok(info['nav_2']['dibujos'] <= 2 * MAX_DIBUJOS, 'navegador: dos atrás dibujaron demasiadas veces', **info['nav_2'])
        await sale_por_ahora_no(P, 'navegador')
        sin_errores(P, info)
    except Fallo as e:
        fallos.append(str(e))
    finally:
        await ctx.close()

    # (c) recargar; de ahí «‹ Atrás» tiene que llevar al paso 0
    ctx, pg, P = await hasta_quitar()
    try:
        await pg.reload(); await pg.wait_for_timeout(800)
        info['recarga'] = {'paso': await P.paso(), 'acciones': await P.acciones()}
        ok(info['recarga']['paso'] in (0, 1), 'recargar: no volvió a Armá tu plan sin deudas (salió a otro lado o quedó en un paso raro)', **info['recarga'])
        n = 0
        while await P.paso() not in (0, None) and n < 3:
            await atras(P); n += 1
        info['recarga_atras_clics'] = n
        ok(await P.paso() == 0 and n <= 2, 'recargar: «‹ Atrás» no llegó al paso 0 en dos clics (sin salida)', clics=n, **await P.contexto())
        await sale_por_ahora_no(P, 'recargar')
        sin_errores(P, info)
    except Fallo as e:
        fallos.append(str(e))
    finally:
        await ctx.close()
    ok(not fallos, 'salir de Armá tu plan sin deudas: fallan %d de 3 vías' % len(fallos), vias=fallos)
    return info



# ==================================================================================================================
# Casos de spec 6l N (Wilmer, 3 oct): «Lo de más» ahí mismo (c34, c35) y el logo vuelve a Hoy (c36–c38). Escritos solo desde el spec.
RECIBO_JS = """() => { const e = document.getElementById('wMore5'); if (!e) return null; const r = e.getBoundingClientRect(), p = document.getElementById('wSum').getBoundingClientRect();
  return {l: Math.round(r.left), r: Math.round(r.right), w: Math.round(r.width), h: Math.round(r.height), pl: Math.round(p.left), pr: Math.round(p.right), docW: document.documentElement.scrollWidth, W: innerWidth}; }"""


@caso
async def c34_lo_de_mas_ahi_mismo_a_320_y_390(b):
    """6l N: a 390 y a 320 el campo de «Lo de más» queda dentro de la pantalla y del recibo, sin scroll horizontal. Intro guarda; un toque afuera guarda;
       VACÍO (con Intro o saliendo) deja lo que había; Escape no cambia. Siempre en el paso 5."""
    info = {}
    for W in (390, 320):
        ctx, pg, P = await nueva(b, W, 844 if W == 390 else 568)
        try:
            await bienvenida(pg); await armar(P)
            await cambiar(P)
            m = await pg.evaluate(RECIBO_JS); info['campo_%d' % W] = m
            ok(m and m['l'] >= 0 and m['r'] <= m['W'] and m['l'] >= m['pl'] - 1 and m['r'] <= m['pr'] + 1 and m['docW'] <= m['W'], 'el campo se sale de la pantalla o del recibo', W=W, m=m)
            ok(m['w'] >= 80 and m['h'] >= 36, 'el campo es demasiado chico para tocarlo', W=W, m=m)
            await pg.keyboard.press('Escape'); await P.quieta()
            # 1) Intro con 310 000
            await cambiar_a(P, '310000')
            d = await P.l5(); ok(d['mas_n'] == 310000 and d['total_n'] == 455000, 'Intro no guardó', W=W, recibo=d['rec'])
            # 2) un toque afuera con 270 000
            await cambiar_a(P, '270000', como='afuera')
            d = await P.l5(); ok(d['mas_n'] == 270000 and d['total_n'] == 415000, 'un toque afuera no guardó', W=W, recibo=d['rec'])
            # 3) vacío + Intro deja lo que había
            await cambiar(P); await pg.keyboard.press('Enter'); await P.quieta()
            ok(await P.paso() == 5, 'vacío + Intro sacó del paso 5', W=W)
            d = await P.l5(); ok(d['mas_n'] == 270000, 'vacío + Intro cambió el monto', W=W, recibo=d['rec'])
            # 4) vacío + salir del campo deja lo que había
            await cambiar(P); await pg.click('#view h1, #view .onb-q'); await P.quieta()
            ok(await P.paso() == 5, 'vacío + salir sacó del paso 5', W=W)
            d = await P.l5(); ok(d['mas_n'] == 270000 and d['total_n'] == 415000, 'vacío + salir cambió el monto', W=W, recibo=d['rec'])
            # 5) Escape con algo escrito no cambia
            await cambiar(P); await pg.fill('#wMore5', '999999'); await pg.keyboard.press('Escape'); await P.quieta()
            d = await P.l5(); ok(await P.paso() == 5 and d['mas_n'] == 270000, 'Escape cambió el monto o sacó del paso 5', W=W, recibo=d['rec'])
            ok(await pg.locator('#wMore5').count() == 0 and await pg.locator('#wSum button').count() == 1, 'tras Escape el campo no volvió a ser el monto con «Cambiar»', W=W)
            # al terminar, lo guardado es el último monto bueno
            fin = await terminar(P); info['guardado_%d' % W] = fin['budget']
            ok(fin['budget'] == 145000 + 270000, 'lo guardado no es el último monto', W=W, fin=fin)
            ok(not P.errs, 'errores de consola', errores=P.errs)
        finally:
            await ctx.close()
    info['errores'] = []
    return info


@caso
async def c35_lo_de_mas_ahi_mismo_otros_montos(b):
    """6l N: montos que no son un entero simple: con coma de miles («150,000»), con letras («abc»: no deja NaN), muy grande (sin «1e+21» ni NaN)."""
    ctx, pg, P = await nueva(b); info = {}
    try:
        await bienvenida(pg); await armar(P)
        await cambiar_a(P, '150,000'); d = await P.l5(); info['coma'] = d['mas']
        ok(d['mas_n'] == 150000, 'la coma de miles no se leyó como 150 000', recibo=d['rec'])
        await cambiar_a(P, 'abc'); d = await P.l5(); info['info_letras_dejan'] = d['mas']      # el spec no dice qué pasa con letras (vacío deja lo que había; «abc» no es vacío): solo se informa
        ok('NaN' not in d['mas'] and d['total_n'] == d['pagos_n'] + d['mas_n'], 'unas letras dejaron NaN o un recibo que no cuadra', recibo=d['rec'])
        await cambiar_a(P, '9' * 25); d = await P.l5(); info['enorme'] = d['mas']
        txt = await pg.evaluate("document.getElementById('view').innerText")
        ok('e+' not in txt and 'NaN' not in txt, 'un monto enorme dejó «e+» o NaN en pantalla', recibo=d['rec'])
        sin_errores(P, info)
    finally:
        await ctx.close()
    return info


@caso
async def c36_logo_desde_armar_tu_plan_y_reabrir(b):
    """6l N: el logo lleva a Hoy desde Armá tu plan (pasos 5 y 1, también con un campo a medias); lo que llevabas queda y la tarjeta «Armá tu plan» lo retoma en el mismo
       paso con el mismo recibo; si entre tanto cambió un dato (un pago), empieza de cero (paso 0)."""
    ctx, pg, P = await nueva(b); info = {}
    try:
        await bienvenida(pg); await armar(P)
        await cambiar_a(P, '300000')
        antes = await P.l5()
        await pg.click('header [data-action=home]'); await P.quieta(700)
        info['tras_logo_5'] = await pg.evaluate("({tab, wiz: !!document.querySelector('.wiz'), h1: (document.querySelector('#view h1')||{}).textContent})")
        ok(info['tras_logo_5']['tab'] == 'today' and not info['tras_logo_5']['wiz'], 'el logo no llevó a Hoy desde el paso 5', r=info['tras_logo_5'])
        await pg.click('#view [data-action=wiz-open]'); await P.quieta(700)
        info['reabrir_paso'] = await P.paso()
        ok(info['reabrir_paso'] == 5, 'al reabrir no sigue en el paso 5', **await P.contexto())
        d = await P.l5(); ok((d['pagos'], d['mas'], d['total']) == (antes['pagos'], antes['mas'], antes['total']), 'al reabrir el recibo cambió', antes=antes['rec'], despues=d['rec'])
        # desde el paso 1, con una deuda a medias escrita en el formulario
        for _ in range(4):
            await pg.click('#view .onb-back'); await P.quieta()
        ok(await P.espera(1) == 1, 'no llegó al paso 1', **await P.contexto())
        await pg.fill('#wName', 'A medias'); await pg.fill('#wBal', '12345')
        await pg.click('header [data-action=home]'); await P.quieta(700)
        ok(await pg.evaluate("tab") == 'today' and not await pg.locator('.wiz').count(), 'el logo no llevó a Hoy desde el paso 1')
        await pg.click('#view [data-action=wiz-open]'); await P.quieta(700)
        info['reabrir_paso_1'] = await P.paso()
        ok(info['reabrir_paso_1'] == 1, 'al reabrir no sigue en el paso 1', **await P.contexto())
        info['lista_paso_1'] = await pg.evaluate("[...document.querySelectorAll('#view [data-action=wiz-edit]')].map(e=>e.textContent.trim().replace(/\\s+/g,' '))")
        ok(len(info['lista_paso_1']) == 2, 'se perdieron las deudas ya anotadas', lista=info['lista_paso_1'])
        # un dato cambió: un pago desde Hoy
        await pg.click('header [data-action=home]'); await P.quieta(700)
        await pg.click('#view [data-action=pay]'); await P.quieta(500); await pg.click('#sheet [data-action=pay-confirm]'); await P.quieta(900)
        await pg.evaluate("closeSheet(true)"); await P.quieta(400)
        ok(await pg.locator('#view [data-action=wiz-open]').count() == 1, 'no está la tarjeta Armá tu plan')
        await pg.click('#view [data-action=wiz-open]'); await P.quieta(700)
        info['reabrir_tras_cambio'] = await P.paso()
        ok(info['reabrir_tras_cambio'] == 0, 'con los datos cambiados, Armá tu plan no empezó de cero', **await P.contexto())
        sin_errores(P, info)
    finally:
        await ctx.close()
    return info


@caso
async def c37_logo_con_el_campo_de_lo_de_mas_abierto(b):
    """6l N: tocar el logo con el campo de «Lo de más» abierto y un monto escrito es «salir del campo»: el monto se guarda (como con un toque afuera o Tab) y sigue al reabrir."""
    ctx, pg, P = await nueva(b); info = {}
    try:
        await bienvenida(pg); await armar(P)
        await cambiar(P); await pg.fill('#wMore5', '250000')
        await pg.click('header [data-action=home]'); await P.quieta(700)
        ok(await pg.evaluate("tab") == 'today' and not await pg.locator('.wiz').count(), 'el logo no llevó a Hoy con el campo abierto')
        await pg.click('#view [data-action=wiz-open]'); await P.quieta(700)
        ok(await P.paso() == 5, 'al reabrir no sigue en el paso 5', **await P.contexto())
        d = await P.l5(); info['recibo'] = d['rec']
        ok(d['mas_n'] == 250000, 'el monto escrito se perdió al tocar el logo (en cambio, un toque afuera o Tab sí lo guardan)', recibo=d['rec'])
        sin_errores(P, info)
    finally:
        await ctx.close()
    return info


@caso
async def c38_logo_en_la_bienvenida_no_hace_nada(b):
    """6l N: en la bienvenida (y en sus preguntas) el logo no hace nada: sigue en la misma pantalla con lo escrito."""
    ctx, pg, P = await nueva(b); info = {}
    try:
        n = await pg.locator('header [data-action=home]').count()
        info['logo_en_bienvenida'] = n
        if n:
            await pg.click('header [data-action=home]'); await P.quieta(500)
        ok(await pg.evaluate("document.body.classList.contains('onb-mode')&&onbStep===0&&!!document.querySelector('.onb-barrio .bz-escena')"), 'el logo sacó de la bienvenida')  # v7.98 (spec 6av = 6p): la bienvenida es la calle, ya no la casa de .onb-art
        await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await P.quieta(400)
        if await pg.locator('#onbName').count():
            await pg.click('[data-action=onb-skip]'); await P.quieta(400)
        await pg.fill('#onbIn', '4200000')
        if n:
            await pg.click('header [data-action=home]'); await P.quieta(500)
        info['paso_onb'] = await pg.evaluate("onbStep")
        ok(await pg.evaluate("document.body.classList.contains('onb-mode')&&document.getElementById('onbIn')&&document.getElementById('onbIn').value") == '4,200,000', 'el logo sacó de la pregunta o borró lo escrito')
        ok(await pg.evaluate("S.onboarded") is False, 'el logo marcó la bienvenida como hecha')
        sin_errores(P, info)
    finally:
        await ctx.close()
    return info


async def principal():
    global URL
    carpeta = carpeta_app()
    srv, URL = servir(carpeta)
    R, fallos = {}, {}
    print(json.dumps({'app': carpeta, 'url': URL, 'chrome': CHROME}, ensure_ascii=False), flush=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for f in CASOS:
            if SOLO and not any(f.__name__.startswith(s) for s in SOLO):
                continue
            try:
                info = await f(b)
                R[f.__name__] = {'ok': True, **info}
            except Fallo as e:
                fallos[f.__name__] = str(e)
                R[f.__name__] = {'ok': False, 'fallo': str(e)}
            except Exception as e:   # un error de la prueba o un tiempo agotado también cuenta como fallo, con su causa
                fallos[f.__name__] = 'EXCEPCION %s: %s' % (type(e).__name__, str(e).splitlines()[0][:300])
                R[f.__name__] = {'ok': False, 'fallo': fallos[f.__name__], 'traza': traceback.format_exc().splitlines()[-4:]}
            print(json.dumps({f.__name__: R[f.__name__]}, ensure_ascii=False, default=str), flush=True)
        await b.close()
    srv.shutdown()
    print(json.dumps({'resumen': {'pasan': [k for k, v in R.items() if v['ok']], 'fallan': list(fallos)}}, ensure_ascii=False), flush=True)
    assert not fallos, 'FALLAN %d de %d: %s' % (len(fallos), len(R), ', '.join(fallos))


if __name__ == '__main__':
    asyncio.run(principal())
