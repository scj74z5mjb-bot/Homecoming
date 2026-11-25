"""t19 · 6bo.7 reglas 8 (b y c), 9 y la tabla (`goneOf`) · 6bo.13 puntos 18, 19 y 23 · lo que pasa DESPUÉS de anotar un adelanto el 30 oct.
(El punto 22, «¿Pagaste todo?» en una fila de noviembre con el mes de la fila, ya lo cubre `t16` `pagaste_todo`: sale la pregunta, «Sí, era todo» guarda `all` y `mes` y deja la fila pagada.)

  extra_a_la_misma_deuda (18, condición b) · el 30 oct, «Sí» y se anota la fila de noviembre del Préstamo; el 31 oct «Me cayó plata extra» a la misma deuda; el 1 nov: la fila de noviembre del
        Préstamo sale pagada, «Por pagar» no la suma (nada se pide dos veces) y el interés del adelanto (`interest` del pago) es el que se anotó el 30 (no se vuelve a calcular). Mutante:
        `payInt` que recalcula el interés del adelanto con el extra (el `interest` cambia) o que el 1 la fila vuelva a pedirse.
  cambio_de_meta (19, condición c; el ejemplo de 6bo.7 regla 8 c) · bola de nieve, tasas en 0 %, pago al mes ₡16,000; A debe ₡95,000 (mínimo ₡5,000) y ya pagó octubre; B debe ₡103,000 (mínimo
        ₡10,000) y no ha pagado octubre (vence el 31). El 30 oct la tarjeta trae la fila de noviembre de A en ₡5,000 (B paga → la meta es B).
        · `b_no_paga`: se anota solo el adelanto de A. El día del adelanto «Terminás», la fecha quieta y los meses no se mueven (regla 9). B no paga octubre. El 1 nov, antes de cualquier otro pago,
          la fila de A dice ₡1,000 (lo que falta) y no está pagada; la de B dice ₡10,000.
        · `b_paga`: se anota el adelanto de A y la fila de octubre de B. El 1 nov la fila de A está pagada y la de B dice ₡11,000.
        Mutante: la guarda de `monthEnd` por la fecha (el día del adelanto «Terminás» se mueve; `plan` antes ≠ después).
  deuda_quitada (23, `goneOf`) · se anota el adelanto de noviembre de una deuda el 30 oct y se quita la deuda el 31; el 1 nov su fila de noviembre sale pagada con el día 30 y «Por pagar» y «Pagaste»
        son los mismos que si no se hubiera quitado. Mutante: `goneOf` por la fecha (la fila no sale pagada el 1 nov).
"""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _p006 import *  # noqa: F401,F403


def cifras(hero):
    m = re.findall(r'[₡$]\s?[\d,]+(?:\.\d+)?', hero or '')
    return [monto(x) for x in m[:2]]


async def anotar_fila(pg, id_, mes):
    """Anota con «Ya pagué» (hoja sin tocar) la fila `id_` del mes `mes` de la hoja abierta."""
    await pg.locator(f'#sheet .mp-row[data-id="{id_}"][data-mes="{mes}"] .mp-pick').first.click(force=True); await esperar(pg, 300)
    await pg.locator('#sheet #mpPay').first.click(); await esperar(pg, 500)
    await pg.locator('#sheet [data-action=pay-confirm]').first.click(); await esperar(pg, 900)
    si = pg.locator('#sheet [data-action=pay-all][data-v="1"]')
    if await si.count():
        await si.first.click(); await esperar(pg, 800)


async def fila_de(pg, id_):
    h = await abrir_mes(pg)
    f = [r for r in (h or {}).get('rows', []) if r['id'] == id_]
    return (f[0] if f else None), h


