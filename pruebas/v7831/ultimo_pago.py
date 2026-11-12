"""ultimo_pago.py · prueba de la v7.83.1, spec 6z.8 «Al pagar lo último del mes, Hoy no brinca ni el consejo tapa las pestañas».

PUESTA AL DÍA (v7.91, spec 6ai.2.2): ya no hay transición de vistas; el redibujo de la pila no lleva transition(). Lo que se mide es lo mismo, pero durante la
salida de la pila: la tarjeta pagada sale como una copia quieta (.pila-out, 700 ms, hacia la derecha) y (1) la franja de las pestañas queda igual que con la
pantalla quieta, (2) los píxeles del «Ya pagué» viejo (magenta) no salen del rectángulo de esa copia (su getBoundingClientRect en cada cuadro, en vez de la caja de
vt-focus). Donde abajo dice «transición», «vt-focus» o «vt-tip», léase esa salida. Controles nuevos: salió la copia y no se pidió ninguna startViewTransition.
(B) pausa las animaciones de la pila (no las ::view-transition-*) y salta el plazo de 1200 ms con que la app quita la copia. Falla con la v7.90 (que aún usa
la transición: los controles de la copia) y con copias de la v7.95 con el consejo fijo encima de las pestañas, o con un rectángulo magenta que se queda atrás.

PUESTA AL DÍA (v7.114, 12 nov 2026) · spec 6bq.5b 2 (M2: «Hoy con 2 cajitas») y 6 (M5-1: Hoy sin dibujo; la tarjeta del pago baja de 412 a 343 px),
con 6bq.5b 7 («Las pruebas viejas que buscan lo quitado se actualizan citando esta regla»): Hoy quedó más corto y, a 390×844 y 440×956, después del
último pago el consejo (#tipCard) termina en y≈759 y ya no llega a las pestañas (764–844 a 390): el control «el consejo cruza las pestañas» daba
falso y (1) no medía nada ahí. El control NO se quita ni se afloja: se agregan dos pantallas más bajas, del mismo ancho, donde el consejo vuelve a
quedar detrás de las pestañas: 390×664 y 440×746 (el alto que deja Safari con sus barras en un iPhone de 844 y de 956 px de alto; medido con la
v7.114: consejo 560–722 contra pestañas 584–664, y 590–739 contra 666–746). Ahí el control se exige igual que antes, y además que se crucen
al menos CRUCE_MIN px de alto. En las dos pantallas altas de siempre se sigue midiendo todo lo demás ((2), la franja, la copia, la marca) y el cruce
queda como dato (info_*_consejo_cruza_las_pestanas): con la v7.114 es falso por decisión de Wilmer, y si Hoy vuelve a crecer será cierto sin romper nada.
Las claves de las pantallas altas no cambian de nombre (390_dia…); las bajas son 390x664_dia…, 440x746_noche…  SOLO acepta las dos formas.
Con la v7.114: 128 de 128, con la letra del contenedor y con la angosta (el cruce mide 80 y 72,5 px con las dos). Mutante de una línea (copia de app/): `#view:has(.pila-out) #tipCard{position:relative;z-index:9999}` (el consejo
encima de las pestañas mientras sale la copia) → fallan los 4 `*x*_cuadro_por_cuadro_consejo_no_tapa_las_pestanas` de las pantallas bajas y
ninguno de las altas (ahí el consejo no llega a las pestañas: por eso hacían falta las bajas).
Lo que sigue es el texto original de la v7.83.1.
Escrita desde el texto de «### 6z.8» del spec por otro agente, sin mirar cómo está hecho el cambio (del código solo saqué selectores e ids).

Qué mide (6z.8, «Prueba (la escribe otro)»): en Hoy, con los datos de ejemplo, se pagan los tres pagos del mes con «Ya pagué» de la tarjeta
«Tu próximo pago» (`.focus-card [data-action=pay]` y en la hoja `#sheet [data-action=pay-confirm]`). Con el tercero la tarjeta pasa a «Todo lo de
este mes está pagado» con la transición de vistas del navegador. Durante ese último cambio, en cada cuadro grabado:
  (1) el consejo no se ve encima de la franja de las pestañas: los píxeles de la franja (`.tabs`, su rectángulo) son los mismos que con la
      pantalla quieta después del cambio (por canal, diferencia > DIF cuenta como píxel cambiado; pasa con ≤ MAXPX píxeles cambiados por cuadro).
      Las pestañas son opacas (fondo --nav), así que con la pantalla quieta lo de atrás no se ve: cualquier cambio en la franja es algo dibujado
      encima. Se cuenta todo lo que cambie en la franja (no solo el consejo), y aparte se dice cuántos de esos píxeles caen donde está el consejo;
  (2) el «Ya pagué» viejo no aparece fuera del rectángulo de «Tu próximo pago»: el rectángulo, cuadro por cuadro, es la caja de
      ::view-transition-group(vt-focus) (getComputedStyle: width, height y transform). Para ver el botón viejo en los píxeles, antes del tercer
      pago la prueba lo pinta de magenta (#FF00FF, fondo y letra, con un <style> que agrega la prueba): la foto de «antes» que toma el navegador lo
      trae magenta. Un píxel es «del botón» si min(R,B) − G ≥ MAG (sirve aunque el botón viejo esté medio transparente, de día y de noche).
      Pasa si en ningún cuadro hay más de MAXMAG píxeles del botón fuera de la caja (ensanchada 2 px por el suavizado).
A 390×844 y 440×956 (el iPhone de Wilmer), de día y de noche (desde la v7.114, también a 390×664 y 440×746: ver arriba). Cada combinación se mira de dos maneras. Desde el revisor del 31 oct solo (B)
tiene que pasar; (A) se informa (info_*), porque su caja va atrasada respecto de los cuadros y daba fallas sin cambio en la app:
  (A) en tiempo real: CDP Page.startScreencast (todos los cuadros que manda Chromium) desde antes de «Anotar el pago» hasta después del fin de la
      transición; cuentan los cuadros entre el inicio (startViewTransition) y el fin (transition.finished) + 34 ms. La caja de la tarjeta de cada
      cuadro sale de un registro por requestAnimationFrame dentro de la página. Los relojes se juntan con la hora de la página
      (performance.timeOrigin+now) contra la de Python, y el retraso del screencast se mide con el primer cuadro que cambia después de
      transition.ready (antes de eso la pantalla está quieta). A cada cuadro se le da la caja más grande de los registros entre 60 ms antes y
      20 ms después de lo que muestra (la más floja para (2): un cuadro atrasado muestra una caja más vieja, que es más grande);
  (B) cuadro por cuadro, quieto: al estar lista la transición se pausan las animaciones de ::view-transition-* (solo esas) y se pone currentTime
      de 0 a 640 ms cada 20 ms, con una foto en cada paso y la caja leída en ese paso. No depende de la velocidad de la máquina.
Para saber cuándo empieza y termina la transición se envuelve document.startViewTransition con un script de inicio; no se toca app/.

Controles (para que no pase vacía):
  · el estado es el del caso (tema por isDark y por la luz del fondo, pestaña Hoy, arriba de todo, ancho pedido);
  · antes del tercer pago la tarjeta tiene «Ya pagué» y lleva 2 pagados; después ya no tiene «Ya pagué» y los pagos del mes ya no tienen
    ninguno por pagar (monthPayments() sin ninguno con `paid` falso) → fue el último;
  · el consejo (#tipCard) existe después y su rectángulo se cruza con el de las pestañas (si no, (1) no mediría nada);
  · hubo una transición con `vt-focus` y con `vt-tip` en algún ::view-transition-*, y terminó;
  · la marca magenta se ve antes (≥ 60 % del área del botón) y no queda nada magenta después (el magenta no sale de otra cosa de la pantalla);
  · la franja de las pestañas antes del tercer pago (sin hoja) es igual a la de después (≤ MAXPX): el «quieto» de referencia es estable;
  · (A) llegaron ≥ 5 cuadros dentro de la transición y se midió el retraso del screencast (≤ 150 ms); (B) se tomaron todos los cuadros,
    cada uno con su caja;
  · sin errores de consola ni de página.

Supuestos y dudas:
  · Pintar el botón de magenta cambia su color, no cómo se mueve: se supone que la transición trata igual a un botón de otro color. Si el
    revisor no lo acepta, (1) no usa la marca y mide solo píxeles de verdad.
  · «Encima de la franja» = que la franja cambie respecto de la pantalla quieta. El aviso «Pago anotado…» queda arriba de las pestañas
    (bottom 100 px) y no entra en la franja; si un día bajara, (1) lo contaría como error.
  · El consejo puede estar detrás de las pestañas antes y después (las pestañas lo tapan): eso no es error y no se cuenta; solo se miran
    cuadros dentro de la transición.
  · «Cuadro» en (A) es lo que manda Chromium por screencast sin GPU; en un iPhone pueden ser otros. No comprobado en iPhone.
  · En (B) pausar y mover currentTime da lo que se pintaría en ese instante; no prueba que el navegador pinte esos cuadros, por eso va (A).
  · DPR 1, español, reloj fijo; color del sistema y S.theme iguales en cada tema; movimiento normal (con «reducir movimiento» no hay transición).
  · APP_DIR elige la app (por defecto ../../app, desde pruebas/v7831/); CHROME elige el navegador. Sin service worker.

Falla con la v7.83: `ok_*_consejo_no_tapa_las_pestanas` y `ok_*_ya_pague_viejo_dentro_de_la_tarjeta`, en (A) y (B), a 390 y 440, de día y de noche.

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  APP_DIR=/ruta/a/app python v7831/ultimo_pago.py
  SOLO=390_noche corre una combinación; CUADROS=carpeta guarda los cuadros de (A) y las cajas registradas.
"""
import asyncio, base64, functools, http.server, io, json, os, threading, time

