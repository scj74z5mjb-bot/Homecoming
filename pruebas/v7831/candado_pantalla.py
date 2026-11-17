"""candado_pantalla.py · prueba de la v7.83.1, spec 6z.6 «Al volver con el gesto desde una pantalla completa, sin pantalla en blanco».
Escrita desde el texto de «### 6z.6» del spec por otro agente, sin mirar cómo está hecho el cambio.

Qué mide (6z.6, lo que sí se puede medir en Chromium): en Progreso, con la página bajada hasta «Tus logros», se toca la fila
(`#stkCard .door`, un clic de verdad) y se abre el álbum, que es una pantalla completa (`#sheet.full`). Entonces:
  - `scrollY` es el mismo antes, durante (con el álbum abierto) y después (±1 px);
  - durante, el `body` no queda fijo (`document.body.style.position !== 'fixed'`): es lo que dice el arreglo para las pantallas completas;
  - con la rueda (hasta el final del álbum y más, y de vuelta hasta arriba y más) y con el dedo (arrastres táctiles por CDP,
    Input.dispatchTouchEvent, hacia arriba y hacia abajo) la página de atrás no se mueve: `scrollY` sigue igual después de cada gesto;
  - al volver con `history.back()`: el álbum se cierra, Progreso queda a la misma altura (±1 px) y el `body` no queda fijo;
  - una hoja de abajo («Ya pagué» de Hoy, `.focus-card [data-action=pay]`, con Hoy bajado 80 px) sigue fijando el `body` mientras está
    abierta, y al cerrarla con `history.back()` la página vuelve a donde estaba y el body se suelta.
A 320, 390 y 440 px, de día y de noche, español, datos de ejemplo, reloj fijo.

PUESTA AL DÍA · v7.114 (12 nov 2026) · spec 6bq.5b 2 (M2: «Hoy con 2 cajitas») y 6 (M5-1: Hoy sin dibujo), con 6bq.5b 7 («Las pruebas viejas
que buscan lo quitado se actualizan citando esta regla»): Hoy quedó más corto y a 440×956 ya no puede bajar 80 px (medido: 67 como mucho).
Los 80 px eran solo el estado de partida, no lo que se mide. Ahora Hoy se baja 80 px o, si la página no da para tanto, todo lo que da
(`BAJAR_HOY`, el tope se lee de la página antes de bajar), y el control pide que quedó justo ahí (±1 px) y que son al menos `BAJAR_MIN` px:
así «al cerrar vuelve a donde estaba» sigue distinguiendo «volvió» de «quedó arriba (0)». Lo que se mide no cambia: el body fijo con la hoja
abierta, y al cerrar se suelta y la página vuelve a la misma altura (±1 px). A 320 y 390 siguen siendo 80 px.
Con la v7.114: 120 de 120 con las dos letras (tope de Hoy: 524 a 320, 205 a 390, 67 a 440). Mutantes de una línea (12 nov, copia de app/):
  · lockSet al soltar vuelve a `top:0` en vez de `top:y`: fallan los 6 `ya_pague_al_cerrar_vuelve_y_suelta` (también a 440, con 67 px);
  · lockSet pone `position='relative'` en vez de `'fixed'`: fallan los 6 `ya_pague_fija_el_body`;
  · Hoy sin el consejo del día (`#dayTip`), o sea más corto: a 440 no puede bajar nada y fallan los 2 `control_440_*_ya_pague_es_hoja_de_abajo`.
Además (pasa con las dos versiones, es la parte de 6l T4c que no debe romperse): la fila «Tus logros» se ve en el mismo lugar de la pantalla
antes, durante (debajo del álbum) y después.

Controles (para que no pase vacía):
  · el estado es el del caso (ancho, tema, Progreso) y la página está de verdad bajada (scrollY > 100) antes de abrir;
  · el álbum se abrió como pantalla completa (open + full, con su título) y no es una hoja de abajo; la de «Ya pagué» sí es de abajo (sin full);
  · los gestos hicieron algo: la rueda y el dedo movieron el álbum (su scrollTop cambió), así un «no se movió» no viene de un gesto perdido;
  · history.back() cerró cada hoja; sin errores de consola ni de página.

Supuestos y dudas:
  · No comprobado en iPhone: en Chromium no existe el gesto del borde ni la foto de Safari (6z.6 lo dice). Esto mide lo que el spec dice que se
    mide; que Safari use la foto al deslizar no se puede probar aquí.
  · «El dedo» son toques sintéticos de CDP en un contexto con has_touch e is_mobile; el desplazamiento por inercia de iOS no está.
  · El «Ya pagué» que se usa es el de la tarjeta «Tu próximo pago»; si no hubiera deuda con pago, el control lo dice.
  · «El candado elige el modo al cerrarse y no lo cambia hasta soltarse» no se mide aquí (el spec no lo pide en la prueba).
  · APP_DIR elige la app (por defecto ../../app, desde pruebas/v7831/); CHROME elige el navegador. Sin service worker.

Falla con la v7.83 (`ok_*_durante_scrollY_igual`, `ok_*_durante_body_no_fijo` y las de la rueda y el dedo: con el body fijo, scrollY pasa a 0).

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  APP_DIR=/ruta/a/app python v7831/candado_pantalla.py
"""
import asyncio, functools, http.server, json, os, threading

