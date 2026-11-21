"""v781test.py · prueba independiente de la v7.81: spec 6v (15 hojas pasan a ser pantalla completa, camino B).
Escrita desde el texto de «## 6v, v7.81» del spec, SIN leer app/index.html (regla 12). De la app solo se usa lo que el encargo nombra:
  · el arreglo global PANT (de strings) y las funciones globales shMonth(), shTotal(), shCuotas(), shPays(), shFundLog(), shBgList(g), shAlbum(),
    shBgSplit(), shDebt(id), shIng(bool), shMore(), shSettings() (durante wizOpen()), shHist(id), shWhatIf(k), shPro(), shPay(id), shExtra(), shEss(),
    shSetField(k), closeSheet(), wizOpen(), loadDemo(), save(), render(), applyTheme(), S, tab;
  · #sheet (clase `full` y `open`), .tabs, un botón dentro de #sheet con el texto «‹ Atrás» / «‹ Back» arriba (top < 120), el primer h3 de la hoja.
No se suponen clases ni ids de la franja: el botón se busca por su texto y la franja es su ancestro más chico que trae el título.

Casos (SOLO=c03 o SOLO=c03,c06 corre algunos; también con el nombre largo):
  (v7.116, spec 6bx.4: Ajustes ya no abre como hoja dentro de Armá tu plan; quedan 19 variantes, y c01 comprueba que shSettings() ahí no abre nada)
  c01_abren          las 15 (con bgl comida/otros, debt cambiar/nueva, whatif extra/job/raise/surprise): `full`, rect 0 a 956 (±1) y ancho 440, franja con «‹ Atrás»
                     y título, el título = el primer h3 que tenía la hoja (se lee con PANT vacío: la misma hoja sin `full`), ningún h3 visible afuera de la franja con ese
                     texto, `.tabs` sin verse (oculta o tapada por la pantalla), franja arriba (top ≤ 2)
  c02_hojas          shPay, shExtra, shEss, shSetField('name') (y shIng(false), «solo leer») siguen sin `full` y con top > 0
  c03_cierres        «‹ Atrás» (tocado de verdad), page.go_back() y Escape cierran cada una de las 20 variantes
  c04_pantalla_sobre_pantalla   shHist('k1') → tocar «Cambiar» abre la de cambiar la deuda (`full`, otro título) → «‹ Atrás» vuelve a la de la deuda (`full`, mismo título)
  c05_hoja_sobre_pantalla       shMonth() → tocar «Ya pagué» → hoja sin `full` → Escape → la pantalla de antes (`full`, mismo título)
  c06_arrastrar      200 px hacia abajo con eventos táctiles (y, de respaldo, de puntero): una hoja (shExtra) SÍ se cierra (control: si la simulación no cierra la
                     hoja el caso falla); las 20 variantes de pantalla NO se cierran y siguen en top 0
  c07_lista_unica    PANT.splice(PANT.indexOf('month'),1) → shMonth() abre sin `full`; shTotal() (que sigue en la lista) sigue con `full`; con la lista restaurada vuelve `full`
  c08_medidas        320×568, 390×844, 440×956 × día/noche × es/en × (total, bgsplit, whatif_extra): título ≤ 2 renglones y sin cortar, franja dentro de la pantalla,
                     «Atrás» (o «Back») de al menos 44 px de alto, pantalla de 0 a H
  c09_consola        sin errores de consola ni de página abriendo y cerrando todo (y en todos los demás casos)
  c10_franja_fija    (del spec 6v.2 b, no estaba en el encargo) al bajar el contenido la franja no se mueve
Cada caso imprime un JSON con `ok` y lo medido; al final un resumen y `assert` (salida ≠ 0 si algo falla).

Dudas del spec (se eligió lo más razonable):
  · No dice qué clase ni qué etiqueta tiene la franja: se busca por texto. «‹ Atrás»: se acepta el «‹» dentro del texto o puesto aparte (CSS); se pide «Atrás» / «Back».
  · «Respeta el área segura»: en Chromium el área segura es 0, así que se pide que la franja empiece en y ≤ 2. No comprobado en iPhone.
  · «Ninguna franja corta el título en más de 2 renglones»: se midió alto / line-height ≤ 2 y que el texto no quede recortado por overflow (scrollHeight).
    Si la app lo recorta con puntos suspensivos en 2 renglones, esta prueba lo toma como falla (el spec dice «título», no «título recortado»).
  · «Entra deslizándose desde la derecha» (6v.2 c) y la animación de hoja sobre pantalla: no se miden (dependen del reloj); la prueba corre con «reducir movimiento».
  · El spec no dice qué pasa si la hoja se arrastra desde la franja de una pantalla vs. desde el contenido: se prueba desde los dos (y+14 y y+120 de la parte de arriba).
  · Las tres variantes de whatif distintas de 'extra' (job, raise, surprise) salen de otras pruebas del repo, no del spec 6v (que dice «sus cuatro estados»).
  · `bgl` y el resto de las que muestran datos usan el ejemplo «Compras a cuotas» (loadDemo('cuotas')) más gastos del PRO escritos aquí. Si una hoja no abriera por falta
    de datos, el caso lo dice (`no_abrio`) y falla: no se da por buena.
  · «Ajustes durante Armá tu plan»: se abre con wizOpen() y después shSettings(), como dice el encargo.

Resultado contra la v7.80.2 (APP_DIR=/tmp/claude-0/w7802/app; ninguna hoja tiene `full`, no existe PANT), medido el 29 oct:
  FALLAN 8 de 10:
   c01  0 de 20 variantes cumplen: full=false en las 20, rect [0, 95..636, 440, 956] (no 0 a 956), sin botón «Atrás», `h3_repetido_adentro` (el título es el h3 de la hoja).
        El control (con la hoja cerrada las pestañas se ven) pasa.
   c03  0 de 60 cierres: ninguna abre como pantalla; «Atrás» no existe (pudo_hacerlo=false); go_back y Escape sí cierran, pero la variante ya falla por no ser pantalla.
   c04  hist y «Cambiar deuda» sin `full`, hay_atras=false, el título de la franja es null; «Atrás» no se puede tocar y la hoja de la deuda queda abierta.
   c05  «Ya pagué» abre su hoja (bien), pero al cerrarla la hoja del mes vuelve sin `full` (full=false, titulo null).
   c06  el control pasa (la hoja shExtra se cierra con touch y+14 y y+120; con eventos de puntero no) y 0 de 20 pantallas aguantan: las 20 se cierran
        al primer arrastre (top 958.7).
   c07  no existe el arreglo global PANT (hay_PANT=false).
   c08  0 de 36 medidas: no_es_pantalla, sin_boton_atras, rect top 56.8 a 568 (a 320×568).
   c10  sin franja en las 6.
  PASAN 2: c02 (las 5 hojas ya eran hoja: sin `full`, top 321 a 686) y c09 (sin errores; abrieron las 20).
Contra la versión en construcción (/tmp/claude-0/w781/app, 29 oct 18:30, sin terminar) pasan c01 a c10 (la prueba sí puede pasar).

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  APP_DIR=/ruta/a/app python v781test.py        (sin APP_DIR: ../app)
  SOLO=c03,c06 python v781test.py
Chromium sin service worker, reloj fijo (28 oct 2026, 10:00 en Costa Rica), 440×956 con toque; se toca de verdad con page.click.
"""
import asyncio, functools, http.server, json, os, sys, threading

