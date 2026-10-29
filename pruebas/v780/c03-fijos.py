"""c03-fijos · 6u.6: los casos fijos, con los números que escribe el spec (no los del modelo; el modelo se compara además).

  maqueta       ₡800,000, quedan ₡279,100, Gustitos −₡8,900; «Lo que te queda» sigue en ₡250,000 (G = 0: no te pasaste del total)
  tele          la tele de ₡300,000 en «Otros» sobre la maqueta (6u.2 B7): la tarjeta sigue en «₡279,100 · te quedan de ₡800,000», «Lo que te queda»
                baja ₡300,000 (₡250,000 → «No alcanza por ₡50,000»), «Por día» no sale, Hoy dice lo mismo, «Tu mes» suma la fila de G
  tele_grande   la misma tele con más sueldo (queda ₡750,000): ₡450,000 y «Por día» ₡14,500 (antes ₡24,100); 450,000 ÷ 31 = 14,516 → 14,500
  limpio        «arranca limpio» (D3, B4): lo de antes del día de pago no cuenta; lo del día de pago sí; un día antes, el período de antes
  alquiler      el alquiler entero en una mitad (el 3, el 20 y el 30, día de pago): la tarjeta es del período, no de la mitad
  pasado        X < 0: −₡100,000 «te pasaste de ₡800,000»; G = lo que te pasaste (+ Otros); «Lo que te queda» baja G
  sin_monto     a_i = 0: «sin monto»; con gastos, «−{s_i}» y la barrita llena; sin gastos, solo «sin monto»
Con la v7.70.4 falla: «bgState no existe».
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v780 import *  # noqa: E402,F401,F403
from _rev780 import revisar  # noqa: E402

PAGO24 = '2026-10-24'    # el último día de pago (hoy es 28 oct, día de pago 24: período del 24 oct al 24 nov, 31 días)


def nombre_de_fila(texto):
    """El nombre de una fila de «Tu mes»: lo que va antes del monto (con o sin «−» pegado)."""
    return re.split(MENOS + r'?[₡$]', norm(texto))[0].strip()


def caja(rd, i):
    return next(c for c in rd['card']['cajas'] if c['g'] == i)


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(est=est_base(grp=grp_de(MAQUETA_A)), arriba=False)
    D = await diccionario(pg)
    if not await requiere(pg, R, ('bgState',)):
        R['errores'] = errs
        return R

    async def uno(k, est, reloj=RELOJ):
        dif, m, rd = await revisar(pg, est, reloj, D, etiqueta=f'[{k}] ')
        R[f'ok_{k}_igual_al_modelo'] = not dif.d
        for asp, lst in dif.d.items():
            R[f'info_{k}_{asp}'] = lst[:3]
        return m, rd

    T = lambda kk, **v: tx(D, 'es', kk, **v)   # noqa: E731
    sp = MAQUETA_S

    # ---- la maqueta
    e = est_base(grp=grp_de(MAQUETA_A), gastos=gastos_de(sp, '2026-10-26'))
    m, rd = await uno('maqueta', e)
    R['ok_maqueta_numero_grande'] = rd['card'] and rd['card']['big'] == '₡279,100'
    R['ok_maqueta_te_quedan_de'] = rd['card'] and hay(T('bg_of', amount='₡800,000'), rd['card']['texto'])
    R['ok_maqueta_barra_grande_65_por_ciento'] = bool(rd['card']) and bool(rd['card']['barras_grande']) and abs(rd['card']['barras_grande'][0]['ratio'] - 520900 / 800000) < 0.013
    R['ok_maqueta_gustos_menos_8900'] = bool(rd['card']) and tokens(caja(rd, 'gustos')['texto'])[:1] == ['−₡8,900'] and hay(T('bg_over'), caja(rd, 'gustos')['texto'])
    R['ok_maqueta_las_otras_no_se_pasan'] = bool(rd['card']) and all(not hay(T('bg_over'), caja(rd, i)['texto']) for i in IDS if i != 'gustos')
    R['ok_maqueta_restos'] = bool(rd['card']) and [tokens(caja(rd, i)['texto'])[0] for i in IDS] == ['₡100,000', '₡120,000', '₡60,000', '₡8,000', '−₡8,900']
    R['ok_maqueta_lo_que_te_queda_250000'] = rd['queda'] and rd['queda']['big'] == '₡250,000' and rd['queda']['eb'] == T('mn_left_eb')
    R['ok_maqueta_sin_fila_de_G'] = rd['mes'] and rd['mes']['bgMore'] is None and rd['otros'] is None
    bs = await pg.evaluate("()=>bgState()")
    R['ok_maqueta_bgState'] = (bs['ok'], bs['M'], bs['X'], bs['Sg'], bs['O'], bs['G']) == (True, 800000, 279100, 520900, 0, 0)

    # ---- la tele de ₡300,000 en «Otros»
    e = est_base(grp=grp_de(MAQUETA_A), gastos=gastos_de(sp, '2026-10-26') + [gasto(90, '2026-10-27', 300000, OTROS, 'TELE')])
    m, rd = await uno('tele', e)
    R['ok_tele_la_tarjeta_no_se_mueve'] = bool(rd['card']) and rd['card']['big'] == '₡279,100' and hay(T('bg_of', amount='₡800,000'), rd['card']['texto'])
    R['ok_tele_no_alcanza_por_50000'] = bool(rd['queda']) and rd['queda']['eb'] == T('mn_short') and rd['queda']['big'] == '₡50,000'
    R['ok_tele_sin_consejo_del_plan'] = bool(rd['queda']) and not rd['queda']['corto'] and rd['mes'] and not rd['mes']['mover']   # free = ₡250,000 ≥ 0: lo mira el plan
    R['ok_tele_sin_por_dia'] = rd['pordia'] is None
    hoy_ = await leer_hoy(pg)
    R['ok_tele_hoy_no_alcanza_por_50000'] = hoy_ and hoy_['num'] == T('r_h_short', amount='₡50,000')
    R['ok_tele_tu_mes_fila_de_G'] = bool(rd['mes']) and bool(rd['mes']['bgMore']) and tokens(rd['mes']['bgMore']['texto'])[-1:] == ['−₡300,000'] and rd['mes']['bgMore']['antes_del_total']
    R['ok_tele_fila_de_Otros'] = bool(rd['otros']) and tokens(rd['otros']['texto']) == ['₡300,000'] and hay(T('bg_other_row'), rd['otros']['texto'])
    # 80-Q1 (v7.80.1, 4A, Wilmer 29 oct 08:14:42Z): con free ≥ 0 y free − G < 0 el total de «Tu mes» dice «No alcanza por ₡50,000», igual que la tarjeta de arriba
    # (antes «Lo que te queda −₡50,000»); el plan no se queda corto (free = ₡250,000)
    tot = rd['mes']['tot'] if rd['mes'] else None
    R['ok_tele_80Q1_4A_total_de_Tu_mes_dice_No_alcanza_por_50000'] = bool(tot) and tot['nombre'] == T('mn_short') and tot['monto'] == '₡50,000'
    R['ok_tele_80Q1_4A_el_total_no_lleva_menos'] = bool(tot) and '−' not in tot['monto'] and tot['nombre'] != T('mn_left_eb')
    # 3B (6u.2 B7, 29 oct): con solo «Otros» (nada pasado del total) la fila se llama «Otros»
    R['ok_tele_3B_la_fila_se_llama_Otros'] = bool(rd['mes']) and bool(rd['mes']['bgMore']) and nombre_de_fila(rd['mes']['bgMore']['texto']) == T('bg_other')
    bs = await pg.evaluate("()=>bgState()")
    R['ok_tele_bgState'] = (bs['M'], bs['X'], bs['Sg'], bs['O'], bs['G']) == (800000, 279100, 520900, 300000, 300000)

    # ---- la misma tele con más sueldo: queda ₡750,000
    base = dict(salary=1650000)
    e = est_base(grp=grp_de(MAQUETA_A), gastos=gastos_de(sp, '2026-10-26'), **base)
    m0, rd0 = await uno('tele_grande_antes', e)
    e = est_base(grp=grp_de(MAQUETA_A), gastos=gastos_de(sp, '2026-10-26') + [gasto(90, '2026-10-27', 300000, OTROS, 'TELE')], **base)
    m1, rd1 = await uno('tele_grande', e)
    R['ok_tele_grande_antes_750000_y_24100_por_dia'] = rd0['queda']['big'] == '₡750,000' and rd0['pordia'] and rd0['pordia']['num'] == '₡24,100'
    R['ok_tele_grande_despues_450000_y_14500_por_dia'] = rd1['queda']['big'] == '₡450,000' and rd1['pordia'] and rd1['pordia']['num'] == '₡14,500'
    R['ok_tele_grande_baja_exactamente_300000'] = int(rd0['queda']['big'][1:].replace(',', '')) - int(rd1['queda']['big'][1:].replace(',', '')) == 300000

    # ---- arranca limpio (D3, B4)
    viejo = [gasto(1, '2026-10-23', 500000, 'casa'), gasto(2, '2026-10-01', 80000, 'otros'), gasto(3, '2026-09-30', 40000, 'gustos')]
    e = est_base(grp=grp_de(MAQUETA_A), gastos=viejo + [gasto(4, PAGO24, 10000, 'comida')])
    m, rd = await uno('limpio_el_dia_de_pago', e, f'{PAGO24}T10:00:00-06:00')
    R['ok_limpio_solo_cuenta_lo_del_dia_de_pago'] = (m['Sg'], m['O'], m['X'], m['G']) == (10000, 0, 790000, 0) and rd['card']['big'] == '₡790,000'
    R['ok_limpio_casa_vuelve_al_monto'] = tokens(caja(rd, 'casa')['texto'])[0] == '₡300,000'
    e = est_base(grp=grp_de(MAQUETA_A), gastos=viejo)
    m, rd = await uno('limpio_un_dia_antes', e, '2026-10-23T10:00:00-06:00')
    R['ok_limpio_un_dia_antes_todavia_es_el_periodo_de_antes'] = (m['Sg'], m['O']) == (500000 + 40000, 80000) and m['G'] == 80000
    m, rd = await uno('limpio_sin_gastos_del_periodo', est_base(grp=grp_de(MAQUETA_A), gastos=viejo), '2026-10-24T10:00:00-06:00')
    R['ok_limpio_todo_vuelve_al_monto'] = (m['Sg'], m['O'], m['X'], m['G']) == (0, 0, 800000, 0) and all(tokens(caja(rd, i)['texto'])[0] == din(MAQUETA_A[i]) for i in IDS) and rd['otros'] is None
    # un gasto con fecha de mañana no cuenta hasta su día
    m, rd = await uno('futuro', est_base(grp=grp_de(MAQUETA_A), gastos=[gasto(1, '2026-10-29', 70000, 'casa'), gasto(2, RELOJ[:10], 5000, 'casa')]))
    R['ok_futuro_no_cuenta_hasta_su_dia'] = m['Sg'] == 5000

    # ---- el alquiler entero en una mitad
    ent = {'casa': 300000, 'comida': 100000, 'pasajes': 50000, 'familia': 25000, 'gustos': 25000}   # lo básico ₡500,000
    for nombre, dia, reloj_, pago_ in (('alquiler_el_3', '2026-10-03', '2026-10-10', 1), ('alquiler_el_20', '2026-10-20', '2026-10-27', 1), ('alquiler_el_30', '2026-10-30', '2026-11-04', 30)):
        e = est_base(grp=grp_de(ent), gastos=[gasto(1, dia, 300000, 'casa')], payday=pago_, salary=1150000, essentials=500000)
        m, rd = await uno(nombre, e, f'{reloj_}T10:00:00-06:00')
        R[f'ok_{nombre}_la_tarjeta_es_del_periodo'] = (m['Sg'], m['X'], m['G'], m['r']['casa']) == (300000, 200000, 0, 0) and rd['card']['big'] == '₡200,000'
        R[f'ok_{nombre}_la_casa_no_se_pasa'] = not hay(T('bg_over'), caja(rd, 'casa')['texto'])

    # ---- X < 0
    pas = {'casa': 400000, 'comida': 250000, 'pasajes': 100000, 'familia': 60000, 'gustos': 90000}   # Σ = 900,000 con M = 800,000
    e = est_base(grp=grp_de(MAQUETA_A), gastos=gastos_de(pas, '2026-10-26'))
    m, rd = await uno('pasado', e)
    R['ok_pasado_numero_grande_menos_100000'] = rd['card']['big'] == '−₡100,000' and hay(T('bg_over_of', amount='₡800,000'), rd['card']['texto']) and not hay(T('bg_of', amount='₡800,000'), rd['card']['texto'])
    R['ok_pasado_G_100000_y_queda_150000'] = m['G'] == 100000 and rd['queda']['big'] == '₡150,000' and rd['pordia']['num'] == '₡4,800'
    R['ok_pasado_barra_llena'] = abs(rd['card']['barras_grande'][0]['ratio'] - 1.0) < 0.013 if rd['card'] and rd['card']['barras_grande'] else False
    R['ok_pasado_la_cajita_de_casa_se_pasa'] = tokens(caja(rd, 'casa')['texto'])[0] == '−₡100,000' and hay(T('bg_over'), caja(rd, 'casa')['texto'])
    # 80-Q8: la cajita que se pasó dice «−{x}» y «te pasaste», sin «de {a_i}»
    R['ok_pasado_80Q8_la_cajita_de_casa_sin_de_300000'] = '₡300,000' not in tokens(caja(rd, 'casa')['texto']) and not hay('de ₡300,000', caja(rd, 'casa')['texto'])
    # 3B: sin «Otros», lo que te pasaste solo → «Lo que te pasaste» (bg_over_row); 80-Q1: aquí free − G = 250,000 − 100,000 = 150,000 ≥ 0, el total sigue «Lo que te queda»
    R['ok_pasado_3B_la_fila_se_llama_Lo_que_te_pasaste'] = bool(rd['mes']) and bool(rd['mes']['bgMore']) and nombre_de_fila(rd['mes']['bgMore']['texto']) == T('bg_over_row')
    e = est_base(grp=grp_de(MAQUETA_A), gastos=gastos_de(pas, '2026-10-26') + [gasto(90, '2026-10-27', 50000, OTROS)])
    m, rd = await uno('pasado_con_otros', e)
    R['ok_pasado_con_otros_G_150000_queda_100000_y_3200_por_dia'] = m['G'] == 150000 and rd['queda']['big'] == '₡100,000' and rd['pordia']['num'] == '₡3,200'
    R['ok_pasado_con_otros_tu_mes_fila_150000'] = bool(rd['mes']['bgMore']) and tokens(rd['mes']['bgMore']['texto'])[-1:] == ['−₡150,000']
    # 3B: los dos mayores que 0 → «Otros y lo que te pasaste» (bg_more_row)
    R['ok_pasado_con_otros_3B_la_fila_se_llama_Otros_y_lo_que_te_pasaste'] = bool(rd['mes']['bgMore']) and nombre_de_fila(rd['mes']['bgMore']['texto']) == T('bg_more_row')

    # ---- 80-Q1 con free < 0: la tele de ₡300,000 con un sueldo que ya no alcanzaba (₡850,000: free = −₡50,000) → «No alcanza por {G − free}» = ₡350,000
    e = est_base(grp=grp_de(MAQUETA_A), gastos=gastos_de(sp, '2026-10-26') + [gasto(90, '2026-10-27', 300000, OTROS, 'TELE')], salary=850000)
    m, rd = await uno('tele_free_negativo', e)
    tot = rd['mes']['tot'] if rd['mes'] else None
    R['ok_tele_free_negativo_free_es_menos_50000'] = m['free'] == -50000 and m['G'] == 300000
    R['ok_tele_free_negativo_80Q1_total_de_Tu_mes_No_alcanza_por_350000'] = bool(tot) and tot['nombre'] == T('mn_short') and tot['monto'] == '₡350,000'
    R['ok_tele_free_negativo_el_plan_si_se_queda_corto_Que_podes_mover'] = bool(rd['mes']) and rd['mes']['mover'] is True

    # ---- a_i = 0
    a0 = {'casa': 0, 'comida': 400000, 'pasajes': 200000, 'familia': 100000, 'gustos': 100000}
    e = est_base(grp=grp_de(a0), gastos=[gasto(1, '2026-10-26', 20000, 'casa'), gasto(2, '2026-10-26', 100000, 'comida')])
    m, rd = await uno('sin_monto', e)
    c = caja(rd, 'casa')
    R['ok_sin_monto_dice_sin_monto'] = hay(T('bg_none'), c['texto'])
    R['ok_sin_monto_con_gastos_menos_20000'] = '−₡20,000' in tokens(c['texto'])
    R['ok_sin_monto_barrita_llena'] = bool(c['barras']) and c['barras'][0]['ratio'] is not None and c['barras'][0]['ratio'] >= 0.987
    R['ok_sin_monto_no_baja_lo_que_te_queda'] = m['G'] == 0 and rd['queda']['big'] == '₡250,000' and m['X'] == 800000 - 120000
    c2 = caja(rd, 'gustos')
    e = est_base(grp=grp_de(a0), gastos=[gasto(2, '2026-10-26', 100000, 'comida')])
    m, rd = await uno('sin_monto_sin_gastos', e)
    c = caja(rd, 'casa')
    R['ok_sin_monto_sin_gastos_solo_sin_monto'] = hay(T('bg_none'), c['texto']) and not any(t_.startswith('−') for t_ in tokens(c['texto']))
    R['errores'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('c03-fijos', caso)
