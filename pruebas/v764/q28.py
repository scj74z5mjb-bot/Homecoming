"""q28 · 6m.1 m («Que se vaya», Wilmer, 19 oct, 21:31:00Z): en Hoy «Más abajo» no sale nunca.

Qué mide: en Hoy, durante ~6,6 s desde que se abre (la píldora vive 6,5 s), se mira cada 220 ms si #moreCue se ve
(no hidden, display, visibility, opacidad ≥ 0,05, con tamaño y dentro de la pantalla). Estados y tamaños:
  EST (sin pagos de octubre) y TODO_PAGADO (las tres deudas pagadas este mes), a 320×600, 320×640, 390×844 y 440×956, de día;
  TODO_PAGADO también en inglés y de noche a 440×956.
Desde la v7.66.2 (spec 6r.2; Wilmer, 26 oct, 09:13:09Z: «quiero que quitemos la opción de mas abajo») la píldora no sale en ninguna pantalla:
en Deudas a 390×664 con EST tampoco sale (antes era el control: tenía que salir al menos una vez). El control ahora es que esa pantalla sigue
con botones fuera de la vista (donde antes salía), así que «no sale» mide algo. La búsqueda es por #moreCue y también por el texto «Más abajo» /
«More below» (por si volviera con otro id).
Con la v7.64 de 6cea85f falla: con todo pagado, la página de Hoy deja hueco y la píldora sale (v758 p15 la veía a 320×600 y 640).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v764 import EST, a_pestana, esperar, pago, solo_este  # noqa: E402

VE_JS = """()=>{const vis=c=>{const a=c.getBoundingClientRect(),cs=getComputedStyle(c);
return !c.hidden&&!c.closest('[hidden]')&&cs.display!=='none'&&cs.visibility!=='hidden'&&+cs.opacity>=0.05&&a.width>0&&a.height>0&&a.bottom>0&&a.top<innerHeight};
return [...document.querySelectorAll('#moreCue,button,[role=button]')].some(c=>(c.id==='moreCue'||/^(Más abajo|More below)$/i.test(c.textContent.trim()))&&vis(c))}"""   # v7.66.2 · spec 6r.2: también por el texto
ABAJO_JS = """()=>{const tb=document.querySelector('.tabs'),tbh=tb&&getComputedStyle(tb).display!=='none'?tb.getBoundingClientRect().height:0,vb=innerHeight-tbh;
return document.documentElement.scrollHeight-(scrollY+innerHeight)>=24&&[...document.querySelectorAll('#view button,#view [data-action]')].some(e=>{const q=e.getBoundingClientRect();return q.width>0&&q.height>0&&q.bottom>vb+1})}"""


def TODO_PAGADO(**k):
    e = EST(**k)
    e['payments'] = e['payments'] + [pago('q1', 'a', '2026-10-01', 15000, 9000), pago('q2', 'b', '2026-10-01', 40000, 15000),
                                     pago('q3', 'c', '2026-10-01', 45000, 5000)]
    return e


async def vistas(pg, n=30):
    v = 0
    for _ in range(n):
        if await pg.evaluate(VE_JS):
            v += 1
        await esperar(pg, 220)
    return v


async def caso(nueva):
    R = {}
    casos = [(nom, f, W, H, 'es', 'light') for nom, f in (('est', EST), ('pagado', TODO_PAGADO))
             for W, H in ((320, 600), (320, 640), (390, 844), (440, 956))]
    casos += [('pagado', TODO_PAGADO, 440, 956, 'en', 'light'), ('pagado', TODO_PAGADO, 440, 956, 'es', 'dark')]
    total = 0
    for nom, f, W, H, lang, tema in casos:
        k = f'{nom}_{W}x{H}_{lang}_{tema}'
        ctx, pg, errs = await nueva(W=W, H=H, est=f(lang=lang, theme=tema))
        await a_pestana(pg, 'today')
        v = await vistas(pg)
        total += v
        R[f'info_{k}_muestras_con_la_pildora'] = v
        R[f'ok_{k}_mas_abajo_no_sale_en_hoy'] = v == 0
        R[f'errores_{k}'] = errs; await ctx.close()
    ctx, pg, errs = await nueva(W=390, H=664, est=EST())
    await a_pestana(pg, 'debts')
    R['ok_control_deudas_390x664_sigue_con_botones_abajo'] = await pg.evaluate(ABAJO_JS)
    v = await vistas(pg)
    R['info_deudas_390x664_muestras_con_la_pildora'] = v
    R['ok_deudas_390x664_tampoco_sale'] = v == 0   # v7.66.2 · spec 6r.2 (antes: ok_control_en_deudas_la_pildora_sigue_saliendo, v >= 1)
    R['errores_control'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('q28', caso)
