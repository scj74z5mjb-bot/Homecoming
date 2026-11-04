"""y01-lugar · spec 6s.1 y 6s.3 (español): el atajo es el último consejo de Deudas, con su número, y sale por los tres caminos.

Qué mide (con «reducir movimiento», que no cambia los pasos):
  a) primera vez que se abre Deudas (consejos de Deudas sin ver): salen solos; «1 de 3» Tu plan, «2 de 3» A cuál le toca primero,
     «3 de 3» «Atajo para «Ya pagué»» con su texto de 6s.3 y «Listo»;
  b) «¿Cómo funciona esta pantalla?»: lo mismo;
  c) Ajustes › Más › «Ver el recorrido otra vez»: el recorrido de Hoy no cambia (4 pasos, los mismos títulos); «Listo»; al abrir Deudas,
     los consejos salen solos con el atajo «3 de 3»;
  d) con ₡0 de más (8e 14 A): «1 de 2» Tu plan, «2 de 2» el atajo;
  e) dos deudas, una ya en ₡0 (con una sola deuda con saldo el paso 2 es «Probá sin miedo», que ya existía): «3 de 3» el atajo después de
     «Probá sin miedo». Lectura: «dos deudas o más» cuenta las deudas de la lista, también la que ya está en ₡0; si contara solo las que
     tienen saldo, el «(o «Probá sin miedo»)» de 6s.1 no podría pasar nunca.
Los títulos que no cambian (Tu plan, A cuál le toca primero, Probá sin miedo, los de Hoy) salen del diccionario de la app; los del atajo, de 6s.3.
Con la v7.70 falla: 2 pasos (o 1) y ningún atajo.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7701 import (TX, base, sin_extra, una_en_cero, ir, como_funciona, recorrido_otra_vez, tarjeta_quieta, pasos, revisar_pasos, de, cerrado,  # noqa: E402
                    tx_app, solo_este)

ATAJO = TX['es']['ct_debts3_t']


async def caso(nueva):
    R = {}
    # a) primera vez
    ctx, pg, errs = await nueva(est=base(tips={'today': True, 'money': True, 'pro': True, 'progress': True, 'progress2': True}), reducir=True)
    T1, T2, T2b = await tx_app(pg, 'ct_debts1_t'), await tx_app(pg, 'ct_debts2_t'), await tx_app(pg, 'ct_debts2one_t')
    await ir(pg, 'debts')
    R['ok_control_a_salen_solos'] = await tarjeta_quieta(pg)
    await revisar_pasos(R, 'a_primera_vez', pg, await pasos(pg), [(de(1, 3), T1), (de(2, 3), T2), (de(3, 3), ATAJO)])
    R['errores_a'] = errs
    await ctx.close()

    # b) «¿Cómo funciona esta pantalla?»
    ctx, pg, errs = await nueva(est=base(), reducir=True)
    await ir(pg, 'debts')
    R['ok_control_b_abre'] = await como_funciona(pg)
    await revisar_pasos(R, 'b_como_funciona', pg, await pasos(pg), [(de(1, 3), T1), (de(2, 3), T2), (de(3, 3), ATAJO)])
    R['errores_b'] = errs
    await ctx.close()

    # c) «Ver el recorrido otra vez»
    ctx, pg, errs = await nueva(est=base(), reducir=True)
    R['ok_control_c_abre'] = await recorrido_otra_vez(pg)
    H = await pasos(pg)
    hoy = [(de(i, 4), await tx_app(pg, f'ct_today{i}_t')) for i in range(1, 5)]
    R['info_c_hoy'] = [(c['n'], c['t']) for c in H]
    R['ok_c_hoy_no_cambia'] = [(c['n'], c['t']) for c in H] == hoy
    await pg.click('#tourNext')   # «Listo» del recorrido de Hoy
    R['ok_control_c_hoy_se_cierra'] = await cerrado(pg)
    await ir(pg, 'debts')
    R['ok_control_c_deudas_salen_solos'] = await tarjeta_quieta(pg)
    await revisar_pasos(R, 'c_recorrido_otra_vez', pg, await pasos(pg), [(de(1, 3), T1), (de(2, 3), T2), (de(3, 3), ATAJO)])
    R['errores_c'] = errs
    await ctx.close()

    # d) ₡0 de más
    ctx, pg, errs = await nueva(est=sin_extra(), reducir=True)
    await ir(pg, 'debts')
    R['ok_control_d_abre'] = await como_funciona(pg)
    await revisar_pasos(R, 'd_cero_de_mas', pg, await pasos(pg), [(de(1, 2), T1), (de(2, 2), ATAJO)])
    R['errores_d'] = errs
    await ctx.close()

    # e) una deuda ya en ₡0 y otra con pago pendiente
    ctx, pg, errs = await nueva(est=una_en_cero(), reducir=True)
    await ir(pg, 'debts')
    R['ok_control_e_abre'] = await como_funciona(pg)
    await revisar_pasos(R, 'e_proba_sin_miedo', pg, await pasos(pg), [(de(1, 3), T1), (de(2, 3), T2b), (de(3, 3), ATAJO)])
    R['errores_e'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('y01-lugar', caso)
