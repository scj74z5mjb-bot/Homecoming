"""v7100/revista.py · spec 6az.5 con la decisión de Wilmer (4 nov 21:09Z, «No»): a quien ya vio los recorridos viejos NO se le vuelven a
mostrar solos; el nuevo de Progreso se ve con «¿Cómo funciona esta pantalla?».

Desde el texto de 6az y de esa decisión (sin leer el código nuevo). No se lee ninguna marca nueva: se prueba lo que se ve.
Progreso: datos de ejemplo (PRO apagado) con la marca vieja de la v7.99 (S.toured y S.tips.progress = true), guardado y la página recargada
(como quien abre la versión nueva):
  · ok_*_prog_no_sale_solo     al abrir Progreso no sale ningún recorrido solo (pasa también con la v7.99)
  · ok_*_prog_boton_cinco      «¿Cómo funciona esta pantalla?» abre el recorrido nuevo: 5 pasos (spec 6cb.4), ct_prog1_t, ct_prog_int_t, ct_prog_tl_t, ct_prog_fd_t,
                               ct_prog2b_t (falla con la v7.99: 2 pasos; v7.111 · spec 6cb.3: «Tus horas» y el paso 4 siempre «Tu álbum»,
                               falla con b672fa5b)
PRO: el estado de _v790.est (PRO prendido con los montos de los grupos ya guardados, todos los recorridos vistos), sin HC_PEGAR:
  · ok_*_pro_no_sale_solo      al abrir Tu plata no sale ningún recorrido solo, ni después de recargar (pasa también con la v7.99)
  · ok_control_*               las marcas viejas están puestas (y en Tu plata, los grupos con montos)
A 390 × 844 en español y 320 × 568 en inglés, de día. Uso: python v7100/revista.py ../app
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7100 import (abrir, base_vacia, ejemplo, est, ir, sale, no_sale, recorrer, recargar, resumen, norm, TX, TIPS_TODOS, ok, correr_uno)  # noqa: E402

COMBOS = [(390, 844, 'light', 'es'), (320, 568, 'light', 'en')]
NUEVO = ['ct_prog1_t', 'ct_prog_int_t', 'ct_prog_tl_t', 'ct_prog_fd_t', 'ct_prog2b_t']   # 6cb.3: antes terminaba en ct_prog2_t


async def progreso(b, R, k, W, H, tema, lang):
    ctx, pg, errs = await abrir(b, W, H, base_vacia(lang), tema, lang)
    try:
        await ejemplo(pg, tips=TIPS_TODOS)
        c = await pg.evaluate("()=>({toured:S.toured,visto:!!(S.tips&&S.tips.progress),pagos:S.payments.length,deudas:S.debts.length})")
        ok(R, f'control_{k}_prog_marca_vieja', c['toured'] and c['visto'] and c['pagos'] > 0 and c['deudas'] > 0, c)
        await ir(pg, 'progress')
        ok(R, f'{k}_prog_no_sale_solo', await no_sale(pg))
        await pg.click('#view [data-action=tour][data-tt=progress]')
        p0 = await sale(pg)
        pasos = await recorrer(pg, p0) if p0 else []
        R[f'info_{k}_prog_pasos'] = resumen(pasos)
        ok(R, f'{k}_prog_boton_cinco', [norm(p['t']) for p in pasos] == [norm(TX[lang][x]) for x in NUEVO], [p['t'] for p in pasos])
    finally:
        R['errores'] += errs[:3]
        await ctx.close()


async def pro(b, R, k, W, H, tema, lang):
    ctx, pg, errs = await abrir(b, W, H, est(lang), tema, lang)
    try:
        c = await pg.evaluate("()=>({toured:S.toured,visto:!!(S.tips&&S.tips.money),on:!!(S.pro&&S.pro.on),grupos:!!(S.pro&&S.pro.grp&&S.pro.grp.some(g=>g.a>0))})")
        ok(R, f'control_{k}_pro_marca_vieja', all(c.values()), c)
        await ir(pg, 'savings')
        a = await no_sale(pg)
        await recargar(pg); await ir(pg, 'savings')
        d = await no_sale(pg)
        ok(R, f'{k}_pro_no_sale_solo', a and d, {'al_abrir': a, 'al_recargar': d})
    finally:
        R['errores'] += errs[:3]
        await ctx.close()


async def caso(b):
    R = {'errores': []}
    for W, H, tema, lang in COMBOS:
        k = f'{W}_{tema}_{lang}'
        if os.environ.get('V7100_COMBOS') and k not in os.environ['V7100_COMBOS']:
            continue
        await progreso(b, R, k, W, H, tema, lang)
        await pro(b, R, k, W, H, tema, lang)
    return R


if __name__ == '__main__':
    correr_uno('revista', caso)
