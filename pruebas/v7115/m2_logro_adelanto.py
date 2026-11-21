"""M-2 (fila K086) · deshacer un adelanto el día 1 quita «Al día» como deshacer el pago anotado el 1 (spec 6bo.7 regla 8, 6bo.6 regla 8 y 6br.1).

Estado (de t17 `para_diciembre`): Visa vence el 5, noviembre pagado el 5 nov, día de pago 30.
  adelanto_y_deshacer · el 30 nov se adelanta diciembre desde «¿Ya pagaste?» › «Sí» › «Ya pagué». El 1 dic la app gana «Dos meses al día» (ontime2).
                        «Deshacer el último pago» (Progreso › Historial) lo quita: la racha baja a 1 y ontime2 ya no está en S.earned.
                        Falla con la v7.114 (proto/v7114-int 43566bf3): el logro se queda porque el adelanto guardó `gave: []`.
  ctrl_pago_el_1      · CONTROL: el mismo diciembre anotado el 1 dic con «Ya pagué»: ontime2 se gana y «Deshacer» lo quita. Pasa con la v7.114.
  enero               · el adelanto del 30 nov y la siguiente apertura es el 3 ene (no se abrió en diciembre): ontime2 se gana el 3 ene y «Deshacer» del adelanto
                        lo quita; ontime1 se queda (lo halló la revisión independiente: con la primera versión del arreglo, solo `mes` = mes de hoy, se quedaba).
  extra_despues       · el 30 nov, después del adelanto, se anota un pago extra a la Visa (sin `mes`; se pone en S para preparar el caso). El 1 dic se gana ontime2;
                        «Deshacer» del extra lo deja (la racha sigue en 2) y «Deshacer» del adelanto lo quita. Falla con b8856322 (la cola cortaba en el extra).
  dos_deshacer        · el adelanto se deshace, se vuelve a anotar el 1 dic y se deshace otra vez: el logro sale y entra igual que en el control; ontime1 (ganado en
                        noviembre) no se va en ningún momento (el arreglo solo toca lo que el adelanto dio).
Usa assert (correr_casos). Reloj fijo. Solo Chromium; no comprobado en iPhone.
"""
import asyncio, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'v7114', 'p006'))
from _p006 import *  # noqa: F401,F403

LOGROS = "()=>({r:onTimeStreak(),e:(S.earned||[]).slice()})"


def para_diciembre():
    d = [deuda('v', 'Visa', 'card', 300000, 25000, 5, apr=36)]
    return est(d, [pago_mes('n', 'v', '2026-11-05')], payday=30, budget=65000)


async def deshacer_ultimo(pg):
    """Progreso › «Historial de pagos» › «Deshacer el último pago» › «Deshacer». Devuelve True si llegó a confirmar."""
    await ir(pg, 'progress'); await esperar(pg, 600)
    ab = pg.locator('#view [data-action=pays]')
    if not await ab.count():
        return False
    await ab.first.click(); await esperar(pg, 600)
    und = pg.locator('#sheet [data-action=undo-pay]')
    if not await und.count():
        return False
    await und.first.click(); await esperar(pg, 600)
    yes = pg.locator('[data-action=confirm-yes]')
    if not (await yes.count() and await yes.first.is_visible()):
        return False
    await yes.first.click(); await esperar(pg, 900)
    await cerrar(pg)
    return True


async def ya_pague_visa(pg):
    """«Pagos de este mes» › «Ya pagué» de cada fila sin pagar (solo la Visa) con la hoja sin tocar (ayudante de _p006)."""
    return await anotar_filas_sin_pagar(pg) == 1


async def adelantar(pg, R):
    h = await tocar_si(pg)
    R['ok_hoja_abre'] = bool(h)
    if not h:
        return False
    hechas = await anotar_en_hoja_abierta(pg)
    R['ok_se_adelanto_diciembre'] = hechas == [('v', '2026-12')]
    await cerrar(pg); await cerrar(pg)
    return bool(hechas)