async def extra_a(pg, id_, monto_):
    await pg.evaluate("()=>shExtra()"); await esperar(pg, 400)
    await pg.evaluate("(i)=>{const e=document.getElementById('xDebt');e.value=i;e.dispatchEvent(new Event('change',{bubbles:true}))}", id_)
    await pg.fill('#xAmt', str(monto_)); await esperar(pg, 400)
  # 6v8.78 (P210): la pregunta «¿De dónde salió?» sale siempre; sin contestar no guarda. «De otro lado» es lo que hacía antes
    if await pg.locator('#xFromSeg [data-v=otro]').is_visible(): await pg.click('#xFromSeg [data-v=otro]'); await esperar(pg, 200)
    await pg.locator('#sheet [data-action=extra-confirm]').first.click(); await esperar(pg, 900)
    await cerrar(pg)


async def extra_a_la_misma_deuda(nueva):
    d = D3()
    pagos = [pago_mes('o1', 'p', '2026-10-10'), pago_mes('o2', 'v', '2026-10-20'), pago_mes('o3', 'c', '2026-10-25')]
    ctx, pg, errs = await abrir(nueva, est(d, pagos, payday=30, budget=260000), '2026-10-30')
    R = {}
    h = await tocar_si(pg)
    R['ok_hoja_abre'] = bool(h)
    if not h:
        await ctx.close(); return R
    await anotar_fila(pg, 'p', '2026-11')
    await cerrar(pg); await cerrar(pg)
    s1 = await estado_app(pg)
    adel = [p for p in s1['payments'] if p['debt'] == 'p' and p.get('mes') == '2026-11']
    R['ok_se_anoto_el_adelanto'] = len(adel) == 1
    if not adel:
        await ctx.close(); return R
    interes0, total0 = adel[0].get('interest', 0), adel[0]['total']
    await mover(pg, '2026-10-31')
    await extra_a(pg, 'p', 20000)
    await mover(pg, '2026-11-01')
    s2 = await estado_app(pg)
    adel2 = [p for p in s2['payments'] if p['id'] == adel[0]['id']]
    extra = [p for p in s2['payments'] if p['debt'] == 'p' and p.get('extra')]
    R['ok_se_anoto_el_extra'] = len(extra) == 1
    R['ok_el_interes_del_adelanto_es_el_anotado'] = len(adel2) == 1 and adel2[0].get('interest', 0) == interes0 and adel2[0]['total'] == total0
    R['info_interes_y_total'] = [interes0, total0, adel2 and adel2[0].get('interest', 0)]
    fila, hoja_ = await fila_de(pg, 'p')
    R['ok_el_1_nov_la_fila_del_prestamo_sale_pagada'] = bool(fila) and fila['done']
    pend = [r for r in (hoja_ or {}).get('rows', []) if not r['done']]
    R['ok_por_pagar_no_la_suma'] = bool(hoja_) and cifras(hoja_.get('hero'))[0] == sum(round(monto(r['amt'])) for r in pend)
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


def ejemplo():
    d = [deuda('a', 'Aguas', 'loan', 95000, 5000, 5, apr=0), deuda('b', 'Banco', 'loan', 103000, 10000, 31, apr=0)]
    # el pago de octubre de A es completo (la fila de A en octubre es de ₡6,000: uno de ₡5,000 sería «a medias» y la tarjeta esperaría)
    return est(d, [pago_mes('oa', 'a', '2026-10-05')], payday=30, budget=16000, method='snowball')


