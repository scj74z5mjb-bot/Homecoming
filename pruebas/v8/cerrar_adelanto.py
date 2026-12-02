"""spec 6v8.130 (6t.8 A punto 2 con 6bo.7 regla 1): cerrar «¿Pagaste todo?» de un ADELANTO guarda el mismo pago que «No», con su `mes`.

Caso (estado de v7114/p006/t18_fecha_del_adelanto.py, reloj 30 oct, día de pago 30): «Sí» en la tarjeta «¿Ya pagaste?», la fila de noviembre de
Visa (plan ₡110,000, mínimo ₡25,000), «Ya pagué» con ₡50,000, sale «¿Pagaste todo?». Se contesta «No» y se cierra de las cuatro formas de 6t.8
punto 2 (CIERRES de v7704/_v7704.py: tocar afuera, arrastrar, atrás, Esc). Después el reloj va al 5 nov y se lee la fila de Visa en «Pagos de este mes».
Falla si:
  · con «No» el pago no queda {fecha 2026-10-30, ₡50,000, mes 2026-11, sin all} o la fila del 5 nov no pide ₡60,000 (lo que dice 6bo.7: 110,000 − 50,000);
  · un cierre guarda otra cosa que «No» (fecha, total, mes, all) o da otra fila el 5 nov;
  · no sale la pregunta o hay errores de consola.
Control (sin adelanto): reloj 15 oct, la fila de octubre de Visa sin pagar, «Ya pagué» ₡50,000: Esc y «No» guardan lo mismo, sin `mes`.
MUTANTE=1 (closeSheet borra el mes del pago pendiente, como antes del arreglo) tiene que fallar. Con la app de antes de 6v8.130 falla en los cuatro cierres.
adelanto_fecha (H1 de Revisión 3, revision/2026-12-02-k321/INFORME.md): lo mismo con la fecha del pago cambiada al 28 oct (6bo.6 regla 3); el mes sigue
siendo noviembre. MUTANTE=2 (el del revisor: pierde el mes solo si la fecha no es la de hoy) pasa adelanto y tiene que fallar adelanto_fecha.
Uso (desde pruebas/): CHROME=/opt/pw-browsers/chromium python3 v8/cerrar_adelanto.py   (APP= otra carpeta, como p006). Solo Chromium; no comprobado en iPhone.
"""
import asyncio, importlib.util, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
P006 = os.path.join(AQUI, '..', 'v7114', 'p006')
sys.path.insert(0, P006)
from _p006 import abrir, tocar_si, esperar, estado_app, abrir_mes, cerrar, mover, recargar, correr_casos, est, D3, pago_mes, sin_errores  # noqa: E402

def _cargar(nombre, ruta):
    s = importlib.util.spec_from_file_location(nombre, ruta); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

T18 = _cargar('t18_p006', os.path.join(P006, 't18_fecha_del_adelanto.py'))
W = _cargar('_v7704_cerrar', os.path.join(AQUI, '..', 'v7704', '_v7704.py'))
MUT = os.environ.get('MUTANTE')
# el mutante: lo que hacía closeSheet antes del arreglo (payCommit sin el mes)
MUTAR = "()=>{const o=closeSheet;window.closeSheet=closeSheet=function(...a){if(payPend&&sheetOpen()&&$('paCajitas'))payPend.mes=null;return o.apply(this,a);}}"
# MUTANTE=2 (el del revisor de Revisión 3, H1 de revision/2026-12-02-k321/): pierde el mes solo cuando la fecha del pago no es la de hoy
MUTAR2 = "()=>{const o=closeSheet;window.closeSheet=closeSheet=function(...a){if(payPend&&sheetOpen()&&$('paCajitas')&&payPend.date!==localISO())payPend.mes=null;return o.apply(this,a);}}"
FECHA = '2026-10-28'   # la fecha cambiada (6bo.6 regla 3 deja cambiarla; el mes sigue siendo el de la fila)


async def pregunta_y(pg, como, fecha=None):
    """Con «Ya pagué» abierto y ₡50,000 (y, con fecha, la fecha cambiada en «Cambiar intereses o fecha»): «Anotar el pago», la pregunta, y «no» o un cierre de 6t.8."""
    await pg.fill('#pTotal', '50000'); await esperar(pg, 300)
    if fecha:
        if not await pg.evaluate("()=>document.querySelector('#sheet details.yp-more').open"):   # en la fila del mes siguiente ya viene abierta
            await pg.click('#sheet details.yp-more summary'); await esperar(pg, 300)
        await pg.fill('#pDate', fecha); await pg.dispatch_event('#pDate', 'change'); await esperar(pg, 400)
    await pg.locator('#sheet [data-action=pay-confirm]').first.click(); await esperar(pg, 900)
    hay = await pg.locator('#sheet [data-action=pay-all]').count() > 0
    if not hay: return False
    if MUT == '1': await pg.evaluate(MUTAR)
    if MUT == '2': await pg.evaluate(MUTAR2)
    if como == 'no':
        await pg.locator('#sheet [data-action=pay-all][data-v="0"]').first.click(); await esperar(pg, 900)
    else:
        await W.CIERRES[como](pg)
    return True


