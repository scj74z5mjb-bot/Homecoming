"""q08 · 6m.1 c (LENGUAJE 7; Q3): sin bajar, a 320 × 568 con las áreas seguras del iPhone, se ven enteros el pago y «Ya pagué».

Cómo se simulan las áreas seguras: lo que dice LENGUAJE («Cómo se mide»): `:root{padding-top:47px!important}` y
`nav.tabs{padding-bottom:calc(6px + 34px)}`, puesto como hoja de estilo después de cargar.
Qué mide, a 320 × 568, arriba del todo (scrollY 0), de día y de noche, en español y en inglés:
  - con los datos de Ajustes (EST, con nombre) y con los datos de ejemplo («Lo de siempre» cargado desde Ajustes, sin nombre: sale la tarjeta del
    nombre, Q3);
  - «Tu próximo pago» (eb_next), el monto grande de la tarjeta (el texto con «₡» de letra más grande), y «Ya pagué» (paid_btn) están enteros
    entre los 47 px de arriba y el borde de arriba de las pestañas, y en el centro de «Ya pagué» está el botón (nada lo tapa).
  - También a 375 × 667 (solo se anota).
v7.96 · spec 6au (Wilmer, «B · Como está», 3 nov 20:23:26Z): a 320 de ancho la pila de Hoy se queda con su dibujo y «Ya pagué» puede quedar en
parte bajo las pestañas. A 320 × 568 se siguen pidiendo enteros «Tu próximo pago» y el monto, sin bajar, y que «Ya pagué» esté en la tarjeta;
que «Ya pagué» quepa entero y nada lo tape solo se anota (info_..._ya_pague_entero). De 360 de ancho en adelante sigue valiendo entero: se mide
también a 360 × 640, con las mismas áreas seguras, y ahí se pide todo (el pago, el monto y «Ya pagué» enteros, y nada tapa el botón).
Control: la simulación movió las pestañas (34 px más altas).
v7.65 · spec 6n.15 (NOMBRE, Wilmer 14 oct): la tarjeta del nombre salió de Hoy. Con los datos de ejemplo ya no sale (se pide que ob_name_q no esté
en Hoy) y, medido otra vez a 320 × 568 (6n.15 f), el pago y «Ya pagué» se ven enteros sin bajar también con los ejemplos.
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
    for W, H in ((320, 568), (360, 640), (375, 667)):   # 360 × 640: spec 6au, de 360 en adelante «Ya pagué» cabe entero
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
                        R[f'ok_{k}_no_sale_la_tarjeta_del_nombre'] = not await pg.evaluate(js("return busca(view(),arg,'igual').length>0"), await t(pg, 'ob_name_q'))
                    todo = d['ok_eb'] and d['ok_monto'] and d['ok_boton'] and d['scrollY'] == 0
                    if W == 320:   # v7.65 · spec 6n.15 f: sin la tarjeta del nombre, también con los ejemplos
                        # v7.96 · spec 6au: a 320 de ancho «Ya pagué» puede quedar en parte bajo las pestañas (se queda el dibujo de la pila);
                        # el pago y el monto siguen enteros sin bajar, y el botón tiene que estar. Lo de «Ya pagué» entero solo se anota.
                        R[f'ok_{k}_pago_sin_bajar_y_ya_pague_esta'] = d['ok_eb'] and d['ok_monto'] and d['boton'] is not None and d['scrollY'] == 0
                        R[f'info_{k}_ya_pague_entero'] = d['ok_boton']
                    elif W == 360:   # v7.96 · spec 6au: de 360 de ancho en adelante sigue valiendo 6m.1 c entero
                        R[f'ok_{k}_pago_y_ya_pague_sin_bajar'] = todo
                    else:
                        R[f'info_{k}_sin_bajar'] = todo
                    R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('q08', caso)
