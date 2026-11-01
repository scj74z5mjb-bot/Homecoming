"""gesto_iphone.py · prueba de la v7.86, spec 6ae «Al volver con el gesto del iPhone, la pantalla no brinca».
Escrita desde el texto de «## 6ae» (y de 6v.2 y 6z.6) del spec por otro agente, sin mirar cómo está hecho el cambio.

Qué mide (6ae): con la marca del navegador de un iPhone (Safari en iOS), el atrás del navegador (`history.back()`, que a la app le llega
como `popstate`) cierra la pantalla completa SIN animar. Se mide cuadro por cuadro con requestAnimationFrame, desde antes del atrás hasta
~900 ms después:
  1. Pantalla completa abierta con un clic real y la página de atrás bajada (scrollY > 100): «Cuánto va a cada grupo» (PRO prendido,
     botón `[data-action=bg-split]` de Tu plata) y «Pagos de este mes» (botón `[data-action=month]` de Hoy). Con `history.back()`:
       · desde el primer cuadro después del `popstate`, `#sheet` está fuera de la vista en TODOS los cuadros (display:none, visibility:hidden
         o su rectángulo fuera del teléfono): ninguno a medio salir (rectángulo con corrimiento entre 0 y el ancho);
       · ningún cuadro tiene una `.scr-copy` animando (animación corriendo, o la copia con transform distinto de ninguno);
       · la página queda a la misma altura (scrollY ±1 al final y en cada cuadro después del atrás).
  2. Pantalla sobre pantalla («Lo que debés, deuda por deuda» y, encima, la de una deuda: `[data-action=dhist]`): con `history.back()` vuelve
     a la de abajo sin animar: la pantalla sigue abierta y quieta (rectángulo en 0,0, en todos los cuadros), sin `.scr-copy` animando, y el
     título es el de la de abajo al terminar (y se informa si ya lo era en el primer cuadro).
  3. Control de la medida: con la marca de Chrome en Android, la pantalla sigue saliendo con animación: hay (al menos 3) cuadros a medio salir
     (la hoja con corrimiento o una `.scr-copy` animando). Lo mismo para pantalla sobre pantalla. Si esto no pasa, la medida no ve la animación
     y las demás comprobaciones no valen.
  4. Con la marca del iPhone, el botón «‹ Atrás» de la app (`#fullBar [data-action=full-back]`, clic real) sigue animando: hay (al menos 3)
     cuadros a medio salir, y al final la pantalla está cerrada y la página a la misma altura.
A 320×568, 390×844 y 440×956, de día y de noche (S.theme), español, datos de ejemplo (`loadDemo('base')`), reloj fijo, sin service worker.
NO se usa reduced_motion: la animación tiene que existir para poder medirla.

Controles (para que no pase vacía):
  · el estado es el del caso (ancho, tema, español, PRO listo con pfReady()) y la marca del navegador es la que toca;
  · la pantalla de verdad se abrió como completa (`#sheet` con open y full, SHCUR.k es el esperado y tiene título) y no era una hoja de abajo;
  · la página estaba bajada (scrollY > 100) antes de abrir;
  · el muestreador corrió: al menos 2 cuadros antes del atrás con la pantalla a la vista y quieta, y al menos 20 después;
  · el `popstate` llegó (se oye en el window) y `history.back()` de verdad cerró la pantalla (o la dejó en la de abajo);
  · sin errores de consola ni de página.

Supuestos y dudas:
  · No comprobado en iPhone: aquí no hay WebKit ni el gesto del borde ni la animación de iOS. Esto es Chromium con la marca de un iPhone; mide
    lo que el spec dice que se mide (lo que hace la app cuando le llega el `popstate`), no lo que se ve en el teléfono.
  · «Desde el primer cuadro después del atrás» = el primer cuadro de requestAnimationFrame después de que se dispara `popstate` (se anota con un
    oyente en el window en la fase de captura). Los cuadros entre `history.back()` y `popstate` todavía muestran la pantalla (el navegador aún no avisó).
  · «Fuera de la vista» se mide con el rectángulo de `#sheet` (getBoundingClientRect) y sus estilos; «a medio salir» = a la vista y con corrimiento
    distinto de 0 en x o y. «`.scr-copy` animando» = alguna animación corriendo cuyo blanco es la copia o algo dentro de ella, o la copia con
    transform distinto de ninguno/identidad. Una `.scr-copy` quieta y sin transform se informa pero no cuenta (el spec habla de «animando»).
  · Que scrollY no se mueva en ningún cuadro es más estricto que el spec (que pide la altura al final); si falla solo ahí, el nombre lo dice.
  · «Pantalla sobre pantalla»: se usa Deudas › Ver deuda por deuda (`total`) y, encima, la de una deuda (`hist`); las dos están en la lista PANT.
  · Con la marca de iPhone la app puede mostrar tarjetas de instalar; no se tocan.
  · APP_DIR elige la app (por defecto ../../app, desde pruebas/v786/); CHROME elige el navegador. Sin service worker.

Falla con la v7.85 (la pantalla sale otra vez con animación después del atrás con la marca del iPhone) y pasa con la v7.86.

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  APP_DIR=/ruta/a/app python v786/gesto_iphone.py
"""
import asyncio, functools, http.server, json, os, threading

