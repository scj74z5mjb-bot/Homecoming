"""q03 · 6m.1 f (1 a 4): lo que abre cada cajita de Hoy.

Qué mide (390 en español, 375 en inglés y 320 en español, de día), tocando la cajita entera (su botón) desde Hoy:
  1. Horas (eb_hours): abre la hoja «Lo que debés, deuda por deuda» (su título es tot_title). Sin deudas con saldo no abre nada (no se abre
     ninguna hoja y la pestaña sigue en Hoy).
  2. Hasta tu día de pago (eb_until): con lo básico, lleva a Tu plata y deja «Tu mes» (mn_month) a la vista; sin lo básico, abre la hoja de lo
     básico (título st_ess_t).
  3. Ahorro de emergencia (eb_fund): desde la v7.83.1 (spec 6z.7) lleva a Progreso, sin hoja, con el borde de arriba de la tarjeta #fundProg
     dentro de la pantalla (antes abría «Entradas y salidas», título fl_h).
  4. Cuánto del camino llevás (eb_way): abre su hoja (título eb_way).
v7.114 · spec 6bq.5b 2 (M2, Wilmer 11 nov 04:47:55Z): Hoy lleva 2 cajitas; la 3 (ahorro) y la 4 («Se va primero» o «Tu camino») se quitaron. Se
siguen midiendo la 1 y la 2, y se pide que la 3 y la 4 no estén en Hoy (con la v7.113 falla: están y se pueden tocar).
Control: antes de cada toque Hoy está a la vista y sin hoja; la cajita se encuentra (si no, ok_*_esta_* falla: con la v7.63 no hay cajitas
de ahorro ni del camino, y las de horas y «Hasta…» son tarjetas cuyo toque no abre nada).

Supuestos (el spec no los fija):
  - «Lleva a Tu plata» = la pestaña de Tu plata queda elegida (.tabs [data-tab=savings] con aria-current o clase «on») y el título «Tu mes»
    termina dentro de la pantalla.
  - El título de una hoja es su primer h1, h2 o h3.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v764 import EST, a_pestana, abierta, cajitas_hoy, cerrar_hoja, deuda, esperar, js, solo_este, t, titulo_hoja, tocar_cajita  # noqa: E402


async def pestana(pg):
    return await pg.evaluate("()=>{const b=document.querySelector('.tabs [aria-current=page],.tabs .tab.on');return b?b.dataset.tab:null}")


async def tocar(pg, R, k, clave):
    await a_pestana(pg, 'today')
    R[f'ok_control_{k}_hoy_sin_hoja'] = (await pestana(pg)) == 'today' and not await abierta(pg)
    ok = await tocar_cajita(pg, clave)
    R[f'ok_{k}_esta_{clave}'] = ok
    return ok


async def caso(nueva):
    R = {}
    for W, H, lang in ((390, 844, 'es'), (375, 667, 'en'), (320, 568, 'es')):
        k0 = f'{W}_{lang}'
        # 20 nov (spec 6v8.45, sin PRO): con «¿Te pagan el 30?» contestada (diaOk, como deja la bienvenida desde la v7.114). Con el PRO prendido para todos,
        # el día 30 sin diaOk saca esa pregunta arriba de Tu plata (6bo.8 b.1) y «Tu mes» baja de la pantalla a 375×667 y 320×568.
        ctx, pg, errs = await nueva(W=W, H=H, est=EST(lang=lang, diaOk=True))
        if await tocar(pg, R, k0 + '_horas', 'eb_hours'):
            R[f'ok_{k0}_horas_abre_deuda_por_deuda'] = await abierta(pg) and (await titulo_hoja(pg)) == await t(pg, 'tot_title')
            R[f'info_{k0}_horas_titulo'] = await titulo_hoja(pg)
        await cerrar_hoja(pg)
        if await tocar(pg, R, k0 + '_hasta', 'eb_until'):
            await esperar(pg, 600)
            mes = await pg.evaluate(js("const L=busca(view(),arg,'igual');if(!L.length)return null;const r=L[0].getBoundingClientRect();return [r.top,r.bottom,innerHeight]"), await t(pg, 'mn_month'))
            R[f'info_{k0}_hasta_tu_mes'] = mes
            R[f'ok_{k0}_hasta_lleva_a_tu_mes'] = (await pestana(pg)) == 'savings' and not await abierta(pg) and bool(mes) and mes[0] >= 0 and mes[1] <= mes[2]
        # v7.114 · spec 6bq.5b 2: «Ahorro de emergencia» y «Se va primero» (o «Tu camino») ya no son cajitas de Hoy: no hay qué tocar
        await a_pestana(pg, 'today')
        cj = await cajitas_hoy(pg)
        R[f'ok_control_{k0}_siguen_las_dos'] = bool(cj.get('eb_hours')) and bool(cj.get('eb_until'))
        R[f'ok_{k0}_sin_cajita_de_ahorro_ni_se_va_primero'] = all(cj.get(x) is None for x in ('eb_fund', 'hoy_first', 'eb_way'))
        R[f'errores_{k0}'] = errs; await ctx.close()
        # sin lo básico, «Hasta tu día de pago» abre la hoja de lo básico
        k = f'{k0}_sin_lo_basico'
        ctx, pg, errs = await nueva(W=W, H=H, est=EST(lang=lang, essentials=0))
        if await tocar(pg, R, k, 'eb_until'):
            R[f'ok_{k}_abre_lo_basico'] = await abierta(pg) and (await titulo_hoja(pg)) == await t(pg, 'st_ess_t')
        R[f'errores_{k}'] = errs; await ctx.close()
        # sin deudas con saldo, la de horas no abre nada
        k = f'{k0}_sin_saldo'
        ctx, pg, errs = await nueva(W=W, H=H, est=EST(lang=lang, debts=[deuda('a', 'Tarjeta BAC', 'card', 0, 15000, 5, apr=36)]))
        if await tocar(pg, R, k, 'eb_hours'):
            R[f'ok_{k}_horas_no_abre_nada'] = not await abierta(pg) and (await pestana(pg)) == 'today'
        await cerrar_hoja(pg)
        R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('q03', caso)
