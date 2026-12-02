"""v7111/k046_teclado.py · spec 6bj.3 (K046 otra vez: «Se sigue partiendo», Wilmer 7 nov 02:18:30Z): el relleno debajo de la hoja con el teclado.

Regla 12: la escribe un agente que no hizo el arreglo, desde el texto de 6bj.3 (y de lo que cita: 6be.1, 6aw.2 b y c, 6aw.5), sin leer el código
del arreglo. De la app se usa lo que ya usaban las pruebas de 6aw y 6be.1 (_v799, _v790): el estado en localStorage, tab, render, shPay, shBgSplit,
closeSheet, #sheet, los campos #pTotal y #bgA_casa; y lo que 6bj.3 nombra: `.app`, las pestañas (.tabs), `--card`.

Lo que pide 6bj.3 («Prueba»), en WebKit y en Chromium, con el teclado simulado de dos formas:
  (a) como 6aw.5: un visualViewport falso más bajo (alto = pantalla − teclado, con su `resize`); la pantalla (innerHeight) igual;
  (b) la pantalla misma más baja: set_viewport_size(W, H − teclado), con el visualViewport de verdad (igual a la pantalla nueva); screen.height
      sigue en H en Chromium (con CDP, como en el teléfono, donde la pantalla física no cambia); en WebKit baja con la pantalla.
El aviso «Logro nuevo» (#toast) se esconde para medir, como en v7105test (saldría abajo y taparía la franja).
En las dos, con el foco en un campo de la hoja:
  · ok_*_relleno           hay algo pintado con el color de la hoja (desde K344, spec 6v8.131: el fondo de la hoja o --vd-sheet-solid; antes `--card`), fijo, de lado a lado, que empieza a 1 px o menos del borde de
                           abajo de lo visible (visualViewport.offsetTop + height) y llega por lo menos un alto de pantalla (innerHeight) más abajo.
                           Se busca entre los elementos y los ::before/::after con position fixed (6bj.3 no dice cuál es). Con la v7.110 (6be.1)
                           el relleno termina en el borde de la pantalla: en (a) le faltan 578 px, en (b) mide casi 0
  · ok_*_franja            (solo en (a), donde hay pantalla debajo de lo visible) entre el borde de abajo de la hoja y el de la pantalla, en
                           15 puntos (elementFromPoint, a los lados y al centro), lo que se ve es la hoja o algo del color de la hoja (6be.1)
  · ok_*_borde             (solo en (a)) el peor ΔE2000 a lo ancho entre lo que se ve justo encima del borde de abajo de la hoja y el relleno: 6 o menos y no más que con <html data-k344="no"> (spec 6v8.131 puntos 7 y 8; pruebas/k344_borde.py)
  · con «Cuánto va a cada grupo» (bgsplit, pantalla entera de PANT):
    ok_*_app_escondida     `.app` no se ve (display none, visibility hidden, opacidad 0 o sin tamaño)
    ok_*_pestanas_escondidas  .tabs no se ven
    ok_*_fondo_card        el fondo de la página (el del lienzo: el de <html>, o el de <body> si <html> es transparente) es el de la hoja (desde K344, spec 6v8.131; antes `--card`)
  · al cerrar el teclado (sin foco y el teclado quitado):
    ok_*_vuelve            `.app` y .tabs se ven como antes de abrir el teclado y el fondo de la página es el de antes
                           (lo de antes = la hoja abierta, sin teclado)
    ok_*_cerrada_como_antes  al cerrar la hoja, `.app`, .tabs y el fondo de la página son los de antes de abrirla
    ok_control_*_hoja_abajo  la hoja vuelve a terminar en el borde de abajo de la pantalla (6aw.2 b)
  · ok_control_*_hoja_encima  con el teclado, la hoja termina en el borde de abajo de lo visible (±1 px): 6bj.3 «no cambia el lugar de la hoja»
  · ok_control_*_abre / _foco   la hoja abrió (pantalla o no, según sea) y el campo tiene el foco
«Ya pagué» (no es pantalla) pide lo mismo menos lo de `.app`; si `.app` se esconde ahí se anota en info_* (6bj.3 no lo dice).
No comprobado: el iPhone (iOS 26, la barra flotante transparente), que es donde se vio. 6bj.3: «No queda hecho hasta otra captura de Wilmer».

Uso (desde pruebas/):  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python v7111/k046_teclado.py [carpeta-de-la-app | index.html]    (o APP=carpeta; sin nada: ../app)
  K046_MOTORES=chromium,webkit   K046_TAM=440,390,320   K046_TEMAS=light,dark   K046_MODOS=a,b   (para elegir; por defecto todo)
Un JSON por motor y un resumen; termina con assert (sale con 1 si algún ok_ es falso, hay excepción o errores de consola).
Falla con la v7.110 (4f826336) y con b58afeb6 (la forma (b): la pantalla misma más baja no se tomaba como teclado); pasa con f5808fe1 (6bj.3, kbBase).
"""
import asyncio, json, os, sys, traceback

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v799'))
from _v799 import estado, HOJAS, PANTALLAS, TECLADO, TECLADO_INIT, leer, cerrar, esperar, ok, cerca  # noqa: E402
import _v790  # noqa: E402
sys.path.insert(0, os.path.join(AQUI, '..'))
from k344_borde import borde, BORDE_MAX, COLUMNAS_MIN  # noqa: E402
from _v790 import base_de, vigilar, cerrar_recorrido, KEY_POR_DEFECTO, RELOJ, FUENTE, LETRA, CHROME, resultado, async_playwright  # noqa: E402