import numpy as np
from PIL import Image
from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
APP_DIR = os.path.abspath(os.environ.get('APP_DIR') or os.path.join(AQUI, '..', '..', 'app'))
CHROME = os.environ.get('CHROME') or next((p for p in ('/opt/pw-browsers/chromium-1243/chrome-linux64/chrome', '/opt/pw-browsers/chromium') if os.path.exists(p)), None)
RELOJ = '2026-10-31T10:00:00-06:00'
TAMANOS = ((390, 844, False), (440, 956, False),   # las de siempre (440×956 es el iPhone de Wilmer)
           (390, 664, True), (440, 746, True))     # v7.114 · spec 6bq.5b 2, 6 y 7 · más bajas: aquí el consejo queda detrás de las pestañas y el control se exige
CRUCE_MIN = 40  # px de alto que el consejo y las pestañas tienen que compartir en las pantallas bajas (la franja mide 80)
DIF = 24        # diferencia por canal para contar un píxel de la franja como cambiado
MAXPX = 40      # píxeles cambiados permitidos en la franja por cuadro (suavizado de la mezcla)
MAG = 40        # min(R,B) − G para decir que un píxel es del botón magenta
MAXMAG = 12     # píxeles magenta permitidos fuera de la caja por cuadro
ENS = 2         # px que se ensancha la caja de la tarjeta
ATRAS, ADELANTE = 60, 20   # ms: en (A) a cada cuadro se le da la caja más grande de los registros entre −60 y +20 ms de lo que muestra
                           # (más hacia atrás: si el cuadro llega más tarde de lo medido, muestra una caja más vieja, que es más grande)