async def adelanto_y_deshacer(nueva):
    ctx, pg, errs = await abrir(nueva, para_diciembre(), '2026-11-30')
    R = {}
    if not await adelantar(pg, R):
        await ctx.close(); return R
    await mover(pg, '2026-12-01', espera=6000)
    a = await pg.evaluate(LOGROS)
    R['info_1dic'] = a
    R['ok_1dic_gana_dos_meses'] = 'ontime2' in a['e'] and a['r'] == 2
    R['ok_deshacer'] = await deshacer_ultimo(pg)
    b = await pg.evaluate(LOGROS)
    R['info_tras_deshacer'] = b
    R['ok_racha_baja_a_1'] = b['r'] == 1
    R['ok_dos_meses_se_va'] = 'ontime2' not in b['e']
    R['ok_un_mes_se_queda'] = 'ontime1' in b['e']
    await mover(pg, '2026-12-02', espera=3000)
    c = await pg.evaluate(LOGROS)
    R['ok_no_vuelve_al_abrir_otro_dia'] = 'ontime2' not in c['e']
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def ctrl_pago_el_1(nueva):
    ctx, pg, errs = await abrir(nueva, para_diciembre(), '2026-12-01')
    R = {}
    R['ok_pago'] = await ya_pague_visa(pg)
    await esperar(pg, 5000)
    a = await pg.evaluate(LOGROS)
    R['info_tras_pagar'] = a
    R['ok_gana_dos_meses'] = 'ontime2' in a['e']
    R['ok_deshacer'] = await deshacer_ultimo(pg)
    b = await pg.evaluate(LOGROS)
    R['info_tras_deshacer'] = b
    R['ok_dos_meses_se_va'] = 'ontime2' not in b['e']
    R['ok_un_mes_se_queda'] = 'ontime1' in b['e']
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def dos_deshacer(nueva):
    ctx, pg, errs = await abrir(nueva, para_diciembre(), '2026-11-30')
    R = {}
    if not await adelantar(pg, R):
        await ctx.close(); return R
    await mover(pg, '2026-12-01', espera=6000)
    R['ok_deshacer_1'] = await deshacer_ultimo(pg)
    a = await pg.evaluate(LOGROS)
    R['ok_se_va_1'] = 'ontime2' not in a['e'] and 'ontime1' in a['e']
    R['ok_pago_el_1'] = await ya_pague_visa(pg)
    await esperar(pg, 5000)
    b = await pg.evaluate(LOGROS)
    R['info_tras_pagar_el_1'] = b
    R['ok_vuelve_al_pagar'] = 'ontime2' in b['e'] and 'ontime1' in b['e']
    R['ok_deshacer_2'] = await deshacer_ultimo(pg)
    c = await pg.evaluate(LOGROS)
    R['ok_se_va_2'] = 'ontime2' not in c['e'] and 'ontime1' in c['e']
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def enero(nueva):
    ctx, pg, errs = await abrir(nueva, para_diciembre(), '2026-11-30')
    R = {}
    if not await adelantar(pg, R):
        await ctx.close(); return R
    await mover(pg, '2027-01-03', espera=6000)
    a = await pg.evaluate(LOGROS)
    R['info_3ene'] = a
    R['ok_3ene_gana_dos_meses'] = 'ontime2' in a['e']
    R['ok_deshacer'] = await deshacer_ultimo(pg)
    b = await pg.evaluate(LOGROS)
    R['info_tras_deshacer'] = b
    R['ok_dos_meses_se_va'] = 'ontime2' not in b['e']
    R['ok_un_mes_se_queda'] = 'ontime1' in b['e']
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def extra_despues(nueva):
    ctx, pg, errs = await abrir(nueva, para_diciembre(), '2026-11-30')
    R = {}
    if not await adelantar(pg, R):
        await ctx.close(); return R
    await agregar_pagos(pg, [dict(pago_mes('x', 'v', '2026-11-30', 10000), extra=True, gave=[])])
    await mover(pg, '2026-12-01', espera=6000)
    a = await pg.evaluate(LOGROS)
    R['info_1dic'] = a
    R['ok_1dic_gana_dos_meses'] = 'ontime2' in a['e']
    R['ok_deshacer_extra'] = await deshacer_ultimo(pg)
    b = await pg.evaluate(LOGROS)
    R['info_tras_extra'] = b
    R['ok_sigue_tras_deshacer_el_extra'] = 'ontime2' in b['e'] and b['r'] == 2
    R['ok_deshacer_adelanto'] = await deshacer_ultimo(pg)
    c = await pg.evaluate(LOGROS)
    R['info_tras_adelanto'] = c
    R['ok_dos_meses_se_va'] = 'ontime2' not in c['e']
    R['ok_un_mes_se_queda'] = 'ontime1' in c['e']
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


CASOS = [('adelanto_y_deshacer', adelanto_y_deshacer), ('enero', enero), ('extra_despues', extra_despues), ('ctrl_pago_el_1', ctrl_pago_el_1), ('dos_deshacer', dos_deshacer)]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'm2_logro_adelanto'))