from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
APP_DIR = os.path.abspath(os.environ.get('APP_DIR') or os.path.join(AQUI, '..', 'app'))
CHROME = os.environ.get('CHROME') or next((p for p in ('/opt/pw-browsers/chromium-1243/chrome-linux64/chrome', '/opt/pw-browsers/chromium') if os.path.exists(p)), None)
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
RELOJ = '2026-10-28T10:00:00-06:00'
ESPERA = 650   # lo que se espera después de abrir o cerrar (con «reducir movimiento» no hay animación; es margen)
URL = ''


class _Callado(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def servir():
    h = functools.partial(_Callado, directory=APP_DIR)
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f'http://127.0.0.1:{srv.server_address[1]}/'


# ---------------------------------------------------------------------------------------------- datos y variantes
GASTOS = [
    {'id': 'x1', 'd': '2026-10-05', 'a': 20000, 'k': 'comida', 'm': 'PALI', 'src': 'mano'},
    {'id': 'x2', 'd': '2026-10-09', 'a': 35000, 'k': 'comida', 'm': 'SUPER', 'src': 'mano'},
    {'id': 'x3', 'd': '2026-10-14', 'a': 12000, 'k': 'comida', 'm': '', 'src': 'mano'},
    {'id': 'x4', 'd': '2026-10-21', 'a': 18000, 'k': 'comida', 'm': 'FERIA', 'src': 'mano'},
    {'id': 'x5', 'd': '2026-10-06', 'a': 150000, 'k': 'casa', 'm': 'ALQUILER', 'src': 'mano'},
    {'id': 'x6', 'd': '2026-10-12', 'a': 9000, 'k': 'pasajes', 'm': '', 'src': 'mano'},
    {'id': 'x7', 'd': '2026-10-15', 'a': 8000, 'k': 'familia', 'm': '', 'src': 'mano'},
    {'id': 'x8', 'd': '2026-10-17', 'a': 25000, 'k': 'gustos', 'm': 'CINE', 'src': 'mano'},
    {'id': 'x9', 'd': '2026-10-19', 'a': 15000, 'k': 'otros', 'm': 'CAFE', 'src': 'mano'},
    {'id': 'x10', 'd': '2026-10-20', 'a': 5000, 'k': 'otros', 'm': '', 'src': 'mano'},
    {'id': 'x11', 'd': '2026-10-26', 'a': 7000, 'k': 'otros', 'm': 'ZAPATERIA', 'src': 'mano'},
]
GRP = [{'id': 'casa', 'n': '', 'a': 300000, 'c': 'dorado'}, {'id': 'comida', 'n': '', 'a': 250000, 'c': 'verde'},
       {'id': 'pasajes', 'n': '', 'a': 100000, 'c': 'celeste'}, {'id': 'familia', 'n': '', 'a': 60000, 'c': 'rosado'},
       {'id': 'gustos', 'n': '', 'a': 90000, 'c': 'violeta'}]

# variante · (cómo se abre, nombre en PANT)
VARIANTES = {
    'month': ("shMonth()", 'month'),
    'total': ("shTotal()", 'total'),
    'cuotas': ("shCuotas()", 'cuotas'),
    'pays': ("shPays()", 'pays'),
    'fundlog': ("shFundLog()", 'fundlog'),
    'bgl_comida': ("shBgList('comida')", 'bgl'),
    'bgl_otros': ("shBgList('otros')", 'bgl'),
    'album': ("shAlbum()", 'album'),
    'bgsplit': ("shBgSplit()", 'bgsplit'),
    'debt_cambiar': ("shDebt('k1')", 'debt'),
    'debt_nueva': ("shDebt()", 'debt'),
    'ing_campos': ("shIng(true)", 'ing'),
    'more': ("shMore()", 'more'),
    # 'settings' (shSettings() durante wizOpen()) ya no es variante: v7.116 · spec 6bx.4 (K099) quitó esa hoja; dentro de Armá tu plan
    # shSettings() sin campo no abre nada. Ajustes sigue en PANT (c07) y fuera del armado es la pantalla de #view. Lo que queda de ella
    # se mide en c01 como `settings_en_arma_tu_plan_no_abre` (falla con la v7.115, que abría la hoja «Ajustes»).
    'hist': ("shHist('k1')", 'hist'),
    'whatif_extra': ("shWhatIf('extra')", 'whatif'),
    'whatif_job': ("shWhatIf('job')", 'whatif'),
    'whatif_raise': ("shWhatIf('raise')", 'whatif'),
    'whatif_surprise': ("shWhatIf('surprise')", 'whatif'),
    'pro': ("shPro()", 'pro'),
}
QUINCE = ['month', 'total', 'cuotas', 'pays', 'fundlog', 'bgl', 'album', 'bgsplit', 'debt', 'ing', 'more', 'settings', 'hist', 'whatif', 'pro']
HOJAS = {  # siguen siendo hoja
    'pay': "shPay('k1')", 'extra': "shExtra()", 'ess': "shEss()", 'setfield_name': "shSetField('name')", 'ing_leer': "shIng(false)",
}

# ---------------------------------------------------------------------------------------------- JS que se inyecta
N = "s=>String(s==null?'':s).replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim()"
VIS = ("e=>{if(!e)return false;const r=e.getBoundingClientRect(),q=getComputedStyle(e);"
       "return r.width>2&&r.height>2&&q.display!=='none'&&q.visibility!=='hidden'&&+q.opacity>0}")

PREPARAR = """(cfg)=>{
  S.lang=cfg.lang;S.theme=cfg.theme;S.onboarded=true;S.toured=true;S.nameAsked=true;
  S.tips={today:1,debts:1,money:1,savings:1,progress:1};
  S.pro={on:true,g:cfg.gastos,q:{on:false,a:0},grp:cfg.grp};
  save();try{applyTheme()}catch(e){}tab='today';render();}"""

# lo que se ve de la hoja: estado, rect, botón «Atrás», franja, título, h3 de adentro, pestañas
LEER = """()=>{const N=%s,vis=%s;const sh=document.getElementById('sheet');
  const out={existe:!!sh,abierta:false,full:false,clases:'',rect:null,W:innerWidth,H:innerHeight};
  if(!sh)return out;
  const r=sh.getBoundingClientRect();out.abierta=sh.classList.contains('open');out.full=sh.classList.contains('full');out.clases=sh.className;
  out.rect=[Math.round(r.left*10)/10,Math.round(r.top*10)/10,Math.round(r.right*10)/10,Math.round(r.bottom*10)/10];
  const rxBack=/^[\\u2039<]?\\s*(Atr\\u00e1s|Back)$/;
  const cand=[...sh.querySelectorAll('button,[role=button],a,[data-action]')].filter(e=>vis(e)&&rxBack.test(N(e.textContent))&&e.getBoundingClientRect().top<120);
  const back=cand[0]||null;out.hay_atras=!!back;
  let strip=null,titulo='';
  if(back){const bl=N(back.textContent);const br=back.getBoundingClientRect();
    out.atras={texto:bl,alto:Math.round(br.height*10)/10,ancho:Math.round(br.width*10)/10,rect:[br.left,br.top,br.right,br.bottom].map(x=>Math.round(x*10)/10)};
    strip=back.parentElement;
    while(strip&&strip!==sh){const t=N(strip.textContent).replace(bl,'').trim();if(t){titulo=t;break}strip=strip.parentElement}
    if(!strip||strip===sh){strip=back.parentElement;titulo=''}
    const s=strip.getBoundingClientRect();out.franja={rect:[s.left,s.top,s.right,s.bottom].map(x=>Math.round(x*10)/10),alto:Math.round(s.height*10)/10};
    out.titulo=titulo;
    // el elemento más hondo, visible, con exactamente ese texto, arriba
    let te=null;for(const e of sh.querySelectorAll('*')){if(!vis(e)||N(e.textContent)!==titulo||e.getBoundingClientRect().top>200)continue;
      if([...e.children].some(c=>N(c.textContent)===titulo))continue;te=e;break}
    if(te){let b=te;while(b&&b!==sh&&getComputedStyle(b).display==='inline')b=b.parentElement;
      const cs=getComputedStyle(b),tr=b.getBoundingClientRect();let lh=parseFloat(cs.lineHeight);if(!(lh>0))lh=parseFloat(cs.fontSize)*1.2;
      const t2=te.getBoundingClientRect();
      out.titulo_el={rect:[t2.left,t2.top,t2.right,t2.bottom].map(x=>Math.round(x*10)/10),alto:Math.round(tr.height*10)/10,line_height:Math.round(lh*100)/100,
        renglones:Math.round(tr.height/lh*100)/100,cortado:(b.scrollHeight>b.clientHeight+2)||(b.scrollWidth>b.clientWidth+2),etiqueta:te.tagName.toLowerCase()};
      const a=out.atras.rect;out.titulo_el.cruza_atras=!(t2.right<=a[0]+1||t2.left>=a[2]-1||t2.bottom<=a[1]+1||t2.top>=a[3]-1);
      out.titulo_el.dentro_franja=t2.left>=s.left-1&&t2.right<=s.right+1&&t2.top>=s.top-1&&t2.bottom<=s.bottom+1}
  }
  // h3 visibles afuera de la franja
  out.h3_visibles=[...sh.querySelectorAll('h3')].filter(h=>vis(h)&&!(strip&&strip.contains(h))).map(h=>N(h.textContent));
  out.h3_todos=[...sh.querySelectorAll('h3')].map(h=>N(h.textContent));
  // pestañas
  const tabs=document.querySelector('.tabs');let tv=false;
  if(tabs){const q=getComputedStyle(tabs),tr=tabs.getBoundingClientRect();
    if(tr.width>0&&tr.height>0&&q.display!=='none'&&q.visibility!=='hidden'&&+q.opacity>0){
      tv=[[.5,.5],[.12,.5],[.88,.5],[.5,.2],[.5,.8]].some(([a,b])=>{const x=tr.left+tr.width*a,y=tr.top+tr.height*b;if(x<0||y<0||x>=innerWidth||y>=innerHeight)return false;
        const el=document.elementFromPoint(x,y);return !!el&&!sh.contains(el)})}
    out.tabs_rect=[tr.left,tr.top,tr.right,tr.bottom].map(x=>Math.round(x*10)/10);}
  out.tabs_se_ven=tv;
  out.h3_primero=N((sh.querySelector('h3')||{textContent:''}).textContent);
  return out}""" % (N, VIS)

ETIQUETAR_ATRAS = """()=>{const N=%s,vis=%s;const sh=document.getElementById('sheet');if(!sh)return false;
  document.querySelectorAll('[data-pt-atras]').forEach(e=>e.removeAttribute('data-pt-atras'));
  const rx=/^[\\u2039<]?\\s*(Atr\\u00e1s|Back)$/;
  const c=[...sh.querySelectorAll('button,[role=button],a,[data-action]')].filter(e=>vis(e)&&rx.test(N(e.textContent))&&e.getBoundingClientRect().top<120)[0];
  if(!c)return false;c.setAttribute('data-pt-atras','1');return true}""" % (N, VIS)

ETIQUETAR_TEXTO = """(pat)=>{const N=%s,vis=%s;const sh=document.getElementById('sheet');if(!sh)return false;
  document.querySelectorAll('[data-pt-tocar]').forEach(e=>e.removeAttribute('data-pt-tocar'));
  const rx=new RegExp(pat);
  const c=[...sh.querySelectorAll('button,[role=button],a,[data-action]')].filter(e=>vis(e)&&rx.test(N(e.textContent)))[0];
  if(!c)return false;c.scrollIntoView({block:'center'});c.setAttribute('data-pt-tocar','1');return true}""" % (N, VIS)

ARRASTRAR = """async ([x,y,dy,modo])=>{const sh=document.getElementById('sheet');
  const tgt=document.elementFromPoint(x,y);const el=(tgt&&sh&&sh.contains(tgt))?tgt:sh;
  const wait=ms=>new Promise(r=>setTimeout(r,ms));const n=10;
  if(modo==='touch'){
    const mk=yy=>new Touch({identifier:7,target:el,clientX:x,clientY:yy,pageX:x,pageY:yy,screenX:x,screenY:yy,radiusX:2,radiusY:2,force:1});
    const ev=(type,yy,fin)=>{const t=mk(yy);return new TouchEvent(type,{bubbles:true,cancelable:true,composed:true,touches:fin?[]:[t],targetTouches:fin?[]:[t],changedTouches:[t]})};
    el.dispatchEvent(ev('touchstart',y));
    for(let i=1;i<=n;i++){await wait(20);el.dispatchEvent(ev('touchmove',y+dy*i/n))}
    await wait(30);el.dispatchEvent(ev('touchend',y+dy,true));
  }else{
    const pe=(type,yy)=>new PointerEvent(type,{pointerId:7,pointerType:'touch',isPrimary:true,bubbles:true,cancelable:true,composed:true,clientX:x,clientY:yy,button:0,buttons:type==='pointerup'?0:1});
    el.dispatchEvent(pe('pointerdown',y));
    for(let i=1;i<=n;i++){await wait(20);el.dispatchEvent(pe('pointermove',y+dy*i/n))}
    await wait(30);el.dispatchEvent(pe('pointerup',y+dy));
  }
  return {objetivo:el===sh?'#sheet':el.tagName.toLowerCase()+(el.className&&typeof el.className==='string'?'.'+el.className.split(' ')[0]:'')}}"""


# ---------------------------------------------------------------------------------------------- ayudas
def solo_si(nombre):
    return not SOLO or any(nombre == s or nombre.split('_')[0] == s for s in SOLO)


async def nueva(b, W=440, H=956, lang='es', theme='light', movimiento='reduce'):
    ctx = await b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2, is_mobile=True, has_touch=True,
                              locale='es-CR' if lang == 'es' else 'en-US', timezone_id='America/Costa_Rica', service_workers='block',
                              reduced_motion=movimiento)
    ctx.set_default_timeout(8000); ctx.set_default_navigation_timeout(60000)
    pg = await ctx.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)[:300]))
    pg.on('console', lambda m: errs.append('console: ' + m.text[:300]) if m.type == 'error' and not m.location.get('url', '').endswith('/favicon.ico') else None)
    await pg.clock.set_fixed_time(RELOJ)
    await pg.goto(URL + 'index.html')
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await pg.wait_for_timeout(400)
    await pg.evaluate("()=>{loadDemo('cuotas')}")
    await pg.wait_for_timeout(300)
    await pg.evaluate(PREPARAR, {'lang': lang, 'theme': theme, 'gastos': GASTOS, 'grp': GRP})
    await pg.wait_for_timeout(350)
    return ctx, pg, errs