TAM = {440: 956, 390: 844, 320: 568}
ELEGIR = lambda v, d: [x for x in os.environ.get(v, d).split(',') if x]  # noqa: E731
MOTORES = ELEGIR('K046_MOTORES', 'chromium,webkit')
ANCHOS = [int(x) for x in ELEGIR('K046_TAM', '440,390,320')]
TEMAS = ELEGIR('K046_TEMAS', 'light,dark')
MODOS = ELEGIR('K046_MODOS', 'a,b')
# el aviso «Logro nuevo» sale abajo y taparía la franja (como en v7105test): se esconde solo para medir
SIN_TOAST = "document.addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='#toast{visibility:hidden!important}';document.head.appendChild(s)})"
# nombre: (cómo se abre, el campo que se toca, es pantalla)
CASOS = {'bgsplit': (PANTALLAS['bgsplit'][0], PANTALLAS['bgsplit'][1], True),
         'ya_pague': (HOJAS['ya_pague'][0], HOJAS['ya_pague'][1], False)}

# lo que se lee: --card, lo visible, el fondo del lienzo, .app, .tabs y los candidatos a relleno (fijos, de --card o del color de la hoja)
MIRAR = r"""()=>{const tmp=document.createElement('div');tmp.style.cssText='position:absolute;left:-9px;top:0;width:1px;height:1px;background:var(--card)';
  document.body.appendChild(tmp);const card=getComputedStyle(tmp).backgroundColor;tmp.remove();
  const sh=document.getElementById('sheet');const hoja=sh?getComputedStyle(sh).backgroundColor:null;
  const solida=sh?(()=>{const q=document.createElement('div');q.style.cssText='position:absolute;left:-9px;top:0;width:1px;height:1px;background:var(--vd-sheet-solid,'+hoja+')';sh.appendChild(q);const c=getComputedStyle(q).backgroundColor;q.remove();return c})():null;const deHoja=c=>!!c&&(c===hoja||c===solida); /* K344, spec 6v8.131: el fondo de la hoja oscura (o su fondo opaco), no --card */
  const vv=window.visualViewport;const vtop=vv?vv.offsetTop:0,vh=vv?vv.height:innerHeight;const vbot=vtop+vh;
  const transp=c=>!c||c==='transparent'||c==='rgba(0, 0, 0, 0)';
  const hb=getComputedStyle(document.documentElement).backgroundColor,bb=getComputedStyle(document.body).backgroundColor;const lienzo=transp(hb)?bb:hb;
  const opac=e=>{let o=1;for(let x=e;x&&x.nodeType===1;x=x.parentElement)o*=+getComputedStyle(x).opacity;return o};
  const seVe=e=>{if(!e)return null;const q=getComputedStyle(e),r=e.getBoundingClientRect();
    return q.display!=='none'&&q.visibility!=='hidden'&&opac(e)>0.01&&r.width>0.5&&r.height>0.5};
  const desc=e=>e.tagName+(e.id?'#'+e.id:'')+(e.className&&typeof e.className==='string'&&e.className?'.'+e.className.trim().split(/\s+/).join('.'):'');
  const W=innerWidth,H=innerHeight;const cands=[];
  for(const e of document.querySelectorAll('*')){if(e===sh)continue;
    const q=getComputedStyle(e);
    if(q.position==='fixed'&&deHoja(q.backgroundColor)&&seVe(e)){const r=e.getBoundingClientRect();
      cands.push({que:desc(e),top:r.top,bottom:r.bottom,left:r.left,right:r.right,bg:q.backgroundColor})}
    if(q.display==='none'||q.visibility==='hidden'||opac(e)<=0.01)continue;
    for(const p of ['::before','::after']){const s=getComputedStyle(e,p);
      if(s.content==='none'||s.content==='normal'||s.display==='none'||s.visibility==='hidden'||+s.opacity<=0.01)continue;
      if(!deHoja(s.backgroundColor))continue;
      let L,T,Wd,Ht;Ht=parseFloat(s.height);Wd=s.width==='auto'?W:parseFloat(s.width);if(!(Ht>0&&Wd>0))continue;
      if(s.position==='fixed'){L=s.left==='auto'?(s.right==='auto'?0:W-parseFloat(s.right)-Wd):parseFloat(s.left);
        T=s.top!=='auto'?parseFloat(s.top):H-(parseFloat(s.bottom)||0)-Ht;}
      else if(s.position==='absolute'){const r=e.getBoundingClientRect();L=r.left+(s.left==='auto'?0:parseFloat(s.left));
        T=s.top!=='auto'?r.top+parseFloat(s.top):r.bottom-(parseFloat(s.bottom)||0)-Ht;}
      else continue;
      cands.push({que:desc(e)+p,top:T,bottom:T+Ht,left:L,right:L+Wd,bg:s.backgroundColor,pos:s.position})}}
  const R1=x=>Math.round(x*10)/10;
  const relleno=cands.filter(c=>c.top<=vbot+1&&c.bottom>=vbot+H-1&&c.left<=0.5&&c.right>=W-0.5);
  const sr=sh?sh.getBoundingClientRect():null;
  return {card,hoja,solida,lienzo,html_bg:hb,body_bg:bb,vtop:R1(vtop),vh:R1(vh),vbot:R1(vbot),W,H,screenH:screen.height,
    app:seVe(document.querySelector('.app')),hayApp:!!document.querySelector('.app'),tabs:seVe(document.querySelector('.tabs')),
    hoja_abierta:!!sh&&sh.classList.contains('open'),hoja_full:!!sh&&sh.classList.contains('full'),hoja_bottom:sr?R1(sr.bottom):null,
    foco:document.activeElement?(document.activeElement.id||document.activeElement.tagName):null,
    relleno:relleno.map(c=>({...c,top:R1(c.top),bottom:R1(c.bottom)})).slice(0,4),
    candidatos:cands.map(c=>({que:c.que,top:R1(c.top),bottom:R1(c.bottom),left:R1(c.left),right:R1(c.right)})).slice(0,8)}}"""