SOLO = os.environ.get('SOLO')          # p. ej. SOLO=390_noche corre una sola combinación
CUADROS = os.environ.get('CUADROS')    # carpeta: guarda los cuadros que fallan (y en (A) todos los de la transición)


class _Callado(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def servir():
    h = functools.partial(_Callado, directory=APP_DIR)
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f'http://127.0.0.1:{srv.server_address[1]}/'


# anota cada transición; registra la caja de vt-focus en cada requestAnimationFrame hasta el fin;
# con window.__pausar, al estar lista pausa las animaciones de ::view-transition-* (B)
GANCHO = """(()=>{window.__vts=[];window.__vt=null;window.__nvt=0;
 const T=()=>performance.timeOrigin+performance.now();
 const o=Document.prototype.startViewTransition;
 if(o)Document.prototype.startViewTransition=function(...a){window.__nvt++;return o.apply(this,a)};   /* v7.91 · 6ai.2.2: solo se cuenta; ya no hay transición de vistas */
 window.__caja=()=>{const e=document.querySelector('#view .pila-out');if(!e)return null;const b=e.getBoundingClientRect();return [b.left,b.top,b.right,b.bottom]};
 window.__vtAnims=()=>document.getAnimations().filter(a=>{const e=a.effect&&a.effect.target;return e&&e.closest&&e.closest('#view .pila')});
 const esCopia=n=>n.nodeType===1&&(n.matches('.pila-out')||!!n.querySelector('.pila-out'));
 const ob=new MutationObserver(ms=>{for(const m of ms){
   for(const n of m.addedNodes){if(esCopia(n)&&!window.__vt){const r={n:window.__vts.length+1,t0:T(),cajas:[]};r.tr=r.t0;window.__vts.push(r);window.__vt=r;
     if(window.__pausar&&!window.__pausado){window.__pausado=true;window.__vtAnims().forEach(x=>x.pause());r.pausado=true}
     let fin=false;r.stop=()=>{fin=true};
     const f=()=>{if(fin)return;const c=window.__caja();if(c)r.cajas.push([T(),c]);requestAnimationFrame(f)};f();}}
   for(const n of m.removedNodes){if(esCopia(n)&&window.__vt){window.__vt.tf=T();window.__vt.stop&&window.__vt.stop();window.__vt=null}}}});
 ob.observe(document,{childList:true,subtree:true});})()"""

MONTAR = """(c)=>{loadDemo('base');S.lang='es';S.theme=c.theme;S.onboarded=true;S.toured=true;S.nameAsked=true;S.planDone=true;
  S.tips={today:true,debts:true,money:true,savings:true,progress:true};save(true);try{applyTheme()}catch(e){}
  try{if(sheetOpen())closeSheet(true)}catch(e){}tab='today';render();window.scrollTo(0,0);return true}"""

ESTADO = """()=>{const r=e=>{if(!e)return null;const b=e.getBoundingClientRect();return [b.left,b.top,b.right,b.bottom]};
  const fc=document.querySelector('#view .focus-card'),bt=fc&&fc.querySelector('[data-action=pay]');
  const bg=(getComputedStyle(document.body).backgroundColor.match(/[\\d.]+/g)||[]).slice(0,3).map(Number);
  let mp=null;try{mp=monthPayments().map(x=>({id:x.d&&x.d.id,paid:!!x.paid,amount:x.amount}))}catch(e){mp=String(e)}
  return {tab,W:innerWidth,sy:scrollY,oscuro:isDark(),lum:bg.length?(bg[0]+bg[1]+bg[2])/3:-1,hoja:sheetOpen(),
    fc:r(fc),boton:r(bt),tip:r(document.getElementById('tipCard')),tabs:r(document.querySelector('.tabs')),mp,
    texto:fc?fc.innerText.replace(/\\s+/g,' ').trim():''}}"""

MARCA = """()=>{const s=document.createElement('style');s.id='marcaPrueba';
  s.textContent='.focus-card [data-action=pay]{background:#FF00FF !important;color:#FF00FF !important;border-color:#FF00FF !important;box-shadow:none !important;background-image:none !important}';
  document.head.appendChild(s);return true}"""


def recorte(rect, W, H):
    x0, y0 = max(0, int(round(rect[0]))), max(0, int(round(rect[1])))
    x1, y1 = min(W, int(round(rect[2]))), min(H, int(round(rect[3])))
    return x0, y0, x1, y1


def franja_cambiada(a, ref, tabs, tip, W, H):
    """píxeles de la franja de las pestañas que difieren de la referencia; y cuántos de ellos caen en el rectángulo del consejo"""
    x0, y0, x1, y1 = recorte(tabs, W, H)
    d = np.abs(a[y0:y1, x0:x1].astype(int) - ref[y0:y1, x0:x1].astype(int)).max(axis=2) > DIF
    en_tip = 0
    if tip:
        tx0, ty0, tx1, ty1 = recorte(tip, W, H)
        ix0, iy0, ix1, iy1 = max(x0, tx0), max(y0, ty0), min(x1, tx1), min(y1, ty1)
        if ix1 > ix0 and iy1 > iy0:
            en_tip = int(d[iy0 - y0:iy1 - y0, ix0 - x0:ix1 - x0].sum())
    return int(d.sum()), en_tip


def magenta(a):
    a = a.astype(int)
    return (np.minimum(a[:, :, 0], a[:, :, 2]) - a[:, :, 1]) >= MAG


def magenta_fuera(a, caja, W, H):
    m = magenta(a)
    if caja:
        x0, y0, x1, y1 = recorte([caja[0] - ENS, caja[1] - ENS, caja[2] + ENS, caja[3] + ENS], W, H)
        m[y0:y1, x0:x1] = False
    return int(m.sum())


def arr(png):
    return np.asarray(Image.open(io.BytesIO(png)).convert('RGB'))


async def preparar(b, URL, W, H, tema, errs):
    """datos de ejemplo, dos pagos con «Ya pagué», y el tercero con la hoja abierta lista para «Anotar el pago»"""
    ctx = await b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=1, is_mobile=True, has_touch=True,
                              locale='es-CR', timezone_id='America/Costa_Rica', service_workers='block', color_scheme=tema)
    ctx.set_default_timeout(8000); ctx.set_default_navigation_timeout(60000)
    await ctx.add_init_script(GANCHO)
    pg = await ctx.new_page()
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)[:300]))
    pg.on('console', lambda m: errs.append('console: ' + m.text[:300]) if m.type == 'error' and not m.location.get('url', '').endswith('/favicon.ico') else None)
    await pg.clock.set_fixed_time(RELOJ)
    await pg.goto(URL + 'index.html')
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await pg.wait_for_timeout(300)
    await pg.evaluate(MONTAR, {'theme': tema})
    await pg.wait_for_timeout(2500)
    for _ in range(2):
        await pg.click('.focus-card [data-action=pay]')
        await pg.wait_for_selector('#sheet [data-action=pay-confirm]', state='visible')
        await pg.wait_for_timeout(500)
        await pg.click('#sheet [data-action=pay-confirm]')
        await pg.wait_for_timeout(3200)    # que se cierre la hoja, termine la transición y se vaya el aviso
    await pg.evaluate("()=>window.scrollTo(0,0)")
    await pg.evaluate(MARCA)
    await pg.wait_for_timeout(300)
    E0 = await pg.evaluate(ESTADO)
    antes = arr(await pg.screenshot())
    await pg.click('.focus-card [data-action=pay]')
    await pg.wait_for_selector('#sheet [data-action=pay-confirm]', state='visible')
    await pg.wait_for_timeout(500)
    k = await pg.evaluate("()=>window.__vts.length")   # la transición del tercer pago es la primera que empiece después de esto
    return ctx, pg, E0, antes, k