async def abrir(pg, v, espera=ESPERA):
    """Abre la variante `v` como lo haría la app. Devuelve el estado leído."""
    if v == 'settings':
        await pg.evaluate("()=>wizOpen()")
        await pg.wait_for_timeout(400)
    js = VARIANTES[v][0] if v in VARIANTES else HOJAS[v]
    await pg.evaluate("()=>{" + js + "}")
    await pg.wait_for_timeout(espera)
    return await pg.evaluate(LEER)


async def leer(pg):
    return await pg.evaluate(LEER)


async def tocar_atras(pg):
    ok = await pg.evaluate(ETIQUETAR_ATRAS)
    if not ok:
        return False
    await pg.click('[data-pt-atras="1"]')
    await pg.wait_for_timeout(ESPERA)
    return True


_CACHE_H3 = {}


async def titulo_hoja(b, v, lang='es'):
    """El primer h3 que tenía la hoja: se abre en una página aparte con PANT vacío (la misma hoja sin `full`). Si no existe PANT (v7.80.2), tal cual se abre."""
    k = (v, lang)
    if k in _CACHE_H3:
        return _CACHE_H3[k]
    ctx, pg, errs = await nueva(b, lang=lang)
    try:
        await pg.evaluate("()=>{if(typeof PANT!=='undefined'){window.__pant=PANT.slice();PANT.length=0}}")
        m = await abrir(pg, v)
        _CACHE_H3[k] = {'h3': m['h3_primero'], 'abierta': m['abierta'], 'full': m['full'], 'rect': m['rect']}
    finally:
        await ctx.close()
    return _CACHE_H3[k]