# 6be.1: entre el borde de abajo de la hoja y el de la pantalla, cada punto es la hoja o algo del color de la hoja (nunca la página de atrás)
FRANJA = r"""([y0,y1])=>{const st=document.createElement('style');st.textContent='*,*::before,*::after{pointer-events:auto!important}';document.head.appendChild(st);
  const tmp=document.createElement('div');tmp.style.cssText='position:absolute;left:-9px;top:0;width:1px;height:1px;background:var(--card)';document.body.appendChild(tmp);
  const card=getComputedStyle(tmp).backgroundColor;tmp.remove();const sh=document.getElementById('sheet');const hoja=sh?getComputedStyle(sh).backgroundColor:null;
  const solida=sh?(()=>{const q=document.createElement('div');q.style.cssText='position:absolute;left:-9px;top:0;width:1px;height:1px;background:var(--vd-sheet-solid,'+hoja+')';sh.appendChild(q);const c=getComputedStyle(q).backgroundColor;q.remove();return c})():null;const deHoja=c=>!!c&&(c===hoja||c===solida); /* K344, spec 6v8.131: el fondo de la hoja oscura (o su fondo opaco), no --card */
  const W=innerWidth;const xs=[2,Math.round(W/2),W-2];const ys=[0.05,0.3,0.5,0.7,0.95].map(f=>y0+(y1-y0)*f);
  const pagina=e=>!!(e.closest&&e.closest('.app,#view,header,.tabs,main'));
  const desc=e=>e.tagName+(e.id?'#'+e.id:'')+(e.className&&typeof e.className==='string'?'.'+e.className.split(' ')[0]:'');
  const efectivo=e=>{for(let x=e;x;x=x.parentElement){const c=getComputedStyle(x).backgroundColor;if(c&&c!=='rgba(0, 0, 0, 0)'&&c!=='transparent')return c}return null};
  const capa=(e,x,y)=>{for(const p of ['::before','::after']){const q=getComputedStyle(e,p);if(q.content==='none'||q.content==='normal'||q.display==='none'||q.position!=='fixed')continue;
      const w=q.width==='auto'?innerWidth:parseFloat(q.width),h=parseFloat(q.height);if(!(h>0))continue;const l=q.left==='auto'?0:parseFloat(q.left);
      const t=q.top!=='auto'?parseFloat(q.top):innerHeight-(parseFloat(q.bottom)||0)-h;if(x>=l&&x<=l+w&&y>=t&&y<=t+h)return {p,bg:q.backgroundColor}}return null};
  const out=[];
  for(const y of ys)for(const x of xs){const e=document.elementFromPoint(x,y);let k;
    if(!e)k='nada';else if(sh&&sh.contains(e))k='hoja';
    else if(e===document.documentElement||e===document.body){const c=capa(e,x,y);const bg=c?c.bg:efectivo(e);k=deHoja(bg)?'relleno':'pagina:'+desc(e)+':'+bg}
    else if(pagina(e))k='pagina:'+desc(e);
    else{const c=efectivo(e);k=deHoja(c)?'relleno':'otro:'+desc(e)+':'+c}
    out.push({x,y:Math.round(y*10)/10,k})}
  st.remove();return out}"""


