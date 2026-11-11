"""t17 · 6bo.7 regla 6 (Revisión A1 y B1) · 6bo.13 puntos 15b y 16 · «Al día» va por `mesDe`; los tres logros sorpresa van por la fecha.

«Al día» (`onTimeStreak`, `ontime1` a `ontime12`): meses seguidos hacia atrás con todas las deudas con saldo pagadas (el mes de hoy cuenta si ya está completo, y si no, no corta).
El mes de un pago es `mesDe(p) = p.mes || p.date.slice(0,7)`: un adelanto del 30 oct para noviembre cuenta en noviembre. La racha esperada la da `REF.racha_al_dia` (escrita aparte).
  al_dia_adelanto  · (16) Visa con pagos el 10 sep y el 10 oct y noviembre adelantado el 30 oct (`mes: '2026-11'`, escrito en el estado): racha 3 el 15 nov y 3 el 3 dic; ontime3 ganado.
                     Con la v7.114 (sin `mesDe`) da 2 y 0. Mutante: `onTimeStreak` por la fecha (da 2 y 0).
  al_dia_flujo     · lo mismo, pero el adelanto se anota de verdad el 30 oct desde la hoja de «Sí» (falla sin la tarjeta).
  ctrl_anotado_el_1· CONTROL: el mismo noviembre anotado el 1 nov (sin `mes`): racha 3 y 3. Pasa con la v7.114.
Logros sorpresa (por la fecha; 15b):
  sorpresa_dos_de_un_solo · el 30 oct se anotan, desde «Sí», la fila de octubre de una deuda (vence el 31) y el adelanto de noviembre de otra el mismo día: se gana «Dos de un solo» (`s_double`);
                     «Madrugador» (`s_early`) no (un pago del 30 no lo gana). Mutante: `s_double` por `mesDe` (los dos pagos quedan en meses distintos y no se gana).
  sorpresa_diciembre · el 30 nov se anota un adelanto de diciembre: NO se gana «Diciembre con plan» (`s_dec`; el pago es del 30 nov). Mutante: `s_dec` por `mesDe`.
  ctrl_diciembre_por_fecha · CONTROL: un pago con fecha 1 dic gana `s_dec` (para que `sorpresa_diciembre` pueda fallar de verdad). Pasa con la v7.114.
"""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _p006 import *  # noqa: F401,F403

LOGROS = "()=>ACH.filter(a=>{try{return a.done()}catch(e){return false}}).map(a=>a.id)"


def visa(adelanto=None, nov1=False):
    d = [deuda('v', 'Visa', 'card', 300000, 25000, 20, apr=36)]
    pagos = [pago_mes('s', 'v', '2026-09-10'), pago_mes('o', 'v', '2026-10-10')]      # pagos completos: uno a medias frena la tarjeta (6bo.2 regla 4)
    if adelanto:
        pagos.append(pago_mes('a', 'v', '2026-10-30', 40000, mes='2026-11'))
    if nov1:
        pagos.append(pago_mes('n', 'v', '2026-11-01', 40000))
    return est(d, pagos, payday=30, budget=65000), d, pagos


async def racha_y_logros(pg):
    return await pg.evaluate("()=>({r:onTimeStreak(),l:(" + LOGROS + ")()})")


async def racha_en(nueva, e, hoy_iso, dias):
    """La racha de la app y la del modelo en cada día de `dias`. Devuelve (R_parcial, hubo_diferencia)."""
    ctx, pg, errs = await abrir(nueva, e, hoy_iso)
    out = {}
    malos = {}
    for iso in dias:
        await mover(pg, iso)
        s = await estado_app(pg)
        v = await racha_y_logros(pg)
        esp = REF.racha_al_dia([{'id': d['id'], 'balance': d['balance']} for d in s['debts']],
                               [{'debt': p['debt'], 'date': p['date'], 'mes': p.get('mes'), 'extra': p.get('extra')} for p in s['payments']], fecha(iso))
        out[iso] = {'app': v['r'], 'modelo': esp, 'ontime3': 'ontime3' in v['l']}
        if v['r'] != esp or (esp >= 3) != ('ontime3' in v['l']):
            malos[iso] = out[iso]
    await ctx.close()
    return out, malos, errs


async def al_dia_adelanto(nueva):
    e, d, p = visa(adelanto=True)
    out, malos, errs = await racha_en(nueva, e, '2026-10-30', ['2026-11-15', '2026-12-03'])
    R = {'info_rachas': out}
    R['ok_racha_3_el_15_nov_y_el_3_dic'] = out['2026-11-15']['app'] == 3 and out['2026-12-03']['app'] == 3
    R['ok_igual_al_modelo_y_ontime3_ganado'] = not malos
    R['errores'] = sin_errores(errs)
    return R