def caso(nombre, ok, medido, errs=()):
    return {'caso': nombre, 'ok': bool(ok) and not errs, 'errores': list(errs), 'medido': medido}


def cerca(a, b, tol=1.0):
    return a is not None and abs(a - b) <= tol


# ---------------------------------------------------------------------------------------------- casos
def revisar_pantalla(m, titulo_esperado, W=440, H=956):
    """Todas las condiciones de 6v.5 (primer punto) para una pantalla ya abierta. Devuelve (ok, fallas)."""
    f = []
    if not m['abierta']: f.append('no_abrio')
    if not m['full']: f.append('sin_clase_full')
    r = m['rect'] or [None] * 4
    if not (cerca(r[0], 0) and cerca(r[1], 0) and cerca(r[2], W) and cerca(r[3], H)): f.append(f'rect_{r}_no_es_0_0_{W}_{H}')
    if not m['hay_atras']: f.append('sin_boton_atras')
    else:
        if m['atras']['texto'].lstrip('‹< ') not in ('Atrás', 'Back'): f.append('texto_atras_' + m['atras']['texto'])
        if not m.get('titulo'): f.append('franja_sin_titulo')
        elif titulo_esperado is not None and m['titulo'] != titulo_esperado: f.append(f"titulo_{m['titulo']!r}_no_es_{titulo_esperado!r}")
        if m.get('franja') and m['franja']['rect'][1] > 2: f.append('franja_no_esta_arriba')
    if titulo_esperado and titulo_esperado in m['h3_visibles']: f.append('h3_repetido_adentro')
    if m['tabs_se_ven']: f.append('pestanas_se_ven')
    return (not f), f


