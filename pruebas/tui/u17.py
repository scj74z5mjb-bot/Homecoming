"""u17 · T8 E14 (decidido con lo recomendado, Wilmer 6 oct: «Lo marcado sin prisa va con lo recomendado … T8»): el aviso «Logro nuevo» espera a que
cierre la hoja; no tapa el texto de la hoja (en el video quedaba ~1,3 s encima del texto del calendario).
Escena: Hoy → «Ver los 3 pagos del mes» → «Ya pagué» de una fila → «Anotar el pago» (el primer pago trae un logro) → la hoja del mes queda abierta 6 s
(se mira #toast cada 100 ms) → se cierra → se mira 3,5 s más. Antes de pagar se espera a que pasen los avisos de los logros que ya tenía.
El aviso de «Pago registrado» no es parte de esto (sale como hoy).
Chromium con dedo y WebKit.
CONTROL: el pago trae un «Logro nuevo» que sale en algún momento (pasa con 1ab6204, donde sale con la hoja abierta).
Falla con 1ab6204: «Logro nuevo: …» sale con la hoja del mes abierta."""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _tui import *

TOAST = "()=>{const e=document.getElementById('toast');return e&&e.classList.contains('on')?e.textContent.trim():''}"


async def mirar(pg, ms):
    vistos = []
    t0 = time.time()
    while (time.time() - t0) * 1000 < ms:
        x = await pg.evaluate(TOAST)
        if x and (not vistos or vistos[-1][1] != x):
            vistos.append([int((time.time() - t0) * 1000), x])
        await pg.wait_for_timeout(100)
    return vistos


async def caso(nueva, motor):
    R = {}
    ctx, pg, errs = await nueva()
    await inyectar(pg, estado(tres_deudas()))
    await esperar(pg, 3500)   # los logros que ya tenía se anotan y su aviso pasa
    pre = (await pg.evaluate("I18N.es.ach_new")).split('{')[0].strip()   # «Logro nuevo:»
    await tocar(pg, '#view [data-action=month]', 700)
    await tocar(pg, '#sheet [data-action=pay]', 700)
    await tocar(pg, '#sheet [data-action=pay-confirm]', 0)
    con = await mirar(pg, 6000)   # crítica: 6 s y no 3,5: un aviso atrasado con un tiempo fijo (4–5 s) que no mira la hoja pasaba
    abierta = await hoja_abierta(pg)
    await cerrar_hoja(pg)
    sin = await mirar(pg, 3500)
    R['con_la_hoja'] = con; R['tras_cerrar'] = sin; R['hoja_abierta_durante'] = abierta
    logro_con = [x for x in con if x[1].startswith(pre)]
    logro_sin = [x for x in sin if x[1].startswith(pre)]
    R['ok_control_el_pago_trae_un_logro'] = bool(logro_con or logro_sin) and await pg.evaluate("()=>S.payments.length") == 1
    R['ok_precondicion_la_hoja_del_mes_seguia_abierta'] = abierta
    R['ok_logro_no_sale_con_la_hoja_abierta'] = abierta and not logro_con
    R['ok_logro_sale_al_cerrar'] = bool(logro_sin) and logro_sin[0][0] <= 3000
    R['errores'] = errs; await ctx.close()
    return R

if __name__ == '__main__':
    correr('u17', caso, motores=('chromium', 'webkit'))