from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
APP_DIR = os.path.abspath(os.environ.get('APP_DIR') or os.path.join(AQUI, '..', '..', 'app'))
CHROME = os.environ.get('CHROME') or next((p for p in ('/opt/pw-browsers/chromium-1243/chrome-linux64/chrome', '/opt/pw-browsers/chromium') if os.path.exists(p)), None)
RELOJ = '2026-10-31T10:00:00-06:00'
TAM = {320: 568, 390: 844, 440: 956}
UA = {
    'iphone': 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1',
    'android': 'Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36',
}


class _Callado(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def servir():
    h = functools.partial(_Callado, directory=APP_DIR)
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f'http://127.0.0.1:{srv.server_address[1]}/'


MONTAR = """(c)=>{loadDemo('base');S.lang='es';S.theme=c.theme;S.onboarded=true;S.toured=true;S.nameAsked=true;S.planDone=true;
  S.tips={today:true,debts:true,money:true,savings:true,progress:true};S.pro=S.pro||{};S.pro.on=true;save(true);try{applyTheme()}catch(e){}
  try{if(sheetOpen())closeSheet(true)}catch(e){}tab='today';render();window.scrollTo(0,0);
  return {pf:pfReady(),pro:proOn(),lang:S.lang,oscuro:isDark(),ua:navigator.userAgent}}"""

# El muestreador: un cuadro por requestAnimationFrame, con todo lo que el spec nombra.
REC = """()=>{
  const H=window.__hc={fr:[],pop:null,go:null,run:true,pops:0};
  window.addEventListener('popstate',()=>{H.pops++;if(H.pop===null)H.pop=H.fr.length},true);
  const idn=tf=>!tf||tf==='none'||tf==='matrix(1, 0, 0, 1, 0, 0)';
  function snap(){
    const sh=document.getElementById('sheet'),cs=getComputedStyle(sh),r=sh.getBoundingClientRect();
    const vw=document.documentElement.clientWidth,vh=innerHeight;
    const vis=cs.display!=='none'&&cs.visibility!=='hidden'&&r.width>0&&r.height>0;
    const inter=vis&&r.right>0.5&&r.left<vw-0.5&&r.bottom>0.5&&r.top<vh-0.5;
    const hosts=[...document.querySelectorAll('.scr-copy')];
    const cps=hosts.map(h=>{const hr=h.getBoundingClientRect(),c=getComputedStyle(h);
      /* la animación de la copia corre sobre lo que hay DENTRO de su shadow root (document.getAnimations() no lo lista) */
      const kids=h.shadowRoot?[...h.shadowRoot.children].filter(x=>x.tagName!=='STYLE'):[];
      const ks=kids.map(k=>{const kr=k.getBoundingClientRect();return {l:Math.round(kr.left*10)/10,t:Math.round(kr.top*10)/10,tf:getComputedStyle(k).transform}});
      let na=0;try{if(h.shadowRoot&&h.shadowRoot.getAnimations)na=h.shadowRoot.getAnimations().filter(a=>a.playState==='running').length}catch(e){}
      return {l:Math.round(hr.left*10)/10,t:Math.round(hr.top*10)/10,tf:c.transform,op:c.opacity,ks,na}});
    let cpAnim=cps.reduce((a,c)=>a+c.na,0),shAnim=0;
    try{for(const a of document.getAnimations()){
      if(a.playState!=='running')continue;const e=a.effect,t=e&&e.target;if(!t||e.pseudoElement)continue;
      if(t.closest&&t.closest('.scr-copy'))cpAnim++;else if(t===sh||sh.contains(t))shAnim++;}}catch(e){}
    const cpMov=cps.some(c=>Math.abs(c.l)>0.5||Math.abs(c.t)>0.5||!idn(c.tf)||c.ks.some(k=>Math.abs(k.l)>0.5||Math.abs(k.t)>0.5||!idn(k.tf)));
    const T=document.getElementById('fullT');
    return {t:Math.round(performance.now()),y:window.scrollY,inter,vis,l:Math.round(r.left*10)/10,tp:Math.round(r.top*10)/10,
      w:Math.round(r.width),open:sh.classList.contains('open'),full:sh.classList.contains('full'),tf:cs.transform,
      ncp:hosts.length,cpAnim,cpMov,shAnim,titulo:(T&&T.textContent||'').trim()};
  }
  (function loop(){if(!H.run)return;H.fr.push(snap());requestAnimationFrame(loop)})();
  return true}"""

ESTADO = """()=>{const sh=document.getElementById('sheet'),T=document.getElementById('fullT');
  return {y:window.scrollY,pos:document.body.style.position,open:sheetOpen(),full:!!sh&&sh.classList.contains('full'),
    k:(typeof SHCUR!=='undefined'&&SHCUR)?SHCUR.k:null,titulo:T?T.textContent.trim():'',tab,W:document.documentElement.clientWidth,
    ncp:document.querySelectorAll('.scr-copy').length,histH:(history.state&&history.state.h)||0}}"""


def analizar(fr, W):
    """Resumen de los cuadros de un atrás. fr = cuadros; pop = índice del primer cuadro después del popstate."""
    pop = fr['pop']
    cu = fr['fr']
    if pop is None:
        return {'sin_popstate': True, 'n_total': len(cu)}
    pre, post = cu[:pop], cu[pop:]
    mid = lambda f: (f['inter'] and (abs(f['l']) > 0.5 or abs(f['tp']) > 0.5)) or f['cpAnim'] > 0 or f['cpMov']
    ys = [f['y'] for f in post]
    y_pre = pre[-1]['y'] if pre else None
    return {
        'n_pre': len(pre), 'n_post': len(post),
        'pre_a_la_vista_y_quieta': sum(1 for f in pre if f['inter'] and not mid(f) and f['open']),
        'post_con_hoja_a_la_vista': sum(1 for f in post if f['inter']),
        'post_con_hoja_a_medio_salir': sum(1 for f in post if f['inter'] and (abs(f['l']) > 0.5 or abs(f['tp']) > 0.5)),
        'post_con_scrcopy_animando': sum(1 for f in post if f['cpAnim'] > 0 or f['cpMov']),
        'post_con_scrcopy_en_el_dom': sum(1 for f in post if f['ncp'] > 0),
        'post_medio_salir_total': sum(1 for f in post if mid(f)),
        'post_con_hoja_open': sum(1 for f in post if f['open']),
        'y_antes': y_pre, 'y_post_min': min(ys) if ys else None, 'y_post_max': max(ys) if ys else None,
        'primer_cuadro_post': post[0] if post else None,
        'segundo_cuadro_post': post[1] if len(post) > 1 else None,
        'ultimo_cuadro': cu[-1] if cu else None,
        'titulo_primer_cuadro_post': post[0]['titulo'] if post else None,
    }


async def pantalla_completa(pg, dest):
    """Lleva la página a la pestaña de `dest`, la baja hasta el botón y lo deja listo. Devuelve el selector."""
    if dest == 'bgsplit':
        await pg.evaluate("()=>{tab='savings';render();window.scrollTo(0,0)}")
        sel = '#view [data-action=bg-split]'
    elif dest == 'month':
        await pg.evaluate("()=>{tab='today';render();window.scrollTo(0,0)}")
        sel = '#view [data-action=month]'
    elif dest == 'total':
        await pg.evaluate("()=>{tab='debts';render();window.scrollTo(0,0)}")
        sel = '#view [data-action=total]'
    await pg.wait_for_timeout(600)
    await pg.wait_for_selector(sel, state='attached')
    # la página bajada (scrollY > 100) con el botón a la vista: no se centra (en Hoy el botón queda arriba y el centro daría menos de 100)
    await pg.evaluate("""(s)=>{const e=document.querySelector(s);if(!e)return;const top=e.getBoundingClientRect().top+scrollY,H=innerHeight,
      mx=document.documentElement.scrollHeight-H;window.scrollTo({top:Math.min(mx,Math.max(150,top-H*0.4)),behavior:'instant'})}""", sel)
    await pg.wait_for_timeout(400)
    return sel


async def esperar_hoja(pg, abierta=True, ms=4000):
    try:
        await pg.wait_for_function("(a)=>sheetOpen()===a", arg=abierta, timeout=ms)
    except Exception:
        pass


async def main():
    srv, URL = servir()
    R, info, errs = {}, {}, []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for W in (320, 390, 440):
            for tema in ('light', 'dark'):
                for ua in ('iphone', 'android'):
                    n = f'{W}_{"noche" if tema == "dark" else "dia"}_{ua}'
                    e0 = len(errs)
                    ctx = await b.new_context(viewport={'width': W, 'height': TAM[W]}, device_scale_factor=2, is_mobile=True, has_touch=True,
                                              locale='es-CR', timezone_id='America/Costa_Rica', service_workers='block',
                                              color_scheme=tema, user_agent=UA[ua])
                    ctx.set_default_timeout(8000); ctx.set_default_navigation_timeout(60000)
                    pg = await ctx.new_page()
                    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)[:300]))
                    pg.on('console', lambda m: errs.append('console: ' + m.text[:300]) if m.type == 'error' and not m.location.get('url', '').endswith('/favicon.ico') else None)
                    await pg.clock.set_fixed_time(RELOJ)
                    await pg.goto(URL + 'index.html')
                    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
                    await pg.wait_for_timeout(300)
                    M = await pg.evaluate(MONTAR, {'theme': tema})
                    await pg.wait_for_timeout(700)
                    R[f'ok_control_{n}_estado'] = bool(M['pf'] and M['pro'] and M['lang'] == 'es' and M['oscuro'] == (tema == 'dark')
                                                       and (('iPhone' in M['ua']) == (ua == 'iphone')) and (('Android' in M['ua']) == (ua == 'android')))

                    # ------------------------------------------------ 1 y 3 · pantalla completa y atrás del navegador
                    for dest, esperado in (('bgsplit', 'bgsplit'), ('month', 'month')):
                        m = f'{n}_{dest}'
                        sel = await pantalla_completa(pg, dest)
                        A0 = await pg.evaluate(ESTADO)
                        await pg.click(sel)
                        await esperar_hoja(pg, True)
                        await pg.wait_for_timeout(900)
                        A1 = await pg.evaluate(ESTADO)
                        await pg.evaluate(REC)
                        await pg.wait_for_timeout(120)
                        await pg.evaluate("()=>{window.__hc.go=window.__hc.fr.length;history.back()}")
                        await pg.wait_for_timeout(900)
                        await pg.evaluate("()=>{window.__hc.run=false}")
                        FR = await pg.evaluate("()=>window.__hc")
                        A2 = await pg.evaluate(ESTADO)
                        S_ = analizar(FR, W)
                        info[m] = {'antes': A0, 'abierta': A1, 'despues': A2, 'cuadros': {k: v for k, v in S_.items()}, 'popstates': FR['pops']}
                        # controles
                        R[f'ok_control_{m}_pagina_bajada'] = A0['y'] > 100
                        R[f'ok_control_{m}_se_abrio_como_pantalla_completa'] = bool(A1['open'] and A1['full'] and A1['k'] == esperado and A1['titulo'])
                        R[f'ok_control_{m}_el_muestreador_corrio'] = (not S_.get('sin_popstate')) and S_['n_pre'] >= 2 and S_['n_post'] >= 20 and S_['pre_a_la_vista_y_quieta'] >= 2
                        R[f'ok_control_{m}_popstate_y_cerro'] = FR['pops'] >= 1 and not A2['open']
                        if S_.get('sin_popstate'):
                            for k in ('hoja_fuera_de_la_vista', 'sin_scrcopy_animando', 'misma_altura'):
                                R[f'ok_{m}_{k}'] = False
                            continue
                        if ua == 'iphone':
                            R[f'ok_{m}_desde_el_primer_cuadro_la_hoja_fuera_de_la_vista'] = S_['post_con_hoja_a_la_vista'] == 0
                            R[f'ok_{m}_ningun_cuadro_a_medio_salir'] = S_['post_con_hoja_a_medio_salir'] == 0
                            R[f'ok_{m}_ninguna_scrcopy_animando'] = S_['post_con_scrcopy_animando'] == 0
                            R[f'ok_{m}_misma_altura_al_final'] = abs(A2['y'] - A0['y']) <= 1
                            R[f'ok_{m}_misma_altura_en_cada_cuadro'] = S_['y_post_min'] is not None and abs(S_['y_post_min'] - A0['y']) <= 1 and abs(S_['y_post_max'] - A0['y']) <= 1
                        else:
                            # control de la medida: con Chrome en Android sigue animando
                            R[f'ok_control_{m}_android_sigue_animando'] = S_['post_medio_salir_total'] >= 3
                            R[f'ok_{m}_android_misma_altura_al_final'] = abs(A2['y'] - A0['y']) <= 1

                        # ---------------------------------------------- 4 · «‹ Atrás» de la app (solo con la marca del iPhone)
                        if ua == 'iphone':
                            m4 = f'{m}_boton_atras'
                            await pg.evaluate("()=>window.scrollTo({top:%d,behavior:'instant'})" % int(A0['y']))
                            await pg.wait_for_timeout(300)
                            B0 = await pg.evaluate(ESTADO)
                            await pg.click(sel)
                            await esperar_hoja(pg, True)
                            await pg.wait_for_timeout(900)
                            B1 = await pg.evaluate(ESTADO)
                            await pg.evaluate(REC)
                            await pg.wait_for_timeout(120)
                            await pg.evaluate("()=>{window.__hc.go=window.__hc.fr.length}")
                            # el clic de verdad en el botón de la franja; los cuadros "después" cuentan desde el clic
                            await pg.click('#fullBar [data-action=full-back]')
                            await pg.wait_for_timeout(900)
                            await pg.evaluate("()=>{window.__hc.run=false}")
                            FB = await pg.evaluate("()=>window.__hc")
                            B2 = await pg.evaluate(ESTADO)
                            go = FB['go'] or 0
                            post = FB['fr'][go:]
                            midf = lambda f: (f['inter'] and (abs(f['l']) > 0.5 or abs(f['tp']) > 0.5)) or f['cpAnim'] > 0 or f['cpMov']
                            nmid = sum(1 for f in post if midf(f))
                            info[m4] = {'antes': B0, 'abierta': B1, 'despues': B2, 'cuadros_a_medio_salir': nmid, 'n_post': len(post), 'popstates': FB['pops']}
                            R[f'ok_control_{m4}_pagina_bajada'] = B0['y'] > 100
                            R[f'ok_control_{m4}_se_abrio_como_pantalla_completa'] = bool(B1['open'] and B1['full'] and B1['k'] == esperado and B1['titulo'])
                            R[f'ok_control_{m4}_el_muestreador_corrio'] = len(post) >= 20
                            R[f'ok_{m4}_sigue_animando'] = nmid >= 3
                            R[f'ok_{m4}_cerro_y_misma_altura'] = (not B2['open']) and abs(B2['y'] - B0['y']) <= 1

                    # ------------------------------------------------ 2 · pantalla sobre pantalla
                    m = f'{n}_sobre_pantalla'
                    sel = await pantalla_completa(pg, 'total')
                    C0 = await pg.evaluate(ESTADO)
                    await pg.click(sel)
                    await esperar_hoja(pg, True)
                    await pg.wait_for_timeout(900)
                    C1 = await pg.evaluate(ESTADO)
                    await pg.click('#sheet [data-action=dhist]')
                    await pg.wait_for_timeout(1000)
                    C2 = await pg.evaluate(ESTADO)
                    await pg.evaluate(REC)
                    await pg.wait_for_timeout(120)
                    await pg.evaluate("()=>{window.__hc.go=window.__hc.fr.length;history.back()}")
                    await pg.wait_for_timeout(900)
                    await pg.evaluate("()=>{window.__hc.run=false}")
                    FS = await pg.evaluate("()=>window.__hc")
                    C3 = await pg.evaluate(ESTADO)
                    S_ = analizar(FS, W)
                    info[m] = {'antes': C0, 'abajo': C1, 'encima': C2, 'despues': C3, 'cuadros': S_, 'popstates': FS['pops']}
                    R[f'ok_control_{m}_pagina_bajada'] = C0['y'] > 100
                    R[f'ok_control_{m}_dos_pantallas'] = bool(C1['open'] and C1['full'] and C1['k'] == 'total' and C1['titulo']
                                                             and C2['open'] and C2['full'] and str(C2['k']).startswith('hist') and C2['titulo'] and C2['titulo'] != C1['titulo'])
                    R[f'ok_control_{m}_el_muestreador_corrio'] = (not S_.get('sin_popstate')) and S_['n_pre'] >= 2 and S_['n_post'] >= 20 and S_['pre_a_la_vista_y_quieta'] >= 2
                    R[f'ok_control_{m}_popstate_y_volvio_a_la_de_abajo'] = FS['pops'] >= 1 and C3['open'] and C3['full'] and C3['titulo'] == C1['titulo']
                    if not S_.get('sin_popstate'):
                        if ua == 'iphone':
                            R[f'ok_{m}_vuelve_sin_animar_quieta_en_cada_cuadro'] = S_['post_con_hoja_a_medio_salir'] == 0 and S_['post_con_hoja_a_la_vista'] == S_['n_post']
                            R[f'ok_{m}_ninguna_scrcopy_animando'] = S_['post_con_scrcopy_animando'] == 0
                            R[f'ok_{m}_termina_en_la_de_abajo'] = C3['open'] and C3['k'] == 'total' and C3['titulo'] == C1['titulo']
                            R[f'ok_{m}_misma_altura'] = abs(C3['y'] - C0['y']) <= 1
                            info[m]['titulo_ya_era_el_de_abajo_en_el_primer_cuadro'] = S_['titulo_primer_cuadro_post'] == C1['titulo']
                        else:
                            R[f'ok_control_{m}_android_sigue_animando'] = S_['post_medio_salir_total'] >= 3
                    else:
                        R[f'ok_{m}_hubo_popstate'] = False
                    # limpiar para el siguiente caso
                    await pg.evaluate("()=>{try{if(sheetOpen())closeSheet(true)}catch(e){}}")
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
    assert oks and all(v is True for v in oks.values()), 'gesto_iphone.py falla: ' + ', '.join(fallan[:60])


if __name__ == '__main__':
    asyncio.run(main())
