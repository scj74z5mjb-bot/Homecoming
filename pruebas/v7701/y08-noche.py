"""y08-noche · spec 6s.7: «de noche, «Ya pagué» con contraste ≥ 4,5:1».

Qué mide (390 × 844, tema oscuro; la fila de la demo es «Préstamo»): el contraste WCAG entre la letra de «Ya pagué» y su fondo (colores
calculados; un fondo con transparencia no se puede medir y cuenta como falla), con la fila corrida y antes del toque de mentira:
  a) con movimiento: el cuadro de más apertura antes de que el círculo toque el botón;
  b) con «reducir movimiento»: la fila abierta y quieta.
Se informa (info_) si el fondo es el --apricot del tema oscuro. Con la v7.70 falla: no hay atajo.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7701 import (TX, AHORA_JS, base, ir, a_lista, a_carrusel, reposo, como_funciona, al_paso, correr_atajo, muestrear, parar, esperar_que,  # noqa: E402
                    paid_visible, desplaz, contraste, mismo_color, color_token, tx_app, completar, solo_este)


async def caso(nueva):
    R = {}
    for k, reducir in (('a_movimiento', False), ('b_reducir', True)):
        ctx, pg, errs = await nueva(est=base(theme='dark'), reducir=reducir)
        cfg = {'demo': 'Préstamo', 'ref': 'Tarjeta BAC', 'paid': await tx_app(pg, 'paid_btn'), 'title': TX['es']['ct_debts3_t'], 'quieta': reducir}
        R[f'ok_control_{k}_oscuro'] = await pg.evaluate("()=>matchMedia('(prefers-color-scheme: dark)').matches")
        await ir(pg, 'debts')
        await a_lista(pg)
        cfg['rest'] = await reposo(pg, cfg['demo'], cfg['ref']) or 0
        await a_carrusel(pg)
        R[f'ok_control_{k}_abre'] = await como_funciona(pg)
        p = None
        if not reducir:
            sale, vuelve, A = await correr_atajo(pg, cfg, 2, observar=300)
            p = (A.get('cuadro_abierta') or {}).get('paid')
        else:
            await al_paso(pg, 2)
            await muestrear(pg, dict(cfg, ms=20000))
            await pg.click('#tourNext')
            sale = await esperar_que(pg, AHORA_JS, dict(cfg, que='atajo'))
            if sale:
                await pg.wait_for_timeout(600)
            fr = [z for z in await parar(pg) if z.get('t', -1) >= 0 and z.get('title') == cfg['title'] and z['cop'] >= 0.99]
            z = next((z for z in reversed(fr) if paid_visible(z) and (desplaz(z, cfg['rest']) or 0) >= 100), None)
            p = z['paid'] if z else None
        R[f'ok_{k}_paso_atajo_sale'] = bool(sale)
        if p:
            c = contraste(p['col'], p['bg'])
            R[f'info_{k}_paid'] = {'letra': p['col'], 'fondo': p['bg'], 'contraste': c, 'es_apricot_oscuro': mismo_color(p['bg'], await color_token(pg, '--apricot'), 3)}
            R[f'ok_{k}_contraste_paid_4_5'] = c is not None and c >= 4.5
        completar(R, [f'ok_{k}_contraste_paid_4_5'])
        R[f'errores_{k}'] = errs
        await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('y08-noche', caso)