async def c01_abren(b):
    res, ok = {}, True
    errs = []
    # control de la medición de pestañas: con la hoja cerrada las pestañas SÍ se ven (si no, «tabs_se_ven = false» no probaría nada)
    ctx, pg, e = await nueva(b); errs += e
    try:
        c = await leer(pg)
        res['control_pestanas_visibles_sin_hoja'] = {'ok': bool(c['tabs_se_ven']) and not c['abierta'], 'tabs_se_ven': c['tabs_se_ven'], 'abierta': c['abierta'], 'tabs_rect': c.get('tabs_rect')}
        ok = ok and res['control_pestanas_visibles_sin_hoja']['ok']
    finally:
        await ctx.close()
    for v in VARIANTES:
        base = await titulo_hoja(b, v)
        ctx, pg, e = await nueva(b)
        errs += e
        try:
            m = await abrir(pg, v)
            pasa, fallas = revisar_pantalla(m, base['h3'])
            res[v] = {'ok': pasa, 'fallas': fallas, 'full': m['full'], 'rect': m['rect'], 'titulo_franja': m.get('titulo'), 'h3_de_la_hoja': base['h3'],
                      'h3_visibles_adentro': m['h3_visibles'], 'tabs_se_ven': m['tabs_se_ven'], 'atras': (m.get('atras') or {}).get('texto')}
            if not base['h3']:
                res[v]['aviso'] = 'la hoja sin full no trae h3 (o no abrió): no hay título con qué comparar'; res[v]['ok'] = False
            ok = ok and res[v]['ok']
        finally:
            await ctx.close()
    # v7.116 · spec 6bx.4 (K099): en Armá tu plan shSettings() no abre ninguna hoja, no deja el título de Ajustes en #sheet y no cambia de paso
    ctx, pg, e = await nueva(b); errs += e
    try:
        await pg.evaluate("()=>wizOpen()"); await pg.wait_for_timeout(400)
        p0 = await pg.evaluate("()=>wiz?wiz.step:null")
        await pg.evaluate("()=>{shSettings()}"); await pg.wait_for_timeout(ESPERA)
        m = await leer(pg)
        q = await pg.evaluate("()=>{const sh=document.getElementById('sheet');return {titulo:!!(sh&&String(sh.innerText||'').includes(t('sh_settings_h'))),wiz:!!wiz,paso:wiz?wiz.step:null}}")
        pasa = not m['abierta'] and not q['titulo'] and q['wiz'] and q['paso'] == p0
        res['settings_en_arma_tu_plan_no_abre'] = {'ok': pasa, 'abierta': m['abierta'], 'full': m['full'], 'titulo_de_ajustes_en_la_hoja': q['titulo'],
                                                   'sigue_en_arma_tu_plan': q['wiz'], 'paso_antes': p0, 'paso_despues': q['paso']}
        ok = ok and pasa
    finally:
        await ctx.close()
    return caso('c01_abren', ok, res, errs)


async def c02_hojas(b):
    res, ok, errs = {}, True, []
    for v in HOJAS:
        ctx, pg, e = await nueva(b); errs += e
        try:
            m = await abrir(pg, v)
            r = m['rect'] or [0, 0, 0, 0]
            pasa = m['abierta'] and not m['full'] and r[1] > 0
            res[v] = {'ok': pasa, 'abierta': m['abierta'], 'full': m['full'], 'clases': m['clases'], 'rect': m['rect'], 'tabs_se_ven': m['tabs_se_ven']}
            ok = ok and pasa
        finally:
            await ctx.close()
    return caso('c02_hojas', ok, res, errs)


