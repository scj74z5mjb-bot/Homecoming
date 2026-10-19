"""q08 · 6m.1 c (LENGUAJE 7; Q3): sin bajar, a 320 × 568 con las áreas seguras del iPhone, se ven enteros el pago y «Ya pagué».

Cómo se simulan las áreas seguras: lo que dice LENGUAJE («Cómo se mide»): `:root{padding-top:47px!important}` y
`nav.tabs{padding-bottom:calc(6px + 34px)}`, puesto como hoja de estilo después de cargar.
Qué mide, a 320 × 568, arriba del todo (scrollY 0), de día y de noche, en español y en inglés:
  - con los datos de Ajustes (EST, con nombre) y con los datos de ejemplo («Lo de siempre» cargado desde Ajustes, sin nombre: sale la tarjeta del
    nombre, Q3);
  - «Tu próximo pago» (eb_next), el monto grande de la tarjeta (el texto con «₡» de letra más grande), y «Ya pagué» (paid_btn) están enteros
    entre los 47 px de arriba y el borde de arriba de las pestañas, y en el centro de «Ya pagué» está el botón (nada lo tapa).
  - También a 375 × 667 (solo se anota).
Control: está la tarjeta del nombre cuando se espera (ob_name_q a la vista con los ejemplos) y la simulación movió las pestañas (34 px más altas).
Con la v7.63: se anota lo que da; el caso falla solo si el botón queda abajo del borde (la tarjeta del nombre arriba lo empuja).

Supuestos: el monto grande es el texto con el símbolo de la moneda de letra más grande dentro de la tarjeta del pago.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v764 import EST, a_pestana, cargar_ejemplo, esperar, js, solo_este, t  # noqa: E402

AREAS = ":root{padding-top:47px!important} nav.tabs{padding-bottom:calc(6px + 34px)!important}"
MIDE_JS = r"""
const [eb,pb,cur]=arg;const e=busca(view(),eb,'igual')[0];const b=[...view().querySelectorAll('button')].find(x=>vis(x)&&lo(x.textContent)===lo(pb));
const nav=document.querySelector('nav.tabs,.tabs');const lim=nav&&vis(nav)?nav.getBoundingClientRect().top:innerHeight;
const card=e?(tarjetaDe(e)||e.parentElement):null;let big=null;if(card)for(const x of card.querySelectorAll('*')){if(!vis(x)||x.children.length)continue;if(!n(x.textContent).includes(cur))continue;const fs=tamLetra(x);if(!big||fs>big.fs)big={x,fs}}
const ok=x=>{if(!x)return false;const r=x.getBoundingClientRect();return r.top>=47-0.5&&r.bottom<=lim+0.5};
let enc=false;if(b){const r=b.getBoundingClientRect();const cx=(r.left+r.right)/2,cy=(r.top+r.bottom)/2;if(cy>=0&&cy<innerHeight){const z=document.elementFromPoint(cx,cy);enc=!!z&&(z===b||b.contains(z))}}
return {scrollY,limite:lim,nav_alto:nav?nav.getBoundingClientRect().height:null,eb:e?R(e):null,monto:big?R(big.x):null,boton:b?R(b):null,
  ok_eb:ok(e),ok_monto:ok(big&&big.x),ok_boton:ok(b)&&enc}"""


async def caso(nueva):
    R = {}
    for W, H in ((320, 568), (375, 667)):
        for lang in ('es', 'en'):
            for tema in ('light', 'dark'):
                for var in ('mis_datos', 'ejemplos'):
                    k = f'{W}_{lang}_{tema}_{var}'
                    ctx, pg, errs = await nueva(W=W, H=H, est=EST(lang=lang, theme=tema, nameAsked=var == 'mis_datos', name='Ana' if var == 'mis_datos' else ''))
                    if var == 'ejemplos':
                        await cargar_ejemplo(pg, 'base')
                    await a_pestana(pg, 'today')
                    nav0 = await pg.evaluate("()=>{const n=document.querySelector('nav.tabs,.tabs');return n?n.getBoundingClientRect().height:0}")
                    await pg.add_style_tag(content=AREAS); await esperar(pg, 300)
                    await pg.evaluate("()=>window.scrollTo(0,0)"); await esperar(pg, 200)
                    d = await pg.evaluate(js(MIDE_JS), [await t(pg, 'eb_next'), await t(pg, 'paid_btn'), '₡'])
                    R[f'info_{k}'] = d
                    R[f'ok_control_{k}_areas_seguras_puestas'] = d['nav_alto'] is not None and d['nav_alto'] >= nav0 + 33
                    if var == 'ejemplos':
                        R[f'ok_control_{k}_sale_la_tarjeta_del_nombre'] = await pg.evaluate(js("return busca(view(),arg,'igual').length>0"), await t(pg, 'ob_name_q'))
                    todo = d['ok_eb'] and d['ok_monto'] and d['ok_boton'] and d['scrollY'] == 0
                    if W == 320 and var != 'ejemplos':
                        R[f'ok_{k}_pago_y_ya_pague_sin_bajar'] = todo
                    elif W == 320:
                        # 6m.1 c: con la tarjeta del nombre (datos de ejemplo) se baja (Wilmer, «Bajar un poco», 19 oct, 16:11:52Z).
                        # Tope: «Ya pagué» termina a una pantalla útil o menos debajo del límite de las pestañas (con la v7.64 sobran unos 200 px)
                        util = d['limite'] - 47
                        R[f'info_{k}_con_la_tarjeta_del_nombre_cabe_sin_bajar'] = todo
                        R[f'ok_{k}_con_la_tarjeta_del_nombre_ya_pague_a_una_pantalla'] = bool(d.get('boton')) and d['boton'][3] <= d['limite'] + util
                    else:
                        R[f'info_{k}_sin_bajar'] = todo
                    R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('q08', caso)
