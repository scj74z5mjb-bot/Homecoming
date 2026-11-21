"""t06-si-no · spec 6t.8 punto 4 («tocar «Sí» o «No» hace lo mismo que en la v7.70.3»): controles que pasan con las dos versiones.
  a) «tarjeta», «Sí, era todo» → un pago {t, 2026-10-28, ₡50,000, all: 1}, saldo ₡950,000, el aviso, ninguna hoja abierta, la pregunta no queda.
  b) «tarjeta», «No, me falta pagar» → un pago sin all, saldo ₡950,000, el aviso, ninguna hoja abierta; «Tu mes» Pagado ✓ −₡50,000 / Por pagar
     −₡50,000 (₡362,500).
  c) «pagos», «No» → vuelve a «Pagos de este mes» con «Faltan ₡25,000».
  d) «tarjeta», «Sí» y enseguida Escape → sigue siendo UN pago con all: 1 (cerrar después de elegir no agrega otro ni le quita la marca).
  e) cerrar la hoja «Ya pagué» (el formulario, antes de «Anotar el pago», con ₡50,000 escrito) tocando afuera y con Escape: no se guarda
     nada y no hay aviso (6t.8 habla solo de la pregunta; el formulario sigue como hoy).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7704 import (abrir_pregunta, revisar_como_no, boton_pregunta, esperar, guardado, registros, saldo, estado_pantalla, pagos_de, tx_app,  # noqa: E402
                    cerrar_hoja, ir, vaciar_aviso, ESC, SI, NO, HOY, solo_este)


async def tocar(pg, texto):
    ok = await boton_pregunta(pg, texto)
    if ok:
        await pg.click('[data-v7704="1"]'); await esperar(pg, 900)
    return ok


async def caso(nueva):
    R = {}
    E = ESC['tarjeta']
    # a) Sí
    k = 'a_si'
    ctx, pg, errs, est = await abrir_pregunta(R, k, nueva, 'tarjeta')
    R[f'ok_{k}_toca'] = R[f'ok_control_{k}_pregunta_sale'] and await tocar(pg, SI)
    P = await estado_pantalla(pg); g = await guardado(pg)
    R[f'info_{k}_despues'] = P; R[f'info_{k}_guardado'] = registros(g)
    R[f'ok_{k}_un_pago_con_marca'] = pagos_de(g) == [{'debt': 't', 'date': HOY.isoformat(), 'total': 50000, 'extra': None, 'all': 1}]
    R[f'ok_{k}_saldo'] = saldo(g, 't') == 950000
    pre = ((await tx_app(pg, 'pay_toast', hours='§')) or '§').split('§')[0].strip()
    R[f'ok_{k}_aviso'] = bool(P.get('aviso')) and P['aviso'].startswith(pre)
    R[f'ok_{k}_ninguna_hoja'] = not P.get('hoja_abierta') and not P.get('pregunta_en_pantalla')
    R[f'errores_{k}'] = errs
    await ctx.close()
    # b) y c) No: la misma revisión que los cierres (revisar_como_no compara «No» contra «No»: es el control de esa comparación)
    for k, esc in (('b_no_tarjeta', 'tarjeta'), ('c_no_pagos', 'pagos')):
        ctx, pg, errs, est = await abrir_pregunta(R, k, nueva, esc)
        R[f'ok_{k}_toca'] = R[f'ok_control_{k}_pregunta_sale'] and await tocar(pg, NO)
        await revisar_como_no(R, k, pg, nueva, esc, est)
        R[f'errores_{k}'] = errs
        await ctx.close()
    # d) Sí y enseguida Escape
    k = 'd_si_y_escape'
    ctx, pg, errs, est = await abrir_pregunta(R, k, nueva, 'tarjeta')
    if R[f'ok_control_{k}_pregunta_sale'] and await boton_pregunta(pg, SI):
        await pg.click('[data-v7704="1"]', no_wait_after=True)
        await pg.keyboard.press('Escape')
        await esperar(pg, 1200)
    g = await guardado(pg)
    R[f'info_{k}_guardado'] = registros(g)
    R[f'ok_{k}_un_pago_con_marca'] = pagos_de(g) == [{'debt': 't', 'date': HOY.isoformat(), 'total': 50000, 'extra': None, 'all': 1}]
    R[f'ok_{k}_saldo'] = saldo(g, 't') == 950000
    R[f'errores_{k}'] = errs
    await ctx.close()
    # e) cerrar el formulario de «Ya pagué» (sin pregunta todavía)
    for k, como in (('e_formulario_afuera', 'afuera'), ('e_formulario_escape', 'escape')):
        ctx, pg, errs = await nueva(est=E['est']())
        await ir(pg, 'today')
        ok = await pg.evaluate("(id)=>{const b=document.querySelector('#view .focus-card [data-action=pay][data-id=\"'+id+'\"]');if(!b)return false;b.click();return true}", 't')
        await esperar(pg, 500)
        ok = ok and await pg.locator('#pTotal').count() == 1
        R[f'ok_control_{k}_formulario'] = ok
        if ok:
            await pg.fill('#pTotal', '50000')
            await vaciar_aviso(pg)
            if como == 'afuera':
                await pg.click('#shade', position={'x': 100, 'y': 8})
            else:
                await pg.keyboard.press('Escape')
            await esperar(pg, 900)
            P = await estado_pantalla(pg); g = await guardado(pg)
            R[f'info_{k}_despues'] = P
            R[f'ok_{k}_nada_guardado'] = registros(g) == [] and saldo(g, 't') == 1000000
            # Puesta al día (12 nov) · spec 6br.2, v7.115 (B-1, K087): «Un logro a la vista se va siempre al abrir una hoja o una confirmación y vuelve
            # cuando no queda nada abierto». El estado gana «Tu plan armado» al cargar; con la v7.114 ese aviso se quedaba encima del formulario
            # (tenía menos de 300 ms) y se iba solo; con la v7.115 se va a la fila y vuelve al cerrar el formulario. Lo que se mide sigue igual:
            # cerrar el formulario sin anotar no deja NINGÚN aviso que no sea un logro (ni «Pago anotado…» ni otro).
            logro = await pg.evaluate("()=>t('ach_new',{name:'\u0001'}).split('\u0001')[0]")
            R[f'info_{k}_avisos_que_no_son_logro'] = [a for a in ([P.get('aviso')] + list(P.get('avisos', []))) if a and not (logro and a.startswith(logro))]
            R[f'ok_{k}_sin_aviso'] = bool(logro) and not R[f'info_{k}_avisos_que_no_son_logro']
            R[f'ok_{k}_se_cierra'] = not P.get('hoja_abierta')
        R[f'errores_{k}'] = errs
        await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t06-si-no', caso)