async def ctrl_anotado_el_1(nueva):
    e, d, p = visa(nov1=True)
    out, malos, errs = await racha_en(nueva, e, '2026-11-01', ['2026-11-15', '2026-12-03'])
    R = {'info_rachas': out}
    R['ok_racha_3_y_3'] = out['2026-11-15']['app'] == 3 and out['2026-12-03']['app'] == 3
    R['ok_igual_al_modelo'] = not malos
    R['errores'] = sin_errores(errs)
    return R


async def al_dia_flujo(nueva):
    e, d, p = visa()
    ctx, pg, errs = await abrir(nueva, e, '2026-10-30')
    R = {}
    h = await tocar_si(pg)
    R['ok_hoja_abre'] = bool(h)
    if h:
        hechas = await anotar_en_hoja_abierta(pg)
        R['ok_se_anoto_la_fila_de_noviembre'] = hechas == [('v', '2026-11')]
        await cerrar(pg); await cerrar(pg)
    r = {}
    for iso in ('2026-11-15', '2026-12-03'):
        await mover(pg, iso)
        r[iso] = (await racha_y_logros(pg))['r']
    R['info_rachas'] = r
    R['ok_racha_3_el_15_nov_y_el_3_dic'] = r == {'2026-11-15': 3, '2026-12-03': 3}
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


def dos_deudas_oct():
    """A vence el 31 (su fila de octubre está en la ventana del 30 oct); B vence el 5 (octubre pagado; su fila de noviembre está en la ventana)."""
    d = [deuda('a', 'Agua', 'loan', 500000, 30000, 31, apr=18), deuda('b', 'Banco', 'card', 300000, 25000, 5, apr=36)]
    return est(d, [pago_mes('ob', 'b', '2026-10-05')], payday=30, budget=90000)


async def sorpresa_dos_de_un_solo(nueva):
    ctx, pg, errs = await abrir(nueva, dos_deudas_oct(), '2026-10-30')
    R = {}
    antes = await pg.evaluate(LOGROS)
    h = await tocar_si(pg)
    R['ok_hoja_abre'] = bool(h)
    if h:
        hechas = await anotar_en_hoja_abierta(pg)
        R['info_anotadas'] = hechas
        R['ok_se_anoto_octubre_y_noviembre'] = sorted(m for _, m in hechas) == ['2026-10', '2026-11']
        await cerrar(pg); await cerrar(pg)
    s = await estado_app(pg)
    hoy = [p for p in s['payments'] if p['date'] == '2026-10-30']
    R['ok_dos_pagos_el_30_oct_uno_con_mes'] = len(hoy) == 2 and sorted(bool(p.get('mes')) for p in hoy) == [False, True]
    lg = await pg.evaluate(LOGROS)
    R['info_logros'] = lg
    R['ok_gana_dos_de_un_solo'] = 's_double' in lg and 's_double' not in antes
    R['ok_no_gana_madrugador'] = 's_early' not in lg
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


def para_diciembre():
    d = [deuda('v', 'Visa', 'card', 300000, 25000, 5, apr=36)]
    return est(d, [pago_mes('n', 'v', '2026-11-05')], payday=30, budget=65000)


async def sorpresa_diciembre(nueva):
    ctx, pg, errs = await abrir(nueva, para_diciembre(), '2026-11-30')
    R = {}
    h = await tocar_si(pg)
    R['ok_hoja_abre'] = bool(h)
    if h:
        hechas = await anotar_en_hoja_abierta(pg)
        R['ok_se_anoto_la_fila_de_diciembre'] = hechas == [('v', '2026-12')]
        await cerrar(pg); await cerrar(pg)
    s = await estado_app(pg)
    nuevo = [p for p in s['payments'] if p.get('mes') == '2026-12']
    R['ok_pago_con_fecha_30_nov_y_mes_dic'] = len(nuevo) == 1 and nuevo[0]['date'] == '2026-11-30'
    lg = await pg.evaluate(LOGROS)
    R['info_logros'] = lg
    R['ok_no_gana_diciembre_con_plan'] = 's_dec' not in lg
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def ctrl_diciembre_por_fecha(nueva):
    e = para_diciembre()
    e['payments'].append(pago_mes('d', 'v', '2026-12-01', 40000))
    ctx, pg, errs = await abrir(nueva, e, '2026-12-02')
    R = {}
    lg = await pg.evaluate(LOGROS)
    R['ok_un_pago_del_1_dic_gana_diciembre_con_plan'] = 's_dec' in lg
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


CASOS = [('al_dia_adelanto', al_dia_adelanto), ('al_dia_flujo', al_dia_flujo), ('ctrl_anotado_el_1', ctrl_anotado_el_1),
         ('sorpresa_dos_de_un_solo', sorpresa_dos_de_un_solo), ('sorpresa_diciembre', sorpresa_diciembre), ('ctrl_diciembre_por_fecha', ctrl_diciembre_por_fecha)]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 't17_al_dia_y_sorpresa'))
