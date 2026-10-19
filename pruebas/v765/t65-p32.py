"""t65-p32 · spec 6n.8 (P32; W2 «b»): «Esta deuda ya está en cero.» va en un renglón en Deudas, en el carrusel y en la lista.

SOLO DE REGRESIÓN: no puede fallar con la v7.64, que ya lo cumple (6n.8 a; medido en Chromium, no comprobado en iPhone).

Qué mide, en español y en inglés, a 320, 360, 390 y 440 px, con la letra que esté puesta (correr también con letra-angosta.conf):
  - con una deuda en ₡0 (Visa) y dos con saldo: en el carrusel de Deudas, el texto dh_zero de la tarjeta de Visa ocupa un renglón y no se sale de
    su tarjeta; después de «Ver todas en lista» (f2_list), lo mismo en la fila de Visa.
Control: el texto está en el carrusel y en la lista.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v765 import solo_este, EST, a_pestana, esperar, js, t, tocar_texto, RENGLONES_JS  # noqa: E402

MIDE_JS = RENGLONES_JS + r"""
const T=arg;const L=busca(view(),T,'igual');return L.map(e=>{const r=e.getBoundingClientRect();const c=e.closest('button,.dcar-card,section,li')||e.parentElement;const rc=c.getBoundingClientRect();
  return {renglones:renglones(e),dentro:r.left>=rc.left-0.5&&r.right<=rc.right+0.5&&e.scrollWidth<=e.clientWidth+1,ancho:Math.round(r.width)}})"""


async def caso(nueva):
    R = {}
    for lang in ('es', 'en'):
        for W, H in ((320, 568), (360, 740), (390, 844), (440, 956)):
            k = f'{lang}_{W}'
            est = EST(lang=lang)
            est['debts'][2]['balance'] = 0
            ctx, pg, errs = await nueva(W, H, est=est)
            await a_pestana(pg, 'debts')
            T = await t(pg, 'dh_zero')
            # el carrusel: se lleva la tarjeta de Visa a la vista
            await pg.evaluate("()=>{const e=[...document.querySelectorAll('#view .dcar-sub')].pop();if(e)e.scrollIntoView({inline:'center',block:'center'})}"); await esperar(pg, 400)
            c = await pg.evaluate(js(MIDE_JS), T)
            R[f'info_{k}_carrusel'] = c
            R[f'ok_control_{k}_en_el_carrusel'] = len(c) >= 1
            R[f'ok_{k}_carrusel_un_renglon'] = len(c) >= 1 and all(x['renglones'] == 1 and x['dentro'] for x in c)
            await tocar_texto(pg, await t(pg, 'f2_list'), modo='empieza', donde='view')
            l = await pg.evaluate(js(MIDE_JS), T)
            R[f'info_{k}_lista'] = l
            R[f'ok_control_{k}_en_la_lista'] = len(l) >= 1
            R[f'ok_{k}_lista_un_renglon'] = len(l) >= 1 and all(x['renglones'] == 1 and x['dentro'] for x in l)
            R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t65-p32', caso)