async def despues_quieto(pg):
    await pg.wait_for_timeout(1200)
    await pg.evaluate("()=>window.scrollTo(0,0)")
    await pg.wait_for_timeout(300)
    E1 = await pg.evaluate(ESTADO)
    return E1, arr(await pg.screenshot())


def controles(R, n, W, tema, E0, E1, vt, antes, desp, baja=True):
    def cruza(a, b):
        return bool(a and b) and a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]
    oscuro_ok = E0['oscuro'] == (tema == 'dark') and ((E0['lum'] < 90) if tema == 'dark' else (E0['lum'] > 200))
    R[f'ok_control_{n}_estado'] = E0['tab'] == 'today' and E0['W'] == W and E0['sy'] == 0 and oscuro_ok and not E0['hoja']
    mp0, mp1 = E0['mp'], E1['mp']
    R[f'ok_control_{n}_antes_faltaba_uno_despues_ninguno'] = isinstance(mp0, list) and isinstance(mp1, list) and len(mp0) == 3 and \
        sum(1 for x in mp0 if not x['paid']) == 1 and sum(1 for x in mp1 if not x['paid']) == 0 and \
        bool(E0['boton']) and not E1['boton'] and E1['tab'] == 'today' and not E1['hoja']
    # v7.114 · spec 6bq.5b 2, 6 y 7 · en las pantallas bajas el control se exige (y con CRUCE_MIN px de alto en común); en las altas, Hoy ya no
    # llega a las pestañas y queda como dato
    comun = (min(E1['tip'][3], E1['tabs'][3]) - max(E1['tip'][1], E1['tabs'][1])) if E1['tip'] and E1['tabs'] else 0
    R[f'info_{n}_consejo_y_pestanas'] = {'consejo': E1['tip'], 'pestanas': E1['tabs'], 'alto_en_comun': round(comun, 1)}
    if baja:
        R[f'ok_control_{n}_consejo_cruza_las_pestanas'] = cruza(E1['tip'], E1['tabs']) and comun >= CRUCE_MIN
    else:
        R[f'info_{n}_consejo_cruza_las_pestanas'] = cruza(E1['tip'], E1['tabs'])
    # v7.91 · spec 6ai.2.2: ya no hay transición de vistas (vt-focus / vt-tip). El último pago saca la tarjeta pagada como una copia quieta (.pila-out)
    # que se va hacia la derecha; el control es que esa copia salió (con su principio y su fin) y que no se pidió ninguna startViewTransition.
    R[f'ok_control_{n}_salio_la_copia_y_ninguna_transicion_de_vistas'] = bool(vt.get('t0')) and 'tf' in vt and len(vt.get('cajas') or []) >= 5 and vt.get('nvt') == 0
    bx0, by0, bx1, by1 = recorte(E0['boton'] or [0, 0, 0, 0], W, 10 ** 6)
    area = max(1, (bx1 - bx0) * (by1 - by0))
    R[f'ok_control_{n}_marca_se_ve_antes_y_no_despues'] = int(magenta(antes[by0:by1, bx0:bx1]).sum()) >= .6 * area and \
        int(magenta(antes).sum()) <= area * 1.1 and int(magenta(desp).sum()) == 0
    H = antes.shape[0]
    ref_estable = franja_cambiada(antes, desp, E1['tabs'], None, W, H)[0]
    R[f'ok_control_{n}_franja_quieta_igual_antes_y_despues'] = ref_estable <= MAXPX
    return ref_estable