from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
APP_DIR = os.path.abspath(os.environ.get('APP_DIR') or os.path.join(AQUI, '..', '..', 'app'))
CHROME = os.environ.get('CHROME') or next((p for p in ('/opt/pw-browsers/chromium-1243/chrome-linux64/chrome', '/opt/pw-browsers/chromium') if os.path.exists(p)), None)
RELOJ = '2026-10-31T10:00:00-06:00'
TAM = {320: 568, 390: 844, 440: 956}
BAJAR_HOY = 80   # px que se baja Hoy antes de abrir «Ya pagué»; v7.114 · 6bq.5b 2, 6 y 7: si Hoy no da para tanto, lo que dé
BAJAR_MIN = 30   # con menos de esto, «vuelve a donde estaba» casi no se distingue de «quedó arriba»: el control falla y hay que buscar otro estado


class _Callado(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def servir():
    h = functools.partial(_Callado, directory=APP_DIR)
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f'http://127.0.0.1:{srv.server_address[1]}/'


MONTAR = """(c)=>{loadDemo('base');S.lang='es';S.theme=c.theme;S.onboarded=true;S.toured=true;S.nameAsked=true;S.planDone=true;
  S.tips={today:true,debts:true,money:true,savings:true,progress:true};save(true);try{applyTheme()}catch(e){}
  try{if(sheetOpen())closeSheet(true)}catch(e){}tab='progress';render();window.scrollTo(0,0);return true}"""

ESTADO = """()=>{const sh=document.getElementById('sheet'),st=document.getElementById('stkCard'),h=sh&&sh.querySelector('h3');
  const bg=getComputedStyle(document.body).backgroundColor,m=(bg.match(/[\\d.]+/g)||[]).slice(0,3).map(Number);
  return {y:window.scrollY,se:document.scrollingElement?document.scrollingElement.scrollTop:null,pos:document.body.style.position,
    open:sheetOpen(),full:!!sh&&sh.classList.contains('full'),titulo:h?h.textContent.trim():'',shTop:sh?sh.scrollTop:null,
    stkTop:st?Math.round(st.getBoundingClientRect().top*10)/10:null,tab,W:document.documentElement.clientWidth,oscuro:isDark(),
    lum:m.length?(m[0]+m[1]+m[2])/3:-1}}"""


async def main():
    srv, URL = servir()
    R, info, errs = {}, {}, []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for W in (320, 390, 440):
            for tema in ('light', 'dark'):
                n = f'{W}_{"noche" if tema == "dark" else "dia"}'
                e0 = len(errs)
                ctx = await b.new_context(viewport={'width': W, 'height': TAM[W]}, device_scale_factor=2, is_mobile=True, has_touch=True,
                                          locale='es-CR', timezone_id='America/Costa_Rica', service_workers='block', color_scheme=tema)
                ctx.set_default_timeout(8000); ctx.set_default_navigation_timeout(60000)
                pg = await ctx.new_page()
                pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)[:300]))
                pg.on('console', lambda m: errs.append('console: ' + m.text[:300]) if m.type == 'error' and not m.location.get('url', '').endswith('/favicon.ico') else None)
                await pg.clock.set_fixed_time(RELOJ)
                await pg.goto(URL + 'index.html')
                await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
                await pg.wait_for_timeout(300)
                await pg.evaluate(MONTAR, {'theme': tema})
                await pg.wait_for_timeout(700)
                # v8 · spec 6v8.31 (fila 41, Wil 17 nov 04:39Z): «Tus logros» subió arriba de todo de Progreso y ya no se puede centrar con la
                # página bajada más de 100 px. Se baja la página hasta que la fila quede a 96 px del borde de arriba (debajo de la barra): la
                # página sigue bajada (el control lo pide) y la fila se puede tocar. Lo que se mide no cambia
                await pg.evaluate("()=>{const s=document.getElementById('stkCard');if(!s)return;if(document.documentElement.classList.contains('v8-fila41'))window.scrollTo({top:Math.max(0,s.getBoundingClientRect().top+scrollY-96),behavior:'instant'});else s.scrollIntoView({block:'center',behavior:'instant'})}")
                await pg.wait_for_timeout(500)
                cdp = await ctx.new_cdp_session(pg)

                async def dedo(y0, y1):
                    await cdp.send('Input.dispatchTouchEvent', {'type': 'touchStart', 'touchPoints': [{'x': W / 2, 'y': y0}]})
                    for i in range(1, 13):
                        await cdp.send('Input.dispatchTouchEvent', {'type': 'touchMove', 'touchPoints': [{'x': W / 2, 'y': y0 + (y1 - y0) * i / 12}]})
                        await pg.wait_for_timeout(16)
                    await cdp.send('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': []})
                    await pg.wait_for_timeout(250)

                # ---------------------------------------------------------- el álbum (pantalla completa)
                A0 = await pg.evaluate(ESTADO)
                await pg.click('#stkCard .door')
                try:
                    await pg.wait_for_function("()=>sheetOpen()", timeout=4000)
                except Exception:
                    pass
                await pg.wait_for_timeout(900)
                A1 = await pg.evaluate(ESTADO)
                gestos = []
                H = TAM[W]
                # rueda: hasta el final del álbum y más; después hasta arriba y más
                await pg.mouse.move(W / 2, H / 2)
                for k in range(6):
                    await pg.mouse.wheel(0, 2500); await pg.wait_for_timeout(120)
                gestos.append(('rueda_abajo', await pg.evaluate(ESTADO)))
                for k in range(6):
                    await pg.mouse.wheel(0, -2500); await pg.wait_for_timeout(120)
                gestos.append(('rueda_arriba', await pg.evaluate(ESTADO)))
                # dedo: subir el contenido (bajar en el álbum) varias veces, después bajarlo hasta arriba y más
                for k in range(3):
                    await dedo(H * 0.8, H * 0.15)
                gestos.append(('dedo_abajo', await pg.evaluate(ESTADO)))
                for k in range(6):
                    await dedo(H * 0.15, H * 0.85)
                gestos.append(('dedo_arriba', await pg.evaluate(ESTADO)))
                A2 = await pg.evaluate(ESTADO)
                await pg.evaluate("()=>history.back()")
                try:
                    await pg.wait_for_function("()=>!sheetOpen()", timeout=4000)
                except Exception:
                    pass
                await pg.wait_for_timeout(900)
                A3 = await pg.evaluate(ESTADO)
                info[f'album_{n}'] = {'antes': A0, 'durante': A1, 'gestos': gestos, 'fin_gestos': A2, 'despues': A3}

                y0 = A0['y']
                igual = lambda X: abs(X['y'] - y0) <= 1
                R[f'ok_control_{n}_estado'] = A0['W'] == W and A0['tab'] == 'progress' and A0['oscuro'] == (tema == 'dark') and \
                    ((A0['lum'] < 90) if tema == 'dark' else (A0['lum'] > 200)) and not A0['open']
                R[f'ok_control_{n}_pagina_bajada'] = y0 > 100
                R[f'ok_control_{n}_album_es_pantalla_completa'] = A1['open'] and A1['full'] and bool(A1['titulo'])
                sh = dict(gestos)
                R[f'ok_control_{n}_la_rueda_movio_el_album'] = (sh['rueda_abajo']['shTop'] or 0) > 100 and (sh['rueda_arriba']['shTop'] or 0) < (sh['rueda_abajo']['shTop'] or 0)
                R[f'ok_control_{n}_el_dedo_movio_el_album'] = (sh['dedo_abajo']['shTop'] or 0) > 100 and (sh['dedo_arriba']['shTop'] or 0) < (sh['dedo_abajo']['shTop'] or 0)
                R[f'ok_control_{n}_atras_cerro_el_album'] = not A3['open']
                R[f'ok_{n}_durante_scrollY_igual'] = igual(A1)
                R[f'ok_{n}_durante_body_no_fijo'] = A1['pos'] != 'fixed'
                for g, X in gestos:
                    R[f'ok_{n}_{g}_scrollY_igual'] = igual(X) and X['open']
                R[f'ok_{n}_despues_scrollY_igual'] = igual(A3)
                R[f'ok_{n}_despues_body_no_fijo'] = A3['pos'] != 'fixed'
                R[f'ok_{n}_despues_en_progreso'] = A3['tab'] == 'progress'
                st = [A0['stkTop'], A1['stkTop'], A2['stkTop'], A3['stkTop']]
                R[f'ok_{n}_logros_en_el_mismo_lugar_de_la_pantalla'] = None not in st and max(st) - min(st) <= 1

                # ---------------------------------------------------------- una hoja de abajo: «Ya pagué» en Hoy
                await pg.evaluate("()=>{tab='today';render();window.scrollTo(0,0)}")
                await pg.wait_for_timeout(600)
                # v7.114 · spec 6bq.5b 2, 6 y 7 · Hoy más corto: se baja 80 px o lo que la página permita (a 440×956, 67)
                tope = await pg.evaluate("()=>Math.floor(Math.max(document.documentElement.scrollHeight,document.body.scrollHeight)-innerHeight)")
                baja = min(BAJAR_HOY, tope)
                await pg.evaluate("(y)=>window.scrollTo({top:y,behavior:'instant'})", baja)
                await pg.wait_for_timeout(300)
                B0 = await pg.evaluate(ESTADO)
                hay_pago = await pg.evaluate("()=>!!document.querySelector('#view .focus-card [data-action=pay]')")
                if hay_pago:
                    await pg.click('#view .focus-card [data-action=pay]')
                    try:
                        await pg.wait_for_function("()=>sheetOpen()", timeout=4000)
                    except Exception:
                        pass
                    await pg.wait_for_timeout(800)
                B1 = await pg.evaluate(ESTADO)
                await pg.evaluate("()=>history.back()")
                try:
                    await pg.wait_for_function("()=>!sheetOpen()", timeout=4000)
                except Exception:
                    pass
                await pg.wait_for_timeout(800)
                B2 = await pg.evaluate(ESTADO)
                info[f'ya_pague_{n}'] = {'tope_de_hoy': tope, 'se_bajo': baja, 'antes': B0, 'durante': B1, 'despues': B2}
                R[f'ok_control_{n}_ya_pague_es_hoja_de_abajo'] = hay_pago and B0['tab'] == 'today' and baja >= BAJAR_MIN and abs(B0['y'] - baja) <= 1 and \
                    B1['open'] and not B1['full'] and bool(B1['titulo'])
                R[f'ok_{n}_ya_pague_fija_el_body'] = B1['open'] and B1['pos'] == 'fixed'
                R[f'ok_{n}_ya_pague_al_cerrar_vuelve_y_suelta'] = not B2['open'] and B2['pos'] != 'fixed' and abs(B2['y'] - B0['y']) <= 1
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
    assert oks and all(v is True for v in oks.values()), 'candado_pantalla.py falla: ' + ', '.join(fallan[:60])


if __name__ == '__main__':
    asyncio.run(main())
