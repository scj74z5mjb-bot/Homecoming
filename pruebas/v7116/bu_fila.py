"""bu_fila.py · v7.116, spec 6bu.8 (b2-13): la fila de Deudas dice lo que se cobra este mes (dueMin), lo mismo que Tu plan y «Tus pagos». Usa assert.

Regla 12: lo escribió un agente que NO escribió el spec ni escribe el código, desde 6bu.8 y 6bu.15 (punto 14). Reloj fijo: 13 nov 2026, 10:00 de
Costa Rica. La fila se lee en la pestaña Deudas (`#view [data-action=dhist][data-id=…] small`).

Casos (SOLO=caso):
 Fallan con la v7.115:
  f14_p038     «Tarjeta Roja» con saldo ₡5,000 al 20% y mínimo ₡60,000 (vence el 20): la fila dice «₡5,084» (5,000 + 83.33, hacia arriba) y no
               «₡60,000»; Hoy («Tus pagos») dice ₡5,084; «Sus datos» de la hoja de la deuda sigue diciendo ₡60,000.
  f14_al_pagar «Préstamo del banco» ₡100,000 al 20% con cuota ₡60,000 (pago al mes = los mínimos): antes de pagar la fila dice ₡60,000; apenas se anota en «Ya pagué»
               el pago de ₡60,000, la fila dice ₡42,362 (41,666.67 + 694.44 = 42,361.11, hacia arriba), sin esperar al mes siguiente.
 Controles (pasan con la v7.115 y con la v7.116):
  f14_ics      el .ics (remindersICS) de la deuda de f14_p038 sigue diciendo ₡60,000 (minUp, 6bh.6).          Mutante: el .ics con dueMin.
  f14_cuotas   la fila de una compra a cuotas con la cuota más grande que el saldo es la misma que en la v7.115.  Mutante: cuoRow con dueMin.
  f14_centimos una cuota de ₡5,072.38 que no pasa de lo que se debe: la fila dice ₡5,073 (6bh.6).             Mutante: la fila con Math.round.

Uso (desde pruebas/):  CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v7116/bu_fila.py   (APPDIR=copia; V115=carpeta)
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _c116 as C  # noqa: E402
import _campos as K  # noqa: E402

OTRA = C.deuda('o', 'Préstamo Grande', 'loan', 2000000, 80000, 25, apr=24)


def p038():
    return C.estado([C.deuda('x', 'Tarjeta Roja', 'card', 5000, 60000, 20, apr=20), OTRA], budget=200000, salary=1500000, essentials=400000)


async def fila(pg, id_):
    await C.ir(pg, 'debts')
    return C.norm(await pg.evaluate(f"()=>{{const b=[...document.querySelectorAll('#view [data-action=dhist][data-id=\"{id_}\"] small')].find(x=>x.checkVisibility());return b?b.innerText:null}}") or '')


async def c_p038(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, p038())
    f = await fila(pg, 'x')
    C.ok(R, 'fila_dice_5084', '₡5,084' in f and '₡60,000' not in f, f)
    await C.ir(pg, 'today')
    hoy = C.norm(await pg.evaluate("()=>document.getElementById('view').innerText"))
    C.ok(R, 'control_hoy_tus_pagos_dice_5084', '₡5,084' in hoy, hoy[:400])
    await K.ev(pg, "()=>{closeSheet(true);shDebt('x')}", 550)
    hoja = C.norm(await pg.evaluate("()=>document.getElementById('sheet').innerText"))
    campo = await C.valor(pg, '#dMin')
    C.ok(R, 'control_sus_datos_sigue_60000', '₡60,000' in hoja or campo == '60,000', {'campo': campo, 'hoja': hoja[:300]})
    R['errores'] = errs; await ctx.close()
    return R


async def c_al_pagar(b):
    R = {}
    e = C.estado([C.deuda('y', 'Préstamo del banco', 'loan', 100000, 60000, 20, apr=20), OTRA], budget=140000, salary=1500000, essentials=400000)
    ctx, pg, errs = await C.abrir(b, e)
    f0 = await fila(pg, 'y')
    C.ok(R, 'control_antes_de_pagar_60000', '₡60,000' in f0, f0)
    await K.ev(pg, "()=>{closeSheet(true);shPay('y')}", 600)
    await pg.fill('#pTotal', '60,000'); await K.clic(pg, '#sheet [data-action=pay-confirm]', 800)
    if await pg.locator('#sheet [data-action=pay-all]').count():   # «¿Pagaste todo…?» (6t.4 B): «No, me falta pagar»
        await pg.locator('#sheet [data-action=pay-all]').nth(1).click(); await C.esperar(pg, 800)
    d = await pg.evaluate("()=>{const d=S.debts.find(x=>x.id==='y');return {bal:d.balance,pagos:S.payments.length}}")
    R['info_tras_pagar'] = d
    f1 = await fila(pg, 'y')
    C.ok(R, 'al_anotar_el_pago_la_fila_dice_42362', '₡42,362' in f1 and '₡60,000' not in f1, {'fila': f1, 'deuda': d})
    R['errores'] = errs; await ctx.close()
    return R


async def c_ics(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, p038())
    ics = await pg.evaluate("()=>remindersICS()")
    ics = (ics or '').replace('\r\n ', '').replace('\\,', ',')
    ev = [blk for blk in ics.split('BEGIN:VEVENT') if 'homecoming-x' in blk]
    C.ok(R, 'control_ics_de_la_deuda_dice_60000', bool(ev) and all('₡60,000' in blk for blk in ev) and not any('₡5,084' in blk for blk in ev),
         [blk[:300] for blk in ev[:2]])
    R['errores'] = errs; await ctx.close()
    return R


async def c_cuotas(b):
    R = {}
    e = C.estado([C.deuda('c', 'Compra de la refri', 'cuotas', 20000, 50000, 10, apr=0, left=1), OTRA], budget=200000, salary=1500000, essentials=400000)
    out = {}
    for quien, carpeta in (('app', C.APPDIR), ('v115', C.v115())):
        ctx, pg, errs = await C.abrir(b, e, carpeta=carpeta)
        await C.ir(pg, 'debts')
        out[quien] = C.norm(await pg.evaluate("()=>{const b=[...document.querySelectorAll('#view [data-action=dhist][data-id=\"c\"] small')].find(x=>x.checkVisibility());return b?b.innerText:null}") or '')
        R['errores_' + quien] = errs; await ctx.close()
    C.ok(R, 'control_fila_de_cuotas_igual_a_la_v7115', out['app'] == out['v115'] and out['app'] != '', out)
    return R


async def c_centimos(b):
    R = {}
    e = C.estado([C.deuda('z', 'Préstamo del banco', 'loan', 500000, 5072.38, 20, apr=24), OTRA], budget=200000, salary=1500000, essentials=400000)
    ctx, pg, errs = await C.abrir(b, e)
    f = await fila(pg, 'z')
    C.ok(R, 'control_fila_dice_5073', '₡5,073' in f, f)
    R['errores'] = errs; await ctx.close()
    return R


CASOS = [('f14_p038', c_p038), ('f14_al_pagar', c_al_pagar), ('f14_ics', c_ics), ('f14_cuotas', c_cuotas), ('f14_centimos', c_centimos)]

if __name__ == '__main__':
    C.correr(CASOS, 'v7116/bu_fila.py (spec 6bu.8; 6bu.15 punto 14)')