async def abrir_pagina(b, W, H, tema, modo):
    """Como _v790.abrir (estado de _v799.estado, reloj fijo, reducir movimiento, toques), con screen = W × H; en el modo (a) con el visualViewport
    falso de _v799 (6aw.5) puesto antes de cargar. is_mobile solo en Chromium (WebKit de Playwright lo acepta, pero no hace falta para esto)."""
    o = dict(viewport={'width': W, 'height': H}, screen={'width': W, 'height': H}, device_scale_factor=2, has_touch=True,
             locale='es-CR', timezone_id='America/Costa_Rica', service_workers='block', reduced_motion='reduce', color_scheme=tema)
    if b.browser_type.name == 'chromium':
        o['is_mobile'] = True
    ctx = await b.new_context(**o)
    ctx.set_default_timeout(10000); ctx.set_default_navigation_timeout(60000)
    for x in _v790.EXTRA_INIT:
        await ctx.add_init_script(x)
    if modo == 'a':
        await ctx.add_init_script(TECLADO_INIT)
    pg = await ctx.new_page(); errs = []; vigilar(pg, errs)
    pg._k046_cdp = await ctx.new_cdp_session(pg) if (modo == 'b' and b.browser_type.name == 'chromium') else None
    await pg.add_init_script(SIN_TOAST)
    await pg.clock.set_fixed_time(RELOJ)
    base = base_de(None)
    e = dict(estado('es')); e['theme'] = tema; e['lang'] = 'es'
    await pg.goto(base + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY_POR_DEFECTO, json.dumps(e, ensure_ascii=False)])
    await pg.goto(base + '/index.html')
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await esperar(pg, 500)
    await cerrar_recorrido(pg)
    return ctx, pg, errs


