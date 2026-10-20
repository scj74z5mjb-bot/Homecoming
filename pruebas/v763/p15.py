"""p15 · P15 (LENGUAJE 3; spec propuesto 6m.3): densidad dinámica. Siempre normal; con pantalla de menos de 700 px de alto o de menos de 375 de
ancho se compacta. Se decide al abrir y al girar, no al bajar. Nunca se achica la letra: se quita relleno o las cajitas van en columna.

Qué mide, en Hoy y en Tu plata, de día, en español:
  - el «relleno» de la pestaña: la suma, sobre todo lo que se ve dentro de #view, de padding (los cuatro lados), margin de arriba y de abajo,
    y row-gap/column-gap. Compacta = relleno menor que el de la misma pestaña en normal (al menos 8 px menos en total), o un grupo de cajitas
    (como en p16) que pasa de filas a columna;
  - la letra: el font-size calculado de cada elemento que se ve en #view es el mismo en compacta y en normal (elemento por elemento).
  Al abrir: normal a 390×844, 390×700 y 375×844; compacta a 390×699, 374×844, 320×568 y 844×390 (de lado). La referencia normal es 390×844.
  Al girar: se abre a 390×844 (normal), se gira a 844×390 (compacta) y se vuelve a 390×844 (normal).
  Al bajar: (a) se baja la página 400 px (scrollTo) y la densidad no cambia; (b) Safari esconde o muestra sus barras al bajar, y eso cambia
  solo el alto: abierto a 390×844 y cambiado a 390×664 sin girar, sigue normal; abierto a 390×664 (compacta) y cambiado a 390×844, sigue compacta.
Control: la referencia tiene relleno (> 0), y en las dos pestañas se miden más de 20 elementos con letra.

Supuestos (el plan no los fija):
  - «Pantalla» = la ventana (innerWidth × innerHeight), como en la maqueta H2 (H2/NOTAS.md §7). «Girar» = cambia el ancho; además se disparan
    orientationchange y el change de screen.orientation, por si la app escucha esos. El cambio de solo el alto (b) simula las barras de Safari:
    no se dispara ningún evento de giro. En b, «sigue» es lo que pide «no al bajar»; si la coordinación lo lee distinto, son las claves *_barras_*.
  - La clase o el mecanismo no se miran: solo el efecto (menos relleno, misma letra). El relleno se compara con la referencia normal de 390;
    a otro ancho, el relleno en px no depende del ancho salvo que se use %, y la app de la v7.62 da la misma suma a 320, 375 y 390 (info_*).
  - La parte de «letra grande» (W12) espera P38: no se prueba.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v763 import CAJITAS_JS, EST, a_pestana, esperar, solo_este  # noqa: E402

FIRMA_JS = "()=>{" + CAJITAS_JS + """const V=document.getElementById('view');let rel=0;const letras=[];const px=v=>parseFloat(v)||0;
 for(const e of V.querySelectorAll('*')){if(!vis(e))continue;const c=getComputedStyle(e);
  rel+=px(c.paddingTop)+px(c.paddingBottom)+px(c.paddingLeft)+px(c.paddingRight)+px(c.marginTop)+px(c.marginBottom)+(c.display.includes('grid')||c.display.includes('flex')?px(c.rowGap)+px(c.columnGap):0);
  if(e.closest('.mw-dot'))continue;
  if([...e.childNodes].some(t=>t.nodeType===3&&n(t.textContent)))letras.push(n(e.textContent).slice(0,16)+'|'+c.fontSize+(e.matches('.cajita .num.lg,.cajita .num.xl')?'|fit':''))}
 const cols=grupos(V).map(g=>{const k=[...g.children].filter(vis).map(x=>x.getBoundingClientRect());return k.length>1&&k.every(r=>Math.abs(r.left-k[0].left)<1.5)});
 return {relleno:Math.round(rel*10)/10,letras,columna:cols}}"""

GIRAR_JS = "()=>{try{window.dispatchEvent(new Event('orientationchange'))}catch(e){}try{screen.orientation&&screen.orientation.dispatchEvent(new Event('change'))}catch(e){}}"


async def firma(pg, tab):
    await a_pestana(pg, tab)
    return await pg.evaluate(FIRMA_JS)


def compacta(f, ref):
    return f['relleno'] <= ref['relleno'] - 8 or (any(f['columna']) and not any(ref['columna']))


def misma_densidad(f, ref):
    return abs(f['relleno'] - ref['relleno']) < 8 and f['columna'] == ref['columna']


# v7.65.1 (6n.5 b): «faltan {amount} · {mes}» va en una línea o en dos según el ancho, y el «·» (.mw-dot) solo se ve en una. No es la densidad:
# no se cuenta. Con la letra angosta, a 390 va en dos (sin «·») y a 320, con las cajitas en columna, en una.
def letra_igual(f, ref):
    if len(f['letras']) != len(ref['letras']):
        return False, 'distinta cantidad de elementos con letra'
    # v7.66: un número de cajita que fitCajitas achicó porque no cabe a lo ancho (.num.lg / .num.xl, de la v7.64) no es la densidad: no se compara.
    # Pasa con «Por día» (6o.1 b): a 390 va al lado de la de los días y «unos ₡12,000» baja a 18 px; a 320 va en columna y cabe a 22 px
    dif = [[a, b] for a, b in zip(f['letras'], ref['letras']) if not (a.endswith('|fit') or b.endswith('|fit')) and a.split('|')[1] != b.split('|')[1]]
    return dif == [], dif[:5]


async def caso(nueva):
    R = {}
    TABS = ('today', 'savings')
    ref = {}
    ctx, pg, errs = await nueva(W=390, H=844, est=EST())
    for tab in TABS:
        ref[tab] = await firma(pg, tab)
        R[f'info_ref_{tab}'] = {'relleno': ref[tab]['relleno'], 'letras': len(ref[tab]['letras'])}
        R[f'ok_control_ref_{tab}'] = ref[tab]['relleno'] > 0 and len(ref[tab]['letras']) > 20
    R['errores_ref'] = errs; await ctx.close()

    async def al_abrir(W, H, quiero):
        ctx, pg, errs = await nueva(W=W, H=H, est=EST())
        for tab in TABS:
            f = await firma(pg, tab); k = f'abrir_{W}x{H}_{tab}'
            R[f'info_{k}'] = {'relleno': f['relleno'], 'columna': f['columna']}
            R[f'ok_{k}_{quiero}'] = compacta(f, ref[tab]) if quiero == 'compacta' else misma_densidad(f, ref[tab])
            if quiero == 'compacta' and W == 390:
                ok, dif = letra_igual(f, ref[tab]); R[f'ok_{k}_misma_letra'] = ok
                if not ok: R[f'info_{k}_letra_distinta'] = dif
        R[f'errores_abrir_{W}x{H}'] = errs; await ctx.close()

    for W, H in ((390, 700), (375, 844)):
        await al_abrir(W, H, 'normal')
    for W, H in ((390, 699), (374, 844), (320, 568), (844, 390)):
        await al_abrir(W, H, 'compacta')
    # la letra a 320×568 (compacta) contra 320×844 abierto como normal no se puede (a 320 siempre es compacta): se compara con la referencia de 390
    ctx, pg, errs = await nueva(W=320, H=568, est=EST())
    for tab in TABS:
        ok, dif = letra_igual(await firma(pg, tab), ref[tab]); R[f'ok_abrir_320x568_{tab}_misma_letra_que_a_390'] = ok
        if not ok: R[f'info_abrir_320x568_{tab}_letra_distinta'] = dif
    R['errores_320_letra'] = errs; await ctx.close()

    # al girar
    ctx, pg, errs = await nueva(W=390, H=844, est=EST())
    for paso, (W, H, quiero) in enumerate(((844, 390, 'compacta'), (390, 844, 'normal'))):
        await pg.set_viewport_size({'width': W, 'height': H}); await pg.evaluate(GIRAR_JS); await esperar(pg, 500)
        for tab in TABS:
            f = await firma(pg, tab); k = f'girar_{paso + 1}_{W}x{H}_{tab}'
            R[f'info_{k}'] = {'relleno': f['relleno']}
            R[f'ok_{k}_{quiero}'] = compacta(f, ref[tab]) if quiero == 'compacta' else misma_densidad(f, ref[tab])
    R['errores_girar'] = errs; await ctx.close()

    # al bajar: (a) scroll; (b) solo cambia el alto (barras de Safari), sin girar
    ctx, pg, errs = await nueva(W=390, H=844, est=EST())
    for tab in TABS:
        await a_pestana(pg, tab)
        await pg.evaluate("()=>{window.scrollTo(0,400);document.scrollingElement&&(document.scrollingElement.scrollTop=400)}"); await esperar(pg, 400)
        f = await pg.evaluate(FIRMA_JS)
        R[f'ok_bajar_scroll_{tab}_sigue_normal'] = misma_densidad(f, ref[tab])
    await pg.set_viewport_size({'width': 390, 'height': 664}); await esperar(pg, 500)
    for tab in TABS:
        f = await firma(pg, tab)
        R[f'info_barras_844_a_664_{tab}'] = {'relleno': f['relleno']}
        R[f'ok_barras_844_a_664_{tab}_sigue_normal'] = misma_densidad(f, ref[tab])
    R['errores_bajar_normal'] = errs; await ctx.close()
    ctx, pg, errs = await nueva(W=390, H=664, est=EST())
    antes = {tab: await firma(pg, tab) for tab in TABS}
    await pg.set_viewport_size({'width': 390, 'height': 844}); await esperar(pg, 500)
    for tab in TABS:
        f = await firma(pg, tab)
        R[f'info_barras_664_a_844_{tab}'] = {'antes': antes[tab]['relleno'], 'despues': f['relleno']}
        R[f'ok_barras_664_a_844_{tab}_abre_compacta'] = compacta(antes[tab], ref[tab])
        R[f'ok_barras_664_a_844_{tab}_sigue_compacta'] = compacta(f, ref[tab])
    R['errores_bajar_compacta'] = errs; await ctx.close()

    # para leer: el relleno de la v7.62 no depende del ancho (si dependiera, comparar contra 390 no serviría)
    for W in (320, 375):
        ctx, pg, errs = await nueva(W=W, H=844, est=EST())
        R[f'info_relleno_a_{W}x844'] = {tab: (await firma(pg, tab))['relleno'] for tab in TABS}
        R[f'errores_info_{W}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('p15', caso)
