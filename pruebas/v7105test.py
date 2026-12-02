"""v7105test.py · prueba independiente de la v7.105 (spec «## 6be»: lo que vio Wilmer en la v7.103 desde su iPhone).

Regla 12: la escribió un agente que no construye la v7.105, desde el texto de 6be (y de lo que cita: 6aw.2 b y c, 6aw.5, 6az.4, 6az.5,
6u.4 5, 6ac) y sin leer el código nuevo. De la app se usa solo lo que ya existía para LLEGAR (el estado en localStorage, S, save(), render(),
tab, shPay, shExtra, shBgSplit, shEss, closeSheet, las pestañas, [data-action=pf-pro] y [data-action=pf-toggle] de la hoja del PRO,
#bgN_<grupo>, #bgA_<grupo>, [data-action=bg-save], el recorrido #tour/#tourN/#tourT/#tourNext/#tourSkip) y para LEER (la pantalla: fotos,
elementFromPoint, estilos calculados) y lo que 6be nombra (`--card`, `S.proTour`). El lápiz de 6be.3 se busca por la tinta de la foto, no
por su clase. Los textos esperados del recorrido del PRO son los de pruebas/v7100/_v7100.py (copiados del spec 6az.4).

Cada caso imprime un JSON con sus ok_* (tienen que ser verdaderos), info_* (lo que se vio cuando algo falla) y errores (consola y página:
vacío). Los ok_control_* pasan con la v7.104 y con la v7.105 (muestran que la prueba llega a donde dice, o son lo que 6be dice que no
cambia); los demás son lo nuevo y fallan con la v7.104.

  teclado  6be.1  teclado simulado (visualViewport falso, como 6aw.5 b) en «Cuánto va a cada grupo», «Ya pagué» y «Anotar un pago extra»,
                  a 320, 390 y 440, de día y de noche: entre el borde de abajo de la hoja y el borde de la pantalla
                  · ok_*_relleno_puntos   en 15 puntos (5 alturas × izquierda, centro, derecha) lo que está encima es la hoja o un fondo del
                                          color de la hoja (elementFromPoint con pointer-events forzado, para ver también ::before/::after y
                                          capas que no se tocan); nunca la página (#view, header, .tabs, #shade, html o body sin capa)
                  · ok_*_relleno_foto     en la foto de esa franja, el 99.5 % o más de los píxeles son iguales al primer renglón de su columna (spec 6v8.131 punto 8: el degradé de la hoja sigue derecho; antes, un solo color, --card)
                  · ok_*_relleno_borde    el peor ΔE2000 a lo ancho entre lo que se ve justo encima del borde de abajo de la hoja y el relleno es 6 o menos y no más que con <html data-k344="no"> (6v8.131 puntos 7 y 8; pruebas/k344_borde.py)
                  · ok_*_corrido_*        a 390 y 440 con lo visible corrido (offsetTop 100): lo mismo debajo de la hoja
                  · ok_control_*_sin_teclado_*   al quitar el teclado la hoja vuelve a terminar abajo y lo de abajo es la hoja
                  · ok_control_*_cerrada_*       al cerrar la hoja (teclado quitado antes, o hoja cerrada con el teclado todavía arriba y
                                          después quitado), la franja de abajo es igual a la foto de la página antes de abrir la hoja
                                          (nada del relleno queda). Pasan también con la v7.104 (que no tiene relleno).
  pro-a    6be.2 a  con grupos guardados y el PRO apagado, «Activar» muestra el paso 1 del PRO en Tu plata en 1,5 s o menos; también la
                  segunda vez (ya visto hasta «Listo») y la tercera (saltado con «Saltar»). Con y sin «reducir movimiento».
  pro-b    6be.2 b  sin grupos, «Activar» abre «Cuánto va a cada grupo»; «Guardar» muestra el paso 1 del PRO en 1,5 s o menos aunque no se
                  haya visto el de Tu plata; el de Tu plata sale después, la próxima vez que se llega a Tu plata.
  pro-c    6be.2 c  con el de Hoy sin ver (S.toured falso y sin S.tips, como queda la app mientras no se termina), «Activar» con grupos
                  no muestra el del PRO; sin grupos, «Guardar» no lo muestra y queda pendiente (`S.proTour`, que 6be.2 nombra). Para
                  que falle con la v7.104 lleva un contraste: lo mismo con el de Hoy visto sí lo muestra.
  pro-c-pendiente  (falló con c56b46c8; pasa desde 49e96ec4 y corre con los demás): con grupos guardados y el de Hoy sin
                  ver, «Activar» no lo deja pendiente (S.proTour sin poner), y 6be.2 dice «queda pendiente como hoy (`S.proTour`)».
  pro-d    6be.2 d  apagar el PRO no muestra nada (4,5 s), después de haberlo prendido y visto el paso 1 (esa parte es la que falla con la
                  v7.104: «apagar no muestra nada» solo también pasa con la v7.104, que nunca lo muestra al prender).
           Los cuatro a 390, de día y de noche, en español.
  lapiz    6be.3  «Cuánto va a cada grupo», a 320, 390 y 440, de día y de noche, ES y EN: sin puntitos ni fondo en el campo del nombre; el
                  lápiz (la tinta que queda a la derecha del nombre con el texto escondido) de 16 ± 1 px, a 6 ± 1 px del final del nombre
                  (caja), su centro 2 ± 1 px arriba del de las letras (por tinta; en los nombres sin letras que bajan de la línea: Casa,
                  Comida, Gustitos / sus nombres en inglés si no bajan), dentro de su fila; tocarlo pone el foco en el nombre y el lápiz no
                  se ve; con 30 letras a 320, «…» (control: ya pasaba con la v7.99) y el lápiz adentro de la fila, después del campo.
                  «A 6 px del nombre» se mide del borde derecho del campo (que es del ancho del texto, 6aw.2 d) a la caja del lápiz, como
                  lo puso Diseño en su maqueta (f8f30443, op.py); del final de las letras al lápiz hay ~8,5 px (el campo deja ~2,5 px).
  iconos   6ac    investigación (pedida por la directora, 6 nov): ¿cambiar el emoji o el color de un grupo cambia el de otro? Ver el
                  docstring de iconos(). Sus ok_* son lo que 6ac dice («los otros cuatro siguen con «?»», «se guarda igual que el color»).
                  Con la v7.105 no se encontró que un grupo cambie el de otro (ningún ok_ falla); pasa también con la v7.104.

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python v7105test.py [carpeta-de-la-app | index.html]      (o APP=carpeta; sin nada: ../app)
  SOLO=teclado python v7105test.py                          (uno; SOLO=pro-a,pro-b varios)
  FONTCONFIG_FILE=$PWD/letra-angosta.conf python v7105test.py   (la letra angosta)
Sale con error (assert) si algún caso falla. No comprobado en iPhone (iOS 26 y su barra transparente) ni en WebKit.
"""
import asyncio, math, io, json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, 'v799'))
sys.path.insert(0, os.path.join(AQUI, 'v7100'))
sys.path.insert(0, os.path.join(AQUI, 'v789'))
from _v799 import (HOJAS, PANTALLAS, TECLADO, nueva, leer as leer_hoja, abrir_hoja, cerrar, esperar, ok, correr, cerca)  # noqa: E402
import _v7100  # noqa: E402
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from k344_borde import borde, BORDE_MAX  # noqa: E402
from _v7100 import TX, est_base, grp_de, MAQUETA_A, norm  # noqa: E402
from PIL import Image  # noqa: E402

TAMANOS = [(320, 568), (390, 844), (440, 956)]
TEMAS = ['light', 'dark']
SIN_TOAST = '#toast{visibility:hidden!important}'   # el aviso «Logro nuevo» sale abajo y taparía la franja: solo para la foto


# ================================================================ 6be.1 · el teclado
TECLADO_HOJAS = {
    'bgsplit': (PANTALLAS['bgsplit'][0], PANTALLAS['bgsplit'][1], True),
    'ya_pague': (HOJAS['ya_pague'][0], HOJAS['ya_pague'][1], False),
    'pago_extra': (HOJAS['pago_extra'][0], HOJAS['pago_extra'][1], False),
}

