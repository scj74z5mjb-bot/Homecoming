"""destello.py · prueba de la v7.83.1, spec 6z.5 «Sin destello en "Tu próximo pago" al cambiar de deuda».
Escrita desde el texto de «### 6z.5» del spec por otro agente, sin mirar cómo está hecho el cambio.

Qué mide (6z.5): en Hoy, con los datos de ejemplo, se paga la deuda entera de «Tu próximo pago» con «Anotar un pago extra» (la fila
`#extraCard`, la hoja de `xAmt`/`xDebt`, «Confirmar»). La tarjeta cambia a la deuda siguiente con la transición de vistas del navegador.
En ningún cuadro de esa transición el fondo de la tarjeta se aclara más de lo que se ve antes y después del cambio. De día y de noche.

El «fondo de la tarjeta» = los píxeles dentro de la tarjeta que tienen el color de fondo de la tarjeta (getComputedStyle, ±6 por canal) en la
foto de antes (Hoy sin la hoja) y en la de después (Hoy con la tarjeta nueva, quieta). De esos píxeles (uno de cada 2×2) se toma la mediana de
la luz ((R+G+B)/3) en cada cuadro. Pasa si ningún cuadro supera max(antes, después) + TOL (TOL = 6 de 255).

Se mira de dos maneras, y las dos tienen que pasar:
  (A) en tiempo real: CDP Page.startScreencast (todos los cuadros que manda Chromium, ~60 por segundo) desde antes de «Confirmar» hasta
      después del fin de la transición; cuentan los cuadros entre el inicio (startViewTransition) y el fin (transition.finished) + 34 ms.
      Los relojes se juntan con la hora de la página (performance.timeOrigin+now) contra la de Python, medida ida y vuelta;
  (B) cuadro por cuadro, quieto: al estar lista la transición (transition.ready) se pausan todas las animaciones y se pone currentTime de
      0 a 600 ms cada 20 ms, con una foto en cada paso. Es determinista: no depende de la velocidad de la máquina.
Para saber cuándo empieza y termina la transición se envuelve document.startViewTransition con un script de inicio (solo anota la transición
y, en (B), pausa al estar lista); no se toca app/.

Controles (para que no pase vacía):
  · el estado es el del caso (tema por isDark y por la luz del fondo, pestaña Hoy, tarjeta presente, la tarjeta tiene una deuda con saldo);
  · el pago se anotó: la deuda de la tarjeta quedó en 0, y la tarjeta muestra otra deuda después (el nombre cambió);
  · hubo una transición de vistas, con el nombre de la tarjeta (`vt-focus` en algún ::view-transition-*), y terminó;
  · la máscara de fondo tiene ≥ 2000 píxeles; antes y después tienen la misma luz (±TOL), así el límite es el fondo de siempre;
  · (A) llegaron ≥ 5 cuadros dentro de la transición; (B) se tomaron todos los cuadros;
  · sin errores de consola ni de página.

Supuestos y dudas:
  · «Cuadro» en (A) es lo que Chromium manda por screencast sin GPU; en un iPhone los cuadros y la mezcla pueden ser otros. No comprobado en iPhone.
  · En (B) pausar y mover currentTime da lo que se pintaría en ese instante; no prueba que el navegador de verdad pinte esos cuadros, por eso va (A).
  · La hoja que se cierra pasa por encima de la tarjeta antes de la transición (se ve un cuadro con el color de un botón); por eso (A) cuenta solo
    los cuadros dentro de la transición. Si la hoja tardara más en cerrarse que la espera de la app (~260 ms), (A) lo vería como destello.
  · La mediana tolera texto o arte que se mueva por encima de unos pocos píxeles de fondo (la tarjeta vieja se encoge y sube al irse).
  · 390×844, DPR 1, español, reloj fijo; color del sistema y S.theme iguales en cada tema; movimiento normal (con «reducir movimiento» no hay
    transición).
  · APP_DIR elige la app (por defecto ../../app, desde pruebas/v7831/); CHROME elige el navegador. Sin service worker.

Falla con la v7.83 (las `ok_*_no_se_aclara` de (A) y (B), de día y de noche: la tarjeta nueva entraba sumada a la vieja).

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  APP_DIR=/ruta/a/app python v7831/destello.py
"""
import asyncio, base64, functools, http.server, io, json, os, threading, time