async def main():
    srv, URL = servir()
    R, info, errs = {}, {}, []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for W, H, baja in TAMANOS:
            for tema in ('light', 'dark'):
                t = f"{W}{f'x{H}' if baja else ''}_{'noche' if tema == 'dark' else 'dia'}"
                if SOLO and SOLO != t:
                    continue

                # ---------------------------------------------------- (A) en tiempo real
                n = f'{t}_tiempo_real'
                e0 = len(errs)
                ctx, pg, E0, antes, k = await preparar(b, URL, W, H, tema, errs)
                cdp = await ctx.new_cdp_session(pg)
                cuadros = []

                def llega(e, cdp=cdp, cuadros=cuadros):
                    cuadros.append((e['metadata'].get('timestamp'), e['data']))
                    asyncio.ensure_future(cdp.send('Page.screencastFrameAck', {'sessionId': e['sessionId']}))
                cdp.on('Page.screencastFrame', llega)
                await cdp.send('Page.startScreencast', {'format': 'png', 'everyNthFrame': 1})
                await pg.wait_for_timeout(300)
                await pg.click('#sheet [data-action=pay-confirm]')
                try:
                    await pg.wait_for_function("(k)=>window.__vts[k]&&window.__vts[k].tf", arg=k, timeout=6000)
                except Exception:
                    pass
                await pg.wait_for_timeout(400)
                await cdp.send('Page.stopScreencast')
                t1 = time.time() * 1000
                ahora = await pg.evaluate("()=>performance.timeOrigin+performance.now()")
                t2 = time.time() * 1000
                desfase = ahora - (t1 + t2) / 2
                vt = await pg.evaluate("(k)=>({...(window.__vts[k]||{}),stop:undefined,nvt:window.__nvt})", k)
                n_vt = await pg.evaluate("(k)=>window.__vts.length-k", k)
                E1, desp = await despues_quieto(pg)
                ref_estable = controles(R, n, W, tema, E0, E1, vt, antes, desp, baja)
                cajas = vt.get('cajas') or []
                serie, peor_f, peor_m = [], 0, 0
                retraso = None
                if vt.get('t0') and vt.get('tf') and vt.get('tr'):
                    fr = []
                    for ts, data in cuadros:
                        if not ts:
                            continue
                        tp = ts * 1000 + desfase                  # hora del cuadro en el reloj de la página
                        if -50 <= tp - vt['t0'] <= (vt['tf'] - vt['t0']) + 150:
                            im = arr(base64.b64decode(data))
                            if im.shape[:2] == (H, W):
                                fr.append((tp, im))
                    fr.sort(key=lambda x: x[0])
                    # el retraso del screencast: el primer cuadro que cambia después de transition.ready es el primero de la transición
                    for i in range(1, len(fr)):
                        if fr[i][0] >= vt['tr'] - 5 and int((np.abs(fr[i][1].astype(int) - fr[i - 1][1].astype(int)).max(axis=2) > DIF).sum()) > 500:
                            retraso = max(0.0, fr[i][0] - vt['tr'])
                            break
                    for tp, a in fr:
                        if retraso is None or not (vt['t0'] <= tp - retraso <= vt['tf'] + 34):
                            continue
                        tc = tp - retraso                          # lo que muestra el cuadro, en el reloj de la página
                        rel = tc - vt['t0']
                        cerca = [c for t_c, c in cajas if tc - ATRAS <= t_c <= tc + ADELANTE]
                        if cerca:
                            caja = [min(c[0] for c in cerca), min(c[1] for c in cerca), max(c[2] for c in cerca), max(c[3] for c in cerca)]
                        elif not cajas or tc < cajas[0][0]:
                            caja = E0['fc']                        # antes de la primera caja: la pantalla vieja, quieta
                        else:                                      # sin registro en la ventana: el último de antes (más viejo, más grande)
                            caja = [c for t_c, c in cajas if t_c <= tc + ADELANTE][-1]
                        f, ft = franja_cambiada(a, desp, E1['tabs'], E1['tip'], W, H)
                        mg = magenta_fuera(a, caja, W, H)
                        if CUADROS:
                            os.makedirs(CUADROS, exist_ok=True)
                            Image.fromarray(a).save(os.path.join(CUADROS, f'{n}_{round(rel):04d}.png'))
                        serie.append({'ms': round(rel), 'franja': f, 'franja_en_consejo': ft, 'magenta_fuera': mg,
                                      'caja': [round(v) for v in caja] if caja else None})
                        peor_f, peor_m = max(peor_f, f), max(peor_m, mg)
                # Revisor de la v7.83.1 (31 oct, hallazgo 1): en (A) la caja que se le da a cada cuadro va atrasada respecto de lo pintado (cuadro con
                # contenido viejo hasta y≈520 y caja registrada en 456), y 3 de 4 corridas fallaron 1–2 comprobaciones sin que la app cambiara. Una
                # prueba inestable no es verde (regla del 21 oct) y el límite no se afloja: (A) queda como informe (info_*) y la que manda es (B),
                # cuadro por cuadro con la caja leída en el mismo paso (0 px fuera en las 4 corridas del revisor).
                R[f'info_{n}_retraso_del_screencast_ms'] = retraso
                R[f'info_{n}_cuadros_de_la_transicion'] = len(serie)
                R[f'info_{n}_consejo_no_tapa_las_pestanas'] = bool(serie) and peor_f <= MAXPX
                R[f'info_{n}_ya_pague_viejo_dentro_de_la_tarjeta'] = bool(serie) and peor_m <= MAXMAG
                R[f'ok_control_{n}_sin_errores_de_consola'] = len(errs) == e0
                if CUADROS:
                    json.dump(cajas, open(os.path.join(CUADROS, f'{n}_cajas.json'), 'w'))
                info[n] = {'transiciones_despues_del_clic': n_vt, 'tarjeta_antes': E0['fc'], 'tarjeta_despues': E1['fc'], 'consejo_despues': E1['tip'], 'pestanas': E1['tabs'],
                           'franja_quieta_antes_vs_despues': ref_estable, 'cuadros_total': len(cuadros), 'registros_caja': len(cajas), 'retraso_screencast_ms': round(retraso) if retraso is not None else None,
                           'duracion_ms': round(vt['tf'] - vt['t0']) if vt.get('tf') and vt.get('t0') else None,
                           'peor_franja': peor_f, 'peor_magenta_fuera': peor_m,
                           'cuadros_malos': [s for s in serie if s['franja'] > MAXPX or s['magenta_fuera'] > MAXMAG][:12]}
                await ctx.close()

                # ---------------------------------------------------- (B) cuadro por cuadro, quieto
                n = f'{t}_cuadro_por_cuadro'
                e0 = len(errs)
                ctx, pg, E0, antes, k = await preparar(b, URL, W, H, tema, errs)
                # la app quita la copia a los 1200 ms por si falla onfinish; con las animaciones pausadas (33 fotos tardan más) se salta ese plazo, y al seguir la quita onfinish.
                # Se envuelve aquí y no en el script de inicio porque pg.clock lo reemplaza al cargar.
                await pg.evaluate("()=>{window.__pausar=true;const st=window.setTimeout;window.setTimeout=function(f,ms,...r){if(window.__pausar&&ms===1200)return 0;return st.call(this,f,ms,...r)}}")
                await pg.click('#sheet [data-action=pay-confirm]')
                ok_pausa = True
                try:
                    await pg.wait_for_function("(k)=>window.__vts[k]&&window.__vts[k].pausado", arg=k, timeout=6000)
                except Exception:
                    ok_pausa = False
                fotos = []
                if ok_pausa:
                    for ms in range(0, 641, 20):
                        caja = await pg.evaluate("(ms)=>{window.__vtAnims().forEach(a=>{try{a.currentTime=ms}catch(e){}});return window.__caja()}", ms)
                        fotos.append((ms, caja, arr(await pg.screenshot())))
                    await pg.evaluate("()=>window.__vtAnims().forEach(a=>{try{a.play()}catch(e){}})")
                try:
                    await pg.wait_for_function("(k)=>window.__vts[k]&&window.__vts[k].tf", arg=k, timeout=6000)
                except Exception:
                    pass
                vt = await pg.evaluate("(k)=>({...(window.__vts[k]||{}),stop:undefined,nvt:window.__nvt})", k)
                n_vt = await pg.evaluate("(k)=>window.__vts.length-k", k)
                E1, desp = await despues_quieto(pg)
                ref_estable = controles(R, n, W, tema, E0, E1, vt, antes, desp, baja)
                serie, peor_f, peor_m = [], 0, 0
                for ms, caja, a in fotos:
                    f, ft = franja_cambiada(a, desp, E1['tabs'], E1['tip'], W, H)
                    mg = magenta_fuera(a, caja, W, H)
                    serie.append({'ms': ms, 'franja': f, 'franja_en_consejo': ft, 'magenta_fuera': mg,
                                  'caja': [round(v) for v in caja] if caja else None})
                    peor_f, peor_m = max(peor_f, f), max(peor_m, mg)
                R[f'ok_control_{n}_se_tomaron_los_cuadros'] = ok_pausa and len(serie) == 33 and all(s['caja'] for s in serie)
                R[f'ok_{n}_consejo_no_tapa_las_pestanas'] = bool(serie) and peor_f <= MAXPX
                R[f'ok_{n}_ya_pague_viejo_dentro_de_la_tarjeta'] = bool(serie) and peor_m <= MAXMAG
                R[f'ok_control_{n}_sin_errores_de_consola'] = len(errs) == e0
                info[n] = {'transiciones_despues_del_clic': n_vt, 'franja_quieta_antes_vs_despues': ref_estable, 'peor_franja': peor_f, 'peor_magenta_fuera': peor_m,
                           'cuadros_malos': [s for s in serie if s['franja'] > MAXPX or s['magenta_fuera'] > MAXMAG][:12]}
                await ctx.close()
        await b.close()
    srv.shutdown()

    oks = {k: v for k, v in R.items() if k.startswith('ok_')}
    fallan = [k for k, v in oks.items() if v is not True]
    out = dict(R)
    out['errores'] = errs[:10]
    out['info'] = info
    out['app'] = APP_DIR
    out['n_comprobaciones'] = len(oks)
    out['fallan'] = fallan
    out['_resultado'] = 'PASA' if not fallan else f'FALLA: {len(fallan)} de {len(oks)}'
    print(json.dumps(out, ensure_ascii=False, default=str, indent=1))
    assert oks and all(v is True for v in oks.values()), 'ultimo_pago.py falla: ' + ', '.join(fallan[:60])


if __name__ == '__main__':
    asyncio.run(main())
