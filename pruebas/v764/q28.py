"""q28 · 6m.1 m («Que se vaya», Wilmer, 19 oct, 21:31:00Z): en Hoy «Más abajo» no sale nunca.

Qué mide: en Hoy, durante ~6,6 s desde que se abre (la píldora vive 6,5 s), se mira cada 220 ms si #moreCue se ve
(no hidden, display, visibility, opacidad ≥ 0,05, con tamaño y dentro de la pantalla). Estados y tamaños:
  EST (sin pagos de octubre) y TODO_PAGADO (las tres deudas pagadas este mes), a 320×600, 320×640, 390×844 y 440×956, de día;
  TODO_PAGADO también en inglés y de noche a 440×956.
Control: la píldora sigue viva fuera de Hoy: en Deudas a 390×664 con EST sale al menos una vez (si no, la prueba no distingue
«se fue de Hoy» de «se rompió en todas partes»).
Con la v7.64 de 6cea85f falla: con todo pagado, la página de Hoy deja hueco y la píldora sale (v758 p15 la veía a 320×600 y 640).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v764 import EST, a_pestana, esperar, pago, solo_este  # noqa: E402

VE_JS = """()=>{const c=document.getElementById('moreCue');if(!c)return false;const a=c.getBoundingClientRect(),cs=getComputedStyle(c);
return !c.hidden&&cs.display!=='none'&&cs.visibility!=='hidden'&&+cs.opacity>=0.05&&a.width>0&&a.height>0&&a.bottom>0&&a.top<innerHeight}"""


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
    v = await vistas(pg)
    R['info_control_deudas_390x664_muestras_con_la_pildora'] = v
    R['ok_control_en_deudas_la_pildora_sigue_saliendo'] = v >= 1
    R['errores_control'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('q28', caso)
