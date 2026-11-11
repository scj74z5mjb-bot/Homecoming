"""q13 · 6m.1 b, 6m.1 l y 6m.6 a (LENGUAJE 1, 16 y 17; L32 1b; Q17): arte en franja en la tarjeta del pago de Hoy y en «Lo que te queda».

Qué mide (390, 320, 375 y 440×956; de día y de noche; español, y a 390 en inglés):
  - Hoy: la tarjeta del pago (la de eb_next) trae arriba un dibujo que mide el 80 % o más del ancho de la tarjeta, empieza a 25 px o menos de su
    borde de arriba y antes que el primer texto («Arriba, el arte de la ventana en franja, dentro de la tarjeta»);
  - Tu plata: lo mismo en la tarjeta de «Lo que te queda» (mn_left_eb), con la billetera;
  - de noche, el dibujo de la franja de Hoy es otro que de día (la ventana de noche que ya existe, Q17): su src cambia;
  - el tarrito de Progreso no se recorta (solo se anota su caja).
v7.114 · spec 6bq.5b 5 (M5-2: sin dibujos en Tu plata y Progreso) y 6bq.5b 6 (M5-1, Wilmer 11 nov 06:31:55Z: «si no definitivo m5 SIN imagenes»:
se quita el dibujo de la tarjeta «Tu próximo pago» de Hoy, la franja del amanecer y la banda de la deuda de la pila). Las franjas de 6m.1 b y 6m.1 l ya
no existen: se pide que la tarjeta del pago de Hoy y «Lo que te queda» NO tengan dibujo, de día y de noche (con la v7.113 falla: las dos lo traen).
Que el texto quede a 22 px del borde lo mide v7114/mtest.py (m5_dibujos y m51_hoy_deudas).
Control: las dos tarjetas se encuentran.
Con la v7.63 falla: en las dos tarjetas el arte va chico arriba a la derecha (96 × 72).

Supuestos: el arte es el dibujo más grande de la tarjeta (como en q12); «otro de noche» se mira en el src de la imagen (o el contenido del svg).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v764 import EST, a_pestana, js, solo_este, t  # noqa: E402
from q12 import FRANJA_JS  # noqa: E402

SRC_JS = r"""const e=busca(view(),arg,'igual')[0];const c=e&&tarjetaDe(e);if(!c)return null;
const a=[...c.querySelectorAll('img,svg,picture,canvas')].filter(vis).sort((x,y)=>{const p=x.getBoundingClientRect(),q=y.getBoundingClientRect();return q.width*q.height-p.width*p.height})[0];
if(!a)return null;const s=a.tagName==='IMG'?a.currentSrc||a.src:a.outerHTML;return s.length+':'+s.slice(-80)"""


async def caso(nueva):
    R = {}
    src = {}
    for W, H in ((390, 844), (320, 568), (375, 667), (440, 956)):
        for tema in ('light', 'dark'):
            for lang in (('es', 'en') if W == 390 else ('es',)):
                k = f'{W}_{lang}_{tema}'
                ctx, pg, errs = await nueva(W=W, H=H, est=EST(lang=lang, theme=tema))
                for tab, clave, nm in (('today', 'eb_next', 'hoy'), ('savings', 'mn_left_eb', 'te_queda')):
                    await a_pestana(pg, tab)
                    d = await pg.evaluate(js(FRANJA_JS), [await t(pg, clave)])
                    R[f'info_{k}_{nm}'] = d and {x: d.get(x) for x in ('rect', 'arte', 'franja')}
                    R[f'ok_control_{k}_{nm}_tarjeta'] = bool(d and d.get('tarjeta'))
                    R[f'ok_{k}_{nm}_sin_dibujo'] = bool(d and d.get('tarjeta')) and d.get('arte') is None and not d.get('franja')   # v7.114 · spec 6bq.5b 5 y 6 (antes: ok_*_arte_en_franja)
                    if nm == 'hoy' and W == 390 and lang == 'es':
                        await pg.evaluate("()=>window.scrollTo(0,0)")
                        src[tema] = await pg.evaluate(js(SRC_JS), await t(pg, 'eb_next'))
                await a_pestana(pg, 'progress')
                R[f'info_{k}_tarrito'] = await pg.evaluate("()=>{const j=document.querySelector('#jarHero svg,#jarHero img');if(!j)return null;const r=j.getBoundingClientRect();return [r.width,r.height]}")
                R[f'errores_{k}'] = errs; await ctx.close()
    R['info_src_hoy'] = src
    R['ok_hoy_sin_ventana_de_dia_ni_de_noche'] = set(src) == {'light', 'dark'} and src['light'] is None and src['dark'] is None   # v7.114 · spec 6bq.5b 6 (antes: de noche, otra ventana)
    return R


if __name__ == '__main__':
    solo_este('q13', caso)
