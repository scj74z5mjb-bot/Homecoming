"""u15 · 6l S 7 (SW_BRINCO; T5 lo incluye, después de 6): al cerrar una hoja abierta desde el recorrido, la página se queda donde estaba; el recorrido
sigue en el paso siguiente desde donde estás, sin subir arriba (plan-final §7 y tour/PROPUESTA.md 5: hoy startTour hace render() y scrollTo(0) y la
página pasa por arriba y vuelve a bajar).
Escena: recorrido de Hoy en el paso 2; se toca «Ya pagué» (lo iluminado) y la hoja del pago se cierra (a) sin pagar, tocando lo oscuro de arriba, o
(b) anotando el pago. Desde que se cierra, 2,5 s cuadro a cuadro: dónde queda #hoursCard en la pantalla (con el candado de T4c, scrollY puede ser 0:
se mide el contenido, no scrollY). Medida de plan-final: ningún cuadro con un salto de más de 60 px; y justo al cerrar, lo mismo que antes de tocar (±2 px).
A 390×664, 320×568 y 430×751 en Chromium con dedo; 390×664 en WebKit. Con SW_BRINCO=false vuelve a lo de antes (Chromium, 390×664).
CONTROL: la hoja del pago abre desde el recorrido; en (a) no se paga nada y en (b) queda un pago (pasa con 1ab6204).
Falla con 1ab6204: al volver el recorrido la página va arriba de golpe (salto de cientos de px en un cuadro)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _tui import *


async def escena(nueva, W, H, pagar, app=None, base=None):
    ctx, pg, errs = await nueva(W=W, H=H, app=app)
    await inyectar(pg, estado(tres_deudas()), base=base, app=app)
    await recorrido_hoy(pg); await esperar(pg, 800)
    await tocar(pg, '#tourNext', 1600)
    a = (await rect(pg, '#hoursCard'))['top']
    await tocar(pg, '#view [data-action=pay]', 800)
    abierta = await hoja_abierta(pg)
    await muestreo_ini(pg, '#hoursCard')
    if pagar:
        await tocar(pg, '#sheet [data-action=pay-confirm]', 0)
    else:
        await pg.click('#shade', position={'x': 100, 'y': 8}, force=True)
    await esperar(pg, 2500)
    M = await muestreo_fin(pg)
    xs = [m['obj'] for m in M if m['obj'] is not None]
    salto = max([abs(y - x) for x, y in zip(xs, xs[1:])], default=0)
    pagos = await pg.evaluate("()=>S.payments.length")
    out = dict(antes=a, primeros=xs[:3], salto_max=salto, paso=await tour_paso(pg), pagos=pagos)
    ctrl = abierta and pagos == (1 if pagar else 0)
    quieta = bool(xs) and abs(xs[0] - a) <= 2 and salto <= 60
    await ctx.close()
    return ctrl, quieta, out, errs


async def caso(nueva, motor):
    R = {}
    tams = [(390, 664), (320, 568), (430, 751)] if motor == 'chromium' else [(390, 664)]
    ctrls, malos = [], []
    for W, H in tams:
        for pagar in (False, True):
            k = f'{W}x{H}_{"anotando" if pagar else "sin_pagar"}'
            c, q, out, errs = await escena(nueva, W, H, pagar)
            R[k] = out; R['errores_' + k] = errs; ctrls.append(c)
            if not q: malos.append(k)
    R['ok_control_la_hoja_abre_y_paga_o_no'] = all(ctrls)
    R['ok_la_pagina_se_queda_donde_estaba'] = not malos
    R['donde_brinca'] = malos
    if motor == 'chromium':
        R['ok_SW_BRINCO_existe_en_true'] = interruptor('SW_BRINCO')
        copia = app_con('SW_BRINCO', False)
        if copia:
            c, q, out, errs = await escena(nueva, 390, 664, False, app=copia[0], base=copia[1])
            R['sw_false'] = out; R['errores_sw_false'] = errs
            R['ok_SW_BRINCO_false_vuelve_a_lo_de_antes'] = c and q is False
        else:
            R['ok_SW_BRINCO_false_vuelve_a_lo_de_antes'] = False
    return R

if __name__ == '__main__':
    correr('u15', caso, motores=('chromium', 'webkit'))