PUNTOS = r"""([y0,y1])=>{const st=document.createElement('style');st.textContent='*,*::before,*::after{pointer-events:auto!important}';document.head.appendChild(st);
  const tmp=document.createElement('div');tmp.style.cssText='position:absolute;left:-9px;top:0;width:1px;height:1px;background:var(--card)';document.body.appendChild(tmp);
  const card=getComputedStyle(tmp).backgroundColor;tmp.remove();const sh=document.getElementById('sheet');const hoja=sh?getComputedStyle(sh).backgroundColor:null;
  /* K344 (spec 6v8.131): en la v8 la hoja es de vidrio oscuro; su fondo opaco es --vd-sheet-solid (el de la barra y de «menos transparencia»). El relleno vale si es el fondo de la hoja o ese mismo fondo opaco; --card ya no */
  let solida=null;if(sh){const q=document.createElement('div');q.style.cssText='position:absolute;left:-9px;top:0;width:1px;height:1px;background:var(--vd-sheet-solid,'+hoja+')';sh.appendChild(q);solida=getComputedStyle(q).backgroundColor;q.remove();}
  const deHoja=c=>c===hoja||c===solida;
  const W=innerWidth;const xs=[2,Math.round(W/2),W-2];const ys=[0.08,0.3,0.5,0.7,0.95].map(f=>y0+(y1-y0)*f);
  const pagina=e=>!!(e.closest&&e.closest('#view,header,.tabs,#shade,.shade,main'));
  const desc=e=>e.tagName+(e.id?'#'+e.id:'')+(e.className&&typeof e.className==='string'?'.'+e.className.split(' ')[0]:'');
  const efectivo=e=>{for(let x=e;x;x=x.parentElement){const c=getComputedStyle(x).backgroundColor;if(c&&c!=='rgba(0, 0, 0, 0)'&&c!=='transparent')return c}return null};
  const capa=(e,x,y)=>{for(const p of ['::before','::after']){const q=getComputedStyle(e,p);if(q.content==='none'||q.content==='normal'||q.display==='none'||q.position!=='fixed')continue;
      const w=q.width==='auto'?innerWidth:parseFloat(q.width),h=parseFloat(q.height);if(!(h>0))continue;const l=q.left==='auto'?0:parseFloat(q.left);
      const t=q.top!=='auto'?parseFloat(q.top):innerHeight-(parseFloat(q.bottom)||0)-h;if(x>=l&&x<=l+w&&y>=t&&y<=t+h)return {p,bg:q.backgroundColor}}return null};
  const out=[];
  for(const y of ys)for(const x of xs){const e=document.elementFromPoint(x,y);let k;
    if(!e)k='nada';else if(sh&&sh.contains(e))k='hoja';
    else if(e===document.documentElement||e===document.body){const c=capa(e,x,y);k=c?(deHoja(c.bg)?'relleno':'capa_de_otro_color:'+c.bg):'pagina:'+desc(e)}
    else if(pagina(e))k='pagina:'+desc(e);
    else{const c=efectivo(e);k=deHoja(c)?'relleno':'otro:'+desc(e)+':'+c}
    out.push({x,y:Math.round(y*10)/10,k})}
  st.remove();return {card,hoja,solida,puntos:out}}"""


def rgb(s):
    m = re.findall(r'[\d.]+', str(s or ''))
    if len(m) < 3:
        return None
    if str(s).startswith('color(srgb'):   # K344: el fondo de la hoja de pantalla entera de la v8 (color-mix) sale en 0..1
        return tuple(round(float(x) * 255) for x in m[:3])
    return tuple(int(float(x)) for x in m[:3])


async def foto(pg, y0, y1, W):
    y0 = max(0, y0); h = max(1, y1 - y0)
    png = await pg.screenshot(clip={'x': 0, 'y': y0, 'width': W, 'height': h})
    return Image.open(io.BytesIO(png)).convert('RGB')


def fraccion_color(im, ref, tol=4):
    px = im.load(); W, H = im.size; bien = 0
    for y in range(H):
        for x in range(W):
            p = px[x, y]
            if all(abs(a - b) <= tol for a, b in zip(p, ref)):
                bien += 1
    return round(bien / max(1, W * H), 4)


def iguales(a, b, tol=6):
    if a.size != b.size:
        return 0.0
    pa, pb = a.load(), b.load(); W, H = a.size; n = 0
    for y in range(H):
        for x in range(W):
            if all(abs(u - v) <= tol for u, v in zip(pa[x, y], pb[x, y])):
                n += 1
    return round(n / max(1, W * H), 4)


async def relleno(pg, R, t, W, H, y0):
    """Lo que hay entre y0 (el borde de abajo de la hoja) y H: puntos y foto."""
    p = await pg.evaluate(PUNTOS, [y0 + 1, H - 0.5])
    malos = [x for x in p['puntos'] if not (x['k'] == 'hoja' or x['k'] == 'relleno')]
    # K344 (spec 6v8.131, 6be.1 «el mismo fondo de la hoja»): antes pedía card == hoja, que en la v8 (hojas oscuras, tabla de 6v8 fila 1) no se cumple
    ok(R, f'{t}_relleno_puntos', not malos, {'malos': malos[:6], 'card': p['card'], 'hoja': p['hoja'], 'solida': p['solida']})
    # K344 punto 2 (directora 2 dic 13:03Z, Revisión 3: con la fila del botón en rojo la foto de antes seguía pasando): el relleno se compara
    # con lo que se ve justo encima del borde de abajo de la hoja (la fila del botón cuando existe), en el peor punto a lo ancho
    peor, donde = await borde(pg, y0, W)
    await pg.evaluate("()=>{document.documentElement.dataset.k344='no'}"); await esperar(pg, 150)
    antes, _ = await borde(pg, y0, W)
    await pg.evaluate("()=>{delete document.documentElement.dataset.k344}"); await esperar(pg, 150)
    ok(R, f'{t}_relleno_borde', peor <= BORDE_MAX and peor <= antes + 0.05, {'peor_de2000': peor, 'donde': donde, 'antes_de_k344': antes, 'tope': BORDE_MAX})
    # la franja entera, de arriba abajo igual: cada columna del relleno es del color de su primer renglón (el degradé de la hoja sigue derecho)
    im = await foto(pg, y0 + 1, H, W); q = im.load(); Wf, Hf = im.size; bien = 0
    for y in range(Hf):
        for x in range(Wf):
            if all(abs(u - v) <= 4 for u, v in zip(q[x, y], q[x, 0])):
                bien += 1
    fr = round(bien / max(1, Wf * Hf), 4)
    ok(R, f'{t}_relleno_foto', fr >= 0.995, {'fraccion_igual_a_su_primer_renglon': fr, 'franja': [y0 + 1, H], 'hoja': p['hoja'], 'solida': p['solida']})