async def _cerrar_con(pg, como):
    if como == 'atras':
        return await tocar_atras(pg)
    if como == 'go_back':
        await pg.go_back(); await pg.wait_for_timeout(ESPERA); return True
    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(ESPERA)
    return True


async def c03_cierres(b):
    res, ok, errs = {}, True, []
    for v in VARIANTES:
        res[v] = {}
        for como in ('atras', 'go_back', 'escape'):
            ctx, pg, e = await nueva(b); errs += e
            try:
                m0 = await abrir(pg, v)
                hizo = await _cerrar_con(pg, como)
                vivo = await pg.evaluate("()=>typeof S!=='undefined'")
                m1 = await leer(pg) if vivo else {'abierta': None}
                pasa = bool(m0['abierta'] and m0['full'] and hizo and vivo and m1['abierta'] is False)
                res[v][como] = {'ok': pasa, 'abrio_como_pantalla': m0['full'], 'pudo_hacerlo': hizo, 'app_viva': vivo, 'abierta_despues': m1['abierta']}
                # shIng(true) deja abajo la hoja de leer «Lo que te llega al mes» (así se comporta también la v7.80.2, y es la regla 6v.2 e: al cerrar se vuelve a la de abajo):
                # se acepta volver a esa hoja (sin `full`, con el mismo título) y que un segundo cierre (Escape) la cierre.
                if v == 'ing_campos' and not pasa and m0['full'] and hizo and vivo and m1['abierta'] and not m1['full'] and m1['h3_primero'] == m0.get('titulo'):
                    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(ESPERA)
                    m2 = await leer(pg)
                    pasa = m2['abierta'] is False
                    res[v][como].update({'ok': pasa, 'vuelve_a_la_hoja_de_leer': True, 'abierta_tras_el_segundo_cierre': m2['abierta']})
                ok = ok and pasa
            finally:
                await ctx.close()
    return caso('c03_cierres', ok, res, errs)


async def c04_pantalla_sobre_pantalla(b):
    ctx, pg, errs = await nueva(b)
    R = {}
    try:
        h = await abrir(pg, 'hist')
        R['hist'] = {'full': h['full'], 'titulo': h.get('titulo'), 'abierta': h['abierta']}
        hay = await pg.evaluate(ETIQUETAR_TEXTO, r'^Cambiar(\s|$)')
        R['hay_boton_cambiar'] = hay
        if hay:
            await pg.click('[data-pt-tocar="1"]')
            await pg.wait_for_timeout(ESPERA + 200)
        d = await leer(pg)
        R['cambiar_la_deuda'] = {'abierta': d['abierta'], 'full': d['full'], 'titulo': d.get('titulo'), 'rect': d['rect'], 'hay_atras': d['hay_atras']}
        distinto = bool(d.get('titulo')) and d.get('titulo') != h.get('titulo')
        R['titulo_distinto'] = distinto
        hizo = await tocar_atras(pg)
        R['pudo_tocar_atras'] = hizo
        v = await leer(pg)
        R['vuelve'] = {'abierta': v['abierta'], 'full': v['full'], 'titulo': v.get('titulo'), 'rect': v['rect']}
        misma = v['abierta'] and v['full'] and v.get('titulo') == h.get('titulo') and bool(h.get('titulo'))
        cierra = await tocar_atras(pg)
        z = await leer(pg)
        R['segundo_atras_cierra'] = {'pudo': cierra, 'abierta_despues': z['abierta']}
        ok = (h['full'] and hay and d['abierta'] and d['full'] and distinto and hizo and misma and cierra and not z['abierta'])
    except Exception as ex:
        R['excepcion'] = (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:300]; ok = False
    finally:
        await ctx.close()
    return caso('c04_pantalla_sobre_pantalla', ok, R, errs)


async def c05_hoja_sobre_pantalla(b):
    ctx, pg, errs = await nueva(b)
    R = {}
    try:
        m = await abrir(pg, 'month')
        R['month'] = {'full': m['full'], 'titulo': m.get('titulo'), 'h3': m['h3_primero'], 'abierta': m['abierta']}
        hay = await pg.evaluate(ETIQUETAR_TEXTO, r'^Ya pagué(\s|$)')
        R['hay_boton_ya_pague'] = hay
        if hay:
            await pg.click('[data-pt-tocar="1"]')
            await pg.wait_for_timeout(ESPERA + 200)
        h = await leer(pg)
        R['hoja'] = {'abierta': h['abierta'], 'full': h['full'], 'h3': h['h3_primero'], 'rect': h['rect']}
        r = h['rect'] or [0, 0, 0, 0]
        es_hoja = h['abierta'] and not h['full'] and r[1] > 0
        await pg.keyboard.press('Escape'); await pg.wait_for_timeout(ESPERA + 200)
        v = await leer(pg)
        R['despues_de_escape'] = {'abierta': v['abierta'], 'full': v['full'], 'titulo': v.get('titulo'), 'rect': v['rect']}
        vuelve = v['abierta'] and v['full'] and bool(m.get('titulo')) and v.get('titulo') == m.get('titulo')
        ok = m['full'] and hay and es_hoja and vuelve
    except Exception as ex:
        R['excepcion'] = (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:300]; ok = False
    finally:
        await ctx.close()
    return caso('c05_hoja_sobre_pantalla', ok, R, errs)


COMBOS = [('touch', 14), ('touch', 120), ('pointer', 14), ('pointer', 120)]


