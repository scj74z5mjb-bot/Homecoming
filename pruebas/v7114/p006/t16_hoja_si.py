"""t16 · la hoja de «Sí» (6bo.6 reglas 1 a 3, 7 y 8; cifras 4 y 5; 6bo.7 reglas 1 y 6). Complementa 6bo.13 puntos 7 y 9.

Estado: día de pago 30, hoy 30 oct. Agua (cuotas, día 31) con lo de octubre YA pagado hoy (55,000) y dentro de la ventana (31 oct), más el Préstamo, la Visa y el Carro con sus filas de noviembre.
  titulo_y_cifras   · la hoja se llama «Pagos hasta el {date}» con {date} = el día antes del siguiente día de pago (29 nov); arriba «Por pagar» y «Pagaste»; «Por pagar» = la suma de lo que
                      muestran las filas sin pagar (cada una como `money()`), «Pagaste» = la suma de lo anotado a las filas de la ventana; juntas dan el total de las filas (como `mpSplit`);
                      al anotar una fila, «Por pagar» baja y «Pagaste» sube exactamente lo anotado.
  pago_con_mes      · cada «Ya pagué» de una fila de noviembre guarda `mes: '2026-11'` y la fecha de hoy; si en la hoja de «Ya pagué» se cambia la fecha, manda el mes de la fila: el pago queda con
                      la fecha elegida y `mes` = 2026-11, y los intereses y la póliza que trae la hoja NO cambian al cambiar la fecha (siguen siendo los de ese mes).
  pagaste_todo      · «¿Pagaste todo?» (6t.4) funciona en una fila del mes siguiente: un pago a medias (sobre el mínimo) abre la pregunta; «Sí, era todo» guarda `all: 1` y `mes`; la fila queda pagada.
  por_fecha         · lo que sigue por la fecha, como hoy (6bo.7 regla 6): el historial de pagos lista el adelanto con la fecha del 30 oct, y «Madrugador» no se gana con un pago adelantado el 30.
  deshacer          · «Deshacer» el último pago (6bo.6 regla 8) lo quita, devuelve el saldo y la fila vuelve a salir sin pagar.
Mutantes: «Por pagar» sin las filas pagadas / «Pagaste» sin lo anotado antes; la fecha cambiada manda el mes (el pago queda con `mes` del mes de la fecha elegida); `payInt` con el mes de la fecha del campo
(los intereses cambian con la fecha); «Pagaste todo» sin `mes`; el historial agrupa por `mes` (debe agrupar por fecha).
"""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _p006 import *  # noqa: F401,F403


def estado():
    d = D3() + [deuda('a', 'Agua', 'cuotas', 60000, 6000, 31, apr=0, n=10)]
    pagos = [pago_mes('o1', 'p', '2026-10-10'), pago_mes('o2', 'v', '2026-10-20'), pago_mes('o3', 'c', '2026-10-25'), pago_mes('o4', 'a', '2026-10-30', 55000)]
    return est(d, pagos, payday=30, budget=260000)


def cifras(hero):
    """«Por pagar ₡X» y «Pagaste ₡Y» del titular: los dos montos en el orden en que están."""
    m = re.findall(r'[₡$]\s?[\d,]+(?:\.\d+)?', hero or '')
    return [monto(x) for x in m[:2]]