async def teclado_una(pg, R, k, W, H, kb, nom, js, sel, pantalla):
    t = f'{k}_{nom}'
    # la página de atrás, antes de abrir la hoja (para «nada del relleno queda»)
    await cerrar(pg)
    await pg.evaluate(js.replace('shBgSplit()', '0').replace("shPay('d1')", '0').replace('shExtra()', '0')); await esperar(pg, 500)
    base = await foto(pg, H - kb, H, W)
    h0 = await abrir_hoja(pg, js)
    ok(R, f'control_{t}_abre', h0['abierta'] and h0['full'] == pantalla and cerca(h0['bottom'], H, 1), h0)
    await pg.locator(sel).first.click(); await esperar(pg, 250)
    await pg.evaluate("(px)=>__teclado(px)", kb); await esperar(pg, 600)
    h1 = await leer_hoja(pg)
    vis = H - kb
    ok(R, f'control_{t}_hoja_encima_del_teclado', h1['abierta'] and cerca(h1['bottom'], vis, 1), {'esperado': vis, 'hoja': h1})
    await relleno(pg, R, t, W, H, max(vis, h1['bottom']))
    # al quitar el teclado: la hoja vuelve abajo y lo de abajo es la hoja
    await pg.evaluate("()=>__teclado(0)"); await esperar(pg, 600)
    h2 = await leer_hoja(pg)
    p2 = await pg.evaluate(PUNTOS, [H - kb, H - 0.5])
    ok(R, f'control_{t}_sin_teclado_vuelve', h2['abierta'] and cerca(h2['bottom'], H, 1) and all(x['k'] == 'hoja' for x in p2['puntos']),
       {'hoja': h2, 'puntos': [x for x in p2['puntos'] if x['k'] != 'hoja'][:4]})
    # cerrar la hoja (el teclado ya se fue): la franja de abajo es la de antes
    await cerrar(pg); await esperar(pg, 300)
    fr = iguales(base, await foto(pg, H - kb, H, W))
    ok(R, f'control_{t}_cerrada_sin_relleno', fr >= 0.99, {'iguales_a_la_pagina': fr})
    # otra vez, pero la hoja se cierra con el teclado todavía arriba y después se va el teclado
    await abrir_hoja(pg, js)
    await pg.locator(sel).first.click(); await esperar(pg, 250)
    await pg.evaluate("(px)=>__teclado(px)", kb); await esperar(pg, 500)
    await cerrar(pg)
    R[f'info_{t}_cerrada_con_teclado_arriba_iguales'] = iguales(base, await foto(pg, H - kb, H, W))   # detrás del teclado: no se ve
    await pg.evaluate("()=>__teclado(0)"); await esperar(pg, 500)
    fr2 = iguales(base, await foto(pg, H - kb, H, W))
    ok(R, f'control_{t}_cerrada_con_teclado_y_despues_sin', fr2 >= 0.99, {'iguales_a_la_pagina': fr2})
    # lo visible corrido (offsetTop 100) a 390 y 440
    if W in (390, 440):
        await abrir_hoja(pg, js)
        await pg.locator(sel).first.click(); await esperar(pg, 250)
        await pg.evaluate("([px,o])=>__teclado(px,o)", [kb, 100]); await esperar(pg, 600)
        h3 = await leer_hoja(pg)
        abajo = 100 + vis
        ok(R, f'control_{t}_corrido_hoja_encima', cerca(h3['bottom'], abajo, 1), {'esperado': abajo, 'hoja': h3})
        await relleno(pg, R, t + '_corrido', W, H, max(abajo, h3['bottom']))
        await pg.evaluate("()=>__teclado(0)"); await esperar(pg, 500)
        await cerrar(pg)
    await pg.evaluate("()=>document.activeElement&&document.activeElement.blur()")


async def teclado(b):
    R = {'errores': []}
    for W, H in TAMANOS:
        for tema in TEMAS:
            k = f'{W}_{tema}'
            ctx, pg, errs = await nueva(b, W, H, tema, 'es', teclado=True)
            try:
                await pg.add_style_tag(content=SIN_TOAST)
                ok(R, f'control_{k}_visualviewport_falso', await pg.evaluate("()=>!!window.__vv_falso&&__vv_falso()"))
                for nom, (js, sel, pantalla) in TECLADO_HOJAS.items():
                    await teclado_una(pg, R, k, W, H, TECLADO[W], nom, js, sel, pantalla)
            finally:
                R['errores'] += errs[:3]
                await ctx.close()
    return R


# ================================================================ 6be.2 · el recorrido del PRO al prenderlo
VIGIA = r"""(()=>{window.__v105={t0:null,que:null,visto:null};
  const vis=()=>{const c=document.getElementById('tour'),L=document.getElementById('tourLayer');if(!c||c.hidden||getComputedStyle(c).display==='none'||(L&&L.hidden))return null;
    const r=c.getBoundingClientRect();if(r.width<1||r.height<1)return null;const tx=s=>{const e=document.getElementById(s);return e?e.textContent.replace(/\s+/g,' ').trim():''};
    return {t:tx('tourT'),n:tx('tourN')}};
  document.addEventListener('click',e=>{const b=e.target&&e.target.closest&&e.target.closest('[data-action=pf-toggle],[data-action=bg-save]');if(!b)return;
    window.__v105={t0:performance.now(),que:b.getAttribute('data-action'),visto:null,primero:null}},true);
  setInterval(()=>{const V=window.__v105;if(V.t0==null)return;const x=vis();if(x&&!V.primero)V.primero={ms:Math.round(performance.now()-V.t0),...x};
    if(x&&!V.visto&&x.t===window.__v105want)V.visto={ms:Math.round(performance.now()-V.t0),...x}},20);
})();"""
TOPE_MS = 1500
CLAVES_PRO = [('pro_t1_t', 'pro_t1_b'), ('pro_t2_t', 'pro_t2_b'), ('pro_t3_t', 'pro_t3_b')]
# v8, spec 6v8.29 (c) (Wil 16 nov 23:08:06Z): el recorrido del PRO es UN paso: «Tus grupos» con rec_pro_b, en la fila «Lo básico» de «Tu mes»
# (ya no los grupos de #bgCard, que en la v8 están en esa hoja). Lo demás de 6be (cuándo sale, en 1,5 s, sin hoja, Tu plata después) sigue igual.
# Con la app de antes de la fila 39 (8b298021, o V7100_INIT con __v8Rec39 en false) pro-a, pro-b, pro-c y pro-d fallan.
CLAVES_PRO_V8 = [('pro_t1_t', 'rec_pro_b')]
TITULOS_PRO = lambda lang: {norm(TX[lang][a]) for a, _ in CLAVES_PRO + [('pro_t4_t', 'pro_t4_b')]}


async def abrir_pro(b, est_, tema, mov='no-preference', W=390, H=844, lang='es'):
    ctx, pg, errs = await _v7100.abrir(b, W, H, est_, tema, lang, mov=mov, init=[VIGIA])
    await pg.evaluate("(t)=>{window.__v105want=t}", norm(TX[lang]['pro_t1_t']))
    return ctx, pg, errs


async def estado_tour(pg):
    return await pg.evaluate("()=>({tab,hoja:document.getElementById('sheet').classList.contains('open'),on:!!(S.pro&&S.pro.on),"
                             "grupos:!!(S.pro&&Array.isArray(S.pro.grp)&&S.pro.grp.some(g=>g.a>0)),proTour:S.proTour===undefined?'__no__':S.proTour,"
                             "toured:!!S.toured,tips:S.tips||null})")


async def tocar_activar(pg, desde_js=None):
    """La hoja del PRO (la fila de Tu plata, o desde_js) y su botón «Activar»/«Apagar» ([data-action=pf-toggle])."""
    if desde_js:
        await pg.evaluate(desde_js); await esperar(pg, 650)
    else:
        if await pg.evaluate("()=>tab") != 'savings':
            await _v7100.ir(pg, 'savings')
        await pg.click('#view [data-action=pf-pro]'); await esperar(pg, 650)
    await pg.click('#sheetBody [data-action=pf-toggle]')


async def paso1(pg, lang, tope=TOPE_MS, extra=1500):
    """Espera hasta tope+extra ms y devuelve lo que vio el vigía (ms desde el toque hasta el paso 1 del PRO) y el paso leído."""
    t0 = asyncio.get_event_loop().time()
    while asyncio.get_event_loop().time() - t0 < (tope + extra) / 1000:
        v = await pg.evaluate("()=>window.__v105")
        if v and v.get('visto'):
            break
        await esperar(pg, 100)
    v = await pg.evaluate("()=>window.__v105")
    p = await _v7100.quieto(pg) if v.get('visto') else await _v7100.leer(pg)
    return v, p


def paso1_ok(v, p, lang, n=len(CLAVES_PRO_V8)):
    return (bool(v) and bool(v.get('visto')) and v['visto']['ms'] <= TOPE_MS and bool(p) and norm(p['t']) == norm(TX[lang][CLAVES_PRO_V8[0][0]])
            and norm(p['b']) == norm(TX[lang][CLAVES_PRO_V8[0][1]]) and p['n'] == _v7100.cuenta(lang, 1, n))


