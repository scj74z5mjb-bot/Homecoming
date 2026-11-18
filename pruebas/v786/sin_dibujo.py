"""sin_dibujo.py · prueba de la v7.86, spec 6af «Las pantallas completas, sin el dibujo de arriba».
Escrita desde el texto de «## 6af» del spec (y 6v.2, 81-Q6 para contexto) por otro agente, sin mirar cómo está hecho el cambio.

Qué mide (a 320×568, 390×844 y 440×956, de día y de noche, español, datos de ejemplo `loadDemo('base')`, reloj fijo):
  1. En cada pantalla completa que abre con dibujo (`#sheet` con `open` y `full`, con un `.card-art` adentro):
       · el dibujo no ocupa lugar: `display:none` o alto 0 (cada `.card-art` de la pantalla);
       · lo primero visible del contenido (el primer hijo de `#sheetBody` que se ve: sin `display:none`, sin `visibility:hidden`,
         con alto y ancho) empieza a 24 px o menos debajo de la barra (`#fullBar`, su borde de abajo).
     Pantallas: «Pagos de este mes» (shMonth), «Tus cuotas» (shCuotas), «Debés en total» (shTotal; el título que pinta es
     «Lo que debés, deuda por deuda»), «Entradas y salidas» del ahorro (shFundLog), ¿Y si…? (shWhatIf) y Ajustes.
     v7.116 · spec 6bx.4 (K099): Ajustes ya nunca abre como hoja; la medida (a) de abajo pasa a comprobar que dentro de Armá tu plan
     shSettings() no abre nada y deja el mismo paso (`ok_*_ajustes_en_arma_tu_plan_no_abre_hoja`; falla con la v7.115).
     OJO con Ajustes: en la app, fuera de la bienvenida y de Armá tu plan, Ajustes NO es un `#sheet.full` sino una página (`.set-scr`
     dentro de `#view`, con su propio «‹ Atrás», su `.card-art` y un `h1`). Como `#sheet.full` solo sale mientras se arma el plan,
     la prueba mide Ajustes de las dos maneras: (a) `ok_*_ajustes_*`: como `#sheet.full`, abierta dentro de Armá tu plan (wizOpen()
     y después shSettings()); (b) `obs_*_ajustes_pagina_*`: la página que ve la persona, que solo se informa y no cuenta en el
     resultado, salvo con `AJUSTES_PAGINA=1` (entonces pasan a `ok_` y cuentan). Ver «Supuestos y dudas» en el informe.
  2. En dos hojas de abajo con dibujo (sin `.full`): «Anotar un pago extra» (shExtra) y «Lo básico» (shEss), el dibujo sigue visible:
     `display` distinto de none, `visibility` visible, ancho y alto > 0 y dentro de la pantalla.

Controles (para que no pase vacía):
  · cada pantalla de verdad abrió (`sheetOpen()`), con la clase `full` y con el título esperado (t() en el idioma de la prueba) en el h3
    o en la barra (`#fullT`); si alguna no abre con los datos de ejemplo, el control lo dice y la prueba falla (no se salta en silencio);
  · cada pantalla trae un `.card-art` en el HTML (`hay_dibujo_en_el_html`): si no lo trajera, no habría nada que ocultar;
  · cada hoja de abajo abrió, NO es `.full` y trae su `.card-art`;
  · la barra se ve (alto > 0) en cada pantalla completa y la hoja está arriba del todo (`scrollTop` 0) al medir;
  · el estado es el del caso (ancho, tema oscuro o claro, idioma es);
  · sin errores de consola ni de página.

Supuestos:
  · «Lo primero visible» = el primer hijo directo de `#sheetBody` con alto y ancho > 0,5 px, `display` distinto de none, `visibility` visible
    y `opacity` > 0. Se mide con su borde de arriba (no cuenta su margen). El `.card-art` NO cuenta como contenido: la comprobación mide el
    primer hijo visible que no sea `.card-art` (en la v7.85 el dibujo flotaba a la derecha, arriba, y habría dejado la comprobación vacía).
    Como dato se guarda también el primero visible contando el dibujo (`gap_primero_px`).
  · La pantalla se abre llamando a la función de la app (shMonth(), shCuotas(), etc.), no con un toque en la pestaña; el spec habla del
    resultado, no del camino. Se espera ~1 s para que termine la entrada desde la derecha o desde abajo (6v.2).
  · «Tus cuotas» necesita deudas por cuotas: si `base` no trae cuotas, se carga el ejemplo `cuotas` solo para esa pantalla y queda dicho
    en `info` (`demo`).
  · «Debés en total»: el título real de la pantalla es t('tot_title'); el spec la llama por el nombre de la fila que la abre.
  · «Dentro de la pantalla» = el rectángulo del dibujo cabe en el viewport (0 ≤ x, x+ancho ≤ W; 0 ≤ y, y+alto ≤ H).
  · No comprobado en iPhone: es Chromium con la marca de móvil (is_mobile, has_touch); el `safe-area` del iPhone, la letra de Apple y la
    animación de Safari no están. Tampoco se miran los títulos largos que no caben en la barra (81-Q6): el spec dice que esos siguen
    viéndose debajo de la barra y aquí no se prueba.
  · Sin service worker (`service_workers='block'`). `APP_DIR` elige la app (por defecto ../../app desde pruebas/v786/); `CHROME` el navegador.

Falla con la v7.85 (el dibujo ocupa lugar y lo primero visible baja a más de 24 px de la barra) y pasa con la v7.86.

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  APP_DIR=/ruta/a/app python v786/sin_dibujo.py
"""
import asyncio, functools, http.server, json, os, threading