def pago_visa(s, viejos):
    n = [p for p in s['payments'] if p['debt'] == 'v' and p['id'] not in viejos]
    return [{k: p.get(k) for k in ('date', 'total', 'mes', 'all')} for p in n]


async def adelanto(nueva, como, fecha=None):
    ctx, pg, errs = await abrir(nueva, T18.estado_oct(), '2026-10-30')
    if not await tocar_si(pg):
        await ctx.close(); return None, None, False, errs
    await T18.abrir_pago_de_noviembre(pg, 'v')
    hay = await pregunta_y(pg, como, fecha)
    g = pago_visa(await estado_app(pg), {'o2'})
    await cerrar(pg); await mover(pg, '2026-11-05')
    mes = await abrir_mes(pg)
    fila = next(((r['amt'], r['done']) for r in (mes or {}).get('rows', []) if r['id'] == 'v'), None)
    await ctx.close()
    return g, fila, hay, errs


async def caso_adelanto(nueva):
    R = {}; E = []
    g0, f0, h0, e = await adelanto(nueva, 'no'); E += e
    R['info_no'] = {'guardado': g0, 'fila_5_nov': f0}
    R['ok_no_pregunta'] = h0
    R['ok_no_guarda_mes_noviembre'] = g0 == [{'date': '2026-10-30', 'total': 50000, 'mes': '2026-11', 'all': None}]
    R['ok_no_fila_5_nov_pide_60000'] = f0 == ('₡60,000', False)
    for c in W.CIERRES:
        g, f, h, e = await adelanto(nueva, c); E += e
        R[f'info_{c}'] = {'guardado': g, 'fila_5_nov': f}
        R[f'ok_{c}_pregunta'] = h
        R[f'ok_{c}_guarda_lo_mismo_que_no'] = g == g0 and g is not None
        R[f'ok_{c}_fila_5_nov_igual_que_no'] = f == f0 and f is not None
    R['errores'] = sin_errores(E)
    return R


async def caso_adelanto_fecha(nueva):
    """H1 de Revisión 3 (2 dic): lo mismo con la fecha del pago cambiada al 28 oct. «No» guarda {28 oct, ₡50,000, mes 2026-11}; cada cierre, lo mismo."""
    R = {}; E = []
    g0, f0, h0, e = await adelanto(nueva, 'no', FECHA); E += e
    R['info_no'] = {'guardado': g0, 'fila_5_nov': f0}
    R['ok_no_pregunta'] = h0
    R['ok_no_guarda_fecha_y_mes_noviembre'] = g0 == [{'date': FECHA, 'total': 50000, 'mes': '2026-11', 'all': None}]
    R['ok_no_fila_5_nov_pide_60000'] = f0 == ('₡60,000', False)
    for c in W.CIERRES:
        g, f, h, e = await adelanto(nueva, c, FECHA); E += e
        R[f'info_{c}'] = {'guardado': g, 'fila_5_nov': f}
        R[f'ok_{c}_pregunta'] = h
        R[f'ok_{c}_guarda_lo_mismo_que_no'] = g == g0 and g is not None
        R[f'ok_{c}_fila_5_nov_igual_que_no'] = f == f0 and f is not None
    R['errores'] = sin_errores(E)
    return R


async def control(nueva, como):
    e0 = est(D3(), [pago_mes('o1', 'p', '2026-10-10'), pago_mes('o3', 'c', '2026-10-12')], payday=30, budget=260000)
    ctx, pg, errs = await abrir(nueva, e0, '2026-10-15')
    await abrir_mes(pg)
    await pg.locator('#sheet .mp-row[data-id="v"] .mp-pick').first.click(force=True); await esperar(pg, 300)
    await pg.locator('#sheet #mpPay').first.click(); await esperar(pg, 500)
    hay = await pregunta_y(pg, como)
    g = pago_visa(await estado_app(pg), set())
    await ctx.close()
    return g, hay, errs


async def caso_control(nueva):
    gn, hn, e1 = await control(nueva, 'no')
    ge, he, e2 = await control(nueva, 'escape')
    return {'info': {'no': gn, 'escape': ge}, 'ok_pregunta': hn and he,
            'ok_no_sin_mes': gn == [{'date': '2026-10-15', 'total': 50000, 'mes': None, 'all': None}],
            'ok_escape_igual_que_no': ge == gn, 'errores': sin_errores(e1 + e2)}


CASOS = [('adelanto', caso_adelanto), ('adelanto_fecha', caso_adelanto_fecha), ('control_sin_adelanto', caso_control)]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'cerrar_adelanto' + (' MUTANTE=' + MUT if MUT else '')))