async def cambiar_pantalla(pg, W, alto, H):
    """(b): la pantalla (innerHeight y el visualViewport de verdad) pasa a `alto`. En Chromium con CDP, para que screen.height siga en H
    (set_viewport_size lo baja también); en WebKit con set_viewport_size (screen.height baja con la pantalla: no hay otra forma)."""
    cdp = getattr(pg, '_k046_cdp', None)
    if cdp is not None:
        await cdp.send('Emulation.setDeviceMetricsOverride', {'width': W, 'height': alto, 'deviceScaleFactor': 2, 'mobile': True,
                                                              'screenWidth': W, 'screenHeight': H})
    else:
        await pg.set_viewport_size({'width': W, 'height': alto})


async def teclado_on(pg, modo, W, H, kb):
    if modo == 'a':
        await pg.evaluate("(px)=>__teclado(px)", kb)
    else:
        await cambiar_pantalla(pg, W, H - kb, H)
    await esperar(pg, 700)


async def teclado_off(pg, modo, W, H):
    await pg.evaluate("()=>{const a=document.activeElement;if(a&&a.blur)a.blur()}")
    if modo == 'a':
        await pg.evaluate("()=>__teclado(0)")
    else:
        await cambiar_pantalla(pg, W, H, H)
    await esperar(pg, 700)


async def un_caso(pg, R, k, W, H, kb, modo, nom, js, sel, pantalla):
    t = f'{k}_{modo}_{nom}'
    await cerrar(pg)
    await pg.evaluate("()=>{tab='savings';render(true)}"); await esperar(pg, 400)
    antes = await pg.evaluate(MIRAR)
    ok(R, f'control_{t}_pagina_antes', antes['hayApp'] and antes['app'] and antes['tabs'], {k_: antes[k_] for k_ in ('hayApp', 'app', 'tabs')})
    await pg.evaluate(js); await esperar(pg, 650)
    h0 = await leer(pg)
    ok(R, f'control_{t}_abre', h0 and h0['abierta'] and h0['full'] == pantalla and cerca(h0['bottom'], H, 1), h0)
    sin = await pg.evaluate(MIRAR)   # la hoja abierta, sin teclado: «al cerrar el teclado vuelve todo» quiere decir a esto
    await pg.locator(sel).first.click(); await esperar(pg, 300)
    await teclado_on(pg, modo, W, H, kb)
    m = await pg.evaluate(MIRAR)
    R[f'info_{t}_con_teclado'] = {x: m[x] for x in ('vbot', 'H', 'screenH', 'hoja_bottom', 'lienzo', 'card', 'hoja', 'solida', 'app', 'tabs', 'relleno', 'candidatos')}
    ok(R, f'control_{t}_foco', m['foco'] == sel.lstrip('#'), m['foco'])
    ok(R, f'control_{t}_hoja_encima', m['hoja_abierta'] and m['hoja_bottom'] is not None and cerca(m['hoja_bottom'], m['vbot'], 1),
       {'hoja_bottom': m['hoja_bottom'], 'vbot': m['vbot']})
    ok(R, f'{t}_relleno', len(m['relleno']) > 0, {'vbot': m['vbot'], 'hace_falta_hasta': m['vbot'] + m['H'], 'candidatos': m['candidatos']})
    if modo == 'a':
        y0 = max(m['vbot'], m['hoja_bottom'] or 0)
        p = await pg.evaluate(FRANJA, [y0 + 1, H - 0.5])
        malos = [x for x in p if x['k'] not in ('hoja', 'relleno')]
        ok(R, f'{t}_franja', not malos, malos[:6])
        # K344 punto 2 (directora 2 dic 13:03Z): el relleno contra lo que se ve justo encima del borde de abajo, en el peor punto, y nunca peor que antes de K344
        peor, donde, xs = await borde(pg, y0, W)
        await pg.evaluate("()=>{document.documentElement.dataset.k344='no'}"); await esperar(pg, 150)
        antes, _, _ = await borde(pg, y0, W, xs)
        await pg.evaluate("()=>{delete document.documentElement.dataset.k344}"); await esperar(pg, 150)
        ok(R, f'{t}_borde', donde['columnas'] >= COLUMNAS_MIN and peor <= BORDE_MAX and peor <= antes + 0.05, {'peor_de2000': peor, 'donde': donde, 'antes_de_k344': antes, 'tope': BORDE_MAX})
    if pantalla:
        ok(R, f'{t}_app_escondida', not m['app'], m['app'])
        ok(R, f'{t}_pestanas_escondidas', not m['tabs'], m['tabs'])
        # K344 (spec 6v8.131): con la hoja de pantalla entera, el fondo de la página es el de la hoja (--vd-sheet-full), no --card; la clave conserva su nombre
        ok(R, f'{t}_fondo_card', m['lienzo'] == m['hoja'], {'lienzo': m['lienzo'], 'hoja': m['hoja'], 'card': m['card'], 'html': m['html_bg'], 'body': m['body_bg']})
    else:
        R[f'info_{t}_app_con_teclado'] = {'app': m['app'], 'tabs': m['tabs'], 'lienzo': m['lienzo']}
    await teclado_off(pg, modo, W, H)
    d = await pg.evaluate(MIRAR)
    ok(R, f'{t}_vuelve', d['app'] == sin['app'] and d['tabs'] == sin['tabs'] and d['lienzo'] == sin['lienzo'],
       {'hoja_sin_teclado': {x: sin[x] for x in ('app', 'tabs', 'lienzo')}, 'al_cerrar_el_teclado': {x: d[x] for x in ('app', 'tabs', 'lienzo')}})
    ok(R, f'control_{t}_hoja_abajo', d['hoja_abierta'] and d['hoja_bottom'] is not None and cerca(d['hoja_bottom'], H, 1), d['hoja_bottom'])
    await cerrar(pg); await esperar(pg, 300)
    f = await pg.evaluate(MIRAR)
    ok(R, f'{t}_cerrada_como_antes', f['app'] == antes['app'] and f['tabs'] == antes['tabs'] and f['lienzo'] == antes['lienzo'],
       {'antes': {x: antes[x] for x in ('app', 'tabs', 'lienzo')}, 'cerrada': {x: f[x] for x in ('app', 'tabs', 'lienzo')}})


