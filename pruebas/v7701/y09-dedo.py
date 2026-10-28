"""y09-dedo · spec 6s.2 («un dedo de verdad sobre la fila corta la demo y el deslizar funciona») y 6s.4 («el «Ya pagué» de verdad sigue
funcionando durante el paso: abre la hoja de siempre y el pago se anota solo si la persona lo guarda»).

Qué mide (390 × 844, con movimiento, pantalla táctil; el dedo son eventos táctiles de Chromium por CDP, que dan touch* y pointer*):
  a) con la demo a medio camino (fila corrida ≥ 30 px), un dedo apoya en la fila y la desliza 150 px a la izquierda: desde 300 ms después de
     soltar y por 3,5 s (cuando la demo ya habría vuelto sola), el círculo no está y la fila queda abierta ≥ 100 px con «Ya pagué» a la vista,
     sin hoja. Lectura de «corta la demo»: el círculo se va y la fila queda donde la deja el dedo;
  b) control (pasa también con la v7.70): fuera del recorrido, en la lista, el mismo dedo abre la fila (así se sabe que el dedo de la prueba
     desliza de verdad);
  c) en el paso, ya terminada la demo: el dedo abre la fila, se toca «Ya pagué» (toque táctil): se abre una hoja (la del pago, con el nombre de
     la deuda); se cierra tocando lo oscuro sin guardar: los pagos guardados no cambian.
Con la v7.70: a y c fallan (no hay atajo); b pasa.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7701 import (TX, AHORA_JS, base, ir, a_lista, a_carrusel, reposo, como_funciona, al_paso, muestrear, parar, esperar_que, esperar_fila, foto,  # noqa: E402
                    deslizar_fila, desplaz, paid_visible, cerrado, guardado, tx_app, completar, solo_este)


async def al_atajo(pg, cfg):
    await al_paso(pg, 2)
    await muestrear(pg, dict(cfg, ms=25000))
    await pg.click('#tourNext')
    return await esperar_que(pg, AHORA_JS, dict(cfg, que='atajo'))


async def preparar(nueva):
    ctx, pg, errs = await nueva(est=base())
    cfg = {'demo': 'Préstamo', 'ref': 'Tarjeta BAC', 'paid': await tx_app(pg, 'paid_btn'), 'title': TX['es']['ct_debts3_t']}
    await ir(pg, 'debts')
    await a_lista(pg)
    cfg['rest'] = await reposo(pg, cfg['demo'], cfg['ref']) or 0
    await a_carrusel(pg)
    return ctx, pg, errs, cfg


async def caso(nueva):
    R = {}
    # a) el dedo corta la demo
    ctx, pg, errs, cfg = await preparar(nueva)
    R['ok_control_a_abre'] = await como_funciona(pg)
    sale = await al_atajo(pg, cfg)
    R['ok_a_paso_atajo_sale'] = sale
    if sale:
        R['ok_a_demo_a_medio_camino'] = await esperar_que(pg, AHORA_JS, dict(cfg, que='abierta', min=30))
        t_suelta = None
        if R['ok_a_demo_a_medio_camino']:
            await deslizar_fila(pg, cfg, -150)
            t_suelta = await pg.evaluate("()=>document.timeline.currentTime-window.__m7701.t0")
            await pg.wait_for_timeout(3800)   # ventana fija: la demo, si no se cortó, habría vuelto la fila sola (6s.2: 2,5–3,2 s)
        fr = [z for z in await parar(pg) if z.get('t', -1) >= 0]
        if t_suelta is not None:
            P = [z for z in fr if z['t'] >= t_suelta + 300]
            offs = [desplaz(z, cfg['rest']) for z in P]
            R['info_a'] = {'cuadros': len(P), 'off_min': min([o for o in offs if o is not None] or [None]), 'con_circulo': sum(1 for z in P if z['dots'])}
            R['ok_a_dedo_corta_la_demo'] = bool(P) and not any(z['dots'] for z in P)
            R['ok_a_deslizar_funciona'] = bool(P) and all(o is not None and o >= 100 for o in offs) and all(paid_visible(z) for z in P) and (P[-1]['t'] - P[0]['t']) >= 3000
            R['ok_a_sin_hoja'] = not any(z['hoja'] or z['conf'] for z in fr)
    else:
        await parar(pg)
    completar(R, ['ok_a_demo_a_medio_camino', 'ok_a_dedo_corta_la_demo', 'ok_a_deslizar_funciona', 'ok_a_sin_hoja'])
    R['errores_a'] = errs
    await ctx.close()

    # b) control: el dedo de la prueba abre una fila fuera del recorrido
    ctx, pg, errs, cfg = await preparar(nueva)
    await a_lista(pg)
    await deslizar_fila(pg, cfg, -150)
    R['ok_control_b_el_dedo_abre_la_fila'] = await esperar_fila(pg, cfg, 'abierta')
    R['errores_b'] = errs
    await ctx.close()

    # c) «Ya pagué» de verdad durante el paso
    ctx, pg, errs, cfg = await preparar(nueva)
    R['ok_control_c_abre'] = await como_funciona(pg)
    antes = await guardado(pg)
    sale = await al_atajo(pg, cfg)
    R['ok_c_paso_atajo_sale'] = sale
    if sale:
        R['ok_c_demo_termina'] = await esperar_que(pg, AHORA_JS, dict(cfg, que='vuelta', min=30))
        await parar(pg)
        await deslizar_fila(pg, cfg, -150)
        R['ok_c_el_dedo_abre_la_fila_en_el_paso'] = await esperar_fila(pg, cfg, 'abierta')
        z = await foto(pg, cfg)
        if z.get('paid') and R['ok_c_el_dedo_abre_la_fila_en_el_paso']:
            r = z['paid']['r']
            # una pausa de persona entre deslizar y tocar: en Chromium, un toque pegado al final de un deslizamiento solo frena el gesto y no da
            # «click» (comprobado con la v7.70 y un toque a los 0 y a los 600 ms). No es algo de la app: es la herramienta del dedo.
            await pg.wait_for_timeout(600)
            await pg.touchscreen.tap((r[0] + r[2]) / 2, (r[1] + r[3]) / 2)
            R['ok_c_paid_abre_una_hoja'] = await esperar_que(pg, "()=>{const s=document.getElementById('sheet');return !!s&&s.classList.contains('open')}")
            txt = await pg.evaluate("()=>{const s=document.getElementById('sheet');return s?s.innerText:''}")
            R['ok_c_es_la_hoja_del_pago_de_esa_deuda'] = 'Préstamo' in txt and cfg['paid'].lower() not in ('',) and bool(await pg.evaluate("()=>!!document.querySelector('#sheet input')"))
            R['info_c_hoja'] = txt[:160]
            if R['ok_c_paid_abre_una_hoja']:
                await pg.click('#shade', position={'x': 100, 'y': 8})
            R['ok_control_c_hoja_se_cierra'] = await esperar_que(pg, "()=>{const s=document.getElementById('sheet');return !s||!s.classList.contains('open')}")
            await pg.wait_for_timeout(400)
            despues = await guardado(pg)
            R['ok_c_no_anota_sin_guardar'] = (antes or {}).get('payments') == (despues or {}).get('payments')
    else:
        await parar(pg)
    completar(R, ['ok_c_demo_termina', 'ok_c_el_dedo_abre_la_fila_en_el_paso', 'ok_c_paid_abre_una_hoja', 'ok_c_es_la_hoja_del_pago_de_esa_deuda', 'ok_c_no_anota_sin_guardar'])
    R['errores_c'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('y09-dedo', caso)