async def pro_a(b):
    R = {'errores': []}
    for tema in TEMAS:
        for mov in ('no-preference', 'reduce'):
            k = f'390_{tema}_{"mov" if mov == "no-preference" else "quieto"}'
            ctx, pg, errs = await abrir_pro(b, est_base(grp=grp_de(MAQUETA_A), on=False), tema, mov)
            try:
                await _v7100.ir(pg, 'savings')
                e0 = await estado_tour(pg)
                sin = await _v7100.no_sale(pg, 1200)
                ok(R, f'control_{k}_antes', not e0['on'] and e0['grupos'] and sin, {**e0, 'sin_recorrido': sin})
                for vez, como in ((1, 'listo'), (2, 'saltar'), (3, None)):
                    await tocar_activar(pg)
                    v, p = await paso1(pg, 'es')
                    e1 = await estado_tour(pg)
                    R[f'info_{k}_vez{vez}_ms'] = v.get('visto') and v['visto']['ms']
                    ok(R, f'{k}_vez{vez}_paso1_en_1_5s', paso1_ok(v, p, 'es') and e1['tab'] == 'savings' and not e1['hoja'] and e1['on'],
                       {'vigia': v, 'paso': p and _v7100.resumen([p]), 'estado': e1})
                    if p:
                        # 6v8.29 (c): la fila «Lo básico» (antes #bgCard); regla 3 del ajuste: una fila del medio se ilumina por su tinta (el nombre, la cifra,
                        # la barrita y el %), y el marco no pasa de la caja de la fila en más de 24 px
                        bien, modo = _v7100.ilumina(p, p['obj']['essTinta'], p['obj']['ess'])
                        ok(R, f'{k}_vez{vez}_ilumina_lo_basico', bien, {'modo': modo, 'marco': p['hole'], 'tinta': p['obj']['essTinta'], 'fila': p['obj']['ess']})
                    if como == 'listo' and p:
                        pasos = await _v7100.recorrer(pg, p)
                        ok(R, f'{k}_vez{vez}_un_paso', [(norm(x['t']), norm(x['b'])) for x in pasos] == [(norm(TX['es'][a]), norm(TX['es'][c])) for a, c in CLAVES_PRO_V8],
                           [x['t'] for x in pasos])
                    elif como == 'saltar' and p:
                        await pg.click('#tourSkip'); await esperar(pg, 600)
                    if como:
                        # apagar (para la vez siguiente); 6be.2 d se mide en pro-d
                        await tocar_activar(pg); await esperar(pg, 900)
                        await pg.evaluate("()=>{try{closeSheet(true)}catch(_){}}"); await esperar(pg, 400)
                        e2 = await estado_tour(pg)
                        ok(R, f'control_{k}_vez{vez}_apagado', not e2['on'], e2)
            finally:
                R['errores'] += errs[:3]
                await ctx.close()
    return R


async def pro_b(b):
    R = {'errores': []}
    for tema in TEMAS:
        for mov in ('no-preference', 'reduce'):
            k = f'390_{tema}_{"mov" if mov == "no-preference" else "quieto"}'
            # el de Hoy visto; el de Tu plata no (sin 'money' ni 'savings'); sin grupos; PRO apagado. La hoja del PRO se abre desde Hoy
            # (desde «Lo básico», shEss, que tiene la fila del PRO), para no pasar por Tu plata antes.
            e = est_base(on=False)
            e['tips'] = {'today': True, 'debts': True, 'progress': True}
            ctx, pg, errs = await abrir_pro(b, e, tema, mov)
            try:
                e0 = await estado_tour(pg)
                ok(R, f'control_{k}_antes', e0['tab'] == 'today' and not e0['on'] and not e0['grupos'] and e0['toured'], e0)
                await pg.evaluate("()=>shEss()"); await esperar(pg, 650)
                await pg.click('#sheetBody [data-action=pf-pro]'); await esperar(pg, 650)
                await pg.click('#sheetBody [data-action=pf-toggle]'); await esperar(pg, 900)
                h = await _v7100.leer(pg)
                abre = await pg.evaluate("()=>({tab,hoja:document.getElementById('sheet').classList.contains('open'),split:!!document.getElementById('bgA_casa')})")
                ok(R, f'control_{k}_abre_cuanto_va', abre['split'] and abre['hoja'] and abre['tab'] == 'savings' and h is None, {**abre, 'recorrido': h})
                for g, v in MAQUETA_A.items():
                    await pg.fill('#bgA_' + g, str(v))
                await pg.click('#sheet [data-action=bg-save]')
                v, p = await paso1(pg, 'es')
                e1 = await estado_tour(pg)
                R[f'info_{k}_guardar_ms'] = v.get('visto') and v['visto']['ms']
                ok(R, f'{k}_guardar_paso1_en_1_5s', paso1_ok(v, p, 'es') and e1['tab'] == 'savings' and e1['grupos'],
                   {'vigia': v, 'paso': p and _v7100.resumen([p]), 'estado': e1})
                pasos = await _v7100.recorrer(pg, p) if p else []
                ok(R, f'{k}_un_paso', [(norm(x['t']), norm(x['b'])) for x in pasos] == [(norm(TX['es'][a]), norm(TX['es'][c])) for a, c in CLAVES_PRO_V8], [x['t'] for x in pasos])   # 6v8.29 (c)
                # el de Tu plata sale después, la próxima vez que se llega a Tu plata
                await _v7100.ir(pg, 'today'); await esperar(pg, 400)
                await _v7100.ir(pg, 'savings')
                q = await _v7100.sale(pg, 4000)
                ok(R, f'{k}_despues_el_de_tu_plata', bool(q) and norm(q['t']) not in TITULOS_PRO('es'), q and {'t': q['t'], 'n': q['n']})
            finally:
                R['errores'] += errs[:3]
                await ctx.close()
    return R


def sin_hoy(grupos=True):
    """El recorrido de Hoy sin ver: S.toured falso (spec 133: «Se guarda que ya se vio (`S.toured`)») y sin S.tips (así queda la app
    mientras el de Hoy no se termina: se comprobó con «Ver el recorrido otra vez» a medias, que deja S.toured falso y S.tips sin poner, y al
    terminar S.toured verdadero y S.tips {}). PRO apagado; con o sin grupos guardados."""
    e = est_base(grp=grp_de(MAQUETA_A) if grupos else None, on=False)
    e['toured'] = False
    e.pop('tips', None)
    return e


async def nada_del_pro(pg, seg=4.5):
    """Mira seg segundos: los títulos de recorrido que salen (ninguno del PRO tiene que salir)."""
    vio = []
    t0 = asyncio.get_event_loop().time()
    while asyncio.get_event_loop().time() - t0 < seg:
        x = await _v7100.leer(pg)
        if x:
            vio.append(x['t'])
        await esperar(pg, 200)
    return sorted(set(vio))