async def _arrastrar(pg, modo, desfase):
    m = await leer(pg)
    top = (m['rect'] or [0, 0, 0, 0])[1]
    x = 220
    y = max(2, int(top) + desfase)
    info = await pg.evaluate(ARRASTRAR, [x, y, 200, modo])
    await pg.wait_for_timeout(ESPERA + 250)
    return info


async def c06_arrastrar(b):
    R, errs = {'hoja_control': {}, 'pantallas': {}}, []
    # control: una hoja SÍ se cierra
    cierra_alguna = False
    for modo, des in COMBOS:
        ctx, pg, e = await nueva(b); errs += e
        try:
            antes = await abrir(pg, 'extra')
            info = await _arrastrar(pg, modo, des)
            despues = await leer(pg)
            cerro = antes['abierta'] and not despues['abierta']
            R['hoja_control'][f'{modo}_y+{des}'] = {'abierta_antes': antes['abierta'], 'full_antes': antes['full'], 'cerro': cerro, 'objetivo': info['objetivo']}
            cierra_alguna = cierra_alguna or cerro
        finally:
            await ctx.close()
    ok = cierra_alguna
    # las pantallas NO se cierran
    for v in VARIANTES:
        ctx, pg, e = await nueva(b); errs += e
        try:
            antes = await abrir(pg, v)
            R['pantallas'][v] = {'full_antes': antes['full'], 'intentos': {}}
            todo = antes['abierta'] and antes['full']
            for modo, des in COMBOS:
                if not (await leer(pg))['abierta']:
                    break
                await _arrastrar(pg, modo, des)
                d = await leer(pg)
                sigue = d['abierta'] and d['full'] and cerca((d['rect'] or [None, None])[1], 0, 1.5)
                R['pantallas'][v]['intentos'][f'{modo}_y+{des}'] = {'sigue_abierta': d['abierta'], 'full': d['full'], 'top': (d['rect'] or [None, None])[1]}
                todo = todo and sigue
            R['pantallas'][v]['ok'] = bool(todo)
            ok = ok and bool(todo)
        finally:
            await ctx.close()
    R['control_valido'] = cierra_alguna
    return caso('c06_arrastrar', ok, R, errs)


async def c07_lista_unica(b):
    ctx, pg, errs = await nueva(b)
    R = {}
    try:
        R['hay_PANT'] = await pg.evaluate("()=>typeof PANT!=='undefined'&&Array.isArray(PANT)")
        if not R['hay_PANT']:
            R['nota'] = 'no existe el arreglo global PANT'
            m = await abrir(pg, 'month'); R['sin_PANT_month'] = {'full': m['full'], 'abierta': m['abierta']}
            return caso('c07_lista_unica', False, R, errs)
        R['PANT'] = await pg.evaluate("()=>PANT.slice()")
        R['faltan'] = [n for n in QUINCE if n not in R['PANT']]
        R['trae_los_15'] = not R['faltan']
        a = await abrir(pg, 'month')
        R['con_month_en_la_lista'] = {'full': a['full'], 'abierta': a['abierta']}
        await pg.evaluate("()=>closeSheet(true)"); await pg.wait_for_timeout(ESPERA)
        await pg.evaluate("()=>{PANT.splice(PANT.indexOf('month'),1)}")
        m = await abrir(pg, 'month')
        r = m['rect'] or [0, 0, 0, 0]
        R['sin_month_en_la_lista'] = {'abierta': m['abierta'], 'full': m['full'], 'rect': m['rect'], 'hay_atras': m['hay_atras'], 'h3_primero': m['h3_primero']}
        es_hoja = m['abierta'] and not m['full'] and r[1] > 0 and not m['hay_atras']
        await pg.evaluate("()=>closeSheet(true)"); await pg.wait_for_timeout(ESPERA)
        t = await abrir(pg, 'total')
        R['total_sigue_pantalla'] = {'abierta': t['abierta'], 'full': t['full']}
        await pg.evaluate("()=>closeSheet(true)"); await pg.wait_for_timeout(ESPERA)
        await pg.evaluate("()=>{PANT.push('month')}")
        n = await abrir(pg, 'month')
        R['month_de_vuelta'] = {'abierta': n['abierta'], 'full': n['full']}
        ok = a['full'] and R['trae_los_15'] and es_hoja and t['abierta'] and t['full'] and n['abierta'] and n['full']
    except Exception as ex:
        R['excepcion'] = (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:300]; ok = False
    finally:
        await ctx.close()
    return caso('c07_lista_unica', ok, R, errs)


MEDIDAS = [(320, 568), (390, 844), (440, 956)]


async def c08_medidas(b):
    R, ok, errs = {}, True, []
    for (W, H) in MEDIDAS:
        for tema in ('light', 'dark'):
            for lang in ('es', 'en'):
                for v in ('total', 'bgsplit', 'whatif_extra'):
                    clave = f'{W}x{H}_{tema}_{lang}_{v}'
                    ctx, pg, e = await nueva(b, W=W, H=H, lang=lang, theme=tema); errs += e
                    try:
                        m = await abrir(pg, v)
                        f = []
                        if not (m['abierta'] and m['full']): f.append('no_es_pantalla')
                        if not m['hay_atras']: f.append('sin_boton_atras')
                        else:
                            if m['atras']['alto'] < 44: f.append(f"atras_alto_{m['atras']['alto']}")
                            esperado = 'Atrás' if lang == 'es' else 'Back'
                            if m['atras']['texto'].lstrip('‹< ') != esperado: f.append('texto_atras_' + m['atras']['texto'])
                            fr = m.get('franja')
                            if not fr: f.append('sin_franja')
                            else:
                                x0, y0, x1, y1 = fr['rect']
                                if x0 < -1 or y0 < -1 or x1 > W + 1 or y1 > H + 1: f.append(f'franja_fuera_{fr["rect"]}')
                            te = m.get('titulo_el')
                            if not te: f.append('sin_titulo_en_la_franja')
                            else:
                                if te['renglones'] > 2.05: f.append(f"titulo_{te['renglones']}_renglones")
                                if te['cortado']: f.append('titulo_cortado')
                                if te['cruza_atras']: f.append('titulo_pisa_el_atras')
                                if not te['dentro_franja']: f.append('titulo_fuera_de_la_franja')
                        r = m['rect'] or [None] * 4
                        if not (cerca(r[1], 0) and cerca(r[3], H) and cerca(r[0], 0) and cerca(r[2], W)): f.append(f'rect_{r}')
                        R[clave] = {'ok': not f, 'fallas': f, 'titulo': m.get('titulo'), 'renglones': (m.get('titulo_el') or {}).get('renglones'),
                                    'atras_alto': (m.get('atras') or {}).get('alto'), 'franja': (m.get('franja') or {}).get('rect'), 'rect': m['rect']}
                        ok = ok and not f
                    finally:
                        await ctx.close()
    return caso('c08_medidas', ok, R, errs)