async def titulo_y_cifras(nueva):
    ctx, pg, errs = await abrir(nueva, estado(), '2026-10-30')
    R = {}
    Rv, c, forma, t = await verificar(pg, None, 'a_', nudge={})
    R.update(Rv)
    h = await tocar_si(pg)
    R['ok_hoja_abre'] = bool(h)
    if not h:
        await ctx.close(); return R
    R['ok_titulo_con_la_fecha'] = h['title'] == f'Pagos hasta el {dm(REF.hasta_el(c))}' == 'Pagos hasta el 29 de noviembre'
    pp, pg_ = cifras(h['hero'])
    pend = [(r['amt']) for r in h['rows'] if not r['done']]
    hechas = [(r['amt']) for r in h['rows'] if r['done']]
    esp_pp, esp_pg = REF.por_pagar_y_pagaste([(r['amt'], r['done']) for r in h['rows']])
    R['ok_por_pagar_es_la_suma_de_las_filas_sin_pagar'] = pp == esp_pp
    R['ok_pagaste_es_la_suma_de_lo_anotado'] = pg_ == esp_pg
    R['ok_hay_una_fila_pagada_en_la_ventana'] = len(hechas) == 1 and esp_pg == 55000
    R['ok_juntas_dan_el_total_de_las_filas'] = esp_pp + esp_pg == sum(round(monto(r['amt'])) for r in h['rows'])
    R['info_hero'] = h['hero']
    # anotar una fila: «Por pagar» baja y «Pagaste» sube exactamente lo anotado
    primera = [r for r in h['rows'] if not r['done']][0]
    await anotar_en_hoja_abierta(pg, tope=1)
    h2 = await hoja(pg)
    pp2, pg2 = cifras((h2 or {}).get('hero'))
    s = await estado_app(pg)
    ultimo = [p for p in s['payments'] if p.get('mes')]
    anotado = round(sum(p['total'] for p in ultimo))
    R['ok_al_anotar_baja_por_pagar_y_sube_pagaste'] = bool(h2) and pp - pp2 == round(monto(primera['amt'])) and pg2 - pg_ == anotado == round(monto(primera['amt']))
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def pago_con_mes(nueva):
    ctx, pg, errs = await abrir(nueva, estado(), '2026-10-30')
    R = {}
    h = await tocar_si(pg)
    if not h:
        R['ok_hoja_abre'] = False; await ctx.close(); return R
    # la fila del Préstamo (fila de noviembre): se abre «Ya pagué» y se cambia la fecha al 15 oct
    await pg.locator('#sheet .mp-row[data-id="p"][data-mes="2026-11"] .mp-pick').first.click(force=True); await esperar(pg, 300)
    await pg.locator('#sheet #mpPay').first.click(); await esperar(pg, 500)
    c0 = await campos_ya_pague(pg)
    # «Cambiar intereses o fecha» está cerrado: se abre
    det = pg.locator('#sheet details.yp-more summary')
    if await det.count():
        await det.first.click(); await esperar(pg, 300)
    await pg.evaluate("()=>{const e=document.getElementById('pDate');e.value='2026-10-15';e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))}")
    await esperar(pg, 400)
    c1 = await campos_ya_pague(pg)
    R['ok_la_fecha_cambia_y_los_intereses_no'] = c1['fecha'] == '2026-10-15' and (c0['interes'], c0['poliza'], c0['total']) == (c1['interes'], c1['poliza'], c1['total'])
    R['info_campos'] = [c0, c1]
    await pg.locator('#sheet [data-action=pay-confirm]').first.click(); await esperar(pg, 900)
    si = pg.locator('#sheet [data-action=pay-all][data-v="1"]')
    if await si.count():
        await si.first.click(); await esperar(pg, 800)
    s = await estado_app(pg)
    nuevos = [p for p in s['payments'] if p['debt'] == 'p' and p['id'] not in ('o1',)]
    R['ok_un_pago_nuevo_del_prestamo'] = len(nuevos) == 1
    if nuevos:
        R['ok_fecha_elegida_y_mes_de_la_fila'] = nuevos[0]['date'] == '2026-10-15' and nuevos[0].get('mes') == '2026-11'
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def pagaste_todo(nueva):
    ctx, pg, errs = await abrir(nueva, estado(), '2026-10-30')
    R = {}
    h = await tocar_si(pg)
    if not h:
        R['ok_hoja_abre'] = False; await ctx.close(); return R
    await pg.locator('#sheet .mp-row[data-id="v"][data-mes="2026-11"] .mp-pick').first.click(force=True); await esperar(pg, 300)
    await pg.locator('#sheet #mpPay').first.click(); await esperar(pg, 500)
    # un pago a medias, sobre el mínimo de la Visa (25,000): 30,000 de lo que pide la fila
    await pg.fill('#pTotal', '30000'); await esperar(pg, 300)
    await pg.locator('#sheet [data-action=pay-confirm]').first.click(); await esperar(pg, 800)
    q = await pg.evaluate("()=>{const e=document.querySelector('#sheet [data-action=pay-all]');return !!e}")
    R['ok_sale_la_pregunta_pagaste_todo'] = bool(q)
    if q:
        await pg.locator('#sheet [data-action=pay-all][data-v="1"]').first.click(); await esperar(pg, 900)
    s = await estado_app(pg)
    p = [x for x in s['payments'] if x['debt'] == 'v' and x['id'] != 'o2']
    R['ok_guarda_all_y_mes'] = len(p) == 1 and p[0].get('all') == 1 and p[0].get('mes') == '2026-11'
    h2 = await hoja(pg)
    fila = [r for r in (h2 or {}).get('rows', []) if r['id'] == 'v' and r['mes'] == '2026-11']
    R['ok_la_fila_queda_pagada'] = bool(fila) and fila[0]['done']
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def por_fecha(nueva):
    ctx, pg, errs = await abrir(nueva, estado(), '2026-10-30')
    R = {}
    h = await tocar_si(pg)
    if not h:
        R['ok_hoja_abre'] = False; await ctx.close(); return R
    await anotar_en_hoja_abierta(pg)
    await cerrar(pg); await cerrar(pg)
    s = await estado_app(pg)
    R['ok_los_adelantados_llevan_fecha_30_oct'] = all(p['date'] == '2026-10-30' for p in s['payments'] if p.get('mes'))
    # el historial lista por fecha: los adelantados salen en octubre
    await ir(pg, 'progress'); await esperar(pg, 600)
    ab = pg.locator('#view [data-action=pays]')
    if await ab.count():
        await ab.first.click(); await esperar(pg, 600)
    txt = await pg.evaluate("()=>{const s=document.getElementById('sheet');return s?s.innerText.replace(/[\\u00a0\\u202f]/g,' '):''}")
    R['ok_historial_por_fecha_no_dice_noviembre'] = bool(txt) and 'noviembre' not in txt.lower() and 'octubre' in txt.lower()
    await cerrar(pg)
    logros = await pg.evaluate("()=>ACH.filter(a=>{try{return a.done()}catch(e){return false}}).map(a=>a.id)")
    R['ok_madrugador_no_se_gana_con_un_adelanto_del_30'] = 's_early' not in logros
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def deshacer(nueva):
    ctx, pg, errs = await abrir(nueva, estado(), '2026-10-30')
    R = {}
    antes = await estado_app(pg)
    h = await tocar_si(pg)
    if not h:
        R['ok_hoja_abre'] = False; await ctx.close(); return R
    await anotar_en_hoja_abierta(pg, tope=1)
    await cerrar(pg); await cerrar(pg)
    s = await estado_app(pg)
    R['ok_se_anoto_uno'] = len(s['payments']) == len(antes['payments']) + 1
    # «Deshacer el último pago» (lo que ya existe): Progreso → Historial de pagos → «Deshacer el último pago» → confirmar
    await ir(pg, 'progress'); await esperar(pg, 600)
    ab = pg.locator('#view [data-action=pays]')
    if await ab.count():
        await ab.first.click(); await esperar(pg, 600)
    und = pg.locator('#sheet [data-action=undo-pay]')
    R['ok_hay_deshacer'] = await und.count() > 0
    if await und.count():
        await und.first.click(); await esperar(pg, 600)
        yes = pg.locator('[data-action=confirm-yes]')
        if await yes.count() and await yes.first.is_visible():
            await yes.first.click(); await esperar(pg, 800)
    s2 = await estado_app(pg)
    R['ok_deshacer_quita_el_pago_y_devuelve_el_saldo'] = len(s2['payments']) == len(antes['payments']) and {d['id']: d['balance'] for d in s2['debts']} == {d['id']: d['balance'] for d in antes['debts']}
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


CASOS = [('titulo_y_cifras', titulo_y_cifras), ('pago_con_mes', pago_con_mes), ('pagaste_todo', pagaste_todo), ('por_fecha', por_fecha), ('deshacer', deshacer)]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 't16_hoja_si'))