async def pro_c(b):
    R = {'errores': []}
    for tema in TEMAS:
        k = f'390_{tema}'
        # contraste: lo mismo con el de Hoy visto sí lo muestra (así «no sale» de abajo es por el de Hoy, no porque falte lo de 6be.2)
        ctx, pg, errs = await abrir_pro(b, est_base(grp=grp_de(MAQUETA_A), on=False), tema)
        try:
            await _v7100.ir(pg, 'savings')
            await tocar_activar(pg)
            v, p = await paso1(pg, 'es')
            ok(R, f'{k}_contraste_con_hoy_visto_sale', paso1_ok(v, p, 'es'), {'vigia': v, 'paso': p and _v7100.resumen([p])})
        finally:
            R['errores'] += errs[:3]
            await ctx.close()
        # con grupos
        ctx, pg, errs = await abrir_pro(b, sin_hoy(True), tema)
        try:
            await _v7100.ir(pg, 'savings')
            sin0 = await _v7100.no_sale(pg, 1500)
            e0 = await estado_tour(pg)
            ok(R, f'control_{k}_antes', not e0['on'] and e0['grupos'] and not e0['toured'] and sin0, {**e0, 'sin_recorrido': sin0})
            await tocar_activar(pg)
            vio = await nada_del_pro(pg)
            e1 = await estado_tour(pg)
            ok(R, f'control_{k}_prendido', e1['on'], e1)
            ok(R, f'{k}_con_grupos_no_sale', not any(norm(x) in TITULOS_PRO('es') for x in vio), vio)
            R[f'info_{k}_con_grupos_proTour'] = e1['proTour']
        finally:
            R['errores'] += errs[:3]
            await ctx.close()
        # sin grupos: «Activar» abre «Cuánto va a cada grupo»; «Guardar» no lo muestra y queda pendiente (S.proTour, como hoy)
        ctx, pg, errs = await abrir_pro(b, sin_hoy(False), tema)
        try:
            await _v7100.ir(pg, 'savings')
            await tocar_activar(pg); await esperar(pg, 900)
            ok(R, f'control_{k}_sin_grupos_abre_cuanto_va', await pg.evaluate("()=>!!document.getElementById('bgA_casa')"))
            for g, v in MAQUETA_A.items():
                await pg.fill('#bgA_' + g, str(v))
            await pg.click('#sheet [data-action=bg-save]')
            vio = await nada_del_pro(pg)
            e1 = await estado_tour(pg)
            ok(R, f'{k}_sin_grupos_no_sale', e1['grupos'] and not any(norm(x) in TITULOS_PRO('es') for x in vio), {'vio': vio, 'estado': e1})
            ok(R, f'{k}_sin_grupos_queda_pendiente', e1['proTour'] not in (None, False, 0, '', '__no__'), e1)
        finally:
            R['errores'] += errs[:3]
            await ctx.close()
    return R


async def pro_c_pendiente(b):
    """6be.2: «Si el recorrido de Hoy no se ha terminado …, no sale: queda pendiente como hoy (`S.proTour`)». Con grupos guardados,
    «Activar» con el de Hoy sin ver tiene que dejarlo pendiente. HALLAZGO: en la v7.105 (c56b46c8) no queda pendiente (S.proTour sin
    poner): al terminar el de Hoy el del PRO no sale solo. Falló con c56b46c8; corre con los demás desde 919dc013."""
    R = {'errores': []}
    for tema in TEMAS:
        k = f'390_{tema}'
        ctx, pg, errs = await abrir_pro(b, sin_hoy(True), tema)
        try:
            await _v7100.ir(pg, 'savings')
            await tocar_activar(pg)
            vio = await nada_del_pro(pg, 2.5)
            e1 = await estado_tour(pg)
            ok(R, f'control_{k}_no_sale', e1['on'] and not any(norm(x) in TITULOS_PRO('es') for x in vio), {'vio': vio, 'estado': e1})
            ok(R, f'{k}_queda_pendiente', e1['proTour'] not in (None, False, 0, '', '__no__'), e1)
        finally:
            R['errores'] += errs[:3]
            await ctx.close()
    return R


async def pro_d(b):
    R = {'errores': []}
    for tema in TEMAS:
        k = f'390_{tema}'
        ctx, pg, errs = await abrir_pro(b, est_base(grp=grp_de(MAQUETA_A), on=False), tema)
        try:
            await _v7100.ir(pg, 'savings')
            await tocar_activar(pg)
            v, p = await paso1(pg, 'es')
            ok(R, f'{k}_prender_muestra_el_paso1', paso1_ok(v, p, 'es'), {'vigia': v, 'paso': p and _v7100.resumen([p])})
            if p:
                await _v7100.recorrer(pg, p)
            await pg.evaluate("()=>{window.__v105={t0:null}}")
            await tocar_activar(pg)
            await esperar(pg, 300)
            await pg.evaluate("()=>{try{closeSheet(true)}catch(_){}}")
            nada = await _v7100.no_sale(pg, 4500)
            e1 = await estado_tour(pg)
            ok(R, f'control_{k}_apagado', not e1['on'], e1)
            ok(R, f'control_{k}_apagar_no_muestra_nada', nada, e1)
            # apagar sin haberlo visto nunca (PRO prendido con grupos al abrir): tampoco
        finally:
            R['errores'] += errs[:3]
            await ctx.close()
        ctx, pg, errs = await abrir_pro(b, est_base(grp=grp_de(MAQUETA_A), on=True), tema)
        try:
            await _v7100.ir(pg, 'savings')
            await _v7100.no_sale(pg, 800)
            await tocar_activar(pg)
            await esperar(pg, 300)
            await pg.evaluate("()=>{try{closeSheet(true)}catch(_){}}")
            nada = await _v7100.no_sale(pg, 4500)
            e1 = await estado_tour(pg)
            ok(R, f'control_{k}_apagar_de_entrada_no_muestra_nada', nada and not e1['on'], e1)
        finally:
            R['errores'] += errs[:3]
            await ctx.close()
    return R


# ================================================================ 6be.3 · el lápiz junto al nombre del grupo
GRUPOS = ['casa', 'comida', 'pasajes', 'familia', 'gustos']
BAJAN = re.compile('[gjpqyQ,;]')   # letras que bajan de la línea: con ellas el «centro de las letras» por tinta se corre
NOMBRE30 = 'Supermercado y feria del barri'
ABRIR_SPLIT = "()=>{tab='savings';render(true);shBgSplit()}"

CAMPO_NOMBRE = r"""(id)=>{const e=document.getElementById(id);if(!e)return null;const q=getComputedStyle(e),r=e.getBoundingClientRect();
  const alfa=c=>{const m=String(c).match(/rgba?\(([^)]+)\)/);if(!m)return c==='transparent'?0:1;const p=m[1].split(/[ ,\/]+/).filter(Boolean);return p.length>3?+p[3]:1};
  const txt=e.value||e.placeholder||'';const cv=document.createElement('canvas').getContext('2d');cv.font=q.font||(q.fontWeight+' '+q.fontSize+' '+q.fontFamily);
  const tw=cv.measureText(txt).width;const x0=r.left+(parseFloat(q.borderLeftWidth)||0)+(parseFloat(q.paddingLeft)||0);
  const a=document.getElementById(id.replace('bgN_','bgA_'));let fila=null;if(a){let x=e.parentElement;while(x&&!x.contains(a))x=x.parentElement;if(x){const f=x.getBoundingClientRect();fila={l:f.left,r:f.right,t:f.top,b:f.bottom}}}
  const ar=a?a.getBoundingClientRect():null;const sb=document.getElementById('sheetBody').getBoundingClientRect();
  return {valor:e.value,texto:txt,l:r.left,t:r.top,r:r.right,b:r.bottom,w:r.width,h:r.height,x0,fin:Math.min(r.right,x0+tw),tw,foco:document.activeElement===e,
    fondo:q.backgroundColor,fondo_alfa:alfa(q.backgroundColor),fondo_img:q.backgroundImage,abajo:q.borderBottomStyle+' '+q.borderBottomWidth+' '+alfa(q.borderBottomColor),
    deco:q.textDecorationLine,to:q.textOverflow,sw:e.scrollWidth,cw:e.clientWidth,fila,monto:ar?{l:ar.left,t:ar.top,r:ar.right,b:ar.bottom}:null,hoja:{l:sb.left,r:sb.right},W:innerWidth}}"""
SIN_TEXTO = r"""(id)=>{let s=document.getElementById('__v105t');if(!id){if(s)s.remove();return}
  if(!s){s=document.createElement('style');s.id='__v105t';document.head.appendChild(s)}
  s.textContent='#'+id+',#'+id+'::placeholder{color:transparent!important;-webkit-text-fill-color:transparent!important;caret-color:transparent!important;text-shadow:none!important}'}"""