async def c09_consola(b):
    """Abre y cierra todo en una sola página, de las tres maneras, y mira la consola."""
    ctx, pg, errs = await nueva(b)
    R, abrio = {}, 0
    try:
        for i, v in enumerate(VARIANTES):
            m = await abrir(pg, v, espera=350)
            abrio += 1 if m['abierta'] else 0
            como = ('atras', 'go_back', 'escape')[i % 3]
            if como == 'atras' and not await tocar_atras(pg):
                await pg.keyboard.press('Escape'); await pg.wait_for_timeout(ESPERA)
            elif como == 'go_back':
                await pg.go_back(); await pg.wait_for_timeout(ESPERA)
            elif como == 'escape':
                await pg.keyboard.press('Escape'); await pg.wait_for_timeout(ESPERA)
            if (await leer(pg))['abierta']:
                await pg.evaluate("()=>closeSheet(true)"); await pg.wait_for_timeout(300)
        for v in HOJAS:
            await abrir(pg, v, espera=300)
            await pg.keyboard.press('Escape'); await pg.wait_for_timeout(450)
            if (await leer(pg))['abierta']:
                await pg.evaluate("()=>closeSheet(true)"); await pg.wait_for_timeout(300)
        R['abrieron'] = abrio
        R['de'] = len(VARIANTES)
    except Exception as ex:
        R['excepcion'] = (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:300]
    finally:
        await ctx.close()
    return caso('c09_consola', 'excepcion' not in R and R.get('abrieron') == len(VARIANTES), R, errs)


SCROLL = """()=>{const sh=document.getElementById('sheet');const hecho=[];
  for(const e of [sh,...sh.querySelectorAll('*')]){if(e.scrollHeight>e.clientHeight+40){const q=getComputedStyle(e).overflowY;if(sh===e||q==='auto'||q==='scroll'){e.scrollTop=e.scrollHeight;hecho.push({tag:e.tagName.toLowerCase(),baja:Math.round(e.scrollTop)})}}}
  window.scrollTo(0,document.documentElement.scrollHeight);return hecho}"""


async def c10_franja_fija(b):
    R, ok, errs = {}, True, []
    for v in ('total', 'pays', 'month', 'whatif_extra', 'album', 'cuotas'):
        ctx, pg, e = await nueva(b, H=480); errs += e
        try:
            m = await abrir(pg, v)
            if not m['hay_atras']:
                R[v] = {'ok': False, 'fallas': ['sin_franja'], 'full': m['full']}; ok = False; continue
            antes = m['franja']['rect']
            hecho = await pg.evaluate(SCROLL)
            await pg.wait_for_timeout(300)
            d = await leer(pg)
            despues = (d.get('franja') or {}).get('rect')
            pasa = bool(despues) and all(cerca(antes[i], despues[i], 1.5) for i in range(4)) and d['hay_atras']
            R[v] = {'ok': pasa, 'franja_antes': antes, 'franja_despues': despues, 'se_movio_el_contenido': hecho, 'hay_atras_despues': d['hay_atras']}
            if not hecho: R[v]['aviso'] = 'no había nada que bajar a 440x480: el caso es débil para esta hoja'
            ok = ok and pasa
        finally:
            await ctx.close()
    return caso('c10_franja_fija', ok, R, errs)


CASOS = [('c01_abren', c01_abren), ('c02_hojas', c02_hojas), ('c03_cierres', c03_cierres), ('c04_pantalla_sobre_pantalla', c04_pantalla_sobre_pantalla),
         ('c05_hoja_sobre_pantalla', c05_hoja_sobre_pantalla), ('c06_arrastrar', c06_arrastrar), ('c07_lista_unica', c07_lista_unica),
         ('c08_medidas', c08_medidas), ('c09_consola', c09_consola), ('c10_franja_fija', c10_franja_fija)]


async def main():
    global URL
    srv, URL = servir()
    res = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for nombre, fn in CASOS:
            if not solo_si(nombre):
                continue
            try:
                r = await fn(b)
            except Exception as ex:
                r = {'caso': nombre, 'ok': False, 'excepcion': (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:400]}
            r['app'] = APP_DIR
            print(json.dumps(r, ensure_ascii=False, default=str)); sys.stdout.flush()
            res.append(r)
        await b.close()
    srv.shutdown()
    malos = [r['caso'] for r in res if not r['ok']]
    print(json.dumps({'resumen': 'v781test', 'app': APP_DIR, 'fallan': malos, 'pasan': [r['caso'] for r in res if r['ok']]}, ensure_ascii=False))
    assert not malos, 'v781test falla: ' + ', '.join(malos)


if __name__ == '__main__':
    asyncio.run(main())
