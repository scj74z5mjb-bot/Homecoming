"""B-1 (fila K087) · un logro nunca se queda encima de una hoja (spec 6bq.3 y 6br.2).

Estado: el de M-2 (Visa vence el 5, noviembre pagado el 5 nov, día de pago 30; el 30 nov se adelanta diciembre desde «¿Ya pagaste?» › «Sí»).
El 1 dic, al abrir, sale «Logro nuevo: Dos meses al día» (4 s). 320 × 568.
  mismo_instante  · en cuanto el logro aparece se abre una hoja («Pagos de este mes», shMonth) en el mismo tick. A los 300 ms el aviso del logro no está
                    encendido mientras la hoja sigue abierta; al cerrar la hoja el logro vuelve (sale otra vez antes de 3 s). Falla con 43566bf3 (el logro tiene
                    menos de 300 ms y se queda).
  ruta_informe    · la ruta del informe: con el logro a la vista se abre una hoja (se va a la fila), se cierra, y 380 ms después (achFlush lo saca a los
                    350 ms) se abre otra hoja («Historial de pagos», shPays). Durante 1,5 s con esa hoja abierta, el logro nunca está encendido. Al cerrar, vuelve.
                    Falla con 43566bf3.
  ctrl_misma_accion · CONTROL (6bq.3, «uno de la misma acción»): un aviso que no es logro, puesto en el mismo tick en que se abre una hoja, se queda.
                    Pasa con las dos; falla con un mutante que quita los 300 ms para todos los avisos.
Usa assert (correr_casos). Reloj fijo. Solo Chromium; no comprobado en iPhone.
"""
import asyncio, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'v7114', 'p006'))
from _p006 import *  # noqa: F401,F403
from m2_logro_adelanto import para_diciembre, adelantar  # noqa: E402

W, H = 320, 568

ESTADO_AVISO = """()=>{const e=document.getElementById('toast');return {on:e.classList.contains('on'),ach:!!e._ach,txt:(e.textContent||'').trim(),
 hoja:sheetOpen()}}"""


async def preparar_1dic(nueva):
    ctx, pg, errs = await abrir(nueva, para_diciembre(), '2026-11-30', W=W, H=H)
    R = {}
    if not await adelantar(pg, R):
        return ctx, pg, errs, R, False
    await pg.clock.set_system_time(reloj('2026-12-01'))
    await pg.reload()
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await cerrar_recorrido(pg)
    ok = await pg.wait_for_function("()=>{const e=document.getElementById('toast');return e.classList.contains('on')&&!!e._ach}", timeout=8000)
    R['ok_sale_el_logro'] = bool(ok)
    return ctx, pg, errs, R, True


async def vuelve(pg, ms=3500):
    """True si el logro sale otra vez (encendido, sin hoja) antes de `ms`."""
    try:
        await pg.wait_for_function("()=>{const e=document.getElementById('toast');return e.classList.contains('on')&&!!e._ach&&!sheetOpen()}", timeout=ms)
        return True
    except Exception:
        return False


async def mismo_instante(nueva):
    ctx, pg, errs, R, ok = await preparar_1dic(nueva)
    if not ok:
        await ctx.close(); return R
    # el logro acaba de salir (menos de 300 ms): abrir la hoja en el mismo tick
    edad = await pg.evaluate("()=>{const e=document.getElementById('toast');const a=Date.now()-e._at;shMonth();return a}")
    R['info_edad_del_logro_ms'] = edad
    R['ok_logro_de_menos_de_300_ms'] = edad < 300
    await pg.wait_for_timeout(300)
    a = await pg.evaluate(ESTADO_AVISO)
    R['info_con_hoja'] = a
    R['ok_hoja_abierta'] = a['hoja']
    R['ok_logro_no_encima_de_la_hoja'] = not (a['on'] and a['ach'])
    await cerrar(pg)
    R['ok_vuelve_al_cerrar'] = await vuelve(pg)
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def ruta_informe(nueva):
    ctx, pg, errs, R, ok = await preparar_1dic(nueva)
    if not ok:
        await ctx.close(); return R
    await pg.wait_for_timeout(450)                     # el logro ya tiene más de 300 ms: al abrir la hoja se va a la fila
    await pg.evaluate("()=>shMonth()")
    await pg.wait_for_timeout(600)
    # cerrar y abrir otra hoja 380 ms después, en la página (achFlush lo saca a los 350 ms)
    await pg.evaluate("()=>new Promise(r=>{closeSheet(true);setTimeout(()=>{shPays();r()},380)})")
    vistos = []
    for _ in range(15):
        a = await pg.evaluate(ESTADO_AVISO)
        vistos.append(a)
        await pg.wait_for_timeout(100)
    R['info_vistos'] = vistos[:4]
    R['ok_hoja_abierta'] = all(v['hoja'] for v in vistos)
    R['ok_logro_nunca_encima_de_la_hoja'] = not any(v['on'] and v['ach'] for v in vistos)
    await cerrar(pg)
    R['ok_vuelve_al_cerrar'] = await vuelve(pg)
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def ctrl_misma_accion(nueva):
    """CONTROL de la excepción de 6bq.3: un aviso que no es logro y se pone en el mismo tick en que se abre la hoja se queda a la vista
    (con un mutante que quita los 300 ms para todos, falla)."""
    ctx, pg, errs = await abrir(nueva, para_diciembre(), '2026-12-03', W=W, H=H)
    R = {}
    a = await pg.evaluate("()=>{toast(t('undo_done'));shMonth();return 0}")
    await pg.wait_for_timeout(300)
    a = await pg.evaluate(ESTADO_AVISO)
    R['info'] = a
    R['ok_hoja_abierta'] = a['hoja']
    R['ok_aviso_de_la_misma_accion_a_la_vista'] = a['on'] and not a['ach'] and bool(a['txt'])
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


CASOS = [('mismo_instante', mismo_instante), ('ruta_informe', ruta_informe), ('ctrl_misma_accion', ctrl_misma_accion)]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'b1_logro_hoja'))