def tinta(im, fondo, x0=0, x1=None, umbral=40):
    """Caja (en px de la foto) de lo que se distingue del fondo, o None."""
    px = im.load(); W, H = im.size; x1 = W if x1 is None else min(W, x1)
    xs, ys = [], []
    for y in range(H):
        for x in range(max(0, x0), x1):
            if max(abs(a - b) for a, b in zip(px[x, y], fondo)) > umbral:
                xs.append(x); ys.append(y)
    if not xs:
        return None
    return (min(xs), min(ys), max(xs) + 1, max(ys) + 1)


def diferencia(a, b, umbral=40):
    pa, pb = a.load(), b.load(); W, H = a.size; xs, ys = [], []
    for y in range(H):
        for x in range(W):
            if max(abs(u - v) for u, v in zip(pa[x, y], pb[x, y])) > umbral:
                xs.append(x); ys.append(y)
    return (min(xs), min(ys), max(xs) + 1, max(ys) + 1) if xs else None


def fondo_de(im):
    from collections import Counter
    px = im.load(); W, H = im.size
    return Counter(px[x, y] for x in range(W) for y in range(H)).most_common(1)[0][0]


async def medir_nombre(pg, g):
    """Fotos de la línea del nombre: con el texto y sin él. Devuelve las medidas en px de CSS (coordenadas de la página)."""
    await pg.evaluate("()=>document.activeElement&&document.activeElement.blur()")
    await pg.evaluate("(id)=>document.getElementById(id).scrollIntoView({block:'center'})", 'bgN_' + g); await esperar(pg, 200)
    c = await pg.evaluate(CAMPO_NOMBRE, 'bgN_' + g)
    if not c:
        return None
    x_der = c['fila']['r'] if c['fila'] else c['W']
    # una franja de 26 px centrada en el campo (el campo mide 44 px de alto y su caja de arriba toca la frase de arriba de la lista)
    cy = c['t'] + c['h'] / 2
    clip = {'x': max(0, c['l'] - 4), 'y': cy - 13, 'width': min(c['W'], x_der + 2) - max(0, c['l'] - 4), 'height': 26}
    s = 2   # device_scale_factor
    con = Image.open(io.BytesIO(await pg.screenshot(clip=clip))).convert('RGB')
    await pg.evaluate(SIN_TEXTO, 'bgN_' + g); await esperar(pg, 80)
    sin = Image.open(io.BytesIO(await pg.screenshot(clip=clip))).convert('RGB')
    await pg.evaluate(SIN_TEXTO, None)
    f = fondo_de(sin)
    letras = diferencia(con, sin)
    # el lápiz: la tinta que queda sin el texto, desde el final del texto (la caja del campo, si es más chica) hacia la derecha
    desde = int((min(c['fin'], c['r']) - clip['x']) * s)
    # solo la franja de ±10 px del centro y hasta 34 px a la derecha del campo: arriba de Casa está la frase «Al mes. Tocá…», cuyas letras
    # que bajan entran en la foto (un lápiz más lejos de 34 px igual falla «a 6 px»)
    banda = sin.crop((0, 3 * s, sin.size[0], sin.size[1] - 3 * s))
    lapiz = tinta(banda, f, desde, int((c['r'] + 34 - clip['x']) * s))
    if lapiz:
        lapiz = (lapiz[0], lapiz[1] + 3 * s, lapiz[2], lapiz[3] + 3 * s)
    # puntitos o raya debajo del texto: la tinta que queda sin el texto entre el comienzo y el final del texto
    raya = tinta(sin, f, int((c['x0'] - clip['x']) * s), desde)
    a_css = lambda bx: None if bx is None else {'l': clip['x'] + bx[0] / s, 't': clip['y'] + bx[1] / s, 'r': clip['x'] + bx[2] / s, 'b': clip['y'] + bx[3] / s}
    L, P, Ry = a_css(letras), a_css(lapiz), a_css(raya)
    # la caja del lápiz: el elemento más chico (de ~16 px) que tiene en el centro la tinta del lápiz
    caja = None
    if P:
        caja = await pg.evaluate("""([x,y])=>{let best=null;for(const e of document.elementsFromPoint(x,y)){if(e.id&&e.id.startsWith('bgN_'))continue;
            const r=e.getBoundingClientRect();if(r.width<8||r.width>40||r.height<8||r.height>40)continue;if(!best||r.width*r.height<best.w*best.h)best={l:r.left,t:r.top,r:r.right,b:r.bottom,w:r.width,h:r.height,tag:e.tagName}}
            return best}""", [(P['l'] + P['r']) / 2, (P['t'] + P['b']) / 2])
    return {'campo': c, 'letras': L, 'lapiz': P, 'raya': Ry, 'caja': caja, 'clip': clip}


def r1(x):
    return None if x is None else round(x, 1)


async def lapiz_grupo(pg, R, t, g, lang, exigir_alto=True):
    m = await medir_nombre(pg, g)
    if not m:
        ok(R, f'{t}_existe', False, 'no hay #bgN_' + g); return None
    c, L, P, caja = m['campo'], m['letras'], m['lapiz'], m['caja']
    ok(R, f'{t}_sin_puntitos', c['fondo_alfa'] == 0 and c['fondo_img'] == 'none' and not c['abajo'].startswith('dotted') and 'underline' not in (c['deco'] or '')
       and m['raya'] is None, {'fondo': c['fondo'], 'img': c['fondo_img'], 'abajo': c['abajo'], 'deco': c['deco'], 'tinta_bajo_el_texto': m['raya']})
    hay = bool(P) and bool(L)
    tam = caja and max(caja['w'], caja['h'])
    # «a 6 px del nombre»: del borde derecho del campo del nombre (que es del ancho del texto, 6aw.2 d) a la caja del lápiz, como lo puso
    # Diseño en su maqueta (op.py de f8f30443: left = offsetLeft + offsetWidth + 6). Del final de las letras se anota aparte (info).
    gap = (caja['l'] - c['r']) if caja else None
    ok(R, f'{t}_lapiz_16', hay and bool(caja) and abs(caja['w'] - 16) <= 1 and abs(caja['h'] - 16) <= 1, {'caja': caja, 'tinta': P})
    ok(R, f'{t}_a_6_del_nombre', hay and gap is not None and abs(gap - 6) <= 1,
       {'caja_menos_campo': r1(gap), 'caja_menos_fin_del_texto': r1(caja['l'] - c['fin']) if caja else None, 'campo_der': r1(c['r']), 'caja': caja, 'tinta_lapiz': P, 'tinta_letras': L,
        'tinta_a_tinta': r1(P['l'] - L['r']) if hay else None})
    if hay:
        cl, cp = (L['t'] + L['b']) / 2, (P['t'] + P['b']) / 2
        R[f'info_{t}_centros'] = {'letras': [r1(L['t']), r1(L['b'])], 'lapiz': [r1(P['t']), r1(P['b'])], 'arriba': r1(cl - cp), 'texto': c['texto']}
        if exigir_alto:
            ok(R, f'{t}_2_arriba', abs((cl - cp) - 2) <= 1, R[f'info_{t}_centros'])
    f = c['fila']
    ok(R, f'{t}_en_su_fila', hay and bool(f) and P['l'] >= f['l'] - 0.5 and P['r'] <= f['r'] + 0.5 and P['t'] >= c['t'] - 0.5 and P['b'] <= c['b'] + 0.5
       and P['r'] <= c['hoja']['r'] + 0.5 and (not c['monto'] or P['b'] <= c['monto']['t'] or P['r'] <= c['monto']['l']),
       {'lapiz': P, 'fila': f, 'linea': [c['t'], c['b']], 'monto': c['monto']})
    return m


