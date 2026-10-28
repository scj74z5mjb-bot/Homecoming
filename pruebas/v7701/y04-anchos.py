"""y04-anchos · spec 6s.7: «320×568 en inglés sin que la tarjeta tape la fila»; y 440 × 956 (el iPhone de Wilmer) en español.

Qué mide en cada tamaño, con la demo en movimiento (base(): la fila de la demo es «Préstamo»), cuadro por cuadro durante el paso del atajo:
  · la tarjeta del recorrido no se cruza con la fila de la demo ni con «Ya pagué» (área de la intersección 0 px²);
  · la fila entera dentro de la pantalla (lectura: «sin que la tarjeta tape la fila» supone que la fila se ve) y dentro del marco (#tourHole);
  · se corre ≥ 100 px con «Ya pagué» a la vista y vuelve cerrada antes de 9 s; la lista durante el paso; el número del paso.
Con la v7.70 falla: no hay atajo.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7701 import (TX, base, ir, a_lista, a_carrusel, reposo, como_funciona, correr_atajo, revisar_demo, tarjeta, de, tx_app, color_token,  # noqa: E402
                    completar, solo_este)

CLAVES = ['ok_paso_atajo_sale', 'ok_tarjeta_no_tapa_la_fila', 'ok_fila_en_pantalla', 'ok_marco_ilumina_la_fila', 'ok_fila_se_corre_100',
          'ok_paid_visible_con_la_fila_corrida', 'ok_vuelve_antes_de_9s', 'ok_lista_durante_el_paso', 'ok_es_3_de_3']


async def caso(nueva):
    R = {}
    for W, H, lang in ((320, 568, 'en'), (440, 956, 'es')):
        k = f'{W}x{H}_{lang}'
        ctx, pg, errs = await nueva(W=W, H=H, est=base(lang=lang))
        cfg = {'demo': 'Préstamo', 'ref': 'Tarjeta BAC', 'paid': await tx_app(pg, 'paid_btn'), 'title': TX[lang]['ct_debts3_t']}
        await ir(pg, 'debts')
        await a_lista(pg)
        cfg['rest'] = await reposo(pg, cfg['demo'], cfg['ref']) or 0
        await a_carrusel(pg)
        R[f'ok_control_{k}_abre'] = await como_funciona(pg)
        sale, vuelve, A = await correr_atajo(pg, cfg, 2, observar=500)
        S = {}
        revisar_demo(S, sale, vuelve, A, await color_token(pg, '--apricot'))
        for c in CLAVES[:-1]:
            if c in S:
                R[c.replace('ok_', f'ok_{k}_')] = S[c]
        R[f'info_{k}'] = {x: A.get(x) for x in ('tarjeta_tapa_px2', 'tapa_paid_px2', 'marco', 'fila', 'max_off', 't_cerrada')}
        c = await tarjeta(pg)
        R[f'ok_{k}_es_3_de_3'] = bool(c) and c['n'] == de(3, 3, lang)
        completar(R, [c.replace('ok_', f'ok_{k}_') for c in CLAVES])
        R[f'errores_{k}'] = errs
        await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('y04-anchos', caso)