async def cambio_de_meta_flujo(nueva, b_paga):
    R = {}
    ctx, pg, errs = await abrir(nueva, ejemplo(), '2026-10-30')
    t = await tarjeta_espera(pg)
    fa = [r for r in (t or {}).get('rows', []) if r['id'] == 'a' and r['mes'] == '2026-11']
    R['ok_la_tarjeta_trae_la_fila_de_noviembre_de_A_en_5000'] = bool(fa) and monto(fa[0]['amt']) == 5000
    antes = await foto(pg)      # antes de abrir la hoja de «Sí»: foto() cierra la hoja que esté abierta
    h = await tocar_si(pg)
    R['ok_hoja_abre'] = bool(h)
    if not h:
        await ctx.close(); return R
    await anotar_fila(pg, 'a', '2026-11')
    await cerrar(pg); await cerrar(pg)
    despues = await foto(pg)
    R['ok_el_dia_del_adelanto_terminas_y_meses_no_se_mueven'] = antes['plan'] == despues['plan']
    if antes['plan'] != despues['plan']:
        R['dif_plan_el_dia_del_adelanto'] = {'antes': antes['plan'], 'despues': despues['plan']}
    if b_paga:
        R['ok_se_anoto_la_fila_de_octubre_de_B'] = await anotar_filas_sin_pagar(pg) == 1      # lo único sin pagar de «Pagos de este mes» es la fila de octubre de B
    await mover(pg, '2026-11-01')
    fa1, h1 = await fila_de(pg, 'a')
    fb1, _ = await fila_de(pg, 'b')
    R['info_filas_1_nov'] = {'a': fa1 and [fa1['amt'], fa1['done']], 'b': fb1 and [fb1['amt'], fb1['done']]}
    if b_paga:
        R['ok_el_1_nov_A_pagada_y_B_en_11000'] = bool(fa1) and fa1['done'] and bool(fb1) and not fb1['done'] and monto(fb1['amt']) == 11000
    else:
        R['ok_el_1_nov_A_dice_lo_que_falta_1000_y_B_10000'] = (bool(fa1) and not fa1['done'] and monto(fa1['amt']) == 1000
                                                               and bool(fb1) and not fb1['done'] and monto(fb1['amt']) == 10000)
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def cambio_de_meta_b_no_paga(nueva):
    return await cambio_de_meta_flujo(nueva, False)


async def cambio_de_meta_b_paga(nueva):
    return await cambio_de_meta_flujo(nueva, True)


async def deuda_quitada(nueva):
    d = D3()
    pagos = [pago_mes('o1', 'p', '2026-10-10'), pago_mes('o2', 'v', '2026-10-20'), pago_mes('o3', 'c', '2026-10-25')]
    R = {}
    heros = {}
    for quita in (False, True):
        ctx, pg, errs = await abrir(nueva, est(d, pagos, payday=30, budget=260000), '2026-10-30')
        h = await tocar_si(pg)
        R['ok_hoja_abre'] = bool(h)
        if not h:
            await ctx.close(); return R
        await anotar_fila(pg, 'v', '2026-11')
        await cerrar(pg); await cerrar(pg)
        await mover(pg, '2026-10-31')
        if quita:
            await poner_estado(pg, "S.debts=S.debts.filter(d=>d.id!=='v')")        # preparar el caso: la persona quita la deuda (no es lo que se prueba)
            await recargar(pg)
        await mover(pg, '2026-11-01')
        h1 = await abrir_mes(pg)
        heros[quita] = (cifras((h1 or {}).get('hero')), h1)
        if quita:
            filas = (h1 or {}).get('rows', [])
            gone = [r for r in filas if r['id'] == 'v' or 'Visa' in (r.get('name') or '')]
            R['info_fila_quitada'] = gone
            R['ok_la_fila_de_la_deuda_quitada_sale_pagada'] = bool(gone) and all(r['done'] for r in gone)
            txt = ' '.join(str(v) for r in gone for v in r.values())
            R['ok_con_el_dia_30'] = bool(gone) and '30' in txt
        await ctx.close()
    R['info_totales'] = {str(k): v[0] for k, v in heros.items()}
    R['ok_por_pagar_y_pagaste_no_cambian'] = heros[False][0] == heros[True][0]
    R['errores'] = sin_errores(errs)
    return R


CASOS = [('extra_a_la_misma_deuda', extra_a_la_misma_deuda), ('cambio_de_meta_b_no_paga', cambio_de_meta_b_no_paga), ('cambio_de_meta_b_paga', cambio_de_meta_b_paga),
         ('deuda_quitada', deuda_quitada)]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 't19_despues_del_adelanto'))