async def lapiz(b):
    R = {'errores': []}
    for W, H in TAMANOS:
        for tema in TEMAS:
            for lang in ('es', 'en'):
                k = f'{W}_{tema}_{lang}'
                ctx, pg, errs = await nueva(b, W, H, tema, lang)
                try:
                    await pg.add_style_tag(content=SIN_TOAST)
                    h = await abrir_hoja(pg, ABRIR_SPLIT)
                    ok(R, f'control_{k}_pantalla', h['abierta'] and h['full'], h)
                    medidas = {}
                    for g in GRUPOS:
                        nombre = await pg.evaluate("(id)=>{const e=document.getElementById(id);return e?(e.value||e.placeholder):''}", 'bgN_' + g)
                        medidas[g] = await lapiz_grupo(pg, R, f'{k}_{g}', g, lang, exigir_alto=not BAJAN.search(nombre))
                    # tocar el lápiz: el foco en el nombre y el lápiz no se ve
                    m = await medir_nombre(pg, 'casa')   # otra vez: medir los otros grupos movió la lista
                    if m and m['lapiz']:
                        P = m['lapiz']; cx, cy = (P['l'] + P['r']) / 2, (P['t'] + P['b']) / 2
                        await pg.mouse.click(cx, cy); await esperar(pg, 350)
                        foco = await pg.evaluate("()=>document.activeElement&&document.activeElement.id")
                        ok(R, f'{k}_tocar_el_lapiz_da_el_foco', foco == 'bgN_casa', foco)
                        # ¿se ve el lápiz? en la foto, con el texto escondido, donde estaba su tinta ya no queda ese dibujo
                        clip = {'x': P['l'] - 1, 'y': P['t'] - 1, 'width': P['r'] - P['l'] + 2, 'height': P['b'] - P['t'] + 2}
                        await pg.evaluate(SIN_TEXTO, 'bgN_casa'); await esperar(pg, 80)
                        im = Image.open(io.BytesIO(await pg.screenshot(clip=clip))).convert('RGB')
                        await pg.evaluate(SIN_TEXTO, None)
                        fo = fondo_de(im); px = im.load(); n = sum(1 for y in range(im.size[1]) for x in range(im.size[0]) if max(abs(a - b) for a, b in zip(px[x, y], fo)) > 40)
                        frac = round(n / (im.size[0] * im.size[1]), 3)
                        el = await pg.evaluate("""([x,y])=>{const c=m=>{const r=m.getBoundingClientRect(),q=getComputedStyle(m);return r.width>0&&r.height>0&&q.visibility!=='hidden'&&q.display!=='none'&&+q.opacity>0};
                            const st=document.createElement('style');st.textContent='*{pointer-events:auto!important}';document.head.appendChild(st);
                            const e=document.elementFromPoint(x,y);st.remove();return e?{id:e.id,tag:e.tagName,se_ve:c(e)}:null}""", [cx, cy])
                        ok(R, f'{k}_con_foco_el_lapiz_no_se_ve', frac < 0.03, {'tinta_donde_estaba': frac, 'encima': el})
                    else:
                        ok(R, f'{k}_tocar_el_lapiz_da_el_foco', False, 'no hay lápiz')
                    await pg.evaluate("()=>document.activeElement&&document.activeElement.blur()")
                    # 30 letras a 320: «…» y el lápiz adentro
                    if W == 320:
                        await pg.click('#bgN_casa'); await pg.evaluate("()=>document.getElementById('bgN_casa').select()")
                        await pg.keyboard.type(NOMBRE30); await esperar(pg, 150)
                        await pg.click('#sheet [data-action=bg-save]'); await esperar(pg, 700)
                        n = await pg.evaluate("()=>{const g=(S.pro.grp||[]).find(x=>x.id==='casa');return g?g.n:null}")
                        ok(R, f'control_{k}_30_letras_guardadas', n == NOMBRE30, n)
                        await abrir_hoja(pg, ABRIR_SPLIT)
                        m = await medir_nombre(pg, 'casa')
                        c, P = m['campo'], m['lapiz']
                        ok(R, f'control_{k}_30_letras_puntos_suspensivos', c['valor'] == NOMBRE30 and c['to'] == 'ellipsis' and c['sw'] > c['cw'], c)
                        f = c['fila']
                        ok(R, f'{k}_30_letras_lapiz_adentro', bool(P) and bool(f) and P['l'] >= c['r'] - 0.5 and P['r'] <= f['r'] + 0.5
                           and P['r'] <= c['hoja']['r'] + 0.5 and P['r'] <= W and P['t'] >= c['t'] - 0.5 and P['b'] <= c['b'] + 0.5,
                           {'lapiz': P, 'campo': [c['l'], c['r']], 'fila': f, 'hoja': c['hoja']})
                finally:
                    R['errores'] += errs[:3]
                    await ctx.close()
    return R