async def motor(p, nombre):
    R = {'errores': []}
    b = await (p.chromium.launch(executable_path=CHROME) if nombre == 'chromium' else p.webkit.launch())
    try:
        for W in ANCHOS:
            H = TAM[W]; kb = TECLADO[W]
            for tema in TEMAS:
                for modo in MODOS:
                    k = f'{W}_{tema}'
                    ctx, pg, errs = await abrir_pagina(b, W, H, tema, modo)
                    try:
                        if modo == 'a':
                            ok(R, f'control_{k}_a_visualviewport_falso', await pg.evaluate("()=>!!window.__vv_falso&&__vv_falso()"))
                        for nom, (js, sel, pantalla) in CASOS.items():
                            await un_caso(pg, R, k, W, H, kb, modo, nom, js, sel, pantalla)
                    finally:
                        R['errores'] += errs[:3]
                        await ctx.close()
    finally:
        await b.close()
    return R


async def main():
    fallan, resumen = [], {}
    async with async_playwright() as p:
        for nombre in MOTORES:
            try:
                R = await motor(p, nombre)
            except Exception as ex:
                R = {'excepcion': (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:400],
                     'traza': [l.strip() for l in traceback.format_exc().splitlines() if 'k046' in l][-4:]}
            malos = resultado(R)
            R['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos[:30]) + (f' (y {len(malos) - 30} más)' if len(malos) > 30 else '')
            R['_comprobaciones'] = sum(1 for x in R if x.startswith('ok_'))
            print(json.dumps({'caso': 'k046_' + nombre, 'app': FUENTE, 'letra': LETRA, **R}, ensure_ascii=False, default=str)); sys.stdout.flush()
            resumen[nombre] = 'pasa' if not malos else 'falla'
            if malos:
                fallan.append(nombre)
    print(json.dumps({'resumen': 'v7111/k046_teclado', 'app': FUENTE, 'casos': resumen, 'fallan': fallan}, ensure_ascii=False))
    assert not fallan, fallan


if __name__ == '__main__':
    asyncio.run(main())