from PIL import Image
from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
APP_DIR = os.path.abspath(os.environ.get('APP_DIR') or os.path.join(AQUI, '..', '..', 'app'))
CHROME = os.environ.get('CHROME') or next((p for p in ('/opt/pw-browsers/chromium-1243/chrome-linux64/chrome', '/opt/pw-browsers/chromium') if os.path.exists(p)), None)
RELOJ = '2026-10-31T10:00:00-06:00'
W, H = 390, 844
TOL = 6
CERCA = 6


class _Callado(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def servir():
    h = functools.partial(_Callado, directory=APP_DIR)
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f'http://127.0.0.1:{srv.server_address[1]}/'


# anota cada transición; con window.__pausar, al estar lista pausa todas las animaciones (B)
GANCHO = """(()=>{const o=Document.prototype.startViewTransition;window.__vt={n:0};if(!o)return;
 Document.prototype.startViewTransition=function(...a){const T=()=>performance.timeOrigin+performance.now();window.__vt.n++;window.__vt.t0=T();
  const v=o.apply(this,a);
  v.ready.then(()=>{window.__vt.tr=T();const A=document.getAnimations();
    window.__vt.anims=A.map(x=>({pe:x.effect&&x.effect.pseudoElement||null,name:x.animationName||'',fin:x.effect?x.effect.getComputedTiming().endTime:null}));
    if(window.__pausar){A.forEach(x=>x.pause());window.__vt.pausado=true}}).catch(e=>{window.__vt.err=String(e)});
  v.finished.then(()=>{window.__vt.tf=T()}).catch(e=>{window.__vt.err=String(e)});return v}})()"""

MONTAR = """(c)=>{loadDemo('base');S.lang='es';S.theme=c.theme;S.onboarded=true;S.toured=true;S.nameAsked=true;S.planDone=true;
  S.tips={today:true,debts:true,money:true,savings:true,progress:true};save(true);try{applyTheme()}catch(e){}
  try{if(sheetOpen())closeSheet(true)}catch(e){}tab='today';render();window.scrollTo(0,0);return true}"""

TARJETA = """()=>{const fc=document.querySelector('#view .focus-card');const bg=getComputedStyle(document.body).backgroundColor;
  const m=(bg.match(/[\\d.]+/g)||[]).slice(0,3).map(Number);
  const o={tab,oscuro:isDark(),lum:m.length?(m[0]+m[1]+m[2])/3:-1,hay:!!fc};if(!fc)return o;
  const r=fc.getBoundingClientRect();o.rect=[r.left,r.top,r.right,r.bottom];
  o.fondo=(getComputedStyle(fc).backgroundColor.match(/[\\d.]+/g)||[]).slice(0,3).map(Number);
  o.texto=fc.innerText.replace(/\\s+/g,' ').trim();
  const nm=S.debts.filter(d=>d.balance>.005&&o.texto.includes(d.name));o.deuda=nm.length?nm[0].id:null;o.nombres=nm.map(d=>d.name);
  o.saldos=Object.fromEntries(S.debts.map(d=>[d.id,d.balance]));return o}"""


def mascara(antes, despues, ra, rb, fondo):
    x0, y0 = int(max(ra[0], rb[0])) + 2, int(max(ra[1], rb[1])) + 2
    x1, y1 = int(min(ra[2], rb[2])) - 2, int(min(ra[3], rb[3])) - 2
    cerca = lambda c: all(abs(c[i] - fondo[i]) <= CERCA for i in range(3))
    pa, pd = antes.load(), despues.load()
    return [(x, y) for y in range(y0, y1, 2) for x in range(x0, x1, 2) if cerca(pa[x, y]) and cerca(pd[x, y])]


def luz(im, M):
    px = im.load()
    L = sorted(sum(px[q][:3]) / 3 for q in M)
    return round(L[len(L) // 2], 2) if L else None


async def foto(pg):
    return Image.open(io.BytesIO(await pg.screenshot())).convert('RGB')


async def preparar(b, URL, tema, errs):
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
    await pg.wait_for_timeout(2500)   # que terminen los carretes de Hoy
    T0 = await pg.evaluate(TARJETA)
    antes = await foto(pg)
    # «Anotar un pago extra»: la deuda de la tarjeta, por su saldo entero
    await pg.click('nav [data-lg-anotar]')
    await pg.click('#sheet.open .an-fila[data-an=extra]')
    await pg.wait_for_selector('#xAmt', state='visible')
    await pg.wait_for_timeout(500)
    if T0.get('deuda'):
        await pg.select_option('#xDebt', T0['deuda'])
        await pg.fill('#xAmt', str(int(round(T0['saldos'][T0['deuda']]))))
    await pg.wait_for_timeout(250)
    return ctx, pg, T0, antes


def controles(R, n, tema, T0, T1, vt, M, la, ld):
    R[f'ok_control_{n}_estado'] = T0['tab'] == 'today' and T0['hay'] and T0['oscuro'] == (tema == 'dark') and \
        ((T0['lum'] < 90) if tema == 'dark' else (T0['lum'] > 200)) and bool(T0.get('deuda'))
    R[f'ok_control_{n}_pago_entero_y_la_tarjeta_cambio_de_deuda'] = bool(T0.get('deuda')) and T1.get('hay') and \
        abs(T1['saldos'].get(T0['deuda'], 1)) < .005 and T1.get('deuda') not in (None, T0['deuda'])
    R[f'ok_control_{n}_hubo_transicion_de_la_tarjeta'] = vt.get('n', 0) >= 1 and 'tf' in vt and not vt.get('err') and \
        any('vt-focus' in (a.get('pe') or '') for a in vt.get('anims', []))
    R[f'ok_control_{n}_mascara_de_fondo'] = len(M) >= 2000
    R[f'ok_control_{n}_antes_y_despues_igual_de_claros'] = la is not None and ld is not None and abs(la - ld) <= TOL


async def main():
    srv, URL = servir()
    R, info, errs = {}, {}, []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for tema in ('light', 'dark'):
            t = 'noche' if tema == 'dark' else 'dia'

            # ---------------------------------------------------------- (A) en tiempo real
            n = f'{t}_tiempo_real'
            e0 = len(errs)
            ctx, pg, T0, antes = await preparar(b, URL, tema, errs)
            cdp = await ctx.new_cdp_session(pg)
            cuadros = []

            def llega(e):
                cuadros.append((e['metadata'].get('timestamp'), e['data']))
                asyncio.ensure_future(cdp.send('Page.screencastFrameAck', {'sessionId': e['sessionId']}))
            cdp.on('Page.screencastFrame', llega)
            await cdp.send('Page.startScreencast', {'format': 'png', 'everyNthFrame': 1})
            await pg.wait_for_timeout(300)
            await pg.evaluate("()=>{const b=document.querySelector('#sheet.open #xFromSeg [data-v=otro]');if(b)b.click();}")  # 6v8.78 (P210): «De otro lado», el pago extra de siempre (K175)
            await pg.click('[data-action="extra-confirm"]')
            try:
                await pg.wait_for_function("()=>window.__vt&&window.__vt.tf", timeout=5000)
            except Exception:
                pass
            await pg.wait_for_timeout(400)
            await cdp.send('Page.stopScreencast')
            t1 = time.time() * 1000
            ahora = await pg.evaluate("()=>performance.timeOrigin+performance.now()")
            t2 = time.time() * 1000
            desfase = ahora - (t1 + t2) / 2          # hora de la página − hora de Python
            vt = await pg.evaluate("()=>window.__vt")
            await pg.wait_for_timeout(1500)
            T1 = await pg.evaluate(TARJETA)
            despues = await foto(pg)
            M = mascara(antes, despues, T0['rect'], T1.get('rect') or T0['rect'], T0['fondo']) if T0.get('rect') else []
            la, ld = luz(antes, M), luz(despues, M)
            serie = []
            if vt.get('t0') and vt.get('tf'):
                for ts, data in cuadros:
                    if not ts:
                        continue
                    rel = ts * 1000 + desfase - vt['t0']
                    if 0 <= rel <= (vt['tf'] - vt['t0']) + 34:
                        im = Image.open(io.BytesIO(base64.b64decode(data))).convert('RGB')
                        if im.size == (W, H):
                            serie.append((round(rel), luz(im, M)))
            tope = max(la or 0, ld or 0) + TOL
            peor = max((v for _, v in serie if v is not None), default=None)
            controles(R, n, tema, T0, T1, vt, M, la, ld)
            R[f'ok_control_{n}_llegaron_cuadros_de_la_transicion'] = len(serie) >= 5
            R[f'ok_{n}_no_se_aclara'] = bool(serie) and peor is not None and peor <= tope
            info[n] = {'antes': T0.get('nombres'), 'despues': T1.get('nombres'), 'fondo_css': T0.get('fondo'), 'mascara': len(M),
                       'luz_antes': la, 'luz_despues': ld, 'tope': tope, 'peor': peor, 'cuadros_total': len(cuadros),
                       'duracion_ms': round(vt['tf'] - vt['t0']) if vt.get('tf') and vt.get('t0') else None,
                       'serie_ms_luz': serie, 'anims': vt.get('anims')}
            R[f'ok_control_{n}_sin_errores_de_consola'] = len(errs) == e0
            await ctx.close()

            # ---------------------------------------------------------- (B) cuadro por cuadro, quieto
            n = f'{t}_cuadro_por_cuadro'
            e0 = len(errs)
            ctx, pg, T0, antes = await preparar(b, URL, tema, errs)
            await pg.evaluate("()=>{window.__pausar=true}")
            await pg.evaluate("()=>{const b=document.querySelector('#sheet.open #xFromSeg [data-v=otro]');if(b)b.click();}")  # 6v8.78 (P210): «De otro lado», el pago extra de siempre (K175)
            await pg.click('[data-action="extra-confirm"]')
            ok_pausa = True
            try:
                await pg.wait_for_function("()=>window.__vt&&window.__vt.pausado", timeout=5000)
            except Exception:
                ok_pausa = False
            serie = []
            fotos = []
            if ok_pausa:
                for ms in range(0, 601, 20):
                    await pg.evaluate("(ms)=>document.getAnimations().forEach(a=>{try{a.currentTime=ms}catch(e){}})", ms)
                    fotos.append((ms, await foto(pg)))
                await pg.evaluate("()=>document.getAnimations().forEach(a=>{try{a.play()}catch(e){}})")
            try:
                await pg.wait_for_function("()=>window.__vt&&window.__vt.tf", timeout=5000)
            except Exception:
                pass
            vt = await pg.evaluate("()=>window.__vt")
            await pg.wait_for_timeout(1500)
            T1 = await pg.evaluate(TARJETA)
            despues = await foto(pg)
            M = mascara(antes, despues, T0['rect'], T1.get('rect') or T0['rect'], T0['fondo']) if T0.get('rect') else []
            la, ld = luz(antes, M), luz(despues, M)
            serie = [(ms, luz(im, M)) for ms, im in fotos]
            tope = max(la or 0, ld or 0) + TOL
            peor = max((v for _, v in serie if v is not None), default=None)
            controles(R, n, tema, T0, T1, vt, M, la, ld)
            R[f'ok_control_{n}_se_tomaron_los_cuadros'] = ok_pausa and len(serie) == 31
            R[f'ok_{n}_no_se_aclara'] = bool(serie) and peor is not None and peor <= tope
            info[n] = {'antes': T0.get('nombres'), 'despues': T1.get('nombres'), 'mascara': len(M), 'luz_antes': la, 'luz_despues': ld,
                       'tope': tope, 'peor': peor, 'serie_ms_luz': serie}
            R[f'ok_control_{n}_sin_errores_de_consola'] = len(errs) == e0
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
    assert oks and all(v is True for v in oks.values()), 'destello.py falla: ' + ', '.join(fallan[:60])


if __name__ == '__main__':
    asyncio.run(main())