from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
APP_DIR = os.path.abspath(os.environ.get('APP_DIR') or os.path.join(AQUI, '..', '..', 'app'))
CHROME = os.environ.get('CHROME') or next((p for p in ('/opt/pw-browsers/chromium-1243/chrome-linux64/chrome', '/opt/pw-browsers/chromium') if os.path.exists(p)), None)
RELOJ = '2026-10-31T10:00:00-06:00'
TAM = {320: 568, 390: 844, 440: 956}
MAX_GAP = 24
AJUSTES_PAGINA = os.environ.get('AJUSTES_PAGINA') == '1'

# (nombre, llamada, clave del título en el diccionario)
PANTALLAS = [
    ('pagos_del_mes', 'shMonth()', 'this_month'),
    ('tus_cuotas', 'shCuotas()', 'cuo_eb'),
    ('debes_en_total', 'shTotal()', 'tot_title'),
    ('entradas_y_salidas', 'shFundLog()', 'fl_h'),
    ('y_si', 'shWhatIf()', 'sh_whatif_h'),
]
HOJAS = [
    ('pago_extra', 'shExtra()', 'sh_extra_h'),
    ('lo_basico', 'shEss()', 'st_ess_t'),
]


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
  try{if(sheetOpen())closeSheet(true)}catch(e){}tab='today';render();window.scrollTo(0,0);return true}"""

# si el ejemplo base no trae cuotas, se carga el de cuotas (solo para «Tus cuotas»)
SIN_CUOTAS = """(c)=>{if(S.debts.some(d=>d.type==='cuotas'&&d.balance>.005))return false;
  loadDemo('cuotas');S.lang='es';S.theme=c.theme;S.onboarded=true;S.toured=true;S.nameAsked=true;S.planDone=true;
  S.tips={today:true,debts:true,money:true,savings:true,progress:true};save(true);try{applyTheme()}catch(e){}render();return true}"""

MEDIR = """(clave)=>{
  const sh=document.getElementById('sheet'),body=document.getElementById('sheetBody'),bar=document.getElementById('fullBar'),fT=document.getElementById('fullT');
  const cs=el=>getComputedStyle(el);
  const visible=el=>{const c=cs(el),r=el.getBoundingClientRect();return c.display!=='none'&&c.visibility!=='hidden'&&parseFloat(c.opacity)>0&&r.height>0.5&&r.width>0.5};
  const rc=el=>{const r=el.getBoundingClientRect();return {x:+r.left.toFixed(1),y:+r.top.toFixed(1),w:+r.width.toFixed(1),h:+r.height.toFixed(1),b:+r.bottom.toFixed(1),r:+r.right.toFixed(1)}};
  const barR=bar?bar.getBoundingClientRect():null, barVis=!!bar&&cs(bar).display!=='none'&&barR.height>0.5;
  const kids=[...body.children];
  const primero=kids.find(visible)||null, primeroSinArte=kids.find(k=>visible(k)&&!k.classList.contains('card-art'))||null;
  const artes=[...sh.querySelectorAll('.card-art')].map(a=>{const c=cs(a),r=rc(a);return {display:c.display,visibility:c.visibility,opacity:c.opacity,pos:c.position,float:c.cssFloat,
    margenes:c.marginTop+'/'+c.marginBottom,w:r.w,h:r.h,x:r.x,y:r.y,r:r.r,b:r.b}});
  const h3=body.querySelector('h3');
  return {open:sheetOpen(),full:sh.classList.contains('full'),scrollTop:sh.scrollTop,W:document.documentElement.clientWidth,H:window.innerHeight,
    oscuro:isDark(),lang:S.lang,esperado:t(clave),h3:h3?h3.textContent.trim():'',fullT:fT?fT.textContent.trim():'',
    barra:barVis?rc(bar):null,barBottom:barVis?barR.bottom:null,
    primero:primero?{tag:primero.tagName,cls:primero.className,top:+primero.getBoundingClientRect().top.toFixed(1)}:null,
    primeroSinArte:primeroSinArte?{tag:primeroSinArte.tagName,cls:primeroSinArte.className,top:+primeroSinArte.getBoundingClientRect().top.toFixed(1)}:null,
    nArtes:artes.length,artes,hijos:kids.slice(0,4).map(k=>k.tagName+'.'+k.className)};
}"""


AJUSTES_PAGINA_JS = """()=>{const s=document.querySelector('.set-scr');if(!s)return {hay:false,hojaAbierta:sheetOpen()};
  const a=s.querySelector('.card-art'),h=s.querySelector('h1'),bk=s.querySelector('.onb-back'),c=getComputedStyle(a),r=a.getBoundingClientRect();
  return {hay:true,hojaAbierta:sheetOpen(),arte:{display:c.display,float:c.cssFloat,w:+r.width.toFixed(1),h:+r.height.toFixed(1)},
    gap_h1_px:+(h.getBoundingClientRect().top-bk.getBoundingClientRect().bottom).toFixed(1)}}"""


async def cerrar(pg):
    await pg.evaluate("()=>{try{if(sheetOpen())closeSheet(true)}catch(e){}}")
    try:
        await pg.wait_for_function("()=>!sheetOpen()", timeout=4000)
    except Exception:
        pass
    await pg.wait_for_timeout(700)


async def abrir(pg, llamada):
    await pg.evaluate(f"()=>{{{llamada};}}")
    try:
        await pg.wait_for_function("()=>sheetOpen()", timeout=4000)
    except Exception:
        pass
    await pg.wait_for_timeout(1000)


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
                await pg.wait_for_timeout(600)

                # ------------------------------------------------ pantallas completas
                async def pantalla(nombre, llamada, clave):
                    k = f'{n}_{nombre}'
                    demo = 'base'
                    if nombre == 'tus_cuotas':
                        if await pg.evaluate(SIN_CUOTAS, {'theme': tema}):
                            demo = 'cuotas (base no trae cuotas)'
                            await pg.wait_for_timeout(300)
                    await abrir(pg, llamada)
                    M = await pg.evaluate(MEDIR, clave)
                    M['demo'] = demo
                    info[k] = M
                    abrio = M['open'] and M['full']
                    titulo_ok = bool(M['esperado']) and (M['esperado'] in M['h3'] or M['esperado'] in M['fullT'])
                    R[f'ok_control_{k}_estado'] = M['W'] == W and M['oscuro'] == (tema == 'dark') and M['lang'] == 'es'
                    R[f'ok_control_{k}_abrio_como_pantalla_completa'] = abrio and titulo_ok
                    R[f'ok_control_{k}_hay_dibujo_en_el_html'] = M['nArtes'] >= 1
                    R[f'ok_control_{k}_barra_visible_y_arriba_del_todo'] = M['barra'] is not None and M['scrollTop'] == 0
                    # 1a · el dibujo no ocupa lugar
                    R[f'ok_{k}_dibujo_no_ocupa_lugar'] = abrio and M['nArtes'] >= 1 and all(a['display'] == 'none' or a['h'] <= 0.5 for a in M['artes'])
                    # 1b · lo primero visible empieza a 24 px o menos debajo de la barra
                    # el dibujo no es «contenido»: en la versión anterior flotaba a la derecha, arriba, y habría dejado esta comprobación vacía
                    gap = None if (M['primeroSinArte'] is None or M['barBottom'] is None) else M['primeroSinArte']['top'] - M['barBottom']
                    M['gap_sin_arte_px'] = None if gap is None else round(gap, 1)
                    M['gap_primero_px'] = None if (M['primero'] is None or M['barBottom'] is None) else round(M['primero']['top'] - M['barBottom'], 1)
                    R[f'ok_{k}_primero_a_{MAX_GAP}px_o_menos_de_la_barra'] = abrio and gap is not None and gap <= MAX_GAP
                    await cerrar(pg)

                for nombre, llamada, clave in PANTALLAS:
                    await pantalla(nombre, llamada, clave)

                # Ajustes, como la ve la persona (una página, no #sheet): solo se mide y se informa (obs_), no cuenta en el resultado
                # salvo con AJUSTES_PAGINA=1. Ver «Supuestos y dudas» arriba.
                await pg.evaluate(MONTAR, {'theme': tema})
                await pg.wait_for_timeout(400)
                await pg.evaluate("()=>{shSettings()}")
                await pg.wait_for_timeout(1200)
                O = await pg.evaluate(AJUSTES_PAGINA_JS)
                info[f'{n}_ajustes_pagina'] = O
                R[f'ok_control_{n}_ajustes_pagina_abrio'] = bool(O.get('hay')) and not O.get('hojaAbierta')
                R[('ok_' if AJUSTES_PAGINA else 'obs_') + f'{n}_ajustes_pagina_dibujo_no_ocupa_lugar'] = bool(O.get('hay')) and (O['arte']['display'] == 'none' or O['arte']['h'] <= 0.5)
                R[('ok_' if AJUSTES_PAGINA else 'obs_') + f'{n}_ajustes_pagina_titulo_a_{MAX_GAP}px_o_menos_del_atras'] = bool(O.get('hay')) and O['gap_h1_px'] <= MAX_GAP
                await pg.evaluate("()=>{try{setClose()}catch(e){}}")
                await pg.wait_for_timeout(500)

                # ------------------------------------------------ hojas de abajo
                for nombre, llamada, clave in HOJAS:
                    k = f'{n}_{nombre}'
                    await abrir(pg, llamada)
                    M = await pg.evaluate(MEDIR, clave)
                    info[k] = M
                    titulo_ok = bool(M['esperado']) and M['esperado'] in M['h3']
                    R[f'ok_control_{k}_estado'] = M['W'] == W and M['oscuro'] == (tema == 'dark') and M['lang'] == 'es'
                    R[f'ok_control_{k}_abrio_como_hoja_de_abajo'] = M['open'] and not M['full'] and titulo_ok
                    R[f'ok_control_{k}_hay_dibujo_en_el_html'] = M['nArtes'] >= 1
                    a = M['artes'][0] if M['artes'] else None
                    R[f'ok_{k}_dibujo_visible'] = bool(a) and a['display'] != 'none' and a['visibility'] == 'visible' and float(a['opacity']) > 0 and a['w'] > 0 and a['h'] > 0
                    R[f'ok_{k}_dibujo_dentro_de_la_pantalla'] = bool(a) and a['x'] >= 0 and a['r'] <= W + 0.5 and a['y'] >= 0 and a['b'] <= TAM[W] + 0.5
                    await cerrar(pg)

                # Ajustes como #sheet.full dentro de Armá tu plan: hasta la v7.115 la app la abría así (la rama vieja de shSettings()).
                # v7.116 · spec 6bx.4 (K099): esa rama se quitó; dentro de Armá tu plan shSettings() sin campo no abre nada y no cambia de
                # pantalla. Ya no hay hoja de Ajustes que medir: se comprueba que no se abre (falla con la v7.115, que abre la hoja «Ajustes»).
                await pg.evaluate(MONTAR, {'theme': tema})
                await pg.wait_for_timeout(400)
                en_wiz = await pg.evaluate("()=>{try{wizOpen()}catch(e){return false}return !!wiz}")
                await pg.wait_for_timeout(800)
                R[f'ok_control_{n}_ajustes_en_hoja_dentro_de_arma_tu_plan'] = bool(en_wiz)
                paso0 = await pg.evaluate("()=>wiz?wiz.step:null")
                await abrir(pg, 'shSettings()')
                Q = await pg.evaluate("""(h)=>{const sh=document.getElementById('sheet');return {abierta:!!(sh&&sh.classList.contains('open')),
                  titulo:!!(sh&&h&&String(sh.innerText||'').includes(h)),wiz:!!wiz,paso:wiz?wiz.step:null}}""", await pg.evaluate("()=>t('sh_settings_h')"))
                info[f'{n}_ajustes_en_arma_tu_plan'] = Q
                R[f'ok_{n}_ajustes_en_arma_tu_plan_no_abre_hoja'] = not Q['abierta'] and not Q['titulo'] and Q['wiz'] and Q['paso'] == paso0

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
    out['observaciones_que_no_cuentan'] = {k: v for k, v in R.items() if k.startswith('obs_')}
    out['_resultado'] = 'PASA' if not fallan else f'FALLA: {len(fallan)} de {len(oks)}'
    print(json.dumps(out, ensure_ascii=False, default=str, indent=1))
    assert oks and all(v is True for v in oks.values()), 'sin_dibujo.py falla: ' + ', '.join(fallan[:80])


if __name__ == '__main__':
    asyncio.run(main())