# ================================================================ 6ac · investigación: ¿un emoji o un color pasa a otro grupo?
async def iconos(b):
    """Investigación pedida el 6 nov: «¿cambiar el emoji (o el color) de un grupo cambia el de otro?». Desde 6ac: cada grupo guarda su
    emoji en S.pro.grp[i].e y su color en S.pro.grp[i].c; «Listo» lo deja en el borrador de «Cuánto va a cada grupo» y «Guardar» lo guarda.
    Secuencias (a 390, de día; y la última también de noche y a 320):
      s1  abrir el círculo de cada grupo por turno y escoger un emoji distinto tocándolo; Listo; Guardar
      s2  deslizar la fila (dedo, CDP) en Gustitos hasta 🍦; Listo; Guardar
      s3  flechas del teclado en Comida (Tab a la fila, → → →); Listo; Guardar
      s4  «Otro emoji» 🦜 en Pasajes; Listo; Guardar
      s5  grupo A (Casa) escoge 🎓, Listo; abrir grupo B (Familia) y solo «Listo» sin tocar nada; Guardar
      s6  abrir y cerrar rápido (atrás) los 5 círculos, tocando un emoji a medias en cada uno sin «Listo»; Guardar
      s7  cambiar el color de Casa al de Comida; Listo; Guardar
      s8  varios cambios y Guardar, recargar, volver a abrir: lo guardado, lo de los círculos y las cajitas de Tu plata iguales
    Después de cada uno se comparan los emojis y colores guardados de los 5 grupos con lo que se esperaba (solo cambia el grupo tocado).
    Los ok_ son 6ac («los otros cuatro siguen con «?»», «se guarda igual que el color»)."""
    import _e789 as E
    R = {'errores': []}

    async def grupos(pg):
        return await pg.evaluate("()=>(S.pro.grp||[]).map(g=>({id:g.id,e:g.e||'',c:g.c}))")

    def dic(gs):
        return {x['id']: (E.F(x['e']), x['c']) for x in gs}

    async def abrir_split(pg):
        await E.cerrar_hojas(pg)
        await pg.evaluate("()=>{tab='savings';render(true);shBgSplit()}"); await esperar(pg, 700)

    async def circulos(pg):
        return {x['g']: E.F(x['t']) for x in await E.circulos_split(pg)}

    async def escoger_tocando(pg, emoji):
        f = await E.fila(pg)
        if not f.get('ok'):
            return False
        i = E.idx(f, emoji)
        if i is None:
            return False
        await pg.evaluate("(i)=>{const b=document.querySelector('[data-e789=b'+i+']');b&&b.scrollIntoView({inline:'center',block:'nearest'})}", i)
        await esperar(pg, 400)
        return await E.tocar_boton(pg, emoji)

    for W, H, tema in [(390, 844, 'light'), (390, 844, 'dark'), (320, 568, 'light')]:
        k = f'{W}_{tema}'
        ctx, pg, errs = await E.abrir(b, W, H, E.est(E.grp_con()), tema, 'es', movimiento='no-preference')
        try:
            await pg.add_style_tag(content=SIN_TOAST)
            esperado = dic(await grupos(pg))
            ok(R, f'control_{k}_sin_emoji_al_empezar', all(v[0] == '' for v in esperado.values()), esperado)
            pasos = []

            async def comparar(nombre, cambios):
                nonlocal esperado
                for g, (e, c) in cambios.items():
                    v = esperado[g]; esperado[g] = (E.F(e) if e is not None else v[0], c if c is not None else v[1])
                visto = dic(await grupos(pg))
                malos = {g: {'visto': visto.get(g), 'esperado': esperado[g]} for g in esperado if visto.get(g) != esperado[g]}
                pasos.append(nombre)
                ok(R, f'{k}_{nombre}', not malos, malos)
                if malos:
                    esperado = visto   # seguir comparando desde lo que quedó

            if tema == 'light' and W == 390:
                # s1 · cada grupo, tocando un emoji distinto
                pick = {'casa': '🏠', 'comida': '🍚', 'pasajes': '🚌', 'familia': '💊', 'gustos': '🎉'}
                await abrir_split(pg)
                for g, e in pick.items():
                    await E.abrir_color(pg, g)
                    t = await escoger_tocando(pg, e); await esperar(pg, 700)
                    if not t:
                        R[f'info_{k}_s1_{g}_no_se_toco'] = True
                    await E.listo(pg)
                    cs = await circulos(pg)
                    otros = {x: cs.get(x) for x in pick if x != g}
                    R[f'info_{k}_s1_circulos_tras_{g}'] = cs
                await E.guardar(pg)
                await comparar('s1_cada_uno_tocando', {g: (e, None) for g, e in pick.items()})
                # s2 · deslizar en Gustitos hasta 🍦
                await abrir_split(pg); await E.abrir_color(pg, 'gustos')
                llego, _ = await E.ir_a(pg, '🍦'); R[f'info_{k}_s2_llego'] = llego
                await E.listo(pg); await E.guardar(pg)
                await comparar('s2_deslizar', {'gustos': ('🍦', None)})
                # s3 · flechas en Comida
                await abrir_split(pg); await E.abrir_color(pg, 'comida')
                f = await E.fila(pg)
                i = f['pressed'][0] if f.get('pressed') else f.get('centro')
                await pg.focus(f'[data-e789=b{i}]')
                for _ in range(3):
                    await pg.keyboard.press('ArrowRight'); await esperar(pg, 350)
                f2 = await E.fila(pg); nuevo = f2['botones'][f2['centro']]['t'] if f2.get('ok') else None
                R[f'info_{k}_s3_quedo'] = nuevo
                await E.listo(pg); await E.guardar(pg)
                await comparar('s3_flechas', {'comida': (nuevo, None)})
                # s4 · «Otro emoji» 🦜 en Pasajes
                await abrir_split(pg); await E.abrir_color(pg, 'pasajes')
                otro = await pg.evaluate("()=>{const b=[...document.querySelectorAll('#sheet button')].find(x=>x.textContent.trim()===t('bg_emo_otro'));if(!b)return false;b.click();return true}")
                await esperar(pg, 500)
                campo = await pg.evaluate("()=>{const i=[...document.querySelectorAll('#sheet input')].find(x=>x.offsetParent&&!/^bg[AN]_/.test(x.id));if(!i)return null;i.focus();return i.id||'sin_id'}")
                if campo:
                    await pg.keyboard.insert_text('🦜'); await pg.keyboard.press('Enter'); await esperar(pg, 600)
                R[f'info_{k}_s4_otro'] = {'boton': otro, 'campo': campo}
                await E.listo(pg); await E.guardar(pg)
                await comparar('s4_otro_emoji', {'pasajes': ('🦜', None)})
                # s5 · A escoge, Listo; B solo Listo
                await abrir_split(pg); await E.abrir_color(pg, 'casa')
                await escoger_tocando(pg, '🎓'); await esperar(pg, 700); await E.listo(pg)
                await E.abrir_color(pg, 'familia'); await esperar(pg, 300); await E.listo(pg)
                R[f'info_{k}_s5_circulos'] = await circulos(pg)
                await E.guardar(pg)
                await comparar('s5_A_escoge_B_solo_listo', {'casa': ('🎓', None)})
                # s6 · abrir y cerrar rápido, tocando a medias sin Listo
                await abrir_split(pg)
                for g in GRUPOS:
                    await E.abrir_color(pg, g)
                    await escoger_tocando(pg, '⚽'); await esperar(pg, 120)
                    await pg.go_back(); await esperar(pg, 350)
                R[f'info_{k}_s6_circulos'] = await circulos(pg)
                abierto = await pg.evaluate("()=>!!document.getElementById('bgA_casa')")
                if abierto:
                    await E.guardar(pg)
                await comparar('s6_rapido_sin_listo', {})
                # s7 · el color de Casa al de Comida
                await abrir_split(pg); await E.abrir_color(pg, 'casa')
                c_comida = esperado['comida'][1]
                await pg.click(f'#sheet .bg-c[data-c={c_comida}]'); await esperar(pg, 400)
                await E.listo(pg); await E.guardar(pg)
                await comparar('s7_color', {'casa': (None, c_comida)})
                # con dos grupos del mismo color, ¿qué muestran los círculos de arriba en la hoja de color de cada uno? (6ac punto 2)
                await abrir_split(pg)
                for g in ('casa', 'comida'):
                    await E.abrir_color(pg, g)
                    R[f'info_{k}_s7_arriba_en_{g}'] = [(x['c'], x['t'], x['texto']) for x in await E.arriba(pg)]
                    f = await E.fila(pg)
                    R[f'info_{k}_s7_fila_de_{g}_tiene_loro'] = bool(f.get('ok')) and any(E.F(x['t']) == E.F('🦜') for x in f['botones'])
                    await pg.go_back(); await esperar(pg, 400)
                await E.cerrar_hojas(pg)
                await comparar('s7_mirar_sin_cambiar', {})
            # s8 · varios cambios, Guardar, recargar, volver a abrir
            await abrir_split(pg)
            plan = {'casa': '🐶', 'pasajes': '⛽', 'gustos': '☕'}
            for g, e in plan.items():
                await E.abrir_color(pg, g); await escoger_tocando(pg, e); await esperar(pg, 700); await E.listo(pg)
            await E.guardar(pg)
            await comparar('s8_varios_guardar', {g: (e, None) for g, e in plan.items()})
            await E.recargar(pg)
            await comparar('s8_recargar', {})
            await abrir_split(pg)
            cs = await circulos(pg)
            esp = {g: (v[0] or '?') for g, v in esperado.items()}
            ok(R, f'{k}_s8_circulos_iguales_a_lo_guardado', {g: (cs.get(g) or '?') for g in esp} == esp, {'circulos': cs, 'guardado': esp})
            for g in GRUPOS:
                await E.abrir_color(pg, g)
                f = await E.fila(pg)
                centro = E.F(f['botones'][f['centro']]['t']) if f.get('ok') else None
                ok(R, f'{k}_s8_{g}_la_hoja_abre_con_el_suyo', centro == (esperado[g][0] or '?'), {'centro': centro, 'esperado': esperado[g][0] or '?'})
                await pg.go_back(); await esperar(pg, 400)
            # las cajitas de Tu plata, cada una con el suyo
            await E.cerrar_hojas(pg); await E.tu_plata(pg)
            caj = {g: await E.cajita_plata(pg, g) for g in GRUPOS}
            mal = {g: c and c['linea'] for g, c in caj.items() if not c or (esperado[g][0] and not E.F(c['linea']).startswith(esperado[g][0]))
                   or (not esperado[g][0] and any(E.F(x) in E.F(c['linea']) for x in E.LISTA + ['🦜']))}
            ok(R, f'{k}_s8_cajitas_de_tu_plata', not mal, {'malas': mal, 'esperado': {g: v[0] for g, v in esperado.items()}})
            R[f'info_{k}_pasos'] = pasos
        finally:
            R['errores'] += errs[:3]
            await ctx.close()
    return R


CASOS = [('teclado', teclado), ('pro-a', pro_a), ('pro-b', pro_b), ('pro-c', pro_c), ('pro-c-pendiente', pro_c_pendiente), ('pro-d', pro_d), ('lapiz', lapiz), ('iconos', iconos)]
# pro-c-pendiente falló con c56b46c8 y pasa desde 49e96ec4: ya corre con los demás (revisor v7.105, punto 2)
HALLAZGOS = []

if __name__ == '__main__':
    _solo = [x for x in os.environ.get('SOLO', '').split(',') if x]
    asyncio.run(correr(CASOS + [c for c in HALLAZGOS if c[0] in _solo], 'v7105test'))
